# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-014-F\_change\_review\_form.docx

[Open the file](inputs/ENG-014-F_change_review_form.docx) · Word document, 38 KB

| **Member**            |     |
|-----------------------|-----|
| **Requests reviewed** |     |
| **Change window**     |     |
| **Review engineer**   |     |
| **Date**              |     |

#### 1. Decisions

| **Request** | **Asked for** | **Decision** | **Why, in a sentence** | **When** |
|-------------|---------------|--------------|------------------------|----------|
|             |               |              |                        |          |
|             |               |              |                        |          |
|             |               |              |                        |          |
|             |               |              |                        |          |
|             |               |              |                        |          |
|             |               |              |                        |          |
|             |               |              |                        |          |
|             |               |              |                        |          |

#### 2. Reviews

One block per request. Copy as needed.

##### CR-\_\_\_ Title

| **Requested by** |     |
|------------------|-----|
| **Decision**     |     |
| **Reason**       |     |

**Checks**

| **Item checked** | **Today** | **As requested** | **As approved** | **Limit** | **Result** |
|------------------|-----------|------------------|-----------------|-----------|------------|
|                  |           |                  |                 |           |            |
|                  |           |                  |                 |           |            |
|                  |           |                  |                 |           |            |
|                  |           |                  |                 |           |            |

| **Approved build (ports, settings, addresses, parts)** |     |
|--------------------------------------------------------|-----|
| **Member to do**                                       |     |
| **Tiber to do**                                        |     |
| **Test**                                               |     |
| **Way back**                                           |     |

#### 3. Run order for the window

| **Order** | **Start** | **Minutes** | **Request and task** | **Who** | **Users affected** |
|-----------|-----------|-------------|----------------------|---------|--------------------|
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |
|           |           |             |                      |         |                    |

#### 4. Work outside the window

| **Date** | **Request and task** | **Who** |
|----------|----------------------|---------|
|          |                      |         |
|          |                      |         |
|          |                      |         |
|          |                      |         |

#### 5. Sign-off

| **Role**            | **Name**      | **Signature** | **Date** |
|---------------------|---------------|---------------|----------|
| Review engineer     |               |               |          |
| Engineering manager | Melissa Burke |               |          |

## ENG-014\_change\_review\_standard\_rev6.pdf

[Open the file](inputs/ENG-014_change_review_standard_rev6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ENG-014 rev 6  |  Tiber Health Network Cooperative
Page 1
Tiber Health Network Cooperative
ENG-014 Technical review of member change requests
Revision 6, effective 07/01/2026. Owner: Melissa Burke, engineering manager.
1. Purpose
Every change a member asks for on a network or phone system that Tiber runs gets a technical review before it
is scheduled. The review engineer decides each request on its merits and against the rest of the batch, since
requests often share a switch, a circuit or a trunk. The finished form ENG-014-F is the record. The member gets
a copy.
2. Decisions
Decision
Use when
Approve
The change can be built as requested and stays inside the limits below.
Approve with changes
The need is sound but the build must differ from the request. State the exact build
that is approved.
Defer
A fact, part or earlier change is outstanding. State what and when it will be looked at
again.
Decline
The change should not be made. Say what would meet the need, if anything would.
3. Limits
Test the condition after all approved changes in the batch, not today's figure alone.
Item
Limit
Switch PoE
Allocated power no more than 80% of the switch budget. Count each device at its class
value: class 1, 4.0 W; class 2, 7.0 W; class 3, 15.4 W; class 4, 30 W; class 6, 60 W.
Switch ports
At least 2 access ports left open on each switch.
UPS
Load no more than 80% of the watt rating. For added PoE devices, take the added class
watts divided by 0.9.
DHCP
Peak leases no more than 85% of the pool.
Uplinks
95th percentile under 50% of capacity after an upgrade. An uplink over 60% is due for one.
Fiber and copper
Optic and cable must be within the published reach for the fiber or cable actually installed.
WAN queues
Priority queue carries voice only and is never over 33% of the circuit. All reserved classes
together, priority included, no more than 75%. Size video at the stream rate plus 20%.
SIP trunk
1% blocking, Erlang B, in the busy hour. Busy hour load is the mean of the ten highest
hours in the last four weeks. Add the load that approved changes will bring, then 10% for
growth.
5 GHz Wi-Fi
Two access points that hear each other at -75 dBm or stronger may not share any part of a
channel. Usable channels: 36 to 64, 100 to 112, 132 to 144, 149 to 161. Channels 116 to
128 are left out because of weather radar, and 165 is not used.

--- page 2 of 2 ---
ENG-014 rev 6  |  Tiber Health Network Cooperative
Page 2
4. Addressing
•
Each site has its own block and each VLAN is a /24. The third octet is the one the site block starts at, plus the
VLAN number divided by ten. VLAN 20 at a site whose block starts at 10.42.32.0 is 10.42.34.0/24. VLAN 99
is the exception and adds 9.
•
A VLAN number means the same thing at every site. Gateways are .1. The gateway ACL for a VLAN is the
same at every site.
5. QoS markings
Traffic
DSCP
Treatment
Voice media
EF
Priority
Interactive video
AF41
Guaranteed bandwidth
Call signaling
CS3
Guaranteed bandwidth
Health record
AF31
Guaranteed bandwidth
Everything else
0
Fair queue
Traffic is marked where it enters the site router or switch. A WAN class is built at both ends of the circuit.
6. Phones
•
No phone goes into service without an emergency response location that gives the floor and room area. One
933 test call is made from each new area.
•
The session limit on the voice gateway always matches the number of contracted call paths.
•
Time schedule changes are standard changes. They need 5 business days and no window.
7. Scheduling
•
Anything that interrupts service goes in a booked change window. Do power and uplink work first and
wireless last.
•
Each approved change has a test that shows it worked and a way back if it did not.
•
Do not make two changes aimed at the same complaint so close together that nobody can tell which one
worked. Leave at least a week of normal working days between them.
```

## dea-rtr1\_qos\_2026-10-12.txt

[Open the file](inputs/dea-rtr1_qos_2026-10-12.txt) · text, 2 KB

```
! DEA-RTR1 (ISR 4331, IOS XE 17.9) - QoS sections only
! Pulled 10/12/2026 14:35 by mreyes
! ECK-RTR1 carries the same classes and WAN-QUEUE policy, shaped to 50 Mbps
! on its Deanwood subinterface (Gi0/0/0.152)
!
ip access-list extended ACL-EHR
 permit tcp 10.42.49.0 0.0.0.255 10.42.0.0 0.0.31.255 eq 443
 permit tcp 10.42.52.0 0.0.0.255 10.42.0.0 0.0.31.255 eq 443
!
class-map match-any CM-EHR-APP
 match access-group name ACL-EHR
class-map match-any VOICE
 match dscp ef
class-map match-any CALL-SIG
 match dscp cs3
class-map match-any EHR
 match dscp af31
!
policy-map LAN-IN
 class CM-EHR-APP
  set dscp af31
 class VOICE
 class CALL-SIG
 class class-default
  set dscp default
!
policy-map WAN-QUEUE
 class VOICE
  priority percent 10
 class CALL-SIG
  bandwidth percent 5
 class EHR
  bandwidth percent 30
 class class-default
  fair-queue
policy-map WAN-OUT
 class class-default
  shape average 50000000
   service-policy WAN-QUEUE
!
interface GigabitEthernet0/0/0
 description DEA-WAN 50 Mbps to Eckington hub
 bandwidth 50000
 ip address 10.42.63.2 255.255.255.252
 service-policy output WAN-OUT
!
interface GigabitEthernet0/0/1
 description DEA-SW1 trunk
 no ip address
!
interface GigabitEthernet0/0/1.20
 description Voice
 encapsulation dot1Q 20
 ip address 10.42.50.1 255.255.255.0
 service-policy input LAN-IN
!
interface GigabitEthernet0/0/1.40
 description Clinical devices
 encapsulation dot1Q 40
 ip address 10.42.52.1 255.255.255.0
 ip access-group CLIN-IN in
 service-policy input LAN-IN
!
end

DEA-RTR1# show policy-map interface Gi0/0/0 output     (trimmed; counters cleared 09/12/2026)

  Class            queue        5-min rate     packets       total drops
  VOICE            priority      1.1 Mbps      61,204,118              0
  CALL-SIG         cbwfq         0.1 Mbps       4,118,902              0
  EHR              cbwfq         8.7 Mbps     118,650,337            212
  class-default    fair-queue   36.4 Mbps     402,771,560      7,652,660
```

## eck\_ap\_neighbors\_5ghz.csv

[Open the file](inputs/eck_ap_neighbors_5ghz.csv) · CSV table, 4 KB

| ap\_name | hears\_neighbor | rssi\_dbm |
|---|---|---|
| ECK-AP-1-1 | ECK-AP-1-2 | -54 |
| ECK-AP-1-1 | ECK-AP-1-3 | -63 |
| ECK-AP-1-1 | ECK-AP-2-1 | -63 |
| ECK-AP-1-1 | ECK-AP-2-2 | -68 |
| ECK-AP-1-1 | ECK-AP-1-4 | -73 |
| ECK-AP-1-1 | ECK-AP-2-3 | -74 |
| ECK-AP-1-1 | ECK-AP-2-4 | -79 |
| ECK-AP-1-1 | ECK-AP-3-1 | -81 |
| ECK-AP-1-1 | ECK-AP-3-2 | -86 |
| ECK-AP-1-1 | ECK-AP-2-5 | -87 |
| ECK-AP-1-2 | ECK-AP-1-1 | -54 |
| ECK-AP-1-2 | ECK-AP-1-3 | -55 |
| ECK-AP-1-2 | ECK-AP-1-4 | -63 |
| ECK-AP-1-2 | ECK-AP-2-2 | -67 |
| ECK-AP-1-2 | ECK-AP-2-3 | -67 |
| ECK-AP-1-2 | ECK-AP-2-1 | -70 |
| ECK-AP-1-2 | ECK-AP-2-4 | -73 |
| ECK-AP-1-2 | ECK-AP-2-5 | -79 |
| ECK-AP-1-2 | ECK-AP-3-2 | -80 |
| ECK-AP-1-2 | ECK-AP-3-3 | -82 |
| ECK-AP-1-2 | ECK-AP-3-4 | -87 |
| ECK-AP-1-2 | ECK-AP-3-1 | -88 |
| ECK-AP-1-3 | ECK-AP-1-4 | -52 |
| ECK-AP-1-3 | ECK-AP-1-2 | -55 |
| ECK-AP-1-3 | ECK-AP-1-1 | -63 |
| ECK-AP-1-3 | ECK-AP-2-4 | -64 |
| ECK-AP-1-3 | ECK-AP-2-3 | -67 |
| ECK-AP-1-3 | ECK-AP-2-5 | -70 |
| ECK-AP-1-3 | ECK-AP-2-2 | -74 |
| ECK-AP-1-3 | ECK-AP-2-1 | -79 |
| ECK-AP-1-3 | ECK-AP-3-4 | -80 |
| ECK-AP-1-3 | ECK-AP-3-3 | -85 |
| ECK-AP-1-3 | ECK-AP-3-5 | -86 |
| ECK-AP-1-4 | ECK-AP-1-3 | -52 |
| ECK-AP-1-4 | ECK-AP-2-5 | -62 |
| ECK-AP-1-4 | ECK-AP-1-2 | -63 |
| ECK-AP-1-4 | ECK-AP-2-4 | -70 |
| ECK-AP-1-4 | ECK-AP-1-1 | -73 |
| ECK-AP-1-4 | ECK-AP-2-3 | -77 |
| ECK-AP-1-4 | ECK-AP-3-5 | -79 |
| ECK-AP-1-4 | ECK-AP-2-2 | -84 |
| ECK-AP-1-4 | ECK-AP-3-4 | -87 |
| ECK-AP-2-1 | ECK-AP-2-2 | -53 |
| ECK-AP-2-1 | ECK-AP-2-3 | -58 |
| ECK-AP-2-1 | ECK-AP-3-1 | -60 |
| ECK-AP-2-1 | ECK-AP-1-1 | -63 |
| ECK-AP-2-1 | ECK-AP-2-4 | -67 |
| ECK-AP-2-1 | ECK-AP-3-2 | -67 |
| ECK-AP-2-1 | ECK-AP-1-2 | -70 |
| ECK-AP-2-1 | ECK-AP-2-5 | -73 |
| ECK-AP-2-1 | ECK-AP-3-3 | -77 |
| ECK-AP-2-1 | ECK-AP-1-3 | -79 |
| ECK-AP-2-1 | ECK-AP-3-4 | -82 |
| ECK-AP-2-2 | ECK-AP-2-3 | -51 |
| ECK-AP-2-2 | ECK-AP-2-1 | -53 |
| ECK-AP-2-2 | ECK-AP-2-4 | -56 |
| ECK-AP-2-2 | ECK-AP-3-2 | -61 |
| ECK-AP-2-2 | ECK-AP-2-5 | -65 |
| ECK-AP-2-2 | ECK-AP-3-3 | -67 |

… (101 more rows in the original file)

## eck\_ap\_radios\_5ghz.csv

[Open the file](inputs/eck_ap_radios_5ghz.csv) · CSV table, 1 KB

| ap\_name | model | room | switch | port | primary\_channel | width\_mhz | tx\_power\_dbm | noise\_floor\_dbm | peak\_clients | peak\_channel\_util\_pct | median\_client\_snr\_db | retry\_rate\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ECK-AP-1-1 | C9120AXI-B | 101 | ECK-MDF-SW2 | Gi1/0/1 | 36 | 20 | 14 | -94 | 14 | 31 | 33 | 6 |
| ECK-AP-1-2 | C9120AXI-B | 105 | ECK-MDF-SW2 | Gi1/0/2 | 52 | 20 | 14 | -95 | 12 | 28 | 34 | 5 |
| ECK-AP-1-3 | C9120AXI-B | 109 | ECK-MDF-SW2 | Gi1/0/3 | 149 | 20 | 14 | -94 | 11 | 26 | 35 | 5 |
| ECK-AP-1-4 | C9120AXI-B | Lobby | ECK-MDF-SW2 | Gi1/0/13 | 132 | 20 | 17 | -93 | 23 | 33 | 31 | 8 |
| ECK-AP-2-1 | C9120AXI-B | 202 | ECK-IDF2-SW1 | Gi1/0/4 | 44 | 20 | 14 | -94 | 27 | 44 | 32 | 7 |
| ECK-AP-2-2 | C9120AXI-B | 205 | ECK-IDF2-SW1 | Gi1/0/13 | 60 | 20 | 11 | -95 | 31 | 47 | 33 | 7 |
| ECK-AP-2-3 | C9120AXI-B | 208 | ECK-IDF2-SW1 | Gi1/0/22 | 157 | 20 | 11 | -94 | 33 | 49 | 34 | 8 |
| ECK-AP-2-4 | C9120AXI-B | 211 | ECK-IDF2-SW1 | Gi1/0/31 | 108 | 20 | 11 | -93 | 29 | 45 | 33 | 7 |
| ECK-AP-2-5 | C9120AXI-B | 214 | ECK-IDF2-SW1 | Gi1/0/40 | 140 | 20 | 14 | -94 | 24 | 41 | 32 | 6 |
| ECK-AP-3-1 | C9120AXI-B | 302 | ECK-IDF3-SW1 | Gi1/0/4 | 48 | 20 | 14 | -95 | 13 | 27 | 34 | 5 |
| ECK-AP-3-2 | C9120AXI-B | 306 | ECK-IDF3-SW1 | Gi1/0/15 | 64 | 20 | 11 | -94 | 15 | 30 | 35 | 5 |
| ECK-AP-3-3 | C9120AXI-B | 310 | ECK-IDF3-SW1 | Gi1/0/24 | 153 | 20 | 11 | -93 | 18 | 34 | 33 | 6 |
| ECK-AP-3-4 | C9120AXI-B | 312 | ECK-IDF3-SW1 | Gi1/0/29 | 100 | 20 | 11 | -94 | 9 | 24 | 34 | 4 |
| ECK-AP-3-5 | C9120AXI-B | 316 | ECK-IDF3-SW1 | Gi1/0/45 | 136 | 20 | 14 | -95 | 14 | 29 | 33 | 5 |

## eckington\_change\_requests\_118-125.pdf

[Open the file](inputs/eckington_change_requests_118-125.pdf) · PDF, 14 KB

```
--- page 1 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 1
Change request
CR-118  Phones and desks for the appointment team
Requested by
Winona Matthews, Contact center manager
Submitted
10/05/2026
Where
Eckington, room 312 (old billing office)
System
Phones, switch ports
Wanted by
10/24, live Monday 11/02
Status
Submitted to Tiber for technical review
What do you want changed?
Set up 12 desks in 312 for the new appointment team. One phone and one PC at each. The wall jacks are 312-A
through 312-L and all twelve are empty.
Phones: the 8851, same as my three supervisors in 311. The team uses corded headsets that plug in the
headset jack on the phone.
Please put all 12 in the appointment line group.
Why?
We are bringing the Brightwood and Deanwood appointment lines in house. Right now an answering service
takes those calls on its own lines, so none of them touch our phone system today.
From their reports, the busiest hour runs about 80 calls. Average 4.2 minutes each, and that counts time on hold.
Anything else we should know?
Desks are being built 10/19 to 10/21. PCs are here already.

--- page 2 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 2
Change request
CR-119  Swap four cameras for pan-tilt-zoom
Requested by
Matthew Fisher, Facilities and security technician
Submitted
10/06/2026
Where
Eckington, outside and garage
System
Cameras, PoE
Wanted by
10/24
Status
Submitted to Tiber for technical review
What do you want changed?
Replace GAR-1, LOT-2, ENT-1 and AMB-1 with the new PTZ units. Same cable runs, same switch ports, same
IPs. Should be plug and play on your side, I just need the port power turned up if it is limited.
New camera data sheet says: PoE IEEE 802.3bt Type 3, Class 6, 51 W max at camera. Will not start on 802.3af
or 802.3at. 10/100/1000BASE-T. Operating -40 to 50 C. Video 4K, 12 Mbps typical.
Why?
Two break-ins in the garage this summer. Fixed cameras miss the ramp and the far row.
Anything else we should know?
Cameras are due 10/22. I do the mounting and I will be there on the 24th with a lift until 9 pm.

--- page 3 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 3
Change request
CR-120  Go to 80 MHz on the Eckington Wi-Fi
Requested by
Dmitri Watkins, Systems engineer
Submitted
10/07/2026
Where
Eckington, all 14 access points
System
Wireless, 5 GHz
Wanted by
10/24
Status
Submitted to Tiber for technical review
What do you want changed?
Change channel width on all 5 GHz radios at Eckington from 20 MHz to 80 MHz. Leave channel selection to
whatever you think best.
Why?
Providers on the second floor report video visits freezing, mostly between 1 and 4 in the afternoon. Laptops link
at 200 to 287 Mbps at 20 MHz. At 80 MHz they would link at about four times that, which should give video the
headroom.
Floors 1 and 3 have not complained, but I would rather have one setting everywhere.
Anything else we should know?
All staff laptops are Wi-Fi 6, 2x2. Wi-Fi 6E is not in the plan before 2028.

--- page 4 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 4
Change request
CR-121  Put telehealth video in the voice queue
Requested by
Dmitri Watkins, Systems engineer
Submitted
10/07/2026
Where
Deanwood, WAN
System
QoS
Wanted by
10/24
Status
Submitted to Tiber for technical review
What do you want changed?
Mark the video from the six telehealth carts at Deanwood as EF so it rides in the priority queue with voice, and
raise the queue to fit.
Carts are 10.42.52.31 to .36. Media is UDP, source ports 50000 to 50059 on the cart. The far end is the video
bridge at Eckington, 10.42.4.60, using the same port range.
Why?
Picture breaks up when the site is busy. Voice on the same circuit is clean, so the same treatment should fix
video.
Anything else we should know?
Each cart sends and receives 2.0 Mbps at 720p. In flu season all six can be in use at once. The carts cannot set
DSCP themselves.

--- page 5 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 5
Change request
CR-122  Network for new imaging rooms
Requested by
Ann George, Imaging manager
Submitted
10/08/2026
Where
Brightwood, rooms 118, 119 and 120
System
New VLAN and subnet, switch ports
Wanted by
Before vendor install Monday 11/09
Status
Submitted to Tiber for technical review
What do you want changed?
The x-ray vendor sent a network sheet and needs these set up before they come. VLAN 70, subnet
10.42.50.0/24, gateway 10.42.50.1.
X-ray console: jack 118-A, .11
X-ray detector base: jack 118-B, .12
X-ray generator service port: jack 118-C, .13
Ultrasound 1: jack 119-A, .14
Ultrasound 2: jack 119-B, .15
Reading station: jack 120-A, .16
All six send to or read from PACS at Eckington, 10.42.7.20.
Why?
New digital x-ray room and two ultrasounds. We expect around 45 studies a day, 9 in the busiest hour, about 65
MB each.
Anything else we should know?
The vendor said the addresses can change up to a week before install if we tell them. None of the equipment
uses PoE.

--- page 6 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 6
Change request
CR-123  10 gig uplink for the second floor
Requested by
Jordan Holmes, IT support technician
Submitted
10/08/2026
Where
Eckington, MDF to IDF2
System
Switch uplink
Wanted by
10/24
Status
Submitted to Tiber for technical review
What do you want changed?
Take the IDF2 uplink from 1G to 10G. Both switches take SFP+ so it is just a matter of changing the optics. I
already have two SFP-10G-SR, same part as IDF3. Pull the old 1G ones, put these in on the same strands.
Why?
The 1G link is pegged in the afternoon and dropping packets. Scanning room 215 and the backups all go over it.
Anything else we should know?
I can be at either end on the night. Five minute outage should do it.

--- page 7 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 7
Change request
CR-124  Cut the phone lines from 46 to 23
Requested by
Lorraine Foster, Director of operations
Submitted
10/09/2026
Where
All sites, SIP trunk
System
Voice trunk
Wanted by
By the November bill if possible
Status
Submitted to Tiber for technical review
What do you want changed?
Please have the carrier take us from 46 call paths down to 23.
Why?
The carrier portal says our average hourly peak is 20. We seem to be holding more than twice what we use.
Anything else we should know?
If 23 is wrong I am happy with the right number, just tell me what it is.

--- page 8 of 8 ---
Eckington Family Health Center  |  Tiber member portal export 10/14/2026
Page 8
Change request
CR-125  Evening hours at Brightwood
Requested by
Yasmin Gonzales, Brightwood site manager
Submitted
10/12/2026
Where
Brightwood
System
Phone schedule
Wanted by
Tuesday 11/03
Status
Submitted to Tiber for technical review
What do you want changed?
From Tuesday November 3 we are open until 8 pm on Tuesdays and Thursdays. Opening time stays 8 am.
Monday, Wednesday and Friday do not change.
Please keep calls ringing at the front desk until 8 on those two days, then nurse line as usual.
Why?
New evening clinic.
Anything else we should know?
Front desk is staffed to 8:15 on both days. We will follow the normal holiday calendar.
```

## eckington\_network\_record.xlsx

[Open the file](inputs/eckington_network_record.xlsx) · Excel workbook, 43 KB

**Sheet: Switches**

| Eckington Family Health Center: switches |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Network record kept by Tiber Health Network Cooperative. Last audit 10/09/2026. |   |   |   |   |   |   |   |   |
| Sites: ECK = Eckington (3 floors), BRT = Brightwood, DEA = Deanwood. |   |   |   |   |   |   |   |   |
| PoE allocated is the total of the class values on the Ports sheet. |   |   |   |   |   |   |   |   |
| Switch | Model | Location | Access ports | Open ports | Max PoE per port | PoE budget (W) | PoE allocated (W) | Notes |
| ECK-MDF-SW1 | C9200L-48P-4X | MDF, floor 1 | 48 | 7 | 30 W (802.3at) | 740 | 354.2 | one 1000 W supply; second bay empty |
| ECK-MDF-SW2 | C9300-24U | MDF, floor 1 | 24 | 9 | 60 W (UPOE, 802.3bt Type 3) | 830 | 166.2 | same rack as SW1 |
| ECK-IDF2-SW1 | C9200L-48P-4X | IDF, floor 2 | 48 | 7 | 30 W (802.3at) | 740 | 390.8 | one 1000 W supply; second bay empty |
| ECK-IDF3-SW1 | C9200L-48P-4X | IDF, floor 3 | 48 | 15 | 30 W (802.3at) | 740 | 417.8 | one 1000 W supply; second bay empty |
| BRT-SW1 | C9200L-48P-4X | Brightwood closet | 48 | 10 | 30 W (802.3at) | 740 | 393.6 |   |
| BRT-SW2 | C9200L-24P-4X | Brightwood closet | 24 | 8 | 30 W (802.3at) | 370 | 146.8 |   |
| DEA-SW1 | C9200L-48P-4X | Deanwood closet | 48 | 9 | 30 W (802.3at) | 740 | 351.6 |   |
| ECK-CORE-1 | C9500-16X | MDF, floor 1 | 16 | 9 | none (SFP/SFP+ only) |   |   | 16 x 1/10G SFP+. See Core ports |

**Sheet: Ports**

| Access ports, all sites |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 999 = parking VLAN for shut ports. PCs plug in behind the phones. |   |   |   |   |   |   |   |   |   |   |
| Switch | Port | Status | Access VLAN | Voice VLAN | Jack / run | Room | Device | PoE class | PoE allocated (W) | Note |
| ECK-MDF-SW1 | Gi1/0/1 | connected | 10 | 20 | 101-A | 101 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/2 | connected | 10 | 20 | 101-B | 101 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/3 | connected | 10 |   | 101-C | 101 | Printer |   |   |   |
| ECK-MDF-SW1 | Gi1/0/4 | connected | 10 | 20 | 102-A | 102 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/5 | connected | 10 | 20 | 102-B | 102 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/6 | disabled | 999 |   | 102-C | 102 | (open) |   |   |   |
| ECK-MDF-SW1 | Gi1/0/7 | connected | 10 | 20 | 103-A | 103 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/8 | connected | 10 | 20 | 103-B | 103 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/9 | connected | 10 | 20 | 104-A | 104 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/10 | connected | 10 | 20 | 104-B | 104 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/11 | disabled | 999 |   | 104-C | 104 | (open) |   |   |   |
| ECK-MDF-SW1 | Gi1/0/12 | connected | 10 | 20 | 105-A | 105 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/13 | connected | 10 | 20 | 105-B | 105 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/14 | connected | 10 |   | 105-C | 105 | Printer |   |   |   |
| ECK-MDF-SW1 | Gi1/0/15 | connected | 10 | 20 | 106-A | 106 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/16 | connected | 10 | 20 | 106-B | 106 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/17 | disabled | 999 |   | 106-C | 106 | (open) |   |   |   |
| ECK-MDF-SW1 | Gi1/0/18 | connected | 10 | 20 | 107-A | 107 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/19 | connected | 10 | 20 | 107-B | 107 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/20 | connected | 10 | 20 | 108-A | 108 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/21 | connected | 10 | 20 | 108-B | 108 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/22 | connected | 10 |   | 108-C | 108 | Printer |   |   |   |
| ECK-MDF-SW1 | Gi1/0/23 | connected | 10 | 20 | 109-A | 109 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/24 | connected | 10 | 20 | 109-B | 109 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/25 | disabled | 999 |   | 109-C | 109 | (open) |   |   | jack damaged 3/2024 |
| ECK-MDF-SW1 | Gi1/0/26 | connected | 10 | 20 | 110-A | 110 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/27 | connected | 10 | 20 | 110-B | 110 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/28 | disabled | 999 |   | 110-C | 110 | (open) |   |   |   |
| ECK-MDF-SW1 | Gi1/0/29 | connected | 10 | 20 | 112-A | 112 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/30 | connected | 10 | 20 | 112-B | 112 | Phone 8841 + PC | 2 | 7 |   |
| ECK-MDF-SW1 | Gi1/0/31 | disabled | 999 |   | 112-C | 112 | (open) |   |   |   |
| ECK-MDF-SW1 | Gi1/0/32 | disabled | 999 |   | 112-D | 112 | (open) |   |   |   |
| ECK-MDF-SW1 | Gi1/0/33 | connected | 50 |   | CAM-AMB-1 | Ambulance bay | CAM AMB-1 | 3 | 15.4 | Cat5e, 63 m |
| ECK-MDF-SW1 | Gi1/0/34 | connected | 50 |   | CAM-HAL-2 | Hall 1E | CAM HAL-2 | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/35 | connected | 50 |   | CAM-HAL-1 | Hall 1W | CAM HAL-1 | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/36 | connected | 50 |   | CAM-LOB-1 | Lobby | CAM LOB-1 | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/37 | connected | 50 |   | CAM-LOB-2 | Lobby | CAM LOB-2 | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/38 | connected | 20 |   | MDF | MDF | ATA, paging |   |   | local power |
| ECK-MDF-SW1 | Gi1/0/39 | connected | 20 |   | MDF | MDF | ATA, fax 101 |   |   | local power |
| ECK-MDF-SW1 | Gi1/0/40 | connected | 99 |   | MDF | MDF | UPS mgmt card |   |   |   |
| ECK-MDF-SW1 | Gi1/0/41 | connected | 50 |   | ACS-1 | Main entrance | Door controller | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/42 | connected | 50 |   | CAM-ENT-1 | Main entrance canopy | CAM ENT-1 | 3 | 15.4 | Cat6, 46 m |
| ECK-MDF-SW1 | Gi1/0/43 | connected | 50 |   | CAM-GAR-1 | P1 garage ramp | CAM GAR-1 | 3 | 15.4 | Cat6, 71 m |
| ECK-MDF-SW1 | Gi1/0/44 | connected | 50 |   | ACS-3 | Pharmacy 108 | Door controller | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/45 | connected | 50 |   | CAM-RX-1 | Pharmacy 108 | CAM RX-1 | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/46 | connected | 50 |   | CAM-RX-2 | Pharmacy 108 | CAM RX-2 | 3 | 15.4 |   |
| ECK-MDF-SW1 | Gi1/0/47 | connected | 50 |   | CAM-LOT-2 | Rear lot pole | CAM LOT-2 | 3 | 15.4 | Cat6 outdoor, 88 m |
| ECK-MDF-SW1 | Gi1/0/48 | connected | 50 |   | ACS-2 | Staff entrance | Door controller | 3 | 15.4 |   |
| ECK-MDF-SW2 | Gi1/0/1 | connected | 99 |   | 101-AP | 101 | ECK-AP-1-1 | 4 | 30 | trunk, native 99 |
| ECK-MDF-SW2 | Gi1/0/2 | connected | 99 |   | 105-AP | 105 | ECK-AP-1-2 | 4 | 30 | trunk, native 99 |
| ECK-MDF-SW2 | Gi1/0/3 | connected | 99 |   | 109-AP | 109 | ECK-AP-1-3 | 4 | 30 | trunk, native 99 |
| ECK-MDF-SW2 | Gi1/0/4 | connected | 40 |   | LOB-K1 | Lobby | Check-in kiosk 1 |   |   | local power |
| ECK-MDF-SW2 | Gi1/0/5 | connected | 40 |   | LOB-K2 | Lobby | Check-in kiosk 2 |   |   | local power |
| ECK-MDF-SW2 | Gi1/0/6 | connected | 40 |   | LOB-K3 | Lobby | Check-in kiosk 3 |   |   | local power |
| ECK-MDF-SW2 | Gi1/0/7 | connected | 40 |   | LOB-K4 | Lobby | Check-in kiosk 4 |   |   | local power |
| ECK-MDF-SW2 | Gi1/0/8 | connected | 40 |   | LOB-K5 | Lobby | Check-in kiosk 5 |   |   | local power |
| ECK-MDF-SW2 | Gi1/0/9 | connected | 40 |   | LOB-K6 | Lobby | Check-in kiosk 6 |   |   | local power |

… (231 more rows in the original file)

**Sheet: Core ports**

| ECK-CORE-1 (C9500-16X) |   |   |   |   |   |
|---|---|---|---|---|---|
| Ports take 1G or 10G optics. Te1/1/2 to Te1/1/4 are empty on every Eckington access switch. |   |   |   |   |   |
| Port | Status | Optic fitted | To | Fiber strands | Note |
| Te1/0/1 | up 10G | SFP-10G-SR | ECK-MDF-SW1 Te1/1/1 | in-rack OM4 |   |
| Te1/0/2 | up 10G | SFP-10G-SR | ECK-MDF-SW2 Te1/1/1 | in-rack OM4 |   |
| Te1/0/3 | up 1G | GLC-SX-MMD | ECK-IDF2-SW1 Te1/1/1 | F2-01/02 | single link |
| Te1/0/4 | up 10G | SFP-10G-SR | ECK-IDF3-SW1 Te1/1/1 | F3-01/02 |   |
| Te1/0/5 | up 1G | GLC-TE | ECK-RTR1 Gi0/0/1 | copper |   |
| Te1/0/6 | up 1G | GLC-TE | Voice gateway (CUBE) | copper |   |
| Te1/0/7 | up 10G | SFP-10G-SR | Server host 1 | in-rack OM4 |   |
| Te1/0/8 | down | empty |   |   |   |
| Te1/0/9 | down | empty |   |   |   |
| Te1/0/10 | down | empty |   |   |   |
| Te1/0/11 | down | empty |   |   |   |
| Te1/0/12 | down | empty |   |   |   |
| Te1/0/13 | down | empty |   |   |   |
| Te1/0/14 | down | empty |   |   |   |
| Te1/0/15 | down | empty |   |   |   |
| Te1/0/16 | down | empty |   |   |   |

**Sheet: Fiber**

| Eckington riser fiber |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tested 06/2025, end to end including connectors. |   |   |   |   |   |   |
| Run | Strand | Type | Length (m) | Installed | Use | Loss at 850 nm (dB) |
| MDF to IDF2 | F2-01 | 62.5/125 OM1, 200 MHz.km at 850 nm | 92 | 2004 | in use, IDF2 uplink | 1.2 |
| MDF to IDF2 | F2-02 | 62.5/125 OM1, 200 MHz.km at 850 nm | 92 | 2004 | in use, IDF2 uplink | 1.1 |
| MDF to IDF2 | F2-03 | 62.5/125 OM1, 200 MHz.km at 850 nm | 92 | 2004 | dark, terminated LC | 1.1 |
| MDF to IDF2 | F2-04 | 62.5/125 OM1, 200 MHz.km at 850 nm | 92 | 2004 | dark, terminated LC | 1.2 |
| MDF to IDF2 | F2-05 | 62.5/125 OM1, 200 MHz.km at 850 nm | 92 | 2004 | dark, terminated ST | 1.6 |
| MDF to IDF2 | F2-06 | 62.5/125 OM1, 200 MHz.km at 850 nm | 92 | 2004 | dark, terminated ST | 1.7 |
| MDF to IDF3 | F3-01 | 50/125 OM4 | 118 | 2019 | in use, IDF3 uplink | 0.6 |
| MDF to IDF3 | F3-02 | 50/125 OM4 | 118 | 2019 | in use, IDF3 uplink | 0.6 |
| MDF to IDF3 | F3-03 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.7 |
| MDF to IDF3 | F3-04 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.6 |
| MDF to IDF3 | F3-05 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.7 |
| MDF to IDF3 | F3-06 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.6 |
| MDF to IDF3 | F3-07 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.6 |
| MDF to IDF3 | F3-08 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.7 |
| MDF to IDF3 | F3-09 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.6 |
| MDF to IDF3 | F3-10 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.6 |
| MDF to IDF3 | F3-11 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.7 |
| MDF to IDF3 | F3-12 | 50/125 OM4 | 118 | 2019 | dark, terminated LC | 0.7 |

**Sheet: Uplinks**

| Eckington uplinks, 30 days to 10/09/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Figures are for the busier direction. |   |   |   |   |   |
| Link | Speed | 95th percentile (Gbps) | Peak (Gbps) | Output drops | Note |
| ECK-MDF-SW1 uplink | 10 Gbps | 0.31 | 0.72 | 0 |   |
| ECK-MDF-SW2 uplink | 10 Gbps | 0.22 | 0.41 | 0 |   |
| ECK-IDF2-SW1 uplink | 1 Gbps | 0.69 | 0.97 | 41870 | Busy 13:00 to 16:00: records scanning and PC backups |
| ECK-IDF3-SW1 uplink | 10 Gbps | 0.34 | 0.8 | 0 |   |

**Sheet: WAN**

| WAN circuits, 30 days to 10/09/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Carrier drops EF above its share. Excess in the other classes is carried as default. |   |   |   |   |   |   |
| Deanwood voice, busiest hour: 14 calls at once, G.711 at 20 ms. |   |   |   |   |   |   |
| Circuit | Site | Rate | 95th percentile (Mbps) | Peak (Mbps) | Path | Carrier class profile (share of circuit rate) |
| ECK-WAN | Eckington hub | 1 Gbps | 212 | 388 | Hub for BRT and DEA, internet, voice gateway | n/a |
| BRT-WAN | Brightwood | 100 Mbps | 38 | 71 | Ethernet, hub and spoke to ECK | EF 10%, AF4x 30%, CS3/AF3x 35%, rest default |
| DEA-WAN | Deanwood | 50 Mbps | 41 | 50 | Ethernet, hub and spoke to ECK | EF 10%, AF4x 30%, CS3/AF3x 35%, rest default |

**Sheet: IP plan**

| Address plan for 10.42.0.0/16 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All subnets are routed between the three sites. Site blocks are summarized at the hub. |   |   |   |   |   |   |
| Site | Site block | VLAN | Name | Subnet | Gateway | ACL on gateway |
| ECK | 10.42.0.0/19 | 10 | Staff data | 10.42.1.0/24 | 10.42.1.1 | none |
| ECK | 10.42.0.0/19 | 20 | Voice | 10.42.2.0/24 | 10.42.2.1 | none |
| ECK | 10.42.0.0/19 | 30 | Staff Wi-Fi | 10.42.3.0/24 | 10.42.3.1 | none |
| ECK | 10.42.0.0/19 | 40 | Clinical devices | 10.42.4.0/24 | 10.42.4.1 | CLIN-IN |
| ECK | 10.42.0.0/19 | 50 | Physical security | 10.42.5.0/24 | 10.42.5.1 | SEC-IN |
| ECK | 10.42.0.0/19 | 60 | Guest Wi-Fi | 10.42.6.0/24 | 10.42.6.1 | GUEST-IN |
| ECK | 10.42.0.0/19 | 70 | Imaging | 10.42.7.0/24 | 10.42.7.1 | IMG-IN |
| ECK | 10.42.0.0/19 | 99 | Management | 10.42.9.0/24 | 10.42.9.1 | none |
| BRT | 10.42.32.0/20 | 10 | Staff data | 10.42.33.0/24 | 10.42.33.1 | none |
| BRT | 10.42.32.0/20 | 20 | Voice | 10.42.34.0/24 | 10.42.34.1 | none |
| BRT | 10.42.32.0/20 | 30 | Staff Wi-Fi | 10.42.35.0/24 | 10.42.35.1 | none |
| BRT | 10.42.32.0/20 | 40 | Clinical devices | 10.42.36.0/24 | 10.42.36.1 | CLIN-IN |
| BRT | 10.42.32.0/20 | 50 | Physical security | 10.42.37.0/24 | 10.42.37.1 | SEC-IN |
| BRT | 10.42.32.0/20 | 60 | Guest Wi-Fi | 10.42.38.0/24 | 10.42.38.1 | GUEST-IN |
| BRT | 10.42.32.0/20 | 99 | Management | 10.42.41.0/24 | 10.42.41.1 | none |
| DEA | 10.42.48.0/20 | 10 | Staff data | 10.42.49.0/24 | 10.42.49.1 | none |
| DEA | 10.42.48.0/20 | 20 | Voice | 10.42.50.0/24 | 10.42.50.1 | none |
| DEA | 10.42.48.0/20 | 30 | Staff Wi-Fi | 10.42.51.0/24 | 10.42.51.1 | none |
| DEA | 10.42.48.0/20 | 40 | Clinical devices | 10.42.52.0/24 | 10.42.52.1 | CLIN-IN |
| DEA | 10.42.48.0/20 | 50 | Physical security | 10.42.53.0/24 | 10.42.53.1 | SEC-IN |
| DEA | 10.42.48.0/20 | 60 | Guest Wi-Fi | 10.42.54.0/24 | 10.42.54.1 | GUEST-IN |
| DEA | 10.42.48.0/20 | 99 | Management | 10.42.57.0/24 | 10.42.57.1 | none |

**Sheet: DHCP**

| DHCP scopes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Peak leases over the 30 days to 10/09/2026. VLANs 50, 70 and 99 are static only. |   |   |   |   |   |   |
| Site | VLAN | Scope | Range | Pool size | Peak leases | Note |
| ECK | 10 | Staff data | 10.42.1.50 to .249 | 200 | 81 |   |
| ECK | 20 | Voice | 10.42.2.50 to .149 | 100 | 76 | .10 to .49 static ATAs and paging; .150 to .199 unassigned; .200 to .254 static voice servers |
| ECK | 30 | Staff Wi-Fi | 10.42.3.20 to .250 | 231 | 118 |   |
| ECK | 40 | Clinical devices | 10.42.4.50 to .199 | 150 | 64 |   |
| ECK | 60 | Guest Wi-Fi | 10.42.6.20 to .250 | 231 | 97 | 2 h lease |
| BRT | 10 | Staff data | 10.42.33.50 to .249 | 200 | 36 |   |
| BRT | 20 | Voice | 10.42.34.50 to .149 | 100 | 34 |   |
| BRT | 30 | Staff Wi-Fi | 10.42.35.20 to .250 | 231 | 41 |   |
| BRT | 40 | Clinical devices | 10.42.36.50 to .199 | 150 | 22 |   |
| BRT | 60 | Guest Wi-Fi | 10.42.38.20 to .250 | 231 | 52 | 2 h lease |
| DEA | 10 | Staff data | 10.42.49.50 to .249 | 200 | 22 |   |
| DEA | 20 | Voice | 10.42.50.50 to .149 | 100 | 20 |   |
| DEA | 30 | Staff Wi-Fi | 10.42.51.20 to .250 | 231 | 29 |   |
| DEA | 40 | Clinical devices | 10.42.52.50 to .199 | 150 | 17 | .20 to .49 static, carts at .31 to .36 |
| DEA | 60 | Guest Wi-Fi | 10.42.54.20 to .250 | 231 | 38 | 2 h lease |

**Sheet: UPS**

| UPS units |   |   |   |   |   |
|---|---|---|---|---|---|
| Load read 10/09/2026. |   |   |   |   |   |
| UPS | Feeds | Rating (VA) | Rating (W) | Metered load (W) | Runtime at load (min) |
| ECK-UPS-MDF | Core, MDF-SW1, MDF-SW2, router, voice gateway, NVR-1 | 3000 | 2700 | 1840 | 17 |
| ECK-UPS-IDF2 | IDF2-SW1 | 1440 | 1000 | 585 | 19 |
| ECK-UPS-IDF3 | IDF3-SW1 | 1440 | 1000 | 610 | 18 |
| BRT-UPS | BRT closet | 2200 | 1980 | 890 | 24 |
| DEA-UPS | DEA closet | 1440 | 1000 | 540 | 21 |

**Sheet: Voice trunk**

| SIP trunk and call control |   |
|---|---|
| Item | Value |
| Trunk | One SIP trunk at Eckington, serves all three sites |
| Call paths contracted | 46 |
| Session limit on voice gateway (CUBE) | 46, set to match the contract |
| Codec | G.711 mu-law, 20 ms |
| Carrier change terms | Any whole number of paths. 10 business days from order. Increases and decreases alike |
| Traffic records | Hourly file, 09/14 to 10/09/2026 |
| Call control | CUCM cluster hosted by Tiber; member time schedules held there |

**Sheet: Call schedules**

| CUCM time schedules |   |   |   |   |   |
|---|---|---|---|---|---|
| Closed greetings state the opening hours. Each site records its own. |   |   |   |   |   |
| Schedule | Site | Days | Hours | In hours, calls go to | Otherwise / note |
| ECK-OPEN | Eckington | Mon to Fri | 08:00 to 18:00 | Eckington main menu | Nurse line |
| BRT-OPEN | Brightwood | Mon to Fri | 08:00 to 17:30 | Brightwood front desk group (12 phones) | Nurse line |
| DEA-OPEN | Deanwood | Mon to Fri | 08:00 to 17:30 | Deanwood front desk group (6 phones) | Nurse line |
| HOL-2026 | All sites | 11/11, 11/26, 11/27, 12/25/2026 and 01/01/2027 | all day | Holiday greeting, then nurse line | Checked before the OPEN schedules |

**Sheet: E911**

| Emergency response locations |   |   |   |
|---|---|---|---|
| A phone that matches no location falls back to the Eckington front door address with no floor. |   |   |   |
| Location | Covers | Phones found by | Callback number (ELIN) |
| ECK-1 | Eckington floor 1 | ECK-MDF-SW1 Gi1/0/1 to 48 | 202-555-0141 |
| ECK-2 | Eckington floor 2 | ECK-IDF2-SW1 Gi1/0/1 to 48 | 202-555-0142 |
| ECK-3W | Eckington floor 3 west, rooms 301 to 309 | ECK-IDF3-SW1 Gi1/0/1 to 22 | 202-555-0143 |
| ECK-3E | Eckington floor 3 east, rooms 310 to 316 | not mapped by port; phones entered one by one | 202-555-0144 |
| BRT | Brightwood, all rooms | 10.42.34.0/24 | 202-555-0145 |
| DEA | Deanwood, all rooms | 10.42.50.0/24 | 202-555-0146 |

… (2 more sheets in the original file: Spares, Change windows)

## sip\_trunk\_hourly\_2026-09-14\_to\_10-09.csv

[Open the file](inputs/sip_trunk_hourly_2026-09-14_to_10-09.csv) · CSV table, 10 KB

| date | day | hour\_start | inbound\_calls | outbound\_calls | total\_calls | channel\_seconds | peak\_channels | calls\_blocked |
|---|---|---|---|---|---|---|---|---|
| 2026-09-14 | Mon | 07:00 | 53 | 26 | 79 | 15991 | 10 | 0 |
| 2026-09-14 | Mon | 08:00 | 201 | 86 | 287 | 55370 | 22 | 0 |
| 2026-09-14 | Mon | 09:00 | 238 | 118 | 356 | 68750 | 28 | 0 |
| 2026-09-14 | Mon | 10:00 | 253 | 120 | 373 | 72355 | 30 | 0 |
| 2026-09-14 | Mon | 11:00 | 226 | 101 | 327 | 65803 | 29 | 0 |
| 2026-09-14 | Mon | 12:00 | 146 | 68 | 214 | 44027 | 19 | 0 |
| 2026-09-14 | Mon | 13:00 | 208 | 79 | 287 | 56521 | 23 | 0 |
| 2026-09-14 | Mon | 14:00 | 215 | 97 | 312 | 63093 | 27 | 0 |
| 2026-09-14 | Mon | 15:00 | 179 | 85 | 264 | 50940 | 23 | 0 |
| 2026-09-14 | Mon | 16:00 | 152 | 63 | 215 | 42361 | 19 | 0 |
| 2026-09-14 | Mon | 17:00 | 89 | 35 | 124 | 25384 | 13 | 0 |
| 2026-09-14 | Mon | 18:00 | 33 | 12 | 45 | 9018 | 7 | 0 |
| 2026-09-15 | Tue | 07:00 | 54 | 24 | 78 | 15123 | 10 | 0 |
| 2026-09-15 | Tue | 08:00 | 168 | 86 | 254 | 50755 | 23 | 0 |
| 2026-09-15 | Tue | 09:00 | 243 | 90 | 333 | 66989 | 27 | 0 |
| 2026-09-15 | Tue | 10:00 | 236 | 98 | 334 | 67304 | 28 | 0 |
| 2026-09-15 | Tue | 11:00 | 204 | 89 | 293 | 60685 | 26 | 0 |
| 2026-09-15 | Tue | 12:00 | 138 | 56 | 194 | 39425 | 20 | 0 |
| 2026-09-15 | Tue | 13:00 | 193 | 86 | 279 | 54838 | 24 | 0 |
| 2026-09-15 | Tue | 14:00 | 180 | 87 | 267 | 53236 | 22 | 0 |
| 2026-09-15 | Tue | 15:00 | 160 | 79 | 239 | 48826 | 21 | 0 |
| 2026-09-15 | Tue | 16:00 | 129 | 65 | 194 | 39953 | 18 | 0 |
| 2026-09-15 | Tue | 17:00 | 83 | 32 | 115 | 23705 | 13 | 0 |
| 2026-09-15 | Tue | 18:00 | 28 | 12 | 40 | 7946 | 7 | 0 |
| 2026-09-16 | Wed | 07:00 | 50 | 23 | 73 | 14222 | 8 | 0 |
| 2026-09-16 | Wed | 08:00 | 182 | 85 | 267 | 53781 | 22 | 0 |
| 2026-09-16 | Wed | 09:00 | 230 | 96 | 326 | 64518 | 29 | 0 |
| 2026-09-16 | Wed | 10:00 | 240 | 99 | 339 | 67884 | 29 | 0 |
| 2026-09-16 | Wed | 11:00 | 199 | 76 | 275 | 56758 | 26 | 0 |
| 2026-09-16 | Wed | 12:00 | 147 | 65 | 212 | 42035 | 18 | 0 |
| 2026-09-16 | Wed | 13:00 | 185 | 93 | 278 | 53653 | 22 | 0 |
| 2026-09-16 | Wed | 14:00 | 183 | 92 | 275 | 54296 | 22 | 0 |
| 2026-09-16 | Wed | 15:00 | 169 | 76 | 245 | 47438 | 20 | 0 |
| 2026-09-16 | Wed | 16:00 | 138 | 68 | 206 | 41576 | 18 | 0 |
| 2026-09-16 | Wed | 17:00 | 77 | 38 | 115 | 22750 | 13 | 0 |
| 2026-09-16 | Wed | 18:00 | 30 | 13 | 43 | 8577 | 6 | 0 |
| 2026-09-17 | Thu | 07:00 | 51 | 19 | 70 | 13737 | 8 | 0 |
| 2026-09-17 | Thu | 08:00 | 168 | 71 | 239 | 49525 | 21 | 0 |
| 2026-09-17 | Thu | 09:00 | 218 | 92 | 310 | 59654 | 27 | 0 |
| 2026-09-17 | Thu | 10:00 | 220 | 103 | 323 | 65614 | 27 | 0 |
| 2026-09-17 | Thu | 11:00 | 183 | 78 | 261 | 53336 | 24 | 0 |
| 2026-09-17 | Thu | 12:00 | 138 | 52 | 190 | 37158 | 19 | 0 |
| 2026-09-17 | Thu | 13:00 | 193 | 73 | 266 | 54503 | 25 | 0 |
| 2026-09-17 | Thu | 14:00 | 178 | 81 | 259 | 51873 | 21 | 0 |
| 2026-09-17 | Thu | 15:00 | 155 | 72 | 227 | 44599 | 21 | 0 |
| 2026-09-17 | Thu | 16:00 | 143 | 52 | 195 | 38835 | 20 | 0 |
| 2026-09-17 | Thu | 17:00 | 77 | 37 | 114 | 22553 | 12 | 0 |
| 2026-09-17 | Thu | 18:00 | 26 | 11 | 37 | 7225 | 6 | 0 |
| 2026-09-18 | Fri | 07:00 | 49 | 18 | 67 | 13564 | 8 | 0 |
| 2026-09-18 | Fri | 08:00 | 176 | 67 | 243 | 50193 | 23 | 0 |
| 2026-09-18 | Fri | 09:00 | 213 | 81 | 294 | 57288 | 24 | 0 |
| 2026-09-18 | Fri | 10:00 | 212 | 95 | 307 | 63717 | 27 | 0 |
| 2026-09-18 | Fri | 11:00 | 181 | 88 | 269 | 54768 | 23 | 0 |
| 2026-09-18 | Fri | 12:00 | 129 | 49 | 178 | 36753 | 16 | 0 |
| 2026-09-18 | Fri | 13:00 | 180 | 73 | 253 | 52544 | 23 | 0 |
| 2026-09-18 | Fri | 14:00 | 169 | 87 | 256 | 49689 | 24 | 0 |
| 2026-09-18 | Fri | 15:00 | 169 | 61 | 230 | 46098 | 21 | 0 |
| 2026-09-18 | Fri | 16:00 | 125 | 60 | 185 | 37965 | 17 | 0 |
| 2026-09-18 | Fri | 17:00 | 72 | 30 | 102 | 19977 | 11 | 0 |

… (181 more rows in the original file)
