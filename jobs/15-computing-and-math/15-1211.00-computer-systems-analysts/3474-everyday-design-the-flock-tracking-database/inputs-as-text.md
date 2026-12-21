# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Flock\_Closeout\_N-25-0597.pdf

[Open the file](inputs/Flock_Closeout_N-25-0597.pdf) · PDF, 4 KB

```
COONEWAH FOODS
Flock Closeout
Flock N-25-0597
Nettleton Complex
Farm
1131  Evergreen
Program
TP  Tray pack, 6.25 lb, 47 days
Grower
204233  Evergreen Road Farms LLC
Placed
09/15/2025
Contract
C-20431
Caught
11/01/2025 to 11/03/2025
Service tech
Jorge Arnold
Closed
11/11/2025  L. Scott
Birds by house
House
Sq ft
Head placed
Mortality
Head sold
Livability %
1
21,500
24,500
830
23,619
96.40
2
21,500
24,300
899
23,355
96.11
3
21,500
24,300
782
23,431
96.42
4
21,500
24,100
834
23,231
96.39
Flock
86,000
97,200
3,345
93,636
96.33
Feed, pounds
Type
Delivered
Picked up
Net fed
% of feed
Starter
127,200
0
127,200
11.8
Grower
317,660
0
317,660
29.6
Finisher
419,680
0
419,680
39.0
Withdrawal
214,700
4,500
210,200
19.6
Total
1,079,240
4,500
1,074,740
100.0
Live haul
Date and plant
Loads
Head
Net lb
DOA
Cond. head
Cond. lb
11/01/2025  NET
7
49,980
319,380
99
146
2,733
11/03/2025  NET
7
43,656
279,800
92
110
2,332
Total
14
93,636
599,180
191
256
5,065
Results
Average weight, lb
6.40
Net lb / head sold
Feed conversion
1.794
Net feed lb / net live lb
Livability, %
96.33
Head sold / head placed
Average age at catch, days
47.9
Days from placement to each load date, weighted by head
Pounds per square foot
6.97
Net lb / measured square feet in the flock’s houses
DOA, %
0.20
DOA / head sold
Condemned, % of pounds
0.85
Condemned lb / net lb
Placed less mortality less sold leaves 219 head not accounted for. Head placed already excludes dead on the chick trucks.
Printed 01/12/2026 for the January 13 session
Page 1 of 1
```

## Flock\_System\_Session\_Notes.docx

[Open the file](inputs/Flock_System_Session_Notes.docx) · Word document, 40 KB

#### Flock Tracking System: notes from the live production sessions

Sessions January 6, 8 and 13, 2026, Tupelo office. Notes by Brittany Bradley, cleaned up 1/14 and read back to everybody who was in the room. Where somebody first said one thing and we settled on another, only what we settled on is here.

##### What this is

Each complex keeps its own Flock Tracker workbook. Lisa’s in Nettleton is the cleanest one and the other two were copied from it years ago. The new system replaces all three with one SQL Server database. Field techs will key visits and mortality from a tablet, the mill and the plant scales will load their tickets overnight, and the office will run schedules and closeouts.

Staying where they are, and not part of this: grower pay and the ranking behind it (the settlement system picks up our closeout numbers), feed formulas and mill inventory, breeder flocks and hatchery setting, medication and lab records (vet group has those), and plant condemnation by reason.

#### January 6: farms, growers, houses, flocks

Guadalupe Long, Roy Pruitt, Lisa Scott

- Three complexes: Nettleton (NET), Okolona (OKO), Russellville (RSV). Each has one hatchery, one feed mill and one plant, and they all go by the complex code. A farm belongs to one complex for good.

- Grower is whoever signs the contract, a person or an LLC. Six-digit grower number, same number as the vendor number in AP. Name, contact person, mailing address, phone, email. Some growers have more than one farm.

- Farm number is four digits and stays with the place, even when it sells. No two farms in the company share a number. Name, road address, county, state, and the gate location (lat/long) so trucks quit going to the mailbox.

- A contract ties one grower to one farm, with a number, a start date and an end date. Only one is in force on a farm at a time. When a farm sells or a contract renews there is a new contract with a new number, and we keep the old one.

- A flock goes with the contract in force on the day the birds are placed, and stays with it. Example: 1131 sold October 1, 2025. The flock placed September 15 was caught in November and closed out to the old grower. Lisa’s sample closeout is that flock.

- Houses are numbered from 1 on each farm, so “House 3” means nothing without the farm. Width, length, square feet, year built, curtain or tunnel. Square feet is not always width times length, because some houses have a room taken out of the end. We keep the measured number. A house can be out of service (1136 House 5) and we still keep its history.

- A flock is the birds placed on a farm together and settled together. Usually that is every house in service. A few big farms run two flocks at once in different houses (1140 does 1–4 and 5–8). A house only ever has one flock in it at a time.

- Flock number is assigned when it goes on the schedule, two or three weeks ahead: complex letter (N, K for Okolona, R), two-digit year, four-digit sequence. Never reused.

- On the schedule we set the planned place date, planned catch date, bird program (small bird, tray pack, big bird) and planned head for each house. Planned numbers stay put after the real ones come in. Target weight and target age come from the program.

- Status goes scheduled, growing, catching, sold, closed. Or cancelled, before chicks arrive.

- Each farm has one service tech. Current one is enough, no history needed, since the visit says who actually went. Techs have an HR employee number, name, phone and complex.

#### January 8: chicks and feed

Roy Pruitt, Tammy Graham

- Chick ticket: one truck, one hatchery, one flock, one date, one strain. It lists the houses it went to and the head for each. Dead on the truck is one count for the whole ticket, and it is already taken out of the head by house.

- A house can be filled off two tickets, a day or so apart, and the second one may come from another complex’s hatchery. Head placed for a house is whatever the tickets add up to.

- Feed ticket: one truck, one mill, one flock. Up to four drops. A drop is one bin, one feed type and pounds. A ticket can have two feed types on it, and the same bin can be on there twice when two compartments went in it.

- Feed goes out a day or two before the chicks do, so it gets charged to a flock that is still only scheduled.

- Leftover feed after a catch gets picked up on its own ticket. Lisa keys those as negative pounds with a P. If it goes to another farm that is a second ticket, a delivery to the other flock.

- Feed, chick and load ticket numbers are only good within the mill, hatchery or plant that printed them. All three places use the same kind of five-digit numbers and they do overlap.

- Bins are labeled on the farm: 1A, 1B, 2A and so on. Each house draws from two bins. On some older farms one bin sits between two houses and feeds both (2/3 at farm 1109). We want to know which houses a bin feeds, and what it holds in pounds.

- Truck and driver just get kept the way they print on the ticket. Nobody wants to maintain a truck list or a driver list.

#### January 13: visits, mortality, live haul, closeout

Jorge Arnold, Tyrone Taylor, Lisa Scott, Guadalupe Long

- One LP-14 per flock per visit. At 1140 Jorge fills out two. Ten-house farms take a second sheet but it is still one visit. There can be two visits to a flock on the same day, so time in matters.

- House readings off the LP-14: temperature, humidity, ammonia, litter score, average weight and water meter. The tracker never had room for humidity and water. We want both. No weights on a pre-placement visit.

- Follow-up items: any number on a visit, each one either for a house or for the whole farm, with a due date and a date done.

- Grower signature, last farm visited and the boot wash boxes stay on paper.

- Mortality: growers count every house every day, dead and culled separately, on the house card on the back of the LP-14. The tracker only gets weekly totals. The new system gets the daily counts.

- Live haul load: one trailer, one flock, one plant, one crew, with a ticket number and date. Gross and tare come off the plant scale, for the whole trailer only. Head is by house, off the catch sheet. The last load out of a house usually finishes up in the next one.

- A load normally goes to the complex’s own plant but can be sent to another one.

- DOA, condemned head and condemned pounds come from the plant a day or two later, by load. Until then they are blank, which is not the same as zero.

- Crews have a code and a name, and they are either ours or contract. Crew codes do not repeat between complexes.

- Lisa closes a flock when the plant numbers and the last feed pickup are in. We record who closed it and when. After that nothing about that flock changes.

##### What has to come out of it

| **Output**                     | **Who uses it**                 | **What it shows**                                                             |
|--------------------------------|---------------------------------|-------------------------------------------------------------------------------|
| Flock closeout                 | Lisa, grower, settlement system | See the sample. Every number on it has to come from the new database.         |
| Placement schedule             | Roy, hatchery managers          | Next four weeks by planned place date and complex: farm, houses, planned head |
| Daily mortality by house       | Techs, Roy                      | Dead and culled by day, and percent of head placed to date                    |
| Feed by mill, day and type     | Tammy                           | Pounds delivered and picked up                                                |
| Open follow-up items           | Jorge, techs                    | Not done, oldest due first, by tech                                           |
| Flocks overdue for a visit     | Jorge                           | Growing flocks with no visit in 8 days                                        |
| Loads waiting on plant numbers | Lisa, Tyrone                    | Loads with no DOA or condemnation yet, by plant                               |

##### Bringing over the old data

- All three trackers, flocks placed July 1, 2025 and later. Anything older stays in the workbooks.

- Weekly mortality from the trackers comes over as one entry per house on the week ending date, all of it under dead, marked as a weekly total so nobody reads it as one bad day.

- On the ten-house farms, Lisa’s “(2)” line is the same flock. It only exists because the workbook stops at eight house columns.

- Old flocks have no planned numbers. Use the actual placed date, first catch date and head as the planned ones. Flocks not caught yet get the placed date plus the program days for the catch.

- The trackers do not have contact person, mailing address, email, gate location, bin capacity, humidity or water. Growers, farms and bins get filled in by AP and the techs after the load. Old visits just stay blank on humidity and water.

- Tracker columns that are added up or figured from other columns do not need to come over. Just say so in the source map.

## Flock\_Tracker\_Nettleton\_Rt4.xlsx

[Open the file](inputs/Flock_Tracker_Nettleton_Rt4.xlsx) · Excel workbook, 264 KB

**Sheet: Flocks**

| Flock No | Status | Farm | Farm Name | Grower No | Grower | Contract No | Prog | Tech | Hatch | Strain | Date Placed | H1 | H2 | H3 | H4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N-25-0428 | Closed | 1109 | Pleasant Grove | 203976 | Pleasant Grove Farms | C-20377 | TP | J Arnold | NET | R708 | 2025-07-03 | 17800 | 17800 | 18300 | 18000 |
| N-25-0431 | Closed | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold | NET | R708 | 2025-07-05 | 28300 | 28700 | 28700 | 28500 |
| N-25-0437 | Closed | 1131 | Evergreen | 204233 | Evergreen Road Farms LLC | C-20431 | TP | J Arnold | NET | C500 | 2025-07-08 | 24100 | 24100 | 24600 | 24400 |
| N-25-0444 | Closed | 1104 | Mud Creek | 204118 | Mud Creek Poultry LLC | C-20418 | TP | J Arnold | NET | R708 | 2025-07-10 | 24100 | 24500 | 24300 | 24300 |
| N-25-0459 | Closed | 1127 | Tilden Bottom | 204552 | Tilden Bottom Poultry LLC | C-20588 | TP | J Arnold | NET | R708 | 2025-07-17 | 28600 | 28700 | 28500 | 28200 |
| N-25-0459 (2) | Closed | 1127 | Tilden Bottom | 204552 | Tilden Bottom Poultry LLC | C-20588 | TP | J Arnold | NET | R708 | 2025-07-17 | 28100 | 28700 |   |   |
| N-25-0471 | Closed | 1113 | Old Union | 204205 | Old Union Broilers LLC | C-20466 | TP | J Arnold | NET | R708 | 2025-07-22 | 23800 | 24300 | 24500 | 23800 |
| N-25-0477 | Closed | 1149 | Hatley | 204388 | Hatley Farms | C-20529 | TP | J Arnold | NET | C500 | 2025-07-25 | 24500 | 23700 | 24700 | 24600 |
| N-25-0491 | Closed | 1118 | Boguefala | 204118 | Mud Creek Poultry LLC | C-20419 | TP | J Arnold | NET | R708 | 2025-07-31 | 24200 | 24200 | 24600 | 24600 |
| N-25-0502 | Closed | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold | NET | R708 | 2025-08-05 |   |   |   |   |
| N-25-0507 | Closed | 1136 | Carolina | 204019 | Carolina Community Farms | C-20702 | TP | J Arnold | NET | R708 | 2025-08-07 | 23700 | 23600 | 23600 | 23800 |
| N-25-0526 | Closed | 1122 | Cardsville | 204340 | Cardsville Farms Inc | C-20512 | TP | J Arnold | NET | R708 | 2025-08-14 | 24100 | 24400 | 24700 | 23800 |
| N-25-0534 | Closed | 1152 | Bigbee Ridge | 204610 | Bigbee Ridge Poultry LLC | C-20615 | TP | J Arnold | NET | C500 | 2025-08-18 | 31500 | 31500 | 31800 |   |
| N-25-0543 | Closed | 1144 | Richmond | 204266 | Richmond Broiler Farm LLC | C-20655 | TP | J Arnold | NET | R708 | 2025-08-22 | 24700 | 24200 | 24600 | 24200 |
| N-25-0582 | Closed | 1109 | Pleasant Grove | 203976 | Pleasant Grove Farms | C-20377 | TP | J Arnold | NET | C500 | 2025-09-08 | 18200 | 18100 | 18100 | 18300 |
| N-25-0581 | Closed | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold | NET | R708 | 2025-09-08 | 28400 | 28400 | 28400 | 28400 |
| N-25-0599 | Closed | 1104 | Mud Creek | 204118 | Mud Creek Poultry LLC | C-20418 | TP | J Arnold | NET | C500 | 2025-09-15 | 24400 | 24400 | 24200 | 24500 |
| N-25-0597 | Closed | 1131 | Evergreen | 204233 | Evergreen Road Farms LLC | C-20431 | TP | J Arnold | NET | C500 | 2025-09-15 | 24500 | 24300 | 24300 | 24100 |
| N-25-0615 | Closed | 1127 | Tilden Bottom | 204552 | Tilden Bottom Poultry LLC | C-20588 | TP | J Arnold | NET | C500 | 2025-09-22 | 28700 | 28100 | 28600 | 28200 |
| N-25-0615 (2) | Closed | 1127 | Tilden Bottom | 204552 | Tilden Bottom Poultry LLC | C-20588 | TP | J Arnold | NET | C500 | 2025-09-22 | 28300 | 28500 |   |   |
| N-25-0628 | Closed | 1113 | Old Union | 204205 | Old Union Broilers LLC | C-20466 | TP | J Arnold | NET | R708 | 2025-09-27 | 24200 | 24400 | 24300 | 23600 |
| N-25-0632 | Closed | 1149 | Hatley | 204388 | Hatley Farms | C-20529 | TP | J Arnold | NET | C500 | 2025-09-30 | 24200 | 23800 | 24300 | 24500 |
| N-25-0647 | Closed | 1118 | Boguefala | 204118 | Mud Creek Poultry LLC | C-20419 | TP | J Arnold | NET | C500 | 2025-10-06 | 24100 | 24300 | 24400 | 24400 |
| N-25-0664 | Closed | 1136 | Carolina | 204019 | Carolina Community Farms | C-20702 | TP | J Arnold | NET | R708 | 2025-10-13 | 23700 | 24100 | 23800 | 23700 |
| N-25-0663 | Closed | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold | NET | R708 | 2025-10-13 |   |   |   |   |
| N-25-0675 | Closed | 1122 | Cardsville | 204340 | Cardsville Farms Inc | C-20512 | TP | J Arnold | NET | C500 | 2025-10-18 | 23900 | 24700 | 24100 | 23900 |
| N-25-0690 | Closed | 1152 | Bigbee Ridge | 204610 | Bigbee Ridge Poultry LLC | C-20615 | TP | J Arnold | NET | R708 | 2025-10-25 | 31700 | 31800 | 32100 |   |
| N-25-0699 | Closed | 1144 | Richmond | 204266 | Richmond Broiler Farm LLC | C-20655 | TP | J Arnold | NET | C500 | 2025-10-29 | 24300 | 24700 | 24300 | 24300 |
| N-25-0734 | Closed | 1109 | Pleasant Grove | 203976 | Pleasant Grove Farms | C-20377 | TP | J Arnold | NET | R708 | 2025-11-12 | 18300 | 18100 | 18100 | 18100 |
| N-25-0735 | Closed | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold | NET | R708 | 2025-11-12 | 28300 | 28100 | 28400 | 28700 |
| N-25-0754 | Sold | 1104 | Mud Creek | 204118 | Mud Creek Poultry LLC | C-20418 | TP | J Arnold | NET | C500 | 2025-11-21 | 24200 | 24100 | 24400 | 24300 |
| N-25-0756 | Catching | 1131 | Evergreen | 204871 | Itawamba Poultry Partners LLC | C-20733 | TP | J Arnold | NET | R708 | 2025-11-22 | 24400 | 24600 | 24600 | 24400 |
| N-25-0771 | Growing | 1127 | Tilden Bottom | 204552 | Tilden Bottom Poultry LLC | C-20588 | TP | J Arnold | NET | C500 | 2025-11-28 | 28400 | 28300 | 28200 | 28400 |
| N-25-0771 (2) | Growing | 1127 | Tilden Bottom | 204552 | Tilden Bottom Poultry LLC | C-20588 | TP | J Arnold | NET | C500 | 2025-11-28 | 28600 | 28200 |   |   |
| N-25-0784 | Growing | 1149 | Hatley | 204388 | Hatley Farms | C-20529 | TP | J Arnold | NET | C500 | 2025-12-03 | 24100 | 23700 | 24600 | 24600 |
| N-25-0783 | Growing | 1113 | Old Union | 204205 | Old Union Broilers LLC | C-20466 | TP | J Arnold | NET | R708 | 2025-12-04 | 23900 | 24500 | 24400 | 24100 |
| N-25-0797 | Growing | 1118 | Boguefala | 204118 | Mud Creek Poultry LLC | C-20419 | TP | J Arnold | NET | C500 | 2025-12-09 | 24700 | 24200 | 24500 | 24400 |
| N-25-0819 | Growing | 1136 | Carolina | 204019 | Carolina Community Farms | C-20702 | TP | J Arnold | NET | C500 | 2025-12-19 | 23700 | 23800 | 24000 | 23900 |
| N-25-0820 | Growing | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold | NET | R708 | 2025-12-19 |   |   |   |   |
| N-25-0827 | Growing | 1122 | Cardsville | 204340 | Cardsville Farms Inc | C-20512 | TP | J Arnold | NET | R708 | 2025-12-22 | 23600 | 24600 | 24300 | 23700 |
| N-25-0843 | Growing | 1152 | Bigbee Ridge | 204610 | Bigbee Ridge Poultry LLC | C-20615 | TP | J Arnold | NET | R708 | 2025-12-30 | 31800 | 31900 | 32100 |   |
| N-26-0006 | Growing | 1144 | Richmond | 204266 | Richmond Broiler Farm LLC | C-20655 | TP | J Arnold | NET | R708 | 2026-01-03 | 24400 | 24500 | 24700 | 24500 |
| N-26-0039 | Sched | 1140 | Brewer | 204497 | Brewer Brothers Poultry LLC | C-20560 | TP | J Arnold |   |   | 2026-01-17 | 28300 | 28400 | 28400 | 28200 |
| N-26-0045 | Sched | 1109 | Pleasant Grove | 203976 | Pleasant Grove Farms | C-20377 | TP | J Arnold |   |   | 2026-01-19 | 18100 | 18100 | 18400 | 18100 |
| N-26-0062 | Sched | 1131 | Evergreen | 204871 | Itawamba Poultry Partners LLC | C-20733 | TP | J Arnold |   |   | 2026-01-26 | 24500 | 24400 | 24400 | 24100 |
| N-26-0061 | Sched | 1104 | Mud Creek | 204118 | Mud Creek Poultry LLC | C-20418 | TP | J Arnold |   |   | 2026-01-27 | 24300 | 24400 | 24600 | 24500 |

… (more columns in the original file)

**Sheet: Farms**

| Farm | Farm Name | Address | Town | St | Zip | County | Grower No | Grower | Phone | Contract No | Contract Start | Contract End | Houses | Tech | Route |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1104 | Mud Creek | 1180 County Road 1409 | Plantersville | MS | 38862 | Lee | 204118 | Mud Creek Poultry LLC | 662-555-0114 | C-20418 | 2021-03-01 | 2028-02-29 | 5 | J Arnold | 4 |
| 1109 | Pleasant Grove | 212 Road 1205 | Nettleton | MS | 38858 | Itawamba | 203976 | Pleasant Grove Farms | 662-555-0127 | C-20377 | 2020-07-01 | 2027-06-30 | 4 | J Arnold | 4 |
| 1113 | Old Union | 3027 Old Union Rd | Shannon | MS | 38868 | Lee | 204205 | Old Union Broilers LLC | 662-555-0138 | C-20466 | 2022-05-01 | 2029-04-30 | 6 | J Arnold | 4 |
| 1118 | Boguefala | 466 County Road 1451 | Mooreville | MS | 38857 | Lee | 204118 | Mud Creek Poultry LLC | 662-555-0114 | C-20419 | 2021-03-01 | 2028-02-29 | 4 | J Arnold | 4 |
| 1122 | Cardsville | 95 Cardsville Cemetery Rd | Fulton | MS | 38843 | Itawamba | 204340 | Cardsville Farms Inc | 662-555-0142 | C-20512 | 2023-01-01 | 2029-12-31 | 6 | J Arnold | 4 |
| 1127 | Tilden Bottom | 2210 Tilden Rd | Fulton | MS | 38843 | Itawamba | 204552 | Tilden Bottom Poultry LLC | 662-555-0155 | C-20588 | 2019-09-01 | 2034-08-31 | 10 | J Arnold | 4 |
| 1131 | Evergreen | 1742 Evergreen Rd | Nettleton | MS | 38858 | Itawamba | 204233 | Evergreen Road Farms LLC | 662-555-0161 | C-20431 | 2021-06-01 | 2025-09-30 | 4 | J Arnold | 4 |
| 1131 | Evergreen | 1742 Evergreen Rd | Nettleton | MS | 38858 | Itawamba | 204871 | Itawamba Poultry Partners LLC | 662-555-0198 | C-20733 | 2025-10-01 | 2032-09-30 | 4 | J Arnold | 4 |
| 1136 | Carolina | 618 Carolina Rd | Nettleton | MS | 38858 | Itawamba | 204019 | Carolina Community Farms | 662-555-0169 | C-20702 | 2025-02-01 | 2030-01-31 | 5 | J Arnold | 4 |
| 1140 | Brewer | 3315 Brewer Rd | Shannon | MS | 38868 | Lee | 204497 | Brewer Brothers Poultry LLC | 662-555-0173 | C-20560 | 2017-11-01 | 2027-10-31 | 8 | J Arnold | 4 |
| 1144 | Richmond | 1409 Richmond Rd | Plantersville | MS | 38862 | Lee | 204266 | Richmond Broiler Farm LLC | 662-555-0180 | C-20655 | 2024-04-01 | 2031-03-31 | 6 | J Arnold | 4 |
| 1149 | Hatley | 60220 Hatley Detroit Rd | Amory | MS | 38821 | Monroe | 204388 | Hatley Farms | 662-555-0184 | C-20529 | 2023-03-01 | 2030-02-28 | 4 | J Arnold | 4 |
| 1152 | Bigbee Ridge | 50114 Bigbee Rd | Amory | MS | 38821 | Monroe | 204610 | Bigbee Ridge Poultry LLC | 662-555-0191 | C-20615 | 2021-08-01 | 2036-07-31 | 3 | J Arnold | 4 |

… (more columns in the original file)

**Sheet: Houses**

| Farm | House | Width | Length | Sq Ft | Year Built | Vent | Bins | In/Out |
|---|---|---|---|---|---|---|---|---|
| 1104 | 1 | 43 | 500 | 21500 | 2006 | TV | 1A, 1B | In |
| 1104 | 2 | 43 | 500 | 21500 | 2006 | TV | 2A, 2B | In |
| 1104 | 3 | 43 | 500 | 21500 | 2006 | TV | 3A, 3B | In |
| 1104 | 4 | 43 | 500 | 21500 | 2006 | TV | 4A, 4B | In |
| 1104 | 5 | 43 | 500 | 21500 | 2006 | TV | 5A, 5B | In |
| 1109 | 1 | 40 | 400 | 16000 | 1991 | CC | 1A, 1B | In |
| 1109 | 2 | 40 | 400 | 16000 | 1991 | CC | 2A, 2/3 | In |
| 1109 | 3 | 40 | 400 | 16000 | 1991 | CC | 2/3, 3A | In |
| 1109 | 4 | 40 | 400 | 16000 | 1991 | CC | 4A, 4B | In |
| 1113 | 1 | 43 | 500 | 21070 | 2012 | TV | 1A, 1B | In |
| 1113 | 2 | 43 | 500 | 21500 | 2012 | TV | 2A, 2B | In |
| 1113 | 3 | 43 | 500 | 21500 | 2012 | TV | 3A, 3B | In |
| 1113 | 4 | 43 | 500 | 21070 | 2012 | TV | 4A, 4B | In |
| 1113 | 5 | 43 | 500 | 21500 | 2018 | TV | 5A, 5B | In |
| 1113 | 6 | 43 | 500 | 21500 | 2018 | TV | 6A, 6B | In |
| 1118 | 1 | 43 | 500 | 21500 | 2009 | TV | 1A, 1B | In |
| 1118 | 2 | 43 | 500 | 21500 | 2009 | TV | 2A, 2B | In |
| 1118 | 3 | 43 | 500 | 21500 | 2009 | TV | 3A, 3B | In |
| 1118 | 4 | 43 | 500 | 21500 | 2009 | TV | 4A, 4B | In |
| 1122 | 1 | 43 | 500 | 21070 | 2015 | TV | 1A, 1B | In |
| 1122 | 2 | 43 | 500 | 21500 | 2015 | TV | 2A, 2B | In |
| 1122 | 3 | 43 | 500 | 21500 | 2015 | TV | 3A, 3B | In |
| 1122 | 4 | 43 | 500 | 21070 | 2015 | TV | 4A, 4B | In |
| 1122 | 5 | 43 | 500 | 21500 | 2015 | TV | 5A, 5B | In |
| 1122 | 6 | 43 | 500 | 21500 | 2015 | TV | 6A, 6B | In |
| 1127 | 1 | 50 | 500 | 25000 | 2019 | TV | 1A, 1B | In |
| 1127 | 2 | 50 | 500 | 25000 | 2019 | TV | 2A, 2B | In |
| 1127 | 3 | 50 | 500 | 25000 | 2019 | TV | 3A, 3B | In |
| 1127 | 4 | 50 | 500 | 25000 | 2019 | TV | 4A, 4B | In |
| 1127 | 5 | 50 | 500 | 25000 | 2019 | TV | 5A, 5B | In |
| 1127 | 6 | 50 | 500 | 25000 | 2019 | TV | 6A, 6B | In |
| 1127 | 7 | 50 | 500 | 25000 | 2019 | TV | 7A, 7B | In |
| 1127 | 8 | 50 | 500 | 25000 | 2019 | TV | 8A, 8B | In |
| 1127 | 9 | 50 | 500 | 25000 | 2019 | TV | 9A, 9B | In |
| 1127 | 10 | 50 | 500 | 25000 | 2019 | TV | 10A, 10B | In |
| 1131 | 1 | 43 | 500 | 21500 | 2003 | TV | 1A, 1B | In |
| 1131 | 2 | 43 | 500 | 21500 | 2003 | TV | 2A, 2B | In |
| 1131 | 3 | 43 | 500 | 21500 | 2003 | TV | 3A, 3B | In |
| 1131 | 4 | 43 | 500 | 21500 | 2003 | TV | 4A, 4B | In |
| 1136 | 1 | 42 | 500 | 21000 | 1999 | TV | 1A, 1B | In |
| 1136 | 2 | 42 | 500 | 21000 | 1999 | TV | 2A, 2B | In |
| 1136 | 3 | 42 | 500 | 21000 | 1999 | TV | 3A, 3B | In |
| 1136 | 4 | 42 | 500 | 21000 | 2004 | TV | 4A, 4B | In |
| 1136 | 5 | 42 | 500 | 21000 | 2004 | TV | 5A, 5B | Out |
| 1140 | 1 | 50 | 500 | 25000 | 2017 | TV | 1A, 1B | In |
| 1140 | 2 | 50 | 500 | 25000 | 2017 | TV | 2A, 2B | In |
| 1140 | 3 | 50 | 500 | 25000 | 2017 | TV | 3A, 3B | In |
| 1140 | 4 | 50 | 500 | 25000 | 2017 | TV | 4A, 4B | In |
| 1140 | 5 | 50 | 500 | 25000 | 2017 | TV | 5A, 5B | In |
| 1140 | 6 | 50 | 500 | 25000 | 2017 | TV | 6A, 6B | In |
| 1140 | 7 | 50 | 500 | 25000 | 2017 | TV | 7A, 7B | In |
| 1140 | 8 | 50 | 500 | 25000 | 2017 | TV | 8A, 8B | In |
| 1144 | 1 | 43 | 500 | 21500 | 2011 | TV | 1A, 1B | In |
| 1144 | 2 | 43 | 500 | 21500 | 2011 | TV | 2A, 2B | In |
| 1144 | 3 | 43 | 500 | 21500 | 2011 | TV | 3A, 3B | In |
| 1144 | 4 | 43 | 500 | 21500 | 2011 | TV | 4A, 4B | In |
| 1144 | 5 | 43 | 500 | 21500 | 2011 | TV | 5A, 5B | In |
| 1144 | 6 | 43 | 500 | 21500 | 2011 | TV | 6A, 6B | In |
| 1149 | 1 | 43 | 500 | 21500 | 2008 | TV | 1A, 1B | In |

… (6 more rows in the original file)

**Sheet: Chicks**

| Chick Tkt | Date | Hatch | Flock No | Farm | Strain | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | Total | Dead on Truck |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17820 | 2025-07-03 | NET | N-25-0428 | 1109 | R708 | 17800 | 17800 | 18300 | 18000 |   |   |   |   | 71900 | 67 |
| 17829 | 2025-07-05 | NET | N-25-0431 | 1140 | R708 | 28300 | 28700 |   |   |   |   |   |   | 57000 | 101 |
| 17830 | 2025-07-05 | NET | N-25-0431 | 1140 | R708 |   |   | 28700 | 28500 |   |   |   |   | 57200 | 114 |
| 17839 | 2025-07-08 | NET | N-25-0437 | 1131 | C500 | 24100 | 24100 | 24600 |   |   |   |   |   | 72800 | 95 |
| 17841 | 2025-07-08 | NET | N-25-0437 | 1131 | C500 |   |   |   | 24400 |   |   |   |   | 24400 | 34 |
| 17848 | 2025-07-10 | NET | N-25-0444 | 1104 | R708 | 24100 | 24500 | 24300 |   |   |   |   |   | 72900 | 17 |
| 17849 | 2025-07-10 | NET | N-25-0444 | 1104 | R708 |   |   |   | 24300 | 24500 |   |   |   | 48800 | 76 |
| 17873 | 2025-07-17 | NET | N-25-0459 | 1127 | R708 | 28600 | 28700 |   |   |   |   |   |   | 57300 | 100 |
| 17874 | 2025-07-17 | NET | N-25-0459 | 1127 | R708 |   |   | 28500 | 28200 |   |   |   |   | 56700 | 92 |
| 17875 | 2025-07-17 | NET | N-25-0459 | 1127 | R708 |   |   |   |   | 28300 | 28600 |   |   | 56900 | 57 |
| 17876 | 2025-07-17 | NET | N-25-0459 | 1127 | R708 |   |   |   |   |   |   | 28600 | 28700 | 57300 | 32 |
| 17877 | 2025-07-17 | NET | N-25-0459 (2) | 1127 | R708 | 28100 | 28700 |   |   |   |   |   |   | 56800 | 51 |
| 17892 | 2025-07-22 | NET | N-25-0471 | 1113 | R708 | 23800 | 24300 | 24500 |   |   |   |   |   | 72600 | 77 |
| 17893 | 2025-07-22 | NET | N-25-0471 | 1113 | R708 |   |   |   | 23800 | 24200 | 24200 |   |   | 72200 | 21 |
| 17905 | 2025-07-25 | NET | N-25-0477 | 1149 | C500 | 24500 | 23700 | 24700 |   |   |   |   |   | 72900 | 38 |
| 17906 | 2025-07-25 | NET | N-25-0477 | 1149 | C500 |   |   |   | 24600 |   |   |   |   | 24600 | 79 |
| 17930 | 2025-07-31 | NET | N-25-0491 | 1118 | R708 | 24200 | 24200 | 24600 |   |   |   |   |   | 73000 | 97 |
| 17931 | 2025-07-31 | NET | N-25-0491 | 1118 | R708 |   |   |   | 24600 |   |   |   |   | 24600 | 84 |
| 17948 | 2025-08-05 | NET | N-25-0502 | 1140 | R708 |   |   |   |   | 28100 | 28200 |   |   | 56300 | 72 |
| 17949 | 2025-08-05 | NET | N-25-0502 | 1140 | R708 |   |   |   |   |   |   | 28700 | 28700 | 57400 | 40 |
| 17957 | 2025-08-07 | NET | N-25-0507 | 1136 | R708 | 23700 | 23600 | 23600 |   |   |   |   |   | 70900 | 53 |
| 17958 | 2025-08-07 | NET | N-25-0507 | 1136 | R708 |   |   |   | 23800 | 24000 |   |   |   | 47800 | 89 |
| 17984 | 2025-08-14 | NET | N-25-0526 | 1122 | R708 | 24100 | 24400 | 24700 |   |   |   |   |   | 73200 | 82 |
| 17985 | 2025-08-14 | NET | N-25-0526 | 1122 | R708 |   |   |   | 23800 | 24500 | 14800 |   |   | 63100 | 61 |
| 17989 | 2025-08-15 | NET | N-25-0526 | 1122 | R708 |   |   |   |   |   | 9900 |   |   | 9900 | 89 |
| 18000 | 2025-08-18 | NET | N-25-0534 | 1152 | C500 | 31500 | 31500 |   |   |   |   |   |   | 63000 | 117 |
| 18001 | 2025-08-18 | NET | N-25-0534 | 1152 | C500 |   |   | 31800 |   |   |   |   |   | 31800 | 14 |
| 18013 | 2025-08-22 | NET | N-25-0543 | 1144 | R708 | 24700 | 24200 | 24600 |   |   |   |   |   | 73500 | 74 |
| 18014 | 2025-08-22 | NET | N-25-0543 | 1144 | R708 |   |   |   | 24200 | 24500 | 24300 |   |   | 73000 | 48 |
| 18080 | 2025-09-08 | NET | N-25-0582 | 1109 | C500 | 18200 | 18100 | 18100 | 18300 |   |   |   |   | 72700 | 75 |
| 18083 | 2025-09-08 | NET | N-25-0581 | 1140 | R708 | 28400 | 28400 |   |   |   |   |   |   | 56800 | 23 |
| 18084 | 2025-09-08 | NET | N-25-0581 | 1140 | R708 |   |   | 28400 | 17000 |   |   |   |   | 45400 | 101 |
| 18069 | 2025-09-09 | OKO | N-25-0581 | 1140 | C500 |   |   |   | 11400 |   |   |   |   | 11400 | 32 |
| 18110 | 2025-09-15 | NET | N-25-0599 | 1104 | C500 | 24400 | 24400 | 24200 |   |   |   |   |   | 73000 | 107 |
| 18111 | 2025-09-15 | NET | N-25-0599 | 1104 | C500 |   |   |   | 24500 | 24100 |   |   |   | 48600 | 32 |
| 18112 | 2025-09-15 | NET | N-25-0597 | 1131 | C500 | 24500 | 24300 | 24300 |   |   |   |   |   | 73100 | 24 |
| 18113 | 2025-09-15 | NET | N-25-0597 | 1131 | C500 |   |   |   | 24100 |   |   |   |   | 24100 | 88 |
| 18137 | 2025-09-22 | NET | N-25-0615 | 1127 | C500 | 28700 | 28100 |   |   |   |   |   |   | 56800 | 95 |
| 18138 | 2025-09-22 | NET | N-25-0615 | 1127 | C500 |   |   | 28600 | 28200 |   |   |   |   | 56800 | 58 |
| 18139 | 2025-09-22 | NET | N-25-0615 | 1127 | C500 |   |   |   |   | 28400 | 28400 |   |   | 56800 | 83 |
| 18140 | 2025-09-22 | NET | N-25-0615 | 1127 | C500 |   |   |   |   |   |   | 28100 | 28700 | 56800 | 79 |
| 18141 | 2025-09-22 | NET | N-25-0615 (2) | 1127 | C500 | 28300 | 17100 |   |   |   |   |   |   | 45400 | 19 |
| 18115 | 2025-09-23 | OKO | N-25-0615 (2) | 1127 | C500 |   | 11400 |   |   |   |   |   |   | 11400 | 52 |
| 18157 | 2025-09-27 | NET | N-25-0628 | 1113 | R708 | 24200 | 24400 | 24300 |   |   |   |   |   | 72900 | 38 |
| 18158 | 2025-09-27 | NET | N-25-0628 | 1113 | R708 |   |   |   | 23600 | 24500 | 14500 |   |   | 62600 | 20 |
| 18134 | 2025-09-29 | OKO | N-25-0628 | 1113 | C500 |   |   |   |   |   | 9800 |   |   | 9800 | 48 |
| 18168 | 2025-09-30 | NET | N-25-0632 | 1149 | C500 | 24200 | 23800 | 24300 |   |   |   |   |   | 72300 | 44 |
| 18169 | 2025-09-30 | NET | N-25-0632 | 1149 | C500 |   |   |   | 14700 |   |   |   |   | 14700 | 23 |
| 18172 | 2025-10-01 | NET | N-25-0632 | 1149 | C500 |   |   |   | 9800 |   |   |   |   | 9800 | 100 |
| 18192 | 2025-10-06 | NET | N-25-0647 | 1118 | C500 | 24100 | 24300 | 24400 |   |   |   |   |   | 72800 | 76 |
| 18193 | 2025-10-06 | NET | N-25-0647 | 1118 | C500 |   |   |   | 24400 |   |   |   |   | 24400 | 88 |
| 18217 | 2025-10-13 | NET | N-25-0664 | 1136 | R708 | 23700 | 24100 | 23800 |   |   |   |   |   | 71600 | 16 |
| 18218 | 2025-10-13 | NET | N-25-0664 | 1136 | R708 |   |   |   | 23700 |   |   |   |   | 23700 | 18 |
| 18219 | 2025-10-13 | NET | N-25-0663 | 1140 | R708 |   |   |   |   | 28600 | 28500 |   |   | 57100 | 42 |
| 18220 | 2025-10-13 | NET | N-25-0663 | 1140 | R708 |   |   |   |   |   |   | 28500 | 16900 | 45400 | 94 |
| 18185 | 2025-10-14 | OKO | N-25-0663 | 1140 | C500 |   |   |   |   |   |   |   | 11300 | 11300 | 19 |
| 18237 | 2025-10-18 | NET | N-25-0675 | 1122 | C500 | 23900 | 24700 | 24100 |   |   |   |   |   | 72700 | 65 |
| 18238 | 2025-10-18 | NET | N-25-0675 | 1122 | C500 |   |   |   | 23900 | 24700 | 24300 |   |   | 72900 | 70 |
| 18265 | 2025-10-25 | NET | N-25-0690 | 1152 | R708 | 31700 | 31800 |   |   |   |   |   |   | 63500 | 89 |

… (32 more rows in the original file)

**Sheet: Mortality**

| Flock No | Wk | Wk Ending | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N-25-0428 | 1 | 2025-07-10 | 257 | 260 | 212 | 297 |   |   |   |   | 1026 |
| N-25-0431 | 1 | 2025-07-12 | 440 | 424 | 350 | 482 |   |   |   |   | 1696 |
| N-25-0437 | 1 | 2025-07-15 | 232 | 261 | 230 | 245 |   |   |   |   | 968 |
| N-25-0444 | 1 | 2025-07-17 | 367 | 288 | 319 | 360 | 262 |   |   |   | 1596 |
| N-25-0428 | 2 | 2025-07-17 | 104 | 98 | 96 | 117 |   |   |   |   | 415 |
| N-25-0431 | 2 | 2025-07-19 | 170 | 226 | 142 | 196 |   |   |   |   | 734 |
| N-25-0437 | 2 | 2025-07-22 | 96 | 122 | 96 | 92 |   |   |   |   | 406 |
| N-25-0444 | 2 | 2025-07-24 | 183 | 145 | 134 | 152 | 104 |   |   |   | 718 |
| N-25-0428 | 3 | 2025-07-24 | 108 | 108 | 90 | 104 |   |   |   |   | 410 |
| N-25-0459 | 1 | 2025-07-24 | 404 | 397 | 351 | 372 | 409 | 424 | 429 | 352 | 3138 |
| N-25-0459 (2) | 1 | 2025-07-24 | 444 | 384 |   |   |   |   |   |   | 828 |
| N-25-0431 | 3 | 2025-07-26 | 175 | 188 | 177 | 169 |   |   |   |   | 709 |
| N-25-0471 | 1 | 2025-07-29 | 237 | 208 | 226 | 238 | 219 | 212 |   |   | 1340 |
| N-25-0437 | 3 | 2025-07-29 | 86 | 111 | 97 | 117 |   |   |   |   | 411 |
| N-25-0444 | 3 | 2025-07-31 | 161 | 116 | 132 | 151 | 116 |   |   |   | 676 |
| N-25-0428 | 4 | 2025-07-31 | 78 | 63 | 87 | 104 |   |   |   |   | 332 |
| N-25-0459 | 2 | 2025-07-31 | 179 | 168 | 133 | 156 | 163 | 171 | 153 | 136 | 1259 |
| N-25-0459 (2) | 2 | 2025-07-31 | 182 | 156 |   |   |   |   |   |   | 338 |
| N-25-0477 | 1 | 2025-08-01 | 274 | 288 | 391 | 311 |   |   |   |   | 1264 |
| N-25-0431 | 4 | 2025-08-02 | 149 | 163 | 112 | 187 |   |   |   |   | 611 |
| N-25-0471 | 2 | 2025-08-05 | 82 | 81 | 105 | 112 | 94 | 113 |   |   | 587 |
| N-25-0437 | 4 | 2025-08-05 | 79 | 110 | 96 | 90 |   |   |   |   | 375 |
| N-25-0444 | 4 | 2025-08-07 | 136 | 97 | 99 | 153 | 100 |   |   |   | 585 |
| N-25-0428 | 5 | 2025-08-07 | 110 | 97 | 83 | 108 |   |   |   |   | 398 |
| N-25-0491 | 1 | 2025-08-07 | 204 | 291 | 327 | 296 |   |   |   |   | 1118 |
| N-25-0459 | 3 | 2025-08-07 | 146 | 155 | 135 | 143 | 201 | 183 | 187 | 133 | 1283 |
| N-25-0459 (2) | 3 | 2025-08-07 | 206 | 144 |   |   |   |   |   |   | 350 |
| N-25-0477 | 2 | 2025-08-08 | 120 | 147 | 134 | 126 |   |   |   |   | 527 |
| N-25-0431 | 5 | 2025-08-09 | 161 | 203 | 174 | 183 |   |   |   |   | 721 |
| N-25-0471 | 3 | 2025-08-12 | 100 | 79 | 112 | 101 | 76 | 91 |   |   | 559 |
| N-25-0437 | 5 | 2025-08-12 | 100 | 169 | 96 | 133 |   |   |   |   | 498 |
| N-25-0502 | 1 | 2025-08-12 |   |   |   |   | 286 | 246 | 225 | 274 | 1031 |
| N-25-0444 | 5 | 2025-08-14 | 128 | 128 | 146 | 175 | 109 |   |   |   | 686 |
| N-25-0428 | 6 | 2025-08-14 | 116 | 139 | 146 | 148 |   |   |   |   | 549 |
| N-25-0491 | 2 | 2025-08-14 | 75 | 118 | 135 | 154 |   |   |   |   | 482 |
| N-25-0459 | 4 | 2025-08-14 | 135 | 158 | 112 | 110 | 163 | 178 | 133 | 127 | 1116 |
| N-25-0459 (2) | 4 | 2025-08-14 | 164 | 145 |   |   |   |   |   |   | 309 |
| N-25-0507 | 1 | 2025-08-14 | 277 | 337 | 233 | 232 | 271 |   |   |   | 1350 |
| N-25-0477 | 3 | 2025-08-15 | 107 | 156 | 131 | 147 |   |   |   |   | 541 |
| N-25-0431 | 6 | 2025-08-16 | 209 | 247 | 169 | 237 |   |   |   |   | 862 |
| N-25-0428 | 7 | 2025-08-18 | 98 | 95 | 80 | 109 |   |   |   |   | 382 |
| N-25-0471 | 4 | 2025-08-19 | 90 | 79 | 90 | 89 | 74 | 88 |   |   | 510 |
| N-25-0437 | 6 | 2025-08-19 | 127 | 171 | 130 | 130 |   |   |   |   | 558 |
| N-25-0502 | 2 | 2025-08-19 |   |   |   |   | 97 | 114 | 97 | 103 | 411 |
| N-25-0431 | 7 | 2025-08-20 | 148 | 162 | 133 | 184 |   |   |   |   | 627 |
| N-25-0444 | 6 | 2025-08-21 | 186 | 155 | 163 | 181 | 173 |   |   |   | 858 |
| N-25-0491 | 3 | 2025-08-21 | 79 | 106 | 114 | 96 |   |   |   |   | 395 |
| N-25-0526 | 1 | 2025-08-21 | 393 | 323 | 265 | 439 | 373 | 360 |   |   | 2153 |
| N-25-0459 | 5 | 2025-08-21 | 183 | 178 | 114 | 144 | 195 | 192 | 154 | 131 | 1291 |
| N-25-0459 (2) | 5 | 2025-08-21 | 156 | 194 |   |   |   |   |   |   | 350 |
| N-25-0507 | 2 | 2025-08-21 | 117 | 118 | 98 | 89 | 99 |   |   |   | 521 |
| N-25-0477 | 4 | 2025-08-22 | 96 | 105 | 158 | 107 |   |   |   |   | 466 |
| N-25-0437 | 7 | 2025-08-24 | 100 | 135 | 142 | 110 |   |   |   |   | 487 |
| N-25-0444 | 7 | 2025-08-25 | 127 | 88 | 113 | 150 | 122 |   |   |   | 600 |
| N-25-0534 | 1 | 2025-08-25 | 297 | 299 | 339 |   |   |   |   |   | 935 |
| N-25-0471 | 5 | 2025-08-26 | 102 | 100 | 101 | 106 | 103 | 83 |   |   | 595 |
| N-25-0502 | 3 | 2025-08-26 |   |   |   |   | 91 | 120 | 95 | 114 | 420 |
| N-25-0491 | 4 | 2025-08-28 | 60 | 83 | 98 | 120 |   |   |   |   | 361 |
| N-25-0526 | 2 | 2025-08-28 | 159 | 153 | 125 | 153 | 141 | 163 |   |   | 894 |

… (200 more rows in the original file)

**Sheet: Feed**

| Feed Tkt | Date | Flock No | Farm | Mill | Truck | Driver | Bin 1 | Feed 1 | Lbs 1 | Bin 2 | Feed 2 | Lbs 2 | Bin 3 | Feed 3 | Lbs 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61339 | 2025-07-01 | N-25-0428 | 1109 | NET | 327 | D26 | 1A | S | 14320 | 1B | S | 17300 | 2A | S | 14140 |
| 61466 | 2025-07-03 | N-25-0431 | 1140 | NET | 324 | D14 | 1A | S | 16180 | 1B | S | 17840 | 2A | S | 12580 |
| 61467 | 2025-07-03 | N-25-0431 | 1140 | NET | 315 | D07 | 2B | S | 17280 | 3A | S | 15020 | 3B | S | 13680 |
| 61584 | 2025-07-05 | N-25-0437 | 1131 | NET | 311 | D19 | 1A | S | 14940 | 1B | S | 17960 | 2A | S | 14860 |
| 61765 | 2025-07-08 | N-25-0444 | 1104 | NET | 318 | D11 | 1A | S | 20540 | 1B | S | 25680 |   |   |   |
| 61766 | 2025-07-08 | N-25-0444 | 1104 | NET | 324 | D26 | 2A | S | 16960 | 2B | S | 14300 | 3A | S | 14900 |
| 61955 | 2025-07-11 | N-25-0428 | 1109 | NET | 320 | D11 | 2/3 | S | 14320 | 3A | S | 14660 | 4A | S | 17480 |
| 62151 | 2025-07-14 | N-25-0431 | 1140 | NET | 324 | D19 | 4A | S | 15460 | 4B | S | 14940 | 1A | S | 14980 |
| 62218 | 2025-07-15 | N-25-0437 | 1131 | NET | 327 | D22 | 2B | S | 13500 | 3A | S | 16140 | 3B | S | 15300 |
| 62222 | 2025-07-15 | N-25-0459 | 1127 | NET | 320 | D22 | 1A | S | 22880 | 1B | S | 24380 |   |   |   |
| 62223 | 2025-07-15 | N-25-0459 | 1127 | NET | 318 | D19 | 2A | S | 10880 | 2B | S | 11480 | 3A | S | 9980 |
| 62224 | 2025-07-15 | N-25-0459 | 1127 | NET | 320 | D19 | 4A | S | 21460 | 4B | S | 23840 |   |   |   |
| 62279 | 2025-07-16 | N-25-0428 | 1109 | NET | 315 | D14 | 4B | G | 22140 | 1A | G | 23100 |   |   |   |
| 62345 | 2025-07-17 | N-25-0431 | 1140 | NET | 327 | D26 | 1B | G | 26000 | 2A | G | 22200 |   |   |   |
| 62470 | 2025-07-19 | N-25-0428 | 1109 | NET | 315 | D22 | 1B | G | 20640 | 2A | G | 27120 |   |   |   |
| 62471 | 2025-07-19 | N-25-0431 | 1140 | NET | 318 | D07 | 2B | G | 26000 | 3A | G | 21440 |   |   |   |
| 62472 | 2025-07-19 | N-25-0437 | 1131 | NET | 320 | D26 | 4A | S | 23560 | 4B | G | 24340 |   |   |   |
| 62473 | 2025-07-19 | N-25-0444 | 1104 | NET | 318 | D19 | 3B | S | 26020 | 4A | S | 19460 |   |   |   |
| 62474 | 2025-07-19 | N-25-0471 | 1113 | NET | 311 | D14 | 1A | S | 25780 | 1B | S | 21600 |   |   |   |
| 62475 | 2025-07-19 | N-25-0471 | 1113 | NET | 324 | D19 | 2A | S | 17100 | 2B | S | 16640 | 3A | S | 12460 |
| 62623 | 2025-07-22 | N-25-0428 | 1109 | NET | 324 | D26 | 2/3 | G | 24040 | 3A | G | 24300 |   |   |   |
| 62624 | 2025-07-22 | N-25-0431 | 1140 | NET | 311 | D07 | 3B | G | 23740 | 4A | G | 23240 |   |   |   |
| 62644 | 2025-07-22 | N-25-0437 | 1131 | NET | 311 | D19 | 1A | G | 22820 | 1B | G | 23000 |   |   |   |
| 62645 | 2025-07-22 | N-25-0444 | 1104 | NET | 318 | D14 | 4B | S | 24060 | 5A | G | 23260 |   |   |   |
| 62685 | 2025-07-23 | N-25-0459 | 1127 | NET | 312 | D22 | 5A | S | 25040 | 5B | S | 22220 |   |   |   |
| 62695 | 2025-07-23 | N-25-0477 | 1149 | NET | 327 | D07 | 1A | S | 21140 | 1B | S | 25500 |   |   |   |
| 62755 | 2025-07-24 | N-25-0431 | 1140 | NET | 324 | D11 | 4B | G | 21840 | 1A | G | 24940 |   |   |   |
| 62756 | 2025-07-24 | N-25-0444 | 1104 | NET | 312 | D11 | 5B | G | 17080 | 1A | G | 14060 | 1B | G | 14800 |
| 62802 | 2025-07-25 | N-25-0428 | 1109 | NET | 311 | D14 | 4A | G | 16020 | 4B | G | 17320 | 1A | G | 14500 |
| 62832 | 2025-07-25 | N-25-0437 | 1131 | NET | 311 | D14 | 2A | G | 27660 | 2B | G | 20540 |   |   |   |
| 62846 | 2025-07-25 | N-25-0459 | 1127 | NET | 324 | D22 | 6A | S | 22600 | 6B | S | 25140 |   |   |   |
| 62874 | 2025-07-26 | N-25-0431 | 1140 | NET | 327 | D07 | 1B | G | 20300 | 2A | G | 25200 |   |   |   |
| 62892 | 2025-07-26 | N-25-0431 | 1140 | NET | 327 | D14 | 2B | G | 17400 | 3A | G | 15200 | 3B | G | 12860 |
| 62893 | 2025-07-26 | N-25-0437 | 1131 | NET | 311 | D07 | 3A | G | 24020 | 3B | G | 23540 |   |   |   |
| 62894 | 2025-07-26 | N-25-0444 | 1104 | NET | 315 | D19 | 2A | G | 14320 | 2B | G | 16220 | 3A | G | 16060 |
| 62895 | 2025-07-26 | N-25-0459 | 1127 | NET | 320 | D07 | 7A | S | 24200 | 7B | S | 24180 |   |   |   |
| 62993 | 2025-07-28 | N-25-0428 | 1109 | NET | 320 | D22 | 1B | G | 26460 | 2A | G | 21320 |   |   |   |
| 62994 | 2025-07-28 | N-25-0444 | 1104 | NET | 318 | D19 | 3B | G | 21220 | 4A | G | 23860 |   |   |   |
| 62995 | 2025-07-28 | N-25-0459 | 1127 | NET | 318 | D14 | 8A | S | 20080 | 8B | S | 25540 |   |   |   |
| 63054 | 2025-07-29 | N-25-0431 | 1140 | NET | 320 | D22 | 4A | G | 25560 | 4B | G | 19280 |   |   |   |
| 63086 | 2025-07-29 | N-25-0459 | 1127 | NET | 315 | D11 | 9A | S | 25360 | 9B | G | 22940 |   |   |   |
| 63087 | 2025-07-29 | N-25-0491 | 1118 | NET | 311 | D19 | 1A | S | 21780 | 1B | S | 25880 |   |   |   |
| 63132 | 2025-07-30 | N-25-0428 | 1109 | NET | 327 | D19 | 2/3 | F | 23280 | 3A | F | 23960 |   |   |   |
| 63142 | 2025-07-30 | N-25-0431 | 1140 | NET | 312 | D22 | 1A | G | 16480 | 1B | G | 13660 | 2A | G | 15040 |
| 63149 | 2025-07-30 | N-25-0437 | 1131 | NET | 327 | D22 | 4A | G | 16980 | 4B | G | 14480 | 1A | G | 13680 |
| 63150 | 2025-07-30 | N-25-0444 | 1104 | NET | 312 | D19 | 4B | G | 22180 | 5A | G | 26100 |   |   |   |
| 63151 | 2025-07-30 | N-25-0459 | 1127 | NET | 318 | D19 | 10A | G | 25880 | 10B | G | 21280 |   |   |   |
| 63152 | 2025-07-30 | N-25-0471 | 1113 | NET | 320 | D22 | 3B | S | 23640 | 4A | S | 22360 |   |   |   |
| 63210 | 2025-07-31 | N-25-0437 | 1131 | NET | 327 | D22 | 1B | G | 10860 | 2A | G | 12060 | 2A | G | 11840 |
| 63212 | 2025-07-31 | N-25-0459 | 1127 | NET | 311 | D19 | 1A | G | 10180 | 1B | G | 11020 | 2A | G | 11020 |
| 63213 | 2025-07-31 | N-25-0477 | 1149 | NET | 315 | D14 | 2A | S | 16300 | 2B | S | 14140 | 3A | S | 16280 |
| 63273 | 2025-08-01 | N-25-0428 | 1109 | NET | 312 | D07 | 4A | F | 24980 | 4B | F | 22560 |   |   |   |
| 63274 | 2025-08-01 | N-25-0431 | 1140 | NET | 320 | D22 | 2B | F | 15380 | 3A | F | 13480 | 3B | F | 16780 |
| 63275 | 2025-08-01 | N-25-0444 | 1104 | NET | 312 | D26 | 5B | G | 13180 | 1A | G | 12960 | 1B | G | 19580 |
| 63276 | 2025-08-01 | N-25-0459 | 1127 | NET | 320 | D19 | 3A | G | 21600 | 3B | G | 25840 |   |   |   |
| 63324 | 2025-08-02 | N-25-0428 | 1109 | NET | 327 | D07 | 1A | F | 10160 | 1B | F | 11500 | 2A | F | 13100 |
| 63325 | 2025-08-02 | N-25-0431 | 1140 | NET | 320 | D19 | 4A | F | 16800 | 4B | F | 14480 | 1A | F | 16720 |
| 63326 | 2025-08-02 | N-25-0431 | 1140 | NET | 311 | D07 | 1B | F | 21760 | 2A | F | 23680 |   |   |   |
| 63327 | 2025-08-02 | N-25-0437 | 1131 | NET | 311 | D14 | 3A | G | 14760 | 3B | G | 15980 | 4A | G | 16440 |

… (934 more rows and more columns in the original file)

**Sheet: Visits**

| Flock No | Farm | Visit Date | Tech | Type | In | Out | H1 Temp | H1 NH3 | H1 Lit | H1 Wt | H2 Temp | H2 NH3 | H2 Lit | H2 Wt | H3 Temp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N-25-0428 | 1109 | 2025-07-01 | J Arnold | P | 13:05 | 14:30 | 90 | 16 | 2 |   | 89 | 23 | 3 |   | 92 |
| N-25-0431 | 1140 | 2025-07-03 | J Arnold | P | 09:20 | 10:45 | 92 | 10 | 1 |   | 88 | 7 | 2 |   | 92 |
| N-25-0437 | 1131 | 2025-07-07 | J Arnold | P | 12:40 | 13:05 | 92 | 16 | 2 |   | 91 | 9 | 2 |   | 90 |
| N-25-0444 | 1104 | 2025-07-08 | J Arnold | P | 15:40 | 16:05 | 90 | 7 | 1 |   | 89 | 7 | 3 |   | 90 |
| N-25-0428 | 1109 | 2025-07-10 | J Arnold | W | 09:50 | 10:15 | 88 | 14 | 3 | 0.44 | 88 | 15 | 3 | 0.39 | 87 |
| N-25-0431 | 1140 | 2025-07-12 | J Arnold | W | 12:15 | 13:40 | 88 | 18 | 3 | 0.42 | 85 | 10 | 4 | 0.42 | 88 |
| N-25-0459 | 1127 | 2025-07-15 | J Arnold | P | 14:00 | 15:25 | 90 | 6 | 2 |   | 91 | 13 | 2 |   | 90 |
| N-25-0459 (2) | 1127 | 2025-07-15 | J Arnold | P | 14:00 | 15:25 | 91 | 19 | 2 |   | 92 | 17 | 3 |   |   |
| N-25-0437 | 1131 | 2025-07-15 | J Arnold | W | 11:55 | 12:20 | 87 | 17 | 3 | 0.42 | 85 | 16 | 1 | 0.42 | 87 |
| N-25-0444 | 1104 | 2025-07-17 | J Arnold | W | 12:40 | 13:05 | 87 | 14 | 3 | 0.41 | 85 | 15 | 1 | 0.4 | 88 |
| N-25-0428 | 1109 | 2025-07-17 | J Arnold | W | 13:30 | 14:55 | 83 | 14 | 2 | 0.83 | 85 | 13 | 2 | 0.82 | 84 |
| N-25-0431 | 1140 | 2025-07-19 | J Arnold | W | 15:15 | 16:40 | 84 | 13 | 3 | 0.78 | 83 | 5 | 2 | 0.81 | 82 |
| N-25-0471 | 1113 | 2025-07-21 | J Arnold | P | 13:40 | 14:05 | 91 | 12 | 2 |   | 91 | 6 | 1 |   | 92 |
| N-25-0437 | 1131 | 2025-07-22 | J Arnold | W | 10:30 | 11:55 | 82 | 18 | 2 | 0.79 | 83 | 9 | 2 | 0.74 | 81 |
| N-25-0477 | 1149 | 2025-07-23 | J Arnold | P | 08:50 | 09:15 | 89 | 11 | 3 |   | 89 | 12 | 2 |   | 90 |
| N-25-0444 | 1104 | 2025-07-24 | J Arnold | W | 15:15 | 16:40 | 84 | 18 | 3 | 0.75 | 82 | 7 | 2 | 0.74 | 84 |
| N-25-0428 | 1109 | 2025-07-24 | J Arnold | W | 15:10 | 16:35 | 80 | 17 | 3 | 1.52 | 80 | 13 | 2 | 1.57 | 80 |
| N-25-0459 | 1127 | 2025-07-24 | J Arnold | W | 08:15 | 09:40 | 85 | 7 | 2 | 0.43 | 86 | 16 | 1 | 0.42 | 87 |
| N-25-0459 (2) | 1127 | 2025-07-24 | J Arnold | W | 08:15 | 09:40 | 87 | 15 | 1 | 0.39 | 85 | 5 | 2 | 0.4 |   |
| N-25-0431 | 1140 | 2025-07-26 | J Arnold | W | 10:35 | 11:00 | 79 | 6 | 2 | 1.53 | 78 | 18 | 2 | 1.53 | 78 |
| N-25-0471 | 1113 | 2025-07-29 | J Arnold | W | 08:35 | 09:00 | 85 | 6 | 2 | 0.42 | 85 | 17 | 2 | 0.44 | 88 |
| N-25-0491 | 1118 | 2025-07-29 | J Arnold | P | 10:30 | 11:55 | 88 | 11 | 1 |   | 90 | 13 | 1 |   | 91 |
| N-25-0437 | 1131 | 2025-07-29 | J Arnold | W | 09:30 | 10:55 | 81 | 8 | 4 | 1.4 | 78 | 18 | 2 | 1.46 | 79 |
| N-25-0444 | 1104 | 2025-07-31 | J Arnold | W | 09:50 | 10:15 | 81 | 23 | 3 | 1.44 | 79 | 13 | 2 | 1.41 | 81 |
| N-25-0428 | 1109 | 2025-07-31 | J Arnold | W | 10:20 | 11:45 | 75 | 19 | 2 | 2.61 | 77 | 5 | 3 | 2.59 | 76 |
| N-25-0459 | 1127 | 2025-07-31 | J Arnold | W | 09:25 | 10:50 | 83 | 5 | 3 | 0.81 | 81 | 5 | 2 | 0.83 | 83 |
| N-25-0459 (2) | 1127 | 2025-07-31 | J Arnold | W | 09:25 | 10:50 | 83 | 6 | 2 | 0.8 | 82 | 9 | 3 | 0.81 |   |
| N-25-0477 | 1149 | 2025-08-01 | J Arnold | W | 15:55 | 16:20 | 85 | 15 | 2 | 0.4 | 88 | 5 | 1 | 0.45 | 87 |
| N-25-0431 | 1140 | 2025-08-02 | J Arnold | W | 12:05 | 13:30 | 75 | 17 | 3 | 2.56 | 76 | 16 | 3 | 2.6 | 77 |
| N-25-0502 | 1140 | 2025-08-04 | J Arnold | P | 15:35 | 16:00 |   |   |   |   |   |   |   |   |   |
| N-25-0471 | 1113 | 2025-08-05 | J Arnold | W | 09:20 | 10:45 | 85 | 13 | 1 | 0.81 | 82 | 20 | 3 | 0.79 | 82 |
| N-25-0437 | 1131 | 2025-08-05 | J Arnold | W | 15:10 | 16:35 | 75 | 16 | 2 | 2.55 | 77 | 24 | 4 | 2.54 | 77 |
| N-25-0507 | 1136 | 2025-08-05 | J Arnold | P | 09:05 | 10:30 | 88 | 12 | 2 |   | 88 | 11 | 2 |   | 88 |
| N-25-0444 | 1104 | 2025-08-07 | J Arnold | W | 10:30 | 11:55 | 75 | 19 | 2 | 2.46 | 75 | 12 | 2 | 2.47 | 76 |
| N-25-0428 | 1109 | 2025-08-07 | J Arnold | W | 15:15 | 16:40 | 71 | 7 | 3 | 4 | 71 | 16 | 4 | 4.01 | 72 |
| N-25-0491 | 1118 | 2025-08-07 | J Arnold | W | 12:50 | 13:15 | 87 | 10 | 2 | 0.4 | 86 | 14 | 3 | 0.4 | 87 |
| N-25-0459 | 1127 | 2025-08-07 | J Arnold | W | 11:45 | 12:10 | 81 | 10 | 2 | 1.45 | 79 | 5 | 3 | 1.5 | 78 |
| N-25-0459 (2) | 1127 | 2025-08-07 | J Arnold | W | 11:45 | 12:10 | 78 | 17 | 2 | 1.46 | 78 | 11 | 3 | 1.51 |   |
| N-25-0477 | 1149 | 2025-08-08 | J Arnold | W | 08:20 | 09:45 | 82 | 5 | 2 | 0.77 | 83 | 14 | 3 | 0.79 | 84 |
| N-25-0431 | 1140 | 2025-08-09 | J Arnold | W | 15:40 | 16:05 | 72 | 6 | 3 | 4.05 | 74 | 18 | 3 | 4.14 | 71 |
| N-25-0471 | 1113 | 2025-08-12 | J Arnold | W | 14:35 | 15:00 | 81 | 17 | 2 | 1.53 | 78 | 7 | 2 | 1.49 | 80 |
| N-25-0526 | 1122 | 2025-08-12 | J Arnold | P | 07:00 | 08:25 | 92 | 14 | 2 |   | 89 | 12 | 3 |   | 91 |
| N-25-0437 | 1131 | 2025-08-12 | J Arnold | W | 09:15 | 10:40 | 71 | 10 | 2 | 3.77 | 74 | 19 | 3 | 4 | 73 |
| N-25-0502 | 1140 | 2025-08-12 | J Arnold | W | 09:55 | 10:20 |   |   |   |   |   |   |   |   |   |
| N-25-0444 | 1104 | 2025-08-14 | J Arnold | W | 14:50 | 15:15 | 71 | 8 | 3 | 3.9 | 74 | 10 | 2 | 3.94 | 73 |
| N-25-0428 | 1109 | 2025-08-14 | J Arnold | W | 15:15 | 16:40 | 67 | 15 | 4 | 5.77 | 67 | 15 | 3 | 5.72 | 71 |
| N-25-0491 | 1118 | 2025-08-14 | J Arnold | W | 09:45 | 10:10 | 82 | 12 | 3 | 0.76 | 85 | 17 | 2 | 0.78 | 81 |
| N-25-0459 | 1127 | 2025-08-14 | J Arnold | W | 07:05 | 08:30 | 76 | 11 | 3 | 2.6 | 74 | 19 | 3 | 2.62 | 76 |
| N-25-0459 (2) | 1127 | 2025-08-14 | J Arnold | W | 07:05 | 08:30 | 75 | 18 | 3 | 2.64 | 78 | 12 | 3 | 2.61 |   |
| N-25-0507 | 1136 | 2025-08-14 | J Arnold | W | 14:50 | 15:15 | 86 | 13 | 3 | 0.39 | 87 | 12 | 2 | 0.42 | 87 |
| N-25-0477 | 1149 | 2025-08-15 | J Arnold | W | 07:45 | 08:10 | 80 | 11 | 3 | 1.44 | 78 | 5 | 3 | 1.44 | 78 |
| N-25-0431 | 1140 | 2025-08-16 | J Arnold | W | 13:45 | 14:10 | 70 | 11 | 2 | 5.54 | 67 | 8 | 3 | 5.43 | 67 |
| N-25-0534 | 1152 | 2025-08-16 | J Arnold | P | 15:20 | 16:45 | 91 | 14 | 2 |   | 91 | 6 | 2 |   | 89 |
| N-25-0428 | 1109 | 2025-08-18 | J Arnold | C | 10:15 | 11:40 | 66 | 20 | 3 | 6.34 | 68 | 21 | 3 | 6.16 | 66 |
| N-25-0471 | 1113 | 2025-08-19 | J Arnold | W | 12:20 | 13:45 | 75 | 20 | 3 | 2.56 | 74 | 7 | 3 | 2.61 | 74 |
| N-25-0437 | 1131 | 2025-08-19 | J Arnold | W | 15:25 | 16:50 | 68 | 10 | 3 | 5.39 | 68 | 17 | 2 | 5.21 | 70 |
| N-25-0431 | 1140 | 2025-08-19 | J Arnold | C | 08:25 | 09:50 | 69 | 11 | 3 | 5.85 | 67 | 15 | 3 | 6.17 | 67 |
| N-25-0502 | 1140 | 2025-08-19 | J Arnold | W | 15:45 | 16:10 |   |   |   |   |   |   |   |   |   |
| N-25-0543 | 1144 | 2025-08-20 | J Arnold | P | 14:55 | 15:20 | 91 | 15 | 2 |   | 89 | 5 | 3 |   | 89 |

… (238 more rows and more columns in the original file)

**Sheet: LiveHaul**

| Load Tkt | Date | Flock No | Farm | Plant | Crew | Truck/ Trailer | House A | Head A | House B | Head B | House C | Head C | Head | Gross | Tare |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 35442 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 630/T46 | 1 | 7120 |   |   |   |   | 7120 | 78840 | 33040 |
| 35443 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 611/T67 | 1 | 7120 |   |   |   |   | 7120 | 79420 | 34260 |
| 35444 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 633/T68 | 1 | 2600 | 2 | 4520 |   |   | 7120 | 78880 | 33680 |
| 35447 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 628/T70 | 2 | 7120 |   |   |   |   | 7120 | 79100 | 33920 |
| 35448 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 617/T75 | 2 | 5251 | 3 | 1869 |   |   | 7120 | 79900 | 34100 |
| 35449 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 622/T53 | 3 | 7120 |   |   |   |   | 7120 | 78720 | 33340 |
| 35450 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 625/T69 | 3 | 7120 |   |   |   |   | 7120 | 80340 | 34280 |
| 35451 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 633/T58 | 3 | 1395 | 4 | 5725 |   |   | 7120 | 77780 | 32800 |
| 35452 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 622/T73 | 4 | 7120 |   |   |   |   | 7120 | 79160 | 34240 |
| 35453 | 2025-08-19 | N-25-0428 | 1109 | NET | C6 | 625/T47 | 4 | 4159 |   |   |   |   | 4159 | 59900 | 33300 |
| 35505 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 633/T48 | 1 | 7220 |   |   |   |   | 7220 | 79540 | 34100 |
| 35510 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 617/T58 | 1 | 7220 |   |   |   |   | 7220 | 78560 | 33260 |
| 35511 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 633/T49 | 1 | 7220 |   |   |   |   | 7220 | 79980 | 34080 |
| 35514 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 614/T76 | 1 | 5119 | 2 | 2101 |   |   | 7220 | 79240 | 33340 |
| 35520 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 633/T66 | 2 | 7220 |   |   |   |   | 7220 | 79780 | 34060 |
| 35521 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 625/T59 | 2 | 7220 |   |   |   |   | 7220 | 79420 | 33800 |
| 35522 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 614/T72 | 2 | 7220 |   |   |   |   | 7220 | 79680 | 33600 |
| 35523 | 2025-08-21 | N-25-0431 | 1140 | NET | C2 | 617/T69 | 2 | 3246 | 3 | 3974 |   |   | 7220 | 78600 | 32860 |
| 35540 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 611/T63 | 3 | 7220 |   |   |   |   | 7220 | 79400 | 33580 |
| 35541 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 622/T41 | 3 | 7220 |   |   |   |   | 7220 | 80020 | 34140 |
| 35551 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 628/T41 | 3 | 7220 |   |   |   |   | 7220 | 78480 | 32880 |
| 35552 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 622/T68 | 3 | 1779 | 4 | 5441 |   |   | 7220 | 79000 | 33800 |
| 35553 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 617/T76 | 4 | 7220 |   |   |   |   | 7220 | 79200 | 33640 |
| 35554 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 630/T54 | 4 | 7220 |   |   |   |   | 7220 | 78120 | 33080 |
| 35555 | 2025-08-22 | N-25-0431 | 1140 | NET | C2 | 625/T53 | 4 | 6943 |   |   |   |   | 6943 | 77400 | 33900 |
| 35649 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 614/T40 | 1 | 7360 |   |   |   |   | 7360 | 78380 | 32820 |
| 35650 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 611/T59 | 1 | 7360 |   |   |   |   | 7360 | 78320 | 33120 |
| 35660 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 617/T40 | 1 | 7360 |   |   |   |   | 7360 | 79480 | 34080 |
| 35661 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 628/T42 | 1 | 1184 | 2 | 6176 |   |   | 7360 | 79320 | 34100 |
| 35662 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 617/T42 | 2 | 7360 |   |   |   |   | 7360 | 78800 | 32940 |
| 35663 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 625/T42 | 2 | 7360 |   |   |   |   | 7360 | 77920 | 33020 |
| 35664 | 2025-08-25 | N-25-0437 | 1131 | NET | C2 | 633/T50 | 2 | 2070 | 3 | 5290 |   |   | 7360 | 78720 | 33820 |
| 35696 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 633/T56 | 1 | 7570 |   |   |   |   | 7570 | 79000 | 34040 |
| 35697 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 617/T72 | 1 | 7570 |   |   |   |   | 7570 | 79380 | 34280 |
| 35698 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 611/T42 | 1 | 7602 |   |   |   |   | 7602 | 79160 | 33240 |
| 35699 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 614/T78 | 2 | 7570 |   |   |   |   | 7570 | 80000 | 34160 |
| 35700 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 611/T69 | 2 | 7570 |   |   |   |   | 7570 | 79300 | 33240 |
| 35701 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 611/T44 | 2 | 7570 |   |   |   |   | 7570 | 77960 | 32840 |
| 35702 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 625/T77 | 2 | 733 | 3 | 6837 |   |   | 7570 | 78960 | 33540 |
| 35703 | 2025-08-26 | N-25-0444 | 1104 | NET | C3 | 611/T47 | 3 | 7570 |   |   |   |   | 7570 | 78640 | 33280 |
| 35678 | 2025-08-26 | N-25-0437 | 1131 | NET | C2 | 611/T47 | 3 | 7360 |   |   |   |   | 7360 | 79560 | 34060 |
| 35688 | 2025-08-26 | N-25-0437 | 1131 | NET | C2 | 633/T78 | 3 | 7360 |   |   |   |   | 7360 | 77920 | 32860 |
| 35689 | 2025-08-26 | N-25-0437 | 1131 | NET | C2 | 617/T56 | 3 | 3661 | 4 | 3699 |   |   | 7360 | 79640 | 34020 |
| 35693 | 2025-08-26 | N-25-0437 | 1131 | NET | C2 | 617/T78 | 4 | 7360 |   |   |   |   | 7360 | 79200 | 33720 |
| 35694 | 2025-08-26 | N-25-0437 | 1131 | NET | C2 | 617/T66 | 4 | 7360 |   |   |   |   | 7360 | 80020 | 34260 |
| 35695 | 2025-08-26 | N-25-0437 | 1131 | NET | C2 | 633/T44 | 4 | 5045 |   |   |   |   | 5045 | 64840 | 33600 |
| 35725 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 622/T57 | 3 | 7570 |   |   |   |   | 7570 | 79480 | 33260 |
| 35726 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 625/T67 | 3 | 1184 | 4 | 6386 |   |   | 7570 | 79160 | 33640 |
| 35727 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 628/T43 | 4 | 7570 |   |   |   |   | 7570 | 79420 | 33880 |
| 35728 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 617/T65 | 4 | 7570 |   |   |   |   | 7570 | 78540 | 33340 |
| 35729 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 611/T44 | 4 | 1446 | 5 | 6124 |   |   | 7570 | 79480 | 33480 |
| 35730 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 611/T54 | 5 | 7570 |   |   |   |   | 7570 | 78500 | 32800 |
| 35731 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 617/T57 | 5 | 7570 |   |   |   |   | 7570 | 79160 | 33620 |
| 35732 | 2025-08-27 | N-25-0444 | 1104 | NET | C3 | 622/T52 | 5 | 2231 |   |   |   |   | 2231 | 46820 | 33540 |
| 35894 | 2025-09-01 | N-25-0459 | 1127 | NET | C5 | 617/T44 | 1 | 7420 |   |   |   |   | 7420 | 79180 | 33620 |
| 35895 | 2025-09-01 | N-25-0459 | 1127 | NET | C5 | 628/T50 | 1 | 7420 |   |   |   |   | 7420 | 79220 | 33720 |
| 35896 | 2025-09-01 | N-25-0459 | 1127 | NET | C5 | 622/T49 | 1 | 7420 |   |   |   |   | 7420 | 80140 | 34060 |
| 35903 | 2025-09-01 | N-25-0459 | 1127 | NET | C5 | 622/T60 | 1 | 4928 | 2 | 2492 |   |   | 7420 | 78800 | 33280 |
| 35904 | 2025-09-01 | N-25-0459 | 1127 | NET | C5 | 617/T67 | 2 | 7420 |   |   |   |   | 7420 | 79280 | 33300 |

… (429 more rows and more columns in the original file)

**Sheet: Codes**

| Used For | Code | Meaning |
|---|---|---|
| Complex / Hatch / Mill / Plant | NET | Nettleton |
|   | OKO | Okolona |
|   | RSV | Russellville AL |
| Status | Sched | On the schedule, no chicks yet |
|   | Growing | Chicks in the houses |
|   | Catching | Catch has started |
|   | Sold | All birds caught, waiting on plant numbers or final feed pickup |
|   | Closed | Closed out by office, no more changes |
|   | Cancelled | Pulled off the schedule before chicks came |
| Prog | SB | Small bird, 4.40 lb target, 38 days |
|   | TP | Tray pack, 6.25 lb target, 47 days |
|   | BB | Big bird, 8.80 lb target, 60 days |
| Feed | S | Starter crumble |
|   | G | Grower pellet |
|   | F | Finisher pellet |
|   | W | Withdrawal pellet |
| Strain | R708 | Ross 708 |
|   | C500 | Cobb 500 |
|   | R308 | Ross 308 |
| Visit Type | P | Pre-placement |
|   | W | Weekly |
|   | C | Pre-catch |
|   | F | Follow-up |
| Litter | 1 | Dry, loose |
|   | 2 | Slightly damp, loose |
|   | 3 | Damp, some cake |
|   | 4 | Wet, caked under lines |
|   | 5 | Wet, caked over most of house |
| Vent | TV | Tunnel |
|   | CC | Curtain sided |
| Crew | C1 | Coonewah crew 1 |
|   | C2 | Coonewah crew 2 |
|   | C3 | Coonewah crew 3 |
|   | C5 | Lann Catching Service (contract) |
|   | C6 | Lann Catching Service (contract) |

## IS-STD-014\_Data\_Modeling\_Standard.pdf

[Open the file](inputs/IS-STD-014_Data_Modeling_Standard.pdf) · PDF, 69 KB

```
--- page 1 of 2 ---
IS-STD-014  Data Modeling and Database Design Standard
Coonewah Foods, Information Systems. Owner: Thomas Roberts, Database Administration. Revision 6, effective March 
3, 2025. Applies to every new application database on SQL Server 2022.
1. Design submission
A design goes to database review as three files. All three carry the system name, version and date, and they must 
agree with each other.
File
Contents
ERD (.pdf)
Physical entity relationship diagram, crow’s foot notation, 11 x 17 landscape. One page is 
preferred, two if needed. Each table shows its primary key, foreign keys, natural key and other 
columns. Audit columns may be left off with a note. Every relationship line shows both maximum 
and minimum at each end.
Data dictionary (.xlsx)
Five tabs, described in section 5.
Create script (.sql)
Runs top to bottom on an empty database without errors. Creates the schema, tables, constraints 
and indexes, then inserts the rows for code tables.
2. Structure

Third normal form. No repeating columns, no lists of values in a column.

A value that can be figured from stored data is not stored. An exception needs a reason in the dictionary.

Codes that users or other systems recognize go in code tables with Code, Description and IsActive. A two or three 
value indicator that will not grow may be a check constraint instead.

Master and code rows are never deleted. They are made inactive.

History that has to hold still (who, when, at what value) is modeled with dated rows or a direct reference, and 
never overwritten.
3. Names
Object
Rule
Example
Schema
One per application. Flock Tracking is flk.
flk.Farm
Table
Singular, PascalCase, no prefix
ServiceVisit
Primary key column
Table name + ID
ServiceVisitID
Foreign key column
Same name as the key it points to. Add a role in front if there 
are two.
FarmID, MillComplexID
Dates and times
End in Date, or At for date and time
PlannedPlaceDate, ClosedAt
Units
Put the unit in the name when it is not obvious
GrossLb, CapacityLb
Yes/no
Starts with Is
IsActive
Constraints
PK_Table, FK_Table_Parent, UQ_Table_Columns, 
CK_Table_Rule
UQ_Farm_FarmNo
Indexes
IX_Table_Columns
IX_FeedTicket_FlockID
4. Keys, types and required columns

Primary key is a surrogate int IDENTITY (bigint over 100 million rows). Code tables may use the code itself. A table 
that only joins two others may use the pair.

Every table also has its natural key declared as a unique constraint.

Every foreign key is declared and indexed, unless it already leads another index. No cascading deletes.

Columns are NOT NULL unless the dictionary says why a blank is allowed.

Codes and document numbers are varchar, sized to fit. Names and free text are nvarchar. Counts and pounds are 
int or smallint. Measurements are decimal. No float, no money, no text types.

--- page 2 of 2 ---

Dates are date, date and time is datetime2(0), local time.

Audit columns on every table except code tables: CreatedBy nvarchar(60), CreatedAt datetime2(0), ModifiedBy 
nvarchar(60) null, ModifiedAt datetime2(0) null.
5. Data dictionary workbook
Tab
One row per
Columns
Tables
Table
Table, definition in business terms, type (master, code, transaction, join), 
primary key, natural key
Columns
Column
Table, column, definition, data type, null allowed, key (PK, FK, UQ), references, 
allowed values or example. Audit columns may be listed once.
Rules
Business rule
Rule in plain words, tables involved, how it is enforced (key, unique, check, 
trigger, application)
Source Map
Column in the system 
being replaced
Sheet and column, target table and column, conversion note. A repeating 
group (H1 to H8) can be one row. A column that is not carried over is listed 
with the reason.
Volumes
Table
Rows per year or standing count, rows at full retention, average row bytes, MB 
at full retention, and how the count was figured
6. Sizing
Rows at full retention = rows per year x years kept. Master and code tables use the standing count. Estimate average 
row bytes from the data types, including the audit columns, at about half of the declared length for variable columns 
and 10 bytes of row overhead.
MB = rows x average row bytes x 1.5 / 1,048,576. The 1.5 covers indexes and free space.
Revision history
Rev
Date
Change
6
03/03/2025
SQL Server 2022. Source Map tab added for replacement systems.
5
08/14/2023
datetime2(0) replaces datetime
4
02/01/2021
Sizing factor changed from 1.3 to 1.5
```

## LP-14\_Service\_Visit\_N-25-0526.pdf

[Open the file](inputs/LP-14_Service_Visit_N-25-0526.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
COONEWAH FOODS  LIVE PRODUCTION
Service Visit Report
Form LP-14  (Rev. 04/22)
White: office   Yellow: grower
Flock no.
N-25-0526
Farm
1122 Cardsville
Date
08/28/25
Service tech
J Arnold
Grower
Cardsville Farms Inc
Time in
13:05
Out
14:30
Type of visit
Pre-placement
Weekly
X
Pre-catch
Follow-up
Bird age
14 days
Last farm visited
1113
Boots washed in
X
Boots washed out
X
Own coveralls
X
HOUSE READINGS   (farms over 8 houses, use a second sheet)
House
Temp F
RH %
NH3 ppm
Litter 1-5
Avg bird wt
Water meter (gal)
Remarks
1
85
63
25
2
0.76
695,498
2
83
61
13
2
0.77
853,002
3
81
67
11
2
0.78
601,445
4
84
67
19
4
0.77
490,110
5
83
63
10
2
0.75
355,269
6
85
64
22
3
0.74
405,187
FOLLOW-UP ITEMS
#
House or farm
What needs doing
Due
Done
1
1
NH3 high, bring up min vent
08/30/25
08/30/25
2
4
caked at waterers, till/remove cake
09/04/25
09/03/25
3
Farm
Generator test log not current
08/31/25
08/30/25
4
5
Comments
Good set of birds
Service tech signature
Grower signature
Jorge Arnold
signed copy on file
House card on back. Litter score: 1 dry, loose   2 slightly damp, loose   3 damp, some cake   4 wet, caked under lines   5 wet, caked over most of house

--- page 2 of 2 ---
HOUSE CARD
Grower counts every house every day. D = dead, C = culled.
Form LP-14 back
Flock no.
N-25-0526
Farm
1122 Cardsville
Week ending
08/28/25
Date
House 1
D
C
House 2
D
C
House 3
D
C
House 4
D
C
House 5
D
C
House 6
D
C
House 7
D
C
House 8
D
C
08/22/25
15
8
16
3
13
1
14
9
23
2
19
5
08/23/25
23
4
17
5
11
3
22
5
10
2
24
3
08/24/25
15
5
17
7
11
7
12
5
14
5
12
5
08/25/25
20
6
8
5
17
4
10
3
9
5
27
3
08/26/25
18
4
21
7
16
2
25
1
25
3
11
5
08/27/25
16
7
14
7
10
7
19
4
11
2
17
9
08/28/25
17
1
20
6
15
8
15
9
18
12
17
6
Week D+C
159
153
125
153
141
163
Office keys the week total for each house to the Flock Tracker, Mortality tab.
```

## Live\_Production\_2025\_Volumes.xlsx

[Open the file](inputs/Live_Production_2025_Volumes.xlsx) · Excel workbook, 8 KB

**Sheet: 2025 volumes**

| Coonewah Foods - Live Production, 2025 volumes by complex |   |   |   |   |   |
|---|---|---|---|---|---|
| Pulled 1/12/26 by G. Long from the three trackers, the mill systems and the plant scale logs. Counts are calendar 2025 unless noted. |   |   |   |   |   |
| Item | Nettleton (NET) | Okolona (OKO) | Russellville (RSV) | Total | Notes |
| ON THE BOOKS 12/31/25 |   |   |   |   |   |
| Growers under contract | 133 | 101 | 118 | 352 |   |
| Farms | 148 | 112 | 130 | 390 | every farm has one contract in force |
| Houses in service | 744 | 504 | 720 | 1968 |   |
| Feed bins | 1462 | 990 | 1440 | 3892 |   |
| of those, bins shared by two houses | 26 | 18 | 0 | 44 | every house draws from two bins |
| Service techs | 10 | 7 | 9 | 26 |   |
| Catch crews | 5 | 5 | 5 | 15 |   |
| DURING 2025 |   |   |   |   |   |
| New or renewed contracts | 24 | 17 | 19 | 60 |   |
| Flocks placed | 847 | 754 | 621 | 2222 | includes farms running two flocks |
| Turns per house per year | 5.5 | 6.5 | 4.5 |   | every house in service gets placed this many times |
| Days chicks are in the house (average) | 47 | 38 | 60 |   | one mortality count per house per day |
| Chick tickets | 1412 | 1186 | 893 | 3491 |   |
| Houses placed off two chick tickets | 0.05 | 0.05 | 0.05 |   | the rest come off one ticket |
| Feed tickets, deliveries and pickups | 22410 | 13060 | 21630 | 57100 |   |
| Drops per feed ticket (average) | 2.5 | 2.5 | 2.5 |   |   |
| Service visits per flock | 8 | 7 | 10 |   | every house in the flock gets a reading each visit |
| Follow-up items per visit (average) | 1.5 | 1.5 | 1.5 |   |   |
| Live haul loads | 12740 | 8440 | 11160 | 32340 |   |
| Houses per load (average) | 1.25 | 1.25 | 1.25 |   |   |
| Nobody is planning new houses or a fourth complex inside the next few years, so call 2025 a normal year going forward. |   |   |   |   |   |
| Keep a closed flock 7 years. After that it can go. |   |   |   |   |   |
