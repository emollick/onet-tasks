# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Circuit\_and\_equipment\_inventory.xlsx

[Open the file](inputs/Circuit_and_equipment_inventory.xlsx) · Excel workbook, 10 KB

**Sheet: Circuits**

| Circuit inventory - sites used by the THGC program |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Extract from the network inventory, 2026-10-01. LCR = Las Cruces center, PHX / DAL = data centers, LBB = Lubbock center, PUB = Pueblo center. |   |   |   |   |   |   |   |   |
| ID | Site | Service | Carrier | Circuit ID | Speed / size | Repair desk | In service | Notes |
| LCR-WAN-1 | LCR | SD-WAN underlay, primary | Desert Fiber Networks | DFN/ETH/204471 | 1 Gbps up and down | 888-555-0171 | 2023-03-14 | North entrance, aerial on Foothills Rd. |
| LCR-WAN-2 | LCR | SD-WAN underlay, second | Organ View Broadband | OVB-LC-88213 | 300 Mbps up and down | 888-555-0136 | 2023-05-02 | South entrance. Shares the Foothills Rd pole line with WAN-1 for about 0.4 mile east of the building. |
| LCR-WAN-3 | LCR | SD-WAN underlay, cellular backup | BluePeak Wireless | 5G-FWA 575-555-0183 | 50 Mbps down / 20 Mbps up, measured | 888-555-0129 | 2026-06-18 | Antenna on roof. Policy on this path: THGC seats and voice gateway only, all other programs blocked. |
| LCR-PRI-1 | LCR | ISDN PRI, local numbers | Border Valley Telecom | 31/HCGS/018842/BVT | 23 voice channels | 888-555-0114 | 2009-08-03 | Four THGC local numbers. Lands on LCR-VGW01 controller T1 0/1/0. Peak in use Jan 2026: 8 channels. |
| LCR-RDR-1 | LCR | Automatic redirect on PRI failure | Border Valley Telecom | Order BVT-26-07718 | 10 call paths | 888-555-0114 | 2026-07-14 | Target 214-555-0131 (DAL). Covers 0121, 0147, 0170; 0158 added by supplement 2026-09-22. One target at a time. Called number is passed through, so each line still reaches its own skill. |
| PHX-SIP-1 | PHX | SIP trunk group, toll-free and outbound | TransWest Carrier Services | TW-TG-60177 | 700 sessions | 888-555-0107 | 2026-06-01 | Busiest company-wide use, PHX and DAL together: 518 sessions (2026-01-26). |
| DAL-SIP-1 | DAL | SIP trunk group, toll-free and outbound | TransWest Carrier Services | TW-TG-21440 | 700 sessions | 888-555-0107 | 2026-06-01 | See PHX-SIP-1. |
| PHX-SIP-2 | PHX | SIP trunk group, second carrier | Corvane Communications | CVN-PHX-0093 | 200 sessions | 888-555-0162 | 2026-06-01 | 45 sessions held for THGC. |
| DAL-SIP-2 | DAL | SIP trunk group, second carrier | Corvane Communications | CVN-DAL-0094 | 200 sessions | 888-555-0162 | 2026-06-01 | 45 sessions held for THGC. |
| DAL-DID-1 | DAL | Direct number for local redirect | Corvane Communications | 214-555-0131 | On DAL-SIP-2 | 888-555-0162 | 2026-07-10 | Normal redirect target for LCR-RDR-1. |
| PHX-DID-1 | PHX | Direct number for local redirect, spare | Corvane Communications | 602-555-0177 | On PHX-SIP-2 | 888-555-0162 | 2026-07-10 | Use as redirect target when DAL is down. |
| LBB-WAN-1 | LBB | SD-WAN underlay, primary | Caprock Fiber | CRF-118-LBB | 500 Mbps up and down | 888-555-0145 | 2022-11-08 | Busiest use 38%. |
| LBB-WAN-2 | LBB | SD-WAN underlay, second | Organ View Broadband | OVB-LB-40127 | 200 Mbps up and down | 888-555-0136 | 2022-11-08 |   |
| PUB-WAN-1 | PUB | SD-WAN underlay, primary | Front Range Metro Fiber | FRM-PB-7750 | 500 Mbps up and down | 888-555-0152 | 2024-02-20 | Busiest use 31%. |
| PUB-WAN-2 | PUB | SD-WAN underlay, cellular backup | BluePeak Wireless | 5G-FWA 719-555-0186 | 50 Mbps down / 20 Mbps up | 888-555-0129 | 2024-02-20 |   |

**Sheet: Equipment**

| Voice and network equipment |   |   |   |   |
|---|---|---|---|---|
| Serial numbers are in the asset system. |   |   |   |   |
| Device | Site | What it is | Job | Notes |
| LCR-VGW01 | LCR | Cisco ISR 4351 | Voice gateway for the PRI | Drops the PRI by itself if it can reach neither the PHX nor the DAL SBC (busyout monitor). NOC can drop it by hand: shut controller T1 0/1/0. |
| LCR-EDGE-A / B | LCR | SD-WAN edge pair | WAN-1, WAN-2, WAN-3 path selection |   |
| PHX-SBC-1 / 2 | PHX | Session border controller pair | TransWest and Corvane trunks, agent media |   |
| DAL-SBC-1 / 2 | DAL | Session border controller pair | TransWest and Corvane trunks, agent media |   |
| ACD-PHX | PHX | ACD, IVR and call recording | Active | Moved here from the Las Cruces equipment room 2026-06-20. |
| ACD-DAL | DAL | ACD, IVR and call recording | Hot standby | Routing, recordings and IVR copied continuously. Takes over by itself when PHX stops answering. |

**Sheet: Las Cruces power**

| Las Cruces center - standby power |   |   |
|---|---|---|
| From Facilities (W. Armstrong), checked 2026-09-17. |   |   |
| Item | Value | Notes |
| Building load, measured | 214 kW | Whole building including cooling, full shift |
| UPS | 30 minutes | Equipment rooms and all agent desks |
| Generator | 350 kW diesel | Starts and takes load in 11 seconds (April 2026) |
| Tank, usable fuel | 600 gallons | Kept full. Topped off after each monthly run. |
| Fuel burn at measured load | 17.5 gallons per hour |   |
| Fuel contract | Rincon Fuel &amp; Lube, acct 4410 | Guaranteed delivery within 24 hours of the call, any day. 575-555-0168 |

**Sheet: Design figures**

| Network design figures |   |   |
|---|---|---|
| HCS network standard NS-114, rev 6 |   |   |
| Per working agent seat | Down (Mbps) | Up (Mbps) |
| Voice (one call in the SD-WAN tunnel) | 0.1 | 0.1 |
| Virtual desktop | 0.3 | 0.05 |
| Load any backup path to no more than 80% of its measured speed. |   |   |
| LCR seats at the busiest time: 236 in all programs together. THGC is 54 of those: 14 emergency desk, 36 customer service and builders, 4 supervisors. |   |   |

## Contacts\_2026-10.xlsx

[Open the file](inputs/Contacts_2026-10.xlsx) · Excel workbook, 8 KB

**Sheet: Halvorsen**

| Contacts - Halvorsen Contact Services |   |   |   |   |
|---|---|---|---|---|
| Checked 2026-10-06 |   |   |   |   |
| Who | Role | Phone (24x7 unless noted) | Email | When to call |
| Network Operations Center (NOC), Phoenix | Runs every phone and network failover | 602-555-0100<br>backup 214-555-0100 | noc@halvorsencontact.com | First call for anything |
| William Haddad | NOC manager | 602-555-0112 | william.haddad@halvorsencontact.com | NOC escalation, 30 minutes |
| Sean Harper | Lead voice engineer | 575-555-0115 | sean.harper@halvorsencontact.com | Routing, trunks, carriers |
| Kyle Bishop | Las Cruces center director | 575-555-0119 | kyle.bishop@halvorsencontact.com | Tier 2 and Tier 3 decision; building |
| Roy Fowler | Lubbock center operations manager | 806-555-0122 | roy.fowler@halvorsencontact.com | Lubbock agents. Stands in for Kyle Bishop |
| Pueblo floor desk | Shift supervisor | 719-555-0127 (Mon-Fri 07-19) | pueblo.floor@halvorsencontact.com | Pueblo agents |
| Sven Stephens | Workforce management | 575-555-0132 | sven.stephens@halvorsencontact.com | At-home agents, schedules |
| Willie Armstrong | Las Cruces facilities | 575-555-0138 | willie.armstrong@halvorsencontact.com | Power, fuel, building access |
| Jessica Rodriguez | Account manager for THGC | 575-555-0149 | jessica.rodriguez@halvorsencontact.com | Written updates to the client, incident report |
| Conference bridge |   | 602-555-0109, code 44718# |   | Opened by the NOC |

**Sheet: Tres Hermanas Gas**

| Contacts - Tres Hermanas Gas Company |   |   |   |
|---|---|---|---|
| From P. Wheeler, 2026-10-02 |   |   |   |
| Who | Role | Phone | When to call |
| Gas Control desk | Staffed around the clock | 575-555-0190 (6-line hunt group) | Any Tier 1 interruption, by phone |
| Richard Carroll | Gas Control supervisor | 575-555-0193 | If the desk does not pick up |
| Pamela Wheeler | Customer operations manager | 575-555-0196 | All tiers, updates, planned tests |
| THGC IT service desk |   | 575-555-0199 | LeakDesk web app, website banner |

**Sheet: Carriers &amp; suppliers**

| Contacts - carriers and suppliers |   |   |   |   |
|---|---|---|---|---|
| All repair desks are 24x7 |   |   |   |   |
| Company | What they carry | Repair desk | Our account | What to say |
| TransWest Carrier Services | Toll-free (primary), outbound | 888-555-0107 | HCS-55120 | Trunk groups TW-TG-60177, TW-TG-21440 |
| Corvane Communications | Toll-free (second), redirect numbers | 888-555-0162 | C-90418 | CVN-PHX-0093, CVN-DAL-0094 |
| Border Valley Telecom | Four local numbers, PRI, redirect | 888-555-0114 | 575-0121-004 | PRI 31/HCGS/018842/BVT, redirect order BVT-26-07718 |
| TFN Registry help desk | Toll-free customer records | 888-555-0175 | RespOrg HVC01 | Only if the web portal is down |
| Desert Fiber Networks | LCR-WAN-1 | 888-555-0171 | DFN-3307 | DFN/ETH/204471 |
| Organ View Broadband | LCR-WAN-2 | 888-555-0136 | OVB-70021 | OVB-LC-88213 |
| BluePeak Wireless | LCR-WAN-3 | 888-555-0129 | BP-1180-22 | Fixed wireless 575-555-0183 |
| Rincon Fuel &amp; Lube | Generator diesel | 575-555-0168 | 4410 | Guaranteed within 24 hours |

## Exhibit\_F\_Continuity\_of\_Telephone\_Service.pdf

[Open the file](inputs/Exhibit_F_Continuity_of_Telephone_Service.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MSA THG-2026-0417  Exhibit F
Page F-1
EXHIBIT F
CONTINUITY OF TELEPHONE SERVICE
to Master Services Agreement THG-2026-0417, effective October 1, 2026, between Tres Hermanas Gas
Company ("Company") and Halvorsen Contact Services, Inc. ("Contractor")
F.1 Purpose
The Company relies on the Contractor to answer its emergency and customer telephone numbers. This Exhibit
sets the recovery times, the service level during recovery, and the content of the telecommunications disaster
recovery plan ("Plan") that the Contractor prepares and keeps current. The Company files the Plan with its
pipeline emergency plan.
F.2 Definitions
Interruption means any event that stops callers to a number from reaching its normal service. It begins when
the first call is affected, not when it is declared.
Tier 1 means numbers on which gas leaks, odors and other emergencies are reported, and the number field
technicians use to reach the emergency desk. Tier 2 means customer service numbers. Tier 3 means automated
and contractor numbers. The tier of each number is kept in the Contractor's number list.
Busy Hour means the clock hour with the most calls offered to a tier, all its numbers added together, in the most
recent January. For Tier 1 it is taken separately for each staffing window (weekday day, weekend day, evening,
overnight). For Tier 2 it is taken separately for weekdays and Saturdays.
F.3 Recovery times and service during recovery
Tier
Service restored within
Service level during recovery
Acceptable means
1
15 minutes, at any hour
Staffing able to answer 80% of Busy
Hour calls within 30 seconds
A live, trained agent. Spanish by a
bilingual agent or an interpreter. Calls
recorded. A recording alone is not
service.
2
4 hours, counted within the
number's open hours
Staffing able to take 60% of Busy Hour
calls with an average wait of no more
than 2 minutes
A live agent, in English and Spanish
3
24 hours
None set
Automated service or voicemail
If both of the Contractor's data centers are lost at once, Tier 1 calls will be delivered to the Company's Gas
Control desk within 60 minutes as a last resort, and the other times and levels in this section do not apply.
If the local telephone company's own switch fails, the times above do not apply to local numbers, provided the
Contractor asks the Company within 30 minutes to direct callers to the toll-free emergency number.
F.4 Contents of the Plan
The Plan will contain:
(a) every number, with its tier, its normal route and its recovery route;
(b) for each of the following events, what callers will notice, the steps to take in order, who takes each step,
and the expected time against F.3: loss of the Las Cruces building; loss of the Las Cruces network
connections; extended loss of utility power at Las Cruces; loss of one data center; loss of the toll-free

--- page 2 of 2 ---
MSA THG-2026-0417  Exhibit F
Page F-2
carrier or the local telephone company; loss of both data centers;
(c) a capacity statement showing that staffing at the recovery sites, trunks, redirect paths and backup network
connections can carry the Busy Hour at the F.3 level, with any shortfall or thin spot and what is being done
about it;
(d) who may activate the Plan, and the steps for returning to normal;
(e) notifications under F.5, and a contact list;
(f) the results of the last test, open items with an owner and a date, and the date and scope of the next test; and
(g) a single page for the Company's Gas Control desk.
F.5 Notices
For a Tier 1 Interruption the Contractor will telephone the Gas Control desk within 10 minutes of its beginning,
and will send written updates at least hourly until service is normal. For Tier 2 and Tier 3 the Contractor will
notify the Company's customer operations manager within 60 minutes. The Contractor will deliver a written
incident report within 5 business days after service returns to normal.
F.6 Tests
The Contractor will test the Plan twice a year, once in April or May and once in the fall no later than November
15. Each test will include live calls to Tier 1 numbers and every open item from the last test that is ready to be
tried. The Contractor will give at least 10 business days' written notice of the date and will report results within
15 business days. Tests of Tier 1 will not be held between 06:00 and 09:00 or between 16:00 and 20:00
Mountain time.
F.7 Upkeep
The first Plan is due by October 30, 2026. The Contractor will review it every October, and within 30 days after
any change to a number, carrier, data center or recovery site.
Tres Hermanas Gas Company
Halvorsen Contact Services, Inc.
/s/ Pamela Wheeler
Customer Operations Manager
September 14, 2026
/s/ Kyle Bishop
Director, Las Cruces Center
September 15, 2026
```

## Recovery\_site\_staffing\_winter\_2026-27.xlsx

[Open the file](inputs/Recovery_site_staffing_winter_2026-27.xlsx) · Excel workbook, 7 KB

**Sheet: Tier 1 emergency**

| Agents trained on the THGC emergency desk - outside the Las Cruces building |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Winter schedule, 1 Nov 2026 - 31 Mar 2027. S. Stephens, Workforce Management, 2026-10-07. Mountain time. |   |   |   |   |   |   |   |
| Window | Hours | Lubbock | of whom Spanish | Pueblo | of whom Spanish | At-home standby | of whom Spanish |
| Weekday day | Mon-Fri 07-19 | 9 | 4 | 6 | 3 | 0 | 0 |
| Weekend day | Sat-Sun 07-19 | 7 | 3 | 0 | 0 | 4 | 2 |
| Evening | 19-23, every day | 9 | 3 | 0 | 0 | 4 (Fri-Sun) | 2 |
| Overnight | 23-07, every day | 5 | 2 | 0 | 0 | 4 (Fri-Sun nights) | 2 |
| Figures are the fewest people actually on shift in that window after breaks and time off. They work other programs and move over when the Tier 1 profile is switched on. |   |   |   |   |   |   |   |
| At-home standby: four Las Cruces emergency agents take a laptop kit home and are on call from Friday 19:00 to Monday 07:00, 1 Nov to 31 Mar. The on-call text goes out from the NOC. |   |   |   |   |   |   |   |
| Any agent can bring the interpreter service on the line (888-555-0118, account 70733), all hours. |   |   |   |   |   |   |   |

**Sheet: Tier 2 customer service**

| Agents trained on THGC customer service - outside the Las Cruces building |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Winter schedule, same date and basis. These are different people from the Tier 1 sheet. |   |   |   |   |   |   |   |
| Window | Hours | Lubbock | of whom Spanish | Pueblo | of whom Spanish | Las Cruces at-home kits | of whom Spanish |
| Weekday | Mon-Fri 07-19 | 9 | 3 | 7 | 3 | 24 | 11 |
| Saturday | Sat 08-14 | 4 | 2 | 0 | 0 | 10 | 5 |
| At-home kits: assigned to named Las Cruces agents who take them home every night. Supervisors have the list. |   |   |   |   |   |   |   |
| Pueblo is open Monday to Friday 07-19 only. Lubbock is open around the clock. |   |   |   |   |   |   |   |

## Sean\_Harper\_failover\_notes.eml

[Open the file](inputs/Sean_Harper_failover_notes.eml) · email, 3 KB

```
From: Sean Harper <sean.harper@halvorsencontact.com>
To: Telecom Engineering <telecom-eng@halvorsencontact.com>
Cc: Jessica Rodriguez <jessica.rodriguez@halvorsencontact.com>, William Haddad <william.haddad@halvorsencontact.com>
Date: Mon, 12 Oct 2026 16:22:00 -0600
Subject: How the gas program fails over today

Jessica asked me to write down how the Tres Hermanas lines fail over since the June move, so whoever writes the plan has it in one place. No particular order.

ACD profiles. There are three on/off profiles in the ACD admin page, NOC can flip any of them:
  DR-THG-T1    emergency skills ring Lubbock and Pueblo together, plus at-home standby if they are signed in
  DR-THG-T2    customer service skills ring Lubbock, Pueblo and Las Cruces at-home kits
  DR-THG-BLDR  builders line straight to its voicemail box
They work the same whether PHX or DAL is running the ACD.

Local numbers. These are the odd ones out. They come in on the old PRI in the Las Cruces building, so the toll-free side can't move them. If the building goes dark the PRI drops and Border Valley sends the calls to our Dallas number on its own. If we evacuate and the power is still on, the PRI stays up. That's OK with DR-THG-T1 on, because the gateway still hands calls to PHX and they ring in Lubbock, but don't count on the gateway lasting. NOC should shut the PRI controller on LCR-VGW01 as part of leaving the building, so it's on the redirect before anything else happens. If NOC can't get to the gateway, call Border Valley repair and ask for the redirect by hand. Count on 34 minutes.

The redirect points at one number at a time. Today that's Dallas. If Dallas is the thing that's down, nobody notices anything since PHX is live, but have Border Valley repoint it to the Phoenix spare until Dallas is back.

If Border Valley's own Las Cruces switch goes down, the redirect goes down with it. Nothing we can do from here except get people onto the 888 number.

Network. WAN-1 to WAN-2 is automatic. Lose both and WAN-3 comes up by itself with only the gas seats on it. It needs nobody to touch it. Everybody has to sign in again, and I'd switch on DR-THG-T1 while they do. If WAN-3 goes too, treat it like losing the building.

TransWest. If it's only the Phoenix trunks, calls roll to Dallas. If TransWest itself is down, NOC activates THGC-ALT in the registry. Local numbers don't care. NOC has a robot placing a test call to 0142 through each carrier every 5 minutes, so we hear about it quickly.

Both data centers. TW-THGC-LAST in the TransWest portal, about 5 minutes. Local numbers need a call to Border Valley to repoint the redirect to Gas Control at 575-555-0190, 34 minutes again, and then shut the PRI if it hasn't dropped. Remember those are 6 lines for everything.

Who says go. Tier 1: the NOC shift lead, right away, no permission needed. Tier 2 and 3: Kyle Bishop, or Roy Fowler if Kyle can't be reached. Last resort: William, with Gas Control on the phone.

Going back. We wait until the cause is fixed and things have been steady for 60 minutes, then get an OK from Kyle and from Gas Control. Builders and Tier 2 go first, Tier 1 last. Test calls to every number that moved, both languages on 0142. We don't move Tier 1 back between 06:00 and 09:00 or between 16:00 and 20:00, and not in the middle of a cold snap.

Sean

Sean Harper
Lead Voice Engineer, Halvorsen Contact Services
575-555-0115
```

## THGC\_failover\_test\_results\_Apr2026.docx

[Open the file](inputs/THGC_failover_test_results_Apr2026.docx) · Word document, 38 KB

#### Failover test results: Tres Hermanas Gas program

Test dates: Wednesday, April 22, 2026, 09:00 to 13:00 MT, and Saturday, April 25, 2026, 08:00 to 08:30 MT  
Run by: NOC, Phoenix  
Report by: William Haddad, NOC manager  
First issued May 8, 2026. Follow-up table brought up to date September 30, 2026.

All times run from the moment the failure was simulated to the first live test call answered (or the first automated call completed), so they include the time to notice the failure. The test was run on the new platform in Phoenix and Dallas, which was already built for cutover in June.

##### Results

| **No.** | **What was failed**                       | **What happened**                                                                                     | **Time**                                            | **Target then** |
|---------|-------------------------------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------|-----------------|
| **1**   | Las Cruces building, Tier 1 toll-free     | NOC switched on the Tier 1 profile. Lubbock answered, then Pueblo.                                    | 7 min Lubbock, 9 min Pueblo                         | 15 min: met     |
| **2**   | Las Cruces building, Tier 1 local numbers | NOC phoned Border Valley Telecom and asked for a manual redirect.                                     | 34 min                                              | 15 min: missed  |
| **3**   | Las Cruces building, Tier 2               | Lubbock and Pueblo agents moved over, then Las Cruces at-home agents signed in.                       | 1 h 50 min Lubbock and Pueblo, 2 h 35 min at-home   | 4 h: met        |
| **4a**  | LCR-WAN-1 unplugged                       | Traffic moved to WAN-2. No calls dropped.                                                             | 3 sec                                               | \-              |
| **4b**  | WAN-1 and WAN-2 unplugged                 | Traffic moved to a loaner cellular unit. Calls in progress dropped, agents signed back in.            | 45 sec to path up                                   | \-              |
| **5**   | Phoenix data center                       | Toll-free calls rolled to Dallas trunks in 8 sec. ACD came up in Dallas. Agents had to sign in again. | 6 min Tier 1, 11 min all agents, 6 min pay by phone | 15 min: met     |
| **6**   | TransWest (toll-free carrier)             | RespOrg record changed by hand to Corvane.                                                            | 21 min                                              | 15 min: missed  |
| **7**   | At-home standby, Saturday                 | On-call text sent, four of four signed in.                                                            | 12 min                                              | 15 min: met     |
| **8**   | Utility power at Las Cruces               | Generator took the building. Ran 4 hours.                                                             | 11 sec                                              | \-              |

##### Follow-up

| **No.** | **Issue**                                                                                                                        | **What was done**                                                                                                                                                                                                        | **Status, Sept 30**                                                                                                |
|---------|----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **A1**  | Manual redirect of local numbers too slow (test 2)                                                                               | Automatic redirect on PRI failure ordered, BVT-26-07718. On July 15 the NOC dropped the PRI from the gateway and a single call to 575-555-0121 was answered in Lubbock 40 seconds later.                                 | Closed. Has not been tried with several calls at once. 575-555-0158 was added September 22 and has not been tried. |
| **A2**  | Carrier change too slow (test 6)                                                                                                 | THGC-ALT record staged and pre-approved. Retested September 9 in 11 minutes.                                                                                                                                             | Closed                                                                                                             |
| **A3**  | Two of six Pueblo emergency agents could not open the Tres Hermanas LeakDesk web app and had to phone the tickets to Gas Control | Pueblo's internet address range 198.51.100.32/28 has to go on the THGC allow list. Lubbock, the data centers and at-home agents are already on it. The other four had been set up one by one; the range covers everyone. | Open, with THGC IT since May 11. Workaround: phone the ticket to Gas Control.                                      |
| **A4**  | No route of last resort if Phoenix and Dallas are both down                                                                      | TW-THGC-LAST built August 20.                                                                                                                                                                                            | Open. Not yet tested.                                                                                              |

## THGC\_interval\_calls\_Jan2026.csv

[Open the file](inputs/THGC_interval_calls_Jan2026.csv) · CSV table, 410 KB

| date | interval\_start\_mt | dnis | offered | answered | abandoned | avg\_talk\_sec | avg\_wrap\_sec | avg\_handle\_sec |
|---|---|---|---|---|---|---|---|---|
| 2026-01-01 | 00:00 | 8885550142 | 1 | 1 | 0 | 483 | 54 | 537 |
| 2026-01-01 | 00:00 | 5755550121 | 1 | 1 | 0 | 464 | 52 | 516 |
| 2026-01-01 | 00:00 | 5755550147 | 1 | 1 | 0 | 299 | 55 | 354 |
| 2026-01-01 | 00:00 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 00:00 | 8885550160 | 4 | 4 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 00:30 | 8885550142 | 2 | 2 | 0 | 242 | 49 | 291 |
| 2026-01-01 | 00:30 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 00:30 | 5755550147 | 1 | 1 | 0 | 172 | 52 | 224 |
| 2026-01-01 | 00:30 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 00:30 | 8885550160 | 3 | 3 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 01:00 | 8885550142 | 2 | 2 | 0 | 335 | 55 | 390 |
| 2026-01-01 | 01:00 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 01:00 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 01:00 | 5755550170 | 2 | 2 | 0 | 165 | 50 | 215 |
| 2026-01-01 | 01:00 | 8885550160 | 2 | 2 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 01:30 | 8885550142 | 1 | 1 | 0 | 270 | 55 | 325 |
| 2026-01-01 | 01:30 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 01:30 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 01:30 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 01:30 | 8885550160 | 2 | 2 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 02:00 | 8885550142 | 1 | 1 | 0 | 573 | 51 | 624 |
| 2026-01-01 | 02:00 | 5755550121 | 1 | 1 | 0 | 250 | 50 | 300 |
| 2026-01-01 | 02:00 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 02:00 | 5755550170 | 1 | 1 | 0 | 146 | 57 | 203 |
| 2026-01-01 | 02:00 | 8885550160 | 6 | 6 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 02:30 | 8885550142 | 1 | 1 | 0 | 460 | 66 | 526 |
| 2026-01-01 | 02:30 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 02:30 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 02:30 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 02:30 | 8885550160 | 1 | 1 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 03:00 | 8885550142 | 2 | 2 | 0 | 270 | 56 | 326 |
| 2026-01-01 | 03:00 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 03:00 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 03:00 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 03:00 | 8885550160 | 1 | 1 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 03:30 | 8885550142 | 2 | 2 | 0 | 353 | 52 | 405 |
| 2026-01-01 | 03:30 | 5755550121 | 1 | 1 | 0 | 466 | 58 | 524 |
| 2026-01-01 | 03:30 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 03:30 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 03:30 | 8885550160 | 3 | 3 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 04:00 | 8885550142 | 3 | 3 | 0 | 317 | 67 | 384 |
| 2026-01-01 | 04:00 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 04:00 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 04:00 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 04:00 | 8885550160 | 1 | 1 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 04:30 | 8885550142 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 04:30 | 5755550121 | 2 | 2 | 0 | 185 | 49 | 234 |
| 2026-01-01 | 04:30 | 5755550147 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 04:30 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 04:30 | 8885550160 | 2 | 2 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 05:00 | 8885550142 | 6 | 6 | 0 | 319 | 55 | 374 |
| 2026-01-01 | 05:00 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 05:00 | 5755550147 | 1 | 1 | 0 | 441 | 54 | 495 |
| 2026-01-01 | 05:00 | 5755550170 | 1 | 1 | 0 | 174 | 50 | 224 |
| 2026-01-01 | 05:00 | 8885550160 | 3 | 3 | 0 | 165 | 0 | 165 |
| 2026-01-01 | 05:30 | 8885550142 | 1 | 1 | 0 | 276 | 56 | 332 |
| 2026-01-01 | 05:30 | 5755550121 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-01 | 05:30 | 5755550147 | 3 | 3 | 0 | 219 | 53 | 272 |
| 2026-01-01 | 05:30 | 5755550170 | 0 | 0 | 0 | 0 | 0 | 0 |

… (9,451 more rows in the original file)

## THGC\_numbers\_and\_routing.xlsx

[Open the file](inputs/THGC_numbers_and_routing.xlsx) · Excel workbook, 8 KB

**Sheet: Numbers**

| THGC program numbers (as routed today) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Halvorsen Contact Services, Voice Engineering. Updated 2026-10-05. Hours are Mountain time. |   |   |   |   |   |   |   |
| Number | What callers know it as | Type | Tier (Exh. F) | Hours | Carrier / where it lands | Normal route | Remarks |
| 888-555-0142 | Gas leak / emergency, all areas | Toll-free | 1 | 24x7 | TransWest, SIP to PHX | THGC-NORM &gt; ACD skill THG\_EMER\_EN, press 2 for THG\_EMER\_ES &gt; Las Cruces | Printed on bills and meters. Outbound caller ID for all emergency call-backs, registered with both TransWest and Corvane. |
| 575-555-0121 | Gas leak / emergency, Las Cruces local | Local | 1 | 24x7 | Border Valley Telecom PRI at Las Cruces | PRI &gt; LCR-VGW01 &gt; PHX SBC (DAL SBC second choice) &gt; THG\_EMER &gt; Las Cruces | In the phone book since the 80s. |
| 575-555-0147 | Gas leak / emergency, Deming &amp; Luna Co. local | Local | 1 | 24x7 | Border Valley Telecom PRI at Las Cruces | Same as 0121 |   |
| 575-555-0170 | Field technician line (techs calling the emergency desk) | Local | 1 | 24x7 | Border Valley Telecom PRI at Las Cruces | PRI &gt; LCR-VGW01 &gt; ACD skill THG\_EMER\_EN &gt; Las Cruces | Not published. Programmed in the truck phones. |
| 888-555-0150 | Customer service &amp; billing | Toll-free | 2 | Mon-Fri 07-19, Sat 08-14 | TransWest, SIP to PHX | THGC-NORM &gt; THG\_CSR\_EN &gt; Las Cruces | Closed New Year's Day, Thanksgiving, Christmas. |
| 888-555-0151 | Atención al cliente (Spanish) | Toll-free | 2 | Mon-Fri 07-19, Sat 08-14 | TransWest, SIP to PHX | THGC-NORM &gt; THG\_CSR\_ES &gt; Las Cruces | Holidays as 0150. |
| 888-555-0156 | Start / stop / move service | Toll-free | 2 | Mon-Fri 07-19, Sat 08-14 | TransWest, SIP to PHX | THGC-NORM &gt; THG\_CSR\_EN &gt; Las Cruces | Holidays as 0150. |
| 575-555-0158 | Las Cruces office main number | Local | 2 | Mon-Fri 08-17 | Border Valley Telecom PRI at Las Cruces | PRI &gt; LCR-VGW01 &gt; THG\_CSR\_EN &gt; Las Cruces | Moved to us 2026-09-22. About 20 calls a day so far. |
| 888-555-0160 | Pay by phone (automated) | Toll-free | 3 | 24x7 | TransWest, SIP to PHX | THGC-NORM &gt; IVR THG\_PAY, runs at PHX with a copy at DAL. No agents. | "0" for agent goes to THG\_CSR\_EN in open hours. |
| 888-555-0164 | Builders &amp; contractors, new service | Toll-free | 3 | Mon-Fri 08-17 | TransWest, SIP to PHX | THGC-NORM &gt; THG\_BLDR (2 agents) &gt; Las Cruces | Voicemail box THG\_BLDR\_VM on the ACD already takes after-hours messages. |

**Sheet: Toll-free routing**

| Toll-free routing records |   |   |   |
|---|---|---|---|
| HCS is the RespOrg for all six THGC toll-free numbers. THGC is the subscriber. |   |   |   |
| Record / route plan | Where it is changed | What it does | State |
| THGC-NORM | TFN Registry customer record | All six numbers to TransWest (primary carrier) | Active |
| THGC-ALT | TFN Registry customer record | All six numbers to Corvane Communications (second carrier), SIP to PHX and DAL | Staged, pre-approved |
| TW-THGC-01 | TransWest portal route list | PHX trunk group first. If PHX is busy or does not answer, DAL trunk group after 8 seconds, automatic | Active |
| TW-THGC-LAST | TransWest portal route list | 888-555-0142 to Gas Control hunt group 575-555-0190 (6 lines). When all 6 are busy, and for the other five numbers, plays the recorded network announcement (EN/ES: leave the area and call 911 if you smell gas; other business call back later) | Built 2026-08-20, off |
