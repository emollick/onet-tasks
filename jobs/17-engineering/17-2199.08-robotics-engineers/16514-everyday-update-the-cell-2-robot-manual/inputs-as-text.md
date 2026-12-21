# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## C2-LAY-01\_rev4.png

[Open the file](inputs/C2-LAY-01_rev4.png) · picture, 150 KB

Picture, 1380 x 1110 pixels (150 KB).

## Cell2\_change\_log.xlsx

[Open the file](inputs/Cell2_change_log.xlsx) · Excel workbook, 9 KB

**Sheet: Cell 2 log**

| Cell 2 (RB-02) change log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per change. If it touches the robot, the PLC, safety or the PM schedule it goes in here the same day. |   |   |   |   |   |   |   |
| No. | Date | By | Area | What changed | Why | Programs / files touched | Tested |
| C2-027 | 2025-09-18 | Jacob I. | PLC | Scanner timeout 300 to 450 ms | Glossy covers reading late | PLC only | ran 2 hrs |
| C2-028 | 2025-10-07 | Russell R. | Mech | New belt on CV-21 | Worn at the splice | none | ok |
| C2-029 | 2025-11-12 | Kayla S. | Robot | GI\[2\] book thickness widened from 8 to 10 bits | Books over 25.5 mm | GI config, SET\_STYL | 40 mm dummy book |
| C2-030 | 2025-12-03 | Kayla S. | Robot | Pick descent 400 to 500 mm/s | Cycle time | PK\_CONV | 200 books |
| C2-031 | 2026-01-14 | Kayla S. | Robot | Release gap made a style setting, R\[26\] | Was fixed at 3 | SET\_STYL, PL\_CTN | all 3 sizes |
| C2-032 | 2026-01-22 | Russell R. | Mech | Gate switch replaced like for like | Intermittent gate fault | none | S. Stallworth witnessed |
| C2-033 | 2026-02-03 | Kayla S. | Robot | Reject tray stack height added up from real thickness, R\[15\]. Was count x thickness | Mixed jobs in tray | PL\_REJ | 5 mixed books |
| C2-034 | 2026-02-12 | Kayla S. | Docs | Manual Rev C written, covers everything to here |   | Manual |   |
| C2-035 | 2026-03-04 | Russell R. | Elec | Teach pendant cable swapped for spare | Outer jacket cut | none | ok |
| C2-036 | 2026-03-17 | Jacob I. | Robot + PLC | Carton qty now read from GI\[3\] at the start of every carton, not just at job change. PLC sends the short qty for the last carton. Layer limit check moved to MAIN with it | Crew was clearing R\[4\] on the pendant for every short last carton | MAIN, SET\_STYL, PLC | 3 jobs with short last carton, nobody touched the pendant |
| C2-037 | 2026-04-09 | Jacob I. / Russell R. | Gripper | New gripper plate GP-02. Six 40 mm bellows cups on one vacuum circuit, replaces four 50 mm flat cups on circuits A and B. TCP and both payloads redone. Dwells shortened, vacuum comes up faster. VAC\_B\_ON deleted, RO\[3\], RI\[2\] and R\[12\] not used any more. New plate fits inside the DCS tool model so … | Flat cups leaking on grained covers | UTOOL 1, PAYLOAD 1-2, VAC\_ON, VAC\_OFF, PK\_CONV, PL\_CTN, SET\_STYL | 100 books each size, grained + gloss |
| C2-038 | 2026-04-09 | Jacob I. | Robot | New program MNT\_POS, brings gripper to the gate for cup changes. T1 only, PR\[8\] | Russell was on a ladder to reach the cups | MNT\_POS | Russell tried it |
| C2-039 | 2026-05-20 | Russell R. | Maint | Cups worn through at 6 weeks. Cup change goes from every 3 months to every 5 weeks. Stock no. 40-1187 (was 40-0922), keep 12 on the shelf | Bellows lips crack | PM schedule | n/a |
| C2-040 | 2026-05-27 | Jacob I. | Robot | Pick tries 2 to 3, R\[11\] | Fewer stops on warped covers | register only | 1 shift |
| C2-041 | 2026-06-04 | Jacob I. | PLC | EtherNet/IP dropout, switch port moved from 4 to 6 | Bad port | none | ok since |
| C2-042 | 2026-06-11 | Jacob I. / Russell R. | Mech + Robot | Deeper reject tray, holds 8 (was 5). R\[9\] changed, UFRAME 3 re-taught | Tray filling twice a shift | register, UFRAME 3 | filled it to 8 |
| C2-043 | 2026-06-30 | Jacob I. | Robot | C-8 carton is now 12 in deep (was 14). Size 8 max layers 9 to 8 | Carton supplier change | SET\_STYL | 8 layers of 35 mm dummies, closes |
| C2-044 | 2026-07-21 | Jacob I. | Robot | Spine turn is now a style setting, R\[24\]. Size 7 turns every 2 layers, the others every layer as before | Thin size 7 books were sliding when turned every layer | PL\_CTN, SET\_STYL | 10 cartons size 7 |
| C2-045 | 2026-08-04 | Jacob I. | Robot | TRIAL: lift after pick 1000 to 1200 mm/s | Cycle time | PK\_CONV | see 046 |
| C2-046 | 2026-08-11 | Jacob I. | Robot | Put 045 back to 1000 mm/s | Dropped 4 matte books in a week | PK\_CONV | ok |
| C2-047 | 2026-08-25 | Jacob I. | Robot + PLC | Flap check. Photo-eye PE-27 across the carton top, DI\[104\] (was spare), robot waits 2 s then alarm 6 | Two books crushed on a folded-in flap | PL\_CTN, UALM 6 | flap held in by hand, 10 of 10 |
| C2-048 | 2026-09-15 | Jacob I. | Robot + PLC | New style 4, size 9 padded cover. Same trim and C-9 carton as style 3. PAYLOAD 2 now set for the 2.7 kg padded book | Sales is offering padded covers this year | SET\_STYL, PAYLOAD 2 | 60 sample books |
| C2-049 | 2026-09-22 | Russell R. | Maint | Robot arm batteries changed, power on. Positions OK | Yearly | none | home marks line up |
| C2-050 | 2026-10-08 | Jacob I. / Russell R. | Robot + Mech + PLC | Pad station. Magazine drawer PM-29 through the south fence, program PAD\_TOP, UFRAME 4, DI\[109\], DI\[110\], DO\[109\], R\[31\], R\[32\], alarms 7 and 8. GO\_HOME also sets DO\[109\]. Size 8 and 9 cartons only | Box knives cutting top covers | PAD\_TOP, MAIN, GO\_HOME, UFRAME 4, UALM 7-8 | 50 cartons |
| C2-051 | 2026-10-08 | Jacob I. / Silvia S. | Safety | DCS zone 3 at the pad drawer, see SCR-26-07 | Drawer opens from outside while the cell runs | DCS | per SCR-26-07 |
| C2-052 | 2026-10-20 | Jacob I. | Robot | Pad search speed 100 to 60 mm/s | Was denting the top pad | PAD\_TOP | 30 cartons |
| C2-053 | 2026-11-03 | Russell R. | Mech | Fence panel 6 bolts retorqued, new gate sign | Safety walk | none | ok |
| C2-054 | 2026-11-10 | Jacob I. | Robot | Timed the cell, 100 books each at 100% override, no pad. Size 7 6.9 s, size 8 7.1, size 9 7.4, padded 8.6 s per book. A pad adds 6.5 s per carton (average over a full stack) | Steven asked | none | stopwatch + PLC count |
| C2-055 | 2026-11-12 | Jacob I. | Docs | Printed all programs, registers and I/O for the manual | Rev D | none |   |

## ENG-RB02-01\_Cell2\_robot\_manual\_RevC.docx

[Open the file](inputs/ENG-RB02-01_Cell2_robot_manual_RevC.docx) · Word document, 164 KB

Mockingbird Yearbooks, Dallas, Texas

Robot Application Manual

**Cell 2 Carton Pack, Bindery Line 2. Robot RB-02, FANUC M-10iD/12**

| **Document no.** | **Revision** | **Date**   | **Prepared by**      |
|------------------|--------------|------------|----------------------|
| ENG-RB02-01      | C            | 02/20/2026 | Robotics Engineering |

| **Approval**              | **Name**          | **Signature**        | **Date**   |
|---------------------------|-------------------|----------------------|------------|
| Plant Engineering Manager | Randy Schultz     | Signed, copy on file | 02/20/2026 |
| Safety Coordinator        | Silvia Stallworth | Signed, copy on file | 02/19/2026 |

Revision history

| **Rev** | **Date**   | **Sections**            | **What changed**                                                                                                                                            | **Change log**   |
|---------|------------|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| A       | 07/15/2024 | All                     | First issue, after commissioning                                                                                                                            | to C2-006        |
| B       | 03/10/2025 | 2.4, 5.4, 5.5, 8.1      | Size 7 added. Layer limit alarm added. Pile spacing for size 9 corrected                                                                                    | C2-007 to C2-019 |
| C       | 02/20/2026 | 5.4, 5.6, 5.7, 6.3, 9.1 | Book thickness signal widened to 10 bits. Pick descent 500 mm/s. Release gap set by style. Reject tray stacks by real thickness. Conveyor check added to PM | C2-020 to C2-034 |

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

3 Safety 5

3.1 Guarding 5

3.2 DCS zones 5

3.3 Going into the cell 5

4 Robot setup 6

4.1 Frames 6

4.2 Payloads 6

4.3 Gripper 6

4.4 Named positions 6

5 Program 6

5.1 Program list 6

5.2 How it is started 7

5.3 Sequence 7

5.4 Style settings 7

5.5 Pack pattern 7

5.6 Speeds 8

5.7 Numeric registers 8

5.8 Position registers 8

6 Inputs and outputs 9

6.1 From the PLC 9

6.2 To the PLC 9

6.3 Group signals 9

6.4 Gripper signals 10

7 Running the cell 10

7.1 Starting 10

7.2 Stopping 10

7.3 Changing jobs 10

7.4 Short last carton 10

7.5 Emptying the reject tray 10

8 Alarms and recovery 11

8.1 User alarms 11

8.2 Dropped book 11

8.3 Other stops 11

9 Maintenance 12

9.1 Preventive maintenance 12

9.2 Changing the vacuum cups 12

9.3 Spares 12

9.4 After a collision 12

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

| **Number**      | **Title**                                  |
|-----------------|--------------------------------------------|
| ENG-PLC02-01    | PLC-02 program manual, Bindery Line 2      |
| C2-LAY-01 rev 3 | Cell 2 layout drawing                      |
| GP-01           | Gripper plate drawing                      |
| SAF-LO-02       | Lockout procedure, Cell 2                  |
| SCR-24-03       | Safety change record, Cell 2 commissioning |

#### 2 The cell

##### 2.1 What it does

Finished yearbooks come off the casing-in line on conveyor CV-21, one at a time, lying flat. A scanner reads the barcode on each cover and the PLC checks it against the order. The robot picks the book at the stop with vacuum cups. Good books go into an open carton on CV-22 in two piles side by side. Books that fail the scan go into the reject tray. When the carton has its full count the robot signals the PLC and the carton moves on to the taper.

##### 2.2 Equipment

Table 2-1 Equipment

| **Tag** | **Item**                                   | **Notes**                                  |
|---------|--------------------------------------------|--------------------------------------------|
| RB-02   | FANUC M-10iD/12                            | 12 kg payload, 1441 mm reach               |
| RC-02   | R-30iB Plus controller                     | Software V9.40P                            |
| PLC-02  | Allen-Bradley CompactLogix, safety version | EtherNet/IP and safety connection to RC-02 |
| OP-2    | HMI panel                                  | Job select, START, RESET, CYCLE STOP       |
| CV-21   | Book infeed conveyor                       | Pick stop at the end                       |
| CV-22   | Carton conveyor                            | Pack position, then to taper               |
| CV-23   | Empty carton infeed                        | Feeds the pack position                    |
| Scanner | Cover barcode reader                       | Wired to PLC-02                            |
| Gripper | Vacuum gripper, plate GP-01                | See 4.3                                    |

##### 2.3 Layout

(picture: Cell 2 layout, top view, C2-LAY-01 rev 3)

Figure 2-1 Cell 2 layout, top view (C2-LAY-01 rev 3)

##### 2.4 Products and rates

Table 2-2 Products

| **Style** | **Product**       | **Trim, in** | **Carton** | **Carton inside, in (L x W x D)** | **Book thickness, mm** | **Usual qty per carton** |
|-----------|-------------------|--------------|------------|-----------------------------------|------------------------|--------------------------|
| 1         | Size 7 hard cover | 7.75 x 10.5  | C-7        | 16.5 x 11 x 10                    | 8 to 20                | 20                       |
| 2         | Size 8 hard cover | 8.5 x 11     | C-8        | 18 x 11.5 x 14                    | 12 to 35               | 14                       |
| 3         | Size 9 hard cover | 9 x 12       | C-9        | 19.25 x 12.75 x 10                | 12 to 35               | 10                       |

Table 2-3 Rates, timed over 100 books at 100% override

| **Style** | **Seconds per book** | **Books per minute** |
|-----------|----------------------|----------------------|
| 1         | 7.3                  | 8.2                  |
| 2         | 7.5                  | 8.0                  |
| 3         | 7.9                  | 7.6                  |

The PLC sets the quantity per carton from the job. The usual quantity keeps a carton near 40 lb.

#### 3 Safety

##### 3.1 Guarding

The cell is inside a 2.0 m fence. There are two ways in: the gate on the west side and the reject tray door on the north side. Opening the gate stops the robot. The tray door can be opened while the robot runs, because DCS zone 2 keeps the robot away from the tray while the door is open. E-stops are at the gate, the tray door, OP-2 and the teach pendant.

##### 3.2 DCS zones

Table 3-1 DCS Cartesian position check, world frame, mm

| **No.** | **Mode**                     | **Position 1 (X, Y, Z)** | **Position 2 (X, Y, Z)** | **Stop type**  | **Off when**                |
|---------|------------------------------|--------------------------|--------------------------|----------------|-----------------------------|
| 1       | Working zone                 | -700, -1200, -200        | 1350, 1250, 1900         | Power-off stop | Never                       |
| 2       | Restricted zone, reject tray | -450, 650, 0             | 250, 1250, 800           | Power-off stop | SPI\[2\] on, tray door shut |

Table 3-2 DCS signature numbers

| **Signature** | **Number** | **Set**   |
|---------------|------------|-----------|
| Total         | 1390557218 | 11-JUN-24 |
| Base          | 906115274  | 11-JUN-24 |
| Pos./Speed    | 1775320946 | 11-JUN-24 |
| I/O connect   | 604718832  | 11-JUN-24 |

Check the numbers on the pendant (MENU, SYSTEM, DCS) after any controller work. If they do not match Table 3-2, the cell does not run until Safety has looked at it.

##### 3.3 Going into the cell

1.  Press CYCLE STOP on OP-2 and wait for the robot to go home. After an alarm, skip this step.

2.  Open the gate. Hang your lock on the gate latch.

3.  For anything more than clearing a book or a carton, lock out as in SAF-LO-02.

4.  When you come out, count people, take your lock off, shut the gate and press GATE RESET.

#### 4 Robot setup

##### 4.1 Frames

Table 4-1 Tool and user frames, mm and degrees

| **Frame** | **Use**               | **X**  | **Y**  | **Z** | **W** | **P** | **R** |
|-----------|-----------------------|--------|--------|-------|-------|-------|-------|
| UTOOL 1   | Book gripper          | 0.0    | 0.0    | 182.0 | 0.0   | 0.0   | 0.0   |
| UTOOL 2   | Pointer, for teaching | 0.0    | 0.0    | 150.0 | 0.0   | 0.0   | 0.0   |
| UFRAME 1  | Pick stop, CV-21      | 781.6  | 246.3  | 148.9 | 0.0   | 0.0   | 0.2   |
| UFRAME 2  | Carton corner, CV-22  | 702.8  | -561.5 | 51.7  | 0.0   | 0.0   | -0.1  |
| UFRAME 3  | Reject tray corner    | -163.8 | 805.1  | 96.0  | 0.0   | 0.0   | 0.0   |

User frame origins are the corner that the book, carton or tray is pushed against. Z = 0 is the surface the books lie on. Book positions are worked out from that corner, so a new size needs no new taught points.

##### 4.2 Payloads

Table 4-2 Payload schedules

| **No.** | **Use**                             | **Mass, kg** | **X, cm** | **Y, cm** | **Z, cm** |
|---------|-------------------------------------|--------------|-----------|-----------|-----------|
| 1       | Gripper, empty                      | 5.40         | 0.0       | 1.2       | 9.8       |
| 2       | Gripper with heaviest book (2.2 kg) | 7.60         | 0.0       | 0.9       | 13.1      |

##### 4.3 Gripper

The gripper is plate GP-01 with four 50 mm flat vacuum cups on two circuits. Circuit A feeds the two inner cups and is used for every book. Circuit B feeds the two outer cups and is switched on for size 9 only. Each circuit has its own vacuum switch. One blow-off valve releases the book.

##### 4.4 Named positions

Table 4-3 Named positions, joint angles in degrees

| **Position** | **Register** | **J1** | **J2** | **J3** | **J4** | **J5** | **J6** |
|--------------|--------------|--------|--------|--------|--------|--------|--------|
| Home         | PR\[1\]      | 0.0    | -20.0  | 10.0   | 0.0    | -80.0  | 0.0    |

#### 5 Program

##### 5.1 Program list

Table 5-1 Programs

| **Program** | **Called by**           | **What it does**                                                                            |
|-------------|-------------------------|---------------------------------------------------------------------------------------------|
| MAIN        | PLC start               | Runs the cell. Waits for books, sends each to the carton or the tray, releases full cartons |
| SET_STYL    | MAIN                    | Reads style, thickness and quantity from the PLC and loads the style settings               |
| PK_CONV     | MAIN                    | Picks the book at the stop on CV-21                                                         |
| PL_CTN      | MAIN                    | Works out the place position and puts a good book in the carton                             |
| PL_REJ      | MAIN                    | Puts a rejected book in the tray and counts it                                              |
| VAC_ON      | PK_CONV                 | Turns on vacuum circuit A and waits the dwell time                                          |
| VAC_B_ON    | PK_CONV                 | Turns on vacuum circuit B, size 9 only                                                      |
| VAC_OFF     | PK_CONV, PL_CTN, PL_REJ | Turns off vacuum, pulses the blow-off                                                       |
| GO_HOME     | MAIN                    | Lifts straight up, then goes to home                                                        |

##### 5.2 How it is started

MAIN is started by the PLC through the UOP signals when START is pressed on OP-2. The controller must be in AUTO with the pendant off. MAIN can be run in T1 from the pendant for testing.

##### 5.3 Sequence

1.  The robot lifts clear and goes home.

2.  SET_STYL reads the style, book thickness and carton quantity, loads the settings in Table 5-2 and checks the quantity against the layer limit. It then answers the PLC with DO\[107\].

3.  MAIN waits for a book at the stop (DI\[101\]). While it waits it also looks for a cycle stop (DI\[108\]) and, if the carton is empty, for a job change (DI\[107\]).

4.  The scan result (DI\[102\]) is stored before the pick.

5.  PK_CONV picks the book. If there is no vacuum it lifts and tries again, up to 2 tries, then gives alarm 1. After the lift it pulses DO\[105\] so the next book can come.

6.  A good book goes to PL_CTN. It waits for the carton (DI\[103\]), works out the layer and pile, checks that the book is still held and places it. The count goes up by one.

7.  A rejected book goes to PL_REJ and into the tray.

8.  When the count reaches the carton quantity, the robot turns on DO\[104\] and waits for the carton to leave. The count goes back to 0.

9.  On a cycle stop the robot goes home and the program ends. The carton count is kept, so START carries on with the same carton.

##### 5.4 Style settings

Table 5-2 Style settings, loaded by SET_STYL

| **Setting**       | **Register** | **Style 1, size 7** | **Style 2, size 8** | **Style 3, size 9** |
|-------------------|--------------|---------------------|---------------------|---------------------|
| Pile spacing, mm  | R\[21\]      | 205                 | 224                 | 237                 |
| Vacuum dwell, s   | R\[22\]      | 0.20                | 0.20                | 0.25                |
| Place speed, mm/s | R\[23\]      | 400                 | 400                 | 350                 |
| Max layers        | R\[25\]      | 12                  | 9                   | 6                   |
| Release gap, mm   | R\[26\]      | 3                   | 3                   | 3                   |
| Book center X, mm | R\[27\]      | 137                 | 143                 | 156                 |

##### 5.5 Pack pattern

Books lie flat in two piles. The first book goes in pile 0, against the carton corner, the second beside it in pile 1, and so on up. Books are thicker at the spine, so the robot turns the books half a turn on every other layer to keep the piles level: the first layer has spines out, the second spines in.

Place height = (layer + 1) x book thickness + release gap, with layers counted from 0.

A carton with an odd quantity has one book more in pile 0. Layers needed = (quantity + 1) / 2, rounded down. This must not be more than the max layers in Table 5-2.

##### 5.6 Speeds

Table 5-3 Main speeds at 100% override

| **Move**                 | **Program**    | **Speed**            |
|--------------------------|----------------|----------------------|
| Down to pick             | PK_CONV        | 500 mm/s             |
| Lift after pick          | PK_CONV        | 1000 mm/s            |
| Across to above carton   | PL_CTN         | 1200 mm/s            |
| Down into carton or tray | PL_CTN, PL_REJ | Place speed, R\[23\] |
| Up out of carton         | PL_CTN         | 1000 mm/s            |
| To home                  | GO_HOME        | 30% joint            |

##### 5.7 Numeric registers

Table 5-4 Numeric registers

| **Register**       | **Name**       | **Use**                                          |
|--------------------|----------------|--------------------------------------------------|
| R\[1\]             | STYLE          | Style number from GI\[1\]                        |
| R\[2\]             | BOOK THICK MM  | Book thickness, mm, from GI\[2\] / 10            |
| R\[3\]             | BOOKS PER CTN  | Carton quantity from GI\[3\], read at job change |
| R\[4\]             | BOOKS IN CTN   | Books in the carton now                          |
| R\[5\]             | LAYER          | Layer being placed, from 0                       |
| R\[6\]             | PILE           | Pile being placed, 0 or 1                        |
| R\[7\]             | PLACE Z        | Place height, mm                                 |
| R\[8\]             | TRAY COUNT     | Books in the reject tray                         |
| R\[9\]             | TRAY MAX       | Tray full at this count. Set to 5                |
| R\[10\]            | PICK TRY CNT   | Pick tries on this book                          |
| R\[11\]            | PICK TRIES MAX | Alarm 1 after this many tries. Set to 2          |
| R\[12\]            | VAC B DWELL    | Extra dwell for circuit B, s. Set to 0.10        |
| R\[13\]            | GOOD BOOK      | 1 = scan good, 0 = reject                        |
| R\[14\]            | TURN FLAG      | 1 = spines in on this layer                      |
| R\[15\]            | TRAY STACK MM  | Height of the books in the tray                  |
| R\[16\] to R\[20\] |                | Spare                                            |
| R\[21\] to R\[23\] |                | Style settings, Table 5-2                        |
| R\[24\]            |                | Spare                                            |
| R\[25\] to R\[27\] |                | Style settings, Table 5-2                        |
| R\[28\] to R\[40\] |                | Spare                                            |

##### 5.8 Position registers

Table 5-5 Position registers

| **Register**       | **Name**     | **Use**                                        |
|--------------------|--------------|------------------------------------------------|
| PR\[1\]            | HOME         | Home, joint                                    |
| PR\[2\]            | PICK OFFSET  | Book center and height at the pick stop        |
| PR\[3\]            | PLACE OFFSET | Place position in the carton or tray           |
| PR\[4\]            | RETRACT      | Straight-up move in GO_HOME, to world Z 700    |
| PR\[5\]            | ABOVE OFFSET | Same as PR\[3\], 420 mm above the carton floor |
| PR\[6\] to PR\[8\] |              | Spare                                          |
| PR\[9\]            | ZERO         | All zeros, used to clear the others            |

#### 6 Inputs and outputs

All DI, DO and group signals are on the EtherNet/IP connection to PLC-02 (rack 89, slot 1). Gripper signals are on the robot arm connector.

##### 6.1 From the PLC

Table 6-1 Digital inputs

| **Point**              | **Name**       | **On means**                                                        |
|------------------------|----------------|---------------------------------------------------------------------|
| DI\[101\]              | BOOK AT PICK   | A book is at the stop on CV-21                                      |
| DI\[102\]              | BOOK GOOD      | Scan matches the order                                              |
| DI\[103\]              | CARTON IN POS  | Carton is at the pack position                                      |
| DI\[104\]              |                | Spare                                                               |
| DI\[105\]              | TRAY IN PLACE  | Reject tray is in and the door is shut                              |
| DI\[106\]              | TRAY EMPTIED   | TRAY EMPTY pressed. Held by the PLC until the next reject is placed |
| DI\[107\]              | JOB CHANGE REQ | New job is ready to read                                            |
| DI\[108\]              | CYCLE STOP REQ | CYCLE STOP pressed                                                  |
| DI\[109\] to DI\[112\] |                | Spare                                                               |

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
| DO\[108\] to DO\[112\] |                 | Spare                                 |

##### 6.3 Group signals

Table 6-3 Group inputs and outputs

| **Group** | **Name**     | **Points**                      | **Use**                            |
|-----------|--------------|---------------------------------|------------------------------------|
| GI\[1\]   | STYLE NO     | DI\[121\] to DI\[124\], 4 bits  | Style 1 to 3                       |
| GI\[2\]   | THICK X0.1MM | DI\[125\] to DI\[134\], 10 bits | Book thickness in tenths of a mm   |
| GI\[3\]   | CARTON QTY   | DI\[135\] to DI\[140\], 6 bits  | Books per carton                   |
| GO\[1\]   | BOOKS IN CTN | DO\[121\] to DO\[126\], 6 bits  | Books in the carton, shown on OP-2 |

##### 6.4 Gripper signals

Table 6-4 Robot inputs and outputs

| **Point** | **Name**    | **Use**                  |
|-----------|-------------|--------------------------|
| RI\[1\]   | VACUUM A OK | Vacuum switch, circuit A |
| RI\[2\]   | VACUUM B OK | Vacuum switch, circuit B |
| RI\[3\]   |             | Spare                    |
| RO\[1\]   | VACUUM A ON | Vacuum valve, circuit A  |
| RO\[2\]   | BLOW OFF    | Blow-off valve           |
| RO\[3\]   | VACUUM B ON | Vacuum valve, circuit B  |

#### 7 Running the cell

##### 7.1 Starting

1.  Check that nobody is in the cell, the gate and tray door are shut, and all E-stops are out.

2.  Press GATE RESET, then RESET on OP-2.

3.  Pick the job on OP-2 and check the style and quantity on the screen.

4.  Press START. The robot goes home first, slowly, then begins.

##### 7.2 Stopping

Press CYCLE STOP. The robot finishes the book it is holding, goes home and stops. The carton count is kept. Use the E-stop only when someone or something is in danger.

##### 7.3 Changing jobs

1.  Let the last carton of the old job finish and leave.

2.  Pick the new job on OP-2. The robot reads it when the carton count is 0.

3.  Check that the empty cartons on CV-23 are the right type for the new job (Table 2-2).

##### 7.4 Short last carton

The robot reads the carton quantity once, at job change. If the last carton of a job is short, it has to be closed out by hand:

1.  When the last book is in the carton, press CYCLE STOP and wait for home.

2.  Press RELEASE CARTON on OP-2. The carton goes to the taper.

3.  On the pendant, go to DATA, Registers and set R\[4\] to 0.

4.  Turn the pendant off and press START.

##### 7.5 Emptying the reject tray

The tray holds 5 books. You can empty it at any time, with the robot running.

1.  Open the tray door on the north side.

2.  Take out all the books. Do not leave any behind, the count starts again from 0.

3.  Push the tray back in and shut the door.

4.  Press TRAY EMPTY on OP-2. If the robot had stopped on alarm 3, press RESET and START.

#### 8 Alarms and recovery

##### 8.1 User alarms

User alarms stop the program where it is. The text shows on OP-2 and on the pendant. Fix the cause, then press RESET and START, and the program carries on from that point.

Table 8-1 User alarms

| **No.** | **Message**                 | **What happened**                                                       | **What to do**                                                                                               |
|---------|-----------------------------|-------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| 1       | NO BOOK PICKED              | 2 tries at the stop without vacuum                                      | Square the book against the stop. Look for a torn cup or a warped cover. RESET, START. The robot tries again |
| 2       | BOOK DROPPED                | Vacuum was lost between CV-21 and the carton. The book is not counted   | See 8.2                                                                                                      |
| 3       | REJECT TRAY FULL            | The tray has its full count and another reject is on the gripper        | Empty the tray, see 7.5                                                                                      |
| 4       | STYLE NOT VALID             | PLC sent a style number the robot does not have                         | Pick the job again on OP-2, then RESET, START. If it comes back call Controls                                |
| 5       | CARTON QTY OVER LAYER LIMIT | Quantity needs more layers than Table 5-2 allows. Checked at job change | Line lead corrects the quantity in the job, then RESET, START                                                |

##### 8.2 Dropped book

1.  Go into the cell as in 3.3.

2.  Find the book. If it fell in the carton crooked, take it out.

3.  Check the cover. Damaged books go to the bindery desk, with the order slip.

4.  Put a good book back on CV-21 before the scanner.

5.  Come out, reset the gate, press RESET and START. The robot waits for the next book.

##### 8.3 Other stops

Table 8-2 Common controller alarms

| **Alarm**                         | **Usual cause**                                 | **What to do**                                                          |
|-----------------------------------|-------------------------------------------------|-------------------------------------------------------------------------|
| SRVO-001, SRVO-002                | E-stop pressed on the operator panel or pendant | Release it, RESET, START                                                |
| SRVO-004                          | Gate opened                                     | Shut the gate, GATE RESET, RESET, START                                 |
| SRVO-050                          | Collision detected                              | Do not restart. Call Maintenance, see 9.4                               |
| SRVO-402 (No.2)                   | Tray door opened with the robot over the tray   | Shut the door, RESET, START                                             |
| PRIO-230 and other network alarms | EtherNet/IP connection to PLC-02 lost           | Check that PLC-02 is in RUN, then RESET. If it comes back call Controls |

#### 9 Maintenance

##### 9.1 Preventive maintenance

Table 9-1 PM schedule

| **How often**  | **Task**                                                                     | **Who**              |
|----------------|------------------------------------------------------------------------------|----------------------|
| Every shift    | Wipe the cups. Look for tears                                                | Packer               |
| Monthly        | Clean the vacuum filter. Check hoses and the cable dress on the arm          | Maintenance          |
| Monthly        | Check CV-21 belt tracking and the pick stop                                  | Maintenance          |
| Every 3 months | Change all vacuum cups, see 9.2                                              | Maintenance          |
| Every 6 months | Clean the controller fan filter. Check the gripper bolts                     | Maintenance          |
| Yearly         | Change the robot arm batteries with the controller on                        | Maintenance          |
| Yearly         | Safety check: gate, tray door, E-stops, DCS zones 1 and 2, signature numbers | Safety with Controls |

##### 9.2 Changing the vacuum cups

1.  Press CYCLE STOP and wait for home. Lock out as in SAF-LO-02.

2.  Set the platform ladder beside the robot and pull off the four cups.

3.  Push on four new cups, stock no. 40-0922. Change all four together.

4.  Take the ladder out, take off the locks and reset the gate.

5.  Run 10 books and watch for alarm 1.

##### 9.3 Spares

Table 9-2 Spares kept on the shelf

| **Stock no.** | **Item**               | **Keep** |
|---------------|------------------------|----------|
| 40-0922       | Vacuum cup, 50 mm flat | 8        |
| 40-0310       | Vacuum filter element  | 4        |
| 31-0417       | Vacuum switch          | 1        |
| 31-0622       | Photo-eye, pick stop   | 1        |
| 12-0108       | Robot arm battery set  | 1        |

##### 9.4 After a collision

1.  Lock out. Check the gripper plate, bolts and cups.

2.  Jog each joint to its zero mark in T1 and check that the marks line up. If they do not, stop and call Robotics Engineering.

3.  Check UTOOL 1 against the pointer at the pick stop corner. More than 1 mm off means the gripper has moved.

4.  Run 5 cartons at 30% override before going back to full speed.

## Jacob\_pad\_station\_email.eml

[Open the file](inputs/Jacob_pad_station_email.eml) · email, 4 KB

```
From: Jacob Ivanova <jivanova@mockingbirdyearbooks.com>
To: Randy Schultz <rschultz@mockingbirdyearbooks.com>
Cc: Russell Ryan <rryan@mockingbirdyearbooks.com>, Steven Romero <sromero@mockingbirdyearbooks.com>
Date: Thu, 12 Nov 2026 15:07:44 -0600
Subject: Cell 2 pad station and padded covers, how it works for the crew

Randy,

Here's everything I'd tell a new packer about the pads, plus the bits that aren't obvious from the programs. Programs and registers are printed from today.

PAD STATION
- When a carton has its full count the robot goes to the magazine, comes down slowly until the cups seal on the top pad, pulls it up past the peel fingers (they stop it picking two), and lays it on the books. Then the carton gets released to the taper as before. One pad per carton.
- Size 8 and both size 9s get a pad. Size 7 doesn't, the C-7 carton has a double top flap. It's set by the job, the PLC turns on DI[110]. There's a Pads On/Off button on the job screen of OP-2 too, that's for the supervisor.
- Two pad sizes. P-8 is 17 1/4 x 10 3/4 in, stock 22-0418, for C-8 cartons. P-9 is 18 1/2 x 12 in, stock 22-0419, for C-9, plain and padded. At a job change between size 8 and size 9 you have to change the pads and move the two guides in the drawer to the P-8 or P-9 marks. The guides keep either size centered so the robot doesn't care.
- Full is about 200 pads. Don't load over the red line on the guide.
- Amber light on the drawer = about 25 pads left. That's a sensor into the PLC, the robot doesn't see it. Robot keeps going until it's really empty.
- To load: wait for the green lamp on the drawer (robot is clear), pull the drawer all the way out, load pads smooth side up, square them against the guides, push the drawer shut till it clicks. You do not have to stop the cell. If the robot wants a pad while the drawer is open it stops with alarm 8.
- If you pull the drawer while the robot is in there the robot drops out hard on SRVO-402. Shut the drawer, RESET, START, it carries on.

ALARM 7, NO PAD PICKED
It tried twice. Nearly always empty, or pads stuck together, or wrong way up (rough side won't seal). Load or fan the pads, shut the drawer, RESET, START, and it tries again. If there are no pads in the building, supervisor turns Pads Off on OP-2, then RESET, START, and the robot skips the pad and releases the carton.

ALARM 8, PAD DRAWER OPEN
Push it shut, RESET, START.

ALARM 6, CARTON FLAP IN THE WAY
PE-27 looks across the top of the carton. Robot waits 2 seconds in case the flap is just settling, then alarms. It is still holding a book over CV-21 when this happens, leave the book where it is, vacuum stays on. Go in by the gate the normal way, fold the flap out, check PE-27 isn't just dusty, come out, shut and reset the gate, RESET, START. It looks at the flaps again before it moves.

PADDED COVERS (style 4)
Trim is the same as size 9, but the cover is foam under vinyl so the cups need longer to pull down and we place slower. It goes in a C-9, two piles, spines turned every layer. 15 to 38 mm thick. Heaviest one we have is 2.7 kg, that's what payload 2 is set for now. Usually 8 to a carton on weight.

MAINTENANCE, from Russell
- Monthly: wipe PE-27 and its reflector, clean the peel fingers and check none are bent. PE-27 spare is stock 31-0655, peel finger set is 45-0210, keep one of each.
- Cup change: one person, about 20 minutes now with MNT_POS. Run it from the pendant in T1, it homes first and then swings the gripper round to the gate. Then lock out same as any other work in the cell. All six cups get changed together. After that run 10 books and watch alarm 1.

Jacob

Jacob Ivanova
Controls Technician, Mockingbird Yearbooks
```

## RB02\_TP\_programs\_2026-11-12.txt

[Open the file](inputs/RB02_TP_programs_2026-11-12.txt) · text, 17 KB

```
****************************************************************
  MOCKINGBIRD YEARBOOKS  -  RB-02  CELL 2 CARTON PACK
  All TP programs, ASCII (.LS), joined into one file
  Saved 12-NOV-26 14:20   J. Ivanova
  M-10iD/12   R-30iB Plus   V9.40P/21
****************************************************************

-------------------- MAIN.LS --------------------
/PROG  MAIN
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "CELL2 CTN PACK";
PROG_SIZE	= 1479;
CREATE		= DATE 24-06-11  TIME 09:14:22;
MODIFIED	= DATE 26-10-08  TIME 16:22:40;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 52;
MEMORY_SIZE	= 1871;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !CELL 2 CARTON PACK ;
   2:  !STARTED BY PLC THROUGH UOP ;
   3:  UFRAME_NUM=1 ;
   4:  UTOOL_NUM=1 ;
   5:  CALL GO_HOME ;
   6:   ;
   7:  LBL[10:NEW JOB] ;
   8:  CALL SET_STYL ;
   9:   ;
  10:  LBL[20:NEXT BOOK] ;
  11:  IF DI[108:CYCLE STOP REQ]=ON,JMP LBL[90] ;
  12:  IF DI[107:JOB CHANGE REQ]=ON AND R[4:BOOKS IN CTN]=0,JMP LBL[10] ;
  13:  IF R[4:BOOKS IN CTN]>0,JMP LBL[25] ;
  14:  !QTY COMES WITH EVERY CARTON ;
  15:  IF GI[3:CARTON QTY]=0,JMP LBL[20] ;
  16:  R[3:BOOKS PER CTN]=GI[3:CARTON QTY] ;
  17:  R[5:LAYER]=R[3:BOOKS PER CTN]+1 ;
  18:  R[5:LAYER]=R[5:LAYER] DIV 2 ;
  19:  IF R[5:LAYER]<=R[25:MAX LAYERS],JMP LBL[25] ;
  20:  UALM[5] ;
  21:  JMP LBL[20] ;
  22:   ;
  23:  LBL[25:WAIT FOR BOOK] ;
  24:  IF DI[101:BOOK AT PICK]=ON,JMP LBL[30] ;
  25:  WAIT    .10(sec) ;
  26:  JMP LBL[20] ;
  27:   ;
  28:  LBL[30:PICK] ;
  29:  !STORE SCAN RESULT BEFORE PICK ;
  30:  R[13:GOOD BOOK]=0 ;
  31:  IF (DI[102:BOOK GOOD]=ON),R[13:GOOD BOOK]=(1) ;
  32:  CALL PK_CONV ;
  33:  IF R[13:GOOD BOOK]=0,JMP LBL[40] ;
  34:  CALL PL_CTN ;
  35:  IF R[4:BOOKS IN CTN]<R[3:BOOKS PER CTN],JMP LBL[20] ;
  36:   ;
  37:  !CARTON COMPLETE ;
  38:  IF DI[110:PAD REQUIRED]=ON,CALL PAD_TOP ;
  39:  DO[104:CARTON FULL]=ON ;
  40:  WAIT DI[103:CARTON IN POS]=OFF ;
  41:  DO[104:CARTON FULL]=OFF ;
  42:  R[4:BOOKS IN CTN]=0 ;
  43:  GO[1:BOOKS IN CTN]=R[4:BOOKS IN CTN] ;
  44:  JMP LBL[20] ;
  45:   ;
  46:  LBL[40:REJECT] ;
  47:  CALL PL_REJ ;
  48:  JMP LBL[20] ;
  49:   ;
  50:  LBL[90:CYCLE STOP] ;
  51:  !COUNT IN R[4] IS KEPT ;
  52:  CALL GO_HOME ;
/POS
/END

-------------------- SET_STYL.LS --------------------
/PROG  SET_STYL
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "STYLE SETTINGS";
PROG_SIZE	= 1411;
CREATE		= DATE 24-06-12  TIME 10:02:51;
MODIFIED	= DATE 26-09-15  TIME 11:37:18;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 55;
MEMORY_SIZE	= 1803;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !READ JOB FROM PLC ;
   2:  LBL[10:READ JOB] ;
   3:  R[1:STYLE]=GI[1:STYLE NO] ;
   4:  R[2:BOOK THICK MM]=GI[2:THICK X0.1MM]/10 ;
   5:  SELECT R[1:STYLE]=1,JMP LBL[1]
    :         =2,JMP LBL[2]
    :         =3,JMP LBL[3]
    :         =4,JMP LBL[4]
    :         ELSE,JMP LBL[99] ;
   6:   ;
   7:  LBL[1:SIZE 7] ;
   8:  R[21:PILE SPACING]=205 ;
   9:  R[22:VAC DWELL]=.15 ;
  10:  R[23:PLACE SPEED]=400 ;
  11:  R[24:TURN EVERY N]=2 ;
  12:  R[25:MAX LAYERS]=12 ;
  13:  R[26:RELEASE GAP]=3 ;
  14:  R[27:BOOK CENTER X]=137 ;
  15:  JMP LBL[50] ;
  16:   ;
  17:  LBL[2:SIZE 8] ;
  18:  R[21:PILE SPACING]=224 ;
  19:  R[22:VAC DWELL]=.15 ;
  20:  R[23:PLACE SPEED]=400 ;
  21:  R[24:TURN EVERY N]=1 ;
  22:  R[25:MAX LAYERS]=8 ;
  23:  R[26:RELEASE GAP]=3 ;
  24:  R[27:BOOK CENTER X]=143 ;
  25:  JMP LBL[50] ;
  26:   ;
  27:  LBL[3:SIZE 9] ;
  28:  R[21:PILE SPACING]=237 ;
  29:  R[22:VAC DWELL]=.2 ;
  30:  R[23:PLACE SPEED]=350 ;
  31:  R[24:TURN EVERY N]=1 ;
  32:  R[25:MAX LAYERS]=6 ;
  33:  R[26:RELEASE GAP]=3 ;
  34:  R[27:BOOK CENTER X]=156 ;
  35:  JMP LBL[50] ;
  36:   ;
  37:  LBL[4:SIZE 9 PADDED] ;
  38:  R[21:PILE SPACING]=243 ;
  39:  R[22:VAC DWELL]=.45 ;
  40:  R[23:PLACE SPEED]=250 ;
  41:  R[24:TURN EVERY N]=1 ;
  42:  R[25:MAX LAYERS]=5 ;
  43:  R[26:RELEASE GAP]=1 ;
  44:  R[27:BOOK CENTER X]=156 ;
  45:  JMP LBL[50] ;
  46:   ;
  47:  LBL[50:JOB ACCEPTED] ;
  48:  DO[107:JOB ACCEPTED]=ON ;
  49:  WAIT DI[107:JOB CHANGE REQ]=OFF ;
  50:  DO[107:JOB ACCEPTED]=OFF ;
  51:  END ;
  52:   ;
  53:  LBL[99:BAD STYLE] ;
  54:  UALM[4] ;
  55:  JMP LBL[10] ;
/POS
/END

-------------------- PK_CONV.LS --------------------
/PROG  PK_CONV
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "PICK BOOK";
PROG_SIZE	= 1315;
CREATE		= DATE 24-06-12  TIME 13:40:09;
MODIFIED	= DATE 26-08-11  TIME 07:22:35;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 32;
MEMORY_SIZE	= 1707;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !PICK BOOK AT STOP, CV-21 ;
   2:  UFRAME_NUM=1 ;
   3:  UTOOL_NUM=1 ;
   4:  PAYLOAD[1] ;
   5:  DO[101:ROBOT AT HOME]=OFF ;
   6:  R[10:PICK TRY CNT]=0 ;
   7:  PR[2:PICK OFFSET]=PR[9:ZERO] ;
   8:  PR[2,1:PICK OFFSET]=R[27:BOOK CENTER X] ;
   9:  PR[2,2:PICK OFFSET]=R[21:PILE SPACING]/2 ;
  10:  PR[2,3:PICK OFFSET]=R[2:BOOK THICK MM] ;
  11:   ;
  12:  LBL[1:TRY PICK] ;
  13:J P[1:ABOVE PICK] 100% CNT50    ;
  14:  DO[102:CLEAR OF PICK]=OFF ;
  15:L P[2:PICK CORNER] 500mm/sec FINE Offset,PR[2:PICK OFFSET]    ;
  16:  CALL VAC_ON ;
  17:  IF RI[1:VACUUM OK]=ON,JMP LBL[5] ;
  18:   ;
  19:  !NO VACUUM ;
  20:  CALL VAC_OFF ;
  21:L P[1:ABOVE PICK] 500mm/sec FINE    ;
  22:  R[10:PICK TRY CNT]=R[10:PICK TRY CNT]+1 ;
  23:  IF R[10:PICK TRY CNT]<R[11:PICK TRIES MAX],JMP LBL[1] ;
  24:  UALM[1] ;
  25:  R[10:PICK TRY CNT]=0 ;
  26:  JMP LBL[1] ;
  27:   ;
  28:  LBL[5:GOT BOOK] ;
  29:  PAYLOAD[2] ;
  30:L P[1:ABOVE PICK] 1000mm/sec CNT50    ;
  31:  DO[102:CLEAR OF PICK]=ON ;
  32:  DO[105:BOOK PICKED]=PULSE,0.5sec ;
/POS
P[1:"ABOVE PICK"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   148.200  mm,	Y =   116.400  mm,	Z =   240.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2:"PICK CORNER"]{
   GP1:
	UF : 1, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =     0.000  mm,	Y =     0.000  mm,	Z =     0.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
/END

-------------------- PL_CTN.LS --------------------
/PROG  PL_CTN
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "BOOK TO CARTON";
PROG_SIZE	= 2144;
CREATE		= DATE 24-06-12  TIME 14:55:30;
MODIFIED	= DATE 26-08-25  TIME 14:06:12;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 58;
MEMORY_SIZE	= 2536;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !PLACE GOOD BOOK IN CARTON, CV-22 ;
   2:  UFRAME_NUM=2 ;
   3:  UTOOL_NUM=1 ;
   4:   ;
   5:  LBL[1:CHECK CARTON] ;
   6:  WAIT DI[103:CARTON IN POS]=ON ;
   7:  IF DI[104:FLAPS CLEAR]=ON,JMP LBL[2] ;
   8:  WAIT   2.00(sec) ;
   9:  IF DI[104:FLAPS CLEAR]=ON,JMP LBL[2] ;
  10:  UALM[6] ;
  11:  JMP LBL[1] ;
  12:   ;
  13:  LBL[2:WORK OUT PLACE] ;
  14:  !LAYER COUNTS FROM 0, PILE 0 OR 1 ;
  15:  R[5:LAYER]=R[4:BOOKS IN CTN] DIV 2 ;
  16:  R[6:PILE]=R[4:BOOKS IN CTN] MOD 2 ;
  17:  R[7:PLACE Z]=R[5:LAYER]+1 ;
  18:  R[7:PLACE Z]=R[7:PLACE Z]*R[2:BOOK THICK MM] ;
  19:  PR[3:PLACE OFFSET]=PR[9:ZERO] ;
  20:  PR[3,1:PLACE OFFSET]=R[27:BOOK CENTER X] ;
  21:  PR[3,2:PLACE OFFSET]=(R[6:PILE]+.5)*R[21:PILE SPACING] ;
  22:  PR[3,3:PLACE OFFSET]=R[7:PLACE Z]+R[26:RELEASE GAP] ;
  23:  PR[5:ABOVE OFFSET]=PR[3:PLACE OFFSET] ;
  24:  PR[5,3:ABOVE OFFSET]=420 ;
  25:  !TURN SPINE EVERY N LAYERS ;
  26:  R[14:TURN FLAG]=R[5:LAYER] DIV R[24:TURN EVERY N] ;
  27:  R[14:TURN FLAG]=R[14:TURN FLAG] MOD 2 ;
  28:   ;
  29:  DO[103:CLEAR OF CARTON]=OFF ;
  30:  IF R[14:TURN FLAG]=1,JMP LBL[3] ;
  31:  !SPINES OUT ;
  32:L P[1:CTN SPINE OUT] 1200mm/sec CNT20 Offset,PR[5:ABOVE OFFSET]    ;
  33:  IF RI[1:VACUUM OK]=OFF,JMP LBL[90] ;
  34:L P[1:CTN SPINE OUT] R[23:PLACE SPEED]mm/sec FINE Offset,PR[3:PLACE OFFSET]    ;
  35:  CALL VAC_OFF ;
  36:L P[1:CTN SPINE OUT] 1000mm/sec CNT50 Offset,PR[5:ABOVE OFFSET]    ;
  37:  JMP LBL[4] ;
  38:   ;
  39:  LBL[3:SPINES IN] ;
  40:L P[2:CTN SPINE IN] 1200mm/sec CNT20 Offset,PR[5:ABOVE OFFSET]    ;
  41:  IF RI[1:VACUUM OK]=OFF,JMP LBL[90] ;
  42:L P[2:CTN SPINE IN] R[23:PLACE SPEED]mm/sec FINE Offset,PR[3:PLACE OFFSET]    ;
  43:  CALL VAC_OFF ;
  44:L P[2:CTN SPINE IN] 1000mm/sec CNT50 Offset,PR[5:ABOVE OFFSET]    ;
  45:   ;
  46:  LBL[4:PLACED] ;
  47:  PAYLOAD[1] ;
  48:  R[4:BOOKS IN CTN]=R[4:BOOKS IN CTN]+1 ;
  49:  GO[1:BOOKS IN CTN]=R[4:BOOKS IN CTN] ;
  50:  DO[103:CLEAR OF CARTON]=ON ;
  51:  END ;
  52:   ;
  53:  LBL[90:BOOK DROPPED] ;
  54:  !NOT COUNTED ;
  55:  CALL VAC_OFF ;
  56:  PAYLOAD[1] ;
  57:  DO[103:CLEAR OF CARTON]=ON ;
  58:  UALM[2] ;
/POS
P[1:"CTN SPINE OUT"]{
   GP1:
	UF : 2, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =     0.000  mm,	Y =     0.000  mm,	Z =     0.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2:"CTN SPINE IN"]{
   GP1:
	UF : 2, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =     0.000  mm,	Y =     0.000  mm,	Z =     0.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =   180.000 deg
};
/END

-------------------- PAD_TOP.LS --------------------
/PROG  PAD_TOP
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "TOP PAD";
PROG_SIZE	= 2272;
CREATE		= DATE 26-10-05  TIME 10:12:07;
MODIFIED	= DATE 26-10-20  TIME 13:48:55;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 61;
MEMORY_SIZE	= 2664;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !CHIPBOARD PAD ON TOP OF FULL CARTON ;
   2:  R[31:PAD TRY CNT]=0 ;
   3:   ;
   4:  LBL[1:TRY PAD] ;
   5:  !PADS TURNED OFF ON HMI = SKIP ;
   6:  IF DI[110:PAD REQUIRED]=OFF,JMP LBL[90] ;
   7:  IF DI[109:PAD DRAWER SHUT]=ON,JMP LBL[2] ;
   8:  UALM[8] ;
   9:  JMP LBL[1] ;
  10:   ;
  11:  LBL[2:PICK PAD] ;
  12:  UFRAME_NUM=4 ;
  13:  UTOOL_NUM=1 ;
  14:  PAYLOAD[1] ;
  15:J P[1:ABOVE PADS] 80% CNT20    ;
  16:  DO[109:CLEAR OF PADS]=OFF ;
  17:L P[2:SEARCH START] 500mm/sec FINE    ;
  18:  !SEARCH DOWN UNTIL CUPS SEAL ;
  19:  RO[2:BLOW OFF]=OFF ;
  20:  RO[1:VACUUM ON]=ON ;
  21:  SKIP CONDITION RI[1:VACUUM OK]=ON ;
  22:L P[3:MAGAZINE FLOOR] 60mm/sec FINE Skip,LBL[5]    ;
  23:  WAIT    .30(sec) ;
  24:  !SLOW PULL PAST PEEL FINGERS ;
  25:L P[2:SEARCH START] 150mm/sec FINE    ;
  26:L P[1:ABOVE PADS] 800mm/sec CNT20    ;
  27:  DO[109:CLEAR OF PADS]=ON ;
  28:  IF RI[1:VACUUM OK]=ON,JMP LBL[10] ;
  29:  JMP LBL[6] ;
  30:   ;
  31:  LBL[5:NO PAD FOUND] ;
  32:L P[1:ABOVE PADS] 500mm/sec FINE    ;
  33:  DO[109:CLEAR OF PADS]=ON ;
  34:  LBL[6:COUNT TRY] ;
  35:  CALL VAC_OFF ;
  36:  R[31:PAD TRY CNT]=R[31:PAD TRY CNT]+1 ;
  37:  IF R[31:PAD TRY CNT]<R[32:PAD TRIES MAX],JMP LBL[1] ;
  38:  UALM[7] ;
  39:  R[31:PAD TRY CNT]=0 ;
  40:  JMP LBL[1] ;
  41:   ;
  42:  LBL[10:PLACE PAD] ;
  43:  UFRAME_NUM=2 ;
  44:  !TOP OF BOOKS, ODD COUNT ROUNDS UP ;
  45:  R[5:LAYER]=R[4:BOOKS IN CTN]+1 ;
  46:  R[5:LAYER]=R[5:LAYER] DIV 2 ;
  47:  R[7:PLACE Z]=R[5:LAYER]*R[2:BOOK THICK MM] ;
  48:  PR[3:PLACE OFFSET]=PR[9:ZERO] ;
  49:  PR[3,1:PLACE OFFSET]=R[27:BOOK CENTER X] ;
  50:  PR[3,2:PLACE OFFSET]=R[21:PILE SPACING] ;
  51:  PR[3,3:PLACE OFFSET]=R[7:PLACE Z]+5 ;
  52:  PR[5:ABOVE OFFSET]=PR[3:PLACE OFFSET] ;
  53:  PR[5,3:ABOVE OFFSET]=420 ;
  54:  DO[103:CLEAR OF CARTON]=OFF ;
  55:J P[4:PAD TO CTN] 60% CNT20 Offset,PR[5:ABOVE OFFSET]    ;
  56:L P[4:PAD TO CTN] 400mm/sec FINE Offset,PR[3:PLACE OFFSET]    ;
  57:  CALL VAC_OFF ;
  58:L P[4:PAD TO CTN] 1000mm/sec CNT50 Offset,PR[5:ABOVE OFFSET]    ;
  59:  DO[103:CLEAR OF CARTON]=ON ;
  60:   ;
  61:  LBL[90:DONE] ;
/POS
P[1:"ABOVE PADS"]{
   GP1:
	UF : 4, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   222.500  mm,	Y =   146.100  mm,	Z =   480.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2:"SEARCH START"]{
   GP1:
	UF : 4, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   222.500  mm,	Y =   146.100  mm,	Z =   265.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[3:"MAGAZINE FLOOR"]{
   GP1:
	UF : 4, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   222.500  mm,	Y =   146.100  mm,	Z =     1.500  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[4:"PAD TO CTN"]{
   GP1:
	UF : 2, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =     0.000  mm,	Y =     0.000  mm,	Z =     0.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =    90.000 deg
};
/END

-------------------- PL_REJ.LS --------------------
/PROG  PL_REJ
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "BOOK TO REJECT";
PROG_SIZE	= 1367;
CREATE		= DATE 24-06-13  TIME 08:31:44;
MODIFIED	= DATE 26-02-03  TIME 10:15:02;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 30;
MEMORY_SIZE	= 1759;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !PLACE REJECTED BOOK IN TRAY ;
   2:  UFRAME_NUM=3 ;
   3:  UTOOL_NUM=1 ;
   4:  IF DI[106:TRAY EMPTIED]=OFF,JMP LBL[1] ;
   5:  R[8:TRAY COUNT]=0 ;
   6:  R[15:TRAY STACK MM]=0 ;
   7:   ;
   8:  LBL[1:CHECK TRAY] ;
   9:  WAIT DI[105:TRAY IN PLACE]=ON ;
  10:  IF R[8:TRAY COUNT]<R[9:TRAY MAX],JMP LBL[2] ;
  11:  DO[106:TRAY FULL]=ON ;
  12:  UALM[3] ;
  13:  WAIT DI[106:TRAY EMPTIED]=ON ;
  14:  DO[106:TRAY FULL]=OFF ;
  15:  R[8:TRAY COUNT]=0 ;
  16:  R[15:TRAY STACK MM]=0 ;
  17:  JMP LBL[1] ;
  18:   ;
  19:  LBL[2:PLACE] ;
  20:  PR[3:PLACE OFFSET]=PR[9:ZERO] ;
  21:  PR[3,1:PLACE OFFSET]=R[27:BOOK CENTER X] ;
  22:  PR[3,2:PLACE OFFSET]=R[21:PILE SPACING]/2 ;
  23:  R[15:TRAY STACK MM]=R[15:TRAY STACK MM]+R[2:BOOK THICK MM] ;
  24:  PR[3,3:PLACE OFFSET]=R[15:TRAY STACK MM]+R[26:RELEASE GAP] ;
  25:J P[1:ABOVE TRAY] 80% CNT30    ;
  26:L P[2:TRAY CORNER] R[23:PLACE SPEED]mm/sec FINE Offset,PR[3:PLACE OFFSET]    ;
  27:  CALL VAC_OFF ;
  28:  PAYLOAD[1] ;
  29:L P[1:ABOVE TRAY] 1000mm/sec CNT50    ;
  30:  R[8:TRAY COUNT]=R[8:TRAY COUNT]+1 ;
/POS
P[1:"ABOVE TRAY"]{
   GP1:
	UF : 3, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   150.000  mm,	Y =   118.000  mm,	Z =   460.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =    90.000 deg
};
P[2:"TRAY CORNER"]{
   GP1:
	UF : 3, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =     0.000  mm,	Y =     0.000  mm,	Z =     0.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =    90.000 deg
};
/END

-------------------- VAC_ON.LS --------------------
/PROG  VAC_ON
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "VACUUM ON";
PROG_SIZE	= 476;
CREATE		= DATE 24-06-12  TIME 11:20:16;
MODIFIED	= DATE 26-04-09  TIME 13:05:27;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 3;
MEMORY_SIZE	= 868;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  RO[2:BLOW OFF]=OFF ;
   2:  RO[1:VACUUM ON]=ON ;
   3:  WAIT R[22:VAC DWELL] ;
/POS
/END

-------------------- VAC_OFF.LS --------------------
/PROG  VAC_OFF
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "RELEASE";
PROG_SIZE	= 482;
CREATE		= DATE 24-06-12  TIME 11:24:50;
MODIFIED	= DATE 26-04-09  TIME 13:07:02;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 3;
MEMORY_SIZE	= 874;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  RO[1:VACUUM ON]=OFF ;
   2:  RO[2:BLOW OFF]=PULSE,0.2sec ;
   3:  WAIT    .20(sec) ;
/POS
/END

-------------------- GO_HOME.LS --------------------
/PROG  GO_HOME
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "RETRACT AND HOME";
PROG_SIZE	= 703;
CREATE		= DATE 24-06-11  TIME 15:48:33;
MODIFIED	= DATE 26-10-08  TIME 15:10:19;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 13;
MEMORY_SIZE	= 1095;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !UP FIRST, THEN HOME ;
   2:  UFRAME_NUM=0 ;
   3:  UTOOL_NUM=1 ;
   4:  PR[4:RETRACT]=LPOS ;
   5:  IF (PR[4,3:RETRACT]>=700),JMP LBL[1] ;
   6:  PR[4,3:RETRACT]=700 ;
   7:L PR[4:RETRACT] 250mm/sec FINE    ;
   8:  LBL[1:HIGH ENOUGH] ;
   9:J PR[1:HOME] 30% FINE    ;
  10:  DO[102:CLEAR OF PICK]=ON ;
  11:  DO[103:CLEAR OF CARTON]=ON ;
  12:  DO[109:CLEAR OF PADS]=ON ;
  13:  DO[101:ROBOT AT HOME]=ON ;
/POS
/END

-------------------- MNT_POS.LS --------------------
/PROG  MNT_POS
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "GRIPPER TO GATE";
PROG_SIZE	= 531;
CREATE		= DATE 26-04-09  TIME 15:31:12;
MODIFIED	= DATE 26-04-09  TIME 15:52:40;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 5;
MEMORY_SIZE	= 923;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !RUN BY HAND IN T1, FOR CUP CHANGES ;
   2:  CALL GO_HOME ;
   3:  CALL VAC_OFF ;
   4:  DO[101:ROBOT AT HOME]=OFF ;
   5:J PR[8:CUP CHANGE] 20% FINE    ;
/POS
/END
```

## RB02\_registers\_IO\_2026-11-12.txt

[Open the file](inputs/RB02_registers_IO_2026-11-12.txt) · text, 7 KB

```
****************************************************************
  MOCKINGBIRD YEARBOOKS  -  RB-02  CELL 2 CARTON PACK
  Registers, frames, payloads, I/O, user alarms, DCS
  Saved 12-NOV-26 14:26   J. Ivanova
  M-10iD/12   R-30iB Plus   V9.40P/21
****************************************************************

==================== NUMREG.VA ====================
[*NUMREG*]$NUMREG  Storage: CMOS  Access: RW  : ARRAY[200] OF Numeric Reg
    [1] = 3          'STYLE'
    [2] = 22.4       'BOOK THICK MM'
    [3] = 10         'BOOKS PER CTN'
    [4] = 0          'BOOKS IN CTN'
    [5] = 5          'LAYER'
    [6] = 1          'PILE'
    [7] = 112        'PLACE Z'
    [8] = 2          'TRAY COUNT'
    [9] = 8          'TRAY MAX'
    [10] = 0          'PICK TRY CNT'
    [11] = 3          'PICK TRIES MAX'
    [12] = 0          ''
    [13] = 1          'GOOD BOOK'
    [14] = 0          'TURN FLAG'
    [15] = 44.8       'TRAY STACK MM'
    [16] = 0          ''
    [17] = 0          ''
    [18] = 0          ''
    [19] = 0          ''
    [20] = 0          ''
    [21] = 237        'PILE SPACING'
    [22] = 0.2        'VAC DWELL'
    [23] = 350        'PLACE SPEED'
    [24] = 1          'TURN EVERY N'
    [25] = 6          'MAX LAYERS'
    [26] = 3          'RELEASE GAP'
    [27] = 156        'BOOK CENTER X'
    [28] = 0          ''
    [29] = 0          ''
    [30] = 0          ''
    [31] = 0          'PAD TRY CNT'
    [32] = 2          'PAD TRIES MAX'
    [33] = 0          ''
    [34] = 0          ''
    [35] = 0          ''
    [36] = 0          ''
    [37] = 0          ''
    [38] = 0          ''
    [39] = 0          ''
    [40] = 0          ''
    [41] to [200] = 0, no comment

==================== POSREG.VA ====================
[*POSREG*]$POSREG  Storage: CMOS  Access: RW  : ARRAY[1,100] OF Position Reg
    [1,1] =   'HOME'
  Group: 1
    J1 =    0.000 deg   J2 =  -20.000 deg   J3 =   10.000 deg
    J4 =    0.000 deg   J5 =  -80.000 deg   J6 =    0.000 deg
    [1,2] =   'PICK OFFSET'
  Group: 1
    X =   156.000   Y =   118.500   Z =    22.400
    W =     0.000   P =     0.000   R =     0.000
    [1,3] =   'PLACE OFFSET'
  Group: 1
    X =   156.000   Y =   237.000   Z =   117.000
    W =     0.000   P =     0.000   R =     0.000
    [1,4] =   'RETRACT'
  Group: 1
    X =   812.400   Y =  -298.700   Z =   700.000
    W =   180.000   P =     0.000   R =   -90.000
    [1,5] =   'ABOVE OFFSET'
  Group: 1
    X =   156.000   Y =   237.000   Z =   420.000
    W =     0.000   P =     0.000   R =     0.000
    [1,6] =   ''   Uninitialized
    [1,7] =   ''   Uninitialized
    [1,8] =   'CUP CHANGE'
  Group: 1
    J1 =   62.000 deg   J2 =   15.000 deg   J3 =  -12.000 deg
    J4 =    0.000 deg   J5 =  -45.000 deg   J6 =   90.000 deg
    [1,9] =   'ZERO'
  Group: 1
    X =     0.000   Y =     0.000   Z =     0.000
    W =     0.000   P =     0.000   R =     0.000
    [1,10] to [1,100]   Uninitialized

==================== FRAMES ====================
TOOL FRAME                 X         Y         Z        W        P        R   Comment
   1                        0.0       0.0     204.5       0.0       0.0       0.0   BOOK GRIPPER
   2                        0.0       0.0     150.0       0.0       0.0       0.0   POINTER
   3 to 10              all zero

USER FRAME                 X         Y         Z        W        P        R   Comment
   1                      781.6     246.3     148.9       0.0       0.0       0.2   PICK CV-21
   2                      702.8    -561.5      51.7       0.0       0.0      -0.1   CARTON CV-22
   3                     -165.2     806.4      22.5       0.0       0.0       0.0   REJECT TRAY
   4                     -378.4   -1103.0      35.2       0.0       0.0       0.3   PAD MAGAZINE
   5 to 9               all zero

==================== PAYLOAD SCHEDULES ====================
 No  PAYLOAD[kg]   X[cm]    Y[cm]    Z[cm]   Ix     Iy     Iz [kgfcms^2]  Comment
  1      4.70       0.0      0.8     11.6   0.31   0.44   0.39           GRIPPER EMPTY
  2      7.40       0.0      0.5     16.2   0.88   1.12   0.97           GRIPPER + BOOK
  3 to 10: not set

==================== IOSTATE / IOCONFIG ====================
EtherNet/IP adapter, connection 1, PLC-02.  Rack 89, slot 1
  DI[101]  OFF   BOOK AT PICK
  DI[102]  OFF   BOOK GOOD
  DI[103]  ON    CARTON IN POS
  DI[104]  ON    FLAPS CLEAR
  DI[105]  ON    TRAY IN PLACE
  DI[106]  OFF   TRAY EMPTIED
  DI[107]  OFF   JOB CHANGE REQ
  DI[108]  OFF   CYCLE STOP REQ
  DI[109]  ON    PAD DRAWER SHUT
  DI[110]  ON    PAD REQUIRED
  DI[111]  OFF   
  DI[112]  OFF   
  DO[101]  ON    ROBOT AT HOME
  DO[102]  ON    CLEAR OF PICK
  DO[103]  ON    CLEAR OF CARTON
  DO[104]  OFF   CARTON FULL
  DO[105]  OFF   BOOK PICKED
  DO[106]  OFF   TRAY FULL
  DO[107]  OFF   JOB ACCEPTED
  DO[108]  OFF   
  DO[109]  ON    CLEAR OF PADS
  DO[110]  OFF   
  DO[111]  OFF   
  DO[112]  OFF   
  GI[1]  = 3      STYLE NO          (DI[121-124], 4 bits)
  GI[2]  = 224    THICK X0.1MM      (DI[125-134], 10 bits)
  GI[3]  = 10     CARTON QTY        (DI[135-140], 6 bits)
  GO[1]  = 0      BOOKS IN CTN      (DO[121-126], 6 bits)
  RI[1]  OFF  VACUUM OK
  RI[2]  OFF
  RI[3]  OFF
  RO[1]  OFF  VACUUM ON
  RO[2]  OFF  BLOW OFF
  RO[3]  OFF
  UOP: UI[1-18] / UO[1-20] mapped to PLC, full (UOP auto)

==================== USER ALARMS  $UALRM_MSG ====================
  [1] = 'NO BOOK PICKED              '   severity STOP.L
  [2] = 'BOOK DROPPED                '   severity STOP.L
  [3] = 'REJECT TRAY FULL            '   severity STOP.L
  [4] = 'STYLE NOT VALID             '   severity STOP.L
  [5] = 'CARTON QTY OVER LAYER LIMIT '   severity STOP.L
  [6] = 'CARTON FLAP IN THE WAY      '   severity STOP.L
  [7] = 'NO PAD PICKED               '   severity STOP.L
  [8] = 'PAD DRAWER OPEN             '   severity STOP.L
  [9] = '                            '   severity STOP.L
  [10] = '                            '   severity STOP.L

==================== DCS VERIFY (extract) ====================
 Cartesian position check, world frame, mm
  No  Status  Mode                          Pos 1 X/Y/Z            Pos 2 X/Y/Z          Stop type        Disabling input
   1  ON      Working zone (Diagonal)       -700 / -1200 / -200    1350 / 1250 / 1900   Power-off stop   ---
   2  ON      Restricted zone (Diagonal)    -450 /   650 /    0     250 / 1250 /  800   Power-off stop   SPI[2] TRAY DOOR SHUT
   3  ON      Restricted zone (Diagonal)    -450 / -1200 /    0     150 / -650 /  700   Power-off stop   SPI[3] PAD DRAWER SHUT
   4-32 off
 Safe I/O   SPI[1] GATE SHUT   SPI[2] TRAY DOOR SHUT   SPI[3] PAD DRAWER SHUT
 Signature number                      Set
   Total           1847203961          08-OCT-26 14:52
   Base             906115274          11-JUN-24 16:40
   Pos./Speed      2310874455          08-OCT-26 14:52
   I/O connect     1129640387          08-OCT-26 14:52
```

## SCR-26-07\_pad\_drawer\_DCS.pdf

[Open the file](inputs/SCR-26-07_pad_drawer_DCS.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SCR-26-07   Cell 2 pad drawer zone   Form SF-12 rev 3
Page 1 of 2
Mockingbird Yearbooks, Dallas TX
Safety Change Record
Record no.
SCR-26-07
Equipment
RB-02, Cell 2 carton pack, FANUC M-10iD/12, R-30iB Plus
Date of change
October 8, 2026
Requested by
Jacob Ivanova, Controls
Safety review
Silvia Stallworth, Safety Coordinator
Change log
C2-050, C2-051
1. What is changing and why
A pad magazine (PM-29) is added inside the south fence. Its drawer slides out through the fence so the packer can load
pads from outside while the robot keeps packing. With the drawer out, a hand can reach into the space where the robot
picks pads. DCS zone 3 keeps the robot and gripper out of that space whenever the drawer is not fully shut.
2. DCS Cartesian position check, world frame (mm)
No.
Mode
Pos 1 X / Y / Z
Pos 2 X / Y / Z
Stop type
Disabling input
Change
1
Working zone
(Diagonal)
-700 / -1200 / -200
1350 / 1250 /
1900
Power-off
stop
none
No change
2
Restricted zone
(Diagonal)
-450 / 650 / 0
250 / 1250 / 800
Power-off
stop
SPI[2] Tray door
shut
No change
3
Restricted zone
(Diagonal)
-450 / -1200 / 0
150 / -650 / 700
Power-off
stop
SPI[3] Pad drawer
shut
NEW
SPI[3] comes from the dual-channel coded switch SS-29 on the drawer, over the safety connection from PLC-02. Drawer
shut = input on = zone 3 off. The gate switch and the E-stop circuit were not touched.
3. DCS signature numbers
Signature
Before
After
Set
Total
1390557218
1847203961
08-OCT-26 14:52
Base
906115274
906115274
no change (11-JUN-24)
Pos./Speed
1775320946
2310874455
08-OCT-26 14:52
I/O connect
604718832
1129640387
08-OCT-26 14:52

--- page 2 of 2 ---
SCR-26-07   Cell 2 pad drawer zone   Form SF-12 rev 3
Page 2 of 2
4. Tests after the change
No.
Test
Expected
Result
1
T1, jog gripper toward the open drawer
from above
Power-off stop before the gripper enters
zone 3, SRVO-402 DCS Cart. pos. limit
(No.3)
Pass, stopped 31 mm
outside
2
T1, same from the side (from CV-22)
Same
Pass
3
AUTO, robot in zone 3 picking a pad,
drawer pulled open
Power-off stop at once, SRVO-402 (No.3)
Pass, 3 of 3
4
AUTO, robot packing at the carton,
drawer opened and shut
Robot keeps running
Pass, 5 of 5
5
AUTO, drawer open when a pad is
called for
Robot does not go to the magazine, user
alarm 8 PAD DRAWER OPEN
Pass
6
One channel of SS-29 disconnected
PLC-02 reports channel fault, SPI[3] stays
off
Pass
7
Recover from test 3: shut drawer,
RESET, START
Robot carries on from where it stopped
Pass
8
Gate, tray door and all 4 E-stops
All stop the robot
Pass
5. Instructions and conditions
a) Green lamp on the drawer is lit when the robot is clear of the pads. Packers open the drawer only with the lamp lit. The
lamp is a convenience. Zone 3 is the protection.
b) The signature numbers in section 3 go in the cell manual. If the numbers on the pendant do not match the manual, the
cell does not run until Safety has looked at it.
c) SS-29 and zone 3 are added to the yearly safety check (tests 3 and 6).
6. Sign-off
Role
Name
Signature
Date
Made and tested by
Jacob Ivanova
J. Ivanova
10/08/2026
Safety review
Silvia Stallworth
Silvia Stallworth
10/08/2026
Plant engineering
Randy Schultz
R. Schultz
10/09/2026
```
