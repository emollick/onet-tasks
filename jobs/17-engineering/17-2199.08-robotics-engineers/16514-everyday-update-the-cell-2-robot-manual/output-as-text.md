# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-RB02-01\_Cell2\_robot\_manual\_RevD.docx

[Open the file](output/ENG-RB02-01_Cell2_robot_manual_RevD.docx) · Word document, 193 KB

Mockingbird Yearbooks, Dallas, Texas

Robot Application Manual

**Cell 2 Carton Pack, Bindery Line 2. Robot RB-02, FANUC M-10iD/12**

| **Document no.** | **Revision** | **Date**   | **Prepared by**      |
|------------------|--------------|------------|----------------------|
| ENG-RB02-01      | D            | 11/20/2026 | Robotics Engineering |

| **Approval**              | **Name**          | **Signature** | **Date** |
|---------------------------|-------------------|---------------|----------|
| Plant Engineering Manager | Randy Schultz     |               |          |
| Safety Coordinator        | Silvia Stallworth |               |          |

Revision history

| **Rev** | **Date**   | **Sections**                                                                                                                                        | **What changed**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | **Change log**   |
|---------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| A       | 07/15/2024 | All                                                                                                                                                 | First issue, after commissioning                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | to C2-006        |
| B       | 03/10/2025 | 2.4, 5.4, 5.5, 8.1                                                                                                                                  | Size 7 added. Layer limit alarm added. Pile spacing for size 9 corrected                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | C2-007 to C2-019 |
| C       | 02/20/2026 | 5.4, 5.6, 5.7, 6.3, 9.1                                                                                                                             | Book thickness signal widened to 10 bits. Pick descent 500 mm/s. Release gap set by style. Reject tray stacks by real thickness. Conveyor check added to PM                                                                                                                                                                                                                                                                                                                                                                                                                                              | C2-020 to C2-034 |
| D       | 11/20/2026 | 1.4, 2.1 to 2.4, 3.1, 3.2, 4.1 to 4.4, 5.1, 5.3 to 5.8, 6.1 to 6.4, 7.1 to 7.5, 8.1, 8.3, 9.1 to 9.3. New: 2.5, 2.6, 3.4, 5.9, 7.6 to 7.8, 8.4, 8.5 | Top pad station and padded covers (style 4) added. DCS zone 3 and new signature numbers. Flap check PE-27 with alarm 6. Carton quantity read for every carton (was at job change), so a short last carton needs no pendant work. Gripper GP-02, six 40 mm bellows cups on one circuit (was GP-01, four 50 mm flat cups on two). Pick tries 3 (was 2). Reject tray holds 8 (was 5). C-8 carton 12 in deep, 8 layers (was 14 in, 9 layers). Size 7 turned every 2 layers (was every layer). MNT_POS added, cups changed every 5 weeks (was 3 months). Tool, tray frame, payloads, dwells and rates updated | C2-035 to C2-055 |

**Contents**

1 About this manual 3

1.1 Purpose 3

1.2 Who uses it 3

1.3 How this manual is kept 3

1.4 Related documents 3

2 The cell 3

2.1 What it does 3

2.2 Equipment 4

2.3 Layout 4

2.4 Products and rates 5

2.5 Top pads 5

2.6 Padded covers 5

3 Safety 6

3.1 Guarding 6

3.2 DCS zones 6

3.3 Going into the cell 6

3.4 Pad drawer 6

4 Robot setup 7

4.1 Frames 7

4.2 Payloads 7

4.3 Gripper 7

4.4 Named positions 7

5 Program 8

5.1 Program list 8

5.2 How it is started 8

5.3 Sequence 8

5.4 Style settings 9

5.5 Pack pattern 9

5.6 Speeds 9

5.7 Numeric registers 10

5.8 Position registers 10

5.9 Top pad 10

6 Inputs and outputs 11

6.1 From the PLC 11

6.2 To the PLC 12

6.3 Group signals 12

6.4 Gripper signals 12

7 Running the cell 12

7.1 Starting 12

7.2 Stopping 13

7.3 Changing jobs 13

7.4 Short last carton 13

7.5 Emptying the reject tray 13

7.6 Loading pads 13

7.7 Changing the pad size 13

7.8 Running without pads 14

8 Alarms and recovery 14

8.1 User alarms 14

8.2 Dropped book 14

8.3 Other stops 14

8.4 Carton flap in the way 15

8.5 No pad picked 15

9 Maintenance 15

9.1 Preventive maintenance 15

9.2 Changing the vacuum cups 16

9.3 Spares 16

9.4 After a collision 16

#### 1 About this manual

##### 1.1 Purpose

This manual describes the robot application in Cell 2: what the cell does, how the robot is set up, how the program runs, how to run the cell and how to get it going again after a stop. It covers the robot side only. PLC logic is in ENG-PLC02-01.

##### 1.2 Who uses it

- Packers and line leads: sections 2, 3, 7 and 8.

- Maintenance: sections 3, 4, 8 and 9.

- Controls and robotics: all of it.

##### 1.3 How this manual is kept

- It describes the cell as it runs today. Values come from the controller. The Cell 2 change log says when and why they changed.

- A new revision goes up one letter and gets one line in the revision history, with the sections touched and the change log numbers it covers. Number and date also change in the footer.

- Section, table and figure numbers stay put, because training sheets and PM work orders point to them. New sections and tables go at the end of their chapter.

- A section that no longer applies keeps its number and heading, with one line that says so and since which revision.

- Programs, registers and I/O points that are no longer used stay in their table, marked “Spare (was ...)”, or “Deleted” for a program.

- The manual says how things are now. What they used to be goes in the revision history and not in the text.

##### 1.4 Related documents

Table 1-1 Related documents

| **Number**      | **Title**                                           |
|-----------------|-----------------------------------------------------|
| ENG-PLC02-01    | PLC-02 program manual, Bindery Line 2               |
| C2-LAY-01 rev 4 | Cell 2 layout drawing                               |
| GP-02           | Gripper plate drawing                               |
| SAF-LO-02       | Lockout procedure, Cell 2                           |
| SCR-24-03       | Safety change record, Cell 2 commissioning          |
| SCR-26-07       | Safety change record, Cell 2 pad drawer, DCS zone 3 |

#### 2 The cell

##### 2.1 What it does

Finished yearbooks come off the casing-in line on conveyor CV-21, one at a time, lying flat. A scanner reads the barcode on each cover and the PLC checks it against the order. The robot picks the book at the stop with vacuum cups. Good books go into an open carton on CV-22 in two piles side by side. Books that fail the scan go into the reject tray. When the carton has its full count, the robot lays a chipboard pad on top of the books (size 8 and size 9 only) and signals the PLC. The carton then moves on to the taper.

##### 2.2 Equipment

Table 2-1 Equipment

| **Tag** | **Item**                                   | **Notes**                                           |
|---------|--------------------------------------------|-----------------------------------------------------|
| RB-02   | FANUC M-10iD/12                            | 12 kg payload, 1441 mm reach                        |
| RC-02   | R-30iB Plus controller                     | Software V9.40P                                     |
| PLC-02  | Allen-Bradley CompactLogix, safety version | EtherNet/IP and safety connection to RC-02          |
| OP-2    | HMI panel                                  | Job select, Pads On/Off, START, RESET, CYCLE STOP   |
| CV-21   | Book infeed conveyor                       | Pick stop at the end                                |
| CV-22   | Carton conveyor                            | Pack position, then to taper                        |
| CV-23   | Empty carton infeed                        | Feeds the pack position                             |
| Scanner | Cover barcode reader                       | Wired to PLC-02                                     |
| Gripper | Vacuum gripper, plate GP-02                | See 4.3                                             |
| PE-27   | Photo-eye and reflector, flap check        | Looks across the top of the carton. Wired to PLC-02 |
| PM-29   | Pad magazine, drawer type                  | Opens through the south fence, see 2.5 and 7.6      |
| SS-29   | Coded safety switch, dual channel          | On the pad drawer, see 3.4                          |

##### 2.3 Layout

(picture: Cell 2 layout, top view, C2-LAY-01 rev 4)

Figure 2-1 Cell 2 layout, top view (C2-LAY-01 rev 4)

##### 2.4 Products and rates

Table 2-2 Products

| **Style** | **Product**         | **Trim, in** | **Carton** | **Carton inside, in (L x W x D)** | **Book thickness, mm** | **Usual qty per carton** |
|-----------|---------------------|--------------|------------|-----------------------------------|------------------------|--------------------------|
| 1         | Size 7 hard cover   | 7.75 x 10.5  | C-7        | 16.5 x 11 x 10                    | 8 to 20                | 20                       |
| 2         | Size 8 hard cover   | 8.5 x 11     | C-8        | 18 x 11.5 x 12                    | 12 to 35               | 14                       |
| 3         | Size 9 hard cover   | 9 x 12       | C-9        | 19.25 x 12.75 x 10                | 12 to 35               | 10                       |
| 4         | Size 9 padded cover | 9 x 12       | C-9        | 19.25 x 12.75 x 10                | 15 to 38               | 8                        |

Table 2-3 Rates, timed over 100 books at 100% override

| **Style** | **Seconds per book** | **Books per minute** |
|-----------|----------------------|----------------------|
| 1         | 6.9                  | 8.7                  |
| 2         | 7.1                  | 8.5                  |
| 3         | 7.4                  | 8.1                  |
| 4         | 8.6                  | 7.0                  |

The times are without a pad. A pad adds 6.5 s per carton, averaged over a full stack of pads.

The PLC sets the quantity per carton from the job. The usual quantity keeps a carton near 40 lb.

##### 2.5 Top pads

A top pad is a sheet of chipboard that lies on the books in a full carton. It protects the top covers from box knives. There is one pad per carton. Size 8 and size 9 cartons get one, with plain or padded covers. Size 7 does not, because the C-7 carton has a double top flap. The job sets this.

Table 2-4 Top pads

| **Pad** | **Stock no.** | **Size, in**    | **Carton** | **Used for**                            |
|---------|---------------|-----------------|------------|-----------------------------------------|
| P-8     | 22-0418       | 17 1/4 x 10 3/4 | C-8        | Style 2, size 8                         |
| P-9     | 22-0419       | 18 1/2 x 12     | C-9        | Styles 3 and 4, size 9 plain and padded |

The pads are in magazine PM-29, a drawer that opens through the south fence. It holds about 200 pads, up to the red line on the guide. Two guides in the drawer move to the P-8 or P-9 marks and keep either size centered for the robot.

There are two lamps on the drawer. Green means the robot is clear of the pads. Amber means about 25 pads are left. The robot keeps going on amber until the magazine is empty. To load pads see 7.6.

##### 2.6 Padded covers

Style 4 is a size 9 book with a padded cover, foam under vinyl. Do not mix it up with the top pad, which is the chipboard sheet. What is the same as style 3 and what is not:

- Same trim size, same C-9 carton and same P-9 top pad.

- Same pack pattern: two piles, spines turned every layer.

- Usually 8 books to a carton, because of the weight. The heaviest padded book is 2.7 kg.

- The robot is slower on purpose. The cups need longer to pull down on the soft cover, and the book is placed more slowly. It takes 8.6 s per book.

- It has its own settings in the robot (Table 5-2). Check that OP-2 shows style 4 before you start a padded job.

#### 3 Safety

##### 3.1 Guarding

The cell is inside a 2.0 m fence. There are two ways in: the gate on the west side and the reject tray door on the north side. Opening the gate stops the robot. The tray door can be opened while the robot runs, because DCS zone 2 keeps the robot away from the tray while the door is open. Pads are loaded from outside through a drawer in the south fence. It can also be opened while the robot runs, because DCS zone 3 keeps the robot away from the pads while the drawer is open, see 3.4. E-stops are at the gate, the tray door, OP-2 and the teach pendant.

##### 3.2 DCS zones

Table 3-1 DCS Cartesian position check, world frame, mm

| **No.** | **Mode**                      | **Position 1 (X, Y, Z)** | **Position 2 (X, Y, Z)** | **Stop type**  | **Off when**                 |
|---------|-------------------------------|--------------------------|--------------------------|----------------|------------------------------|
| 1       | Working zone                  | -700, -1200, -200        | 1350, 1250, 1900         | Power-off stop | Never                        |
| 2       | Restricted zone, reject tray  | -450, 650, 0             | 250, 1250, 800           | Power-off stop | SPI\[2\] on, tray door shut  |
| 3       | Restricted zone, pad magazine | -450, -1200, 0           | 150, -650, 700           | Power-off stop | SPI\[3\] on, pad drawer shut |

Table 3-2 DCS signature numbers

| **Signature** | **Number** | **Set**   |
|---------------|------------|-----------|
| Total         | 1847203961 | 08-OCT-26 |
| Base          | 906115274  | 11-JUN-24 |
| Pos./Speed    | 2310874455 | 08-OCT-26 |
| I/O connect   | 1129640387 | 08-OCT-26 |

Check the numbers on the pendant (MENU, SYSTEM, DCS) after any controller work. If they do not match Table 3-2, the cell does not run until Safety has looked at it.

##### 3.3 Going into the cell

1.  Press CYCLE STOP on OP-2 and wait for the robot to go home. After an alarm, skip this step.

2.  Open the gate. Hang your lock on the gate latch.

3.  For anything more than clearing a book or a carton, lock out as in SAF-LO-02.

4.  When you come out, count people, take your lock off, shut the gate and press GATE RESET.

##### 3.4 Pad drawer

With the drawer out, a hand can reach the space where the robot picks pads. DCS zone 3 keeps the robot and gripper out of that space whenever the drawer is not fully shut. Switch SS-29 on the drawer tells the robot that it is shut, through PLC-02 and SPI\[3\].

- Open the drawer only when the green lamp on it is lit. The lamp is a convenience. Zone 3 is the protection.

- If the robot needs a pad while the drawer is open, it does not go to the magazine. It stops with alarm 8.

- If the drawer is opened with the robot in zone 3, the robot stops at once with SRVO-402 (No.3), see 8.3.

- The drawer is for loading pads. It is not a way into the cell. To go in, use the gate as in 3.3.

The zone, its tests and its conditions are in SCR-26-07.

#### 4 Robot setup

##### 4.1 Frames

Table 4-1 Tool and user frames, mm and degrees

| **Frame** | **Use**               | **X**  | **Y**   | **Z** | **W** | **P** | **R** |
|-----------|-----------------------|--------|---------|-------|-------|-------|-------|
| UTOOL 1   | Book gripper          | 0.0    | 0.0     | 204.5 | 0.0   | 0.0   | 0.0   |
| UTOOL 2   | Pointer, for teaching | 0.0    | 0.0     | 150.0 | 0.0   | 0.0   | 0.0   |
| UFRAME 1  | Pick stop, CV-21      | 781.6  | 246.3   | 148.9 | 0.0   | 0.0   | 0.2   |
| UFRAME 2  | Carton corner, CV-22  | 702.8  | -561.5  | 51.7  | 0.0   | 0.0   | -0.1  |
| UFRAME 3  | Reject tray corner    | -165.2 | 806.4   | 22.5  | 0.0   | 0.0   | 0.0   |
| UFRAME 4  | Pad magazine, PM-29   | -378.4 | -1103.0 | 35.2  | 0.0   | 0.0   | 0.3   |

The origins of user frames 1 to 3 are the corner that the book, carton or tray is pushed against. Z = 0 is the surface the books lie on. Book positions are worked out from that corner, so a new size needs no new taught points.

In UFRAME 4, Z = 0 is the magazine floor. The pad pick point is taught in PAD_TOP. The guides in the drawer keep both pad sizes centered on it, so it is the same for P-8 and P-9.

##### 4.2 Payloads

Table 4-2 Payload schedules

| **No.** | **Use**                             | **Mass, kg** | **X, cm** | **Y, cm** | **Z, cm** |
|---------|-------------------------------------|--------------|-----------|-----------|-----------|
| 1       | Gripper, empty                      | 4.70         | 0.0       | 0.8       | 11.6      |
| 2       | Gripper with heaviest book (2.7 kg) | 7.40         | 0.0       | 0.5       | 16.2      |

##### 4.3 Gripper

The gripper is plate GP-02 with six 40 mm bellows vacuum cups on one circuit. All six cups are used for every book and for the top pad. The circuit has one vacuum valve and one vacuum switch. One blow-off valve releases the book or pad. Dimensions are on drawing GP-02.

##### 4.4 Named positions

Table 4-3 Named positions, joint angles in degrees

| **Position** | **Register** | **J1** | **J2** | **J3** | **J4** | **J5** | **J6** |
|--------------|--------------|--------|--------|--------|--------|--------|--------|
| Home         | PR\[1\]      | 0.0    | -20.0  | 10.0   | 0.0    | -80.0  | 0.0    |
| Cup change   | PR\[8\]      | 62.0   | 15.0   | -12.0  | 0.0    | -45.0  | 90.0   |

#### 5 Program

##### 5.1 Program list

Table 5-1 Programs

| **Program** | **Called by**                             | **What it does**                                                                                                                                                                  |
|-------------|-------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MAIN        | PLC start                                 | Runs the cell. Reads the quantity for each carton and checks the layer limit. Waits for books, sends each to the carton or the tray, calls for the top pad, releases full cartons |
| SET_STYL    | MAIN                                      | Reads style and thickness from the PLC and loads the style settings                                                                                                               |
| PK_CONV     | MAIN                                      | Picks the book at the stop on CV-21                                                                                                                                               |
| PL_CTN      | MAIN                                      | Checks the carton and its flaps, works out the place position and puts a good book in the carton                                                                                  |
| PL_REJ      | MAIN                                      | Puts a rejected book in the tray and counts it                                                                                                                                    |
| VAC_ON      | PK_CONV                                   | Turns on the vacuum and waits the dwell time                                                                                                                                      |
| VAC_B_ON    |                                           | Deleted                                                                                                                                                                           |
| VAC_OFF     | PK_CONV, PL_CTN, PL_REJ, PAD_TOP, MNT_POS | Turns off vacuum, pulses the blow-off                                                                                                                                             |
| GO_HOME     | MAIN, MNT_POS                             | Lifts straight up, then goes to home                                                                                                                                              |
| PAD_TOP     | MAIN                                      | Picks a pad from the magazine and lays it on the books in a full carton, see 5.9                                                                                                  |
| MNT_POS     | Run by hand, T1 only                      | Goes home, then brings the gripper to the gate for a cup change, see 9.2                                                                                                          |

##### 5.2 How it is started

MAIN is started by the PLC through the UOP signals when START is pressed on OP-2. The controller must be in AUTO with the pendant off. MAIN can be run in T1 from the pendant for testing.

##### 5.3 Sequence

1.  The robot lifts clear and goes home.

2.  SET_STYL reads the style and book thickness and loads the settings in Table 5-2. It then answers the PLC with DO\[107\].

3.  Before the first book of every carton, MAIN reads the carton quantity (GI\[3\]) and checks it against the layer limit. Too many layers gives alarm 5. While the quantity is 0 the robot waits, without an alarm.

4.  MAIN waits for a book at the stop (DI\[101\]). While it waits it also looks for a cycle stop (DI\[108\]) and, if the carton is empty, for a job change (DI\[107\]).

5.  The scan result (DI\[102\]) is stored before the pick.

6.  PK_CONV picks the book. If there is no vacuum it lifts and tries again, up to 3 tries, then gives alarm 1. After the lift it pulses DO\[105\] so the next book can come.

7.  A good book goes to PL_CTN. It waits for the carton (DI\[103\]) and checks that the flaps are clear (DI\[104\]). If they are not, it waits 2 s and looks again, then gives alarm 6. It works out the layer and pile, checks over the carton that the book is still held and places it. The count goes up by one.

8.  A rejected book goes to PL_REJ and into the tray.

9.  When the count reaches the carton quantity and the job needs a pad (DI\[110\]), PAD_TOP lays one pad on the books, see 5.9.

10. The robot turns on DO\[104\] and waits for the carton to leave. The count goes back to 0.

11. On a cycle stop the robot goes home and the program ends. The carton count is kept, so START carries on with the same carton.

##### 5.4 Style settings

Table 5-2 Style settings, loaded by SET_STYL

| **Setting**                | **Register** | **Style 1, size 7** | **Style 2, size 8** | **Style 3, size 9** | **Style 4, size 9 padded** |
|----------------------------|--------------|---------------------|---------------------|---------------------|----------------------------|
| Pile spacing, mm           | R\[21\]      | 205                 | 224                 | 237                 | 243                        |
| Vacuum dwell, s            | R\[22\]      | 0.15                | 0.15                | 0.20                | 0.45                       |
| Place speed, mm/s          | R\[23\]      | 400                 | 400                 | 350                 | 250                        |
| Turn spines every N layers | R\[24\]      | 2                   | 1                   | 1                   | 1                          |
| Max layers                 | R\[25\]      | 12                  | 8                   | 6                   | 5                          |
| Release gap, mm            | R\[26\]      | 3                   | 3                   | 3                   | 1                          |
| Book center X, mm          | R\[27\]      | 137                 | 143                 | 156                 | 156                        |

##### 5.5 Pack pattern

Books lie flat in two piles. The first book goes in pile 0, against the carton corner, the second beside it in pile 1, and so on up. Books are thicker at the spine, so the robot turns the books half a turn to keep the piles level. R\[24\] in Table 5-2 sets how often:

- Size 8, size 9 and size 9 padded turn on every layer: the first layer has spines out, the second spines in, and so on.

- Size 7 turns every 2 layers: the first two layers have spines out, the next two spines in, and so on.

Place height = (layer + 1) x book thickness + release gap, with layers counted from 0.

A carton with an odd quantity has one book more in pile 0. Layers needed = (quantity + 1) / 2, rounded down. This must not be more than the max layers in Table 5-2. MAIN checks it at the start of every carton.

##### 5.6 Speeds

Table 5-3 Main speeds at 100% override

| **Move**                   | **Program**     | **Speed**            |
|----------------------------|-----------------|----------------------|
| Down to pick               | PK_CONV         | 500 mm/s             |
| Lift after pick            | PK_CONV         | 1000 mm/s            |
| Across to above carton     | PL_CTN          | 1200 mm/s            |
| Down into carton or tray   | PL_CTN, PL_REJ  | Place speed, R\[23\] |
| Up out of carton           | PL_CTN, PAD_TOP | 1000 mm/s            |
| To home                    | GO_HOME         | 30% joint            |
| To cup change              | MNT_POS         | 20% joint            |
| Across to above pads       | PAD_TOP         | 80% joint            |
| Down to search start       | PAD_TOP         | 500 mm/s             |
| Search down to top pad     | PAD_TOP         | 60 mm/s              |
| Pull up past peel fingers  | PAD_TOP         | 150 mm/s             |
| Lift pad clear             | PAD_TOP         | 800 mm/s             |
| Pad across to above carton | PAD_TOP         | 60% joint            |
| Pad down into carton       | PAD_TOP         | 400 mm/s             |

##### 5.7 Numeric registers

Table 5-4 Numeric registers

| **Register**       | **Name**       | **Use**                                                                                                |
|--------------------|----------------|--------------------------------------------------------------------------------------------------------|
| R\[1\]             | STYLE          | Style number from GI\[1\]                                                                              |
| R\[2\]             | BOOK THICK MM  | Book thickness, mm, from GI\[2\] / 10                                                                  |
| R\[3\]             | BOOKS PER CTN  | Carton quantity from GI\[3\], read at the start of every carton                                        |
| R\[4\]             | BOOKS IN CTN   | Books in the carton now                                                                                |
| R\[5\]             | LAYER          | Layer being placed, from 0. Also holds the number of layers for the limit check and for the pad height |
| R\[6\]             | PILE           | Pile being placed, 0 or 1                                                                              |
| R\[7\]             | PLACE Z        | Place height of the book or pad, mm                                                                    |
| R\[8\]             | TRAY COUNT     | Books in the reject tray                                                                               |
| R\[9\]             | TRAY MAX       | Tray full at this count. Set to 8                                                                      |
| R\[10\]            | PICK TRY CNT   | Pick tries on this book                                                                                |
| R\[11\]            | PICK TRIES MAX | Alarm 1 after this many tries. Set to 3                                                                |
| R\[12\]            |                | Spare (was VAC B DWELL)                                                                                |
| R\[13\]            | GOOD BOOK      | 1 = scan good, 0 = reject                                                                              |
| R\[14\]            | TURN FLAG      | 1 = spines in on this layer                                                                            |
| R\[15\]            | TRAY STACK MM  | Height of the books in the tray                                                                        |
| R\[16\] to R\[20\] |                | Spare                                                                                                  |
| R\[21\] to R\[23\] |                | Style settings, Table 5-2                                                                              |
| R\[24\]            | TURN EVERY N   | Style setting, Table 5-2                                                                               |
| R\[25\] to R\[27\] |                | Style settings, Table 5-2                                                                              |
| R\[28\] to R\[30\] |                | Spare                                                                                                  |
| R\[31\]            | PAD TRY CNT    | Pick tries on this pad                                                                                 |
| R\[32\]            | PAD TRIES MAX  | Alarm 7 after this many tries. Set to 2                                                                |
| R\[33\] to R\[40\] |                | Spare                                                                                                  |

##### 5.8 Position registers

Table 5-5 Position registers

| **Register**       | **Name**     | **Use**                                           |
|--------------------|--------------|---------------------------------------------------|
| PR\[1\]            | HOME         | Home, joint                                       |
| PR\[2\]            | PICK OFFSET  | Book center and height at the pick stop           |
| PR\[3\]            | PLACE OFFSET | Place position in the carton or tray, book or pad |
| PR\[4\]            | RETRACT      | Straight-up move in GO_HOME, to world Z 700       |
| PR\[5\]            | ABOVE OFFSET | Same as PR\[3\], 420 mm above the carton floor    |
| PR\[6\] to PR\[7\] |              | Spare                                             |
| PR\[8\]            | CUP CHANGE   | Gripper at the gate, joint. Used by MNT_POS       |
| PR\[9\]            | ZERO         | All zeros, used to clear the others               |

##### 5.9 Top pad

PAD_TOP runs when the carton has its full count and DI\[110\] is on.

1.  It looks at DI\[110\] again. If it is off, the pad is skipped and the carton is released. Then it looks at the drawer (DI\[109\]). If it is not shut, alarm 8.

2.  The robot goes above the magazine, turns DO\[109\] off and goes down to the search start, 265 mm above the magazine floor.

3.  It turns the vacuum on and searches down until the cups seal (RI\[1\]). If nothing seals down to 1.5 mm above the floor, the try has failed.

4.  It waits 0.3 s, then pulls the pad up slowly past the peel fingers, which keep it from taking two. It lifts clear and turns DO\[109\] on.

5.  It checks the vacuum. If the pad was lost, the try has failed. After a failed try it starts again at step 1. After 2 failed tries, alarm 7. RESET and START give it 2 new tries.

6.  It lays the pad over the middle of the two piles and releases it. The vacuum is not checked again on the way to the carton.

Pad height = layers x book thickness + 5 mm. With an odd quantity the layers are rounded up, so the pad goes on top of the higher pile. The pad is carried on payload 1. Speeds are in Table 5-3.

#### 6 Inputs and outputs

All DI, DO and group signals are on the EtherNet/IP connection to PLC-02 (rack 89, slot 1). Gripper signals are on the robot arm connector.

##### 6.1 From the PLC

Table 6-1 Digital inputs

| **Point**              | **Name**        | **On means**                                                        |
|------------------------|-----------------|---------------------------------------------------------------------|
| DI\[101\]              | BOOK AT PICK    | A book is at the stop on CV-21                                      |
| DI\[102\]              | BOOK GOOD       | Scan matches the order                                              |
| DI\[103\]              | CARTON IN POS   | Carton is at the pack position                                      |
| DI\[104\]              | FLAPS CLEAR     | PE-27 sees no flap across the top of the carton                     |
| DI\[105\]              | TRAY IN PLACE   | Reject tray is in and the door is shut                              |
| DI\[106\]              | TRAY EMPTIED    | TRAY EMPTY pressed. Held by the PLC until the next reject is placed |
| DI\[107\]              | JOB CHANGE REQ  | New job is ready to read                                            |
| DI\[108\]              | CYCLE STOP REQ  | CYCLE STOP pressed                                                  |
| DI\[109\]              | PAD DRAWER SHUT | Pad drawer is fully shut                                            |
| DI\[110\]              | PAD REQUIRED    | This job gets a top pad and Pads is On at OP-2                      |
| DI\[111\] to DI\[112\] |                 | Spare                                                               |

##### 6.2 To the PLC

Table 6-2 Digital outputs

| **Point**              | **Name**        | **On means**                          |
|------------------------|-----------------|---------------------------------------|
| DO\[101\]              | ROBOT AT HOME   | Robot is at home                      |
| DO\[102\]              | CLEAR OF PICK   | Robot is clear of CV-21               |
| DO\[103\]              | CLEAR OF CARTON | Robot is clear of the carton          |
| DO\[104\]              | CARTON FULL     | Carton has its full count, move it on |
| DO\[105\]              | BOOK PICKED     | 0.5 s pulse, next book can come       |
| DO\[106\]              | TRAY FULL       | Reject tray is full                   |
| DO\[107\]              | JOB ACCEPTED    | Job has been read                     |
| DO\[108\]              |                 | Spare                                 |
| DO\[109\]              | CLEAR OF PADS   | Robot is clear of the pad magazine    |
| DO\[110\] to DO\[112\] |                 | Spare                                 |

##### 6.3 Group signals

Table 6-3 Group inputs and outputs

| **Group** | **Name**     | **Points**                      | **Use**                                 |
|-----------|--------------|---------------------------------|-----------------------------------------|
| GI\[1\]   | STYLE NO     | DI\[121\] to DI\[124\], 4 bits  | Style 1 to 4                            |
| GI\[2\]   | THICK X0.1MM | DI\[125\] to DI\[134\], 10 bits | Book thickness in tenths of a mm        |
| GI\[3\]   | CARTON QTY   | DI\[135\] to DI\[140\], 6 bits  | Books per carton, sent for every carton |
| GO\[1\]   | BOOKS IN CTN | DO\[121\] to DO\[126\], 6 bits  | Books in the carton, shown on OP-2      |

##### 6.4 Gripper signals

Table 6-4 Robot inputs and outputs

| **Point** | **Name**  | **Use**                 |
|-----------|-----------|-------------------------|
| RI\[1\]   | VACUUM OK | Vacuum switch           |
| RI\[2\]   |           | Spare (was VACUUM B OK) |
| RI\[3\]   |           | Spare                   |
| RO\[1\]   | VACUUM ON | Vacuum valve            |
| RO\[2\]   | BLOW OFF  | Blow-off valve          |
| RO\[3\]   |           | Spare (was VACUUM B ON) |

#### 7 Running the cell

##### 7.1 Starting

1.  Check that nobody is in the cell, the gate, tray door and pad drawer are shut, and all E-stops are out.

2.  Press GATE RESET, then RESET on OP-2.

3.  Pick the job on OP-2 and check the style and quantity on the screen. For size 8 and size 9, check that the right pads are in the drawer (Table 2-4) and Pads is On.

4.  Press START. The robot goes home first, slowly, then begins.

##### 7.2 Stopping

Press CYCLE STOP. The robot finishes the book it is holding, goes home and stops. If that book fills the carton, the robot first puts the pad on and waits for the carton to leave. The carton count is kept. Use the E-stop only when someone or something is in danger.

##### 7.3 Changing jobs

1.  Let the last carton of the old job finish and leave.

2.  Pick the new job on OP-2. The robot reads it when the carton count is 0.

3.  Check that the empty cartons on CV-23 are the right type for the new job (Table 2-2).

4.  For size 8 and size 9, check that the pads in the drawer are the right size for the new job (Table 2-4). If they are not, change them as in 7.7 before the first carton is full. Size 9 plain and padded use the same pads.

##### 7.4 Short last carton

No longer applies since Rev D. The PLC sends the short quantity and the robot releases the last carton by itself.

##### 7.5 Emptying the reject tray

The tray holds 8 books. You can empty it at any time, with the robot running.

1.  Open the tray door on the north side.

2.  Take out all the books. Do not leave any behind, the count starts again from 0.

3.  Push the tray back in and shut the door.

4.  Press TRAY EMPTY on OP-2. If the robot had stopped on alarm 3, press RESET and START.

##### 7.6 Loading pads

Load pads when the amber lamp on the drawer comes on. About 25 pads are left then. You do not have to stop the cell.

1.  Check that you have the right pads for the job, P-8 or P-9 (Table 2-4).

2.  Wait for the green lamp on the drawer. Pull the drawer all the way out.

3.  Load the pads smooth side up and square them against the guides. Do not load over the red line. Full is about 200 pads.

4.  Push the drawer shut until it clicks.

5.  If the robot stopped on an alarm while the drawer was open, press RESET and START.


… (the rest is in the original file)
