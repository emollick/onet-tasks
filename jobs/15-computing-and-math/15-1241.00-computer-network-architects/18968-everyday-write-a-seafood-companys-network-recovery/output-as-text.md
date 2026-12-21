# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RavenStrait\_Network\_DR\_Plan.docx

[Open the file](output/RavenStrait_Network_DR_Plan.docx) · Word document, 183 KB

**NETWORK DOWN: WHAT TO DO**

Raven Strait Seafoods. Wall page of the network disaster recovery plan, issue 1. All times are hours:minutes **from the moment the service stopped**.

**1 Write down the time it stopped, then call**

[TABLE]

**2 Get a decision by 0:45 at the latest**

| **Charlotte Little** 206-555-0112 | **Deborah Novak** 206-555-0118 | **Svetlana Valdez** 206-555-0131 |
|-----------------------------------|--------------------------------|----------------------------------|

The first one reached decides alone. If nobody is reached by 0:45, the Salmon Bay on-call engineer declares and tells us afterwards.

**3 Which event is it?**

[TABLE]

**4 Server room lost: the clock**

| **By** | **Who**  | **What**                                                                                                                                                     | **Target** |
|--------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 0:45   | Svetlana | **Call Olympic Voice 800-555-0188**, account RSS-7731: point the trunk at Spokane. Passcode is in the vault. Only Svetlana or Lorraine Harrison can do this. | \-         |
| 0:55   | Sven     | Commodore Way cut off from the sites ("fenced"). **Nothing is started at Spokane before this.**                                                              | \-         |
| 1:05   | Svetlana | Sign-in, name lookup and addresses from Spokane                                                                                                              | 2:00       |
| 1:30   | Sven     | Refrigeration monitoring and alarm texts back                                                                                                                | 2:00       |
| 1:45   | Svetlana | Phones back (2:00 if Olympic Voice takes its full hour)                                                                                                      | 2:00       |
| 2:20   | Svetlana | Remote access VPN back                                                                                                                                       | 4:00       |
| 2:30   | Sven     | Production and case labels back. Stations resend their records.                                                                                              | 4:00       |
| 3:50   | Svetlana | ERP back (4:05 at worst). Time clocks at 3:05, EDI at 4:35, shared files at 13:20.                                                                           | 8:00       |

**5 Until it is back**

[TABLE]

**Network disaster recovery plan**

Raven Strait Seafoods, Inc. Prepared by Salmon Bay Marine Networks under agreement SB-MSA-2024-07.

[TABLE]

**Contents**

[1. What we can meet and what we cannot 3](#what-we-can-meet-and-what-we-cannot)

[2. Who declares and who does what 4](#who-declares-and-who-does-what)

[3. Event 1: the Commodore Way server room is lost 7](#event-1-the-commodore-way-server-room-is-lost)

[4. Event 2: Commodore Way loses a carrier 14](#event-2-commodore-way-loses-a-carrier)

[5. Event 3: Dutch Harbor loses its links 15](#event-3-dutch-harbor-loses-its-links)

[6. Event 4: earthquake, Seattle out of reach 17](#event-4-earthquake-seattle-out-of-reach)

[7. Going back to Commodore Way 19](#going-back-to-commodore-way)

[8. To fix before January 13 21](#to-fix-before-january-13)

[9. Testing and keeping the plan current 22](#testing-and-keeping-the-plan-current)

[Appendix A. Contacts 23](#appendix-a.-contacts)

[Appendix B. Servers and addresses 24](#appendix-b.-servers-and-addresses)

[Appendix C. Sources and assumptions 25](#appendix-c.-sources-and-assumptions)

[TABLE]

#### 1. What we can meet and what we cannot

If the server room is lost in season, every service with a target of 8 hours or less is back within its target, using two engineers, the equipment in Spokane and the times measured on November 8, 2026. In November most of them were late because the steps were run one after another in the old order, and because the decision took 55 minutes. Apart from the decision, nothing here is assumed to go faster than it did in November.

Server room lost: time back, from the start of the outage, against in-season targets

[TABLE]

Times in brackets apply if Olympic Voice uses the full 60 minutes it commits to. In November it took 45. The ERP test copy is not recovered, as agreed. Off-season targets are the same or longer, so the same plan meets them.

**The other events.** With one carrier down, every target is met: VPN is the slowest, back at 1:30. With both down, the times are those above. If Dutch Harbor loses only its fiber, it is back on satellite in 70 seconds. If it is cut off completely, targets there are missed (line E). After an earthquake, the three plants are back within target, except for the phones (line D).

##### 1.1 Targets we cannot meet with what we have today

|     | **What falls short**                                                                                                                                                                                                            | **By how much**                                                                                              | **What our people do meanwhile**                                                                                                  | **Fix** |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|---------|
| A   | **Production data.** The database is copied every 30 min. Oldest copy in 90 days: 34 min. Limit: 15 min.                                                                                                                        | 19 min                                                                                                       | Stations hold up to 72 h of case records. Every station resends from one hour before the outage (step 11).                        | F2      |
| B   | **Shared files data.** One copy a night. Oldest copy 27 h 40 min. Limit: 24 h.                                                                                                                                                  | 3 h 40 min                                                                                                   | Work from email copies. HACCP and observer paperwork is on paper at the plants.                                                   | F3      |
| C   | **EDI with Norquist Foodservice and Tanabe Surimi.** They do not accept the Spokane address. Their change form takes one full business day, Monday to Friday.                                                                   | Up to 58 h in an ordinary week (lost early Friday, back Monday evening). One day more over a Monday holiday. | Orders by email or phone to the sales desk. Change forms go out the moment we declare.                                            | F4      |
| D   | **Phones after an earthquake (event 4).** Olympic Voice acts only for S. Valdez or L. Harrison. Both are in Seattle.                                                                                                            | No limit. Main numbers stay down until one of them is reached.                                               | Cell phones. Satellite phones at Dutch Harbor and Kodiak.                                                                         | F5      |
| E   | **Dutch Harbor cut off completely (event 3).** No central monitoring, phones or production server until a link is back. The spare satellite terminal and spare firewall are both in Seattle, 2 to 4 days away by air in winter. | Production: 45 to 93 h over its 4 h target. Up to 25 h past the 72 h the label stations can hold.            | Rounds every 30 min, satellite phone, stations print on their own. After 72 h, cases are marked by hand and lots traced on paper. | F6, F14 |
| F   | **Reporting and cameras if the room is destroyed.** Spokane has 12 GB of server memory left. Reporting needs 64 GB, cameras 32 GB.                                                                                              | As long as Commodore Way is out beyond 10 and 5 working days                                                 | Do without reports. Guard walks the gate at Harbor Island.                                                                        | None    |
| G   | **Harbor Island in event 4.** The site itself is gone, so nothing there can be monitored and the 16 spare desks are gone too.                                                                                                   | Until the site is usable                                                                                     | Jesse Price's people, if it is safe to enter. Office staff work from home.                                                        | None    |

Fixes F1 to F16 are listed with names and dates in section 8. None needs new equipment or a new contract.

##### 1.2 Met, but with nothing to spare

- **Telephones.** If the decision comes at 0:45 and Olympic Voice takes its full hour, phones are back at exactly 2:00. Any delay in declaring or in making that call misses the target by the same amount.

- **The new order has not been run yet.** Each step was timed in November, but one after another. This plan runs two at a time on the one Spokane server. A two-hour drill is proposed for January 10 (F15).

- **While we run from Spokane there is no third site.** Spokane is one server, one switch, one firewall and one circuit. Backups sit in the same rack. A second failure there would stop the company until it is repaired.

#### 2. Who declares and who does what

##### 2.1 The decision

**Who:** Charlotte Little, then Deborah Novak, then Svetlana Valdez. The first one reached decides alone and does not wait for the others.

**By when:** Salmon Bay calls within 15 minutes of the alarm. The decision is due 30 minutes after that first call, so **0:45 is the latest**. If none of the three has been reached by then, the Salmon Bay on-call engineer may declare and tells them afterwards.

**How:** the person deciding says on the bridge: "This is \[name\]. I declare \[event\] at \[time\]." T. Crabtree writes it in the log.

| **Event**                            | **Declare?**                                          | **Latest**                                          | **If undecided**                              |
|--------------------------------------|-------------------------------------------------------|-----------------------------------------------------|-----------------------------------------------|
| 1\. Server room lost                 | Yes                                                   | 0:45. If mains power has failed, 0:25 (section 3.4) | On-call engineer declares                     |
| 2\. One carrier down                 | No. S. Valdez acts on her own authority               | VPN and EDI names changed by 0:30                   | On-call engineer changes them                 |
| 2\. Both carriers down               | Yes. Treated as server room lost                      | 0:45                                                | On-call engineer declares                     |
| 3\. Dutch Harbor fiber down          | No. The link changes over by itself                   | \-                                                  | \-                                            |
| 3\. Dutch Harbor cut off             | Yes. Wanda Wong starts plant measures without waiting | 0:45                                                | On-call engineer declares                     |
| 4\. Earthquake, Seattle out of reach | Yes                                                   | 0:45                                                | S. Wagner declares. This is the expected case |

A declaration can be withdrawn until the first server is started at Spokane (step 8). Undo the fence, the phone redirect and the name changes. After that we stay at Spokane and return only as section 7 describes, even if Commodore Way comes back an hour later.

##### 2.2 Roles

[TABLE]

The on-call engineer is S. Wagner first and T. Crabtree second. When T. Crabtree is on call he takes S. Wagner's part.

##### 2.3 The first 45 minutes

[TABLE]

If S. Valdez is not at a working connection by 0:45, she or L. Harrison still makes the Olympic Voice call from any phone, and T. Crabtree takes her keyboard steps until she is online.

##### 2.4 What people do until each service is back

| **Service**                  | **Until it is back**                                                                                                                                                                                                             |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Refrigeration monitoring** | Walk rounds every 30 min. Log suction pressure, ammonia ppm and room temperature on the paper sheet. Local panel horn and strobe work without the network. Stop only when S. Wagner confirms that a test alarm text has arrived. |
| **Telephones**               | Cell phones. Satellite phone in the plant office at Dutch Harbor and Kodiak. 911 from the outlying sites still goes out on their local line. At Commodore Way call 911 by cell.                                                  |
| **Sign-in**                  | Stay signed in. Do not restart or sign out of a working machine.                                                                                                                                                                 |
| **Production and labels**    | Keep packing and printing. Stations hold up to 72 h of records. Resend from the station menu when told. After 72 h: mark cases by hand, trace lots on paper.                                                                     |
| **VPN, email**               | Cell phone and webmail. Microsoft 365 works from any internet connection.                                                                                                                                                        |
| **ERP, EDI**                 | Sales holds orders on the paper order pad. No bills of lading from the system. Partners order by email or phone to the sales desk.                                                                                               |
| **Shared files**             | Work from email copies.                                                                                                                                                                                                          |
| **Time clocks**              | Nothing to do. Clocks store punches for 7 days.                                                                                                                                                                                  |

#### 3. Event 1: the Commodore Way server room is lost

**Use this section** for fire, water, loss of power or cooling, or failure of anything in that room that everything else depends on: SEA-HUB1, the SEA-CORE switches or the SEA-SAN1 storage. We hold no spare for these. Use it also for any smaller fault there that will keep refrigeration, phones or sign-in off past 0:45.

##### 3.1 The clock

(picture: Bar chart of recovery steps 1 to 16 from 0:00 to 4:35 after the outage, with S. Wagner and S. Valdez working in parallel. Refrigeration is back at 1:30 and phones at 1:45 against 2:00 targets.)

Server room lost, decision at the latest allowed moment. Step 17, shared files, starts at 3:50 and runs unattended to 13:20.

Steps in order. Minutes are those measured on November 8, 2026.

| **Step** | **Action**                              | **Who**       | **Start** | **End**   | **Min** | **Needs** | **Nov. step** |
|----------|-----------------------------------------|---------------|-----------|-----------|---------|-----------|---------------|
| 1        | Confirm the loss by a second path       | S. Wagner     | 0:00      | 0:15      | 15      | \-        | 1             |
| 2        | Decide and declare                      | Section 2.1   | 0:15      | 0:45      | 30      | 1         | 2             |
| 3        | Ask Olympic Voice to redirect the trunk | S. Valdez     | 0:45      | 0:50      | 5       | 2         | 11            |
|          | Trunk redirected (waiting)              | Olympic Voice | 0:50      | 1:30      | 40      |           | 11            |
| 4        | **Fence Commodore Way**                 | S. Wagner     | 0:45      | 0:55      | 10      | 2         | 3             |
| 5        | Sign-in, DNS, DHCP from Spokane         | S. Valdez     | 0:55      | **1:05**  | 10      | 4         | 5             |
| 6        | Server subnet up at Spokane             | S. Wagner     | 0:55      | 1:10      | 15      | 4         | 4             |
| 7        | VPN and EDI names moved                 | S. Valdez     | 1:05      | 1:20      | 15      | 2         | 13            |
|          | Old name records run out (waiting)      | \-            | 1:20      | 2:20      | 60      |           | 13            |
| 8        | **Refrigeration monitoring**            | S. Wagner     | 1:10      | **1:30**  | 20      | 5, 6      | 10            |
| 9        | **Telephones**                          | S. Valdez     | 1:30      | **1:45**  | 15      | 3, 5      | 12            |
| 10       | Production database                     | S. Wagner     | 1:30      | 2:00      | 30      | 5, 6      | 8             |
| 11       | Production application, labels          | S. Wagner     | 2:00      | **2:30**  | 30      | 10        | 9             |
| 12       | VPN sign-in test                        | S. Valdez     | 2:20      | **2:20**  | \-      | 5, 7      | 13            |
| 13       | ERP database                            | S. Valdez     | 1:45      | 3:15      | 90      | 5, 6      | 6             |
| 14       | ERP application                         | S. Valdez     | 3:15      | **3:50**  | 35      | 13        | 7             |
| 15       | Time clocks                             | S. Wagner     | 2:30      | **3:05**  | 35      | 5, 6      | 15            |
| 16       | EDI                                     | S. Valdez     | 3:50      | **4:35**  | 45      | 7, 14     | 14            |
| 17       | Shared files, unattended                | S. Wagner     | 3:50      | **13:20** | 570     | 5, 6      | 16            |

The limit for step 2 is the agreed 30 minutes, not the 55 it took in November. If Olympic Voice takes its full 60 minutes, steps 9, 13, 14, 16 and 17 each end 15 minutes later. Step 12 is done while the ERP consistency check runs (55 of the 90 minutes in step 13). Step 17 is 3,800 GB at the measured 400 GB an hour. It waits until the ERP is up, so that the restore does not slow the ERP down.

##### 3.2 The steps

Passwords, the Olympic Voice passcode, console server addresses and recovery keys are in the vault RSS-Recovery. Commands are for the Cisco routers and switches. Type them as shown after signing in and entering enable.

###### Step 1. Confirm the loss

0:00 to 0:15 \| S. Wagner \| Do not act on one alarm alone

1.  Connect to SEA-OOB1 over the cellular network. Open the SEA-HUB1 console and test both carriers:

**\[SEA-HUB1#\]** ping vrf CARRIER-A 198.51.100.1

**\[SEA-HUB1#\]** ping vrf CARRIER-B 192.0.2.65

2.  From Spokane, see whether Commodore Way is still connected. Neighbors 172.20.10.1 and 172.20.11.1 are Commodore Way over Carrier A and B:

**\[SPO-HUB1#\]** show bgp ipv4 unicast summary

3.  Call S. Valdez or anyone in the building. Is there power, fire, water? Nobody enters if it is not safe.

4.  Read the result from this table.

| **SEA-OOB1 answers?** | **What you find**                                                   | **Event**                              |
|-----------------------|---------------------------------------------------------------------|----------------------------------------|
| Yes                   | One carrier ping fails                                              | 2, one carrier: section 4.2 or 4.3     |
| Yes                   | Both carrier pings fail, SEA-HUB1 healthy                           | 2, both carriers: section 4.4          |
| Yes                   | SEA-HUB1, SEA-CORE or the servers do not respond                    | 1: carry on here                       |
| Yes                   | Building reports mains failure                                      | 1, power: section 3.4, decide by 0:25  |
| No                    | Both neighbors down                                                 | 1: carry on here, use card B in step 4 |
| No                    | Both neighbors down, Harbor Island also down, Seattle not answering | 4: section 6                           |

###### Step 2. Decide and declare

0:15 to 0:45 \| C. Little, D. Novak or S. Valdez \| Section 2.1

**Done when:** someone with authority has said so on the bridge and the time is in the log.

###### Step 3. Ask Olympic Voice to redirect the trunk

0:45 to 0:50 \| S. Valdez (L. Harrison) \| The hour runs from this call

1.  Call **800-555-0188**. Give account **RSS-7731** and the spoken passcode from the vault.

2.  Say: "Redirect our SIP trunk to our Spokane address, **203.0.113.20**." Write down the ticket number, the name and the time.

3.  If it is not done 40 minutes after the call, ring again. They commit to 60.

**Done when:** the call is logged. Do not wait for the redirect. Go to step 5.

###### Step 4. Fence Commodore Way

0:45 to 0:55 \| S. Wagner (T. Crabtree) \| Must be finished before step 6

| **Why it comes first.** All sites prefer Commodore Way to Spokane. If SEA-HUB1 is up, or comes back when the power returns, every site turns back to it and loses the servers at Spokane. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**Card A: SEA-OOB1 answers**

1.  If the servers can still be reached, shut down these eight first: SEA-REF1, PRD1, PRD2, ERP1, ERP2, EDI1, TIM1, FS1. Hosts are at 10.20.99.21 and 10.20.99.22. Do it before the next line, because the console server has no connection to the hosts. Leave SEA-DC1 and SEA-UC1 alone.

2.  On the SEA-HUB1 console:

**\[SEA-HUB1#\]** configure terminal

interface Tunnel10

shutdown

interface Tunnel11

shutdown

end

write memory

3.  If any of the eight servers could not be shut down, cut their subnet off on the SEA-CORE1 console:

**\[SEA-CORE1#\]** configure terminal

interface Vlan210

shutdown

end

write memory

4.  write memory matters. Without it the tunnels come back when the router restarts.

**Card B: SEA-OOB1 does not answer.** Fence from the other end. The clock allows the same 10 minutes, but this has not been timed (F9).

1.  On **SPO-HUB1**, then on each site router that answers: HIC-RTR1 **10.31.99.1**, BLI-RTR1 **10.32.99.1**, DUT-RTR1 **10.33.99.1**, KDK-RTR1 **10.34.99.1**. Reach them from Spokane. T. Crabtree takes two of the four.

2.  On the site routers, first check that the Spokane neighbor 172.20.20.1 is up. Never touch Tunnel20: it is the one you are using.

**\[site#\]** show bgp ipv4 unicast summary

**\[site#\]** configure terminal

interface Tunnel10

shutdown

interface Tunnel11

shutdown

end

write memory

3.  Watch for SEA-OOB1. The moment it answers, run card A as well. Leave card B in place until the return (section 7).

4.  A site that was off the air has not been fenced. Do it as soon as it reconnects.

**Done when:** on SPO-HUB1, neighbors 172.20.10.1 and 172.20.11.1 are no longer established, and ping 10.20.99.1 fails.

###### Step 5. Sign-in, DNS and DHCP from Spokane

0:55 to 1:05 \| S. Valdez (T. Crabtree)

1.  SPO-DC2 (10.60.10.11) is always running and every site already lists it second. Check from a machine at any site: nslookup SEA-REF1 10.60.10.11 must give 10.20.10.20.

2.  On SPO-DC2, tell DHCP that its partner is down. The relationship name is shown by the first command:

**\[PS\>\]** Get-DhcpServerv4Failover

**\[PS\>\]** Set-DhcpServerv4Failover -Name "\<name\>" -PartnerDown

3.  **Leave the AD roles alone.** Seize them only once it is certain that SEA-DC1 will never return, and then never start SEA-DC1 again. That is not a job for the first night.

**Done when:** a user at an outlying site signs in and a restarted machine gets an address.

###### Step 6. Bring up the server subnet at Spokane

0:55 to 1:10 \| S. Wagner (T. Crabtree) \| Only after step 4

1.  Check that VLAN 210 is carried on the switch port to the router. It was missing in November and has been saved since.

**\[SPO-SW1#\]** show interfaces GigabitEthernet1/0/1 trunk

2.  If 210 is not in the list:

**\[SPO-SW1#\]** configure terminal

interface GigabitEthernet1/0/1

switchport trunk allowed vlan add 210

end

write memory

3.  Open the subnet:

**\[SPO-HUB1#\]** configure terminal

interface GigabitEthernet0/0/1.210

no shutdown

end

write memory

**\[SPO-HUB1#\]** show ip interface brief \| include 0/0/1.210

4.  On all four site routers, check that the route now points to Spokane and that it answers. For Dutch Harbor:

**\[DUT-RTR1#\]** show ip route 10.20.10.0

**\[DUT-RTR1#\]** ping 10.20.10.1 source 10.33.10.1

5.  The route must read **via 172.20.20.1**. If it reads 172.20.10.1 or 172.20.11.1, the fence has failed: go back to step 4. Sources for the other sites: 10.31.10.1, 10.32.10.1, 10.34.10.1.

**Done when:** all four sites show 172.20.20.1 and the ping answers. The firewall rule DR-SERVERS on SPO-FW1 is already loaded.

###### Step 7. Move the VPN and EDI names to Spokane

1:05 to 1:20 \| S. Valdez (on-call engineer) \| Then 60 min for old records to run out

1.  In the DNS host portal change vpn.ravenstraitseafoods.com to **203.0.113.10** and edi.ravenstraitseafoods.com to **203.0.113.12**.

2.  Check both from an outside resolver, for example a cell phone off the office network.

3.  **S. Ellis** sends the partner change forms to Norquist and Tanabe as soon as we declare, without waiting for this step. New address: 203.0.113.12. Skip if F4 is complete.

**Done when:** both names show the Spokane addresses. VPN is tested in step 12.

###### Step 8. Refrigeration monitoring and alarm texts

1:10 to 1:30 \| S. Wagner (T. Crabtree) \| First server started

1.  On SPO-HV1 (10.60.99.21) start SEA-REF1 from its newest good replica. Address stays 10.20.10.20.

2.  Check that it reads the refrigeration controllers at Harbor Island, Bellingham, Dutch Harbor and Kodiak, with times that move.

3.  Send a test alarm text. Each engine room confirms that it has arrived.

4.  Tell each engine room that it may stop paper rounds. Log the gap in the record: up to 9 minutes of readings, plus the outage.

**Done when:** all four sites are read live and the text has been received.

###### Step 9. Telephones

1:30 to 1:45, or 1:45 to 2:00 \| S. Valdez (T. Crabtree) \| When Olympic Voice confirms

1.  Phones move to SPO-UC2 (10.60.10.30) by themselves. On SPO-UC2 check that phones at all four sites are registered. Restart any that are not.

2.  Make four test calls: in to a main number from a cell phone, out to a cell phone, site to site, and in to Dutch Harbor. **Do not test 911.**

**Done when:** all four calls have clear sound both ways.

###### Step 10. Production database

1:30 to 2:00 \| S. Wagner (T. Crabtree)

1.  Start SEA-PRD1 (10.20.10.41) from its newest good replica. **Write down the time of that copy.** Step 11 needs it.

2.  Check that the database opens without errors and that the last case record matches the time of the copy.

**Done when:** the database is open and the copy time is in the log.

###### Step 11. Production application and labels

2:00 to 2:30 \| S. Wagner, with each plant

1.  Start SEA-PRD2 (10.20.10.42). Print a test label at Bellingham and find it in the database.

2.  Ring Bellingham, Dutch Harbor and Kodiak. Every station resends its held records from the station menu, **starting one hour before the outage**, to cover the gap since the last copy.

3.  Each plant compares its case count for the shift with the server. Any difference goes to W. Wong.

**Done when:** the test label is found and all three plants report matching counts.

###### Step 12. VPN sign-in test

2:20 \| S. Valdez \| While the ERP check in step 13 runs

1.  From a home connection, sign in by name, not by address. Open a production screen.

2.  S. Ellis tells office staff that they may connect. SPO-FW1 takes 100 at a time. Commodore Way has 58 users.

**Done when:** sign-in by name works.

###### Step 13. ERP database

1:45 to 3:15 \| S. Valdez (T. Crabtree) \| 90 min, of which the check is 55

1.  On the Spokane copy of SEA-ERP1 (10.20.10.51) apply every transaction log that has arrived. Turn off the log copy and restore jobs.

2.  Bring the database online, then run the consistency check:

RESTORE DATABASE \[\<name\>\] WITH RECOVERY;

DBCC CHECKDB (\[\<name\>\]) WITH NO_INFOMSGS;

3.  Note the time of the last transaction. Up to 22 minutes before the outage may be missing.

**Done when:** the check reports no errors.

###### Step 14. ERP application

3:15 to 3:50 \| S. Valdez, with S. Ellis

1.  Start SEA-ERP2 (10.20.10.52). Enter one test order, ship it and cancel it.

2.  S. Ellis has the orders and landings entered since the last transaction checked and keyed again, then the paper order pads.

**Done when:** S. Ellis agrees that the test order is right.

###### Step 15. Time clocks

2:30 to 3:05 \| S. Wagner (T. Crabtree)

1.  Start SEA-TIM1 (10.20.10.58) from its newest replica. Collect punches from the clocks at every site.

**Done when:** punches from the time of the outage show for each site.

###### Step 16. EDI

3:50 to 4:35 \| S. Valdez (T. Crabtree)

1.  Start SEA-EDI1 (10.20.10.55). Exchange a test file with Westlake and Pacific Larder.

2.  Ask partners to resend anything from the 90 minutes before the outage. Check for duplicate orders.

3.  Harbor Reefer and Columbia also accept the Spokane address. Norquist and Tanabe stay on email and phone until they confirm the change.

**Done when:** test files pass in both directions.

###### Step 17. Shared files

Start 3:50, back 13:20 \| S. Wagner \| 9 h 30 min unattended

1.  Create a new SEA-FS1 (10.20.10.60, 16 GB memory) on SPO-HV1 and start the full restore from SPO-BKP1 (10.60.10.40).

2.  Check that it is running at about 400 GB an hour. Look again every 3 hours.

**Done when:** users open files in their department folders. Files saved since the last nightly copy are gone and have to come from email copies.

##### 3.3 Once the steps are done

- **Do not start reporting, cameras or the ERP test copy.** The eight servers use 296 GB of the 308 GB available. There is no room.

- Back up the running servers to SPO-BKP1 every night from the first night. Check it every morning. It is in the same rack, so it protects against a failed disk or a mistake, not against losing Spokane.

- Check twice a day that Commodore Way is still fenced, and after any report that its power is back.

- If SPO-HUB1, SPO-SW1, SPO-FW1 or SPO-HV1 fails: Palouse remote hands, 509-555-0102, customer 2290, at the rack in 30 minutes. If the circuit fails: Inland Northwest Fiber, 800-555-0174, INF-SPK-1180, repair target 4 h.

- If the room is destroyed, S. Valdez decides with Salmon Bay within the first week whether to seize the AD roles. We stay at Spokane until a room is ready. We hold no replacement equipment and have no date for it.

##### 3.4 If it is the mains power

The batteries last about 35 minutes and there is no generator. They also feed the console server SEA-OOB1. If we wait until 0:45, we lose both the clean shutdown and the easy way to fence. **Clock 0:00 here is the moment the mains failed.**

[TABLE]

When the mains return, SEA-HUB1 starts by itself. If it was fenced with card A and saved, it stays cut off. If not, only card B keeps the sites at Spokane, so run card B as soon as SEA-OOB1 goes silent.

#### 4. Event 2: Commodore Way loses a carrier

##### 4.1 Which one is down

Use step 1 in section 3.2. Carrier A is Cascade Metro Fiber, a buried cable. Carrier B is Interbay Fixed Wireless, a dish on the roof. Cascade also serves Harbor Island, which moves to its 5G backup by itself. Ask about both when you call.

##### 4.2 Carrier B only

Nobody will notice. This was tested on November 8. No declaration.

1.  S. Wagner calls Interbay, **206-555-0165**, quote **IFW-00871**. They answer within 60 minutes and aim to repair by the next business day.

2.  Tell S. Valdez that Commodore Way is on one carrier. Until it is repaired, loss of Carrier A is event 4.4.

##### 4.3 Carrier A only

No declaration. **VPN and EDI stay down until their names are changed by hand.**

| **Clock**    | **Who**                      | **Action**                                                                                                                                 |
|--------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| 0:00         | Automatic                    | Site tunnels move to Carrier B within 30 seconds. Olympic Voice sends calls there too.                                                     |
| By 0:15      | S. Wagner                    | Confirms, then calls S. Valdez. Calls Cascade, **800-555-0121**, quote **CMF-WA-204417**. Repair target 8 hours.                           |
| 0:15 to 0:30 | S. Valdez (on-call engineer) | DNS host portal: vpn to **192.0.2.74**, edi to **192.0.2.76**. Do not wait to hear about the repair. All six partners accept this address. |
| **1:30**     | S. Valdez                    | Old name records have run out. Test VPN and one EDI file. **VPN back 2:30 inside its 4:00 target**, EDI inside its 24:00.                  |

**While on Carrier B** we have 300 Mbps instead of 1,000. Check that copies to Spokane stay on time. **Going back:** leave the names on Carrier B until Carrier A has been steady for 24 hours. Then S. Valdez changes them to 198.51.100.10 (VPN) and 198.51.100.12 (EDI) outside office hours. Tunnels and calls return by themselves.

##### 4.4 Both carriers

**Declare by 0:45 and run section 3.** The targets are 2 hours. Cascade aims for 8 and Interbay for the next business day, so do not wait for the repair. If either carrier is back and steady before someone declares, stand down and treat it as one carrier. T. Crabtree opens both tickets (numbers above). Clock and steps are those in section 3. These things differ:

- **The servers are still running and 58 people can still use them.** Anything they enter after the sites are cut off will not be at Spokane. S. Ellis tells the office to stop entering and sign out at the moment we declare.

- **Fencing works through SEA-OOB1**, which has its own cellular link. Use card A. The hosts cannot be reached from outside, so someone in the building shuts down the eight servers, or use the SEA-CORE1 lines in card A.

- **Nobody can work from the building.** S. Valdez makes the Olympic Voice call by cell, then goes to Harbor Island or home. T. Crabtree does her keyboard steps until she is online.

- **Keep the disks at Commodore Way as they are.** They hold the records made since the last copy. S. Ellis and W. Wong settle the differences at the return (section 7).

- **When a carrier comes back, stay at Spokane.** Return only in a planned window.

#### 5. Event 3: Dutch Harbor loses its links

##### 5.1 Fiber down, satellite working

DUT-FW1 moves to the satellite by itself. The tunnels were back in **70 seconds** on November 8, so every target is met. No declaration and nothing to do at the plant.

1.  S. Wagner checks that DUT-RTR1 is connected: on SEA-HUB1, show bgp ipv4 unicast summary lists 172.20.10.33 as up.

2.  Call Aleutian Cable, **800-555-0147**, quote **ACC-UNA-0093**. Shore plant repairs are aimed at 24 hours. **A subsea break needs a cable ship and they give no time**, so ask at once which it is.

3.  Check Kodiak. It is on the same cable company (ACC-KOD-0041) and changes over by itself in about 65 seconds.

4.  Tell W. Wong that the plant is on its last link. The satellite gives 150 Mbps down and 20 up, against 50 each way on fiber. Keep large uploads for after the shift.

5.  W. Wong checks that the satellite phone is charged, and keeps snow and ice off the dish.

6.  For a subsea break, S. Wagner calls W. Wong once a day until the fiber is back. The return to fiber is automatic.

##### 5.2 All outside communications lost

The plant is on its own. Packing, label printing, the refrigeration panel with its horn and strobe, and machines already signed in all carry on. Email, main phone numbers, central monitoring, the ERP and alarm texts from Dutch Harbor do not. The rest of the company is not affected.

| **911 at Dutch Harbor:** desk phones use the local line on DUT-RTR1. If that router is dead, so is 911 from the desk phones. Use a cell phone, or the satellite phone. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **Clock**    | **Who**                          | **Action**                                                                                                                                           |
|--------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| At once      | Engine room                      | Starts 30-minute rounds and the paper sheet as soon as it knows. Needs no permission.                                                                |
| By 0:15      | W. Wong                          | If internet and desk phones are both dead for 5 minutes, takes the satellite phone outdoors and calls **206-555-0190**. Keeps it on and in the open. |
| By 0:15      | S. Wagner                        | Alarm shows all three Dutch Harbor tunnels down. Calls 907-555-0167, then the satellite phone, **8816-555-0141**. Calls the people who decide.       |
| 0:15 to 0:45 | Plant electrician with S. Wagner | Finds the fault from the table below.                                                                                                                |
| By 0:45      | Section 2.1                      | Declared: "Dutch Harbor cut off." D. Novak tells anyone expecting word from the plant.                                                               |
| Every 4 h    | W. Wong, S. Wagner               | Call on the satellite phone at 00:00, 04:00, 08:00 and so on, Alaska time. Product temperatures, station records, repair news.                       |
| 48 h         | W. Wong                          | Counts hours of records on each station. Gets out hand-marking supplies and paper lot sheets.                                                        |

… (the rest is in the original file)
