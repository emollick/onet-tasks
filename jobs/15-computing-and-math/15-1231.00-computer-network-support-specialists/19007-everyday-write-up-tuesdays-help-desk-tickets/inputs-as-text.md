# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Deskline\_Import\_Template.xlsx

[Open the file](inputs/Deskline_Import_Template.xlsx) · Excel workbook, 11 KB

**Sheet: Tickets**

| Temp Ref | Type | State | Opened | Caller ID | Caller Name | Contact Type | Location | CI Asset Tag | Category | Subcategory | Impact | Urgency | Priority | Short Description | Description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Fields**

| Field | Required | Format | Note |
|---|---|---|---|
| Temp Ref | Yes | TUE-01, TUE-02 and so on, in order of Opened | Deskline gives the real number on import |
| Type | Yes | List |   |
| State | Yes | List |   |
| Opened | Yes | YYYY-MM-DD HH:MM, 24-hour | First contact, whichever way it came in |
| Caller ID | Yes | Employee no. or Post ID | From the directory |
| Caller Name | Yes | Text |   |
| Contact Type | Yes | List | How the first contact came in |
| Location | Yes | Location code | Where the fault or the work is |
| CI Asset Tag | If there is one | Asset tag, not hostname | Blank if no listed item is involved |
| Category | Yes | List |   |
| Subcategory | Yes | List, must belong to the Category |   |
| Impact | Yes | 1, 2 or 3 |   |
| Urgency | Yes | 1, 2 or 3 |   |
| Priority | Yes | P1 to P4 | From the matrix in SD-STD-04 |
| Short Description | Yes | Text, 80 characters max | Shows in the queue and to the caller |
| Description | Yes | Text |   |
| Also Affected | If any | Name or post, and time | Anyone else who reported it |
| Work Notes | Yes | HH:MM initials: note. One per line | Line breaks inside the cell are fine (Alt+Enter) |
| Assignment Group | Yes | List | Who has it now, or who fixed it |
| Assigned To | If there is one | Name | Blank if it is sitting with a group and nobody has picked it up |
| Next Action | If not Resolved | Text: what, who, when |   |
| Resolved | If Resolved | YYYY-MM-DD HH:MM, 24-hour |   |
| Resolution Code | If Resolved | List |   |
| Resolution Notes | If Resolved | Text | The caller can see this one |
| Related Ref | If any | Temp Ref |   |
| Source | Yes | e.g. Call 7; Email 09:10; Chat 10:55 | Where you got it from |

**Sheet: Lists**

| Type | State | Contact type | Assignment group | Resolution code | Location | Category | Subcategory |
|---|---|---|---|---|---|---|---|
| Incident | New | Phone | Service Desk | Fixed - configuration change | ADM1 | Network | Wired LAN / switch port |
| Request | In Progress | Voicemail | Network Operations | Fixed - repaired or replaced | ADM2 | Network | Wireless |
|   | Scheduled | Email | Accounts &amp; Access | Fixed - power restored | GATE | Network | WAN circuit |
|   | On Hold - Awaiting Caller | Chat | IT Purchasing | Fixed - by carrier or vendor | BER | Network | DHCP / DNS |
|   | On Hold - Awaiting Parts or Vendor | Walk-up |   | Account reset or re-registered | YARD | Network | Remote access (VPN) |
|   | Resolved |   |   | User guidance | MNR | Network | Power / UPS |
|   |   |   |   | Reset or restarted, cause not confirmed | WH7 | Voice | Desk phone |
|   |   |   |   | No fault found | FFW | Voice | Voicemail |
|   |   |   |   |   | SPL | Hardware | PC / laptop |
|   |   |   |   |   | REM | Hardware | Printer |
|   |   |   |   |   |   | Hardware | Handheld / vehicle terminal |
|   |   |   |   |   |   | Hardware | Kiosk / camera |
|   |   |   |   |   |   | Hardware | Accessories |
|   |   |   |   |   |   | Account | Password / lockout |
|   |   |   |   |   |   | Account | MFA |
|   |   |   |   |   |   | Account | New starter / access |
|   |   |   |   |   |   | Software | Email / Outlook |
|   |   |   |   |   |   | Software | Business application |

## Directory\_and\_Assets\_2026-04-15.xlsx

[Open the file](inputs/Directory_and_Assets_2026-04-15.xlsx) · Excel workbook, 13 KB

**Sheet: People**

| Extract 2026-04-15. Filtered to contacts on the 14 April sheets plus IT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Employee No | Name | Title | Department | Location | Ext | Email | Laptop |
| 101152 | Doris Richards | Payroll Supervisor | Payroll | ADM2 | 2231 | drichards@phtbalt.com | LAP-2264 |
| 102038 | Wayne Murphy | M&amp;R Shop Manager | Maintenance &amp; Repair | MNR | 4401 | wmurphy@phtbalt.com | LAP-2188 |
| 102874 | Carolyn Martin | Service Desk Manager | IT | ADM1 | 2001 | cmartin@phtbalt.com | LAP-2240 |
| 103286 | Alejandra Stone | Vessel Planner | Vessel Planning | ADM2 | 2214 | astone@phtbalt.com | LAP-2307 |
| 104102 | Priya Harvey | Network Engineer | IT - Network Operations | ADM1 | 2031 | pharvey@phtbalt.com | LAP-2315 |
| 104417 | Stephanie Bryant | Billing Specialist | Billing | ADM2 | 2208 | sbryant@phtbalt.com | LAP-2291 |
| 104590 | Vincent Wheeler | Network Support Specialist | IT - Service Desk | ADM1 | 2004 | vwheeler@phtbalt.com | LAP-2322 |
| 104655 | Piotr Tidwell | Service Desk Technician | IT - Service Desk | ADM1 | 2002 | ptidwell@phtbalt.com | LAP-2326 |
| 104731 | Kayla Bennett | Service Desk Technician | IT - Service Desk | ADM1 | 2003 | kbennett@phtbalt.com | LAP-2330 |

**Sheet: Posts**

| Shared posts. More than one person per shift uses each, so log the post as the caller, not whoever rang |   |   |   |   |
|---|---|---|---|---|
| Post ID | Post | Location | Ext | PC |
| POST-GL1 | Gate Lane 1 booth | GATE | 4101 | DSK-1141 |
| POST-GL2 | Gate Lane 2 booth | GATE | 4102 | DSK-1142 |
| POST-GL3 | Gate Lane 3 booth | GATE | 4103 | DSK-1143 |
| POST-GL4 | Gate Lane 4 booth | GATE | 4104 | DSK-1144 |
| POST-GL5 | Gate Lane 5 booth | GATE | 4105 | DSK-1145 |
| POST-GL6 | Gate Lane 6 booth | GATE | 4106 | DSK-1146 |
| POST-GOF | Gate Office | GATE | 4110 | DSK-1148 |
| POST-BC1 | Berth 1 Clerk | BER | 4201 | DSK-1151 |
| POST-BC2 | Berth 2 Clerk | BER | 4202 | DSK-1152 |
| POST-BC3 | Berth 3 Clerk | BER | 4203 | DSK-1153 |
| POST-TWR | Yard Tower | YARD | 4300 | DSK-1158 |
| POST-MPC | M&amp;R Parts Counter | MNR | 4410 | DSK-1163 |
| POST-WH7 | WH7 Office | WH7 | 4701 | DSK-1169 |
| POST-FFW | Fairfield Office | FFW | 5100 | DSK-1172 |
| POST-SPL | Sparrows Point Lot Office | SPL | 5300 | DSK-1175 |

**Sheet: Locations**

| Code | Location |
|---|---|
| ADM1 | Administration Building, 1st floor |
| ADM2 | Administration Building, 2nd floor |
| GATE | Main Gate, lanes 1-6 and Gate Office |
| BER | Berths 1-3 |
| YARD | Container yard, blocks A-F, and Yard Tower |
| MNR | Maintenance &amp; Repair shop |
| WH7 | Warehouse 7 |
| FFW | Fairfield Warehouse |
| SPL | Sparrows Point vehicle lot |
| REM | Remote / working from home |

**Sheet: Assets**

| Asset Tag | Hostname | Type | Model | Location | IP | Status | Notes |
|---|---|---|---|---|---|---|---|
| CAM-0211 | CAM-GL1 | Plate camera | Axis P1468-LE | GATE | 10.20.30.41 | In service | Lane 1 |
| CAM-0212 | CAM-GL2 | Plate camera | Axis P1468-LE | GATE | 10.20.30.42 | In service | Lane 2 |
| CAM-0213 | CAM-GL3 | Plate camera | Axis P1468-LE | GATE | 10.20.30.43 | In service | Lane 3 |
| CAM-0214 | CAM-GL4 | Plate camera | Axis P1468-LE | GATE | 10.20.30.44 | In service | Lane 4 |
| CAM-0215 | CAM-GL5 | Plate camera | Axis P1468-LE | GATE | 10.20.30.45 | In service | Lane 5 |
| CAM-0216 | CAM-GL6 | Plate camera | Axis P1468-LE | GATE | 10.20.30.46 | In service | Lane 6 |
| CKT-0019 | CKT-SPL-01 | WAN circuit | Bayline Fiber 100 Mb | SPL |   | In service |   |
| CKT-0021 | CKT-FFW-01 | WAN circuit | Bayline Fiber 200 Mb | FFW |   | In service | Terminates on RTR-FFW-01 |
| DSK-1141 | DSK-1141 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Lane 1 booth |
| DSK-1142 | DSK-1142 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Lane 2 booth |
| DSK-1143 | DSK-1143 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Lane 3 booth |
| DSK-1144 | DSK-1144 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Lane 4 booth |
| DSK-1145 | DSK-1145 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Lane 5 booth |
| DSK-1146 | DSK-1146 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Lane 6 booth |
| DSK-1148 | DSK-1148 | Desktop PC | Dell OptiPlex 7010 | GATE | DHCP | In service | Gate Office |
| DSK-1151 | DSK-1151 | Desktop PC | Dell OptiPlex 7010 | BER | DHCP | In service | Berth 1 Clerk |
| DSK-1152 | DSK-1152 | Desktop PC | Dell OptiPlex 7010 | BER | DHCP | In service | Berth 2 Clerk |
| DSK-1153 | DSK-1153 | Desktop PC | Dell OptiPlex 7010 | BER | DHCP | In service | Berth 3 Clerk |
| DSK-1158 | DSK-1158 | Desktop PC | Dell OptiPlex 7010 | YARD | DHCP | In service | Yard Tower |
| DSK-1163 | DSK-1163 | Desktop PC | Dell OptiPlex 7010 | MNR | DHCP | In service | M&amp;R Parts Counter |
| DSK-1169 | DSK-1169 | Desktop PC | Dell OptiPlex 7010 | WH7 | DHCP | In service | WH7 Office |
| DSK-1172 | DSK-1172 | Desktop PC | Dell OptiPlex 7010 | FFW | DHCP | In service | Fairfield Office |
| DSK-1175 | DSK-1175 | Desktop PC | Dell OptiPlex 7010 | SPL | DHCP | In service | Sparrows Point Lot Office |
| KSK-0031 | KSK-GL1 | Gate kiosk | Lane kiosk | GATE | 10.20.30.11 | In service | Lane 1 |
| KSK-0032 | KSK-GL2 | Gate kiosk | Lane kiosk | GATE | 10.20.30.12 | In service | Lane 2 |
| KSK-0033 | KSK-GL3 | Gate kiosk | Lane kiosk | GATE | 10.20.30.13 | In service | Lane 3 |
| KSK-0034 | KSK-GL4 | Gate kiosk | Lane kiosk | GATE | 10.20.30.14 | In service | Lane 4 |
| KSK-0035 | KSK-GL5 | Gate kiosk | Lane kiosk | GATE | 10.20.30.15 | In service | Lane 5 |
| KSK-0036 | KSK-GL6 | Gate kiosk | Lane kiosk | GATE | 10.20.30.16 | In service | Lane 6 |
| LAP-2188 | LAP-2188 | Laptop | Dell Latitude 5450 | MNR | DHCP | In service | Wayne Murphy |
| LAP-2240 | LAP-2240 | Laptop | Dell Latitude 5450 | ADM1 | DHCP | In service | Carolyn Martin |
| LAP-2264 | LAP-2264 | Laptop | Dell Latitude 5450 | ADM2 | DHCP | In service | Doris Richards |
| LAP-2291 | LAP-2291 | Laptop | Dell Latitude 5450 | ADM2 | DHCP | In service | Stephanie Bryant |
| LAP-2307 | LAP-2307 | Laptop | Dell Latitude 5450 | ADM2 | DHCP | In service | Alejandra Stone |
| LAP-2315 | LAP-2315 | Laptop | Dell Latitude 5450 | ADM1 | DHCP | In service | Priya Harvey |
| LAP-2322 | LAP-2322 | Laptop | Dell Latitude 5450 | ADM1 | DHCP | In service | Vincent Wheeler |
| LAP-2326 | LAP-2326 | Laptop | Dell Latitude 5450 | ADM1 | DHCP | In service | Piotr Tidwell |
| LAP-2330 | LAP-2330 | Laptop | Dell Latitude 5450 | ADM1 | DHCP | In service | Kayla Bennett |
| NET-0301 | RTR-ADM-01 | Router | Cisco ISR 4331 | ADM1 | 10.20.0.1 | In service |   |
| NET-0302 | RTR-FFW-01 | Router | Cisco ISR 1121 | FFW | 10.24.0.1 | In service | LTE backup on Cellular0/2/0 |
| NET-0303 | RTR-SPL-01 | Router | Cisco ISR 1121 | SPL | 10.26.0.1 | In service |   |
| NET-0404 | SW-ADM-01 | Switch | Cisco C9200L-48P | ADM1 | 10.20.1.11 | In service |   |
| NET-0405 | SW-ADM-02 | Switch | Cisco C9200L-48P | ADM2 | 10.20.1.12 | In service | 2nd floor closet |
| NET-0412 | SW-GATE-01 | Switch | Cisco C9200L-48P | GATE | 10.20.1.21 | In service | Lanes 1-6 and Gate Office |
| NET-0415 | SW-YRD-01 | Switch | Cisco IE-3300 | YARD | 10.20.1.31 | In service | Blocks A-B |
| NET-0416 | SW-YRD-02 | Switch | Cisco IE-3300 | YARD | 10.20.1.32 | In service | Blocks C-F |
| NET-0418 | SW-MNR-01 | Switch | Cisco C9200L-24P | MNR | 10.20.1.41 | In service |   |
| NET-0421 | SW-WH7-01 | Switch | Cisco C9200L-24P | WH7 | 10.20.1.51 | In service |   |
| NET-0430 | SW-FFW-01 | Switch | Cisco C9200L-24P | FFW | 10.24.1.11 | In service |   |
| NET-0434 | SW-SPL-01 | Switch | Cisco C9200L-24P | SPL | 10.26.1.11 | In service |   |
| NET-0559 | AP-WH7-01 | Access point | Cisco C9120AXI | WH7 | 10.20.2.51 | In service |   |
| NET-0560 | AP-WH7-02 | Access point | Cisco C9120AXI | WH7 | 10.20.2.52 | In service |   |
| NET-0561 | AP-WH7-03 | Access point | Cisco C9120AXI | WH7 | 10.20.2.53 | In service |   |
| NET-0562 | AP-WH7-04 | Access point | Cisco C9120AXI | WH7 | 10.20.2.54 | In service |   |
| NET-0586 | AP-YRD-09 | Access point | Cisco IW9167E | YARD | 10.20.2.109 | In service | Block B pole |
| NET-0587 | AP-YRD-10 | Access point | Cisco IW9167E | YARD | 10.20.2.110 | In service | Block B/C pole |
| NET-0588 | AP-YRD-11 | Access point | Cisco IW9167E | YARD | 10.20.2.111 | In service | Block C pole |
| NET-0589 | AP-YRD-12 | Access point | Cisco IW9167E | YARD | 10.20.2.112 | In service | Block C/D pole |
| NET-0590 | AP-YRD-13 | Access point | Cisco IW9167E | YARD | 10.20.2.113 | In service | Block D pole |

… (23 more rows in the original file)

## Helpdesk\_Mailbox\_2026-04-14.pdf

[Open the file](inputs/Helpdesk_Mailbox_2026-04-14.pdf) · PDF, 9 KB

```
--- page 1 of 5 ---
1
helpdesk@phtbalt.com
From:
Carolyn Martin <cmartin@phtbalt.com>
Sent:
Mon 4/13/2026 3:15 PM
To:
All Staff; Service Desk
Subject:
Deskline offline Tuesday 6 AM - 6 PM
Hi all,
Deskline (the IT ticket portal) is being upgraded tomorrow, Tuesday April 14, from 6:00 AM to 6:00 PM. You
won't be able to raise or look up tickets during that time.
The desk is open as normal. Call x2000 or email helpdesk@phtbalt.com and we'll take care of you.
Carolyn Martin
Service Desk Manager
From:
Gate Office <gateoffice@phtbalt.com>
Sent:
Tue 4/14/2026 6:31 AM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
ALL LANES DOWN
Every lane is down and the gate office computers too. We have about 20 trucks in the queue and cannot check
anyone in or out. Please send somebody.
Gate Office
Sent from my phone
From:
Stephanie Bryant <sbryant@phtbalt.com>
Sent:
Tue 4/14/2026 7:40 AM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
2nd floor west printer
Morning,
The big printer on the west side of the 2nd floor isn't printing for me. Everything I've sent since I got in at 7:15 is
just sitting in the queue and it says "Offline", but the printer itself is on and looks normal. I can use the one on
the first floor for now, it's just a hike.
Stephanie Bryant
Billing x2208

--- page 2 of 5 ---
2
From:
Service Desk <helpdesk@phtbalt.com>
Sent:
Tue 4/14/2026 8:52 AM
To:
Stephanie Bryant <sbryant@phtbalt.com>
Subject:
RE: 2nd floor west printer
Hi Stephanie,
Should be good now. The printer had picked up a different network address so your PC was looking for it in the
wrong place. It's back on the right one and fixed there. Can you check your jobs came out?
Piotr
Service Desk x2000
From:
Stephanie Bryant <sbryant@phtbalt.com>
Sent:
Tue 4/14/2026 8:58 AM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
RE: RE: 2nd floor west printer
All 11 of them, yes. Thank you!
Stephanie
From:
Stephanie Bryant <sbryant@phtbalt.com>
Sent:
Tue 4/14/2026 9:10 AM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
Can't open Fairfield scans
Me again, sorry. I can't open the Fairfield scans folder (\\FFW-FS01\scans). It thinks for a minute and then says
Windows cannot access it. I need the signed BOLs from there to invoice. I've got other customers I can do this
morning so I'm not stuck yet.
Stephanie Bryant
Billing x2208
From:
Service Desk <helpdesk@phtbalt.com>
Sent:
Tue 4/14/2026 9:22 AM
To:
Stephanie Bryant <sbryant@phtbalt.com>
Subject:
RE: Can't open Fairfield scans
Hi Stephanie,
That's the Fairfield line, it's been down since about 8:25. They're running on the backup but that folder won't
come back until the main line does. Nothing wrong at your end. I'll let you know.
Piotr
Service Desk x2000

--- page 3 of 5 ---
3
From:
Wayne Murphy <wmurphy@phtbalt.com>
Sent:
Tue 4/14/2026 9:33 AM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
New mechanic Monday
Desk,
I have a new mechanic starting Monday April 20, first shift. HR has the new hire form, NH-0426-03. He'll need a
login and email, the M: drive, the work order system (same as the other mechanics) and a handheld.
Wayne Murphy
M&R Shop Manager x4401
From:
Service Desk <helpdesk@phtbalt.com>
Sent:
Tue 4/14/2026 10:05 AM
To:
Wayne Murphy <wmurphy@phtbalt.com>
Subject:
RE: New mechanic Monday
Hi Wayne,
HR sent the form over, thanks. I've passed it to Accounts & Access and they'll have the login, email, M: and
work orders set up by end of day Friday 4/17. I've put RDT-0246 aside for him here at the desk, he can pick it
up Monday morning.
Kayla
Service Desk x2000
From:
Wayne Murphy <wmurphy@phtbalt.com>
Sent:
Tue 4/14/2026 11:45 AM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
Parts counter phone
Parts counter phone is ringing again, I just called it. Thanks.
Wayne Murphy
M&R Shop Manager x4401
From:
Alejandra Stone <astone@phtbalt.com>
Sent:
Tue 4/14/2026 12:28 PM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
Room 2B wall jack
Hi,
The network jack by the screen in conference room 2B is dead, the video unit says "no network cable". It was
fine the last time we used it, before the painters were in last week. I have a call with the shipping line in there at
2:00. It'll run on the wifi but the picture breaks up. Any chance before then?
Alejandra Stone
Vessel Planning x2214

--- page 4 of 5 ---
4
From:
Service Desk <helpdesk@phtbalt.com>
Sent:
Tue 4/14/2026 1:36 PM
To:
Alejandra Stone <astone@phtbalt.com>
Subject:
RE: Room 2B wall jack
Hi Alejandra,
Done. The jack had come unplugged at the closet end. I've plugged it back in and tested it with a laptop. Give
the video unit a try and tell me if it doesn't come up.
Kayla
Service Desk x2000
From:
Alejandra Stone <astone@phtbalt.com>
Sent:
Tue 4/14/2026 1:41 PM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
RE: RE: Room 2B wall jack
It's up and the picture is perfect. Thank you!!
Alejandra
From:
Doris Richards <drichards@phtbalt.com>
Sent:
Tue 4/14/2026 3:12 PM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
Time clock for Warehouse 7
Hello,
We are putting a new time clock in at Warehouse 7, on the wall by the north door. It is being delivered Monday
April 27. The vendor says it needs a network jack and a fixed IP address, and they want the address from us by
Friday April 24 so they can set it up before it ships. There's no jack on that wall now. The existing clock at the
south door is staying.
Doris Richards
Payroll x2231
From:
Service Desk <helpdesk@phtbalt.com>
Sent:
Tue 4/14/2026 3:40 PM
To:
Doris Richards <drichards@phtbalt.com>
Subject:
RE: Time clock for Warehouse 7
Hi Doris,
Priya in Network Operations will walk the wall on Thursday 4/23 at 9:00 to see where the cable can run, and
she'll give you the IP address that day. Could you get the MAC address of the clock from the vendor before
then? It'll be on their order paperwork.
Kayla
Service Desk x2000

--- page 5 of 5 ---
5
From:
Fairfield Office <fairfieldoffice@phtbalt.com>
Sent:
Tue 4/14/2026 4:33 PM
To:
Service Desk <helpdesk@phtbalt.com>
Subject:
Re: line
Just to say all good here since 1. Phones, WMS, everything. Thanks to Priya.
Fairfield Office
```

## Phone\_Sheet\_2026-04-14.xlsx

[Open the file](inputs/Phone_Sheet_2026-04-14.xlsx) · Excel workbook, 9 KB

**Sheet: Tue 14 Apr**

| PHONE SHEET - Tue 4/14/2026 - Deskline down 6a-6p |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| PT = Piotr (6:00-14:30)   KB = Kayla (9:30-18:00)   Line x2000. Times 24 hr please |   |   |   |   |   |   |   |
| # | Time | Tech | Who | Ext | What they said | What we did | Done |
| 1 | 06:22 | PT | Gate Lane 3 booth | 4103 (on his cell) | kiosk + booth PC both say no network, phone dead too. lane shut. started couple min ago | checking other lanes | see 2 |
| 2 | 06:24 | PT | Gate Lane 5 booth | 4105 (cell) | same thing. all 6 lanes now + nobody can process, trucks backing up out to the road | SW-GATE-01 not pinging. Priya walking over, see Teams | 07:02 |
| 3 | 06:49 | PT | Alejandra Stone | 2214 | locked out, 'account is locked, contact your administrator'. back today from 2 wks off, kept trying old pw. can't get into anything, vessel plan due at 8 | called her back on her ext to ID. unlocked in AD + reset, temp pw Harbor-4471, must change at logon. she's in and set her own | 06:58 |
| 4 | 07:14 | PT | WH7 Office | 4701 | RDT-0217 won't get on wifi since start of shift (0600). picker is sharing w another guy so slow but working. ALSO they want 2 more 4-bay charging cradles for the RDTs, not enough slots to charge them all overnight | had him read me the screen, it's sat on PHT-GUEST not PHT-RF. removed guest, repushed RF profile from MDM. gets a 10.20.50.x, opened WMS + scanned a bin ok. cradles - said I'd put it in | 07:31 |
| 5 | 08:04 | PT | Doris Richards | 2231 | 2nd fl west printer shows offline, needs the payroll registers. walking down to the 1st fl one for now | same one as Stephanie's email. printer's changed address, see Teams | 08:47 |
| 6 | 08:31 | PT | Fairfield Office | 5100 (cell) | nothing works. no internet, no phones, no WMS, whole building. trucks sat on the docks, can't load. went about 8:25 | RTR-FFW-01 not answering. gave to Priya, see Teams | 13:10 |
| 7 | 09:04 | PT | Yard Tower | 4300 | RDTs + VMTs dropping in block C, top loader (VMT-0108) just says 'connecting'. since about 8:45. drivers calling moves in on the radio so still moving, slow | AP-YRD-11 grey on the controller. Priya has it after Fairfield | 10:55, see 16 |
| 8 | 09:20 | PT | sales call |   | selling SD-WAN, wanted 'whoever runs the network' | no thanks | - |
| 9 | 10:12 | KB | M&amp;R Parts Counter | 4410 (cell) | desk phone dead since they moved the counter to the other wall Mon pm. using a cell meantime | phone has power but stuck on 'Registering'. PC on the same jack is fine. Priya looking at the port | 11:32 |
| 10 | 10:26 | KB | Alejandra Stone | 2214 | BerthPlan timing out, 2-3 min a screen. everybody else in the office is fine. started after she came back up from the lobby abt 10 | laptop was on PHT-GUEST, it grabbed it in the lobby. forgot guest, back on PHT-CORP. BerthPlan loads in a couple secs, she's happy | 10:39 |
| 11 | 11:14 | KB | Gate Lane 5 booth | 4105 | ticket printer feeding out blank tickets. handwriting them | new roll went in at 11, thermal paper in back to front. talked him thru flipping it. test ticket good, next truck's ticket good | 11:21 |
| 12 | 11:52 | PT | Wayne Murphy | 4401 | M: drive gone, 'network path was not found', and work order system won't open. first time in the office since Fri. websites all fine. can't close out any work orders | remoted on. DNS on the ethernet adapter hard set to 8.8.8.8, he'd done it at home at the wknd when his own internet was playing up. set back to automatic, flushdns, gpupdate. M: back + he opened a WO while I was on | 12:11 |
| 13 | 13:22 | PT | Stephanie Bryant | 2208 | Outlook asking for password over and over since she changed hers this a.m. on webmail for now | old pw saved in Credential Manager on the laptop. cleared it, signed in w the new one, test mail in + out ok | 13:34 |
| 14 | 13:48 | KB | Doris Richards | (cell) | wfh this pm. VPN sits at 'waiting for approval', nothing comes up on her phone. new phone at the wknd. can't get to payroll at all | MFA still tied to the old phone. ID'd by emp no + callback to cell on file. took old phone off, one-time code 839204 to get her in, she registered the new phone. VPN up, 10.20.200.41, payroll opens | 14:06 |
| 15 | 14:02 | PT | WH7 Office | 4701 | RDT-0231 went under a pallet jack, screen's gone. no spares left over there, picker can't work | took RDT-0244 over from desk stock, enrolled it, on PHT-RF, test pick ok. 0231 is beyond repair + out of warranty, marked it retired in the asset list | 14:26 |
| 16 | 14:20 | KB | Yard Tower | 4300 | block C dropping again, same as this morning. was fine from 11 till about 2. back on the radio | told Priya, see Teams | OPEN |
| 17 | 14:45 | KB | VM - Sparrows Pt Lot Office | 5300 | voicemail: office PC says no internet since lunch. doing the vehicle releases by hand | rang back 15:05 and 15:50, no answer. left msg 15:50 to call us on 2000. Priya checked the switch, see Teams | OPEN |
| 18 | 16:08 | KB | Gate Lane 2 booth | 4102 | plate camera on lane 2 has no picture, typing plates in by hand. since about 4 | CAM-GL2 not pinging, switch port up (Gi1/0/22). turned PoE off/on on the port, camera back in 2 min, picture good, he read me a plate off it. no idea why it dropped, nothing in the switch log | 16:21 |
| 19 | 16:40 | KB | Gate Lane 1 booth | 4101 | heater in the booth is out | gave him Facilities, 2600 | - |
| 20 | 17:05 | KB | Berth 2 Clerk | 4202 | is the ticket portal down? gets a maintenance page | yes, back at 6 tonight. didn't need anything else | - |

## SD-STD-04\_Writing\_Up\_Tickets.docx

[Open the file](inputs/SD-STD-04_Writing_Up_Tickets.docx) · Word document, 40 KB

A ticket is read by the caller, by whoever picks it up next, and by the technician who meets the same fault in six months. Write it so that each of them can follow it without having to ring you.

#### 1. What gets a ticket

- One ticket per issue. Two issues in one call are two tickets.

- Several people reporting the same fault is one ticket. The first to report it is the caller and the rest go in Also Affected with the time they got in touch.

- Chasers, thank-yous and updates go in the work notes of the ticket they belong to.

- If the same fault comes back within five days, carry on with the same ticket. It isn't resolved.

- If the fix leaves work to do later, resolve the incident and open a separate Request for that work, with each pointing to the other in Related Ref. The caller on that one is the person in IT who raised it.

- A new starter is one Request, however many items are on it.

- No ticket for sales calls, calls for another department, or questions about the desk itself.

#### 2. Incident or Request

Incident: something that was working, or should be, isn't. Request: somebody wants something they don't have yet.

#### 3. Priority

Set impact and urgency as they stood when the fault was reported, and read the priority off the matrix. Don't lower it afterwards because the fix was quick or a workaround turned up.

|     | **Impact**                                                 | **Urgency**                                         |
|-----|------------------------------------------------------------|-----------------------------------------------------|
| 1   | A whole site, building or department, the gate, or a berth | Work has stopped and there is no other way to do it |
| 2   | More than one person, or a shared post, room or device     | Work goes on, but slower or by a workaround         |
| 3   | One person                                                 | No effect on work at present                        |

|          | **Urgency 1** | **Urgency 2** | **Urgency 3** |
|----------|---------------|---------------|---------------|
| Impact 1 | P1            | P2            | P3            |
| Impact 2 | P2            | P3            | P4            |
| Impact 3 | P3            | P4            | P4            |

Requests are Impact 3, Urgency 3, P4. If there is a date it's needed by, put the date in Next Action.

#### 4. The fields people get wrong

- Short Description: the place or device, then the symptom, in 80 characters or fewer. “Berth 1 clerk PC: no network after power cut”, not “Internet down” or “Help needed”. No personal names.

- Description: what the caller saw, in plain words. Include the exact error if you have it, when it started, who or what was affected, and how they were managing.

- Category and Subcategory: where the fault turned out to be, not what the caller thought it was. If it's still open, where it looks to be.

- CI: the item the fault was in. If that isn't a listed item, the device that was affected. Use the asset tag, not the hostname.

- Work Notes: what was checked, what was found and what was done, in time order, each line with the time and initials. Leave out chat. If something is a guess, say that it is.

- Resolved: the time it was confirmed working, by the caller or by a test, whichever came first. If it was fixed in stages, use the time everything was back to normal.

- Next Action: anything not resolved has one. Say what happens next, who does it and when.

#### 5. Resolution Notes

Three things, in this order: the cause, what fixed it, and how we know it's fixed. Two or three sentences will do for most tickets. “Rebooted, ok now” is not a resolution. If you don't know the cause, write “Cause not confirmed” and say what you ruled out. The caller can read this field, so write it for them.

#### 6. What never goes in a ticket

Passwords (temporary ones included), one-time codes, PINs, Wi-Fi keys, or anything about a person's health or pay. Say that a reset was done and that identity was checked, and leave it there.

#### 7. Example

[TABLE]

## Teams\_Desk\_Channel\_2026-04-14.txt

[Open the file](inputs/Teams_Desk_Channel_2026-04-14.txt) · text, 5 KB

```
IT Service Desk > Desk floor
Tuesday, April 14, 2026

[06:04] Piotr Tidwell
Deskline's gone to the maintenance page. Calls are going in the phone sheet on the share, emails stay in the helpdesk mailbox

[06:26] Piotr Tidwell
@Priya Harvey whole gate is dark. SW-GATE-01 no ping, lanes 1-6 and the gate office

[06:29] Priya Harvey
just parked, walking over

[06:41] Priya Harvey
in the gate closet. UPS-GATE-01 is alarming with its outputs off, 'replace battery'. switch has no power

[06:50] Priya Harvey
moved SW-GATE-01 off the UPS onto PDU B (straight utility power). it's booting

[06:57] Priya Harvey
switch is up, ports are up, kiosks coming back one at a time

[07:02] Priya Harvey
gate office says all 6 lanes processing, trucks moving. Facilities logged a power blip at 06:20. the UPS should have carried that and didn't

[07:05] Piotr Tidwell
nice one. there's donuts up here when you're back

[08:12] Piotr Tidwell
2nd floor west printer (PRN-ADM-2W): panel says 10.20.10.143, print queue points at 10.20.10.87. might have rebooted in the 06:20 blip as well, can't prove it

[08:30] Piotr Tidwell
no DHCP reservation for it, that's why it wandered

[08:34] Piotr Tidwell
@Priya Harvey Fairfield's called, whole building down, RTR-FFW-01 unreachable

[08:36] Priya Harvey
seeing it. nothing from the circuit at all. getting on to Bayline

[08:41] Priya Harvey
Bayline Fiber ticket BLF-0414-55820. LTE backup didn't take over by itself, bringing it up by hand

[08:47] Piotr Tidwell
printer sorted. added a reservation for .87, restarted it, it took .87, the queue emptied, test page ok

[08:52] Priya Harvey
Fairfield on LTE. phones and WMS working, slow. their office says trucks are loading again. the scan share on FFW-FS01 isn't allowed over LTE so that stays down till the circuit is back

[09:07] Piotr Tidwell
@Priya Harvey when you get a minute, AP-YRD-11 is offline, yard tower's losing block C

[09:12] Priya Harvey
will do, Bayline first

[09:31] Kayla Bennett
morning, I'm on

[10:55] Priya Harvey
AP-YRD-11: SW-YRD-02 had shut off PoE on Gi1/0/11 with a power fault. cleared it, AP's back with 14 clients, tower says block C is good. keeping an eye on it, that doesn't happen for no reason

[10:58] Piotr Tidwell
cradles for WH7: sent IT Purchasing a quote request, 2 x 4-bay for the RDTs. they said quote by Thursday

[11:05] Priya Harvey
battery pack for UPS-GATE-01 ordered, PO 88127, due Fri 4/17. I'll fit it Fri 18:00 after the gate closes and put SW-GATE-01 back on it. till then the gate switch has no battery behind it

[11:32] Priya Harvey
parts counter phone: SW-MNR-01 Gi1/0/17 only had the data VLAN (40) on it, that jack was never set up for a phone. added voice VLAN 140, phone registered, called it from mine and it rang

[12:48] Priya Harvey
Bayline: bad optic in their hut on Childs St, swapped. circuit's up. leaving Fairfield on LTE a few min while I look at why it didn't fail over

[12:59] Priya Harvey
found it. the tracking on RTR-FFW-01 was pinging the wrong address so it never saw the circuit as down. fixed, dropped the circuit for a minute and LTE came up on its own

[13:05] Priya Harvey
Fairfield back on fiber. 6 ms, no loss, FFW-FS01 reachable from here

[13:10] Priya Harvey
Fairfield office confirms phones, WMS and scans all normal

[13:15] Piotr Tidwell
told Stephanie, she's in the scans folder

[13:34] Kayla Bennett
2B: jack 2B-04 wasn't patched to anything, lead was hanging loose in the 2nd floor closet. patched to SW-ADM-02 Gi1/0/31, link's 1 gig, laptop in the room gets an address and browses

[14:23] Kayla Bennett
@Priya Harvey yard tower again, block C's dropping like this morning

[14:31] Piotr Tidwell
I'm off, back Tuesday. anything of mine that's open is in the sheet or on here

[14:36] Priya Harvey
same PoE fault, Gi1/0/11. cable test shows a short at about 62 m, which is the pole end. could be water in the connector after last night's rain, won't know till I'm up there

[15:02] Priya Harvey
M&R's bucket truck is booked for Wed 4/15 10:00, block C pole. I'll re-terminate the cable and swap the AP if it's wet. turned up the power on AP-YRD-10 and AP-YRD-12 to cover some of block C till then. tower knows

[15:09] Kayla Bennett
@Priya Harvey can you see anything at Sparrows Point? lot office PC has no internet, I can't get hold of them

[15:14] Priya Harvey
SW-SPL-01 is up, the PC's port is up (Gi1/0/8). the PC hasn't had a DHCP lease since 12:40 and there's plenty free in the pool. other stuff at the lot is fine. somebody needs to be in front of the PC

[15:52] Kayla Bennett
tried Sparrows Point twice, left a message. will try them first thing tomorrow

[17:58] Kayla Bennett
closing up

[18:03] Carolyn Martin
Deskline's back. thanks everybody, good job today

```
