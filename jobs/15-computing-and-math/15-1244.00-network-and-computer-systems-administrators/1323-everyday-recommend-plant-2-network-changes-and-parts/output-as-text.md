# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Plant2\_Change\_Request.docx

[Open the file](output/Plant2_Change_Request.docx) · Word document, 231 KB

Change request for the change board (Wei, Julia, Clyde), Wednesday, December 16, 2026. Work date Wednesday, December 30, 2026, all day. Requested by Deborah Sanchez, Network & Infrastructure Manager.

#### The short version

We want to fix two things on December 30, while the plant is down, for **\$7,684.50** before tax out of the \$10,000 left in this year’s maintenance budget. No new switches and no capital request.

- **One dead box will no longer stop the plant.** On November 19 a failed power supply took one switch down, and every phone, scanner, label printer and operator terminal went with it for 3 hours 39 minutes. All six wiring closets hang off that one switch (DS-01). A second one (DS-02) has sat next to it since we bought it with no closets on it. We will run a second link from every closet, and from the server, to DS-02, and give DS-01 the second power supply it never had. If DS-01 dies after that, people should see a pause of about 10 seconds.

- **One packing bench will no longer reach anybody else.** On November 30 a small desktop switch plugged into two wall jacks at packing bench 5 slowed the whole plant for 26 minutes. The switch in that closet should have shut those two jacks, but its loop protection was off. We will turn it on and repeat the mistake on purpose to prove it.

**On December 30.** Expect short drops through the day, mostly a second or two. The warehouse is off the network while its fiber is switched over. The last step turns DS-01 off on purpose and checks every closet. Nothing is touched on a production day, and the ovens run on local control throughout.

**What this does not fix.** If a closet’s own switch dies, that closet goes down, and only that closet. Both links to a closet run in the same fiber cable, so a cut cable still takes out that closet. Plant 2 still has one router to headquarters.

###### What we need from the board

1.  Approve the twelve changes below for December 30.

2.  Release the \$7,684.50 order that same afternoon. The warehouse parts take six business days, so ordered on the 16th they arrive on December 24. The last safe day to order is **Friday, December 18**.

3.  Clyde: have someone there to receive parts on December 24, the first day of the shutdown.

| **What the money buys**                               | **Cost**       |
|-------------------------------------------------------|----------------|
| Second power supply for DS-01                         | \$1,120.00     |
| Uplink module for the front office switch stack       | \$1,585.00     |
| 10 Gb optics: front office, wire drawing, packing (5) | \$2,060.00     |
| 1 Gb optics: enameling, maintenance (5)               | \$840.00       |
| Single-strand optics and jumpers: warehouse           | \$1,953.00     |
| Other fiber jumpers                                   | \$126.50       |
| **Total before tax** (leaves \$2,315.50)              | **\$7,684.50** |

The counts use what is on Sean’s shelf first and leave two spares of every optic type, as NET-STD-04 asks. The Excel parts list has the detail.

#### The changes, in order

Each change stands alone once its check has passed, so the day can stop after any of them. The last column says what has to be in first.

| **\#** | **Change**                                                                                                                                  | **Switches**               | **Who notices**                                             | **Needs**          |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|-------------------------------------------------------------|--------------------|
| 1      | [*Second power supply in P2-DS-01*](#change-1.-second-power-supply-in-p2-ds-01)                                                             | DS-01                      | Nobody                                                      | None               |
| 2      | [*Make DS-01 the spanning tree root, DS-02 the backup*](#change-2.-make-ds-01-the-spanning-tree-root-ds-02-the-backup)                      | DS-01, DS-02               | A second or two everywhere, up to 30 seconds in Maintenance | None               |
| 3      | [*Put every VLAN and gateway on both distribution switches*](#change-3.-put-every-vlan-and-gateway-on-both-distribution-switches)           | DS-01, DS-02               | Scanners, under a minute                                    | None               |
| 4      | [*Move one ESX network card to DS-02*](#change-4.-move-one-esx-network-card-to-ds-02)                                                       | DS-01, DS-02               | Some servers, a second or two                               | Change 3           |
| 5      | [*Turn loop protection on in the packing closet (IDF-D)*](#change-5.-turn-loop-protection-on-in-the-packing-closet-idf-d)                   | AS-D1                      | Nobody, except the bench 5 test                             | None               |
| 6      | [*Second uplink for IDF-A, Front office*](#change-6.-second-uplink-for-idf-a-front-office)                                                  | DS-01, DS-02, AS-A1        | A second or two                                             | Changes 2 and 3    |
| 7      | [*Second uplink for IDF-B, Wire drawing*](#change-7.-second-uplink-for-idf-b-wire-drawing)                                                  | DS-02, AS-B1               | A second or two                                             | Changes 2 and 3    |
| 8      | [*Second uplink for IDF-C, Enameling*](#change-8.-second-uplink-for-idf-c-enameling)                                                        | DS-02, AS-C1               | A second or two                                             | Changes 2 and 3    |
| 9      | [*Give IDF-E, Maintenance, its own two uplinks*](#change-9.-give-idf-e-maintenance-its-own-two-uplinks)                                     | DS-01, DS-02, AS-D1, AS-E1 | Maintenance, up to 30 seconds                               | Changes 2 and 3    |
| 10     | [*Second uplink for IDF-D, Packing and shipping*](#change-10.-second-uplink-for-idf-d-packing-and-shipping)                                 | DS-01, DS-02, AS-D1        | A second or two                                             | Changes 2, 3 and 9 |
| 11     | [*Two single-strand uplinks for IDF-F, Finished goods warehouse*](#change-11.-two-single-strand-uplinks-for-idf-f-finished-goods-warehouse) | DS-02, AS-F1               | The warehouse is off until its first new link is up         | Changes 2 and 3    |
| 12     | [*Turn DS-01 off and prove it*](#change-12.-turn-ds-01-off-and-prove-it)                                                                    | All                        | Everyone, about 10 seconds                                  | Everything above   |

##### How it looks afterwards

In normal running each closet uses its DS-01 link and the DS-02 link waits, blocked by spanning tree.

(picture: Plant 2 after the change: each closet has one link to P2-DS-01 and one to P2-DS-02, and so does the ESX server.)

##### The warehouse fiber

Sean is right that it cannot be done the normal way. A normal link uses two strands. The yard cable, FC-P2-06, has two strands in total and both are in use. Another cable was priced at \$14,650, is not approved, and cannot be trenched before April.

**What we would do instead:** use BiDi optics, which send and receive on one strand using two colors of light. One strand becomes the link to DS-01 and the other the link to DS-02. Both run at 1 Gb, the same as today. The run is 640 m and the optics are rated for 10 km. Both strands tested under 0.8 dB in September. It meets NET-STD-04 as written, so no exception is needed.

**What it leaves open:** both links share one old cable in a conduit that is crushed at one end. Losing DS-01 no longer takes the warehouse down, but losing that cable does. There is also no strand left over. The new yard cable is still worth asking for in the spring.

#### Link map

Second links use dark strands that passed the September 22 test. The downlink port number is the same on both distribution switches. Closet-side panel numbers are not on the fiber schedule, so go by strand color there.

[TABLE]

Bold is new or rebuilt. All of these are inside what the optics allow: 300 m for 10 Gb on OM3, 220 m for 1 Gb on OM1 at its weakest grade, and 10 km for BiDi.

#### What is off standard today

All eight configs and the show output were checked against NET-STD-04 r3. None of this is covered by an approved exception (EX-11 and EX-14 are for other plants). Everything in the table is fixed on December 30.

| **Switch**          | **What is off**                                                                  | **Section** | **Fixed in** |
|---------------------|----------------------------------------------------------------------------------|-------------|--------------|
| **P2-DS-01**        | One power supply, not two.                                                       | 1           | 1            |
| **P2-DS-01**        | Both ESX network cards on this switch.                                           | 1           | 4            |
| **P2-DS-01**        | SCANNERS gateway 10.42.80.1 is a plain address with no HSRP.                     | 2           | 3            |
| **P2-DS-01, DS-02** | VLANs 50 and 80 not on DS-02 and not on port-channel 1.                          | 1           | 3            |
| **P2-DS-01, DS-02** | No spanning tree priority. The enameling and packing switches are root.          | 3           | 2            |
| **P2-DS-02**        | No closets connected.                                                            | 4           | 6 to 11      |
| **P2-DS-02**        | VOICE has no DHCP relay. CONTROLS has HSRP priority 120 and is active here.      | 2           | 3            |
| **All six closets** | One uplink only.                                                                 | 4           | 6 to 11      |
| **P2-AS-A1**        | No allowed-VLAN list on the uplink, at either end.                               | 4           | 6            |
| **P2-AS-B1**        | Native VLAN 1 on the uplink, 999 at the other end.                               | 4           | 7            |
| **P2-AS-D1**        | BPDU filter on the packing bench and label printer ports (Gi1/0/25 to 36).       | 5           | 5            |
| **P2-AS-D1**        | No BPDU guard, error recovery or storm control.                                  | 5           | 5            |
| **P2-AS-D1**        | P2-AS-E1 daisy-chained off this switch, and CONTROLS on the trunk only for that. | 4           | 9, 10        |
| **P2-AS-E1**        | Old spanning tree mode (PVST, not Rapid PVST+).                                  | 3           | 9            |
| **P2-AS-E1**        | No portfast or BPDU guard defaults, error recovery or storm control.             | 5           | 9            |
| **P2-AS-E1**        | Web server on, Telnet allowed, no syslog server or source, log buffer 8192.      | 6           | 9            |
| **P2-AS-F1**        | Default gateway is DS-01 (10.42.10.2), not 10.42.10.1.                           | 6           | 11           |
| **Shelf**           | One spare GLC-SX-MMD where the standard wants two.                               | 7           | Parts order  |

#### Before the 30th

- **December 16.** Betty places the order. Jessica at Kessler confirms delivery dates in writing, because the quote does not say whether lead time means shipped or delivered.

- **When parts land.** Sean counts them against the “Where it goes” sheet. If the BX optics are late, everything except Change 11 still goes ahead. If the module is late, Change 6 waits.

- **Sean.** Confirm there is a free outlet on UPS-2 that reaches Rack 1, and that the ESX copper cable reaches DS-02.

- **Sean.** Confirm nothing else uses 10.42.80.2 or 10.42.80.3, and that both are outside the SCANNERS DHCP range.

- **Diane.** Confirm vmnic2 and vmnic3 are both active on vSwitch0, and be available for Changes 4 and 12.

- **Deborah.** Name the second person. Change 11 needs one person in the MDF and one in the warehouse, and the other closets go faster that way.

- **Clyde.** Tell whoever is in the building that phones, badge readers and cameras will drop briefly through the day. Let the fire alarm contractor know we are working in the same panel as their loop.

#### Rules for the day

1.  Start by saving the running config and show interfaces status from all eight switches to a file off the switch. Many machines will be powered off, so that list is how we tell what was already down.

2.  Use a console cable on DS-01 and DS-02. There are two on the shelf.

3.  Paste first, then patch, unless the change says otherwise. Every block carries its own configure terminal and end.

4.  Run the check. Only when it passes, write memory on every switch in that change. If it fails, back out and do not write.

5.  Clean every connector before it goes in. If a link stays down, swap the two plugs at one end. That does not apply to the single-strand warehouse links.

6.  **FC-P2-02 strands 3 and 4 (MDF panel P1-15 and P1-16) are the live fire alarm loop. Do not unplug, clean or move them.**

7.  Start Change 12 by 3:00 pm with whatever has passed, so there is time to recover in daylight.

#### The changes

##### Change 1. Second power supply in P2-DS-01

###### What is there now, and why it changes

P2-DS-01 has one supply, in slot A, and a blank plate in slot B. That supply failed on November 19 (INC-20418) and took the switch with it. Section 1 calls for two, A on UPS-1 and B on UPS-2. P2-DS-02 already has both.

###### What goes in

No config lines. This one is hardware only.

1.  Confirm the slot A cord goes to UPS-1.

2.  Take the blank out of slot B and slide in the new PWR-C4-950WAC-R=.

3.  Plug slot B into UPS-2 with the cord that came with the supply.

###### What people will notice

Nothing. The supply goes in with the switch running. We prove it in Change 12 by pulling the slot A cord.

###### How we check it worked

| **On**       | **Run**                | **Expect**                                |
|--------------|------------------------|-------------------------------------------|
| **P2-DS-01** | show environment power | Slots A and B both show OK / Good, 950 W. |

###### How to back it out

Unplug slot B, take the supply out, put the blank back. Slot A carries the switch as it does today.

##### Change 2. Make DS-01 the spanning tree root, DS-02 the backup

###### What is there now, and why it changes

Nobody ever set a root, so the switch with the lowest hardware address won by default. P2-AS-C1, the enameling closet, is root for VLANs 10, 20, 30, 40 and 60. P2-AS-D1 is root for 50 and 80. Section 3 wants DS-01, then DS-02.

This has to go in before any second link is lit. With C1 still root, lighting its second link would make the tree block port-channel 1, and everything between DS-01 and DS-02 would cross the enameling closet's 1 Gb fiber.

###### What goes in

Paste DS-01 first, then DS-02.

P2-DS-01

configure terminal

spanning-tree vlan 1-4094 priority 4096

end

P2-DS-02

configure terminal

spanning-tree vlan 1-4094 priority 8192

end

###### What people will notice

A pause of a second or two in every closet while the tree settles. IDF-E (Maintenance) can be off for up to 30 seconds because P2-AS-E1 still runs the old spanning tree mode until Change 9.

###### How we check it worked

[TABLE]

###### How to back it out

DS-02 first, then DS-01. Do not go on to Changes 6 to 11 if this one is backed out.

P2-DS-02

configure terminal

no spanning-tree vlan 1-4094 priority

end

P2-DS-01

configure terminal

no spanning-tree vlan 1-4094 priority

end

##### Change 3. Put every VLAN and gateway on both distribution switches

###### What is there now, and why it changes

DS-02 cannot take over today even with closets on it. Four things are wrong:

- CAMERAS (50) and SCANNERS (80) do not exist on DS-02 and are not carried on port-channel 1.

- The SCANNERS gateway, 10.42.80.1, is a plain address on DS-01 with no HSRP, so it goes away with DS-01.

- VOICE (30) on DS-02 has no DHCP relay. A phone that restarts while DS-01 is down would get no address.

- CONTROLS (40) has priority 120 on DS-02, so DS-02 is the active gateway. Section 2 wants DS-01 active for every VLAN.

###### What goes in

Order matters here. Paste DS-01 first. The other way round puts 10.42.80.1 on two switches at once.

P2-DS-01

configure terminal

interface Vlan80

ip address 10.42.80.2 255.255.255.0

standby version 2

standby 80 ip 10.42.80.1

standby 80 priority 110

standby 80 preempt delay minimum 180

interface Port-channel1

switchport trunk allowed vlan 10,20,30,40,50,60,80

end

Wait until show standby brief on DS-01 shows Vl80 Active. Only then paste DS-02.

P2-DS-02

configure terminal

vlan 50

name CAMERAS

vlan 80

name SCANNERS

exit

interface Port-channel1

switchport trunk allowed vlan 10,20,30,40,50,60,80

interface Vlan50

description CAMERAS

ip address 10.42.50.3 255.255.255.0

standby version 2

standby 50 ip 10.42.50.1

standby 50 preempt

no shutdown

interface Vlan80

description SCANNERS

ip address 10.42.80.3 255.255.255.0

ip helper-address 10.10.5.21

ip helper-address 10.10.5.22

standby version 2

standby 80 ip 10.42.80.1

standby 80 preempt

no shutdown

interface Vlan30

ip helper-address 10.10.5.21

ip helper-address 10.10.5.22

interface Vlan40

no standby 40 priority 120

end

###### What people will notice

Scanners and scales lose their gateway for under a minute while 10.42.80.1 moves from DS-01's own address to the shared one. Their settings do not change. The CONTROLS gateway moves to DS-01 within about three minutes and nothing on the floor should see it.

###### How we check it worked

[TABLE]

###### How to back it out

DS-02 first, then DS-01, for the same duplicate-address reason. Do not do Change 4, or 6 to 11, if this one is backed out.

P2-DS-02

configure terminal

interface Vlan40

standby 40 priority 120

interface Vlan30

no ip helper-address 10.10.5.21

no ip helper-address 10.10.5.22

no interface Vlan80

no interface Vlan50

interface Port-channel1

switchport trunk allowed vlan 10,20,30,40,60

no vlan 50

no vlan 80

end

P2-DS-01

configure terminal

interface Port-channel1

switchport trunk allowed vlan 10,20,30,40,60

interface Vlan80

no standby 80

no standby version 2

ip address 10.42.80.1 255.255.255.0

end

##### Change 4. Move one ESX network card to DS-02

###### What is there now, and why it changes

Both cards on P2-ESX-01 go to DS-01, so on November 19 the historian, label server and badge controller kept running with nobody able to reach them. Section 1 wants one card on each switch, as ordinary trunks with no channel group. Diane confirmed in INC-20418 that nothing special is needed from the switch side. VLAN 80 has to be on DS-02 first, which is why this follows Change 3.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/9

description P2-ESX-01 vmnic3

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,40,80

switchport mode trunk

switchport nonegotiate

spanning-tree portfast trunk

no shutdown

end

Move the vmnic3 cable from DS-01 Te1/0/10 to DS-02 Te1/0/9 (same cable, 3 m). Then close the old port:

P2-DS-01

configure terminal

default interface TenGigabitEthernet1/0/10

interface TenGigabitEthernet1/0/10

switchport access vlan 999

switchport mode access

shutdown

end

###### What people will notice

Servers using vmnic3 pause for a second or two as they shift to the other card and back.

###### How we check it worked

[TABLE]

###### How to back it out

Paste DS-01, move the vmnic3 cable back to DS-01 Te1/0/10, then paste DS-02.

P2-DS-01

configure terminal

interface TenGigabitEthernet1/0/10

description P2-ESX-01 vmnic3

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,40,80

switchport mode trunk

switchport nonegotiate

spanning-tree portfast trunk

no shutdown

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/9

interface TenGigabitEthernet1/0/9

switchport access vlan 999

switchport mode access

shutdown

end

##### Change 5. Turn loop protection on in the packing closet (IDF-D)

###### What is there now, and why it changes

This is the November 30 fix (INC-20467). A looped port should shut itself. On P2-AS-D1 the twelve packing bench and label printer ports (Gi1/0/25 to 36) have BPDU filter on, which hides the loop from the switch. BPDU guard and storm control, the two things that would have shut the ports, are not on the switch at all. Operator terminals at the ovens share the OFFICE VLAN with the benches, so the storm reached them. Section 5 bans the filter and requires the other two. P2-AS-E1 has the same gap without the filter, and gets fixed in Change 9.

###### What goes in

P2-AS-D1

configure terminal

spanning-tree portfast default

spanning-tree portfast bpduguard default

errdisable recovery cause bpduguard

errdisable recovery cause storm-control

errdisable recovery interval 600

interface range GigabitEthernet1/0/25 - 36

no spanning-tree bpdufilter

interface range GigabitEthernet1/0/1 - 40

storm-control broadcast level 1.00

storm-control action shutdown

end

###### What people will notice

Nothing on live ports. The test shuts one or both jacks at packing bench 5 for ten minutes.

###### How we check it worked

| **On**       | **Run**                                   | **Expect**                                                                                                                                                                |
|--------------|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **P2-AS-D1** | show running-config \| include bpdufilter | Comes back empty.                                                                                                                                                         |
| **Bench 5**  |                                           | Repeat November 30: plug a small desktop switch into both jacks (Gi1/0/29 and Gi1/0/30).                                                                                  |
| **P2-AS-D1** | show interfaces status err-disabled       | One or both bench 5 ports are shut for bpduguard within seconds. Every other bench stays up. Pull the desktop switch. The ports come back on their own after ten minutes. |

###### How to back it out

If one port trips on something legitimate, fix that port and leave the rest alone. The lines below put the whole closet back to how it was on November 30, so treat them as a last resort.

P2-AS-D1

configure terminal

interface range GigabitEthernet1/0/1 - 40

no storm-control broadcast level

no storm-control action shutdown

interface range GigabitEthernet1/0/25 - 36

spanning-tree bpdufilter enable

no spanning-tree portfast default

no spanning-tree portfast bpduguard default

no errdisable recovery cause bpduguard

no errdisable recovery cause storm-control

no errdisable recovery interval 600

end

##### Change 6. Second uplink for IDF-A, Front office

###### What is there now, and why it changes

One uplink today, to DS-01. Section 4 wants two, on different members of the stack. Member 2 has no uplink module, so this closet needs one (C9300-NM-8X=). It has to be the 10 Gb module because the first link is 10 Gb. The existing link also has no allowed-VLAN list at either end, so it carries everything, and we fix that in the same pass.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/3

description P2-AS-A1 Te2/1/1

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,60

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-DS-01

configure terminal

interface TenGigabitEthernet1/0/3

switchport trunk allowed vlan 10,20,30,60

end

Slide the new C9300-NM-8X into switch 2 of the stack. It goes in with the power on. Wait for show inventory on P2-AS-A1 to list it, then paste:

P2-AS-A1

configure terminal

interface TenGigabitEthernet1/1/1

switchport trunk allowed vlan 10,20,30,60

interface TenGigabitEthernet2/1/1

description UPLINK P2-DS-02 Te1/0/3

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,60

switchport mode trunk

switchport nonegotiate

no shutdown

interface range TenGigabitEthernet2/1/2 - 8

switchport access vlan 999

switchport mode access

shutdown

end

Then, by hand:

1.  Put one SFP-10G-SR in DS-02 Te1/0/3 and one in A1 Te2/1/1.

2.  Patch strands 3 (green) and 4 (brown) of FC-P2-01 at both ends with OM3 jumpers. MDF panel ports P1-03 and P1-04.

###### What people will notice

Nothing while the new link goes in. The last check drops the first link on purpose, which is a pause of a second or two.

###### How we check it worked

[TABLE]

###### How to back it out

Pull the two new jumpers, then paste. The module can stay in.

P2-AS-A1

configure terminal

default interface TenGigabitEthernet2/1/1

interface TenGigabitEthernet2/1/1

switchport access vlan 999

switchport mode access

shutdown

interface TenGigabitEthernet1/1/1

no switchport trunk allowed vlan

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/3

interface TenGigabitEthernet1/0/3

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-01

configure terminal

interface TenGigabitEthernet1/0/3

no switchport trunk allowed vlan

end

##### Change 7. Second uplink for IDF-B, Wire drawing

###### What is there now, and why it changes

One uplink today. The existing link also has the wrong native VLAN at this end (1 here, 999 on DS-01), and both switches have been logging the mismatch.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/4

description P2-AS-B1 Te1/1/2

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40,60

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-AS-B1

configure terminal

interface TenGigabitEthernet1/1/1

switchport trunk native vlan 999

interface TenGigabitEthernet1/1/2

description UPLINK P2-DS-02 Te1/0/4

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40,60

switchport mode trunk

switchport nonegotiate

no shutdown

end

Then, by hand:

1.  Put one SFP-10G-SR in DS-02 Te1/0/4 and one in B1 Te1/1/2.

2.  Patch strands 5 (slate) and 6 (white) of FC-P2-02 at both ends with OM3 jumpers. MDF panel ports P1-17 and P1-18.

3.  Stay off strands 3 and 4 (green and brown, P1-15 and P1-16). Those are the live fire alarm loop, so this closet does not use the same pair as the others.

###### What people will notice

A second or two at wire drawing when the native VLAN is corrected, and again in the last check when we drop the first link on purpose.

###### How we check it worked

[TABLE]

###### How to back it out

Pull the two new jumpers, then paste. Leave the native VLAN fix in: it is right with or without the second link.

P2-AS-B1

configure terminal

default interface TenGigabitEthernet1/1/2

interface TenGigabitEthernet1/1/2

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/4

interface TenGigabitEthernet1/0/4

switchport access vlan 999

switchport mode access

shutdown

end

##### Change 8. Second uplink for IDF-C, Enameling

###### What is there now, and why it changes

One uplink today. This is the closet with the oven PLCs and the ovens' operator terminals. The fiber is the original 1998 OM1 with ST connectors, so the second link is 1 Gb like the first, on SX optics and OM1 LC-ST jumpers.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/5

description P2-AS-C1 Te1/1/2

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40,60

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-AS-C1

configure terminal

interface TenGigabitEthernet1/1/2

description UPLINK P2-DS-02 Te1/0/5

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40,60

switchport mode trunk

switchport nonegotiate

no shutdown

end

Then, by hand:

1.  Put one GLC-SX-MMD in DS-02 Te1/0/5 and one in C1 Te1/1/2.

2.  Patch strands 5 (slate) and 6 (white) of FC-P2-03 at both ends with the orange OM1 LC-ST jumpers. MDF panel ports P3-05 and P3-06. Strand 4 is broken, so strand 3 has no partner.

3.  Do not use the aqua OM3 jumpers here.

###### What people will notice

The ovens run on local control and do not depend on this. Operator terminals pause for a second or two when the last check drops the first link on purpose.

###### How we check it worked

[TABLE]

###### How to back it out

Pull the two new jumpers, then paste.

P2-AS-C1

configure terminal

default interface TenGigabitEthernet1/1/2

interface TenGigabitEthernet1/1/2

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/5

interface TenGigabitEthernet1/0/5

switchport access vlan 999

switchport mode access

shutdown

end

##### Change 9. Give IDF-E, Maintenance, its own two uplinks

###### What is there now, and why it changes

P2-AS-E1 hangs off the packing closet's switch, so it goes down with DS-01 and with P2-AS-D1. Section 4 bans that. FC-P2-07 runs straight from the MDF to IDF-E, was tested in September and has never been lit. The ports on E1 are 1 Gb only, so both links are 1 Gb.

E1 has the most off standard of any switch here: old spanning tree mode, no BPDU guard or storm control, web server on, Telnet allowed, no syslog and a small log buffer. All of it is fixed in the first paste.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/8

description P2-AS-E1 Gi1/1/2

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-AS-E1

configure terminal

spanning-tree mode rapid-pvst

spanning-tree portfast default

spanning-tree portfast bpduguard default

errdisable recovery cause bpduguard

errdisable recovery cause storm-control

errdisable recovery interval 600

interface range GigabitEthernet1/0/1 - 11

storm-control broadcast level 1.00

storm-control action shutdown

interface GigabitEthernet1/1/2

description UPLINK P2-DS-02 Te1/0/8

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40

switchport mode trunk

switchport nonegotiate

no shutdown

no ip http server

logging buffered 65536 informational

logging source-interface Vlan10

logging host 10.10.5.40

line vty 0 15

transport input ssh

end

1.  Put a new GLC-SX-MMD in DS-02 Te1/0/8 and one in E1 Gi1/1/2.

2.  Patch strands 3 (green) and 4 (brown) of FC-P2-07 at both ends with OM3 jumpers. MDF panel ports P2-15 and P2-16.

3.  Check E1 shows its root port as Gi1/1/2 (show spanning-tree root) before going on. From here the old link through the packing closet is not needed.

Then, with the DS-02 link up, close the old port and move its optic:

P2-AS-D1

configure terminal

default interface TenGigabitEthernet1/1/4

interface TenGigabitEthernet1/1/4

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-01

configure terminal

interface TenGigabitEthernet1/0/8

description P2-AS-E1 Gi1/1/1

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40

switchport mode trunk

switchport nonegotiate

no shutdown

end

1.  Take the GLC-SX-MMD out of D1 Te1/1/4 and put it in DS-01 Te1/0/8. The optic in E1 Gi1/1/1 stays where it is.

2.  Unplug the FC-P2-05 jumpers at both ends. Patch strands 1 (blue) and 2 (orange) of FC-P2-07, MDF panel ports P2-13 and P2-14, to DS-01 Te1/0/8 and E1 Gi1/1/1 with OM3 jumpers.

Last, correct the label on E1:

P2-AS-E1

configure terminal

interface GigabitEthernet1/1/1

description UPLINK P2-DS-01 Te1/0/8

end

###### What people will notice

Maintenance, the tool crib and the compressor, chiller and boiler screens are off for up to 30 seconds when E1 changes spanning tree mode. The move off the packing closet should not be noticed, because the DS-02 link is already carrying it.

###### How we check it worked

[TABLE]

###### How to back it out

Put the optic back in D1 Te1/1/4 and repatch FC-P2-05 strands 1 and 2. Paste D1, confirm E1 answers, then paste the rest. The E1 clean-up (spanning tree mode, loop protection, SSH, syslog) stays in unless it is the cause. If it is, take it out with the last block. If this change is backed out, see the note in Change 10.

P2-AS-D1

configure terminal

interface TenGigabitEthernet1/1/4

description P2-AS-E1 Gi1/1/1

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,40

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-DS-01

configure terminal

default interface TenGigabitEthernet1/0/8

interface TenGigabitEthernet1/0/8

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/8

interface TenGigabitEthernet1/0/8

switchport access vlan 999

switchport mode access

shutdown

end

P2-AS-E1

configure terminal

interface GigabitEthernet1/1/1

description P2-AS-D1 Te1/1/4

default interface GigabitEthernet1/1/2

interface GigabitEthernet1/1/2

switchport access vlan 999

switchport mode access

shutdown

end

Only if the clean-up is the cause:

P2-AS-E1

configure terminal

spanning-tree mode pvst

no spanning-tree portfast default

no spanning-tree portfast bpduguard default

no errdisable recovery cause bpduguard

no errdisable recovery cause storm-control

no errdisable recovery interval 600

interface range GigabitEthernet1/0/1 - 11

no storm-control broadcast level

no storm-control action shutdown

ip http server

logging buffered 8192 informational

no logging source-interface Vlan10

no logging host 10.10.5.40

line vty 0 15

transport input telnet ssh

end

##### Change 10. Second uplink for IDF-D, Packing and shipping

###### What is there now, and why it changes

One uplink today. CONTROLS (40) was only here to reach Maintenance. With Change 9 done nothing in this closet uses it, so it comes off the existing link and off the switch (section 4).

If Change 9 did not go in, Maintenance still needs CONTROLS through here. Skip the P2-DS-01 block, the Te1/1/1 lines and no vlan 40, and put 10,20,30,40,50,60,80 on both ends of the new link.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/6

description P2-AS-D1 Te1/1/2

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,50,60,80

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-DS-01

configure terminal

interface TenGigabitEthernet1/0/6

switchport trunk allowed vlan 10,20,30,50,60,80

end

P2-AS-D1

configure terminal

interface TenGigabitEthernet1/1/1

switchport trunk allowed vlan 10,20,30,50,60,80

interface TenGigabitEthernet1/1/2

description UPLINK P2-DS-02 Te1/0/6

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,50,60,80

switchport mode trunk

switchport nonegotiate

no shutdown

no vlan 40

end

Then, by hand:

1.  Put one SFP-10G-SR in DS-02 Te1/0/6 and one in D1 Te1/1/2.

2.  Patch strands 3 (green) and 4 (brown) of FC-P2-04 at both ends with OM3 jumpers. MDF panel ports P2-03 and P2-04.

###### What people will notice

Nothing while the new link goes in. The last check drops the first link on purpose, which is a pause of a second or two.

###### How we check it worked

[TABLE]

###### How to back it out

Pull the two new jumpers, then paste. If Change 9 is being backed out too, do this one first so VLAN 40 is back before Maintenance needs it.

P2-AS-D1

configure terminal

vlan 40

name CONTROLS

exit

interface TenGigabitEthernet1/1/1

switchport trunk allowed vlan 10,20,30,40,50,60,80

default interface TenGigabitEthernet1/1/2

interface TenGigabitEthernet1/1/2

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/6

interface TenGigabitEthernet1/0/6

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-01

configure terminal

interface TenGigabitEthernet1/0/6

switchport trunk allowed vlan 10,20,30,40,50,60,80

end

##### Change 11. Two single-strand uplinks for IDF-F, Finished goods warehouse

###### What is there now, and why it changes

One uplink today, using both strands of FC-P2-06. There is no spare fiber to the warehouse, so each strand becomes its own link with BiDi optics (see “The warehouse fiber” above). Same 1 Gb as now.

P2-AS-F1 also points its default gateway at 10.42.10.2, which is DS-01 itself. With DS-01 down we could not manage the switch. Section 6 wants 10.42.10.1.

###### What goes in

P2-DS-02

configure terminal

interface TenGigabitEthernet1/0/7

description P2-AS-F1 Gi1/1/2

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,50,60,80

switchport mode trunk

switchport nonegotiate

no shutdown

end

P2-AS-F1

configure terminal

ip default-gateway 10.42.10.1

interface GigabitEthernet1/1/2

description UPLINK P2-DS-02 Te1/0/7

no switchport access vlan

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,50,60,80

switchport mode trunk

switchport nonegotiate

no shutdown

end

Then, by hand:

1.  One person in the MDF, one in IDF-F, on the phone by cell. Have the optics and simplex jumpers in hand at both ends. All -D optics go in the MDF and all -U optics in the warehouse.

2.  Strand 1 (blue, P4-01). Take the LH optics and the yellow duplex jumpers out at both ends. Put a GLC-BX-D in DS-01 Te1/0/7 and a GLC-BX-U in F1 Gi1/1/1. Patch strand 1 with one simplex LC-SC jumper at each end. The port settings do not change.

3.  Wait until P2-AS-F1 answers at 10.42.10.16. The warehouse is back on.

4.  Strand 2 (orange, P4-02). Put a GLC-BX-D in DS-02 Te1/0/7 and a GLC-BX-U in F1 Gi1/1/2. Patch strand 2 the same way.

5.  Bag the two LH optics and the duplex jumpers and keep them at hand until the check passes.

###### What people will notice

The whole warehouse (phones, scanners, cameras, Wi-Fi, BOL printer) is off from the moment the old pair comes out until strand 1 is up. If strand 1 is not up 30 minutes after the old pair came out, back out.

###### How we check it worked

[TABLE]

###### How to back it out

Take all the BX optics out. Put the LH optics back in DS-01 Te1/0/7 and F1 Gi1/1/1 and the duplex jumpers back on strands 1 and 2. The old link comes up with no config. Then paste the lines below. Leave the default gateway at 10.42.10.1, which is right either way.

P2-AS-F1

configure terminal

default interface GigabitEthernet1/1/2

interface GigabitEthernet1/1/2

switchport access vlan 999

switchport mode access

shutdown

end

P2-DS-02

configure terminal

default interface TenGigabitEthernet1/0/7

interface TenGigabitEthernet1/0/7

switchport access vlan 999

switchport mode access

shutdown

end

##### Change 12. Turn DS-01 off and prove it

###### What is there now, and why it changes


… (the rest is in the original file)

## Plant2\_Parts\_List.xlsx

[Open the file](output/Plant2_Parts_List.xlsx) · Excel workbook, 14 KB

**Sheet: PO**

| Plant 2 network uplinks: parts to order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| For Betty Roberts, Purchasing. Vendor: Kessler Data Supply, Jessica Gibson, quote KD-61847 dated December 9, 2026 (good through January 8, 2027). Net 30, FOB destination. |   |   |   |   |   |   |   |   |   |
| Order Wednesday, December 16, once the board approves. Last day to order and still have everything before the December 30 work: Friday, December 18. |   |   |   |   |   |   |   |   |   |
| Order date |   | 2026-12-16 | Change this and the "Due by" dates follow. They skip weekends and the two closed days below. |   |   |   |   |   |   |
| Kessler closed |   | 2026-12-25 | 2027-01-01 |   |   |   |   |   |   |
| Line | Quote line | Part number | Description | Qty | Unit price | Total | Lead, business days | Due by | What it is for |
| 1 | 1 | C9300-NM-8X= | Catalyst 9300 8 x 10GE network module | 1 | 1585 | 1585 | 5 | 2026-12-23 | P2-AS-A1 (IDF-A, Front office), stack switch 2. Holds the second uplink to P2-DS-02. |
| 2 | 3 | PWR-C4-950WAC-R= | 950W AC power supply for Catalyst 9500, with NEMA 5-15 cord | 1 | 1120 | 1120 | 4 | 2026-12-22 | P2-DS-01, power slot B. |
| 3 | 4 | SFP-10G-SR= | 10GBASE-SR SFP+, multimode, LC | 5 | 412 | 2060 | 2 | 2026-12-18 | New links to P2-DS-02: IDF-A (2), IDF-B (2), IDF-D (1). The other IDF-D one comes off the shelf. |
| 4 | 6 | GLC-SX-MMD= | 1000BASE-SX SFP, multimode, LC, DOM | 5 | 168 | 840 | 2 | 2026-12-18 | New links to P2-DS-02: IDF-C (2), IDF-E (2). 1 goes on the shelf to bring our spares back to two. |
| 5 | 8 | GLC-BX-D= | 1000BASE-BX10-D SFP, single strand SM, Tx 1490 / Rx 1310 nm, LC | 3 | 318 | 954 | 6 | 2026-12-24 | IDF-F warehouse links, MDF end: P2-DS-01 (1), P2-DS-02 (1). 1 spare. |
| 6 | 9 | GLC-BX-U= | 1000BASE-BX10-U SFP, single strand SM, Tx 1310 / Rx 1490 nm, LC | 3 | 318 | 954 | 6 | 2026-12-24 | IDF-F warehouse links, closet end: P2-AS-F1 (2). 1 spare. |
| 7 | 12 | KD-LCLC-OM3-D3 | Fiber jumper OM3 duplex LC-LC, 3 m, aqua | 6 | 14.5 | 87 | 2 | 2026-12-18 | New links to P2-DS-02: IDF-A (2), IDF-B (2), IDF-D (2). |
| 8 | 13 | KD-LCST-OM1-D3 | Fiber jumper OM1 duplex LC-ST, 3 m, orange | 2 | 19.75 | 39.5 | 2 | 2026-12-18 | New link IDF-C to P2-DS-02 (2). |
| 9 | 15 | KD-LCSC-OS2-S3 | Fiber jumper OS2 simplex LC-SC, 3 m, yellow | 4 | 11.25 | 45 | 2 | 2026-12-18 | IDF-F warehouse links to P2-DS-01 (2) and P2-DS-02 (2). |
|   |   |   |   |   | Total before tax | 7684.5 |   |   |   |
|   |   |   |   |   | Left in this year's maintenance budget | 10000 |   |   |   |
|   |   |   |   |   | Left after this order | 2315.5 |   |   |   |
| Prices are from the quote. Ground freight is included. Sales tax is not. |   |   |   |   |   |   |   |   |   |
| The two BX optics (lines 5 and 6) take the longest. Ordered on the 16th they are due Thursday, December 24, the first day of the shutdown, so someone has to be there to receive. |   |   |   |   |   |   |   |   |   |
| The quote does not say whether lead time means shipped or delivered. The dates above read it as delivered. Please ask Jessica to confirm delivery dates in writing. |   |   |   |   |   |   |   |   |   |
| No substitutes. Our standard allows Cisco-coded optics only, and BX-D and BX-U are not interchangeable. |   |   |   |   |   |   |   |   |   |

**Sheet: Where it goes**

| Where every part goes on December 30 |   |   |   |   |
|---|---|---|---|---|
| For Sean. "New" is on this order, "Shelf" is the Plant 2 shelf count of December 9, "Moved" comes off a link that is being retired. |   |   |   |   |
| Link or switch | Location | Part | Qty | Source |
| P2-DS-01 power | MDF, P2-DS-01 slot B | PWR-C4-950WAC-R= | 1 | New |
| P2-ESX-01 vmnic3 to P2-DS-02 | MDF, P2-DS-02 Te1/0/9 | SFP-H10GB-CU3M cable | 1 | Moved, from P2-DS-01 Te1/0/10 |
| IDF-A to P2-DS-02 | IDF-A, P2-AS-A1 switch 2 | C9300-NM-8X= | 1 | New |
|   | MDF, P2-DS-02 Te1/0/3 | SFP-10G-SR | 1 | New |
|   | IDF-A, P2-AS-A1 Te2/1/1 | SFP-10G-SR | 1 | New |
|   | FC-P2-01 strands 3-4, both ends | Fiber jumper OM3 LC-LC, 3 m | 2 | New |
| IDF-B to P2-DS-02 | MDF, P2-DS-02 Te1/0/4 | SFP-10G-SR | 1 | New |
|   | IDF-B, P2-AS-B1 Te1/1/2 | SFP-10G-SR | 1 | New |
|   | FC-P2-02 strands 5-6, both ends | Fiber jumper OM3 LC-LC, 3 m | 2 | New |
| IDF-C to P2-DS-02 | MDF, P2-DS-02 Te1/0/5 | GLC-SX-MMD | 1 | New |
|   | IDF-C, P2-AS-C1 Te1/1/2 | GLC-SX-MMD | 1 | New |
|   | FC-P2-03 strands 5-6, both ends | Fiber jumper OM1 LC-ST, 3 m | 2 | New |
| IDF-E to P2-DS-02 | MDF, P2-DS-02 Te1/0/8 | GLC-SX-MMD | 1 | New |
|   | IDF-E, P2-AS-E1 Gi1/1/2 | GLC-SX-MMD | 1 | New |
|   | FC-P2-07 strands 3-4, both ends | Fiber jumper OM3 LC-LC, 3 m | 2 | Shelf, bin C-1 |
| IDF-E to P2-DS-01 | MDF, P2-DS-01 Te1/0/8 | GLC-SX-MMD | 1 | Moved, from P2-AS-D1 Te1/1/4 |
|   | IDF-E, P2-AS-E1 Gi1/1/1 | GLC-SX-MMD | 1 | Already in the port |
|   | FC-P2-07 strands 1-2, both ends | Fiber jumper OM3 LC-LC, 3 m | 2 | Shelf, bin C-1 |
| IDF-D to P2-DS-02 | MDF, P2-DS-02 Te1/0/6 | SFP-10G-SR | 1 | New |
|   | IDF-D, P2-AS-D1 Te1/1/2 | SFP-10G-SR | 1 | Shelf, bin B-1 |
|   | FC-P2-04 strands 3-4, both ends | Fiber jumper OM3 LC-LC, 3 m | 2 | New |
| IDF-F to P2-DS-01 | MDF, P2-DS-01 Te1/0/7 | GLC-BX-D | 1 | New |
|   | IDF-F, P2-AS-F1 Gi1/1/1 | GLC-BX-U | 1 | New |
|   | FC-P2-06 strand 1, both ends | Fiber jumper OS2 LC-SC simplex, 3 m | 2 | New |
| IDF-F to P2-DS-02 | MDF, P2-DS-02 Te1/0/7 | GLC-BX-D | 1 | New |
|   | IDF-F, P2-AS-F1 Gi1/1/2 | GLC-BX-U | 1 | New |
|   | FC-P2-06 strand 2, both ends | Fiber jumper OS2 LC-SC simplex, 3 m | 2 | New |
| Shelf spares | Bin B-1 | GLC-SX-MMD | 1 | New, joins the 1 already there |
|   | Bin B-1 | GLC-BX-D | 1 | New |
|   | Bin B-1 | GLC-BX-U | 1 | New |
| Comes out on the day, back to the shelf: 2 GLC-LH-SMD and the 2 duplex LC-SC jumpers from the warehouse link, and the 2 jumpers from the old IDF-D to IDF-E link. |   |   |   |   |

**Sheet: Quantities**

| How the order quantities were worked out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To buy = needed for the links + spares to keep (NET-STD-04 section 7: two of every optic type, or one of each BiDi end) - on the shelf - moved from the old link. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part number | IDF-A | IDF-B | IDF-C | IDF-D | IDF-E | IDF-F | P2-DS-01 | Needed | Spares to keep | Total | On the shelf | Moved from old link | To buy | Left on shelf after |
| C9300-NM-8X= | 1 |   |   |   |   |   |   | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| PWR-C4-950WAC-R= |   |   |   |   |   |   | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| SFP-10G-SR= | 2 | 2 |   | 2 |   |   |   | 6 | 2 | 8 | 3 | 0 | 5 | 2 |
| GLC-SX-MMD= |   |   | 2 |   | 4 |   |   | 6 | 2 | 8 | 1 | 2 | 5 | 2 |
| GLC-BX-D= |   |   |   |   |   | 2 |   | 2 | 1 | 3 | 0 | 0 | 3 | 1 |
| GLC-BX-U= |   |   |   |   |   | 2 |   | 2 | 1 | 3 | 0 | 0 | 3 | 1 |
| KD-LCLC-OM3-D3 | 2 | 2 |   | 2 | 4 |   |   | 10 | 0 | 10 | 4 | 0 | 6 | 0 |
| KD-LCST-OM1-D3 |   |   | 2 |   |   |   |   | 2 | 0 | 2 | 0 | 0 | 2 | 0 |
| KD-LCSC-OS2-S3 |   |   |   |   |   | 4 |   | 4 | 0 | 4 | 0 | 0 | 4 | 0 |
| GLC-SX-MMD: the 2 moved optics are the ones in P2-AS-D1 Te1/1/4 and P2-AS-E1 Gi1/1/1 today. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OM3 jumpers: the 2 on the old IDF-D to IDF-E link are not counted, because their length is not on record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not needed: C9300-NM-4G=, SFP-10G-LR=, GLC-LH-SMD=, GLC-TE=, SFP-H10GB-CU3M=, KD-LCSC-OS2-D3. After the warehouse change no GLC-LH-SMD is left in service at Plant 2, so the shelf stock needs no topping up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
