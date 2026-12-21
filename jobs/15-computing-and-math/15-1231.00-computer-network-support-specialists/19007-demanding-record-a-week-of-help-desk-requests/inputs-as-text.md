# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Service\_Desk\_Handbook.docx

[Open the file](inputs/Service_Desk_Handbook.docx) · Word document, 38 KB

Okapilco Tractor & Turf, IT. Regina Pena. Revised August 17, 2026.

#### 1. Hours

The help desk is open Monday to Friday, 7:30 AM to 5:30 PM Eastern. Stores open Saturday morning; we do not. IT is closed on November 26 and December 25. All times in HelpHarbor are Eastern, including for Marianna.

#### 2. What gets a ticket

- Every request for help gets a ticket, however it reaches us and however small.

- One issue at one store is one ticket. If three people at a store report the same thing, that is one ticket with three contacts.

- A ticket is about what the person reported or asked for. Two different troubles at a store are two tickets, even if they turn out to have the same cause. Use a problem record to tie them together.

- A message that asks for two things is two tickets. A request for one new starter is one ticket, however many items are in it.

- If an issue comes back within five business days of being resolved, it goes back on the same ticket and "Times reopened" goes up by one. After five business days, open a new ticket and mention the old one.

- If it is not IT's to fix, log it anyway, say who it was passed to, and set the outcome to Referred.

#### 3. Priority

Set impact and urgency from the situation as it was reported, not from how upset the person was.

| **Impact** | **Meaning**                                     |
|------------|-------------------------------------------------|
| 1          | A whole store, or more than one store           |
| 2          | A department, or something several people share |
| 3          | One person                                      |

| **Urgency** | **Meaning**                                                      |
|-------------|------------------------------------------------------------------|
| High        | The work has stopped and there is no other way to do it          |
| Medium      | The work goes on, but slower or by another route                 |
| Low         | Nothing is broken. A question, a request, or something for later |

|          | **High** | **Medium** | **Low** |
|----------|----------|------------|---------|
| Impact 1 | P1       | P2         | P3      |
| Impact 2 | P2       | P3         | P4      |
| Impact 3 | P3       | P4         | P4      |

#### 4. Targets

| **Priority** | **First response** | **Resolution** |
|--------------|--------------------|----------------|
| P1           | 15 minutes         | 4 hours        |
| P2           | 1 hour             | 8 hours        |
| P3           | 4 hours            | 30 hours       |
| P4           | 10 hours           | 50 hours       |

- All targets are counted in help desk hours. A contact that arrives while we are closed counts from the next opening.

- First response is the first time one of us speaks or writes to the person about it. Automatic replies do not count.

- Resolution runs from the first contact to the fix that held. The clock does not start over when a ticket is reopened, and it keeps running while we wait on a vendor.

- On an Update row, use the first contact after the ticket came back, and run both targets from there.

- Y means met. N means missed, or still waiting with the target already past. "Not due" means still waiting with time left.

#### 5. Status

| **Status**                       | **Use it when**                                                                                              |
|----------------------------------|--------------------------------------------------------------------------------------------------------------|
| New                              | Nobody has picked it up                                                                                      |
| In progress                      | One of us is working on it, or it needs more work from us                                                    |
| Pending user, vendor or approval | The next move belongs to someone else                                                                        |
| Resolved                         | Service is back, or the request is done                                                                      |
| Closed                           | Resolved, and the person has told us it is good or three business days have passed without hearing from them |

#### 6. Who can see a ticket

Standard tickets can be read by anyone with a portal login, including every store and department manager, with all contacts and notes. Restricted tickets can be read only by the IT Manager and the person who made the request. The same setting covers the contacts attached to the ticket. Problem records are always Standard.

#### 7. The import workbook

- Tickets: one row per ticket. Use your own import ref (any short code, used once). HelpHarbor gives new tickets their numbers. Use Action "Update" and the existing number for a ticket that is already in the system.

- Contacts: one row for each call, voicemail, email, chat message or walk-up in which someone asks for help or gives news about a request, with the import ref it belongs to. Leave out our own replies, vendor mail and chatter. If Emma's log and another source record the same call, enter it once.

- Problems: one row per underlying problem that ties tickets together or that will need work after the tickets are resolved.

- Dates as YYYY-MM-DD HH:MM, 24-hour. Leave a cell blank if it does not apply.

- Short description is limited to 80 characters. Details, work done and cause are limited to 900 each.

## device\_and\_extension\_register.xlsx

[Open the file](inputs/device_and_extension_register.xlsx) · Excel workbook, 17 KB

**Sheet: Stores**

| Store | Code | Address | Hours (local) | Time zone | Network | Headcount | Manager or contact |
|---|---|---|---|---|---|---|---|
| Valdosta (main) | VLD | 4120 US-84 West, Valdosta, GA | 7:30-5:30 M-F, 8-12 Sat | Eastern | 10.1.10.0/24 | 88 | Latoya Mendoza (service), store office x1100 |
| Tifton | TIF | 2217 US-82 West, Tifton, GA | 7:30-5:30 M-F, 8-12 Sat | Eastern | 10.2.10.0/24 | 41 | Store office x2101 |
| Moultrie | MOU | 890 Veterans Pkwy South, Moultrie, GA | 7:30-5:30 M-F, 8-12 Sat | Eastern | 10.3.10.0/24 | 34 | Joe Fontenot x3101 |
| Waycross | WAY | 3305 Memorial Dr, Waycross, GA | 7:30-5:30 M-F, 8-12 Sat | Eastern | 10.4.10.0/24 | 29 | Store office x4101 |
| Live Oak | LOK | 1140 Ohio Ave North, Live Oak, FL | 7:30-5:30 M-F, 8-12 Sat | Eastern | 10.5.10.0/24 | 26 | Store office x5101 |
| Marianna | MRN | 4675 Lafayette St, Marianna, FL | 7:00-5:00 M-F, 8-12 Sat | Central | 10.6.10.0/24 | 22 | Melissa Fernandez x6101 |

**Sheet: Extensions**

| Extension | Store | Rings at (main lines only) |
|---|---|---|
| 1100 | VLD | Store office |
| 1120 | VLD | Parts counter |
| 1140 | VLD | Service desk, Latoya Mendoza |
| 1150 | VLD | IT help desk, Emma Arnold |
| 1152 | VLD | William Zhou |
| 1155 | VLD | Regina Pena, IT Manager |
| 1201 | VLD | Cheryl Haddad, VP Operations |
| 1205 | VLD | Andrea Wagner, Controller |
| 1210 | VLD | Gloria Rivera, HR and Payroll |
| 1290 | VLD | Conference A |
| 1291 | VLD | Conference B |
| 1300 | VLD | Facilities line |
| 2101 | TIF | Store office |
| 2110 | TIF | Service desk |
| 2114 | TIF | Parts counter |
| 2116 | TIF | Sales |
| 3101 | MOU | Joe Fontenot, Store Manager |
| 3110 | MOU | Service desk |
| 3114 | MOU | Parts counter |
| 3116 | MOU | Sales |
| 4101 | WAY | Store office |
| 4110 | WAY | Service desk |
| 4114 | WAY | Parts counter |
| 4116 | WAY | Sales |
| 5101 | LOK | Store office |
| 5110 | LOK | Service desk |
| 5114 | LOK | Parts counter |
| 5116 | LOK | Sales |
| 6101 | MRN | Melissa Fernandez, Store Manager |
| 6110 | MRN | Service desk |
| 6114 | MRN | Parts counter |
| 6116 | MRN | Sales |
| 4118 | WAY | Service, new (built 12/8) |

**Sheet: Devices**

| Asset tag | Store | Name | What it is | Address type | Address | MAC | Who uses it | Notes |
|---|---|---|---|---|---|---|---|---|
| OTT-20103 | VLD | VLD-FW1 | Firewall | Fixed | 10.1.10.1 | A4:BB:6D:B7:0E:EE |   | Gateway |
| OTT-20105 | VLD | VLD-SW1 | Switch | Fixed | 10.1.10.5 | A4:BB:6D:1A:50:39 |   |   |
| OTT-20108 | VLD | VLD-AP-OFC1 | Access point, office | Fixed | 10.1.10.11 | 9C:8C:D8:F0:7E:C2 |   |   |
| OTT-20109 | VLD | VLD-AP-PRT1 | Access point, parts | Fixed | 10.1.10.12 | 9C:8C:D8:7F:06:6E |   |   |
| OTT-20113 | VLD | VLD-AP-SVC1 | Access point, service bay | Fixed | 10.1.10.13 | 9C:8C:D8:8F:5D:C7 |   | New 11/10/2026, replaced 2017 unit. Factory channel settings |
| OTT-20115 | VLD | OTT-DC1 | Domain controller | Fixed | 10.1.10.20 | A4:BB:6D:24:47:E3 |   |   |
| OTT-20117 | VLD | OTT-DC2 | Domain controller, DHCP for all stores | Fixed | 10.1.10.21 | A4:BB:6D:43:00:02 |   |   |
| OTT-20121 | VLD | OTT-FS1 | File server | Fixed | 10.1.10.22 | A4:BB:6D:54:55:94 |   |   |
| OTT-20124 | VLD | OTT-NMS1 | Monitoring | Fixed | 10.1.10.23 | A4:BB:6D:65:68:5D |   |   |
| OTT-20126 | VLD | OTT-LOG1 | Log server | Fixed | 10.1.10.24 | A4:BB:6D:C4:98:0B |   |   |
| OTT-20129 | VLD | VLD-COPIER | Copier, office | Fixed | 10.1.10.212 | 00:26:73:D4:54:4A |   |   |
| OTT-20132 | VLD | VLD-LBL-PARTS | Label printer, parts | Fixed | 10.1.10.215 | 00:07:4D:21:A9:9A |   |   |
| OTT-20133 | VLD | VLD-PRN-CHK | Check printer, accounting | Fixed | 10.1.10.217 | 3C:2A:F4:AD:21:9E |   | MICR toner only |
| OTT-20136 | VLD | VLD-CLOCK | Time clock | Fixed | 10.1.10.221 | 00:40:58:9C:F6:A1 |   | PunchPoint |
| OTT-20138 | VLD | VLD-CARD1 | Card terminal, parts 1 | Fixed | 10.1.10.231 | 00:0B:4F:F6:F1:5A |   |   |
| OTT-20139 | VLD | VLD-CARD2 | Card terminal, parts 2 | Fixed | 10.1.10.232 | 00:0B:4F:83:0B:B7 |   |   |
| OTT-20143 | VLD | VLD-CARD3 | Card terminal, service | Fixed | 10.1.10.233 | 00:0B:4F:09:D6:BB |   |   |
| OTT-20244 | VLD | VLD-CONFB | Desktop | DHCP |   | A4:BB:6D:BF:32:24 | Conference B | Shared PC. Wakes itself 7:45 AM Mon-Fri for the room calendar |
| OTT-20288 | VLD | VLD-DIAG1 | Laptop | DHCP |   | A4:BB:6D:89:36:C3 | Service, Valdosta | Agritek diagnostic laptop, warranty to 06/2027 |
| OTT-20361 | VLD | VLD-LT03 | Laptop | DHCP |   | A4:BB:6D:D7:A0:C2 | Andrea Wagner | Laptop |
| OTT-20402 | VLD | VLD-LT07 | Laptop | DHCP |   | A4:BB:6D:0E:E2:49 | Cheryl Haddad | Laptop, VPN |
| OTT-20377 | VLD | VLD-LT11 | Laptop | DHCP |   | A4:BB:6D:09:18:DA | Gloria Rivera | Laptop |
| OTT-20147 | VLD | VLD-PC01 | Desktop | DHCP |   | A4:BB:6D:04:E7:17 | Service desk |   |
| OTT-20149 | VLD | VLD-PC02 | Desktop | DHCP |   | A4:BB:6D:3C:7D:EC | Sales |   |
| OTT-20152 | VLD | VLD-PC03 | Desktop | DHCP |   | A4:BB:6D:80:EC:37 | Sales |   |
| OTT-20155 | VLD | VLD-PC04 | Desktop | DHCP |   | A4:BB:6D:12:DD:2E | Service desk |   |
| OTT-20158 | VLD | VLD-PC05 | Desktop | DHCP |   | A4:BB:6D:B9:4B:AE | Sales |   |
| OTT-20159 | VLD | VLD-PC06 | Desktop | DHCP |   | A4:BB:6D:9F:A2:9C | Service desk |   |
| OTT-20160 | VLD | VLD-PC07 | Desktop | DHCP |   | A4:BB:6D:4C:9E:F7 | Service desk |   |
| OTT-20161 | VLD | VLD-PC08 | Desktop | DHCP |   | A4:BB:6D:29:CF:10 | Service desk |   |
| OTT-20164 | VLD | VLD-PC09 | Desktop | DHCP |   | A4:BB:6D:80:E9:D7 | Service desk |   |
| OTT-20165 | VLD | VLD-PC10 | Desktop | DHCP |   | A4:BB:6D:10:FC:AB | Service desk |   |
| OTT-20167 | VLD | VLD-PC11 | Desktop | DHCP |   | A4:BB:6D:43:D3:36 | Service desk |   |
| OTT-20171 | VLD | VLD-PC12 | Desktop | DHCP |   | A4:BB:6D:BE:4C:1E | Store office |   |
| OTT-20174 | VLD | VLD-PC13 | Desktop | DHCP |   | A4:BB:6D:48:E8:56 | Store office |   |
| OTT-20178 | VLD | VLD-PC14 | Desktop | DHCP |   | A4:BB:6D:A2:F5:8C | Sales |   |
| OTT-20182 | VLD | VLD-PC15 | Desktop | DHCP |   | A4:BB:6D:CE:4B:39 | Store office |   |
| OTT-20184 | VLD | VLD-PC16 | Desktop | DHCP |   | A4:BB:6D:FF:AD:5C | Parts counter |   |
|   | VLD | VLD-PH-xxxx | Desk phones | DHCP |   |   |   | 58 phones, named by extension, not tagged one by one |
| OTT-20188 | TIF | TIF-SW1 | Switch | Fixed | 10.2.10.1 | A4:BB:6D:8B:B8:20 |   | Gateway |
| OTT-20191 | TIF | TIF-DOOR | Door controller | Fixed | 10.2.10.210 | 00:06:8E:11:9C:BA |   | Back door and parts cage badge readers |
| OTT-20194 | TIF | TIF-COPIER | Copier, front office | Fixed | 10.2.10.212 | 00:26:73:F8:87:96 |   | Leased, Azalea City Business Systems. Scan to email set up 2024 |
| OTT-20197 | TIF | TIF-LBL-PARTS | Label printer, parts counter | Fixed | 10.2.10.215 | 00:07:4D:5B:05:F2 |   | Bin labels |
| OTT-20200 | TIF | TIF-PRN-SVC | Laser printer, service | Fixed | 10.2.10.218 | 3C:2A:F4:A6:8C:ED |   | Repair orders |
| OTT-20203 | TIF | TIF-CLOCK | Time clock | Fixed | 10.2.10.221 | 00:40:58:B6:B2:8C |   | PunchPoint. Sends punches to payroll every 5 min |
| OTT-20206 | TIF | TIF-NVR | Camera recorder | Fixed | 10.2.10.224 | C0:56:E3:D1:B3:58 |   | 16 channel |
| OTT-20210 | TIF | TIF-CARD1 | Card terminal, parts 1 | Fixed | 10.2.10.231 | 00:0B:4F:BA:AB:48 |   |   |
| OTT-20212 | TIF | TIF-CARD2 | Card terminal, parts 2 | Fixed | 10.2.10.232 | 00:0B:4F:65:B9:F4 |   |   |
| OTT-20215 | TIF | TIF-CARD3 | Card terminal, service | Fixed | 10.2.10.233 | 00:0B:4F:28:D5:57 |   |   |
| OTT-20219 | TIF | TIF-FUEL | Fuel tank monitor | Fixed | 10.2.10.238 | 00:60:E9:9A:8A:0E |   | Yard diesel, alarms to facilities line |
| OTT-20427 | TIF | TIF-AP1 | Access point | DHCP |   | 9C:8C:D8:86:CE:A0 |   |   |
| OTT-20429 | TIF | TIF-AP2 | Access point | DHCP |   | 9C:8C:D8:42:29:F1 |   |   |
| OTT-20434 | TIF | TIF-HOSECRIMP | Hose crimper controller | DHCP |   | 00:30:DE:1F:FC:7F |   |   |
| OTT-20221 | TIF | TIF-PC01 | Desktop | DHCP |   | A4:BB:6D:51:E1:5C | Service desk |   |
| OTT-20223 | TIF | TIF-PC02 | Desktop | DHCP |   | A4:BB:6D:15:F1:73 | Service desk |   |
| OTT-20224 | TIF | TIF-PC03 | Desktop | DHCP |   | A4:BB:6D:44:38:A2 | Service desk |   |
| OTT-20228 | TIF | TIF-PC04 | Desktop | DHCP |   | A4:BB:6D:63:12:D4 | Store office |   |
| OTT-20231 | TIF | TIF-PC05 | Desktop | DHCP |   | A4:BB:6D:C2:24:68 | Service desk |   |
| OTT-20234 | TIF | TIF-PC06 | Desktop | DHCP |   | A4:BB:6D:00:B3:CF | Sales |   |

… (89 more rows in the original file)

**Sheet: Circuits**

| Circuit | Store | Carrier | Speed | Handoff |
|---|---|---|---|---|
| OTT-TIF-50M | TIF | Pinewire Communications | 50 Mb/s | 2019 unit, upgrade Jan 2027 |
| OTT-MOU-50M | MOU | Pinewire Communications | 50 Mb/s | Upgraded 12/3/2026 |
| OTT-WAY-50M | WAY | Pinewire Communications | 50 Mb/s | 2019 unit, upgrade Jan 2027 |
| OTT-LOK-50M | LOK | Pinewire Communications | 50 Mb/s | Upgraded 12/8/2026 |
| OTT-MRN-50M | MRN | Pinewire Communications | 50 Mb/s | 2019 unit, upgrade Jan 2027 |
| OTT-VLD-500M | VLD | Pinewire Communications | 500 Mb/s | Main site |

## helpdesk\_mailbox\_1202-1209.mbox

[Open the file](inputs/helpdesk_mailbox_1202-1209.mbox) · MBOX file, 27 KB

```
From migrations@helpharbor.io Wed Dec 02 21:30:20 2026
Date: Wed, 02 Dec 2026 16:30:20 -0500
From: HelpHarbor Migrations <migrations@helpharbor.io>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Okapilco Tractor: migration window starts 5:00 PM today
Message-ID: <269ef2a74de4@helpharbor.io>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Hello Regina and team,

Your HelpHarbor tenant goes read-only at 5:00 PM Eastern today while we move it to the new region. New tickets and portal log-ins are not available during the move. We expect to hand the tenant back on Thursday, December 10. Once it is back you can bulk-load anything taken in the meantime with the standard import workbook.

A final export of your last 30 days of tickets is attached to the migration case.

HelpHarbor Migrations
Case MIG-20981

From liveoak.office@okapilcotractor.com Thu Dec 03 14:05:25 2026
Date: Thu, 03 Dec 2026 09:05:25 -0500
From: Live Oak Store Office <liveoak.office@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: keyboard
Message-ID: <0c5ca6a3a450@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Good morning, the keyboard at the front office desk has coffee in it (my fault). Half the number row doesn't work. Could we get another one sent down? No big hurry, I'm using the one off the training PC.

Thanks
Live Oak office

From emma.arnold@okapilcotractor.com Thu Dec 03 14:20:04 2026
Date: Thu, 03 Dec 2026 09:20:04 -0500
From: Emma Arnold <emma.arnold@okapilcotractor.com>
To: Live Oak Store Office <liveoak.office@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: keyboard
Message-ID: <892fd23f0824@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Happens to the best of us! I'll put one on tomorrow's parts truck.

Emma

From marianna.parts@okapilcotractor.com Thu Dec 03 16:15:06 2026
Date: Thu, 03 Dec 2026 10:15:06 -0600
From: Marianna Parts Counter <marianna.parts@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: FW: Your parcel could not be delivered - action required
Message-ID: <95315d9dc9f8@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Is this one real? We do have a UPS coming with hydraulic fittings. Didn't click anything, just forwarding.

Marianna parts

-----Original Message-----
From: UPS Delivery Notice <notice@ups-redelivery-center.info>
Sent: Thursday, December 3, 2026 9:52 AM
Subject: Your parcel could not be delivered - action required

Dear Customer, your parcel is on hold. Confirm your address and pay the $1.95 redelivery fee within 24 hours.

From emma.arnold@okapilcotractor.com Thu Dec 03 16:40:03 2026
Date: Thu, 03 Dec 2026 11:40:03 -0500
From: Emma Arnold <emma.arnold@okapilcotractor.com>
To: Marianna Parts Counter <marianna.parts@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: FW: Your parcel could not be delivered - action required
Message-ID: <81e7e8e25d94@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Not real. Good catch, and thank you for not clicking. Go ahead and delete it. I've blocked the sender for everybody.

Emma

From cheryl.haddad@okapilcotractor.com Fri Dec 04 00:40:13 2026
Date: Thu, 03 Dec 2026 19:40:13 -0500
From: Cheryl Haddad <cheryl.haddad@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: VPN at the house
Message-ID: <1600099950d8@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Hi y'all,

Working from home tonight. The VPN connects fine and I can open small things, but anything bigger just hangs. The DMS menu comes up and then the month-end report sits there with a blank page, and a 4 MB spreadsheet from the shared drive never finished opening. My home internet is fine otherwise. New router from the cable company went in last weekend, if that matters.

It can wait till morning.

Cheryl

From helpdesk@okapilcotractor.com Fri Dec 04 00:40:27 2026
Date: Thu, 03 Dec 2026 19:40:27 -0500
From: IT Help Desk <helpdesk@okapilcotractor.com>
To: Cheryl Haddad <cheryl.haddad@okapilcotractor.com>
Subject: Automatic reply: VPN at the house
Message-ID: <11e26b0d549b@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Thanks for writing to the Okapilco IT Help Desk. We have your message. Our hours are Monday to Friday, 7:30 AM to 5:30 PM Eastern. If your whole store is down, call extension 1150.

From joe.fontenot@okapilcotractor.com Fri Dec 04 14:10:15 2026
Date: Fri, 04 Dec 2026 09:10:15 -0500
From: Joe Fontenot <joe.fontenot@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Moultrie still crawling
Message-ID: <8d111738f7d9@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Good morning,

Still crawling up here. It takes a full minute to bring up a customer in the DMS and the parts lookup is worse. It's every computer in the building, not just mine. It was fine Wednesday and fine Thursday when we opened, then about 10 or so Thursday it fell on its face and hasn't been right since. Counter folks are writing tickets by hand when there's a line.

Joe Fontenot
Store Manager, Moultrie

From cheryl.haddad@okapilcotractor.com Fri Dec 04 14:36:27 2026
Date: Fri, 04 Dec 2026 09:36:27 -0500
From: Cheryl Haddad <cheryl.haddad@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Cc: William Zhou <william.zhou@okapilcotractor.com>
Subject: RE: VPN at the house
Message-ID: <d3ac0f21ddb6@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

William just got me going. Opened the month-end report and that big spreadsheet, both fine. Thank you!

Cheryl

From gloria.rivera@okapilcotractor.com Fri Dec 04 16:15:36 2026
Date: Fri, 04 Dec 2026 11:15:36 -0500
From: Gloria Rivera <gloria.rivera@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: New service writer at Waycross, starting Monday 12/14
Message-ID: <f28c1fb17c23@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Good morning IT friends,

We have a new service writer starting in Waycross on Monday, December 14. Signed offer is in the file. Please have ready for the first day:

 - laptop
 - network login and email
 - a desk phone extension in the service department
 - a DMS seat, same screens as the other service writers

I'll send the name and start form over separately.

Thank you!
Gloria Rivera
HR and Payroll Manager

From emma.arnold@okapilcotractor.com Fri Dec 04 16:40:14 2026
Date: Fri, 04 Dec 2026 11:40:14 -0500
From: Emma Arnold <emma.arnold@okapilcotractor.com>
To: Gloria Rivera <gloria.rivera@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: New service writer at Waycross, starting Monday 12/14
Message-ID: <a09fa170b338@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Got it, Gloria. Getting the laptop to William to build and I'll send TracLine the form for the DMS seat.

Emma

From noc@pinewirecomm.com Fri Dec 04 18:48:37 2026
Date: Fri, 04 Dec 2026 13:48:37 -0500
From: Pinewire NOC <noc@pinewirecomm.com>
To: William Zhou <william.zhou@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Case PW-117902 Okapilco Tractor Moultrie - slow throughput
Message-ID: <0fd6f29d0da9@pinewirecomm.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Hello William,

We tested your Moultrie circuit (OTT-MOU-50M) this afternoon.

  Optical receive level      -14.2 dBm    within limits
  Core to site latency       6 ms         within limits
  Customer-facing port       up, auto-negotiate, 100 Mb/s half
  Late collisions, cust port 48,211 since 12/03 10:15
  Errors on fiber side       0

No fault found on the Pinewire network. We are closing this case. Please check equipment on your side and reply to reopen.

Pinewire Network Operations Center

From joe.fontenot@okapilcotractor.com Fri Dec 04 20:20:36 2026
Date: Fri, 04 Dec 2026 15:20:36 -0500
From: Joe Fontenot <joe.fontenot@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: price file
Message-ID: <658c95e60af5@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

One more for you. The 2027 spring stocking order spreadsheet on the Moultrie drive says it's locked for editing by "another user" and nobody up here has it open, I walked around and asked. I can look at it but can't save. If it's quicker just get on as me and look, it's jfontenot and the password is Deere!Season88

Need it before I leave today if you can.

Joe

From joe.fontenot@okapilcotractor.com Fri Dec 04 20:52:03 2026
Date: Fri, 04 Dec 2026 15:52:03 -0500
From: Joe Fontenot <joe.fontenot@okapilcotractor.com>
To: Emma Arnold <emma.arnold@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: price file
Message-ID: <3898f9ebdacc@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

That did it, saved fine. Appreciate it Emma.

Joe

From marianna.parts@okapilcotractor.com Fri Dec 04 22:50:02 2026
Date: Fri, 04 Dec 2026 16:50:02 -0600
From: Marianna Parts Counter <marianna.parts@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: barcode gun
Message-ID: <dbc48e81973e@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

The barcode gun at the Marianna parts counter reads the label and beeps but doesn't jump to the next line anymore, we have to hit Enter after every one. Started after somebody scanned a page in the manual. Monday is fine, we're about to lock up.

Marianna parts

From events@summitchannelevents.net Sat Dec 05 13:02:08 2026
Date: Sat, 05 Dec 2026 08:02:08 -0500
From: Summit Channel Events <events@summitchannelevents.net>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Last chance: Southeast Dealer Tech Summit early pricing
Message-ID: <6b4c4a23d596@summitchannelevents.net>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Seats are going fast! Join 400+ dealer IT leaders in Destin this February. Reply STOP to be removed.

From waycross.office@okapilcotractor.com Mon Dec 07 13:11:09 2026
Date: Mon, 07 Dec 2026 08:11:09 -0500
From: Waycross Store Office <waycross.office@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Waycross is down
Message-ID: <1e278a6a63ec@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Sending this from my cell. We have no internet, no desk phones and no DMS anywhere in the building since we got here. Two customers at the parts counter already. Please call the parts counter cell, 912-555-0142.

Waycross office

Sent from my phone

From liveoak.office@okapilcotractor.com Mon Dec 07 13:45:36 2026
Date: Mon, 07 Dec 2026 08:45:36 -0500
From: Live Oak Store Office <liveoak.office@okapilcotractor.com>
To: Emma Arnold <emma.arnold@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: keyboard
Message-ID: <8f6d4ef8aa38@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Keyboard came on the truck this morning. All good, thank you!

Live Oak office

From noc@pinewirecomm.com Mon Dec 07 14:31:52 2026
Date: Mon, 07 Dec 2026 09:31:52 -0500
From: Pinewire NOC <noc@pinewirecomm.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RESOLVED: PW-118274 Service interruption, Ware County GA
Message-ID: <2e44ae97ba94@pinewirecomm.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Pinewire customers,

The service interruption affecting circuits in Ware and Clinch counties is resolved.

  Cause      Fiber cut by a road contractor, US-84 east of Homerville
  Start      2026-12-07 12:58 UTC
  Restored   2026-12-07 13:49 UTC
  Circuits   includes OTT-WAY-50M

No action is needed on your equipment.

Pinewire Network Operations Center

From latoya.mendoza@okapilcotractor.com Mon Dec 07 15:10:06 2026
Date: Mon, 07 Dec 2026 10:10:06 -0500
From: Latoya Mendoza <latoya.mendoza@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: diagnostic laptop
Message-ID: <923a94e3bf91@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Good morning! The service diagnostic laptop (the Agritek one, tag OTT-20288) blue-screened twice this morning and now it just goes round and round at the repair screen. It's the only one that talks to the combine controllers and I've got a technician standing still with a machine due out Thursday.

Latoya Mendoza
Service Manager, Valdosta

From emma.arnold@okapilcotractor.com Mon Dec 07 15:25:40 2026
Date: Mon, 07 Dec 2026 10:25:40 -0500
From: Emma Arnold <emma.arnold@okapilcotractor.com>
To: Latoya Mendoza <latoya.mendoza@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: diagnostic laptop
Message-ID: <5f55301850c5@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Oh no. Bring it up front and I'll see about getting you the spare that Marianna sent back. It has the same software.

Emma

From gloria.rivera@okapilcotractor.com Mon Dec 07 15:50:06 2026
Date: Mon, 07 Dec 2026 10:50:06 -0500
From: Gloria Rivera <gloria.rivera@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Payroll site blocked
Message-ID: <b64c8c38fb29@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

The new payroll site (secure.peachpay-hcm.com) gives me a "Blocked by web filter, category: newly registered" page. I can't get in at all and time sheets need to be reviewed today. The payroll company moved us to the new address over the weekend.

Gloria

From andrea.wagner@okapilcotractor.com Mon Dec 07 16:05:04 2026
Date: Mon, 07 Dec 2026 11:05:04 -0500
From: Andrea Wagner <andrea.wagner@okapilcotractor.com>
To: Emma Arnold <emma.arnold@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Three things before I forget
Message-ID: <0f42907a70c3@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Morning Emma,

1. Locked out AGAIN this morning, third time in three working days. You got me back in, thank you, but it's getting old. I type the new password every time, the one we set last Wednesday.

2. The check printer says the MICR toner is low. I have a check run on Thursday, so before then please.

3. My shortcut to the AP 2026 folder has disappeared off the desktop. I can dig down to it the long way.

Andrea Wagner
Controller

From emma.arnold@okapilcotractor.com Mon Dec 07 16:20:39 2026
Date: Mon, 07 Dec 2026 11:20:39 -0500
From: Emma Arnold <emma.arnold@okapilcotractor.com>
To: Andrea Wagner <andrea.wagner@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: Three things before I forget
Message-ID: <7f1534b9b5df@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Hi Andrea! On 2, I'm ordering the MICR toner now. I'll look at 3 after lunch.

Emma

From gloria.rivera@okapilcotractor.com Mon Dec 07 16:34:43 2026
Date: Mon, 07 Dec 2026 11:34:43 -0500
From: Gloria Rivera <gloria.rivera@okapilcotractor.com>
To: William Zhou <william.zhou@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: Payroll site blocked
Message-ID: <6d76881ed162@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

It's letting me in now and I can see all the time sheets. Thank you William!

Gloria

From melissa.fernandez@okapilcotractor.com Mon Dec 07 19:05:49 2026
Date: Mon, 07 Dec 2026 13:05:49 -0600
From: Melissa Fernandez <melissa.fernandez@okapilcotractor.com>
To: Emma Arnold <emma.arnold@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Still not able to sign in
Message-ID: <7731506bf2ef@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Emma, it's been all morning and I still can't sign in to the DMS. Same message as I put in the chat. Is Waycross still down? Everyone else here is working fine, it's only my computer.

Melissa Fernandez
Store Manager, Marianna

From waycross.office@okapilcotractor.com Mon Dec 07 20:12:37 2026
Date: Mon, 07 Dec 2026 15:12:37 -0500
From: Waycross Store Office <waycross.office@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: yard cameras
Message-ID: <7403ec66a787@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

We can't see any of the yard cameras since this morning. The screen in the office says recorder offline. Everything else came back.

Waycross office

From william.zhou@okapilcotractor.com Tue Dec 08 12:50:23 2026
Date: Tue, 08 Dec 2026 07:50:23 -0500
From: William Zhou <william.zhou@okapilcotractor.com>
To: Waycross Store Office <waycross.office@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: yard cameras
Message-ID: <3f984cbd87ad@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Morning. Looking at this now, I'll ring you in a few minutes so you can be my hands.

William

From tifton.parts@okapilcotractor.com Tue Dec 08 13:12:50 2026
Date: Tue, 08 Dec 2026 08:12:50 -0500
From: Tifton Parts Counter <tifton.parts@okapilcotractor.com>
To: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: Label printer, third time
Message-ID: <b2f12e05319a@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

The label printer at the parts counter is offline again. Friday you had us turn it off and on. Yesterday we changed the cable. It works a while and then it quits, mostly first thing in the morning. We're hand-writing bin labels, all four of us, and the truck comes at 10.

Tifton parts

From william.zhou@okapilcotractor.com Tue Dec 08 13:24:49 2026
Date: Tue, 08 Dec 2026 08:24:49 -0500
From: William Zhou <william.zhou@okapilcotractor.com>
To: Waycross Store Office <waycross.office@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: yard cameras
Message-ID: <14f43e7d1bfb@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit

Thanks for crawling under there with me. That loose blue cable was the recorder. It's back in port 7 as of 8:20 and I can see the recorder from here. Let us know if any of the cameras still look wrong.

William

From william.zhou@okapilcotractor.com Tue Dec 08 13:40:36 2026
Date: Tue, 08 Dec 2026 08:40:36 -0500
From: William Zhou <william.zhou@okapilcotractor.com>
To: Tifton Parts Counter <tifton.parts@okapilcotractor.com>
Cc: IT Help Desk <helpdesk@okapilcotractor.com>
Subject: RE: Label printer, third time
Message-ID: <86734cdd2055@okapilcotractor.com>
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 8bit


… (the rest is in the original file)
```

## helpharbor\_import\_template.xlsx

[Open the file](inputs/helpharbor_import_template.xlsx) · Excel workbook, 10 KB

**Sheet: Tickets**

| Import ref | Action | Existing ticket no. | Type | Store | Requester | First contact (ET) | Came in by | First response (ET) | Impact | Urgency | Priority | Category | Asset tag | Short description | Details as reported |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (21 more rows and more columns in the original file)

**Sheet: Problems**

| Problem ref | Title | Stores | Linked tickets | What people see | Cause | Evidence | Workaround | Permanent fix | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Contacts**

| Source | Source ref | Date and time (ET) | Store | From | Import ref | Note |
|---|---|---|---|---|---|---|

**Sheet: Lists**

| Action | Type | Store | Came in by | Impact | Urgency | Priority | Category | Status | Outcome | Target | Visibility |
|---|---|---|---|---|---|---|---|---|---|---|---|
| New | Incident | Valdosta | Phone | 1 | High | P1 | Network | New | Fixed | Y | Standard |
| Update | Service request | Tifton | Voicemail | 2 | Medium | P2 | Phones | In progress | Fulfilled | N | Restricted |
|   |   | Moultrie | Email | 3 | Low | P3 | Wi-Fi | Pending user | Referred | Not due |   |
|   |   | Waycross | Chat |   |   | P4 | Account | Pending vendor | No fault found |   |   |
|   |   | Live Oak | Walk-up |   |   |   | DMS | Pending approval | Open |   |   |
|   |   | Marianna |   |   |   |   | Printing | Resolved |   |   |   |
|   |   |   |   |   |   |   | Computer | Closed |   |   |   |
|   |   |   |   |   |   |   | Software |   |   |   |   |
|   |   |   |   |   |   |   | Card terminal |   |   |   |   |
|   |   |   |   |   |   |   | Other |   |   |   |   |

## helpharbor\_tickets\_last\_30\_days.csv

[Open the file](inputs/helpharbor_tickets_last_30_days.csv) · CSV table, 14 KB

| Ticket | Opened (ET) | Resolved (ET) | Status | Store | Requester | Type | Priority | Short description | Resolution |
|---|---|---|---|---|---|---|---|---|---|
| HD-26-4094 | 2026-11-09 08:50 | 2026-11-09 09:43 | Closed | Valdosta | Cheryl Haddad | Incident | P3 | Calendar not showing on phone | Account removed and added again |
| HD-26-4095 | 2026-11-09 09:36 | 2026-11-09 09:49 | Closed | Valdosta | Gloria Rivera | Incident | P4 | PDF forms open in browser instead of Acrobat | Default app changed |
| HD-26-4096 | 2026-11-09 11:37 | 2026-11-09 12:35 | Closed | Waycross | Waycross Parts Counter | Incident | P4 | Catalog site very slow | Browser cache cleared, fine after |
| HD-26-4097 | 2026-11-09 12:23 | 2026-11-09 12:45 | Closed | Moultrie | Moultrie Parts Counter | Incident | P3 | Receipt printer jammed | Torn paper removed from cutter |
| HD-26-4098 | 2026-11-09 13:14 | 2026-11-09 13:53 | Closed | Live Oak | Live Oak Store Office | Service request | P4 | Toner for the copier | Two sent on parts truck |
| HD-26-4099 | 2026-11-09 14:45 | 2026-11-09 15:12 | Closed | Marianna | Marianna Parts Counter | Incident | P4 | Card terminal 1 offline | Restarted, test sale OK |
| HD-26-4100 | 2026-11-09 15:40 | 2026-11-09 16:23 | Closed | Tifton | Tifton Parts Counter | Incident | P3 | Bin labels printing faint | Ribbon replaced from stock |
| HD-26-4101 | 2026-11-10 07:44 | 2026-11-10 08:36 | Closed | Valdosta | Valdosta Parts Counter | Incident | P4 | DMS labels print sideways | Template set to landscape |
| HD-26-4102 | 2026-11-10 08:40 | 2026-11-10 14:10 | Closed | Valdosta | Latoya Mendoza | Service request | P4 | Replace old access point in service bay | New unit VLD-AP-SVC1 mounted and on line |
| HD-26-4103 | 2026-11-11 09:27 | 2026-11-11 12:27 | Closed | Moultrie | Joe Fontenot | Service request | P4 | Read access to 2027 pricing folder | Added to read group, approved by Cheryl |
| HD-26-4104 | 2026-11-12 14:20 | 2026-11-12 14:35 | Closed | Valdosta | Latoya Mendoza | Incident | P3 | Tablets in service bay lose Wi-Fi | Restarted access point, back |
| HD-26-4105 | 2026-11-12 16:08 | 2026-11-12 17:02 | Closed | Live Oak | Live Oak Parts Counter | Incident | P4 | Monitor flickers | Display cable replaced |
| HD-26-4106 | 2026-11-13 09:46 | 2026-11-13 09:59 | Closed | Moultrie | Moultrie Service | Incident | P4 | S: drive missing after restart | Drive mapped again |
| HD-26-4107 | 2026-11-13 11:21 | 2026-11-13 12:25 | Closed | Tifton | Tifton Store Office | Incident | P4 | No dial tone, front desk phone | Cable reseated |
| HD-26-4108 | 2026-11-13 13:58 | 2026-11-13 14:31 | Closed | Tifton | Tifton Service | Incident | P4 | Tablet TAB06 will not charge | New charger |
| HD-26-4109 | 2026-11-13 16:19 | 2026-11-13 17:14 | Closed | Waycross | Waycross Store Office | Incident | P3 | Scan to email going to junk | Copier address added to allowed list |
| HD-26-4110 | 2026-11-16 09:41 | 2026-11-16 10:21 | Closed | Live Oak | Live Oak Service | Service request | P4 | Release email from quarantine, parts supplier | Checked sender, released |
| HD-26-4111 | 2026-11-16 11:19 | 2026-11-16 11:25 | Closed | Waycross | Waycross Service | Incident | P4 | Keyboard beeps and will not type | Filter keys was on, turned off |
| HD-26-4112 | 2026-11-16 13:06 | 2026-11-16 14:06 | Closed | Valdosta | Latoya Mendoza | Service request | P4 | Reset DMS password for a technician | Reset, changed at first sign-in |
| HD-26-4113 | 2026-11-16 15:21 | 2026-11-16 17:04 | Closed | Marianna | Marianna Service | Service request | P4 | Headset for service desk phone | Issued from stock |
| HD-26-4114 | 2026-11-17 08:12 | 2026-11-17 09:03 | Closed | Valdosta | Andrea Wagner | Incident | P4 | Excel add-in for bank file missing | Add-in enabled again |
| HD-26-4115 | 2026-11-17 10:51 | 2026-11-17 11:10 | Closed | Moultrie | Moultrie Store Office | Incident | P4 | Copier says waste toner full | Vendor sent box, swapped |
| HD-26-4116 | 2026-11-17 13:02 | 2026-11-17 13:20 | Closed | Tifton | Tifton Sales | Incident | P4 | Cannot print quotes in color | Driver default was grayscale |
| HD-26-4117 | 2026-11-17 15:53 | 2026-11-17 16:21 | Closed | Valdosta | Valdosta Store Office | Service request | P4 | Add lobby TV to calendar | Added |
| HD-26-4118 | 2026-11-18 08:49 | 2026-11-18 09:18 | Closed | Marianna | Melissa Fernandez | Incident | P4 | Second line button dark on desk phone | Button reassigned |
| HD-26-4119 | 2026-11-18 11:14 | 2026-11-18 12:12 | Closed | Waycross | Waycross Parts Counter | Incident | P3 | Mouse jumping around | New mouse |
| HD-26-4120 | 2026-11-18 13:40 | 2026-11-18 16:13 | Closed | Valdosta | Gloria Rivera | Service request | P4 | New starter, Tifton parts | Login, phone and DMS seat ready on first day |
| HD-26-4121 | 2026-11-18 15:19 | 2026-11-18 15:34 | Closed | Live Oak | Live Oak Sales | Incident | P4 | DMS quote screen blank | Pop-up blocker exception added |
| HD-26-4122 | 2026-11-19 08:35 | 2026-11-19 09:12 | Closed | Valdosta | Latoya Mendoza | Incident | P4 | Torque chart site blocked | Category exception added |
| HD-26-4123 | 2026-11-19 09:38 | 2026-11-19 12:44 | Closed | Moultrie | Moultrie Parts Counter | Service request | P4 | Larger monitor, counter 1 | Issued 24 inch from stock |
| HD-26-4124 | 2026-11-19 13:09 | 2026-11-19 14:12 | Closed | Tifton | Tifton Service | Incident | P4 | Repair orders print twice | Duplicate printer removed |
| HD-26-4125 | 2026-11-19 15:39 | 2026-11-19 16:33 | Closed | Valdosta | Cheryl Haddad | Incident | P4 | Meeting audio echo in Conference A | Second laptop was unmuted |
| HD-26-4126 | 2026-11-20 07:40 | 2026-11-20 08:16 | Closed | Marianna | Marianna Parts Counter | Incident | P3 | Cannot find emailed packing lists | Rule was moving them, rule removed |
| HD-26-4127 | 2026-11-20 10:05 | 2026-11-20 10:20 | Closed | Valdosta | Latoya Mendoza | Incident | P3 | Service bay Wi-Fi dropped | Restarted access point, back |
| HD-26-4128 | 2026-11-20 10:54 | 2026-11-20 13:52 | Closed | Waycross | Waycross Store Office | Service request | P4 | Voicemail greeting for holiday hours | Recorded and loaded |
| HD-26-4129 | 2026-11-20 11:20 | 2026-11-20 11:58 | Closed | Valdosta | Andrea Wagner | Service request | P4 | Add bookkeeper to AP mailbox | Added, approved by Andrea |
| HD-26-4130 | 2026-11-20 12:24 | 2026-11-20 13:22 | Closed | Live Oak | Live Oak Store Office | Incident | P4 | Clock on wall display wrong | Time zone was set to Central |
| HD-26-4131 | 2026-11-20 12:50 | 2026-11-20 13:39 | Closed | Moultrie | Joe Fontenot | Incident | P4 | Laptop battery runs down fast | Battery report printed, told to keep charger handy |
| HD-26-4132 | 2026-11-20 13:54 | 2026-11-20 16:24 | Closed | Tifton | Tifton Parts Counter | Service request | P4 | Change name on counter login | Display name updated |
| HD-26-4133 | 2026-11-20 14:37 | 2026-11-20 15:27 | Closed | Valdosta | Valdosta Parts Counter | Incident | P4 | Headset crackles | Replaced |
| HD-26-4134 | 2026-11-20 15:19 | 2026-11-20 16:15 | Closed | Valdosta | Gloria Rivera | Incident | P3 | Fax to email not arriving | Mailbox was full, cleaned up |
| HD-26-4135 | 2026-11-20 16:19 | 2026-11-20 17:09 | Closed | Marianna | Marianna Sales | Incident | P3 | Cannot open CAD file from customer | Viewer installed |
| HD-26-4136 | 2026-11-20 16:56 | 2026-11-20 17:23 | Closed | Waycross | Waycross Sales | Service request | P4 | Business card email signature | Signature template sent |
| HD-26-4137 | 2026-11-23 07:41 | 2026-11-23 08:24 | Closed | Moultrie | Moultrie Service | Incident | P4 | Phone shows wrong name | Directory entry corrected |
| HD-26-4138 | 2026-11-23 08:36 | 2026-11-23 10:42 | Closed | Tifton | Tifton Store Office | Service request | P4 | Two extra chairs showing in room calendar | Room list corrected |
| HD-26-4139 | 2026-11-23 09:15 | 2026-11-24 11:30 | Closed | Waycross | Waycross Store Office | Incident | P4 | Office computer very slow to start | Cleared temp files, removed old toolbar |
| HD-26-4140 | 2026-11-23 10:23 | 2026-11-23 10:34 | Closed | Valdosta | Latoya Mendoza | Incident | P4 | Printer in service prints garbage | Driver reinstalled |
| HD-26-4141 | 2026-11-23 12:34 | 2026-11-23 13:35 | Closed | Live Oak | Live Oak Parts Counter | Incident | P3 | Scanner gun dead | Battery contacts cleaned |
| HD-26-4142 | 2026-11-23 13:57 | 2026-11-23 15:02 | Closed | Valdosta | Andrea Wagner | Incident | P4 | Bank token not recognized | Moved to a different USB port |
| HD-26-4143 | 2026-11-23 15:24 | 2026-11-23 16:58 | Closed | Marianna | Marianna Store Office | Service request | P4 | Toner for office printer | Sent from Valdosta |
| HD-26-4144 | 2026-11-24 07:41 | 2026-11-24 08:29 | Closed | Moultrie | Moultrie Parts Counter | Incident | P4 | Parts catalog wants a new sign-in | Vendor reset the account |
| HD-26-4145 | 2026-11-24 09:27 | 2026-11-24 10:17 | Closed | Valdosta | Valdosta Service | Service request | P4 | Extra power strip at tablet cart | Delivered |
| HD-26-4146 | 2026-11-24 11:05 | 2026-11-24 11:49 | Closed | Waycross | Waycross Parts Counter | Incident | P3 | Receipt logo missing | Logo loaded again |
| HD-26-4147 | 2026-11-24 12:16 | 2026-11-24 12:52 | Closed | Tifton | Tifton Sales | Incident | P3 | Email stuck in outbox | Attachment over size limit, sent by link |
| HD-26-4148 | 2026-11-24 13:20 | 2026-11-24 16:30 | Closed | Valdosta | Cheryl Haddad | Service request | P4 | Share Q3 folder with store managers | Shared read only |
| HD-26-4149 | 2026-11-24 15:26 | 2026-11-24 15:57 | Closed | Live Oak | Live Oak Service | Incident | P4 | DMS says seat in use | Old session ended |
| HD-26-4150 | 2026-11-24 17:11 | 2026-11-24 17:26 | Closed | Valdosta | Gloria Rivera | Service request | P4 | Shared calendar for holiday schedule | Created |
| HD-26-4151 | 2026-11-25 08:47 | 2026-11-25 09:06 | Closed | Marianna | Marianna Parts Counter | Incident | P3 | Label printer feeds three labels at a time | Media calibrated |
| HD-26-4152 | 2026-11-25 10:28 | 2026-11-25 10:58 | Closed | Moultrie | Moultrie Store Office | Incident | P4 | Camera 6 black | Connector reseated |

… (35 more rows in the original file)

## log\_pull\_1203-1209\_utc.txt

[Open the file](inputs/log_pull_1203-1209_utc.txt) · text, 39 KB

```
# Central log server OTT-LOG1, pulled 2026-12-09 20:58 UTC by wzhou
# Timestamps are UTC. WAY-RTR1 and WAY-SW1 lines for 12/7 were copied from the devices' own buffers.
# Devices: switches, access points, routers, DHCP, monitoring. Filter: notice and above.
2026-12-03T03:33:25Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2026-12-03T03:33:30Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2026-12-03T03:52:45Z MOU-AP1      radio1: client roamed, rssi -61
2026-12-03T04:12:46Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to down
2026-12-03T04:12:51Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up
2026-12-03T04:30:00Z OTT-FS1      Volume shadow copy created on D:
2026-12-03T04:44:22Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to down
2026-12-03T04:44:27Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to up
2026-12-03T04:45:39Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to down
2026-12-03T04:45:48Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
2026-12-03T05:00:12Z OTT-DC2      DHCP: scope 10.2.10.0 is 100 percent full, 0 addresses available
2026-12-03T06:02:42Z VLD-BKP1     config backup MRN-SW1 completed, no changes
2026-12-03T06:03:16Z VLD-BKP1     config backup VLD-SW1 completed, 1 file saved
2026-12-03T06:04:25Z VLD-BKP1     config backup MOU-SW1 completed, no changes
2026-12-03T06:05:41Z VLD-BKP1     config backup LOK-SW1 completed, 1 file saved
2026-12-03T06:06:42Z VLD-BKP1     config backup TIF-SW1 completed, no changes
2026-12-03T06:06:47Z VLD-BKP1     config backup WAY-SW1 completed, no changes
2026-12-03T07:25:49Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-03T07:25:52Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-03T08:00:04Z VLD-AP-PRT1  radio1: scheduled auto-channel run, channel 36 -> 36 (80 MHz)
2026-12-03T08:00:04Z MOU-AP1      radio1: scheduled auto-channel run, channel 157 -> 157 (80 MHz)
2026-12-03T08:00:04Z LOK-AP1      radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-03T08:00:04Z MRN-AP1      radio1: scheduled auto-channel run, channel 44 -> 44 (80 MHz)
2026-12-03T08:00:05Z VLD-AP-OFC1  radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-03T08:00:05Z TIF-AP1      radio1: scheduled auto-channel run, channel 40 -> 40 (80 MHz)
2026-12-03T08:00:07Z VLD-AP-SVC1  radio1: scheduled auto-channel run, channel 149 -> 52 (80 MHz)
2026-12-03T09:14:31Z MOU-AP1      radio1: client roamed, rssi -75
2026-12-03T09:22:31Z MOU-AP1      radio0: client roamed, rssi -64
2026-12-03T09:55:08Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-12-03T09:55:17Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-12-03T11:40:05Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to down
2026-12-03T11:40:09Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to up
2026-12-03T13:45:30Z OTT-DC2      DHCP: scope 10.2.10.0 range changed 10.2.10.50-10.2.10.200 -> 10.2.10.50-10.2.10.240 by wzhou
2026-12-03T14:28:03Z MOU-AP1      radio0: client roamed, rssi -63
2026-12-03T14:47:59Z VLD-AP-OFC1  radio1: client roamed, rssi -77
2026-12-03T14:58:20Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
2026-12-03T15:11:44Z MOU-SW1      %SYS-5-CONFIG_I: Configured from console by wzhou on vty0 (10.1.10.31)
2026-12-03T15:15:06Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
2026-12-03T15:22:41Z VLD-AP-SVC1  radio1: DFS event, channel 52 (5260 MHz) vacated
2026-12-03T15:22:42Z VLD-AP-SVC1  radio1: 14 clients disassociated, reason=channel change
2026-12-03T15:22:43Z VLD-AP-SVC1  radio1: channel 52 -> 132, availability check 60 s
2026-12-03T15:23:45Z VLD-AP-SVC1  radio1: channel 132 available, beaconing
2026-12-03T15:24:09Z VLD-AP-SVC1  radio1: 12 clients associated
2026-12-03T15:25:00Z OTT-NMS1     ALARM raised: MOU-SW1 Gi1/0/24 input error rate 3.8 percent (limit 0.1)
2026-12-03T15:41:02Z VLD-AP-SVC1  system: reboot requested by earnold
2026-12-03T15:42:38Z VLD-AP-SVC1  system: start up complete, radio1 channel 44
2026-12-03T16:32:52Z MRN-AP1      radio0: client roamed, rssi -79
2026-12-03T16:52:17Z LOK-AP1      radio1: client roamed, rssi -77
2026-12-03T16:58:47Z VLD-FW1      VPN: user session closed, duration 121 min
2026-12-03T18:35:43Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to down
2026-12-03T18:35:51Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to up
2026-12-03T18:45:00Z VLD-AP-PRT1  radio1: client roamed, rssi -65
2026-12-03T19:45:19Z VLD-AP-OFC1  radio1: client roamed, rssi -76
2026-12-03T20:09:58Z MOU-AP1      radio1: client roamed, rssi -68
2026-12-03T20:53:23Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-03T20:53:31Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-03T20:55:12Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to down
2026-12-03T20:55:17Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to up
2026-12-03T20:59:53Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to down
2026-12-03T20:59:59Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to up
2026-12-03T22:04:30Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to down
2026-12-03T22:04:33Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up
2026-12-03T22:14:40Z OTT-DC2      DHCP: 10.2.10.210 declined by client, marked BAD_ADDRESS
2026-12-03T23:36:29Z TIF-AP1      radio0: client roamed, rssi -67
2026-12-03T23:58:56Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-12-03T23:59:05Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-12-04T00:00:39Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to down
2026-12-04T00:00:44Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to up
2026-12-04T00:25:55Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-04T00:26:04Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-04T01:19:51Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-04T01:19:55Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-04T01:39:59Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to down
2026-12-04T01:40:06Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to up
2026-12-04T01:42:39Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-04T01:42:43Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-04T02:42:13Z VLD-FW1      VPN: user session closed, duration 164 min
2026-12-04T03:19:55Z VLD-AP-OFC1  radio1: client roamed, rssi -68
2026-12-04T03:47:38Z VLD-FW1      VPN: user session closed, duration 61 min
2026-12-04T04:30:00Z OTT-FS1      Volume shadow copy created on D:
2026-12-04T04:50:22Z MOU-AP1      radio1: client roamed, rssi -65
2026-12-04T06:02:06Z VLD-BKP1     config backup TIF-SW1 completed, no changes
2026-12-04T06:02:42Z VLD-BKP1     config backup MOU-SW1 completed, no changes
2026-12-04T06:06:01Z VLD-BKP1     config backup WAY-SW1 completed, no changes
2026-12-04T06:06:13Z VLD-BKP1     config backup MRN-SW1 completed, 1 file saved
2026-12-04T06:07:05Z VLD-BKP1     config backup LOK-SW1 completed, 1 file saved
2026-12-04T06:07:39Z VLD-BKP1     config backup VLD-SW1 completed, 1 file saved
2026-12-04T08:00:02Z VLD-AP-OFC1  radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-04T08:00:04Z TIF-AP1      radio1: scheduled auto-channel run, channel 40 -> 40 (80 MHz)
2026-12-04T08:00:05Z LOK-AP1      radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-04T08:00:06Z VLD-AP-SVC1  radio1: scheduled auto-channel run, channel 44 -> 100 (80 MHz)
2026-12-04T08:00:06Z MRN-AP1      radio1: scheduled auto-channel run, channel 44 -> 44 (80 MHz)
2026-12-04T08:00:07Z VLD-AP-PRT1  radio1: scheduled auto-channel run, channel 36 -> 36 (80 MHz)
2026-12-04T08:00:09Z MOU-AP1      radio1: scheduled auto-channel run, channel 157 -> 157 (80 MHz)
2026-12-04T10:51:40Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to down
2026-12-04T10:51:46Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to up
2026-12-04T11:50:23Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to down
2026-12-04T11:50:30Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to up
2026-12-04T12:17:14Z TIF-AP2      radio1: client roamed, rssi -72
2026-12-04T13:00:00Z OTT-NMS1     ALARM still active: MOU-SW1 Gi1/0/24 input error rate 3.2 percent (limit 0.1)
2026-12-04T14:26:56Z TIF-AP2      radio0: client roamed, rssi -67
2026-12-04T14:31:41Z VLD-FW1      VPN: user session opened, duration 183 min
2026-12-04T19:06:12Z VLD-AP-SVC1  radio1: DFS event, channel 100 (5500 MHz) vacated
2026-12-04T19:06:13Z VLD-AP-SVC1  radio1: 13 clients disassociated, reason=channel change
2026-12-04T19:06:14Z VLD-AP-SVC1  radio1: channel 100 -> 52, availability check 60 s
2026-12-04T19:07:16Z VLD-AP-SVC1  radio1: channel 52 available, beaconing
2026-12-04T19:07:52Z VLD-AP-SVC1  radio1: 11 clients associated
2026-12-04T19:15:20Z VLD-AP-SVC1  system: reboot requested by earnold
2026-12-04T19:16:56Z VLD-AP-SVC1  system: start up complete, radio1 channel 149
2026-12-04T19:28:05Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to down
2026-12-04T19:28:12Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to up
2026-12-04T20:47:35Z VLD-FW1      VPN: user session opened, duration 159 min
2026-12-04T20:55:42Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to down
2026-12-04T20:55:49Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to up
2026-12-04T21:11:26Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
2026-12-04T21:11:29Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
2026-12-04T21:50:30Z VLD-AP-OFC1  radio0: client roamed, rssi -66
2026-12-04T22:21:05Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-12-04T22:21:14Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-12-04T22:40:06Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-12-04T22:40:09Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-12-04T22:43:00Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2026-12-04T22:43:05Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2026-12-04T22:56:14Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-12-04T22:56:18Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-12-04T23:50:31Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to down
2026-12-04T23:50:35Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to up
2026-12-05T01:46:58Z TIF-AP2      radio0: client roamed, rssi -63
2026-12-05T01:52:54Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to down
2026-12-05T01:52:57Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to up
2026-12-05T02:24:39Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/15, changed state to down
2026-12-05T02:24:47Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/15, changed state to up
2026-12-05T02:50:42Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to down
2026-12-05T02:50:46Z TIF-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to up
2026-12-05T04:30:00Z OTT-FS1      Volume shadow copy created on D:
2026-12-05T04:36:39Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2026-12-05T04:36:42Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2026-12-05T05:16:31Z VLD-FW1      VPN: user session closed, duration 180 min
2026-12-05T05:44:37Z VLD-AP-OFC1  radio1: client roamed, rssi -65
2026-12-05T06:02:07Z VLD-BKP1     config backup VLD-SW1 completed, 1 file saved
2026-12-05T06:03:17Z VLD-BKP1     config backup MRN-SW1 completed, no changes
2026-12-05T06:05:01Z VLD-BKP1     config backup MOU-SW1 completed, 1 file saved
2026-12-05T06:06:26Z VLD-BKP1     config backup LOK-SW1 completed, 1 file saved
2026-12-05T06:07:29Z VLD-BKP1     config backup WAY-SW1 completed, no changes
2026-12-05T06:07:57Z VLD-BKP1     config backup TIF-SW1 completed, no changes
2026-12-05T06:09:57Z TIF-AP1      radio1: client roamed, rssi -75
2026-12-05T06:14:20Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-05T06:14:25Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-05T06:50:42Z TIF-AP2      radio1: client roamed, rssi -71
2026-12-05T08:00:02Z LOK-AP1      radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-05T08:00:02Z MRN-AP1      radio1: scheduled auto-channel run, channel 44 -> 44 (80 MHz)
2026-12-05T08:00:03Z VLD-AP-OFC1  radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-05T08:00:03Z TIF-AP1      radio1: scheduled auto-channel run, channel 40 -> 40 (80 MHz)
2026-12-05T08:00:04Z VLD-AP-SVC1  radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-05T08:00:07Z MOU-AP1      radio1: scheduled auto-channel run, channel 157 -> 157 (80 MHz)
2026-12-05T08:00:08Z VLD-AP-PRT1  radio1: scheduled auto-channel run, channel 36 -> 36 (80 MHz)
2026-12-05T08:16:14Z VLD-AP-PRT1  radio1: client roamed, rssi -62
2026-12-05T08:17:46Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
2026-12-05T08:17:51Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
2026-12-05T08:41:55Z TIF-AP2      radio1: client roamed, rssi -73
2026-12-05T08:55:26Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to down
2026-12-05T08:55:31Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to up
2026-12-05T08:58:15Z TIF-AP1      radio0: client roamed, rssi -78
2026-12-05T10:21:06Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to down
2026-12-05T10:21:10Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to up
2026-12-05T11:42:28Z VLD-AP-OFC1  radio0: client roamed, rssi -74
2026-12-05T13:00:00Z OTT-NMS1     ALARM still active: MOU-SW1 Gi1/0/24 input error rate 2.5 percent (limit 0.1)
2026-12-05T13:10:24Z VLD-FW1      VPN: user session closed, duration 92 min
2026-12-05T14:03:11Z OTT-DC2      DHCP: 10.2.10.218 declined by client, marked BAD_ADDRESS
2026-12-05T14:14:10Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-12-05T14:14:18Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-12-05T14:29:54Z TIF-AP2      radio0: client roamed, rssi -69
2026-12-05T14:39:27Z TIF-AP1      radio0: client roamed, rssi -73
2026-12-05T16:25:29Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to down
2026-12-05T16:25:32Z VLD-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to up
2026-12-05T17:15:51Z VLD-FW1      VPN: user session closed, duration 147 min
2026-12-05T17:23:30Z LOK-AP1      radio1: client roamed, rssi -61
2026-12-05T17:28:06Z VLD-FW1      VPN: user session opened, duration 114 min
2026-12-05T18:31:07Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to down
2026-12-05T18:31:16Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to up
2026-12-05T20:35:20Z LOK-AP1      radio1: client roamed, rssi -75
2026-12-05T20:43:57Z TIF-AP1      radio1: client roamed, rssi -61
2026-12-05T21:05:30Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to down
2026-12-05T21:05:37Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to up
2026-12-05T21:07:46Z VLD-FW1      VPN: user session closed, duration 89 min
2026-12-06T01:21:34Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to down
2026-12-06T01:21:39Z WAY-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to up
2026-12-06T01:32:44Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to down
2026-12-06T01:32:52Z MRN-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/19, changed state to up
2026-12-06T03:14:42Z TIF-AP2      radio1: client roamed, rssi -77
2026-12-06T03:32:34Z MRN-AP1      radio0: client roamed, rssi -68
2026-12-06T04:30:00Z OTT-FS1      Volume shadow copy created on D:
2026-12-06T04:59:26Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to down
2026-12-06T04:59:30Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up
2026-12-06T05:01:04Z VLD-AP-OFC1  radio1: client roamed, rssi -65
2026-12-06T05:20:41Z MRN-AP1      radio1: client roamed, rssi -62
2026-12-06T06:02:17Z VLD-BKP1     config backup TIF-SW1 completed, no changes
2026-12-06T06:02:27Z VLD-BKP1     config backup VLD-SW1 completed, no changes
2026-12-06T06:03:08Z VLD-BKP1     config backup WAY-SW1 completed, no changes
2026-12-06T06:07:20Z VLD-BKP1     config backup MRN-SW1 completed, 1 file saved
2026-12-06T06:07:31Z VLD-BKP1     config backup MOU-SW1 completed, no changes
2026-12-06T06:08:06Z VLD-BKP1     config backup LOK-SW1 completed, no changes
2026-12-06T06:16:17Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2026-12-06T06:16:26Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2026-12-06T06:31:32Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to down
2026-12-06T06:31:38Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to up
2026-12-06T06:54:39Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to down
2026-12-06T06:54:46Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to up
2026-12-06T07:20:29Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to down
2026-12-06T07:20:33Z LOK-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
2026-12-06T07:44:01Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to down
2026-12-06T07:44:10Z MOU-SW1      %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
2026-12-06T08:00:01Z MRN-AP1      radio1: scheduled auto-channel run, channel 44 -> 44 (80 MHz)
2026-12-06T08:00:02Z VLD-AP-OFC1  radio1: scheduled auto-channel run, channel 149 -> 149 (80 MHz)
2026-12-06T08:00:03Z VLD-AP-SVC1  radio1: scheduled auto-channel run, channel 149 -> 44 (80 MHz)
2026-12-06T08:00:03Z MOU-AP1      radio1: scheduled auto-channel run, channel 157 -> 157 (80 MHz)
2026-12-06T08:00:04Z TIF-AP1      radio1: scheduled auto-channel run, channel 40 -> 40 (80 MHz)

… (the rest is in the original file)
```

## phone\_and\_walkup\_log\_emma.pdf

[Open the file](inputs/phone_and_walkup_log_emma.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Phone and walk-up log while HelpHarbor is moving
Emma, ext. 1150, from Thursday 12/3. Times are our time.
Date
Time
Who
What they said
What I did
Done
12/3
7:52
Andrea W.
Locked out of her computer
Unlocked 7:58. She's in.
x
12/3
7:55
Tifton parts (called back)
3 computers no internet, number starts 169
Told William
x
12/3
8:10
Tifton service
Tablets join the Wi-Fi but nothing loads
Same thing as parts. William fixed, back 8:50
x
12/3
1:20
Joe F., Moultrie
Whole store crawling since around 10 this
morning. DMS and everything
Told William
William
12/3
4:25
Moultrie parts (called back)
Phones breaking up. Could hear it myself
Told William
William
12/4
7:47
Andrea W.
Locked out again
Unlocked 7:51
x
12/4
8:20
Tifton parts
Label printer offline
Had them turn it off and on. Printed at 8:35
x
12/4
9:50
Live Oak service
The new phone still doesn't ring when the group
rings. Same as Wednesday
It had been added to the wrong group. Moved it, test call
rang 10:30
x
12/4
2:08
Latoya
Service bay Wi-Fi out
Restarted the access point 2:15, back
x
12/4
3:35
Joe F. (called him)
His email about the locked spreadsheet
Closed the stuck session on the file server 3:50
x
12/7
8:41
Andrea W.
Her voicemail, locked out
Unlocked while on the phone
x
12/7
8:50
Tifton parts
Label printer again
Walked them through a new network cable. Printing 8:55
x
12/7
9:15
Melissa, Marianna
DMS won't let her in
Waycross outage, see chat. Closed it with Waycross
x
12/7
10:40
Marianna parts (called
them)
Barcode gun doesn't hit Enter
Had them scan the "add Enter" code in the front of the
manual. Works 10:55
x
12/7
11:30
Latoya
Diagnostic laptop
Gave her the spare, OTT-20533. Tech is working again.
Old one boxed for Agritek
x
12/7
1:45
Gloria, new hire Waycross
Form sent to TracLine. Laptop with William
x
12/8
7:49
Andrea W.
Locked out AGAIN
Unlocked 7:53
x
12/8
9:10
Tifton office (called back)
Copier won't scan, "check network"
Called Azalea City Business Systems. Their tech comes
Thursday 12/10, $145 trip charge, ref AC-5518
waiting
12/8
10:30
Waycross office
Office computer takes forever to start. Says it's like
before Thanksgiving
Remoted in, turned off six startup programs. She
restarted, much better 11:10
x

--- page 2 of 2 ---
Date
Time
Who
What they said
What I did
Done
12/8
11:20
Tifton parts
Receipt printer feeding blank paper
Paper roll was in backwards. Good at 11:27
x
12/8
1:30
Cheryl, walked up
Screen in Conference B won't show her laptop.
Meeting 2:30
William
x 2:25
12/8
2:15
Waycross parts
Forgot voicemail PIN
Reset to 4471, she got in 2:20
x
12/8
3:05
Tifton service
Dropped a tablet (TAB04), corner is cracked, still
works
Check warranty and call them back
12/9
8:10
Valdosta parts (called back)
Card machine 2 no connection
Restarted it and reseated the cable. Test sale went
through 8:20
x
12/9
9:30
Andrea W., walked up
Not locked out today!
Guess it finally took
x
12/9
2:00
Andrea W.
MICR toner came
Put it in the check printer. Test check good, she's happy
x
```

## teams\_it\_help\_channel\_export.json

[Open the file](inputs/teams_it_help_channel_export.json) · JSON data, 10 KB

```
{
 "channel": "IT Help",
 "team": "Okapilco Tractor & Turf",
 "exported": "2026-12-10T12:31:08Z",
 "messages": [
  {
   "id": 1000,
   "createdDateTime": "2026-12-03T12:58:29Z",
   "from": "Tifton Store Office",
   "body": "Morning! About half of us can't get online. Computers at the parts counter and the tablets in the shop. The rest of us in the office are fine. Yesterday's customer appreciation lunch was packed, easily 90 people. Glad we put the Wi-Fi sign on the counter, everybody was on their phones looking up the new compacts."
  },
  {
   "id": 1001,
   "createdDateTime": "2026-12-03T13:02:04Z",
   "from": "Emma Arnold",
   "body": "Hi Tifton, just talked to your parts counter. William's looking."
  },
  {
   "id": 1002,
   "createdDateTime": "2026-12-03T13:46:05Z",
   "from": "William Zhou",
   "body": "Tifton address pool was full, 151 of 151 in use. I opened the top of the range up to .240. Try again please"
  },
  {
   "id": 1003,
   "createdDateTime": "2026-12-03T13:52:17Z",
   "from": "Tifton Store Office",
   "body": "We're all back up, thank you!!"
  },
  {
   "id": 1004,
   "createdDateTime": "2026-12-03T15:24:30Z",
   "from": "Latoya Mendoza",
   "body": "Wi-Fi in the service bay just dropped all the tablets. Again."
  },
  {
   "id": 1005,
   "createdDateTime": "2026-12-03T15:31:44Z",
   "from": "Emma Arnold",
   "body": "On it, Latoya"
  },
  {
   "id": 1006,
   "createdDateTime": "2026-12-03T15:42:42Z",
   "from": "Emma Arnold",
   "body": "Restarted the service bay access point, should be coming back now"
  },
  {
   "id": 1007,
   "createdDateTime": "2026-12-03T15:46:04Z",
   "from": "Latoya Mendoza",
   "body": "Yep, they're back. Thanks"
  },
  {
   "id": 1008,
   "createdDateTime": "2026-12-03T16:02:03Z",
   "from": "William Zhou",
   "body": "FYI Pinewire finished swapping the handoff box at Moultrie about 10:15"
  },
  {
   "id": 1009,
   "createdDateTime": "2026-12-03T18:24:46Z",
   "from": "Emma Arnold",
   "body": "William, Joe in Moultrie says everything is crawling"
  },
  {
   "id": 1010,
   "createdDateTime": "2026-12-03T18:41:44Z",
   "from": "William Zhou",
   "body": "Opening a case with Pinewire, PW-117902"
  },
  {
   "id": 1011,
   "createdDateTime": "2026-12-03T21:27:19Z",
   "from": "Emma Arnold",
   "body": "Moultrie parts phones are breaking up too, I told them you're on it"
  },
  {
   "id": 1012,
   "createdDateTime": "2026-12-04T14:06:41Z",
   "from": "William Zhou",
   "body": "I'm on with Cheryl about the VPN"
  },
  {
   "id": 1013,
   "createdDateTime": "2026-12-04T17:10:36Z",
   "from": "Emma Arnold",
   "body": "Barbecue's here, break room"
  },
  {
   "id": 1014,
   "createdDateTime": "2026-12-04T17:11:43Z",
   "from": "Regina Pena",
   "body": "Bless you"
  },
  {
   "id": 1015,
   "createdDateTime": "2026-12-04T19:17:28Z",
   "from": "Emma Arnold",
   "body": "Service bay access point restarted again, 2:15"
  },
  {
   "id": 1016,
   "createdDateTime": "2026-12-04T19:30:18Z",
   "from": "William Zhou",
   "body": "Latoya, is bay 4 running the welder when this happens? Could be interference"
  },
  {
   "id": 1017,
   "createdDateTime": "2026-12-04T19:36:45Z",
   "from": "Latoya Mendoza",
   "body": "Bay 4 usually is, yes"
  },
  {
   "id": 1018,
   "createdDateTime": "2026-12-04T20:48:24Z",
   "from": "William Zhou",
   "body": "Pinewire says the Moultrie circuit is clean, no fault found. I'll look at our end Tuesday when I'm up there"
  },
  {
   "id": 1019,
   "createdDateTime": "2026-12-07T13:05:42Z",
   "from": "Tifton Parts Counter",
   "body": "Good morning, label printer at parts is offline again"
  },
  {
   "id": 1020,
   "createdDateTime": "2026-12-07T13:06:22Z",
   "from": "Waycross Parts Counter",
   "body": "WHOLE STORE DOWN in Waycross. No internet no phones. I'm on my cell"
  },
  {
   "id": 1021,
   "createdDateTime": "2026-12-07T13:09:01Z",
   "from": "Emma Arnold",
   "body": "Waycross, I've got you. Calling your cell now"
  },
  {
   "id": 1022,
   "createdDateTime": "2026-12-07T13:19:29Z",
   "from": "Emma Arnold",
   "body": "Tifton parts, I'll be with you in a bit, Waycross is down"
  },
  {
   "id": 1023,
   "createdDateTime": "2026-12-07T13:29:22Z",
   "from": "Emma Arnold",
   "body": "Having Waycross power cycle their router"
  },
  {
   "id": 1024,
   "createdDateTime": "2026-12-07T13:33:10Z",
   "from": "Waycross Parts Counter",
   "body": "Unplugged it and plugged it back. Had to pull a couple of cables out of the way to get to it"
  },
  {
   "id": 1025,
   "createdDateTime": "2026-12-07T13:53:39Z",
   "from": "Waycross Parts Counter",
   "body": "WE'RE BACK! Phones and everything, came up right about ten till"
  },
  {
   "id": 1026,
   "createdDateTime": "2026-12-07T13:54:07Z",
   "from": "Emma Arnold",
   "body": "Yay! The reboot did it"
  },
  {
   "id": 1027,
   "createdDateTime": "2026-12-07T14:02:31Z",
   "from": "Joe Fontenot",
   "body": "Moultrie is still slow, y'all. Day three"
  },
  {
   "id": 1028,
   "createdDateTime": "2026-12-07T14:06:03Z",
   "from": "William Zhou",
   "body": "Haven't forgotten you Joe. I'll be there tomorrow evening after close"
  },
  {
   "id": 1029,
   "createdDateTime": "2026-12-07T14:12:13Z",
   "from": "Melissa Fernandez",
   "body": "Good morning! I can't sign in to the DMS. It says there is a time and/or date difference between the client and server. I've been trying since I got in and it's 8:10 here now. Everybody else in the store is in fine"
  },
  {
   "id": 1030,
   "createdDateTime": "2026-12-07T14:15:49Z",
   "from": "Emma Arnold",
   "body": "Hey Melissa, Waycross had an outage so the DMS is probably still settling down. Give it a bit. I'll put you on that one"
  },
  {
   "id": 1031,
   "createdDateTime": "2026-12-07T14:20:18Z",
   "from": "Tifton Store Office",
   "body": "Not sure who to ask. The heat is out in the parts office, it's 58 degrees in there"
  },
  {
   "id": 1032,
   "createdDateTime": "2026-12-07T14:31:08Z",
   "from": "Emma Arnold",
   "body": "Brr! That one's not IT but I just passed it to the facilities line for you, they said they'll call you"
  },
  {
   "id": 1033,
   "createdDateTime": "2026-12-07T16:05:47Z",
   "from": "William Zhou",
   "body": "Gloria, looking at the payroll site block now"
  },
  {
   "id": 1034,
   "createdDateTime": "2026-12-07T16:20:15Z",
   "from": "William Zhou",
   "body": "Gloria, the new payroll address is allowed. Refresh and try"
  },
  {
   "id": 1035,
   "createdDateTime": "2026-12-07T18:02:25Z",
   "from": "Emma Arnold",
   "body": "Andrea, your AP 2026 shortcut is back on your desktop"
  },
  {
   "id": 1036,
   "createdDateTime": "2026-12-07T19:41:25Z",
   "from": "William Zhou",
   "body": "Melissa's in. The clock on her PC was 9 minutes slow, I synced it. Asked her to leave it on tonight so it can take updates"
  },
  {
   "id": 1037,
   "createdDateTime": "2026-12-08T14:06:31Z",
   "from": "William Zhou",
   "body": "Tifton label printer: cleared the queue and sent a test label at 9:05, it printed"
  },
  {
   "id": 1038,
   "createdDateTime": "2026-12-08T14:15:05Z",
   "from": "William Zhou",
   "body": "Andrea's lockouts. Domain controller has four 4740 events, 12/3, 12/4, 12/7 and 12/8, all within a minute of 7:45 and all with Caller Computer Name VLD-CONFB. Weird. Will look when I get a minute"
  },
  {
   "id": 1039,
   "createdDateTime": "2026-12-08T14:18:10Z",
   "from": "Emma Arnold",
   "body": "I already unlocked her this morning, she's good"
  },
  {
   "id": 1040,
   "createdDateTime": "2026-12-08T14:43:28Z",
   "from": "Latoya Mendoza",
   "body": "Service bay Wi-Fi is out again"
  },
  {
   "id": 1041,
   "createdDateTime": "2026-12-08T14:50:25Z",
   "from": "William Zhou",
   "body": "Is it the welder?"
  },
  {
   "id": 1042,
   "createdDateTime": "2026-12-08T14:52:35Z",
   "from": "Latoya Mendoza",
   "body": "Not this time. The welder has been in pieces waiting on a part since Monday morning"
  },
  {
   "id": 1043,
   "createdDateTime": "2026-12-08T14:58:17Z",
   "from": "William Zhou",
   "body": "Huh. Is it back?"
  },
  {
   "id": 1044,
   "createdDateTime": "2026-12-08T14:59:08Z",
   "from": "Latoya Mendoza",
   "body": "Yes, came back by itself after a minute or two"
  },
  {
   "id": 1045,
   "createdDateTime": "2026-12-08T16:00:27Z",
   "from": "Joe Fontenot",
   "body": "Any chance of a new laptop before year end? Mine is six years old and the battery lasts about 20 minutes"
  },
  {
   "id": 1046,
   "createdDateTime": "2026-12-08T16:10:35Z",
   "from": "Emma Arnold",
   "body": "I'll get a quote, Joe. Regina has to approve it, so I'll send it her way"
  },
  {
   "id": 1047,
   "createdDateTime": "2026-12-08T18:16:17Z",
   "from": "William Zhou",
   "body": "Live Oak handoff swap is done too. All good"
  },
  {
   "id": 1048,
   "createdDateTime": "2026-12-08T23:21:45Z",
   "from": "William Zhou",
   "body": "Moultrie's fixed. Swapped the patch cable to the handoff, errors are gone"
  },
  {
   "id": 1049,
   "createdDateTime": "2026-12-09T13:15:26Z",
   "from": "Joe Fontenot",
   "body": "Night and day in Moultrie this morning. Everything's fast. Nobody has griped about the phones yet today either"
  },
  {
   "id": 1050,
   "createdDateTime": "2026-12-09T13:31:22Z",
   "from": "William Zhou",
   "body": "Good deal. Bad cable"
  },
  {
   "id": 1051,
   "createdDateTime": "2026-12-09T16:24:43Z",
   "from": "Emma Arnold",
   "body": "Latoya, I'm restarting the service bay access point"
  },
  {
   "id": 1052,
   "createdDateTime": "2026-12-09T16:33:24Z",
   "from": "Emma Arnold",
   "body": "It's back"
  },
  {
   "id": 1053,
   "createdDateTime": "2026-12-09T20:05:14Z",
   "from": "Cheryl Haddad",
   "body": "How are we looking on the list from this past week? Managers are asking me"
  },
  {
   "id": 1054,
   "createdDateTime": "2026-12-09T20:20:09Z",
   "from": "Emma Arnold",
   "body": "Really good! I think everything's closed except Latoya's laptop and the copier in Tifton"
  },
  {
   "id": 1055,
   "createdDateTime": "2026-12-09T20:21:05Z",
   "from": "Cheryl Haddad",
   "body": "Love it"
  },
  {
   "id": 1056,
   "createdDateTime": "2026-12-09T21:04:11Z",
   "from": "William Zhou",
   "body": "Saved the Tifton lease list and the log pull in the folder, Regina"
  },
  {
   "id": 1057,
   "createdDateTime": "2026-12-09T22:12:09Z",
   "from": "William Zhou",
   "body": "I'm off from tomorrow till the 21st. Deer season"
  },
  {
   "id": 1058,
   "createdDateTime": "2026-12-09T22:14:14Z",
   "from": "Emma Arnold",
   "body": "And I'm in class in Macon tomorrow through Tuesday"
  }
 ]
}
```

## tifton\_dhcp\_leases\_20261209.csv

[Open the file](inputs/tifton_dhcp_leases_20261209.csv) · CSV table, 13 KB

| IPAddress | ScopeId | ClientId | HostName | AddressState | LeaseExpiryTime |
|---|---|---|---|---|---|
| 10.2.10.50 | 10.2.10.0 | ea-82-2b-53-52-5a | iPhone | Active | 12/17/2026 08:47:31 |
| 10.2.10.51 | 10.2.10.0 | 00-30-de-1f-fc-7f | TIF-HOSECRIMP | Active | 12/17/2026 12:41:54 |
| 10.2.10.52 | 10.2.10.0 | 54-bf-64-90-ac-97 | TIF-TAB06 | Active | 12/17/2026 12:14:06 |
| 10.2.10.53 | 10.2.10.0 | a4-bb-6d-fe-80-d4 | TIF-PC15 | Active | 12/17/2026 14:22:21 |
| 10.2.10.54 | 10.2.10.0 | 3e-2e-82-8b-ae-a6 | Pixel-8 | Active | 12/17/2026 09:02:25 |
| 10.2.10.55 | 10.2.10.0 | 6e-9a-37-12-ef-39 | iPhone | Active | 12/17/2026 08:26:44 |
| 10.2.10.56 | 10.2.10.0 | 80-5e-c0-6f-aa-96 | TIF-PH-2114 | Active | 12/17/2026 14:13:27 |
| 10.2.10.57 | 10.2.10.0 | a4-bb-6d-63-12-d4 | TIF-PC04 | Active | 12/17/2026 08:58:04 |
| 10.2.10.58 | 10.2.10.0 | 0a-c9-2a-98-92-c6 | iPhone | Active | 12/17/2026 08:36:39 |
| 10.2.10.59 | 10.2.10.0 | 80-5e-c0-48-8f-d9 | TIF-PH-2111 | Active | 12/17/2026 15:08:00 |
| 10.2.10.60 | 10.2.10.0 | 80-5e-c0-5c-81-9a | TIF-PH-2123 | Active | 12/17/2026 13:33:34 |
| 10.2.10.61 | 10.2.10.0 | 80-5e-c0-35-0e-5b | TIF-PH-2119 | Active | 12/14/2026 16:44:40 |
| 10.2.10.62 | 10.2.10.0 | 80-5e-c0-0d-99-ce | TIF-PH-2107 | Active | 12/17/2026 08:12:30 |
| 10.2.10.63 | 10.2.10.0 | 80-5e-c0-6d-87-5e | TIF-PH-2118 | Active | 12/17/2026 09:28:38 |
| 10.2.10.64 | 10.2.10.0 | 80-5e-c0-a7-55-01 | TIF-PH-2112 | Active | 12/17/2026 09:55:50 |
| 10.2.10.65 | 10.2.10.0 | a4-bb-6d-50-c3-f4 | TIF-PC10 | Active | 12/17/2026 14:47:25 |
| 10.2.10.66 | 10.2.10.0 | 80-5e-c0-88-29-1c | TIF-PH-2113 | Active | 12/17/2026 12:12:33 |
| 10.2.10.67 | 10.2.10.0 | 72-1b-de-37-23-e3 | Galaxy-A15 | Active | 12/17/2026 07:43:18 |
| 10.2.10.68 | 10.2.10.0 | a4-bb-6d-00-b3-cf | TIF-PC06 | Active | 12/16/2026 01:47:50 |
| 10.2.10.69 | 10.2.10.0 | 80-5e-c0-4c-28-2f | TIF-PH-2122 | Active | 12/17/2026 11:48:11 |
| 10.2.10.70 | 10.2.10.0 | 80-5e-c0-4f-57-b3 | TIF-PH-2102 | Active | 12/17/2026 09:49:26 |
| 10.2.10.71 | 10.2.10.0 | a4-bb-6d-9d-fb-92 | TIF-PC16 | Active | 12/17/2026 08:31:03 |
| 10.2.10.72 | 10.2.10.0 | 80-5e-c0-69-3b-37 | TIF-PH-2120 | Active | 12/17/2026 13:13:56 |
| 10.2.10.73 | 10.2.10.0 | a4-bb-6d-c2-24-68 | TIF-PC05 | Active | 12/17/2026 07:26:43 |
| 10.2.10.74 | 10.2.10.0 | a4-bb-6d-3a-bf-12 | TIF-PC07 | Active | 12/17/2026 09:56:31 |
| 10.2.10.75 | 10.2.10.0 | a4-bb-6d-44-38-a2 | TIF-PC03 | Active | 12/17/2026 09:16:51 |
| 10.2.10.76 | 10.2.10.0 | a4-bb-6d-97-ad-96 | TIF-PC08 | Active | 12/17/2026 13:56:33 |
| 10.2.10.77 | 10.2.10.0 | 80-5e-c0-ec-0b-b9 | TIF-PH-2105 | Active | 12/15/2026 19:16:54 |
| 10.2.10.78 | 10.2.10.0 | a4-bb-6d-51-e1-5c | TIF-PC01 | Active | 12/17/2026 15:10:54 |
| 10.2.10.79 | 10.2.10.0 | e2-d0-e2-c6-bc-3b | Galaxy-A15 | Active | 12/17/2026 07:51:37 |
| 10.2.10.80 | 10.2.10.0 | 80-5e-c0-9b-a7-52 | TIF-PH-2103 | Active | 12/17/2026 13:06:28 |
| 10.2.10.81 | 10.2.10.0 | 8e-3a-99-18-02-81 | Galaxy-S23 | Active | 12/17/2026 08:46:33 |
| 10.2.10.82 | 10.2.10.0 | 80-5e-c0-1d-9f-ff | TIF-PH-2117 | Active | 12/15/2026 19:21:06 |
| 10.2.10.83 | 10.2.10.0 | 80-5e-c0-97-20-88 | TIF-PH-2109 | Active | 12/15/2026 20:59:01 |
| 10.2.10.84 | 10.2.10.0 | a4-bb-6d-14-45-c8 | TIF-PC18 | Active | 12/17/2026 13:19:42 |
| 10.2.10.85 | 10.2.10.0 | 9c-8c-d8-42-29-f1 | TIF-AP2 | Active | 12/17/2026 13:16:24 |
| 10.2.10.86 | 10.2.10.0 | 80-5e-c0-e5-9e-16 | TIF-PH-2101 | Active | 12/15/2026 21:26:55 |
| 10.2.10.87 | 10.2.10.0 | fc-f1-52-2b-db-7d | TIF-TV-SHOWRM | Active | 12/14/2026 23:55:19 |
| 10.2.10.88 | 10.2.10.0 | 80-5e-c0-fb-69-b1 | TIF-PH-2106 | Active | 12/17/2026 07:38:03 |
| 10.2.10.89 | 10.2.10.0 | 54-bf-64-ed-b3-b8 | TIF-TAB07 | Active | 12/17/2026 11:13:17 |
| 10.2.10.90 | 10.2.10.0 | a4-bb-6d-0c-3e-e3 | TIF-PC17 | Active | 12/17/2026 11:42:46 |
| 10.2.10.91 | 10.2.10.0 | a4-bb-6d-9c-56-46 | TIF-TAB04 | Active | 12/17/2026 08:22:42 |
| 10.2.10.92 | 10.2.10.0 | 9c-8c-d8-86-ce-a0 | TIF-AP1 | Active | 12/17/2026 10:05:26 |
| 10.2.10.93 | 10.2.10.0 | e6-47-e6-91-0c-18 | Galaxy-S21-FE | Active | 12/17/2026 07:57:09 |
| 10.2.10.94 | 10.2.10.0 | 06-c3-56-8d-63-b8 | android-7cf48ee2 | Active | 12/17/2026 06:41:29 |
| 10.2.10.95 | 10.2.10.0 | a4-bb-6d-15-f1-73 | TIF-PC02 | Active | 12/17/2026 14:00:47 |
| 10.2.10.96 | 10.2.10.0 | 76-e2-2b-e7-98-47 | iPhone | Active | 12/17/2026 07:54:33 |
| 10.2.10.97 | 10.2.10.0 | a4-bb-6d-d6-d1-bd | TIF-PC09 | Active | 12/15/2026 06:24:23 |
| 10.2.10.98 | 10.2.10.0 | 80-5e-c0-fb-b5-c6 | TIF-PH-2121 | Active | 12/17/2026 07:47:57 |
| 10.2.10.99 | 10.2.10.0 | 80-5e-c0-58-bb-bb | TIF-PH-2124 | Active | 12/17/2026 10:36:18 |
| 10.2.10.100 | 10.2.10.0 | a4-bb-6d-dd-73-fc | TIF-PC13 | Active | 12/17/2026 11:01:19 |
| 10.2.10.101 | 10.2.10.0 | 80-5e-c0-5d-b7-eb | TIF-PH-2104 | Active | 12/17/2026 11:26:41 |
| 10.2.10.102 | 10.2.10.0 | 54-bf-64-8c-7c-f2 | TIF-TAB01 | Active | 12/15/2026 04:27:32 |
| 10.2.10.103 | 10.2.10.0 | 80-5e-c0-37-d6-ef | TIF-PH-2108 | Active | 12/17/2026 11:54:43 |
| 10.2.10.104 | 10.2.10.0 | 80-5e-c0-68-fd-ce | TIF-PH-2116 | Active | 12/17/2026 12:10:34 |
| 10.2.10.105 | 10.2.10.0 | 80-5e-c0-1b-5e-a0 | TIF-PH-2115 | Active | 12/17/2026 12:42:42 |
| 10.2.10.106 | 10.2.10.0 | 80-5e-c0-6f-c4-9b | TIF-PH-2110 | Active | 12/15/2026 03:43:09 |
| 10.2.10.107 | 10.2.10.0 | 1a-bb-ba-68-90-0a | moto-g-power-5G | Active | 12/17/2026 07:32:55 |
| 10.2.10.108 | 10.2.10.0 | 1a-61-32-6f-af-0e | iPhone | Active | 12/17/2026 08:44:33 |

… (118 more rows in the original file)

## voicemail\_log\_ext1150.csv

[Open the file](inputs/voicemail_log_ext1150.csv) · CSV table, 4 KB

| Msg ID | Received (system time, Eastern) | Length (sec) | Caller ID | Status | Transcript (auto) |
|---|---|---|---|---|---|
| VM-3361 | 2026-12-03 07:41 | 34 | 2114 | Heard | Hey, this is the parts counter in Tifton. Three of our computers won't get on the internet. These are the three we packed away before Thanksgiving to make room for the customer lunch tables and we just set them back up this morning. I looked at the number like you showed us and it starts with one … |
| VM-3362 | 2026-12-03 11:27 | 18 | 229-555-0177 | Heard | Yeah I'm looking for a water pump for a fifty-forty-five, I think I got the wrong extension. I'll call back. |
| VM-3363 | 2026-12-03 15:50 | 29 | 3114 | Heard | Moultrie parts. Our phones are breaking up real bad. Customers say we sound like a robot and we lose every third word. It's all the counter phones. Started today. Call us on one of our cells if you want to hear me. |
| VM-3364 | 2026-12-04 12:14 | 41 | 800-555-0119 | Heard | Hello, this is an important message regarding your business listing. To keep your listing active press one now. |
| VM-3365 | 2026-12-07 08:03 | 22 | 912-555-0142 | Heard | This is Waycross parts calling on my cell phone. Everything is down. Phones, computers, all of it. We got in a little before eight and it went right as we were opening up. Please call this number. |
| VM-3366 | 2026-12-07 08:22 | 12 | 1205 | Heard | Emma, it's Andrea. Locked out again. Same as Thursday and Friday. I'm at my desk. |
| VM-3367 | 2026-12-07 13:30 | 38 | 2101 | Heard | Hi, Tifton office. The big copier won't scan to email. It says no response from server, check network. Copies fine. Now that I ask around it hasn't scanned since sometime Friday. Parts and service use it for scans too, so there's about six of us walking paper to each other. Thank you. |
| VM-3368 | 2026-12-07 14:20 | 44 | 3114 | Heard | Moultrie parts again. Phones are still choppy, had a man hang up on me. Oh, and while I've got you, could we get a second monitor for counter two? They keep flipping back and forth between the catalog and the ticket. That's it, thanks. |
| VM-3369 | 2026-12-08 15:22 | 31 | 5101 | New | This is the office at Live Oak. Since right after lunch everything has been dragging. The DMS just spins on all of our computers. Had to have a customer wait ten minutes for an invoice. Can somebody look at it? |
| VM-3370 | 2026-12-08 16:55 | 47 | 1120 | Heard | Parts counter here at the main store. Card machine number two gave me a communication error in the middle of a sale. I used the other machine and it went. In case you need to look it up, the card was four one four seven, two zero two six, eight eight one nine, three three zero five, expires oh-nine … |
| VM-3371 | 2026-12-09 08:50 | 36 | 6101 | New | Hey it's Melissa in Marianna. Same message as Monday, the one about the time and date. It let me in all day yesterday. I shut the computer off last night like I always do, and this morning the clock in the corner is way off again. Can somebody call me? I'm using the computer at parts. |
| VM-3372 | 2026-12-09 10:02 | 27 | 5101 | New | Live Oak office again. I left a message yesterday afternoon. It's still slow, it's everybody, and it was fine up to lunchtime yesterday. Please call. |
| VM-3373 | 2026-12-09 14:11 | 21 | 800-555-0163 | New | Hi, this is a message for the person who handles your copier and printer contracts. I'd love fifteen minutes of your time. |
| VM-3374 | 2026-12-09 15:40 | 25 | 2114 | New | Tifton parts. Label printer again. It went out about seven thirty, came back on its own around lunch, and it just now quit again. What else can we try? |

## wzhou\_work\_notes.txt

[Open the file](inputs/wzhou_work_notes.txt) · text, 4 KB

```
W. Zhou - running notes, Dec 3 to Dec 9 2026 (no ticket system this week)
All times Eastern unless it says otherwise.

== Thu 12/3 ==
08:20  Tifton. Clients getting 169.254 addresses. Scope on OTT-DC2:

       ScopeId       StartRange    EndRange      Free  InUse  PercentageInUse
       10.2.10.0     10.2.10.50    10.2.10.200   0     151    100

       Lease time 8 days. Changed EndRange to 10.2.10.240.
08:46  Counter PCs and tablets pulled addresses. Done.

10:05  Moultrie. Pinewire tech on site swapping the handoff (new managed box).
       He asked me to set our port to match the order form, 100 full.
         MOU-SW1(config)# interface Gi1/0/24
         MOU-SW1(config-if)# speed 100
         MOU-SW1(config-if)# duplex full
10:15  Link up, pings good, tech left.
13:40  Moultrie slow. Opened PW-117902.

== Fri 12/4 ==
09:05  Cheryl, VPN from home. Small pages load, big ones hang. Ping with
       don't-fragment set passes at 1372, fails at 1400.
09:22  Set the tunnel adapter MTU on her laptop to 1360. Large report and 4 MB file
       both open. Her new home router looks like the difference.
15:45  Pinewire closed PW-117902, no fault found.

== Mon 12/7 ==
08:10  Waycross down. Emma on the phone with them.
09:40  Moultrie, looked remotely:

       GigabitEthernet1/0/24 is up, line protocol is up (connected)
         Description: PINEWIRE HANDOFF OTT-MOU-50M
         MTU 1500 bytes, BW 100000 Kbit/sec, DLY 100 usec
         Full-duplex, 100Mb/s, media type is 10/100/1000BaseTX
         5 minute input rate 4127000 bits/sec, 618 packets/sec
            218443 input errors, 211906 CRC, 211906 frame, 0 overrun, 0 ignored
            6212 runts, 0 giants, 0 throttles
            0 output errors, 0 collisions, 0 late collision, 0 deferred

       CRCs. Going to swap the patch cable.
11:05  Gloria. Web filter blocked secure.peachpay-hcm.com (newly registered). Checked
       the address with the payroll company's notice in her welcome packet, allowed it 11:20.
14:30  Melissa, MRN-PC02. Windows clock 9 min behind. Ran w32tm /resync, she signed in 14:40.
       Asked her to leave it on overnight for updates.
15:30  Pulled the buffer off the Waycross router for the file.

== Tue 12/8 ==
07:50  Waycross cameras. Recorder unplugged from the switch. The store had pulled
       cables to reach the router yesterday. Back in port 7, recorder up 08:20.
08:38  Tifton label printer. From TIF-SW1:

         TIF-SW1# ping 10.2.10.215
         !!!!!  Success rate is 100 percent (5/5), round-trip min/avg/max = 4/31/88 ms
         TIF-SW1# show ip arp 10.2.10.215
         Protocol  Address        Age (min)  Hardware Addr   Type  Interface
         Internet  10.2.10.215    0          d25f.813c.0a9e  ARPA  Vlan10

       Answers fine. Cleared the queue, test label 09:05 printed.
13:05  Live Oak, remote with the Pinewire tech. Handoff swap number 2, same box as
       Moultrie, same request. Set LOK-SW1 Gi1/0/24 the same way.
         Gi1/0/24  PINEWIRE HANDOFF   connected  10   full   100  10/100/1000BaseTX
13:12  Link up, pings good.
14:05  Conference B. HDMI adapter was dead, put in a new one. Display works for Cheryl 14:25.
       Andrea's account was still signed in on VLD-CONFB, disconnected, from the
       budget meeting 12/1. Signed it out at 14:20 while I was there.
15:40  Waycross new hire. Laptop OTT-20561 imaged, goes on Thursday's truck. Ext 4118 built.
       No login yet, Gloria hasn't sent the name.
18:05  Moultrie on site. New patch cable on Gi1/0/24, link back 18:07.
18:12  Put the port back to auto/auto too while I was in there. Came up a-full a-1000.
18:20  No errors. Cable was bad.

== Wed 12/9 ==
07:40  Moultrie Gi1/0/24: Full-duplex, 1000Mb/s. 0 input errors, 0 CRC, 0 runts
       since 12/8 18:13.
15:55  Saved Tifton leases and a log pull for Regina.
```
