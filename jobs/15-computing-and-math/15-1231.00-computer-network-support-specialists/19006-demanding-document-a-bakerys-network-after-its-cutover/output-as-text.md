# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RSB\_Drawings\_N-201\_N-202.pdf

[Open the file](output/RSB_Drawings_N-201_N-202.pdf) · PDF, 62 KB

```
--- page 1 of 2 ---
POGUE'S RUN TELEPHONE & DATA, INC.
1127 E. Washington Street, Indianapolis, IN 46202
RURAL STREET BAKING COMPANY
2340 N. Rural Street, Indianapolis, IN 46218
NETWORK, PHYSICAL
Dwg N-201
Rev 1  AS BUILT
Job 26-0417    27 May 2026
As found 17 May 2026    Not to scale
Drawn ____________   Checked ____________
N-201  How the closets and the store are connected
SERVER ROOM (MDF)
room 104
INTERNET BOX (ONT)
Circle City Fiber, east wall
RSB-FW01  firewall
FortiGate 60F, SN FGT60FTK23014482
wan1
internal1 to port 47
RSB-MDF-SW1 C9200L-48P-4X   SN FJC27341A2M
1
P
2
P
3
P
4
P
5
P
6
P
7
P
8
P
9
P
10
P
11
P
12
P
13
P
14
P
15
P
16
P
17
O
18
X
19
O
20
·
21
P
22
·
23
·
24
·
25
W
26
W
27
·
28
·
29
C
30
C
31
·
32
·
33
D
34
O
35
·
36
·
37
S
38
S
39
S
40
S
41
S
42
·
43
·
44
·
45
·
46
·
47
L
48
·
Uplinks
1/1/1  link 1
to closet A
1/1/2  link 2
lit, not working
1/1/3  link 3
to B, stand-in
1/1/4
for link 4
Also in this rack
SRV01
Dell PowerEdge T350 server and its management card
port 37, 38
NVR01
AXIS S1264 camera recorder
port 39
PBX01
Yeastar P560 phone system
port 40
UPS-MDF
APC SMT1500RM2UC battery unit, new May 2026
port 41
What this room feeds
Offices
17 phones, 15 PCs, 2 Wi-Fi points, 2 cameras, 2 printers, office
time clock
Front door
DC-01, jack M-33, port 33
Jacks and cables
Panel M-01 to M-34: 28 office jacks, Cat 5e from 2004, new labels. Panel number =
port number.
M-18: would not link, do not use. Accounts laser printer is on M-19, port 19.
F-02 (new fiber for closet B) is coiled above the ceiling on this side, tagged.
Old FBR-1 to closet A is retired. FBR-2: only strands 3-4 are good.
Old switches on the bottom shelf (3560, two 2960S) are out of service.
CLOSET A
mezzanine 131
RSB-A-SW1
C9200L-48P-4X   SN FJC27341A0K
1
P
2
P
3
P
4
P
5
P
6
P
7
M
8
M
9
M
10
M
11
M
12
M
13
M
14
M
15
M
16
M
17
W
18
W
19
W
20
W
21
W
22
X
23
M
24
M
25
D
26
D
27
D
28
O
29
O
30
M
31
C
32
C
33
C
34
C
35
C
36
N
37
C
38
P
39
P
40
W
41
H
42
H
43
H
44
·
45
·
46
·
47
·
48
L
Uplinks
1/1/1  link 1
to server room
1/1/2  link 2
lit, not working
1/1/3
empty
1/1/4
empty
Feeds
Production: 7 phones, 4 PCs, 6 Wi-Fi points, 6 cameras, 13 machines, printer,
time clock
Alarm
FREEZER ALARM panel FRZ-01, jack A-25, port 25
Doors
Production entrance DC-02, port 26. Ingredient store DC-03, port 27
Swaps
Jack A-22 (proofer) is in port 30; port 22 is dead. Jacks A-07 and A-11 are
crossed: labeler 2 on port 11, checkweigher 2 on port 7
AP-09
Dock east Wi-Fi is on jack A-40 here, not closet B
Held
P6 port 41, P7 port 42, P8 port 43. CAM-08 goes on port 36
Panel
A-01 to A-29, A-31 to A-40 (39 jacks, Cat 6A), T-01 at 48
Battery
UPS2, APC SMT1000RM2U
CLOSET B
dock office 162
RSB-B-SW1
C9200L-24P-4X   SN FJC27280C7P
1
P
2
P
3
P
4
M
5
M
6
·
7
P
8
D
9
C
10
C
11
C
12
C
13
C
14
C
15
·
16
W
17
W
18
H
19
M
20
·
21
H
22
H
23
H
24
L
1/1/1  link 3
server rm, stand-in
1/1/2
for link 4
1/1/3
empty, stiff
1/1/4  link 6
to store
Feeds
Dock and shipping: 3 phones, 3 PCs, 2 Wi-Fi points, 6 cameras, 2 label
printers, floor scale. The outlet store hangs off this closet
Door
Dock man-door DC-04, jack B-08, port 8
Held
P1 port 21, P2 port 22, P3 port 23, P4 port 18. With these four in, this switch
has about 3 W of device power left: add nothing else that needs power
B-18
Old cable to dock east wall is 326 ft, too long. Do not use
Panel
B-01 to B-20 (Cat 6A), T-01 at 24. FBR-3 splice case is here
Battery
UPS3, APC SMT1000RM2U
OUTLET STORE
back office
RSB-OUT-SW1
WS-C2960X-24PS-L   SN FOC2013W0LT
1
O
2
O
3
O
4
N
5
P
6
P
7
O
8
W
9
C
10
C
11
D
12
·
13
H
14
·
15
·
16
·
17
·
18
·
19
·
20
·
21
·
22
·
23
·
24
·
25
link 6
Feeds
3 registers (register 4 is out for repair, port 4), 2
phones, 1 PC, printer, 1 Wi-Fi point, 2 cameras
Door
Outlet rear door DC-05, jack O-11, port 11
Held
P5 port 13
Panel
O-01 to O-12, Cat 5e from 2016
Battery
UPS4, APC BE650G1
Note
If closet B is off, the store is cut off
1
F-01, strands 1-2
10G, working
2
F-01, strands 3-4
lit, not working yet
3
FBR-2, strands 3-4
old orange,
stand-in, 10G
4
F-02, new 12
not in yet,
stuck at wall
X
2-hour freezer wall
5
T-01, Cat 6A copper, 262 ft, 1G.   A port 48 to B port 24
Meant as a standby. Today it carries the six closet A cameras.
6
FBR-3, strands 1-2
single-mode, 1G
buried conduit
between buildings
If a closet goes dark
Closet
Freezer alarm
Electronic doors that go offline
Server room
Cannot call out
All five: nothing reaches the internet, and
DC-01 front door loses power
Closet A
Cannot call out
DC-02 production entrance, DC-03 ingredient
store
Closet B
Not affected
DC-04 dock man-door, DC-05 outlet rear door
Outlet store
Not affected
DC-05 outlet rear door
Port squares
(odd numbers on top, as on the switch)
n
P
Phone / PC
n
W
Wi-Fi access point
n
C
Camera
n
D
Door / freezer alarm
n
M
Bakery machine, scale, labeler
n
O
Printer, clock, register
n
S
Server room gear
n
L
Link to another closet / firewall
n
H
Held for fall camera
n
N
No device yet, port ready
n
·
Spare
n
X
Do not use
Links
No.
Cable
From
To
Type and length
Speed now
State
1
F-01, str. 1-2
Server rm 1/1/1
Closet A 1/1/1
New 12-strand OM4, 180 ft
10G
Working
2
F-01, str. 3-4
Server rm 1/1/2
Closet A 1/1/2
Same cable
none (plan 10G)
One setting missing in closet A
3
FBR-2, str. 3-4
Server rm 1/1/3
Closet B 1/1/1
1999 orange 62.5, 276 ft
10G, errors
Stand-in until F-02 is done
4
F-02
Server rm
Closet B
New 12-strand OM4
none (plan 20G)
Not installed
5
T-01
Closet A port 48
Closet B port 24
Cat 6A copper, 262 ft
1G
Working
6
FBR-3, str. 1-2
Closet B 1/1/4
Store port 25
Single-mode, length not measured
1G
Working
Notes
1. Runs follow the tray around the freezer. See N-101 for jack locations.
2. Anything put through the freezer wall must be sealed with rated firestop the
same day. The F-02 sleeve was opened 15 May; see handover note, item 2.
3. Panel number = port number except in closet A ports 7, 11 and 30.
4. Strand numbers for links 1, 2 and 6 are assumed; check at the panel.
5. Battery units in closets A, B and the store are carried over from the 2023 book
and were not checked in May.
6. Every port is listed in the record book, Rev D, tab Switch Ports.

--- page 2 of 2 ---
POGUE'S RUN TELEPHONE & DATA, INC.
1127 E. Washington Street, Indianapolis, IN 46202
RURAL STREET BAKING COMPANY
2340 N. Rural Street, Indianapolis, IN 46218
NETWORK, LOGICAL
Dwg N-202
Rev 1  AS BUILT
Job 26-0417    27 May 2026
As found 17 May 2026    Not to scale
Drawn ____________   Checked ____________
N-202  The networks, the addresses and how traffic gets around
INTERNET
Circle City Fiber
Block 203.0.113.40/29
Their side: 203.0.113.41
No backup line: DSL
disconnected 2024
FIREWALL  RSB-FW01
Outside  203.0.113.42
Inside    10.24.254.1 /30
Decides what reaches the internet
(table at right). Hides inside
addresses behind the outside one
CORE SWITCH  RSB-MDF-SW1
To firewall: 10.24.254.2 /30, port 47
Is the gateway (.1) on all seven networks; passes traffic between them
Hands out addresses (DHCP) on 10, 20, 30 and 40
DNS given out: SRV01 10.24.10.10, then 9.9.9.9. Guest: 1.1.1.1, 9.9.9.9
Who can reach what
Network
Internet
Inside the building
10 Office, 20 Voice, 99
Management
Yes, all
Each other and every network below. No filter between inside
networks
30 Production
No
Yes, as above
40 Guest
Web and name lookup only
No. Blocked from all 10.24 addresses
50 Doors and alarm
Secure web, name lookup and time only
Yes, as above
60 Cameras
No
Yes, as above
Seven networks (VLANs), the same in every closet
Network
Addresses
Server room   RSB-MDF-SW1
Closet A   RSB-A-SW1
Closet B   RSB-B-SW1
Outlet store   RSB-OUT-SW1
10 OFFICE
10.24.10.0/24
gateway .1
DHCP .100-.254
SRV01 .10, 15 PCs (DHCP)
PRN-01 .21, PRN-02 .22
Time clock TC-01 .31
4 PCs (DHCP)
PRN-03 .23
Time clock TC-02 .32
3 PCs (DHCP)
Registers POS-1 to 4: .41-.44
PRN-04 .24, 1 PC (DHCP)
20 VOICE
10.24.20.0/24
gateway .1
DHCP .100-.254
PBX01 .10
17 phones (DHCP)
7 phones (DHCP)
3 phones (DHCP)
2 phones (DHCP)
30 PRODUCTION
10.24.30.0/24
gateway .1
DHCP .100-.254
Wi-Fi only
Scales .11-.14, labelers .21-.23
Machine panels .31-.35
Oven gateway .40
Floor scale .15
Label printers .24, .25
Wi-Fi only
40 GUEST
10.24.40.0/24
gateway .1
DHCP .21-.254
Wi-Fi only
Wi-Fi only
Wi-Fi only
Wi-Fi only
50 DOORS_ALARM
10.24.50.0/24
gateway .1
fixed addresses only
Front door DC-01 .11
Production entrance DC-02 .12
Ingredient store DC-03 .13
FREEZER ALARM FRZ-01 .21
Dock man-door DC-04 .14
Outlet rear door DC-05 .15
60 CAMERAS
10.24.60.0/24
gateway .1
fixed addresses only
Recorder NVR01 .10
CAM-01, 02: .101, .102
CAM-03 to 07, 09: .103-.107, .109
CAM-08 .108 (held, not here yet)
Fall: P6 .123, P7 .124, P8 .125
CAM-10 to 15: .110-.115
Fall: P1 .118, P2 .119,
P3 .120, P4 .121
CAM-16, 17: .116, .117
Fall: P5 .122
99 MGMT
10.24.99.0/24
gateway .1
fixed addresses only
Switch .1, iDRAC .20
UPS-MDF .21
AP-01, 02: .31, .32
Switch .12
AP-03 to 07: .33-.37
AP-09 .39
Switch .13
AP-08 .38
AP-10 .40
Switch .14
AP-11 .41
Wi-Fi names
RSB-Office
puts you on 10
RSB-Floor
puts you on 30
RSB-Guest
puts you on 40
All 11 Wi-Fi points carry all three names.
Their own addresses are on 99. 8
handhelds use RSB-Floor and get DHCP
addresses.
Between switches
Every link carries networks 10, 20, 30,
40, 50, 60 and 99.
999 is for parked ports only: no address,
goes nowhere.
Fixed or handed out
PCs, phones, handhelds and guests get
an address automatically. Everything
else has the fixed one shown. "Fall"
addresses are held, not in use.
Everyday path: all networks except cameras
Closets A and B go straight to the server room. The store goes through closet B. The copper tie waits; it takes
over by itself if a fiber is lost.
Server room
core, to internet
Closet A
RSB-A-SW1
Closet B
RSB-B-SW1
Store
RSB-OUT-SW1
F-01, 10G
FBR-2, 10G
T-01: standby
FBR-3, 1G
Camera path today (60): not as planned
Closet A's pictures go down the copper tie and through closet B, because the store switch is the traffic
director (spanning-tree root) for this network. The plan was the server room. Pictures arrive, by the long way.
Server room
recorder NVR01
Closet A
6 cameras
Closet B
6 cameras
Store
2 cameras
F-01: blocked
FBR-2, 10G
T-01, 1G: in use
FBR-3, 1G
If something is lost
Lost
What happens
F-01
Closet A moves to the copper tie by itself
FBR-2
Closet B and the store move to the tie by
themselves
FBR-3
The store is cut off; there is no second way
Internet or firewall
Desk phones cannot call out; freezer alarm cannot
call out; doors lose their online service
Server room switch
Everything between closets and to the internet
stops
```

## RSB\_Handover\_Note\_2026-05-27.docx

[Open the file](output/RSB_Handover_Note_2026-05-27.docx) · Word document, 44 KB

For Christina Zhou, Rural Street Baking Company. May 27, 2026. Written from the job folder; the last switch readings in it are from Sunday, May 17. It goes with the record book (Rev D) and drawings N-201 and N-202. Due dates are our proposals; Lawrence Parker is to confirm them.

#### Where things stand

The changeover worked. By Sunday morning, May 17, all 29 phones, all 11 Wi-Fi points, all five door readers and 16 of the 17 cameras were up. The freezer alarm made its test call and a register test sale went through. The biggest gap against the plan you signed is the new fiber to closet B, which is not in. Two things need doing **before the power goes off on May 30**:

1.  **Closet B's settings are not saved.** The last save was at 9:18 on Saturday night. The outlet store connection, the dock cameras' new network and the backup cable were all set up after that, and the last reading, just after midnight, still shows them unsaved. If closet B loses power like this, expect the store to come back with no registers, phones, cameras or rear door reader, and the six closet B cameras to drop off the recorder. Saving takes minutes for someone with the switch login.

2.  **There is an open hole in the freezer's fire wall.** On May 15 we took the fire seal out of the cable sleeve to pull the new fiber. The fiber stuck about 8 feet in, and nothing in the folder says the seal went back. That wall is rated for two hours. It needs resealing with rated firestop now, not when the fiber is finished.

#### How we ended up, compared with the plan

The new switches, phones, access points, doors, address plan and the store's move to closet B are in as planned. These are the differences.

| **The plan**                                                                 | **What is there now**                                                                         | **Does it matter?**                                                                                                   |
|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| New fiber to closet B, two links                                             | Not in. Closet B and the store run on one pair of the 1999 orange fiber.                      | **Yes.** It is 276 ft of a type good for about 108 ft at this speed, and both ends are counting damaged data. Item 5. |
| Two fiber links to closet A                                                  | One is working. The other is lit but missing a setting.                                       | Not day to day. Half the planned speed and no spare. Item 6.                                                          |
| Copper cable between closets A and B sits idle as a backup                   | It carries closet A's six camera pictures, by way of closet B.                                | Pictures arrive. Fix it before adding cameras. Item 6.                                                                |
| All new copper tested to Category 6A and registered for the 25-year warranty | 54 of 60 cables qualify. Five were passed on the wrong test setting and one was never tested. | Not day to day, but the warranty waits. Item 7.                                                                       |
| 17 cameras                                                                   | 16\. CAM-08 (sanitation room door) arrived cracked.                                           | One blind spot until June. Item 9.                                                                                    |
| Dock east Wi-Fi from closet B                                                | Kept dropping out, so it was moved to closet A.                                               | No. Its old cable is 326 ft; the limit is 295. Do not move it back.                                                   |
| Proofer panel on port 22, closet A                                           | On port 30. Port 22 is dead and taped over.                                                   | No. Warranty claim. Item 8.                                                                                           |
| Accounts laser printer on jack M-18                                          | On the second jack, M-19. M-18 would not connect.                                             | No. M-18 needs testing. Item 7.                                                                                       |
| Labeler 2 and checkweigher 2, closet A                                       | Plugged into each other's ports.                                                              | No. Both work, and the book shows them as they are.                                                                   |
| Four registers                                                               | Three. Register 4 is out for repair.                                                          | Its port is ready. Item 11.                                                                                           |

#### What is still open

|     | **What**                                                                                                                                                                                                                                                                                    | **Who**                       | **By**                 |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|------------------------|
| 1   | **Save closet B's settings**, then read them back to prove it. The only login on the four switches is Ruben's, so Lawrence needs to line up who does it.                                                                                                                                    | Pogue's Run (Lawrence)        | **Thu May 28**         |
| 2   | **Reseal the freezer wall sleeve** with rated firestop and send Henry a photo.                                                                                                                                                                                                              | Pogue's Run                   | **Fri May 29**         |
| 3   | Have someone on call May 30, 4 am to 5 pm, and write the phone number on Henry's sheet. The folder has no number for us.                                                                                                                                                                    | Pogue's Run (Lawrence)        | **Fri May 29**         |
| 4   | Before the 30th: confirm that one press of the power button shuts the server down cleanly (Joe). Plan to be on hand from about 3 pm on the 30th (Joe). Ask the door company whether each door locks or unlocks without power, and check whether the freezer panel sounds by itself (Henry). | Joe Fields, Henry Green       | **Fri May 29**         |
| 5   | Finish the new fiber to closet B, test it, reseal the wall, move closet B and the store onto it. Evening job; the dock and store will be down briefly.                                                                                                                                      | Pogue's Run                   | June 12                |
| 6   | Same evening: add the missing setting on the second closet A link, make the server room the director for the camera network, set closet B's clock, correct seven out-of-date port labels, shut the two unused live ports (M-18 and B-18).                                                   | Pogue's Run                   | June 12                |
| 7   | Test A-40 for the first time. Retest A-31, A-32, A-33 and B-07 on the right setting. Find the fault on M-18. Then register the warranty. The sixth cable, B-18, is too long to qualify and gets retired.                                                                                    | Pogue's Run                   | June 19                |
| 8   | Open the warranty case for port 22. The closet A switch is serial **FJC27341A0K**. The receiving list has the two big switches' serials the wrong way round; the book is right.                                                                                                             | Pogue's Run                   | June 5                 |
| 9   | Hang CAM-08 when the replacement comes, due the week of June 1 (RMA 4471902). Add its new serial to the book.                                                                                                                                                                               | Pogue's Run; Joe for the book | June 12                |
| 10  | Send Kimberly the book, the drawings and this note. Her deadline is June 5.                                                                                                                                                                                                                 | Christina Zhou                | June 5                 |
| 11  | When register 4 is back, plug it into jack O-04.                                                                                                                                                                                                                                            | Emma, outlet store            | On return              |
| 12  | Change the equipment and Wi-Fi passwords and take the 2023 book out of the binder; it has passwords printed in it. Rev D has none.                                                                                                                                                          | Joe, with Pogue's Run         | June 12                |
| 13  | Wipe and remove the three old switches on the bottom shelf in 104.                                                                                                                                                                                                                          | Pogue's Run                   | June 12                |
| 14  | Decide on new batteries for closets A and B. The book dates them 2021, and the new switches and devices draw on them too. Do not count on the half hour.                                                                                                                                    | Henry, Christina              | June 30                |
| 15  | There is no backup internet: the old DSL line was cut off in 2024. Check the bill has stopped (Joe). Decide if you want a second line, since phones, freezer alarm calls and doors all use the one you have.                                                                                | Joe, Christina                | June 30                |
| 16  | Fall cameras: price the cable runs, confirm the recorder can take 25 cameras, and price a second power supply for closet B. Items 5 and 6 come first.                                                                                                                                       | Pogue's Run                   | July 31, for September |

#### What the folder could not settle

- Whether anyone saved closet B after the last reading. Treat it as unsaved until someone looks.

- Whether the battery boxes in closets A, B and the store are still the ones in the 2023 book. We carried them over, marked "not checked".

- Whether labeler 2 and checkweigher 2 are crossed at the cords or in the wiring behind the panel.

- Where the old recorder, old server room battery box and seven old Wi-Fi points went, and whether the old cables were pulled out.

#### Where the eight fall cameras go, and why

| **Spot** | **Where**               | **Connect to** | **Cable** | **Port held** | **Why there**                                                    |
|----------|-------------------------|----------------|-----------|---------------|------------------------------------------------------------------|
| P1       | Outside, over door 1    | Closet B       | 128 ft    | 21            | Only closet within 295 ft                                        |
| P2       | Outside, over door 4    | Closet B       | 96 ft     | 22            | Only closet within 295 ft                                        |
| P3       | Outside, over door 7    | Closet B       | 142 ft    | 23            | Only closet within 295 ft (A is 318)                             |
| P4       | Light pole, yard gate   | Closet B       | 210 ft    | 18            | Only closet within 295 ft (store is 308)                         |
| P5       | Outlet store, back wall | Outlet store   | 62 ft     | 13            | Closet B reaches at 288, but needs the conduit and power B lacks |
| P6       | Dock, east wall inside  | Closet A       | 244 ft    | 41            | Closet B is 326: too far. Needs a new cable                      |
| P7       | Freezer corridor        | Closet A       | 187 ft    | 42            | Closet B reaches at 290, but has no power left                   |
| P8       | Flour silo, north wall  | Closet A       | 156 ft    | 43            | Only closet within 295 ft                                        |

**Two limits decide it.** Fixed network cable can run 295 feet. And the camera gets its power down that cable, so the closet's switch must have enough to spare. Each new camera is the dock door model, which is given 30 watts.

**Closet B is the tight one.** It has 122.8 watts free (92.8 at the last reading, plus the 30 that the dock east Wi-Fi point gave back when it moved to closet A) and four cameras take 120. P1 to P4 fit, with about 3 watts left. Nothing else that draws power from the network can go there unless a second power supply is added. Moving that Wi-Fi point back would break this.

**P6 is not the easy one after all.** Of the two jacks on that wall, A-40 is now in use by the Wi-Fi point. The empty one, B-18, is the 326-foot cable the Wi-Fi point kept dropping off. P6 gets a new cable from closet A. P4 takes over B-18's place on the closet B panel, because closet B has only three empty positions and the other spares have good jacks on them.

The lengths are Henry's. Names CAM-18 to CAM-25 and their addresses are held in the book too. P1 to P5 and P8 are outdoors, so price outdoor-rated cable, with surge protection for the light pole. Any cable through a freezer wall gets fire-sealed the same day.

#### Kimberly's question: the freezer alarm and the doors

**The freezer alarm depends on closet A.** To call anyone, it also needs the server room and the internet line. Each door depends on the closet below, and on the server room for its online service.

| **If this goes down**                 | **Freezer alarm**   | **Doors that go offline**                                                                                     |
|---------------------------------------|---------------------|---------------------------------------------------------------------------------------------------------------|
| Closet A (mezzanine 131)              | **Cannot call out** | Production entrance, ingredient store door                                                                    |
| Closet B (dock office 162)            | Not affected        | Dock man-door, and the outlet rear door, because the store connects through closet B                          |
| Outlet store back office              | Not affected        | Outlet rear door                                                                                              |
| Server room 104, or the internet line | **Cannot call out** | All five lose their online service. If the server room itself is dark, the front door reader also loses power |

A single cut fiber should not take closet A or B down, because the copper cable between them takes over; that has not been tried under load. The door readers get their power from the closet switches. The folder does not say whether a door locks or unlocks when its reader goes dead, or whether the freezer panel sounds in the building by itself. Henry should get both answers for Kimberly (item 4). **On May 30 the freezer alarm will not call anyone from soon after 5 am until closet A is back and tested, so freezers need checking by hand.**

Kimberly's equipment list, with models and serials, is the Equipment tab of the record book. The current network drawings are N-201 and N-202.

#### Henry: shutdown and restart, Saturday, May 30

[TABLE]

| **OFF** | **Start 5:00. Be done by 5:45.**                                                                                                                                      | **Go on when**                                                                  |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| ☐ 1     | **Freezers and doors.** Write down every freezer and cooler temperature. Keep your keys on you.                                                                       | Written down. Check by hand until step 9.                                       |
| ☐ 2     | **Server room: server, recorder, phone system.** Press each power button once and let go. Do not hold it. Desk phones are dead from here, for 911 too: use your cell. | Their lights go out, up to 10 minutes. If one has no button or stays on, go on. |
| ☐ 3     | **Outlet store.** Registers off, then the battery box off.                                                                                                            | Switch is dark.                                                                 |
| ☐ 4     | **Closet B.** Battery box off.                                                                                                                                        | Switch is dark.                                                                 |
| ☐ 5     | **Closet A.** Battery box off. The freezer alarm cannot call anyone now.                                                                                              | Switch is dark.                                                                 |
| ☐ 6     | **Server room, last.** If the server is still running, call first. Then battery box off.                                                                              | Switch, firewall and internet box are dark.                                     |

The switches have no on/off button; the battery box is the switch-off. If a light stays on, that plug is in the wall: pull it, and put it back when you turn that room on.

| **ON** | **Wait until power has been steady 10 minutes. Allow an hour.**                                                      | **It is happy when**                                                                                                                         |
|--------|----------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| ☐ 7    | **Server room first.** Battery box on. Internet box, firewall and switch start by themselves. Wait 10 minutes.       | Battery box is not beeping. Switch SYST light is steady green.                                                                               |
| ☐ 8    | **Phone system, recorder, server.** Press the power button on any that is still dark.                                | Reception phone has a dial tone and can ring your cell.                                                                                      |
| ☐ 9    | **Closet A.** Battery box on. Wait 10 minutes. Make the freezer alarm test call, the one you watched on May 17.      | SYST green. Production break room phone has a dial tone. **Alarm call comes through.** Badge opens production entrance and ingredient store. |
| ☐ 10   | **Closet B.** Battery box on. Wait 10 minutes.                                                                       | SYST green. Dock office phone has a dial tone. Badge opens dock man-door.                                                                    |
| ☐ 11   | **Outlet store.** Battery box on. Wait 10 minutes. Registers on.                                                     | SYST green. Counter phone has a dial tone. Badge opens rear door. Ask Emma for a test sale.                                                  |
| ☐ 12   | **Last look.** Write down freezer temperatures again. Ask Joe to look at the recorder and open a file on the server. | Recorder shows 16 cameras (17 if CAM-08 is up). File opens.                                                                                  |

[TABLE]

## RSB\_Network\_Records\_RevD\_2026-05.xlsx

[Open the file](output/RSB_Network_Records_RevD_2026-05.xlsx) · Excel workbook, 56 KB

**Sheet: Cover**

| Rural Street Baking Company |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Network record book, Rev D |   |   |   |   |   |   |   |   |
| 2340 N. Rural Street, Indianapolis, IN 46218 |   |   |   |   |   |   |   |   |
| Job 26-0417. Shows the building as found on 17 May 2026, the last switch readings in the job folder. |   |   |   |   |   |   |   |   |
| Rev | Date | By |   | What changed |   |   |   |   |
| A | 4 Mar 2019 | Pogue's Run (R. Murphy) |   | First issue |   |   |   |   |
| B | 11 Nov 2021 | Pogue's Run (R. Murphy) |   | Zone APs added, DSL backup noted |   |   |   |   |
| C | 22 Aug 2023 | Pogue's Run (R. Murphy) / J. Fields |   | Firewall replaced, outlet cameras added |   |   |   |   |
| D | 27 May 2026 | Pogue's Run |   | May 2026 cutover as built: three new switches, new cabling, phones, APs, cameras, doors and address plan. Eight fall camera ports held. Logins and Wi-Fi passwords taken out. MAC address and status columns added. |   |   |   |   |
| Tabs |   |   |   |   |   |   |   |   |
| Equipment | Everything with a power cord that the network needs, with model and serial. Removed gear is at the bottom |   |   |   |   |   |   |   |
| VLANs &amp; IPs | Networks and fixed addresses |   |   |   |   |   |   |   |
| Switch Ports | One line per switch port, used or not |   |   |   |   |   |   |   |
| Copper | Every station cable: in use, planned and retired, with old numbers |   |   |   |   |   |   |   |
| Fiber | Every strand pair between closets |   |   |   |   |   |   |   |
| Carrier | Internet and phone service |   |   |   |   |   |   |   |
| Ports at a glance |   |   |   |   |   |   |   |   |
| Switch | Ports | Where | In use | Waiting or not working yet | Held for fall cameras | Spare, jack ready | Spare, no jack, or empty | Do not use |
| RSB-MDF-SW1 | 52 | Server room 104 | 33 | 2 | 0 | 2 | 14 | 1 |
| RSB-A-SW1 | 52 | Closet A, 131 | 40 | 2 | 3 | 0 | 6 | 1 |
| RSB-B-SW1 | 28 | Closet B, 162 | 19 | 1 | 4 | 3 | 1 | 0 |
| RSB-OUT-SW1 | 28 | Outlet store | 11 | 1 | 1 | 1 | 14 | 0 |
| Total | 160 |   | 103 | 6 | 8 | 6 | 35 | 2 |
| Power the switches feed to phones, APs, doors and cameras (watts) |   |   |   |   |   |   |   |   |
| Switch | Available | Note | In use 17 May | Held for CAM-08 | Held for fall cameras | Left over |   |   |
| RSB-MDF-SW1 | 740 |   | 225.2 | 0 | 0 | 514.8 |   |   |
| RSB-A-SW1 | 740 | AP-09 counted here | 352.2 | 15.4 | 90 | 282.4 |   |   |
| RSB-B-SW1 | 370 | Full once P1-P4 are in | 247.2 | 0 | 120 | 2.8 |   |   |
| RSB-OUT-SW1 | 370 |   | 90.2 | 0 | 30 | 249.8 |   |   |
| Fall cameras are figured at 30 W each, which is what the four dock door cameras of the same model are given now. |   |   |   |   |   |   |   |   |
| Binder copy lives in the server room. Joe Fields (office) keeps the master. |   |   |   |   |   |   |   |   |

**Sheet: Equipment**

| Equipment |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rev D   27 May 2026   as found 17 May 2026.  Logins are not kept in this book. DHCP addresses can change |   |   |   |   |   |   |   |   |   |   |
| Name | Type | Model | Serial | Location | IP address | Switch and port | Installed | Status | MAC address | Notes |
| RSB-FW01 | Firewall | FortiGate 60F | FGT60FTK23014482 | Server room 104 | 10.24.254.1 (inside)<br>203.0.113.42 (outside) | MDF 47 | 2023 | In service | E0:23:FF:70:1B:42 | FortiOS 7.2.8 |
| ONT | Internet handoff | Provider owned | not recorded | Server room 104, east wall |   |   |   | In service |   | Circle City Fiber box. Firewall wan1 plugs into it |
| RSB-MDF-SW1 | Switch | C9200L-48P-4X | FJC27341A2M | Server room 104 | 10.24.99.1 |   | May 2026 | In service | 6C:5E:3B:22:8A:00 | Core switch: routing between networks, DHCP. One 1000 W supply (SN ART2719F1SV). Receiving list had this serial against closet A; the switch itself says otherwise |
| RSB-A-SW1 | Switch | C9200L-48P-4X | FJC27341A0K | Closet A, 131 | 10.24.99.12 |   | May 2026 | In service | 70:35:09:56:1C:00 | One 1000 W supply (SN ART2719F1TA). Port 22 dead, warranty case to be opened on this serial. Receiving list had this serial against the server room |
| RSB-B-SW1 | Switch | C9200L-24P-4X | FJC27280C7P | Closet B, 162 | 10.24.99.13 |   | May 2026 | In service | 4C:71:0D:1A:2E:00 | One 600 W supply (SN ART2722F0M8). On 17 May its last changes were NOT SAVED; see handover note, item 1 |
| RSB-OUT-SW1 | Switch | WS-C2960X-24PS-L | FOC2013W0LT | Outlet store back office | 10.24.99.14 |   | 2016 | In service | 00:F2:8B:41:7A:00 | Was RSB-SW4. Built-in power supply |
| UPS-MDF | UPS | APC SMT1500RM2UC + AP9640 | CKB6BK8EYS | Server room 104 | 10.24.99.21 | MDF 41 | May 2026 | In service | 00:C0:B7:A8:8B:39 | New unit, replaced UPS1 |
| UPS2 | UPS | APC SMT1000RM2U | AS1219220871 | Closet A, 131 |   |   | 2012 | Not checked |   | Batteries 2021. Carried over from Rev C; nobody recorded checking it in May |
| UPS3 | UPS | APC SMT1000RM2U | AS1219220874 | Closet B, 162 |   |   | 2012 | Not checked |   | Batteries 2021. Carried over from Rev C; nobody recorded checking it in May |
| UPS4 | UPS | APC BE650G1 | 4B1611P20931 | Outlet store back office |   |   | 2016 | Not checked |   | Battery age not recorded. Carried over from Rev C; nobody recorded checking it in May |
| SRV01 | Server | Dell PowerEdge T350 | 9YS532EL3E | Server room 104 | 10.24.10.10 | MDF 37 | 2022 | In service | D0:94:66:8B:47:14 | Route accounting and files; also the name server (DNS) for the building |
| SRV01-iDRAC | Server | Dell iDRAC9 | NH495XRUR2 | Server room 104 | 10.24.99.20 | MDF 38 | before 2026 | In service | D0:94:66:F3:02:02 | Management card inside SRV01 |
| PBX01 | Phone system | Yeastar P560 | 74JKBY82AP | Server room 104 | 10.24.20.10 | MDF 40 | 2021 | In service | 00:15:65:5A:C9:24 |   |
| NVR01 | Video recorder | AXIS S1264 Rack recorder | T7RF6MFWGS | Server room 104 | 10.24.60.10 | MDF 39 | May 2026 | In service | B8:A4:4F:BA:0D:54 | 16 of 16 cameras seen on 17 May. Replaced the Lorex DVR |
| AP-01 | Wireless AP | Aruba AP-505 (R2H28A) | L8BMJLFN3R | Office north | 10.24.99.31 | MDF 25 | May 2026 | In service | 20:4C:03:3B:C2:85 |   |
| AP-02 | Wireless AP | Aruba AP-505 (R2H28A) | 5K4ABMXE71 | Office south / training | 10.24.99.32 | MDF 26 | May 2026 | In service | 20:4C:03:FC:04:C7 |   |
| AP-03 | Wireless AP | Aruba AP-505 (R2H28A) | 9PXSW3BRL1 | Mixing | 10.24.99.33 | A 17 | May 2026 | In service | 20:4C:03:D8:E2:F7 |   |
| AP-04 | Wireless AP | Aruba AP-505 (R2H28A) | JGHF0HB40G | Oven line west | 10.24.99.34 | A 18 | May 2026 | In service | 20:4C:03:76:AE:FF |   |
| AP-05 | Wireless AP | Aruba AP-505 (R2H28A) | XX0RD0DR9R | Oven line east | 10.24.99.35 | A 19 | May 2026 | In service | 20:4C:03:0E:1B:CD |   |
| AP-06 | Wireless AP | Aruba AP-505 (R2H28A) | 20A5VRU2U6 | Packaging | 10.24.99.36 | A 20 | May 2026 | In service | 20:4C:03:80:75:81 |   |
| AP-07 | Wireless AP | Aruba AP-505 (R2H28A) | 3B5AKF8XMH | Ingredient store | 10.24.99.37 | A 21 | May 2026 | In service | 20:4C:03:8E:71:FA |   |
| AP-08 | Wireless AP | Aruba AP-505 (R2H28A) | 38U8K9T0TV | Dock west | 10.24.99.38 | B 16 | May 2026 | In service | 20:4C:03:5D:AA:29 |   |
| AP-09 | Wireless AP | Aruba AP-505 (R2H28A) | MEVT6GA68C | Dock east | 10.24.99.39 | A 40 | May 2026 | In service | 20:4C:03:86:BB:B5 | On jack A-40, closet A. Moved from B-18 on 17 May |
| AP-10 | Wireless AP | Aruba AP-505 (R2H28A) | X19TMG4ENK | Freezer corridor | 10.24.99.40 | B 17 | May 2026 | In service | 20:4C:03:66:29:AD |   |
| AP-11 | Wireless AP | Aruba AP-505 (R2H28A) | V4838KLA25 | Outlet store | 10.24.99.41 | Store 8 | May 2026 | In service | 20:4C:03:0F:74:0F |   |
| FRZ-01 | Freezer alarm panel | Sensaphone Sentinel Pro | 0AWXZY1BGS | Freezer / cooler alarm panel | 10.24.50.21 | A 25 | before 2026 | In service | 00:40:9D:47:37:B4 | Test call went through 17 May. Own power cord; not fed by the switch |
| DC-01 | Door controller | Brivo ACS100 | 2XMAV2B2XP | Front door | 10.24.50.11 | MDF 33 | May 2026 | In service | 00:0E:9F:BE:78:85 | Powered by the switch port |
| DC-02 | Door controller | Brivo ACS100 | K174UCDHZ5 | Production entrance | 10.24.50.12 | A 26 | May 2026 | In service | 00:0E:9F:FD:EB:0E | Powered by the switch port |
| DC-03 | Door controller | Brivo ACS100 | G7BKTJLC5Z | Ingredient store door | 10.24.50.13 | A 27 | May 2026 | In service | 00:0E:9F:0D:1E:12 | Powered by the switch port |
| DC-04 | Door controller | Brivo ACS100 | AZBVEHRHXU | Dock man-door | 10.24.50.14 | B 8 | May 2026 | In service | 00:0E:9F:B6:88:F5 | Powered by the switch port |
| DC-05 | Door controller | Brivo ACS100 | DBXXMHYNC9 | Outlet rear door | 10.24.50.15 | Store 11 | May 2026 | In service | 00:0E:9F:E9:81:74 | Powered by the switch port |
| CAM-01 | Camera | AXIS P3245-LV | CFHZF2HC9H | Reception lobby | 10.24.60.101 | MDF 29 | May 2026 | In service | B8:A4:4F:B9:3E:25 |   |
| CAM-02 | Camera | AXIS P3245-LV | JRUPMEST9T | Staff entrance | 10.24.60.102 | MDF 30 | May 2026 | In service | B8:A4:4F:91:5A:9F |   |
| CAM-03 | Camera | AXIS P3245-LV | 13T95TYJH9 | Mixing floor | 10.24.60.103 | A 31 | May 2026 | In service | B8:A4:4F:4B:BC:3E |   |
| CAM-04 | Camera | AXIS P3245-LV | ES2C6X8T53 | Oven line | 10.24.60.104 | A 32 | May 2026 | In service | B8:A4:4F:7F:22:D8 |   |
| CAM-05 | Camera | AXIS P3245-LV | 115BS9J081 | Packaging line | 10.24.60.105 | A 33 | May 2026 | In service | B8:A4:4F:67:54:70 |   |
| CAM-06 | Camera | AXIS P3245-LV | 7E7PFPGM68 | Ingredient store door | 10.24.60.106 | A 34 | May 2026 | In service | B8:A4:4F:8B:95:2D |   |
| CAM-07 | Camera | AXIS P3245-LV | D70UDCHNWN | Cooling tunnel | 10.24.60.107 | A 35 | May 2026 | In service | B8:A4:4F:9B:A0:E8 |   |
| CAM-08 | Camera | AXIS P3245-LV | 4WTN803CMV | Sanitation room door | 10.24.60.108 (held) | A 36 | May 2026 | Returned (RMA) | B8:A4:4F:B3:77:6C | Cracked in box, RMA 4471902. This is the returned unit; serial and MAC will change |
| CAM-09 | Camera | AXIS P3245-LV | 2GB49J4PMZ | Production corridor | 10.24.60.109 | A 37 | May 2026 | In service | B8:A4:4F:BB:B8:22 |   |
| CAM-10 | Camera | AXIS P3245-LV | 641VH6U2PH | Freezer door | 10.24.60.110 | B 9 | May 2026 | In service | B8:A4:4F:AD:5B:74 |   |
| CAM-11 | Camera | AXIS Q3538-LVE | NX1U1NA7PD | Dock doors 1-2 | 10.24.60.111 | B 10 | May 2026 | In service | B8:A4:4F:BE:DE:F8 |   |
| CAM-12 | Camera | AXIS Q3538-LVE | E5PM564L60 | Dock doors 3-4 | 10.24.60.112 | B 11 | May 2026 | In service | B8:A4:4F:75:3E:FD |   |
| CAM-13 | Camera | AXIS Q3538-LVE | H95VL8LTYC | Dock doors 5-6 | 10.24.60.113 | B 12 | May 2026 | In service | B8:A4:4F:91:25:29 |   |
| CAM-14 | Camera | AXIS Q3538-LVE | 3PGZ3SAXN1 | Dock doors 7-8 | 10.24.60.114 | B 13 | May 2026 | In service | B8:A4:4F:67:23:DC |   |
| CAM-15 | Camera | AXIS P3245-LV | HW8B6GR4BT | Shipping cage | 10.24.60.115 | B 14 | May 2026 | In service | B8:A4:4F:66:95:91 |   |
| CAM-16 | Camera | AXIS P3245-LV | RBYNFVHZ18 | Store registers | 10.24.60.116 | Store 9 | May 2026 | In service | B8:A4:4F:D4:EE:02 |   |
| CAM-17 | Camera | AXIS P3245-LV | STGM13UAT0 | Store entrance | 10.24.60.117 | Store 10 | May 2026 | In service | B8:A4:4F:FB:F2:CB |   |
| PH-101 | Phone | Yealink SIP-T43U | BX774L1V35 | Reception | DHCP 10.24.20.101 | MDF 1 | May 2026 | In service | 80:5E:C0:EF:C0:FD |   |
| PH-102 | Phone | Yealink SIP-T43U | YH5A8CG2ZJ | Office mgr | DHCP 10.24.20.102 | MDF 2 | May 2026 | In service | 80:5E:C0:DD:27:F3 |   |
| PH-103 | Phone | Yealink SIP-T43U | Z11BXM74MG | Accounts 1 | DHCP 10.24.20.103 | MDF 3 | May 2026 | In service | 80:5E:C0:D3:31:EE |   |
| PH-104 | Phone | Yealink SIP-T43U | UAVSCMD85K | Accounts 2 | DHCP 10.24.20.104 | MDF 4 | May 2026 | In service | 80:5E:C0:F3:57:03 |   |
| PH-105 | Phone | Yealink SIP-T43U | W8HSTPHRCS | Ops mgr (C. Zhou) | DHCP 10.24.20.105 | MDF 5 | May 2026 | In service | 80:5E:C0:75:00:77 |   |
| PH-106 | Phone | Yealink SIP-T43U | RA36T71HX9 | Sales 1 | DHCP 10.24.20.106 | MDF 6 | May 2026 | In service | 80:5E:C0:64:10:EC |   |
| PH-107 | Phone | Yealink SIP-T43U | 9GWCWVTKSB | Sales 2 | DHCP 10.24.20.107 | MDF 7 | May 2026 | In service | 80:5E:C0:E9:E8:FF |   |
| PH-108 | Phone | Yealink SIP-T43U | DLGNF1SBFK | Purchasing | DHCP 10.24.20.108 | MDF 8 | May 2026 | In service | 80:5E:C0:4E:71:1A |   |
| PH-109 | Phone | Yealink SIP-T43U | 3DVUK5KC8T | HR / payroll | DHCP 10.24.20.109 | MDF 9 | May 2026 | In service | 80:5E:C0:62:BC:12 |   |

… (89 more rows in the original file)

**Sheet: VLANs &amp; IPs**

| VLANs and fixed addresses |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev D   27 May 2026   as found 17 May 2026 |   |   |   |   |   |
| VLAN / address | Name | Subnet | Gateway | DHCP range | Notes |
| 10 | OFFICE | 10.24.10.0/24 | 10.24.10.1 | .100-.254 | PCs, server, printers, registers, time clocks. Wi-Fi name RSB-Office |
| 20 | VOICE | 10.24.20.0/24 | 10.24.20.1 | .100-.254 | Phones, phone system |
| 30 | PRODUCTION | 10.24.30.0/24 | 10.24.30.1 | .100-.254 | Scales, labelers, machine panels, handhelds. Wi-Fi name RSB-Floor. No internet |
| 40 | GUEST | 10.24.40.0/24 | 10.24.40.1 | .21-.254 | Guest Wi-Fi, name RSB-Guest. Web only; blocked from everything inside |
| 50 | DOORS\_ALARM | 10.24.50.0/24 | 10.24.50.1 | none, static | Door controllers, freezer alarm panel. Internet limited to secure web, name lookup and time |
| 60 | CAMERAS | 10.24.60.0/24 | 10.24.60.1 | none, static | Cameras, recorder. No internet. Traffic director (spanning-tree root) is the store switch today; plan was the server room switch |
| 99 | MGMT | 10.24.99.0/24 | 10.24.99.1 | none, static | Switches, APs, server management card, server room UPS |
| 999 | PARKED | none | none | none | Unused ports, shut off |
| link | Switch to firewall | 10.24.254.0/30 | 10.24.254.1 | none | Firewall .1, server room switch .2 (port 47) |
| internet | Circle City Fiber | 203.0.113.40/29 | 203.0.113.41 | none | Firewall .42 |
| Routing and DHCP are on RSB-MDF-SW1. DNS given out: 10.24.10.10 then 9.9.9.9 (guest: 1.1.1.1, 9.9.9.9). Wi-Fi passwords are not kept in this book. |   |   |   |   |   |
| Fixed addresses |   |   |   |   |   |
| VLAN / address | Name | Where | Switch and port | In use? | Notes |
| 10.24.10.10 | SRV01 | Server room 104 | MDF 37 | Yes |   |
| 10.24.10.21 | PRN-01 | Office copier alcove | MDF 17 | Yes |   |
| 10.24.10.22 | PRN-02 | Accounts check / laser printer | MDF 19 | Yes |   |
| 10.24.10.23 | PRN-03 | Production supervisor printer | A 29 | Yes |   |
| 10.24.10.24 | PRN-04 | Store back office printer | Store 7 | Yes |   |
| 10.24.10.31 | TC-01 | Office time clock | MDF 34 | Yes |   |
| 10.24.10.32 | TC-02 | Production time clock | A 28 | Yes |   |
| 10.24.10.41 | POS-1 | Register 1 | Store 1 | Yes |   |
| 10.24.10.42 | POS-2 | Register 2 | Store 2 | Yes |   |
| 10.24.10.43 | POS-3 | Register 3 | Store 3 | Yes |   |
| 10.24.10.44 | POS-4 | Register 4 | Store 4 | Held | Register out for repair |
| 10.24.20.10 | PBX01 | Server room 104 | MDF 40 | Yes |   |
| 10.24.30.11 | SCALE-01 | Batch scale, mixer 1 | A 12 | Yes |   |
| 10.24.30.12 | SCALE-02 | Batch scale, mixer 2 | A 13 | Yes |   |
| 10.24.30.13 | SCALE-03 | Checkweigher, line 1 | A 10 | Yes |   |
| 10.24.30.14 | SCALE-04 | Checkweigher, line 2 | A 7 | Yes |   |
| 10.24.30.15 | SCALE-05 | Dock floor scale | B 19 | Yes |   |
| 10.24.30.21 | LBL-01 | Labeler, line 1 | A 8 | Yes |   |
| 10.24.30.22 | LBL-02 | Labeler, line 2 | A 11 | Yes |   |
| 10.24.30.23 | LBL-03 | Case labeler | A 9 | Yes |   |
| 10.24.30.24 | LBL-04 | Pallet label printer | B 4 | Yes |   |
| 10.24.30.25 | LBL-05 | Shipping label printer | B 5 | Yes |   |
| 10.24.30.31 | HMI-01 | Mixer panel | A 14 | Yes |   |
| 10.24.30.32 | HMI-02 | Tunnel oven panel | A 15 | Yes |   |
| 10.24.30.33 | HMI-03 | Proofer panel | A 30 | Yes |   |
| 10.24.30.34 | HMI-04 | Slicer panel | A 23 | Yes |   |
| 10.24.30.35 | HMI-05 | Bagger panel | A 24 | Yes |   |
| 10.24.30.40 | OVN-GW | Oven burner gateway | A 16 | Yes |   |
| 10.24.50.11 | DC-01 | Front door | MDF 33 | Yes |   |
| 10.24.50.12 | DC-02 | Production entrance | A 26 | Yes |   |
| 10.24.50.13 | DC-03 | Ingredient store door | A 27 | Yes |   |
| 10.24.50.14 | DC-04 | Dock man-door | B 8 | Yes |   |
| 10.24.50.15 | DC-05 | Outlet rear door | Store 11 | Yes |   |
| 10.24.50.21 | FRZ-01 | Freezer / cooler alarm panel | A 25 | Yes |   |
| 10.24.60.10 | NVR01 | Server room 104 | MDF 39 | Yes |   |
| 10.24.60.101 | CAM-01 | Reception lobby | MDF 29 | Yes |   |
| 10.24.60.102 | CAM-02 | Staff entrance | MDF 30 | Yes |   |
| 10.24.60.103 | CAM-03 | Mixing floor | A 31 | Yes |   |
| 10.24.60.104 | CAM-04 | Oven line | A 32 | Yes |   |
| 10.24.60.105 | CAM-05 | Packaging line | A 33 | Yes |   |
| 10.24.60.106 | CAM-06 | Ingredient store door | A 34 | Yes |   |
| 10.24.60.107 | CAM-07 | Cooling tunnel | A 35 | Yes |   |
| 10.24.60.108 | CAM-08 | Sanitation room door | A 36 | Held | Waiting for replacement camera |
| 10.24.60.109 | CAM-09 | Production corridor | A 37 | Yes |   |

… (34 more rows in the original file)

**Sheet: Switch Ports**

| Switch ports |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev D   27 May 2026   as found 17 May 2026.  Yellow = held for a fall camera |   |   |   |   |   |   |   |   |
| Switch | Port | Cable no. | Location | What is on it | VLAN | Status | Power used (W) | Notes |
| RSB-MDF-SW1 | Gi1/0/1 | M-01 | Reception | PH-101 + PC-01 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/2 | M-02 | Office mgr | PH-102 + PC-02 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/3 | M-03 | Accounts 1 | PH-103 + PC-03 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/4 | M-04 | Accounts 2 | PH-104 + PC-04 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/5 | M-05 | Ops mgr (C. Zhou) | PH-105 + PC-05 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/6 | M-06 | Sales 1 | PH-106 + PC-06 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/7 | M-07 | Sales 2 | PH-107 + PC-07 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/8 | M-08 | Purchasing | PH-108 + PC-08 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/9 | M-09 | HR / payroll | PH-109 + PC-09 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/10 | M-10 | Owner office | PH-110 + PC-10 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/11 | M-11 | Route dispatch | PH-111 + PC-11 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/12 | M-12 | Customer service | PH-112 + PC-12 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/13 | M-13 | Product dev | PH-113 + PC-13 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/14 | M-14 | Training room | PH-114 + PC-14 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/15 | M-15 | Office break room | PH-115 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/16 | M-16 | Front vestibule | PH-116 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/17 | M-17 | Office copier alcove | PRN-01 | 10 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/18 | M-18 | Accounts check / laser printer |   | 10 | Do not use |   | Nothing would link on jack M-18 on 16 May; jack or cable suspected, not yet tested. Printer moved to M-19. Switch label still says PRN-02 and the port is still live on VLAN 10. |
| RSB-MDF-SW1 | Gi1/0/19 | M-19 | Accounts (second jack) | PRN-02 | 10 | In use |   | Accounts laser printer, moved here from M-18. Plan had this as a spare. Switch label still says SPARE. |
| RSB-MDF-SW1 | Gi1/0/20 | M-20 | Sales (second jack) |   | 999 | Spare, jack ready |   |   |
| RSB-MDF-SW1 | Gi1/0/21 | M-21 | Conference room | PH-117 + PC-15 | 10 / voice 20 | In use | 7 |   |
| RSB-MDF-SW1 | Gi1/0/22 | M-22 | Conference room floor box |   | 999 | Spare, jack ready |   |   |
| RSB-MDF-SW1 | Gi1/0/23 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/24 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/25 | M-25 | Office north | AP-01 | trunk, native 99 | In use | 30 |   |
| RSB-MDF-SW1 | Gi1/0/26 | M-26 | Office south / training | AP-02 | trunk, native 99 | In use | 30 |   |
| RSB-MDF-SW1 | Gi1/0/27 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/28 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/29 | M-29 | Reception lobby | CAM-01 | 60 | In use | 15.4 |   |
| RSB-MDF-SW1 | Gi1/0/30 | M-30 | Staff entrance | CAM-02 | 60 | In use | 15.4 |   |
| RSB-MDF-SW1 | Gi1/0/31 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/32 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/33 | M-33 | Front door | DC-01 | 50 | In use | 15.4 |   |
| RSB-MDF-SW1 | Gi1/0/34 | M-34 | Office time clock | TC-01 | 10 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/35 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/36 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/37 | cord | MDF rack | SRV01 | 10 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/38 | cord | MDF rack | SRV01-iDRAC | 99 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/39 | cord | MDF rack | NVR01 | 60 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/40 | cord | MDF rack | PBX01 | 20 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/41 | cord | MDF rack | UPS-MDF | 99 | In use |   |   |
| RSB-MDF-SW1 | Gi1/0/42 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/43 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/44 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/45 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/46 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Gi1/0/47 | cord | Server room | RSB-FW01 internal1 | routed | In use |   | Link to firewall, 10.24.254.2 this end. |
| RSB-MDF-SW1 | Gi1/0/48 |   |   |   | 999 | Spare, no jack |   |   |
| RSB-MDF-SW1 | Te1/1/1 | F-01, pr 1-2 | to closet A | RSB-A-SW1 Te1/1/1 | trunk | In use |   | 10G. Carries all closet A traffic except cameras. Optic SFP-10G-SR, SN AVD27090K7. |
| RSB-MDF-SW1 | Te1/1/2 | F-01, pr 3-4 | to closet A | RSB-A-SW1 Te1/1/2 | trunk | Not working yet |   | Lit, but suspended: the closet A end is not in the two-fiber group. Planned 20G is running as 10G. Optic SFP-10G-SR, SN AVD27090KC. |
| RSB-MDF-SW1 | Te1/1/3 | FBR-2, pr 3-4 | to closet B | RSB-B-SW1 Te1/1/1 | trunk | In use |   | 10G on the 1999 orange fiber, stand-in for F-02. 4,796 CRC errors counted by 17 May. Optic SFP-10G-SR, SN AVD27090L1. |
| RSB-MDF-SW1 | Te1/1/4 | F-02 (not in yet) | to closet B | nothing connected | trunk | Waiting for fiber |   | Optic in place. Second half of the closet B link once F-02 is finished. Optic SFP-10G-SR, SN AVD27090L4. |
| RSB-A-SW1 | Gi1/0/1 | A-01 | Mixing wall | PH-118 | 10 / voice 20 | In use | 7 |   |
| RSB-A-SW1 | Gi1/0/2 | A-02 | Oven line wall | PH-119 | 10 / voice 20 | In use | 7 |   |
| RSB-A-SW1 | Gi1/0/3 | A-03 | Packaging wall | PH-120 | 10 / voice 20 | In use | 7 |   |
| RSB-A-SW1 | Gi1/0/4 | A-04 | QA lab | PH-121 + PC-16 | 10 / voice 20 | In use | 7 |   |
| RSB-A-SW1 | Gi1/0/5 | A-05 | Production supervisor | PH-122 + PC-17 | 10 / voice 20 | In use | 7 |   |

… (103 more rows in the original file)

**Sheet: Copper**

| Copper station cables |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev D   27 May 2026   as found 17 May 2026 |   |   |   |   |   |   |   |   |   |
| Cable no. | Old no. | Type | From | To | Switch port | Length (ft) | Installed | Status | Notes |
| M-01 | 37 | Cat 5e | Server room 104 | Reception | MDF 1 | 53 | 2004 | In use | Old label noted as worn in Rev C |
| M-02 | 25 | Cat 5e | Server room 104 | Office mgr | MDF 2 | 125 | 2004 | In use |   |
| M-03 | 4 | Cat 5e | Server room 104 | Accounts 1 | MDF 3 | 101 | 2004 | In use |   |
| M-04 | 17 | Cat 5e | Server room 104 | Accounts 2 | MDF 4 | 69 | 2004 | In use | Old label noted as worn in Rev C |
| M-05 | 13 | Cat 5e | Server room 104 | Ops mgr (C. Zhou) | MDF 5 | 154 | 2004 | In use |   |
| M-06 | 29 | Cat 5e | Server room 104 | Sales 1 | MDF 6 | 171 | 2004 | In use | Old label noted as worn in Rev C |
| M-07 | 16 | Cat 5e | Server room 104 | Sales 2 | MDF 7 | 103 | 2004 | In use |   |
| M-08 | 27 | Cat 5e | Server room 104 | Purchasing | MDF 8 | 141 | 2004 | In use |   |
| M-09 | 32 | Cat 5e | Server room 104 | HR / payroll | MDF 9 | 118 | 2004 | In use |   |
| M-10 | 31 | Cat 5e | Server room 104 | Owner office | MDF 10 | 71 | 2004 | In use |   |
| M-11 | 14 | Cat 5e | Server room 104 | Route dispatch | MDF 11 | 191 | 2004 | In use | Old label noted as worn in Rev C |
| M-12 | 30 | Cat 5e | Server room 104 | Customer service | MDF 12 | 89 | 2004 | In use |   |
| M-13 | 18 | Cat 5e | Server room 104 | Product dev | MDF 13 | 162 | 2004 | In use |   |
| M-14 | 33 | Cat 5e | Server room 104 | Training room | MDF 14 | 85 | 2004 | In use |   |
| M-15 | 26 | Cat 5e | Server room 104 | Office break room | MDF 15 | 172 | 2004 | In use |   |
| M-16 | 21 | Cat 5e | Server room 104 | Front vestibule | MDF 16 | 99 | 2004 | In use | Old label noted as worn in Rev C |
| M-17 | 12 | Cat 5e | Server room 104 | Office copier alcove | MDF 17 | 99 | 2004 | In use |   |
| M-18 | 11 | Cat 5e | Server room 104 | Accounts check / laser printer | MDF 18 | 149 | 2004 | Do not use | Would not link 16 May; test it. Printer moved to M-19 |
| M-19 | 20 | Cat 5e | Server room 104 | Accounts (second jack) | MDF 19 | 124 | 2004 | In use |   |
| M-20 | 8 | Cat 5e | Server room 104 | Sales (second jack) | MDF 20 | 98 | 2004 | Spare |   |
| M-21 | 36 | Cat 5e | Server room 104 | Conference room | MDF 21 | 149 | 2004 | In use |   |
| M-22 | 5 | Cat 5e | Server room 104 | Conference room floor box | MDF 22 | 81 | 2004 | Spare |   |
| M-25 | 35 | Cat 5e | Server room 104 | Office north | MDF 25 | 172 | 2004 | In use |   |
| M-26 | 22 | Cat 5e | Server room 104 | Office south / training | MDF 26 | 101 | 2004 | In use | Old label noted as worn in Rev C |
| M-29 | 9 | Cat 5e | Server room 104 | Reception lobby | MDF 29 | 150 | 2004 | In use |   |
| M-30 | 34 | Cat 5e | Server room 104 | Staff entrance | MDF 30 | 154 | 2004 | In use |   |
| M-33 | 6 | Cat 5e | Server room 104 | Front door | MDF 33 | 166 | 2004 | In use |   |
| M-34 | 1 | Cat 5e | Server room 104 | Office time clock | MDF 34 | 68 | 2004 | In use |   |
| A-01 |   | Cat 6A U/UTP | Closet A, 131 | Mixing wall | A 1 | 89 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-02 |   | Cat 6A U/UTP | Closet A, 131 | Oven line wall | A 2 | 69 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-03 |   | Cat 6A U/UTP | Closet A, 131 | Packaging wall | A 3 | 267 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-04 |   | Cat 6A U/UTP | Closet A, 131 | QA lab | A 4 | 127 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-05 |   | Cat 6A U/UTP | Closet A, 131 | Production supervisor | A 5 | 232 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-06 |   | Cat 6A U/UTP | Closet A, 131 | Maintenance shop | A 6 | 91 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-07 |   | Cat 6A U/UTP | Closet A, 131 | Labeler, line 2 | A 11 | 115 | May 2026 | In use | Cat 6A permanent link: pass. At the panel it goes to port 11, not 7 |
| A-08 |   | Cat 6A U/UTP | Closet A, 131 | Labeler, line 1 | A 8 | 150 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-09 |   | Cat 6A U/UTP | Closet A, 131 | Case labeler | A 9 | 201 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-10 |   | Cat 6A U/UTP | Closet A, 131 | Checkweigher, line 1 | A 10 | 191 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-11 |   | Cat 6A U/UTP | Closet A, 131 | Checkweigher, line 2 | A 7 | 233 | May 2026 | In use | Cat 6A permanent link: pass. At the panel it goes to port 7, not 11 |
| A-12 |   | Cat 6A U/UTP | Closet A, 131 | Batch scale, mixer 1 | A 12 | 72 | May 2026 | In use | Cat 6A permanent link: pass. First test failed 12 May, re-ended, passed at 72 ft |
| A-13 |   | Cat 6A U/UTP | Closet A, 131 | Batch scale, mixer 2 | A 13 | 238 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-14 |   | Cat 6A U/UTP | Closet A, 131 | Mixer panel | A 14 | 207 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-15 |   | Cat 6A U/UTP | Closet A, 131 | Tunnel oven panel | A 15 | 186 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-16 |   | Cat 6A U/UTP | Closet A, 131 | Oven burner gateway | A 16 | 186 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-17 |   | Cat 6A U/UTP | Closet A, 131 | Mixing | A 17 | 180 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-18 |   | Cat 6A U/UTP | Closet A, 131 | Oven line west | A 18 | 221 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-19 |   | Cat 6A U/UTP | Closet A, 131 | Oven line east | A 19 | 59 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-20 |   | Cat 6A U/UTP | Closet A, 131 | Packaging | A 20 | 243 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-21 |   | Cat 6A U/UTP | Closet A, 131 | Ingredient store | A 21 | 247 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-22 |   | Cat 6A U/UTP | Closet A, 131 | Proofer panel | A 30 | 238 | May 2026 | In use | Cat 6A permanent link: pass. Goes to port 30; port 22 is dead |
| A-23 |   | Cat 6A U/UTP | Closet A, 131 | Slicer panel | A 23 | 148 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-24 |   | Cat 6A U/UTP | Closet A, 131 | Bagger panel | A 24 | 100 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-25 |   | Cat 6A U/UTP | Closet A, 131 | Freezer / cooler alarm panel | A 25 | 266 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-26 |   | Cat 6A U/UTP | Closet A, 131 | Production entrance | A 26 | 174 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-27 |   | Cat 6A U/UTP | Closet A, 131 | Ingredient store door | A 27 | 128 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-28 |   | Cat 6A U/UTP | Closet A, 131 | Production time clock | A 28 | 151 | May 2026 | In use | Cat 6A permanent link: pass. |
| A-29 |   | Cat 6A U/UTP | Closet A, 131 | Production supervisor printer | A 29 | 246 | May 2026 | In use | Cat 6A permanent link: pass. |

… (90 more rows in the original file)

**Sheet: Fiber**

| Fiber between closets |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rev D   27 May 2026   as found 17 May 2026 |   |   |   |   |   |   |   |   |   |   |
| Cable | Strands | From | To | Type | Length (ft) | Connector | Installed | Status | In use for | Notes |
| F-01 | 1-2 | Server room 104 | Closet A, 131 | 50/125 multimode, OM4 | 180 | not recorded | May 2026 | In use | MDF Te1/1/1 to A Te1/1/1, 10G | Loss 0.70 / 0.44 dB, pass. Pair number assumed; check at the panel |
| F-01 | 3-4 | Server room 104 | Closet A, 131 | 50/125 multimode, OM4 | 180 | not recorded | May 2026 | Not working yet | MDF Te1/1/2 to A Te1/1/2 (lit, carrying nothing) | Loss 0.67 / 0.58 dB, pass. Pair number assumed; check at the panel |
| F-01 | 5-6 | Server room 104 | Closet A, 131 | 50/125 multimode, OM4 | 180 | not recorded | May 2026 | Spare |   | Loss 0.64 / 0.60 dB, pass. |
| F-01 | 7-8 | Server room 104 | Closet A, 131 | 50/125 multimode, OM4 | 180 | not recorded | May 2026 | Spare |   | Loss 0.38 / 0.60 dB, pass. |
| F-01 | 9-10 | Server room 104 | Closet A, 131 | 50/125 multimode, OM4 | 180 | not recorded | May 2026 | Spare |   | Loss 0.67 / 0.55 dB, pass. |
| F-01 | 11-12 | Server room 104 | Closet A, 131 | 50/125 multimode, OM4 | 180 | not recorded | May 2026 | Spare |   | Loss 0.64 / 0.50 dB, pass. |
| F-02 | 1-2 | Server room 104 | Closet B, 162 | 50/125 multimode, OM4 | unknown | not ended | not finished | Not in yet | for MDF Te1/1/3 to B Te1/1/1 | Stuck about 8 ft into the freezer wall sleeve 15 May. Coil is above the ceiling, server room side, tagged. Not tested |
| F-02 | 3-4 | Server room 104 | Closet B, 162 | 50/125 multimode, OM4 | unknown | not ended | not finished | Not in yet | for MDF Te1/1/4 to B Te1/1/2 |   |
| F-02 | 5-6 | Server room 104 | Closet B, 162 | 50/125 multimode, OM4 | unknown | not ended | not finished | Not in yet |   |   |
| F-02 | 7-8 | Server room 104 | Closet B, 162 | 50/125 multimode, OM4 | unknown | not ended | not finished | Not in yet |   |   |
| F-02 | 9-10 | Server room 104 | Closet B, 162 | 50/125 multimode, OM4 | unknown | not ended | not finished | Not in yet |   |   |
| F-02 | 11-12 | Server room 104 | Closet B, 162 | 50/125 multimode, OM4 | unknown | not ended | not finished | Not in yet |   |   |
| FBR-1 | 1-2 | Server room 104 | Closet A, 131 | 62.5/125 multimode, orange OFNR | 172 | ST | 1999 | Retired |   | Replaced by F-01 on 16 May |
| FBR-1 | 3-4 | Server room 104 | Closet A, 131 | 62.5/125 multimode, orange OFNR | 172 | ST | 1999 | Retired |   |   |
| FBR-1 | 5-6 | Server room 104 | Closet A, 131 | 62.5/125 multimode, orange OFNR | 172 | ST | 1999 | Retired |   |   |
| FBR-2 | 1-2 | Server room 104 | Closet B, 162 | 62.5/125 multimode, orange OFNR | 276 | ST | 1999 | Broken |   | Broken at the server room end, 2021 |
| FBR-2 | 3-4 | Server room 104 | Closet B, 162 | 62.5/125 multimode, orange OFNR | 276 | ST | 1999 | In use | MDF Te1/1/3 to B Te1/1/1, 10G | Stand-in for F-02. Loss 1.52 / 1.59 dB is fine, but this old type is only rated about 108 ft at 10G. Errors are being counted. ST-LC jumpers both ends |
| FBR-2 | 5-6 | Server room 104 | Closet B, 162 | 62.5/125 multimode, orange OFNR | 276 | ST | 1999 | Broken |   | Will not pass light, 16 May 2026. Rev C had it as dark |
| FBR-3 | 1-2 | Closet B, 162 (splice case) | Outlet store | 9/125 single-mode, yellow OSP | see note | LC | 2016 | In use | B Te1/1/4 to Store Gi1/0/25, 1G | Moved off the server room 16 May. Rev C gives 616 ft from server room to store; the two halves were not measured. Pair number carried over from Rev C |
| FBR-3 | 3-4 | Closet B, 162 (splice case) | Outlet store | 9/125 single-mode, yellow OSP | see note | LC | 2016 | Spare |   |   |
| FBR-3 | 5-6 | Closet B, 162 (splice case) | Outlet store | 9/125 single-mode, yellow OSP | see note | LC | 2016 | Spare |   |   |
| FBR-3 | 1-6 | Server room 104 | Closet B, 162 (splice case) | 9/125 single-mode, yellow OSP | see note | LC | 2016 | Spare |   | Left over now the store connects at closet B. Condition not checked. Could be a fallback route for the closet B link, with single-mode optics |

**Sheet: Carrier**

| Carrier services |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev D   27 May 2026   as found 17 May 2026 |   |   |   |   |   |
| Service | Provider | Circuit / account | Handoff | Details | Status |
| Internet | Circle City Fiber | 81.KGXX.204417 | 1 Gb copper from ONT, server room east wall | Static block 203.0.113.40/29, gateway .41, firewall .42 | In service |
| DSL backup | Heartland Tel | 317-555-0148 | was modem on server room shelf, firewall wan2 | Firewall label reads "DSL disconnected 2024"; wan2 is shut off. There is no backup internet. Joe to confirm the billing has stopped | Disconnected |
| Phone trunks | Circle City Fiber | SIP-2217-RSB | over internet | 12 call paths, main 317-555-0110 (details from Rev C) | In service |
