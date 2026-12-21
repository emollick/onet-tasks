# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NP-021\_Rev1\_closet\_switch\_replacement.docx

[Open the file](output/NP-021_Rev1_closet_switch_replacement.docx) · Word document, 372 KB

#### NP-021 Replacing 2960-X closet switches with Catalyst 9200L

[TABLE]

[TABLE]

##### How to use this procedure

- **On the bench:** Section 5 and the site card for the closet.

- **At the school:** Sections 6 to 9, the site card, the tables in Attachment B, and one blank sign-off sheet.

- Commands are in this typeface. Type them exactly and press Enter.

- Anything in **\<CAPITALS\>** is for you to fill in, without the \< \> marks. **\<HOSTNAME\>** comes from the site card. **\<PORT\>** is a port such as gi1/0/44. **\<DATE\>** is today, as 2026-09-28.

- On the phone, give the step number: “I am at 6.43.”

##### What is where

| **Section**                 | **Page**                           |
|-----------------------------|------------------------------------|
| 1 Purpose and scope         | [2](#purpose-and-scope)            |
| 2 People and notice         | [2](#people-and-notice)            |
| 3 Tools, parts and files    | [3](#tools-parts-and-files)        |
| 4 Safety and cautions       | [4](#safety-and-cautions)          |
| 5 Work before the visit     | [5](#work-before-the-visit)        |
| 6 On-site procedure         | [10](#on-site-procedure)           |
| 7 Checks                    | [15](#checks)                      |
| 8 Back-out                  | [16](#back-out)                    |
| 9 Troubleshooting           | [18](#troubleshooting)             |
| 10 Records                  | [20](#records)                     |
| Attachment A Site data      | [21](#attachment-a-site-data)      |
| Attachment B Port tables    | [36](#attachment-b-port-tables)    |
| Attachment C Sign-off sheet | [38](#attachment-c-sign-off-sheet) |

#### 1 Purpose and scope

This procedure replaces a Cisco 2960-X closet switch with a Catalyst 9200L. The new switch goes in the same rack space and takes the same name, address and patch cords. The work covers the bench at the office, one evening at the school, the checks, and going back to the old switch if needed.

**It covers** the 14 closets in Attachment A, September 28 to October 21, 2026. Twelve have one switch. Two have a stack of two: FIN-HS-IDF1 and COR-K12-IDF1.

**It does not cover:**

- FIN-ES-IDF1, which was done in the pilot on September 10.

- The main (MDF) switches at each school. Do not move or unplug anything on them.

- Changes to the config files. They are final. The only settings you type are the ones written in these steps.

- Wiping the old switches when they come back to the office.

#### 2 People and notice

| **Who**          | **Role**                | **Phone**    | **When**                                                             |
|------------------|-------------------------|--------------|----------------------------------------------------------------------|
| Hector Henderson | Install crew            | 915-555-0126 | Every closet                                                         |
| Danielle Medina  | Install crew            | 915-555-0127 | Every closet                                                         |
| Elizabeth Ortega | Director                | 915-555-0112 | Any stop or back-out. Any check you want to leave failed.            |
| Adaeze Lopez     | Network Architect       | 915-555-0118 | Anything in Section 9 that says call. On call every install evening. |
| Laura Peterson   | Finlay campus contact   | 915-555-0151 | Both Finlay schools. Has keys until 9 pm.                            |
| Olga Andrews     | Acala campus contact    | 915-555-0162 | Both Acala schools                                                   |
| Virginia Shaw    | Cornudas campus contact | 915-555-0173 | Cornudas School                                                      |
| Deborah Johnston | Lasca campus contact    | 915-555-0184 | Lasca School. Runs the after-school program until 5:15.              |

##### Notice

| **When**                                          | **What**                                                                                                       | **Who** |
|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------|---------|
| Two school days before. Date is on the site card. | Email the campus contact, through the district office. Use the wording below.                                  | Hector  |
| The school day before                             | Call the campus contact. Confirm the time, the cell phone and that there is no public event.                   | Hector  |
| On the evening, before the cut                    | Tell the front office and everyone in the affected rooms. Ring the campus contact’s cell phone (6.21 to 6.23). | Both    |

[TABLE]

Take the room names from the port descriptions in the closet’s config file. Where the file gives only jack numbers, ask the campus contact for the rooms.

Work is Monday to Thursday, 4:30 to 8:30 pm only. If there is a public event in the building, the closet moves to another evening. Elizabeth sets the new date.

#### 3 Tools, parts and files

##### Pack for every closet

[TABLE]

##### Extra for some closets

[TABLE]

##### Stock for all 14 closets

| **Item**                                       | **Count** |
|------------------------------------------------|-----------|
| C9200L-48P-4G-E switches                       | 9         |
| C9200L-24P-4G-E switches                       | 7         |
| GLC-SX-MMD SFP (multimode)                     | 15        |
| GLC-LH-SMD SFP (single-mode, FIN-HS-IDF3 only) | 1         |
| C9200L-STACK-KIT, two for each stack           | 4         |

##### Files

[TABLE]

#### 4 Safety and cautions

##### What can hurt someone

- **911.** Every desk phone on the switch goes dead, and 911 with it. Tell people before the cut. Make sure the campus contact has a working cell phone. Dial 933 afterward.

- **Power.** Unplug the power cord from a switch before you touch its ground wire, its screws or anything on the back.

- **Fiber.** The light is invisible and can hurt your eyes. Never look into a fiber end or an SFP. Cap loose ends.

- **Lifting and ladders.** One tech holds the switch while the other works the screws. At ACA-ES-IDF2 the cabinet is above a door: block the door, and one tech stays at the foot of the ladder and takes the switch.

- **Dust.** Glasses and masks on at FIN-HS-IDF2 before you blow out the cabinet.

##### What can take a school down, or keep it down

- **Wrong fiber cage.** The numbers changed. Go by the site card, not by the old port number (6.43).

- **“Yes” at the Save question.** It wipes the config you just loaded. The answer is no (5.25).

- **Emailed config files.** They have the passwords taken out. Only load files from the share (5.2).

- **Two switches with one address.** Never plug a loaded switch into the office network. Never have the old and new switch connected at the same time.

- **Stack power before stack cables.** The cables go on first, every time (6.34).

- **The MDF.** Other closets hang off it. Leave it alone.

- **Little desktop switches in classrooms.** The new switch shuts down any room port with one of these on it (9.11).

#### 5 Work before the visit

Do this at the office and finish it by the working day before the visit.

| **Stage**                           | **One switch** | **Stack of two**   |
|-------------------------------------|----------------|--------------------|
| 5A Files and box                    | 10 min         | 10 min             |
| 5B First power-up                   | 12 min         | 24 min             |
| 5C Copy and check software          | 8 min          | 16 min             |
| 5D Install software                 | 16 min         | 32 min             |
| 5E, 5F, 5G Config, stack, key, save | 14 min         | 53 min             |
| **Total**                           | **1 hour**     | **2 hours 15 min** |

5B to 5G are Ryan’s bench times: 50 minutes for one switch, and two singles plus 25 minutes for a stack. 5A is an estimate.

###### Stage 5A Get the files and the box (about 10 min)

[TABLE]

###### Stage 5B First power-up (12 min)

[TABLE]

###### Stage 5C Copy the new software and check it (8 min)

[TABLE]

###### Stage 5D Install the new software (16 min)

[TABLE]

###### Stage 5E Load the config, one switch (with Stage 5G, 14 min)

[TABLE]

###### Stage 5F Build the stack (stack closets only; with Stage 5G, 53 min)

**FIN-HS-IDF1:** Ryan and Danielle built this stack on September 14. Do not renumber it or load it again. Do Stage 5A, then 5.32 to 5.38, then go to 5.44 and carry on. Skip 5.52 to 5.54; the key is already made. Allow about 35 minutes.

[TABLE]

###### Stage 5G Check, make the SSH key, save and pack (every closet)

[TABLE]

#### 6 On-site procedure

Both of you are at the school for the whole evening. One reads the step, the other does it. These are the planned start times.

| **Stage**                    | **One switch** | **One switch, Lasca** | **Stack of two** |
|------------------------------|----------------|-----------------------|------------------|
| 6A Look, capture and label   | 4:30           | 4:30                  | 3:45             |
| 6B Tell people               | 4:55           | 5:15                  | 4:30             |
| 6C Old out, new in (the cut) | 5:00           | 5:20                  | 4:40             |
| 6D Start up, uplink          | 5:20           | 5:40                  | 5:15             |
| 6E Patch cords               | 5:30           | 5:50                  | 5:30             |
| 6F Checks                    | 5:50           | 6:10                  | 6:10             |
| 6G Save and leave            | 6:30           | 6:50                  | 6:55             |
| Out the door                 | 6:45           | 7:05                  | 7:15             |
| **Last time to cut**         | **6:25**       | **6:25**              | **5:25**         |
| **Decide to back out**       | **7:55**       | **7:55**              | **7:40**         |
| **Service back by**          | **8:30**       | **8:30**              | **8:30**         |

- **One switch:** based on the pilot clock. Add 10 minutes at FIN-HS-IDF2 for dust.

- **Lasca:** nothing is cut until the after-school program ends at 5:15 and Deborah is free.

- **Stack:** an estimate. No stack has been swapped in a school yet. It starts at 3:45, with the campus contact’s agreement, because there are about 70 cords to label. Nothing is unplugged before 4:30. If you cannot get in early, start at 4:30 and you must cut by 5:25 or not at all.

- **Last time to cut** leaves enough time to finish the checks before you have to decide.

###### Stage 6A Look, capture and label (one switch 25 min, stack 45 min)

[TABLE]

###### Stage 6B Tell people (one switch 5 min, stack 10 min)

[TABLE]

###### Stage 6C Old switch out, new switch in (one switch 20 min, stack 35 min)

[TABLE]

###### Stage 6D Start up and bring up the uplink (one switch 10 min, stack 15 min)

[TABLE]

###### Stage 6E Patch cords (one switch 20 min, stack 40 min)

[TABLE]

###### Stage 6F Checks (one switch 40 min, stack 45 min)

[TABLE]

###### Stage 6G Save and leave (one switch 15 min, stack 20 min)

[TABLE]

#### 7 Checks

One switch takes about 40 minutes, a stack about 45. Mark each result on the sign-off sheet under the same number. Nobody leaves with a check failed unless Elizabeth has agreed to it by phone.

[TABLE]

#### 8 Back-out

##### When to stop

| **Job**      | **Back-out time**                                               | **Service back** | **Decide by** |
|--------------|-----------------------------------------------------------------|------------------|---------------|
| One switch   | 35 min (timed on the bench September 14, 48 ports, all patched) | 8:30 pm          | **7:55 pm**   |
| Stack of two | 35 + 15 for the second switch = 50 min                          | 8:30 pm          | **7:40 pm**   |

**At that time, if any check is still failing, stop and go back.** Do not start one more fix. The only other way is for Elizabeth to agree by phone to leave that check failed.

**Go back earlier, without waiting for the clock, if:**

- the new switch will not start, or a stack will not form after one retry

- the uplink is still down after everything in 9.8 and Adaeze cannot fix it by phone

- there is smoke, a burnt smell or sparks. Unplug it first.

Either of you can call it. Nobody has to agree.

###### The steps (one switch 35 min, stack 50 min)

[TABLE]

#### 9 Troubleshooting

Give one problem 15 minutes, then call Adaeze at 915-555-0118. The decide-by time does not move while you are working on it. After any fix you type at the school, do 6.56 again.

[TABLE]

#### 10 Records

| **What**                                                                                          | **Where it goes**                                                        | **When**                                                                                 |
|---------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| Before, after and bench captures. If you backed out, the back-out capture too.                    | \\files\network\NP-021, named like FIN-ES-IDF2_2026-09-28_before.txt     | Next working day                                                                         |
| Photos, before and after                                                                          | Same folder, same naming                                                 | Next working day                                                                         |
| Signed sign-off sheet, with serial number, asset tag, campus and room for every switch in and out | Scanned to the E-rate inventory folder                                   | Next working day                                                                         |
| Old switch, labeled with hostname and date                                                        | Stays at the campus, locked up. It is the spare.                         | Five school days. The date is on the site card. Then bring it to the office to be wiped. |
| Anything you had to change by typing                                                              | Tell Adaeze, so she can put it in the config file                        | Same evening                                                                             |
| New switch that came back out                                                                     | Office, labeled “backed out”. Its serial number still goes on the sheet. | Same evening                                                                             |

If the new switch fails within the five school days, the old one goes back in by Section 8. Call Elizabeth first.

#### Attachment A Site data

Every uplink port, old and new, at a glance. The site cards after this page have the rest.

[TABLE]

Two-school-day notice dates on the cards treat Monday, October 12 as a day off, because nothing is scheduled then. If a district has another day off, send the notice earlier.

##### FIN-ES-IDF2 Mon Sep 28

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### FIN-HS-IDF2 Tue Sep 29

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### FIN-HS-IDF3 Wed Sep 30

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### FIN-HS-IDF1 Thu Oct 1

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

##### ACA-ES-IDF1 Mon Oct 5

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### ACA-ES-IDF2 Tue Oct 6

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### ACA-HS-IDF1 Wed Oct 7

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### ACA-HS-IDF2 Thu Oct 8

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### ACA-HS-IDF3 Tue Oct 13

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### COR-K12-IDF1 Wed Oct 14

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

##### COR-K12-IDF2 Thu Oct 15

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### COR-K12-IDF3 Mon Oct 19

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### LAS-K12-IDF1 Tue Oct 20

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### LAS-K12-IDF2 Wed Oct 21

[TABLE]

(picture)

Uplink in black. Not to scale: go by the numbers printed on the switch.

**Notes** (rooms told, cell phone number, anything odd)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Attachment B Port tables

##### Table B1 and Figure 1. Fiber cages, old number to new number

| **Old 48-port** | **Old 24-port** | **New 9200L**        |
|-----------------|-----------------|----------------------|
| Gi1/0/49        | Gi1/0/25        | **Gi1/1/1** (cage 1) |
| Gi1/0/50        | Gi1/0/26        | **Gi1/1/2** (cage 2) |
| Gi1/0/51        | Gi1/0/27        | **Gi1/1/3** (cage 3) |
| Gi1/0/52        | Gi1/0/28        | **Gi1/1/4** (cage 4) |

Switch 2 in a stack goes the same way: Gi2/0/49 becomes Gi2/1/1. Copper ports keep their numbers everywhere except COR-K12-IDF2.

(picture)

Not to scale. The cages may be laid out differently on the real switch, so go by the number printed beside each one.

##### Figure 2. Stack cables, seen from the back

(picture: Stack port 1 on switch 1 goes to stack port 2 on switch 2, and stack port 2 on switch 1 goes to stack port 1 on switch 2)

Not to scale. Go by the numbers printed on the switch. Power stays off until both cables are on.

##### Table B2. COR-K12-IDF2 only, old port to new port

The label on each cord reads old then new. Going in, use the new number. Going back, use the old one. If a cord is in use and is not in this table, call Adaeze before the cut.

| **Old port (48)** | **NEW port (24)**    | **What it is**                | **Cord label** |
|-------------------|----------------------|-------------------------------|----------------|
| Gi1/0/1           | **Gi1/0/1**          | Rm 20 phone + PC              | 1 \> 1         |
| Gi1/0/2           | **Gi1/0/2**          | Rm 20 printer                 | 2 \> 2         |
| Gi1/0/5           | **Gi1/0/3**          | Rm 21 phone + PC              | 5 \> 3         |
| Gi1/0/6           | **Gi1/0/4**          | Rm 21 PC                      | 6 \> 4         |
| Gi1/0/9           | **Gi1/0/5**          | Rm 22 phone + PC              | 9 \> 5         |
| Gi1/0/13          | **Gi1/0/6**          | Rm 23 phone + PC              | 13 \> 6        |
| Gi1/0/14          | **Gi1/0/7**          | Rm 23 PC                      | 14 \> 7        |
| Gi1/0/18          | **Gi1/0/8**          | Rm 24 phone + PC              | 18 \> 8        |
| Gi1/0/21          | **Gi1/0/9**          | Band office phone + PC        | 21 \> 9        |
| Gi1/0/27          | **Gi1/0/10**         | Storage, phone                | 27 \> 10       |
| Gi1/0/30          | **Gi1/0/11**         | Stage, phone                  | 30 \> 11       |
| Gi1/0/37          | **Gi1/0/17**         | AP hall                       | 37 \> 17       |
| Gi1/0/38          | **Gi1/0/18**         | AP band hall                  | 38 \> 18       |
| Gi1/0/41          | **Gi1/0/19**         | AP stage                      | 41 \> 19       |
| Gi1/0/43          | **Gi1/0/21**         | Camera, rear door             | 43 \> 21       |
| Gi1/0/44          | **Gi1/0/22**         | Camera, lot                   | 44 \> 22       |
| Gi1/0/47          | **Gi1/0/24**         | HVAC controller (100/full)    | 47 \> 24       |
| Gi1/0/49 uplink   | **Gi1/1/1** (cage 1) | Uplink to COR-K12-MDF Gi1/0/5 | UP 49          |

#### Attachment C Sign-off sheet

Copy this page. One sheet for each closet. Scan it to the E-rate inventory folder the next working day.

| **Closet** |     | **Date** |     | **Crew**    |     |
|------------|-----|----------|-----|-------------|-----|
| **Campus** |     | **Room** |     | **Contact** |     |

| **Switch**   | **Model** | **Serial number** | **Asset tag** | **Room** |
|--------------|-----------|-------------------|---------------|----------|
| Old 1, out   |           |                   |               |          |
| Old 2, stack |           |                   |               |          |
| New 1, in    |           |                   |               |          |
| New 2, stack |           |                   |               |          |

| Service off at |     | Service on at |     | Decide by (circle) | 7:55 7:40 stack |
|----------------|-----|---------------|-----|--------------------|-----------------|
| Ports before   |     | Ports after   |     | Watts old, new     |                 |

| **Check**                 | **Pass** | **Fail** | **N/A** | **Note** | **Check**               | **Pass** | **Fail** | **N/A** | **Note** |
|---------------------------|----------|----------|---------|----------|-------------------------|----------|----------|---------|----------|
| 7.1 Stack (stacks only)   |          |          |         |          | 7.9 Wifi                |          |          |         |          |
| 7.2 Uplink                |          |          |         |          | 7.10 Cameras            |          |          |         |          |
| 7.3 Ports in use          |          |          |         |          | 7.11 Bells and paging   |          |          |         |          |
| 7.4 Blocked ports         |          |          |         |          | 7.12 Badge doors        |          |          |         |          |
| 7.5 Building-system ports |          |          |         |          | 7.13 HVAC or scoreboard |          |          |         |          |
| 7.6 Wired PC              |          |          |         |          | 7.14 Portables          |          |          |         |          |
| 7.7 Desk phones           |          |          |         |          | 7.15 Network login      |          |          |         |          |
| 7.8 911 address           |          |          |         |          | 7.16 LibreNMS           |          |          |         |          |

| 933 read back this address |                                                                                      |
|----------------------------|--------------------------------------------------------------------------------------|
| Fixes made, port and room  |                                                                                      |
| Failed check left open     | None □ Check number: \_\_\_\_\_\_\_\_ Elizabeth agreed by phone at: \_\_\_\_\_\_\_\_ |
| In service when we left    | NEW switch □ OLD switch, backed out □ “Stop” at: \_\_\_\_\_\_ Back at: \_\_\_\_\_\_  |

| □ Config saved             | □ Photos taken  | □ Old switch labeled        | □ Front office told it is back |
|----------------------------|-----------------|-----------------------------|--------------------------------|
| □ Captures copied to share | □ Sheet scanned | □ Adaeze told of any change | Old picked up: \_\_\_\_\_\_\_  |

| Crew signature           |     | Crew signature |     |
|--------------------------|-----|----------------|-----|
| Campus contact signature |     | Date and time  |     |
