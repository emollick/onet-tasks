# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EB-26-0417\_Project\_Plan.docx

[Open the file](output/EB-26-0417_Project_Plan.docx) · Word document, 121 KB

#### Project Plan

Warehouse Scanner and Wireless Replacement  
Lake Plains Foodservice Distributors, Inc. (LPF)  
Job EB-26-0417, version 1.0, August 25, 2026  
Project manager: Ingrid Reyes, Erie Basin Data Capture, Inc. (EBDC)

| **Version** | **Date**        | **Author**   | **What changed**                                  |
|-------------|-----------------|--------------|---------------------------------------------------|
| 1.0         | August 25, 2026 | Ingrid Reyes | First issue, for the owners' meeting on August 27 |

##### 1. Summary

EBDC will replace every scanner, truck-mounted computer and mobile printer in LPF's three buildings and put in a new wireless network. The buildings go live one weekend at a time, smallest first. All three are live before the holiday freeze starts on Monday, November 16.

**When does each building go live, and how far can it slip?**

| **Building**    | **Go-live weekend** | **Room to slip** | **If it misses**                                         |
|-----------------|---------------------|------------------|----------------------------------------------------------|
| Dunkirk (pilot) | **October 3-4**     | None             | Batavia moves to November 7-8 and Cheektowaga to January |
| Batavia         | **October 24-25**   | None             | Batavia moves to November 7-8 and Cheektowaga to January |
| Cheektowaga     | **November 7-8**    | None             | Cheektowaga moves to January                             |

These are the earliest weekends we can keep, and they are also the last ones that get all three buildings in before the freeze. Section 7 shows why.

**What will LPF be billed, and when?** LPF will be billed **\$537,892**: \$499,492 by EBDC and \$38,400 by the electrician. That leaves **\$27,108** of the approved \$565,000. Sales tax is not in these figures (Section 9).

|                  | **August**       | **September**   | **October**      | **November**    | **Total**        |
|------------------|------------------|-----------------|------------------|-----------------|------------------|
| EBDC             | \$208,512.50     | \$17,671.50     | \$214,403.00     | \$58,905.00     | \$499,492.00     |
| Electrician      | \$0.00           | \$14,000.00     | \$24,400.00      | \$0.00          | \$38,400.00      |
| **Total billed** | **\$208,512.50** | **\$31,671.50** | **\$238,803.00** | **\$58,905.00** | **\$537,892.00** |

**Who comes off the floor for training, and when?** All 158 people who scan attend one 90-minute session, in groups of 10 or fewer.

| **Building** | **Training days**                           | **People**              |
|--------------|---------------------------------------------|-------------------------|
| Dunkirk      | Thursday, October 1                         | 14                      |
| Batavia      | Thursday, October 22 and Friday, October 23 | 36 (18 each day)        |
| Cheektowaga  | Monday, November 2 to Thursday, November 5  | 108 (28, 27, 26 and 27) |

**What LPF has to decide**

- **The owners, August 27:** accept this plan. Design starts the next morning. The dates survive a delay of one working day, to August 28, and no more.

- **Joyce, by September 10:** whether sales or use tax on this job comes out of the \$565,000. It could be more than the money left over.

- **Joyce, by the pilot review on October 19:** if Batavia misses October 24-25, which building gets November 7-8? This plan keeps the agreed order, so Batavia would take it. LPF could choose Cheektowaga instead and leave Batavia for January.

##### 2. Objectives

These are the five aims in the Statement of Work (SOW), with how and when each is checked.

| **What LPF gets**                                                  | **How it is measured**                                                                                                     | **When**                                                              |
|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| Supported equipment in place of units Microsoft no longer supports | All 107 units in use today (70 handhelds, 21 truck mounts, 16 printers) are replaced one for one                           | At each go-live                                                       |
| Far fewer dropped sessions                                         | No more than 1 dropped WMS session per scanner per shift, averaged over five business days. In June it was 6               | October 5-9 Dunkirk; October 26-30 Batavia; November 9-13 Cheektowaga |
| Secure connections                                                 | All scanner traffic to the WMS is encrypted. Each device signs on with its own certificate and the shared password is gone | System test, then at each go-live                                     |
| Central control of devices                                         | All 95 handhelds and truck mounts, spares included, show in MobiControl                                                    | By the Cheektowaga go-live                                            |
| Done before the freeze                                             | All three buildings live, each with a full week of support                                                                 | November 13                                                           |

Each dropped session costs a selector two to four minutes. Gary will need to count drops the same way he did in June, so the before and after figures compare.

##### 3. Scope

What goes into each building:

|                                   | **Cheektowaga** | **Batavia** | **Dunkirk** | **Spares** | **Total** |
|-----------------------------------|-----------------|-------------|-------------|------------|-----------|
| Handhelds, standard               | 34              | 16          | 8           | 3          | 61        |
| Handhelds, cold storage (freezer) | 12              | 0           | 0           | 1          | 13        |
| Truck-mounted computers           | 14              | 5           | 2           | 0          | 21        |
| Mobile printers                   | 10              | 4           | 2           | 0          | 16        |
| Access points, indoor             | 32              | 14          | 6           | 0          | 52        |
| Access points, freezer            | 6               | 0           | 0           | 0          | 6         |
| Wireless controllers              | 2               | 0           | 0           | 0          | 2         |
| Old access points taken out       | 24              | 9           | 4           |            | 37        |
| People trained                    | 108             | 36          | 14          |            | 158       |

Charge cradles (10, 4 and 2) and a spare battery for every handheld come with the equipment. The spares are kept in the IT cage at Cheektowaga.

###### **In every building, EBDC will**

- Install the new access points alongside the old ones, then walk the building with a survey tool. The building passes when signal strength and backup coverage meet the SOW in at least 98 percent of readings and every gap is fixed. LPF gets the results.

- Set up, label and test the devices at our shop, and fit the truck computers beside the old ones so trucks stay in use.

- Train everyone who scans, switch the building over on its weekend, and support it for five business days. Dunkirk, as the pilot, gets ten.

- Take out the old access points, and collect, wipe and palletize the old devices.

###### **Not included**

Network cabling (LPF's electrician does this). Changes to the WMS or its reports. Office wireless, laptops, desktop label printers and phones. Voice picking. Rack label repair. Disposal of the old equipment, which LPF arranges. The 8 units marked Retired on Gary's list are not replaced.

##### 4. Technology and systems

| **New**                                                           | **Replaces**                            | **What it is for**                                                                                       |
|-------------------------------------------------------------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------|
| Zebra MC9400 handhelds, Android 13 (61 standard, 13 cold storage) | 70 Motorola MC9190-G handhelds          | Picking, receiving and all other scanning. Cold-storage units have a heated window and a freezer battery |
| Zebra VC8300 truck computers, 10 inch (21)                        | 21 Zebra VC70N0 units                   | Putaway and replenishment from lift trucks                                                               |
| Zebra ZQ630 Plus mobile printers (16)                             | 16 Zebra QLn420 printers                | Pallet labels. Pairs by Bluetooth instead of a cable                                                     |
| Cisco CW9164I (52) and CW9163E (6) access points                  | 37 stand-alone Cisco Aironet 1242 units | Wireless coverage. The CW9163E units are for the freezer                                                 |
| Cisco 9800-L controllers (2)                                      | Nothing today                           | Run all 58 access points from Cheektowaga. If one fails the other takes over                             |
| SOTI MobiControl, 3 years (95 devices)                            | Setup by hand                           | Sends settings and updates to every device from one place                                                |
| Ivanti Velocity, 3 years (95 devices)                             | Built-in telnet program                 | Shows the WMS screens on the new devices                                                                 |

**LPF systems the new equipment connects to:**

- **BroadLine WMS 8.4** on the IBM i (LPFPROD). The WMS itself does not change.

- **WMS test library** (WMSTEST), used for system test and for training.

- **Windows sign-on server** (RADIUS, on LPF-NPS01) and **LPF's certificate server**, which let each device onto the wireless.

- **Active Directory** (lpf.local), read-only, so managers of MobiControl can sign in.

- **The 100 Mb fiber links** from Batavia and Dunkirk to Cheektowaga. If a link drops, the wireless in that building keeps running, but scanners cannot reach the WMS until the link is back.

##### 5. Information and interface requirements

This section is mainly for Gary and Kyle. The shift supervisors may want to look at the screens and labels.

###### **Connections, names and security**

| **Item**                 | **Today**                             | **After the project**                                                                                                    | **Who sets it up**                  |
|--------------------------|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| Connection to the WMS    | Telnet, port 23, not encrypted        | TN5250 over TLS, port 992, encrypted                                                                                     | EBDC on devices; Gary on the IBM i  |
| Wireless network         | LPFWHSE, 2.4 GHz, one shared password | LPF-SCAN, 5 and 6 GHz, WPA3-Enterprise with a certificate on each device. LPFWHSE stays up until each building has moved | EBDC                                |
| Sign-on and certificates | None                                  | Windows NPS (RADIUS) on LPF-NPS01; certificates delivered through MobiControl                                            | Gary on the server; EBDC on devices |
| Scanner networks (VLANs) | One flat network                      | Cheektowaga 120 (10.20.120.0/24), Batavia 220 (10.22.20.0/24), Dunkirk 320 (10.23.20.0/24)                               | Gary                                |
| Firewall                 | Not needed                            | Outbound ports 443 and 5494 from the scanner VLANs to MobiControl                                                        | Gary                                |
| Device names             | Asset tag only                        | Building code, type and number, such as CHKHH014. HH is handheld, VM truck mount, PR printer                             | EBDC                                |
| IBM i session names      | Assigned at random                    | One fixed name per unit, the same as the device name. 95 in all                                                          | Gary creates; EBDC loads            |
| Console sign-in          | None                                  | Read-only directory account for MobiControl                                                                              | Gary                                |
| Label printing           | Printer cabled to handheld            | Scan the printer to pair by Bluetooth; labels (ZPL) sent from Velocity                                                   | EBDC                                |

###### **WMS screens: all 22 are built in Velocity and tested before any device is set up for a building**

| **Group**            | **Screens**                                                                                                                |
|----------------------|----------------------------------------------------------------------------------------------------------------------------|
| Sign on and menu     | RF010 Sign on, RF020 Main menu, RF900 Supervisor override                                                                  |
| Receiving            | RF110 Receive by PO, RF115 Receive catch weight, RF120 Cross-dock receive, RF130 Print LPN label, RF530 Break down trailer |
| Moving stock         | RF210 Putaway, RF220 Move pallet, RF310 Replenish pick slot                                                                |
| Picking              | RF410 Pick by route, RF415 Pick catch weight, RF420 Short pick, RF430 Pick audit                                           |
| Shipping and returns | RF510 Stage to door, RF520 Load truck, RF710 Returns from route                                                            |
| Counts and checks    | RF610 Cycle count, RF620 Period-end count, RF720 Lot and date lookup, RF810 Temperature check                              |

Three need extra care in testing. **RF410 Pick by route** is used about 6,900 times a day, so speed matters most there. **RF115 and RF415** must read the weight from the case label. **RF620 Period-end count** is used only on count weekends. Its first live use on new equipment is October 31 at Dunkirk and Batavia, so system test is the only rehearsal.

###### **Labels the scanners read or print**

| **Label**                                | **Barcode**         | **What is in it**                                                             | **Distance**  |
|------------------------------------------|---------------------|-------------------------------------------------------------------------------|---------------|
| Supplier case label                      | GS1-128             | Item (01), lot (10), best-by (15) or use-by (17), net weight in pounds (3202) | 6 in to 3 ft  |
| LPF pallet label (LPN), read and printed | Code 128            | LP + 10 digits. 4 x 3 in                                                      | 6 in to 12 ft |
| Rack location, floor level               | Code 39             | Aisle-bay-level-slot, such as F-112-1-A                                       | 1 to 4 ft     |
| Rack location, upper levels              | Code 39, reflective | Same as floor level                                                           | Up to 30 ft   |
| Dock door sign                           | Code 39, reflective | DR + 2 digits                                                                 | Up to 20 ft   |
| Retail item                              | UPC-A / EAN-13      | 12 or 13 digit item number. Returns only                                      | 6 to 18 in    |
| Employee badge                           | Code 39             | 6-digit employee number                                                       | 6 to 12 in    |
| Device tag, printed by EBDC              | Code 128            | Device name                                                                   | n/a           |

##### 6. Stages

| **Stage**            | **Dates**                                                      | **What happens**                                                                                           | **Lead**                   | **Finished when**                                              |
|----------------------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|----------------------------|----------------------------------------------------------------|
| Plan                 | Aug 25-27                                                      | Plan goes to the owners                                                                                    | Ingrid Reyes               | The owners accept it                                           |
| Design               | Aug 28-Sep 10                                                  | One document covering wireless, devices, MobiControl and Velocity. LPF has five business days to review it | Andre Harper, Kyle Jones   | Gary approves it                                               |
| Build and test       | Sep 11-25                                                      | Controllers, then MobiControl, then the 22 screens, then three days of system test                         | Kyle Jones                 | All 22 screens pass on a handheld, a truck mount and a printer |
| Wireless             | Dunkirk Sep 16-18; Batavia Sep 30-Oct 6; Cheektowaga Oct 12-28 | Access points in, building surveyed, gaps fixed. Includes days held open for fixes                         | Andre Harper, Vincent Diaz | The survey passes                                              |
| Devices              | Sep 28-Oct 23                                                  | Devices set up and labeled at our shop; truck computers fitted                                             | Vincent Diaz               | All units are labeled, tested and on site                      |
| Training             | Oct 1; Oct 22-23; Nov 2-5                                      | One 90-minute session each                                                                                 | Elijah Clark               | Everyone who scans has attended                                |
| Go-live and support  | Oct 3-4; Oct 24-25; Nov 7-8                                    | Switch over on the weekend, then support. Dunkirk runs ten business days as the pilot                      | Kyle Jones                 | Joyce signs the acceptance                                     |
| Remove old equipment | Oct 20; Oct 29; Nov 12-13                                      | Old access points out; old devices wiped and palletized                                                    | Vincent Diaz               | Old equipment is on pallets for LPF                            |
| Close                | Nov 17-25                                                      | As-built drawings, administrator guide and device records                                                  | Ingrid Reyes               | Joyce signs final acceptance                                   |

**Going back.** Dunkirk keeps its old scanners and access points until the pilot is accepted. Batavia and Cheektowaga keep theirs for three full business days after go-live. Until then, a building can return to the old equipment.

##### 7. Schedule

(picture: Timeline of design, build, three building go-lives, count weekends and the holiday freeze, August 24 to November 29, 2026)

"Get ready" covers cabling, access points, survey, truck mounts and training. Every task is in the separate schedule file, EB-26-0417_Schedule.xlsx.

###### **Key dates**

| **Date**              | **What happens**                                           |
|-----------------------|------------------------------------------------------------|
| Thu Aug 27            | Owners accept the plan                                     |
| Fri Aug 28            | Design starts                                              |
| Wed Sep 2             | Design document goes to LPF                                |
| Thu Sep 10            | Gary approves the design                                   |
| Tue Sep 15            | Dunkirk cabling done; controllers installed at Cheektowaga |
| Sep 23-25             | System test                                                |
| **Sat-Sun Oct 3-4**   | **Dunkirk goes live**                                      |
| Tue Oct 6             | Last equipment delivery (cold-storage handhelds)           |
| Mon Oct 19            | Pilot review; Joyce accepts the pilot                      |
| **Sat-Sun Oct 24-25** | **Batavia goes live**                                      |
| Mon Nov 2             | Batavia accepted                                           |
| **Sat-Sun Nov 7-8**   | **Cheektowaga goes live**                                  |
| Fri Nov 13            | Last day of floor work                                     |
| Mon Nov 16            | Holiday freeze starts; Cheektowaga accepted                |
| Wed Nov 25            | Final acceptance                                           |

###### **Dates we work around**

- **No floor work** in any building from August 31 to September 11.

- **No go-live on count weekends:** September 26-27, October 31-November 1, November 28-29 and January 2-3.

- **Holiday freeze:** November 16 to January 3. No contractors on the floor and no changes to the WMS or the network. Paperwork and phone calls are fine.

- **November 7-8 is the last go-live weekend** Joyce will allow.

- **Cheektowaga freezer:** installation only on Tuesdays and Wednesdays, 6:00 a.m. to noon.

###### **Why these weekends, and why none can slip**

System test cannot start before September 23, because the truck computers, session names and test library arrive on September 22. It ends on the 25th. The next weekend is a count, so October 3-4 is the first weekend Dunkirk can go live.

The pilot then takes ten business days, with the review on October 19, so Batavia's first weekend is October 24-25. The next weekend is another count. That leaves November 7-8 for Cheektowaga, the last weekend allowed. Its support week ends on Friday, November 13, and the freeze starts the next working day.

| **If this happens**               | **Dunkirk**        | **Batavia** | **Cheektowaga** |
|-----------------------------------|--------------------|-------------|-----------------|
| Everything holds                  | Oct 3-4            | Oct 24-25   | Nov 7-8         |
| Dunkirk slips one or two weekends | Oct 10-11 or 17-18 | Nov 7-8     | January         |
| Dunkirk slips three weekends      | Oct 24-25          | January     | January         |
| Batavia misses October 24-25      | Oct 3-4            | Nov 7-8     | January         |
| Cheektowaga misses November 7-8   | Oct 3-4            | Oct 24-25   | January         |

This table keeps the agreed order of buildings. January 9-10 is the first weekend that is clear of both the freeze and a count. A January go-live needs a change order, because the SOW ends on December 18, and we would have to book the crew. Cheektowaga's last two EBDC invoices (\$35,343) would move with it.

###### **Where there is some room before a go-live is at risk**

| **Step**                                     | **Planned** | **Can be late by**                    |
|----------------------------------------------|-------------|---------------------------------------|
| Owners accept the plan                       | Aug 27      | 1 working day                         |
| Gary approves the design                     | Sep 10      | 1 working day                         |
| Dunkirk cabling finished                     | Sep 15      | 1 working day                         |
| Truck computers, session names, test library | Sep 22      | 2 working days                        |
| Batavia cabling finished                     | Sep 25      | About 1 week                          |
| Pilot accepted                               | Oct 19      | 4 working days, to Friday, October 23 |
| Cheektowaga cabling finished                 | Oct 9       | 3 working days                        |
| Cold-storage handhelds delivered             | Oct 6       | About 3 weeks                         |

These do not add together: two steps that are each late use up the same room. The first three matter most. Andre and Vincent must finish Dunkirk's wireless by September 18, because both are committed elsewhere the following week.

##### 8. People and responsibilities

###### **EBDC**

[TABLE]

###### **LPF**

| **Who**                                      | **What they do**                                                                                                             | **When**                                      |
|----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| Joyce Lawrence, Vice President of Operations | Takes the plan to the owners; gives the go or no-go; signs pilot, site and final acceptance; approves any use of contingency | Aug 27, Oct 1, 19 and 22, Nov 2, 5, 16 and 25 |
| Gary Parker, IT Manager                      | Networks, servers and IBM i; approves the design; sits in on system test; works with the electrician                         | Throughout. Busiest September 3-25            |
| Brandon Aguilar, Warehouse Manager           | Sign-up lists, trucks, lift, escort; releases people for training                                                            | Throughout                                    |
| LPF's electrician                            | Cabling to every point on the July drop list                                                                                 | Sep 14-Oct 9                                  |

###### **What LPF has to get done**

| **Task**                                                  | **Who**           | **Due**                    |
|-----------------------------------------------------------|-------------------|----------------------------|
| Present the plan to the owners                            | Joyce             | Thu Aug 27                 |
| Review and approve the design document                    | Gary              | Thu Sep 10                 |
| VLANs, addresses and firewall openings, all buildings     | Gary              | Mon Sep 14                 |
| RADIUS server and certificate template                    | Gary              | Mon Sep 14                 |
| Read-only directory account for MobiControl \*            | Gary              | Mon Sep 14                 |
| Cabling, Dunkirk (September 14-15)                        | Electrician, Gary | Tue Sep 15                 |
| 95 session names; WMS test library refreshed              | Gary              | Tue Sep 22                 |
| Encrypted connection (port 992) turned on at the IBM i \* | Gary              | Tue Sep 22                 |
| One sample of each label and badge for system test \*     | Brandon, Gary     | Tue Sep 22                 |
| Sit in on system test, all three days                     | Gary              | Sep 23-25                  |
| Cabling, Batavia (September 21-25)                        | Electrician, Gary | Fri Sep 25                 |
| Cabling, Cheektowaga and freezer (September 28-October 9) | Electrician, Gary | Fri Oct 9                  |
| Training sign-up lists: Dunkirk, Batavia, Cheektowaga     | Brandon           | Sep 24, Oct 15, Oct 26     |
| Trucks released: Dunkirk 2, Batavia 5, Cheektowaga 14     | Brandon           | Sep 29; Oct 7-8; Oct 20-23 |

\* Needed for the job but not on the kickoff list. We have proposed the date; Gary to confirm on the September 2 call.

###### **Days EBDC is in each building**

| **Building** | **Installing and surveying**                                                     | **Training** | **Go-live and support** | **Removing old equipment** | **Held open for fixes** |
|--------------|----------------------------------------------------------------------------------|--------------|-------------------------|----------------------------|-------------------------|
| Dunkirk      | Sep 16, 17, 29                                                                   | Oct 1        | Oct 3-4, 5              | Oct 20                     | Sep 18                  |
| Batavia      | Sep 30, Oct 1, 5, 7, 8                                                           | Oct 22, 23   | Oct 24-25, 26, 27       | Oct 29                     | Oct 6                   |
| Cheektowaga  | Sep 15 (computer room); Oct 12-16, 19-23, 26. Freezer: mornings of Oct 13 and 14 | Nov 2-5      | Nov 7-8, 9-13           | Nov 12-13                  | Oct 27, 28 (freezer)    |

System test on September 23-25 is in the IT office at Cheektowaga, off the floor. Brandon provides a lift on days access points go in or come out, and an escort on all floor days. Dunkirk's lift is shared with maintenance, so please book it for September 16 and 18 and October 20.

###### **Training**

| **Building** | **Day**    | **People off the floor** | **Sessions (proposed times)**                                    |
|--------------|------------|--------------------------|------------------------------------------------------------------|
| Dunkirk      | Thu Oct 1  | 14                       | Early 8 (9:30 a.m.), Late 6 (12:30 p.m.)                         |
| Batavia      | Thu Oct 22 | 18                       | Day 10 (12:30 p.m.), Night 8 (6:00 p.m.)                         |
| Batavia      | Fri Oct 23 | 18                       | Day 10 (12:30 p.m.), Night 8 (6:00 p.m.)                         |
| Cheektowaga  | Mon Nov 2  | 28                       | Day 10 (12:30 p.m.), Evening 8 (3:00 p.m.), Night 10 (7:00 p.m.) |
| Cheektowaga  | Tue Nov 3  | 27                       | Day 10 (12:30 p.m.), Evening 7 (3:00 p.m.), Night 10 (7:00 p.m.) |
| Cheektowaga  | Wed Nov 4  | 26                       | Day 9 (12:30 p.m.), Evening 7 (3:00 p.m.), Night 10 (7:00 p.m.)  |
| Cheektowaga  | Thu Nov 5  | 27                       | Day 9 (12:30 p.m.), Night 9 (7:00 p.m.), Night 9 (8:45 p.m.)     |
| **Total**    |            | **158**                  | **18 sessions**                                                  |

- The days are set by the seven-day rule in the SOW and by Elijah's calendar. Brandon can move a session time within its day.

- At Dunkirk each session takes a whole shift off the floor for 90 minutes.

- Cheektowaga has no make-up day, because Elijah is away on November 6. Anyone who misses a session needs one of the 12 open seats that week, and only two of those are for Day shift and two for Night.

##### 9. Cost and billing

| **Where the \$565,000 goes**                                        | **Amount**       |
|---------------------------------------------------------------------|------------------|
| EBDC: equipment and software                                        | \$381,682.00     |
| EBDC: services, fixed fee                                           | \$117,810.00     |
| EBDC contract total                                                 | \$499,492.00     |
| Electrician: Dunkirk \$4,200, Batavia \$9,800, Cheektowaga \$24,400 | \$38,400.00      |
| Total to be billed                                                  | \$537,892.00     |
| Left over: Joyce's contingency                                      | \$27,108.00      |
| **Approved by the owners**                                          | **\$565,000.00** |

The contingency is about 5 percent of what will be billed. Nothing has been drawn from it. Any use needs Joyce's written approval.

###### **Each bill, in date order**

| **Billed**    | **What for**                                             | **From**    | **Amount**       | **Payment due** |
|---------------|----------------------------------------------------------|-------------|------------------|-----------------|
| Aug 12        | Equipment and software, first half (order placed)        | EBDC        | \$190,841.00     | Sep 11          |
| Aug 27        | Services, 15%: plan accepted                             | EBDC        | \$17,671.50      | Sep 26          |
| **August**    | **Total for the month**                                  |             | **\$208,512.50** |                 |
| Sep 10        | Services, 15%: design approved                           | EBDC        | \$17,671.50      | Oct 10          |
| Sep 15        | Cabling, Dunkirk                                         | Electrician | \$4,200.00       | His terms       |
| Sep 25        | Cabling, Batavia                                         | Electrician | \$9,800.00       | His terms       |
| **September** | **Total for the month**                                  |             | **\$31,671.50**  |                 |
| Oct 6         | Equipment and software, second half (last item received) | EBDC        | \$190,841.00     | Nov 5           |
| Oct 9         | Cabling, Cheektowaga                                     | Electrician | \$24,400.00      | His terms       |
| Oct 19        | Services, 20%: pilot accepted (Dunkirk)                  | EBDC        | \$23,562.00      | Nov 18          |
| **October**   | **Total for the month**                                  |             | **\$238,803.00** |                 |
| Nov 2         | Services, 20%: Batavia accepted                          | EBDC        | \$23,562.00      | Dec 2           |
| Nov 16        | Services, 20%: Cheektowaga accepted                      | EBDC        | \$23,562.00      | Dec 16          |
| Nov 25        | Services, 10%: final acceptance                          | EBDC        | \$11,781.00      | Dec 25          |
| **November**  | **Total for the month**                                  |             | **\$58,905.00**  |                 |
| **All**       | **Total billed**                                         |             | **\$537,892.00** |                 |

EBDC invoices are due in 30 days. Service invoices go out on the day each event happens, so if an event moves, the bill moves with it. The second equipment invoice goes out when the last item, the cold-storage handhelds, reaches us.

###### **Not in these figures**

- **Sales or use tax.** Our prices leave it out because LPF holds a New York direct payment permit and reports its own tax. As a guide only, 8 percent on the equipment and software would be about \$30,500, which is more than the \$27,108 left over. LPF's accountant should confirm what is owed and which budget pays it.

- **LPF's own time**, including about 237 hours of training (158 people for 90 minutes), and disposal of the old equipment.

##### 10. Assumptions and dependencies

The dates hold only if these things are true.

| **What has to be true**                                                                                                        | **Who owns it** | **If it is not**                                                        |
|--------------------------------------------------------------------------------------------------------------------------------|-----------------|-------------------------------------------------------------------------|
| The plan is accepted on August 27 and the design is approved by September 10, with no second round of review                   | Joyce; Gary     | More than one working day late, in total, and Dunkirk loses October 3-4 |
| Cabling is finished in each building on the dates the electrician confirmed                                                    | Gary            | We cannot install there. Dunkirk has one working day to spare           |
| The electrician gets into the Cheektowaga freezer on Tuesday and Wednesday mornings, September 29-30 and October 6-7           | Gary, Brandon   | Freezer cabling runs past October 9                                     |
| Gary's September 14 and 22 items are ready. They fall in the same weeks as the design review, two cabling jobs and system test | Gary            | System test starts late; two working days to spare                      |
| The supplier delivers on its confirmed dates, above all the truck computers on September 22                                    | EBDC            | Same as above                                                           |
| No Severity 1 problem is open in the last five business days of the pilot, October 12-16                                       | EBDC            | Acceptance waits, and must still be signed by October 23                |
| The Cheektowaga survey and fixes are done by October 29, Andre's last day before go-live weekend                               | EBDC            | Fixes run into the week before go-live with no wireless engineer        |
| Freezer trucks can be brought out to the dock or shop to have computers fitted                                                 | Brandon         | Those trucks need freezer mornings, which are already full              |
| Anything on the floor is finished by November 13                                                                               | EBDC, LPF       | It waits until January 4                                                |

##### 11. Meetings, decisions and changes

- **Weekly call:** Wednesdays at 10:00 a.m., starting September 2. Ingrid, Gary and Brandon every week; Joyce when there is a decision.

- **Readiness calls:** 2:00 p.m. on Thursday, October 1, October 22 and November 5. Joyce gives the go or no-go.

- **Pilot review:** Monday, October 19.

- **Problems after go-live:** call the EBDC service desk, 716-555-0130. A Severity 1 problem gets a call back within 30 minutes, at any hour. Severity 1 means a building, or more than a quarter of its scanners, cannot work in the WMS.

| **Decision**                                    | **Who signs**         | **Date**             |
|-------------------------------------------------|-----------------------|----------------------|
| Project plan                                    | Joyce, for the owners | Aug 27               |
| Design                                          | Gary                  | Sep 10               |
| Go or no-go for each building                   | Joyce                 | Oct 1, Oct 22, Nov 5 |
| Pilot acceptance (also Dunkirk site acceptance) | Joyce                 | Oct 19               |
| Batavia site acceptance                         | Joyce                 | Nov 2                |
| Cheektowaga site acceptance                     | Joyce                 | Nov 16               |
| Final acceptance                                | Joyce                 | Nov 25               |
| Use of contingency                              | Joyce, in writing     | As needed            |


… (the rest is in the original file)

## EB-26-0417\_Schedule.xlsx

[Open the file](output/EB-26-0417_Schedule.xlsx) · Excel workbook, 29 KB

**Sheet: Task list**

| Schedule: Lake Plains scanner and wireless replacement (EB-26-0417) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Version 1.0, August 25, 2026. Bold rows are go-live weekends. Yellow rows are days we hold open in case a fix is needed. Color shows the building: orange Cheektowaga, blue Batavia, green Dunkirk. "Waits for" lists tasks that must finish first, by number and name. |   |   |   |   |   |   |   |   |   |
| Days counts working days (Monday to Friday, less Labor Day, Thanksgiving and the day after). Go-live rows count Saturday and Sunday. The weekly call row counts 13 calls. |   |   |   |   |   |   |   |   |   |
| No. | Stage | Task | Where | Who is on it | Start | Finish | Days | Waits for | Notes |
| 1 | 1 Plan | Send the project plan to LPF | Office / phone | Ingrid Reyes | 2026-08-25 | 2026-08-25 | 1 | Nothing |   |
| 2 | 1 Plan | Owners' meeting: plan accepted | Office / phone | Joyce Lawrence, owners | 2026-08-27 | 2026-08-27 | 1 | 1 Send the project plan to LPF | Services invoice, 15 percent. Acceptance can be one working day late at most. |
| 3 | 1 Plan | Weekly call, Wednesdays at 10:00 a.m. | Office / phone | Ingrid Reyes, Gary Parker, Brandon Aguilar | 2026-09-02 | 2026-11-25 | 13 | 2 Owners' meeting: plan accepted | Joyce joins when there is a decision. |
| 4 | 2 Equipment deliveries | Licenses received (access points, MobiControl, Velocity) | EBDC shop | Tri-Main (supplier) | 2026-08-19 | 2026-08-19 | 1 | Nothing | Sent electronically. |
| 5 | 2 Equipment deliveries | Printers, charge cradles and freezer antennas delivered | EBDC shop | Tri-Main (supplier) | 2026-08-26 | 2026-08-26 | 1 | Nothing |   |
| 6 | 2 Equipment deliveries | Standard handhelds and spare batteries delivered | EBDC shop | Tri-Main (supplier) | 2026-09-02 | 2026-09-02 | 1 | Nothing |   |
| 7 | 2 Equipment deliveries | Access points and controllers delivered | EBDC shop | Tri-Main (supplier) | 2026-09-09 | 2026-09-09 | 1 | Nothing |   |
| 8 | 2 Equipment deliveries | Truck-mount computers and mount kits delivered | EBDC shop | Tri-Main (supplier) | 2026-09-22 | 2026-09-22 | 1 | Nothing | One is needed for system test the next day. |
| 9 | 2 Equipment deliveries | Cold-storage handhelds delivered (last delivery) | EBDC shop | Tri-Main (supplier) | 2026-10-06 | 2026-10-06 | 1 | Nothing | Built to order. Second equipment invoice goes out this day. |
| 10 | 3 Design | Wireless and controller design | Office / phone | Andre Harper | 2026-08-28 | 2026-09-02 | 4 | 2 Owners' meeting: plan accepted | 4 days. |
| 11 | 3 Design | Device, MobiControl and Velocity design | Office / phone | Kyle Jones | 2026-08-28 | 2026-08-31 | 2 | 2 Owners' meeting: plan accepted | 2 days, alongside the wireless design. |
| 12 | 3 Design | Design document sent to LPF | Office / phone | Andre Harper, Kyle Jones, Ingrid Reyes | 2026-09-02 | 2026-09-02 | 1 | 10 Wireless and controller design; 11 Device, MobiControl and Velocity design |   |
| 13 | 3 Design | LPF reviews the design (5 business days) | Office / phone | Gary Parker | 2026-09-03 | 2026-09-10 | 5 | 12 Design document sent to LPF | Labor Day, September 7, does not count. Ingrid is away September 3 and 4; call Andre or Kyle. |
| 14 | 3 Design | Design approved | Office / phone | Gary Parker | 2026-09-10 | 2026-09-10 | 1 | 13 LPF reviews the design (5 business days) | Services invoice, 15 percent. Can be one working day late at most. |
| 15 | 4 LPF preparation | Set up VLANs, addresses and firewall openings, all buildings | Cheektowaga (IT) | Gary Parker | 2026-08-28 | 2026-09-14 | 11 | 2 Owners' meeting: plan accepted | Finish date agreed at kickoff. Start date is a suggestion. |
| 16 | 4 LPF preparation | Set up RADIUS sign-on server and certificate template | Cheektowaga (IT) | Gary Parker | 2026-08-28 | 2026-09-14 | 11 | 2 Owners' meeting: plan accepted | Finish date agreed at kickoff. Start date is a suggestion. |
| 17 | 4 LPF preparation | Create read-only directory account for MobiControl | Cheektowaga (IT) | Gary Parker | 2026-08-28 | 2026-09-14 | 11 | 2 Owners' meeting: plan accepted | Not listed at kickoff. Date proposed here; Gary to confirm. |
| 18 | 4 LPF preparation | Create 95 IBM i session names | Cheektowaga (IT) | Gary Parker | 2026-09-14 | 2026-09-22 | 7 | 12 Design document sent to LPF | Finish date agreed at kickoff. Start date is a suggestion. |
| 19 | 4 LPF preparation | Refresh the WMS test library | Cheektowaga (IT) | Gary Parker | 2026-09-14 | 2026-09-22 | 7 | 2 Owners' meeting: plan accepted | Finish date agreed at kickoff. Start date is a suggestion. |
| 20 | 4 LPF preparation | Turn on encrypted terminal connection (port 992) on the IBM i | Cheektowaga (IT) | Gary Parker | 2026-09-14 | 2026-09-22 | 7 | 2 Owners' meeting: plan accepted | Not listed at kickoff. Date proposed here; Gary to confirm. |
| 21 | 4 LPF preparation | Collect sample labels and badges for system test | Cheektowaga (IT) | Brandon Aguilar, Gary Parker | 2026-09-14 | 2026-09-22 | 7 | 2 Owners' meeting: plan accepted | Not listed at kickoff. One of each label type in Section 5 of the plan. Date proposed here. |
| 22 | 4 LPF preparation | Cabling, Dunkirk | Dunkirk | LPF's electrician, Gary Parker | 2026-09-14 | 2026-09-15 | 2 | Nothing | First day floor work is allowed again. Bills LPF \$4,200 when done. One working day to spare. |
| 23 | 4 LPF preparation | Cabling, Batavia | Batavia | LPF's electrician, Gary Parker | 2026-09-21 | 2026-09-25 | 5 | 22 Cabling, Dunkirk | Bills LPF \$9,800 when done. |
| 24 | 4 LPF preparation | Cabling, Cheektowaga, including freezer | Cheektowaga | LPF's electrician, Gary Parker | 2026-09-28 | 2026-10-09 | 10 | 23 Cabling, Batavia | Bills LPF \$24,400 when done. Book his freezer work for Tuesday and Wednesday mornings. |
| 25 | 5 Build and test | Build the controller pair | EBDC shop | Andre Harper | 2026-09-11 | 2026-09-14 | 2 | 14 Design approved; 7 Access points and controllers delivered |   |
| 26 | 5 Build and test | Install the controller pair in the computer room | Cheektowaga | Andre Harper | 2026-09-15 | 2026-09-15 | 1 | 25 Build the controller pair; 15 Set up VLANs, addresses and firewall openings, all buildings | Computer room only. No floor work. |
| 27 | 5 Build and test | Set up MobiControl, device profiles and certificates | EBDC shop | Kyle Jones | 2026-09-11 | 2026-09-15 | 3 | 14 Design approved; 4 Licenses received (access points, MobiControl, Velocity) | Certificates are done last, on September 15, after Gary finishes the sign-on server and directory account on September 14. |
| 28 | 5 Build and test | Build the 22 WMS screens in Velocity | EBDC shop | Kyle Jones | 2026-09-16 | 2026-09-22 | 5 | 27 Set up MobiControl, device profiles and certificates |   |
| 29 | 5 Build and test | System test: all 22 screens on one handheld, one truck mount, one printer | Cheektowaga (IT) | Kyle Jones, Gary Parker | 2026-09-23 | 2026-09-25 | 3 | 28 Build the 22 WMS screens in Velocity; 18 Create 95 IBM i session names; 19 Refresh the WMS test library; 20 Turn on encrypted terminal connection (port 992) on the IBM i; 21 Collect sample labels and badges for system test; 6 Standard handhelds and spare batteries delivered; 8 Truck-mount … | Gary is needed all three days. |
| 30 | 5 Build and test | Write training guide and quick-reference cards | EBDC shop | Elijah Clark | 2026-09-23 | 2026-09-24 | 2 | 28 Build the 22 WMS screens in Velocity |   |
| 31 | 6 Dunkirk (pilot) | Install 6 access points | Dunkirk | Vincent Diaz, 1 technician | 2026-09-16 | 2026-09-16 | 1 | 22 Cabling, Dunkirk; 26 Install the controller pair in the computer room; 7 Access points and controllers delivered | Needs the lift, which is shared with maintenance. |
| 32 | 6 Dunkirk (pilot) | Wireless survey | Dunkirk | Andre Harper | 2026-09-17 | 2026-09-17 | 1 | 31 Install 6 access points |   |
| 33 | 6 Dunkirk (pilot) | Held open: wireless corrections, if needed | Dunkirk | Andre Harper, Vincent Diaz, 1 technician | 2026-09-18 | 2026-09-18 | 1 | 32 Wireless survey | Last day Andre and Vincent are free before September 28. |
| 34 | 6 Dunkirk (pilot) | Training sign-up lists due | Dunkirk | Brandon Aguilar | 2026-09-17 | 2026-09-24 | 6 | Nothing | One week before the first session. |
| 35 | 6 Dunkirk (pilot) | Set up and label 12 devices | EBDC shop | 1 technician | 2026-09-28 | 2026-09-28 | 1 | 29 System test |   |
| 36 | 6 Dunkirk (pilot) | Fit new computers on 2 trucks | Dunkirk | Vincent Diaz | 2026-09-29 | 2026-09-29 | 1 | 35 Set up and label 12 devices |   |
| 37 | 6 Dunkirk (pilot) | Training: 14 people, 2 sessions | Dunkirk | Elijah Clark | 2026-10-01 | 2026-10-01 | 1 | 30 Write training guide and quick-reference cards; 35 Set up and label 12 devices; 34 Training sign-up lists due | Friday October 2 is open for anyone who misses. |
| 38 | 6 Dunkirk (pilot) | Readiness call, 2:00 p.m.: go or no-go | Office / phone | Joyce Lawrence, Ingrid Reyes, Gary Parker, Brandon Aguilar | 2026-10-01 | 2026-10-01 | 1 | 32 Wireless survey; 36 Fit new computers on 2 trucks |   |
| 39 | 6 Dunkirk (pilot) | GO LIVE: Saturday noon to Sunday 4:00 p.m. | Dunkirk | Kyle Jones, Vincent Diaz | 2026-10-03 | 2026-10-04 | 2 | 37 Training: 14 people, 2 sessions; 38 Readiness call, 2:00 p.m.: go or no-go |   |
| 40 | 6 Dunkirk (pilot) | On-site support, first working day | Dunkirk | Vincent Diaz | 2026-10-05 | 2026-10-05 | 1 | 39 GO LIVE: Saturday noon to Sunday 4:00 p.m. |   |
| 41 | 6 Dunkirk (pilot) | Pilot: 10 business days with phone support | Dunkirk | Kyle Jones, EBDC service desk | 2026-10-05 | 2026-10-16 | 10 | 39 GO LIVE: Saturday noon to Sunday 4:00 p.m. | Service desk takes the calls October 8, 9, 13, 14 and 15. Dropped sessions are counted October 5 to 9. |
| 42 | 6 Dunkirk (pilot) | Pilot review; pilot accepted in writing | Office / phone | Joyce Lawrence, Ingrid Reyes, Kyle Jones, Gary Parker, Brandon Aguilar | 2026-10-19 | 2026-10-19 | 1 | 41 Pilot: 10 business days with phone support | Services invoice, 20 percent. Must be signed by Friday, October 23 for Batavia to go live. |
| 43 | 6 Dunkirk (pilot) | Remove 4 old access points; collect and wipe old devices | Dunkirk | 1 technician | 2026-10-20 | 2026-10-20 | 1 | 42 Pilot review; pilot accepted in writing |   |
| 44 | 7 Batavia | Install 14 access points | Batavia | Vincent Diaz, 1 technician | 2026-09-30 | 2026-10-01 | 2 | 23 Cabling, Batavia; 26 Install the controller pair in the computer room; 7 Access points and controllers delivered |   |
| 45 | 7 Batavia | Set up and label 25 devices | EBDC shop | 1 technician | 2026-10-02 | 2026-10-05 | 2 | 29 System test; 35 Set up and label 12 devices |   |
| 46 | 7 Batavia | Wireless survey | Batavia | Andre Harper | 2026-10-05 | 2026-10-05 | 1 | 44 Install 14 access points | First day Andre is free after September 18. |
| 47 | 7 Batavia | Held open: wireless corrections, if needed | Batavia | Andre Harper, Vincent Diaz, 1 technician | 2026-10-06 | 2026-10-06 | 1 | 46 Wireless survey |   |
| 48 | 7 Batavia | Fit new computers on 5 trucks | Batavia | Vincent Diaz | 2026-10-07 | 2026-10-08 | 2 | 45 Set up and label 25 devices | 4 trucks, then 1. |
| 49 | 7 Batavia | Training sign-up lists due | Batavia | Brandon Aguilar | 2026-10-08 | 2026-10-15 | 6 | Nothing | One week before the first session. |
| 50 | 7 Batavia | Training: 36 people, 4 sessions | Batavia | Elijah Clark | 2026-10-22 | 2026-10-23 | 2 | 30 Write training guide and quick-reference cards; 45 Set up and label 25 devices; 49 Training sign-up lists due | 18 people each day. |
| 51 | 7 Batavia | Readiness call, 2:00 p.m.: go or no-go | Office / phone | Joyce Lawrence, Ingrid Reyes, Gary Parker, Brandon Aguilar | 2026-10-22 | 2026-10-22 | 1 | 46 Wireless survey; 48 Fit new computers on 5 trucks; 42 Pilot review; pilot accepted in writing |   |
| 52 | 7 Batavia | GO LIVE: Saturday noon to Sunday 4:00 p.m. | Batavia | Kyle Jones, Vincent Diaz | 2026-10-24 | 2026-10-25 | 2 | 50 Training: 36 people, 4 sessions; 51 Readiness call, 2:00 p.m.: go or no-go; 42 Pilot review; pilot accepted in writing | Cannot start until the pilot is accepted. |
| 53 | 7 Batavia | On-site support, first 2 working days | Batavia | Vincent Diaz | 2026-10-26 | 2026-10-27 | 2 | 52 GO LIVE: Saturday noon to Sunday 4:00 p.m. |   |
| 54 | 7 Batavia | Support week (phone after the on-site days) | Batavia | Kyle Jones, EBDC service desk | 2026-10-26 | 2026-10-30 | 5 | 52 GO LIVE: Saturday noon to Sunday 4:00 p.m. | Dropped sessions are counted this week. |
| 55 | 7 Batavia | Remove 9 old access points; collect and wipe old devices | Batavia | 1 technician | 2026-10-29 | 2026-10-29 | 1 | 52 GO LIVE: Saturday noon to Sunday 4:00 p.m. | Old equipment stays for three full working days first. |
| 56 | 7 Batavia | Site acceptance signed | Office / phone | Joyce Lawrence | 2026-11-02 | 2026-11-02 | 1 | 54 Support week (phone after the on-site days) | Services invoice, 20 percent. |

… (22 more rows in the original file)

**Sheet: Calendar**

| Calendar: who is in which building, day by day |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Read across for the week. A number in brackets is how many EBDC technicians. Yellow: days held open in case a fix is needed. Grey: no floor work allowed, or a holiday. Floor work is 7:00 a.m. to 3:30 p.m. except where shown; Brandon supplies a lift and an escort. Weekly call: Wednesdays at 10:00 … |   |   |   |   |   |   |   |
| Week of Aug 24 | Mon Aug 24 | Tue Aug 25 | Wed Aug 26 | Thu Aug 27 | Fri Aug 28 | Sat Aug 29 | Sun Aug 30 |
| Cheektowaga |   |   |   |   |   |   |   |
| Batavia |   |   |   |   |   |   |   |
| Dunkirk |   |   |   |   |   |   |   |
| Not in a building |   | Plan sent to LPF | Delivery: printers, cradles | Owners' meeting: plan accepted | Design |   |   |
| Week of Aug 31 | Mon Aug 31 | Tue Sep 1 | Wed Sep 2 | Thu Sep 3 | Fri Sep 4 | Sat Sep 5 | Sun Sep 6 |
| No floor work in any building (schools reopening), August 31 to September 11 |   |   |   |   |   |   |   |
| Cheektowaga |   |   |   |   |   |   |   |
| Batavia |   |   |   |   |   |   |   |
| Dunkirk |   |   |   |   |   |   |   |
| Not in a building | Design | Design | Design<br>Design document sent. Delivery: standard handhelds | LPF reviews design | LPF reviews design |   |   |
| Week of Sep 7 | Mon Sep 7 | Tue Sep 8 | Wed Sep 9 | Thu Sep 10 | Fri Sep 11 | Sat Sep 12 | Sun Sep 13 |
| No floor work in any building, through Friday, September 11. Labor Day Monday |   |   |   |   |   |   |   |
| Cheektowaga |   |   |   |   |   |   |   |
| Batavia |   |   |   |   |   |   |   |
| Dunkirk |   |   |   |   |   |   |   |
| Not in a building | Holiday | LPF reviews design | LPF reviews design<br>Delivery: access points, controllers | LPF reviews design<br>DESIGN APPROVED (Gary) | Build controllers (Andre)<br>MobiControl setup (Kyle) |   |   |
| Week of Sep 14 | Mon Sep 14 | Tue Sep 15 | Wed Sep 16 | Thu Sep 17 | Fri Sep 18 | Sat Sep 19 | Sun Sep 20 |
| Cheektowaga |   | Controllers into computer room (Andre) |   |   |   |   |   |
| Batavia |   |   |   |   |   |   |   |
| Dunkirk | Electrician: cabling | Electrician: cabling | Install 6 access points (Vincent + 1). Lift needed | Wireless survey (Andre) | HELD OPEN: wireless fixes. Lift needed |   |   |
| Not in a building | Build controllers (Andre)<br>MobiControl setup (Kyle)<br>Due from Gary: VLANs, firewall, sign-on server | MobiControl setup (Kyle) | WMS screens (Kyle) | WMS screens (Kyle) | WMS screens (Kyle) |   |   |
| Week of Sep 21 | Mon Sep 21 | Tue Sep 22 | Wed Sep 23 | Thu Sep 24 | Fri Sep 25 | Sat Sep 26 | Sun Sep 27 |
| Period-end count September 26 and 27: no go-live |   |   |   |   |   |   |   |
| Cheektowaga |   |   | System test in IT office (Kyle, Gary) | System test in IT office (Kyle, Gary) | System test in IT office (Kyle, Gary) |   |   |
| Batavia | Electrician: cabling | Electrician: cabling | Electrician: cabling | Electrician: cabling | Electrician: cabling |   |   |
| Dunkirk |   |   |   |   |   |   |   |
| Not in a building | WMS screens (Kyle) | WMS screens (Kyle)<br>Due from Gary: session names, test library. Delivery: truck computers | Write training guide (Elijah) | Write training guide (Elijah)<br>Dunkirk sign-up lists due (Brandon) |   |   |   |
| Week of Sep 28 | Mon Sep 28 | Tue Sep 29 | Wed Sep 30 | Thu Oct 1 | Fri Oct 2 | Sat Oct 3 | Sun Oct 4 |
| Cheektowaga | Electrician: cabling | Electrician: cabling | Electrician: cabling | Electrician: cabling | Electrician: cabling |   |   |
| Batavia |   |   | Install access points (Vincent + 1). Lift needed | Install access points (Vincent + 1). Lift needed |   |   |   |
| Dunkirk |   | New computers on 2 trucks (Vincent) |   | TRAINING: 14 people (Early 8, Late 6) |   | GO LIVE from noon (Kyle, Vincent) | GO LIVE until 4:00 p.m. (Kyle, Vincent) |
| Not in a building | Set up Dunkirk devices |   |   | 2:00 p.m. readiness call, Dunkirk | Set up Batavia devices |   |   |
| Week of Oct 5 | Mon Oct 5 | Tue Oct 6 | Wed Oct 7 | Thu Oct 8 | Fri Oct 9 | Sat Oct 10 | Sun Oct 11 |
| Cheektowaga | Electrician: cabling | Electrician: cabling | Electrician: cabling | Electrician: cabling | Electrician: cabling |   |   |
| Batavia | Wireless survey (Andre) | HELD OPEN: wireless fixes. Lift needed | New computers on 4 trucks (Vincent) | New computer on 1 truck (Vincent) |   |   |   |
| Dunkirk | On-site support (Vincent)<br>Pilot, phone support | Pilot, phone support | Pilot, phone support | Pilot, phone support | Pilot, phone support |   |   |
| Not in a building | Set up Batavia devices | Delivery: cold-storage handhelds | Set up Cheektowaga devices | Set up Cheektowaga devices | Set up Cheektowaga devices |   |   |
| Week of Oct 12 | Mon Oct 12 | Tue Oct 13 | Wed Oct 14 | Thu Oct 15 | Fri Oct 16 | Sat Oct 17 | Sun Oct 18 |
| Cheektowaga | Install access points (Vincent + 1). Lift needed | FREEZER access points, 6 a.m. to noon (Vincent + 1). Lift needed | FREEZER access points, 6 a.m. to noon (Vincent + 1). Lift needed | Install access points (Vincent + 1). Lift needed | Install access points (Vincent + 1). Lift needed |   |   |
| Batavia |   |   |   |   |   |   |   |
| Dunkirk | Pilot, phone support | Pilot, phone support | Pilot, phone support | Pilot, phone support | Pilot, phone support |   |   |
| Not in a building |   |   |   | Batavia sign-up lists due (Brandon) |   |   |   |
| Week of Oct 19 | Mon Oct 19 | Tue Oct 20 | Wed Oct 21 | Thu Oct 22 | Fri Oct 23 | Sat Oct 24 | Sun Oct 25 |
| Cheektowaga | Install access points (Vincent + 1). Lift needed | Wireless survey (Andre, escort)<br>New computers on 4 trucks (Vincent) | Wireless survey (Andre, escort)<br>New computers on 4 trucks (Vincent) | Wireless survey (Andre, escort)<br>New computers on 4 trucks (Vincent) | Wireless fixes (2). Lift needed<br>New computers on 2 trucks (Vincent) |   |   |
| Batavia |   |   |   | TRAINING: 18 people (Day 10, Night 8) | TRAINING: 18 people (Day 10, Night 8) | GO LIVE from noon (Kyle, Vincent) | GO LIVE until 4:00 p.m. (Kyle, Vincent) |
| Dunkirk |   | Take out old equipment (1). Lift needed |   |   |   |   |   |
| Not in a building | PILOT REVIEW; pilot accepted (Joyce) |   |   | 2:00 p.m. readiness call, Batavia |   |   |   |
| Week of Oct 26 | Mon Oct 26 | Tue Oct 27 | Wed Oct 28 | Thu Oct 29 | Fri Oct 30 | Sat Oct 31 | Sun Nov 1 |
| Period-end count October 31 and November 1: no go-live |   |   |   |   |   |   |   |
| Cheektowaga | Re-check fixes (Andre) | HELD OPEN: freezer fixes, 6 a.m. to noon. Lift needed | HELD OPEN: freezer fixes, 6 a.m. to noon. Lift needed |   |   |   |   |
| Batavia | On-site support (Vincent) | On-site support (Vincent) | Phone support | Take out old equipment (1). Lift needed<br>Phone support | Phone support |   |   |
| Dunkirk |   |   |   |   |   |   |   |
| Not in a building | Cheektowaga sign-up lists due (Brandon) |   |   |   |   |   |   |
| Week of Nov 2 | Mon Nov 2 | Tue Nov 3 | Wed Nov 4 | Thu Nov 5 | Fri Nov 6 | Sat Nov 7 | Sun Nov 8 |
| Cheektowaga | TRAINING: 28 people (Day 10, Evening 8, Night 10) | TRAINING: 27 people (Day 10, Evening 7, Night 10) | TRAINING: 26 people (Day 9, Evening 7, Night 10) | TRAINING: 27 people (Day 9, Night 9 + 9) |   | GO LIVE from noon (Kyle, Vincent, Andre + 1) | GO LIVE until 4:00 p.m. (Kyle, Vincent + 1) |
| Batavia |   |   |   |   |   |   |   |
| Dunkirk |   |   |   |   |   |   |   |

… (19 more rows in the original file)

**Sheet: Bar chart**

| Bar chart: every task by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The bars follow the dates on the Task list sheet. If a date changes there, the bar moves. The Calendar and Training sheets are typed and must be changed by hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Task | Start | Finish | Aug 17 |   |   |   |   |   |   | Aug 24 |   |   |   |   |
|   |   |   |   | 2026-08-17 | 2026-08-18 | 2026-08-19 | 2026-08-20 | 2026-08-21 | 2026-08-22 | 2026-08-23 | 2026-08-24 | 2026-08-25 | 2026-08-26 | 2026-08-27 | 2026-08-28 |
| 1 | Send the project plan to LPF | 2026-08-25 | 2026-08-25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | Owners' meeting: plan accepted | 2026-08-27 | 2026-08-27 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | Weekly call, Wednesdays at 10:00 a.m. | 2026-09-02 | 2026-11-25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | Licenses received (access points, MobiControl, Velocity) | 2026-08-19 | 2026-08-19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Printers, charge cradles and freezer antennas delivered | 2026-08-26 | 2026-08-26 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | Standard handhelds and spare batteries delivered | 2026-09-02 | 2026-09-02 |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | Access points and controllers delivered | 2026-09-09 | 2026-09-09 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | Truck-mount computers and mount kits delivered | 2026-09-22 | 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | Cold-storage handhelds delivered (last delivery) | 2026-10-06 | 2026-10-06 |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | Wireless and controller design | 2026-08-28 | 2026-09-02 |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Device, MobiControl and Velocity design | 2026-08-28 | 2026-08-31 |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | Design document sent to LPF | 2026-09-02 | 2026-09-02 |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | LPF reviews the design (5 business days) | 2026-09-03 | 2026-09-10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | Design approved | 2026-09-10 | 2026-09-10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 | Set up VLANs, addresses and firewall openings, all buildings | 2026-08-28 | 2026-09-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | Set up RADIUS sign-on server and certificate template | 2026-08-28 | 2026-09-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 | Create read-only directory account for MobiControl | 2026-08-28 | 2026-09-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | Create 95 IBM i session names | 2026-09-14 | 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 | Refresh the WMS test library | 2026-09-14 | 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | Turn on encrypted terminal connection (port 992) on the IBM i | 2026-09-14 | 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 | Collect sample labels and badges for system test | 2026-09-14 | 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 | Cabling, Dunkirk | 2026-09-14 | 2026-09-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 | Cabling, Batavia | 2026-09-21 | 2026-09-25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 | Cabling, Cheektowaga, including freezer | 2026-09-28 | 2026-10-09 |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 | Build the controller pair | 2026-09-11 | 2026-09-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 | Install the controller pair in the computer room | 2026-09-15 | 2026-09-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 | Set up MobiControl, device profiles and certificates | 2026-09-11 | 2026-09-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 | Build the 22 WMS screens in Velocity | 2026-09-16 | 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 | System test: all 22 screens on one handheld, one truck mount, one printer | 2026-09-23 | 2026-09-25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 | Write training guide and quick-reference cards | 2026-09-23 | 2026-09-24 |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 | Dunkirk: Install 6 access points | 2026-09-16 | 2026-09-16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 | Dunkirk: Wireless survey | 2026-09-17 | 2026-09-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 | Dunkirk: Held open: wireless corrections, if needed | 2026-09-18 | 2026-09-18 |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 | Dunkirk: Training sign-up lists due | 2026-09-17 | 2026-09-24 |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 | Dunkirk: Set up and label 12 devices | 2026-09-28 | 2026-09-28 |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 | Dunkirk: Fit new computers on 2 trucks | 2026-09-29 | 2026-09-29 |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 | Dunkirk: Training: 14 people, 2 sessions | 2026-10-01 | 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 | Dunkirk: Readiness call, 2:00 p.m.: go or no-go | 2026-10-01 | 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 | Dunkirk: GO LIVE: Saturday noon to Sunday 4:00 p.m. | 2026-10-03 | 2026-10-04 |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 | Dunkirk: On-site support, first working day | 2026-10-05 | 2026-10-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 | Dunkirk: Pilot: 10 business days with phone support | 2026-10-05 | 2026-10-16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 42 | Dunkirk: Pilot review; pilot accepted in writing | 2026-10-19 | 2026-10-19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 | Dunkirk: Remove 4 old access points; collect and wipe old devices | 2026-10-20 | 2026-10-20 |   |   |   |   |   |   |   |   |   |   |   |   |
| 44 | Batavia: Install 14 access points | 2026-09-30 | 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 | Batavia: Set up and label 25 devices | 2026-10-02 | 2026-10-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| 46 | Batavia: Wireless survey | 2026-10-05 | 2026-10-05 |   |   |   |   |   |   |   |   |   |   |   |   |
| 47 | Batavia: Held open: wireless corrections, if needed | 2026-10-06 | 2026-10-06 |   |   |   |   |   |   |   |   |   |   |   |   |
| 48 | Batavia: Fit new computers on 5 trucks | 2026-10-07 | 2026-10-08 |   |   |   |   |   |   |   |   |   |   |   |   |
| 49 | Batavia: Training sign-up lists due | 2026-10-08 | 2026-10-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 | Batavia: Training: 36 people, 4 sessions | 2026-10-22 | 2026-10-23 |   |   |   |   |   |   |   |   |   |   |   |   |
| 51 | Batavia: Readiness call, 2:00 p.m.: go or no-go | 2026-10-22 | 2026-10-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 52 | Batavia: GO LIVE: Saturday noon to Sunday 4:00 p.m. | 2026-10-24 | 2026-10-25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 53 | Batavia: On-site support, first 2 working days | 2026-10-26 | 2026-10-27 |   |   |   |   |   |   |   |   |   |   |   |   |
| 54 | Batavia: Support week (phone after the on-site days) | 2026-10-26 | 2026-10-30 |   |   |   |   |   |   |   |   |   |   |   |   |
| 55 | Batavia: Remove 9 old access points; collect and wipe old devices | 2026-10-29 | 2026-10-29 |   |   |   |   |   |   |   |   |   |   |   |   |
| 56 | Batavia: Site acceptance signed | 2026-11-02 | 2026-11-02 |   |   |   |   |   |   |   |   |   |   |   |   |

… (23 more rows and more columns in the original file)

**Sheet: Training**

| Training: 158 people, 18 sessions of 90 minutes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The days are fixed. The times are proposed so each session falls inside its own shift, mostly near the start or end; Brandon can move them within the same day when he does the sign-up lists. Elijah Clark teaches every session, 10 people at most. |   |   |   |   |   |   |   |
| Session | Building | Day | Shift | Time (proposed) | People | Seats open | Sign-up list due |
| 1 | Dunkirk | 2026-10-01 | Early | 9:30-11:00 a.m. | 8 | 2 | 2026-09-24 |
| 2 | Dunkirk | 2026-10-01 | Late | 12:30-2:00 p.m. | 6 | 4 | 2026-09-24 |
| 3 | Batavia | 2026-10-22 | Day | 12:30-2:00 p.m. | 10 | 0 | 2026-10-15 |
| 4 | Batavia | 2026-10-22 | Night | 6:00-7:30 p.m. | 8 | 2 | 2026-10-15 |
| 5 | Batavia | 2026-10-23 | Day | 12:30-2:00 p.m. | 10 | 0 | 2026-10-15 |
| 6 | Batavia | 2026-10-23 | Night | 6:00-7:30 p.m. | 8 | 2 | 2026-10-15 |
| 7 | Cheektowaga | 2026-11-02 | Day | 12:30-2:00 p.m. | 10 | 0 | 2026-10-26 |
| 8 | Cheektowaga | 2026-11-02 | Evening | 3:00-4:30 p.m. | 8 | 2 | 2026-10-26 |
| 9 | Cheektowaga | 2026-11-02 | Night | 7:00-8:30 p.m. | 10 | 0 | 2026-10-26 |
| 10 | Cheektowaga | 2026-11-03 | Day | 12:30-2:00 p.m. | 10 | 0 | 2026-10-26 |
| 11 | Cheektowaga | 2026-11-03 | Evening | 3:00-4:30 p.m. | 7 | 3 | 2026-10-26 |
| 12 | Cheektowaga | 2026-11-03 | Night | 7:00-8:30 p.m. | 10 | 0 | 2026-10-26 |
| 13 | Cheektowaga | 2026-11-04 | Day | 12:30-2:00 p.m. | 9 | 1 | 2026-10-26 |
| 14 | Cheektowaga | 2026-11-04 | Evening | 3:00-4:30 p.m. | 7 | 3 | 2026-10-26 |
| 15 | Cheektowaga | 2026-11-04 | Night | 7:00-8:30 p.m. | 10 | 0 | 2026-10-26 |
| 16 | Cheektowaga | 2026-11-05 | Day | 12:30-2:00 p.m. | 9 | 1 | 2026-10-26 |
| 17 | Cheektowaga | 2026-11-05 | Night | 7:00-8:30 p.m. | 9 | 1 | 2026-10-26 |
| 18 | Cheektowaga | 2026-11-05 | Night | 8:45-10:15 p.m. | 9 | 1 | 2026-10-26 |
|   |   |   |   | Total people | 158 |   |   |
|   | People off the floor, by day |   |   |   |   |   |   |
|   | Building | Day | People | By shift |   |   |   |
|   | Dunkirk | 2026-10-01 | 14 | Early 8, Late 6 |   |   |   |
|   | Batavia | 2026-10-22 | 18 | Day 10, Night 8 |   |   |   |
|   | Batavia | 2026-10-23 | 18 | Day 10, Night 8 |   |   |   |
|   | Cheektowaga | 2026-11-02 | 28 | Day 10, Evening 8, Night 10 |   |   |   |
|   | Cheektowaga | 2026-11-03 | 27 | Day 10, Evening 7, Night 10 |   |   |   |
|   | Cheektowaga | 2026-11-04 | 26 | Day 9, Evening 7, Night 10 |   |   |   |
|   | Cheektowaga | 2026-11-05 | 27 | Day 9, Night 18 |   |   |   |
| At Dunkirk each session takes the whole shift (8 early, 6 late) off the floor for 90 minutes. At Cheektowaga there is no make-up day after November 5, so anyone who misses a session needs one of the open seats that week. |   |   |   |   |   |   |   |

**Sheet: Notes**

| Dates this schedule works around |   |
|---|---|
| Date | What it is |
| 2026-09-07 | Labor Day. Not a working day. |
| 2026-11-26 | Thanksgiving. Not a working day. |
| 2026-11-27 | Day after Thanksgiving. Not a working day. |
| August 31 to September 11 | No floor work in any building. Schools are reopening. |
| September 26 and 27 | Period-end count. No go-live. |
| October 31 and November 1 | Period-end count. No go-live. |
| November 7 and 8 | Last weekend Joyce will allow a go-live, so each building gets a full week of support before the freeze. |
| November 16 to January 3 | Holiday freeze. No contractors on the floor; no changes to the WMS or the network. Paperwork and phone calls are fine. |
| Columbus Day, Veterans Day | Ordinary working days for both companies. |
| Cheektowaga freezer | Installation only on Tuesdays and Wednesdays, 6:00 a.m. to noon. Surveys any day, with an escort. |
| Vincent Diaz | Not available September 21 to 25. |
| Andre Harper | Not available September 21 to October 2, or October 30 to November 6. Works Saturday, November 7. |
| Kyle Jones | Not available October 8, 9, 13, 14 and 15. The service desk takes support calls on those days. |
| Elijah Clark | Not available September 28 to 30, October 19 to 21, or November 6. |
| Ingrid Reyes | Away September 3 and 4. |
| Service desk | 716-555-0130 |
