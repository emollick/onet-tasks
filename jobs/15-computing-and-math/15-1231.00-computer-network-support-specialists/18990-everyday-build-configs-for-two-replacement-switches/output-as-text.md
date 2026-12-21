# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Patch\_sheet\_floors\_2\_and\_3.xlsx

[Open the file](output/Patch_sheet_floors_2_and_3.xlsx) · Excel workbook, 19 KB

**Sheet: Floor 2**

| FLOOR 2 CLOSET: move everything from the old switch (PVD-2960-F2) to the new switch (PVD-F2-SW1) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Saturday 8/22/2026, 6 AM.   43 cables to connect: 40 from the old switch, 3 brand new.   5 ports stay empty. |   |   |   |   |   |   |   |   |
| 1.  Do not start until Tamika says GO. She connects the two fiber cords first. |   |   |   |   |   |   |   |   |
| 2.  One line at a time, top to bottom. Pull the old cord off the jack. Its other end must be in the OLD port listed. If it is not, stop and tell Tamika. |   |   |   |   |   |   |   |   |
| 3.  Run a 6-inch blue cord from the panel to the NEW port with the same number. Panel 1 to port 1, 2 to 2. Tick Moved. Lines marked new have no old cord to pull. |   |   |   |   |   |   |   |   |
| 4.  Port light should turn green, steady or blinking. Then do the check on that line and tick Checked. |   |   |   |   |   |   |   |   |
| 5.  No light? Is the machine switched on? Machines that are off show no light, and that is normal. Turn it on, or write OFF in the Checked box and go on. |   |   |   |   |   |   |   |   |
| 6.  Switched on and still not working? Put the old cord back in the OLD port, write the line down, tell Tamika, go on. Keep each old cord until its line is checked. |   |   |   |   |   |   |   |   |
| 7.  Leave the old switch on, and leave the cable in OLD port 48 alone, until Tamika says. That cable feeds the old switch. |   |   |   |   |   |   |   |   |
| NEW<br>port | Jack | What's on it | Where it is | OLD<br>port | VLAN | Check after it's moved | Moved | Checked |
| Fiber<br>1/1/1 | FP2<br>1-2 | UPLINK to core switch<br>PVD-CORE-SW1 Gi1/1/1 | Fiber panel | none | Trunk<br>(native 999) | TAMIKA DOES THIS. Both fiber links up and bundled before anything else moves. | ☐ | ☐ |
| Fiber<br>1/1/2 | FP2<br>3-4 | UPLINK to core switch<br>PVD-CORE-SW1 Gi1/1/2 | Fiber panel | none | Trunk<br>(native 999) | TAMIKA DOES THIS. Both fiber links up and bundled before anything else moves. | ☐ | ☐ |
| 1 | 2A-01 | PC + phone<br>WS-F2-SUP1 / PH-2201 | Supervisors, desk 1 | 1 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 2 | 2A-02 | PC + phone<br>WS-F2-SUP2 / PH-2202 | Supervisors, desk 2 | 2 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 3 | 2A-03 | Printer<br>PR-F2-01 | Supervisors, copier nook | 5 | 20 Office | Printer on: no network error on it, prints a test page. Tamika pings 10.24.20.41. | ☐ | ☐ |
| 4 | 2A-04 | PC + phone<br>WS-F2-QC1 / PH-2203 | QC room | 3 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 5 | 2A-05 | PC, no phone<br>WS-F2-QC2 | QC room | 4 | 20 Office<br>+ 30 Voice | PC on: opens a web page. | ☐ | ☐ |
| 6 | 2A-06 | X-ray analyzer<br>XRF-01 | QC room, bench | 6 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.31. | ☐ | ☐ |
| 7 | 2A-07 | CNC machine 1<br>CNC-01 | CNC row | 9 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.11. | ☐ | ☐ |
| 8 | 2A-08 | CNC machine 2<br>CNC-02 | CNC row | 10 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.12. | ☐ | ☐ |
| 9 | 2A-09 | CNC machine 3<br>CNC-03 | CNC row | 11 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.13. | ☐ | ☐ |
| 10 | 2A-10 | NOTHING<br>Held for CNC-04 (October) | CNC row | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 11 | 2A-11 | Shop terminal<br>ST-F2-01 | CNC row, column C4 | 12 | 20 Office | Terminal on: opens its job screen. | ☐ | ☐ |
| 12 | 2A-12 | EDM machine<br>EDM-01 | CNC row | 13 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.15. | ☐ | ☐ |
| 13 | 2A-13 | Camera<br>CAM-2-01 | CNC row, ceiling | 25 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 14 | 2A-14 | Camera<br>CAM-2-02 | Main aisle, ceiling | 26 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 15 | 2A-15 | Laser welder 1<br>LAS-01 | Laser bench | 14 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.16. | ☐ | ☐ |
| 16 | 2A-16 | Laser welder 2<br>LAS-02<br>(had no sticker: add one) | Laser bench | 17 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.17. | ☐ | ☐ |
| 17 | 2A-17 | Casting machine<br>CST-01 | Casting | 15 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.21. | ☐ | ☐ |
| 18 | 2A-18 | Furnace 1 (small network box)<br>FRN-01 | Casting, furnace wall | 16 | 40 Production | Small box on: port light is green. Tamika pings 10.24.40.22. | ☐ | ☐ |
| 19 | 2A-19 | Furnace 2 (small network box)<br>FRN-02 | Casting, furnace wall | 18 | 40 Production | Small box on: port light is green. Tamika pings 10.24.40.23. | ☐ | ☐ |
| 20 | 2A-20 | Shop terminal<br>ST-F2-02 | Casting | 19 | 20 Office | Terminal on: opens its job screen. | ☐ | ☐ |
| 21 | 2A-21 | Wi-Fi access point<br>AP-F2-01 | Casting, ceiling | 41 | 10 Mgmt<br>+ 20, 40, 60 | Restarts, allow 5 minutes. After: its light is solid blue, and a phone or laptop next to it gets Wi-Fi. | ☐ | ☐ |
| 22 | 2A-22 | Camera<br>CAM-2-03 | Casting, ceiling | 27 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 23 | 2A-23 | Plating rectifier controller<br>PLT-01 | Plating, control cabinet | 21 | 40 Production | Controller on: port light is green. Tamika pings 10.24.40.24. Must stay in this exact port (special speed setting). | ☐ | ☐ |
| 24 | 2A-24 | Plating bath pH / temp controller<br>PLT-02 | Plating, control cabinet | 22 | 40 Production | Controller on: port light is green. Tamika pings 10.24.40.25. | ☐ | ☐ |
| 25 | 2A-25 | Shop terminal<br>ST-F2-03 | Plating | 20 | 20 Office | Terminal on: opens its job screen. | ☐ | ☐ |
| 26 | 2A-26 | NEW camera<br>CAM-2-04 | Plating, ceiling | none,<br>new | 50 Cameras | First time on. Give it 3 minutes. Tamika pings 10.24.50.24 and looks for its picture on the recorder. | ☐ | ☐ |
| 27 | 2A-27 | Phone only<br>PH-2204 | Plating office | 7 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. | ☐ | ☐ |
| 28 | 2A-28 | Waste treatment controller<br>WWT-01<br>(had no sticker: add one) | Plating, rear wall | 23 | 40 Production | Controller on: port light is green. Tamika pings 10.24.40.26. Must stay in this exact port (special speed setting). | ☐ | ☐ |
| 29 | 2A-29 | Little 8-port switch<br>SW-MINI-01 | Polishing, bench end | 24 | 20 Office | 2 things run through it. Check both: shop terminal (ST-F2-04) opens its job screen, label printer (LP-F2-01) prints. Tamika pings 10.24.20.51. | ☐ | ☐ |
| 30 | 2A-30 | Dust collector control box<br>DCG-01 | Polishing, dust collector | 31 | 70 Facilities | Controller on: port light is green. Tamika pings 10.24.70.21. | ☐ | ☐ |
| 31 | 2A-31 | Camera<br>CAM-2-05 | Polishing, ceiling | 28 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 32 | 2A-32 | Wi-Fi access point<br>AP-F2-02 | Polishing, ceiling | 42 | 10 Mgmt<br>+ 20, 40, 60 | Restarts, allow 5 minutes. After: its light is solid blue, and a phone or laptop next to it gets Wi-Fi. | ☐ | ☐ |
| 33 | 2A-33 | PC + phone<br>WS-F2-STK1 / PH-2205 | Stockroom, window | 32 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 34 | 2A-34 | Label printer<br>LP-F2-02 | Stockroom | 33 | 20 Office | Printer on: no network error on it, prints a test label. Tamika pings 10.24.20.52. | ☐ | ☐ |
| 35 | 2A-35 | Stockroom scale (small network box)<br>SCL-01 | Stockroom, weigh station | 34 | 40 Production | Small box on: port light is green. Tamika pings 10.24.40.41. | ☐ | ☐ |
| 36 | 2A-36 | Camera<br>CAM-2-06 | Vault, ceiling | 29 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 37 | 2A-37 | Vault door lock controller<br>DR-F2-01 | Vault door | 37 | 70 Facilities | STOP: first put someone at the vault door and make sure nobody is inside. The lock controller loses power for a few minutes. After: a badge opens the door and it locks again. Tamika pings 10.24.70.11. | ☐ | ☐ |
| 38 | 2A-38 | Stair B door lock controller<br>DR-F2-02 | Stair B door | 38 | 70 Facilities | STOP: first put someone at the Stair B door. The lock controller loses power for a few minutes. After: a badge opens the door and it locks again. Tamika pings 10.24.70.12. | ☐ | ☐ |
| 39 | 2A-39 | Time clock<br>TC-F2-01 | Stair B, wall | 36 | 70 Facilities<br>(WAS 20) | Clock restarts. After: do a test punch. Its address changes today. Tamika pings the new one, 10.24.70.31. | ☐ | ☐ |
| 40 | 2A-40 | Phone only<br>PH-2206 | Break room, wall | 8 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. | ☐ | ☐ |
| 41 | 2A-41 | PC + phone<br>WS-F2-MNT1 / PH-2207 | Maintenance | 35 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 42 | 2A-42 | NEW camera<br>CAM-2-07 | Freight elevator, ceiling | none,<br>new | 50 Cameras | First time on. Give it 3 minutes. Tamika pings 10.24.50.27 and looks for its picture on the recorder. | ☐ | ☐ |
| 43 | 2A-43 | NEW Wi-Fi access point<br>AP-F2-03 | Stockroom hall, ceiling | none,<br>new | 10 Mgmt<br>+ 20, 40, 60 | First time on, allow 5 minutes. After: its light is solid blue, and a phone or laptop next to it gets Wi-Fi. | ☐ | ☐ |
| 44 | 2A-44 | NOTHING<br>Spare | Main aisle, column B2 | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 45 | 2A-45 | NOTHING<br>Spare | Main aisle, column B5 | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 46 | 2A-46 | NOTHING<br>Spare | Polishing | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 47 | 2A-47 | NOTHING<br>Spare | Stockroom | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 48 | none | UPS (battery backup) network card<br>UPS-F2 | Closet, in rack | 47 | 10 Mgmt | Move the UPS's own cable straight to this port. It does not go through the panel. Tamika pings 10.24.10.32. | ☐ | ☐ |

… (1 more rows in the original file)

**Sheet: Floor 3**

| FLOOR 3 CLOSET: move everything from the old switch (PVD-2960-F3) to the new switch (PVD-F3-SW1) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Saturday 8/22/2026, 6 AM.   21 cables to connect: 20 from the old switch, 1 brand new.   3 ports stay empty. |   |   |   |   |   |   |   |   |
| 1.  Do not start until Tamika says GO. She connects the two fiber cords first. |   |   |   |   |   |   |   |   |
| 2.  One line at a time, top to bottom. Pull the old cord off the jack. Its other end must be in the OLD port listed. If it is not, stop and tell Tamika. |   |   |   |   |   |   |   |   |
| 3.  Run a 6-inch blue cord from the panel to the NEW port with the same number. Panel 1 to port 1, 2 to 2. Tick Moved. Lines marked new have no old cord to pull. |   |   |   |   |   |   |   |   |
| 4.  Port light should turn green, steady or blinking. Then do the check on that line and tick Checked. |   |   |   |   |   |   |   |   |
| 5.  No light? Is the machine switched on? Machines that are off show no light, and that is normal. Turn it on, or write OFF in the Checked box and go on. |   |   |   |   |   |   |   |   |
| 6.  Switched on and still not working? Put the old cord back in the OLD port, write the line down, tell Tamika, go on. Keep each old cord until its line is checked. |   |   |   |   |   |   |   |   |
| 7.  Leave the old switch on, and leave the cable in OLD port 24 alone, until Tamika says. That cable feeds the old switch. |   |   |   |   |   |   |   |   |
| NEW<br>port | Jack | What's on it | Where it is | OLD<br>port | VLAN | Check after it's moved | Moved | Checked |
| Fiber<br>1/1/1 | FP3<br>1-2 | UPLINK to core switch<br>PVD-CORE-SW1 Gi1/1/3 | Fiber panel | none | Trunk<br>(native 999) | TAMIKA DOES THIS. Both fiber links up and bundled before anything else moves. | ☐ | ☐ |
| Fiber<br>1/1/2 | FP3<br>3-4 | UPLINK to core switch<br>PVD-CORE-SW1 Gi1/1/4 | Fiber panel | none | Trunk<br>(native 999) | TAMIKA DOES THIS. Both fiber links up and bundled before anything else moves. | ☐ | ☐ |
| 1 | 3A-01 | PC + phone<br>WS-F3-CAD1 / PH-2301 | Design, desk 1 | 1 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 2 | 3A-02 | PC + phone<br>WS-F3-CAD2 / PH-2302 | Design, desk 2 | 2 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 3 | 3A-03 | PC, no phone<br>WS-F3-CAD3 | Design, desk 3 | 3 | 20 Office<br>+ 30 Voice | PC on: opens a web page. | ☐ | ☐ |
| 4 | 3A-04 | Wax 3D printer<br>WAX-01 | Design, wax room | 9 | 40 Production | Machine on: port light is green. Tamika pings 10.24.40.51. | ☐ | ☐ |
| 5 | 3A-05 | Plotter<br>PR-F3-01 | Design | 4 | 20 Office | Printer on: no network error on it, prints a test page. Tamika pings 10.24.20.42. | ☐ | ☐ |
| 6 | 3A-06 | Wi-Fi access point<br>AP-F3-01 | Design, ceiling | 21 | 10 Mgmt<br>+ 20, 40, 60 | Restarts, allow 5 minutes. After: its light is solid blue, and a phone or laptop next to it gets Wi-Fi. | ☐ | ☐ |
| 7 | 3A-07 | Shop terminal<br>ST-F3-01 | Assembly, line 1 | 5 | 20 Office | Terminal on: opens its job screen. | ☐ | ☐ |
| 8 | 3A-08 | Shop terminal<br>ST-F3-02 | Assembly, line 2 | 6 | 20 Office | Terminal on: opens its job screen. | ☐ | ☐ |
| 9 | 3A-09 | Camera<br>CAM-3-01 | Assembly, ceiling | 17 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 10 | 3A-10 | PC + phone<br>WS-F3-SMP1 / PH-2303 | Sample room | 7 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 11 | 3A-11 | Phone only<br>PH-2304 | Assembly lead desk | 8 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. | ☐ | ☐ |
| 12 | 3A-12 | NOTHING<br>Spare | Assembly, line 3 | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 13 | 3A-13 | PC + phone<br>WS-F3-PK1 / PH-2305 | Packing, desk | 10 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. PC on: opens a web page. | ☐ | ☐ |
| 14 | 3A-14 | Label printer<br>LP-F3-01<br>(had no sticker: add one) | Packing, line end | 13 | 20 Office | Printer on: no network error on it, prints a test label. Tamika pings 10.24.20.53. | ☐ | ☐ |
| 15 | 3A-15 | Label printer<br>LP-F3-02 | Packing | 12 | 20 Office | Printer on: no network error on it, prints a test label. Tamika pings 10.24.20.54. | ☐ | ☐ |
| 16 | 3A-16 | Packing scale (small network box)<br>SCL-02 | Packing, scale | 14 | 40 Production | Small box on: port light is green. Tamika pings 10.24.40.42. | ☐ | ☐ |
| 17 | 3A-17 | Camera<br>CAM-3-02 | Packing, ceiling | 18 | 50 Cameras | Camera restarts. After: Tamika sees its picture on the recorder. | ☐ | ☐ |
| 18 | 3A-18 | NEW camera<br>CAM-3-03 | Stair B, ceiling | none,<br>new | 50 Cameras | First time on. Give it 3 minutes. Tamika pings 10.24.50.33 and looks for its picture on the recorder. | ☐ | ☐ |
| 19 | 3A-19 | Wi-Fi access point<br>AP-F3-02 | Packing, ceiling | 22 | 10 Mgmt<br>+ 20, 40, 60 | Restarts, allow 5 minutes. After: its light is solid blue, and a phone or laptop next to it gets Wi-Fi. | ☐ | ☐ |
| 20 | 3A-20 | Phone only<br>PH-2306 | Training table | 11 | 20 Office<br>+ 30 Voice | Phone restarts. After: dial tone. Then plug a laptop into the phone: opens a web page. | ☐ | ☐ |
| 21 | 3A-21 | Printer<br>PR-F3-02 | Packing | 15 | 20 Office | Printer on: no network error on it, prints a test page. Tamika pings 10.24.20.43. | ☐ | ☐ |
| 22 | 3A-22 | NOTHING<br>Spare | Assembly, window | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 23 | 3A-23 | NOTHING<br>Spare | Packing | none | 999 (off) | LEAVE EMPTY. No cord. Port is turned off. |   |   |
| 24 | none | UPS (battery backup) network card<br>UPS-F3 | Closet, in rack | 23 | 10 Mgmt | Move the UPS's own cable straight to this port. It does not go through the panel. Tamika pings 10.24.10.33. | ☐ | ☐ |
| Fiber ports 1/1/3 and 1/1/4 stay empty.   Gray lines: leave empty. |   |   |   |   |   |   |   |   |

**Sheet: PoE budget (Tamika)**

| PoE set aside by class against each switch budget |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| NET-STD-03 section 6. Watts by device class, not measured draw. Total must stay under 80% of the budget. |   |   |   |   |   |   |   |   |
| Switch | Model | Power supply | Budget (W) | 80% limit (W) | Set aside (W) | Left under limit (W) | % of budget | Result |
| PVD-F2-SW1 | C9200L-48P-4G-E | PWR-C5-1KWAC | 740 | 592 | 322.2 | 269.8 | 0.4354 | OK |
| PVD-F3-SW1 | C9200L-24P-4G-E | PWR-C5-600WAC | 370 | 296 | 148.2 | 147.8 | 0.4005 | OK |
| Includes the four new PoE devices (CAM-2-04, CAM-2-07, AP-F2-03, CAM-3-03). Budgets are from packing slip PS-118402. |   |   |   |   |   |   |   |   |
| PoE class | Watts each | PVD-F2-SW1 count | PVD-F3-SW1 count |   |   |   |   |   |
| 1 | 4 | 0 | 0 |   |   |   |   |   |
| 2 | 7 | 7 | 6 |   |   |   |   |   |
| 3 | 15.4 | 8 | 3 |   |   |   |   |   |
| 4 | 30 | 5 | 2 |   |   |   |   |   |
| Every powered device |   |   |   |   |   |   |   |   |
| Switch | New port | Jack | Device | PoE class | Watts set aside |   |   |   |
| PVD-F2-SW1 | 1 | 2A-01 | PH-2201 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 2 | 2A-02 | PH-2202 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 4 | 2A-04 | PH-2203 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 13 | 2A-13 | CAM-2-01 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 14 | 2A-14 | CAM-2-02 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 21 | 2A-21 | AP-F2-01 | 4 | 30 |   |   |   |
| PVD-F2-SW1 | 22 | 2A-22 | CAM-2-03 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 26 | 2A-26 | CAM-2-04 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 27 | 2A-27 | PH-2204 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 31 | 2A-31 | CAM-2-05 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 32 | 2A-32 | AP-F2-02 | 4 | 30 |   |   |   |
| PVD-F2-SW1 | 33 | 2A-33 | PH-2205 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 36 | 2A-36 | CAM-2-06 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 37 | 2A-37 | DR-F2-01 | 4 | 30 |   |   |   |
| PVD-F2-SW1 | 38 | 2A-38 | DR-F2-02 | 4 | 30 |   |   |   |
| PVD-F2-SW1 | 39 | 2A-39 | TC-F2-01 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 40 | 2A-40 | PH-2206 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 41 | 2A-41 | PH-2207 | 2 | 7 |   |   |   |
| PVD-F2-SW1 | 42 | 2A-42 | CAM-2-07 | 3 | 15.4 |   |   |   |
| PVD-F2-SW1 | 43 | 2A-43 | AP-F2-03 | 4 | 30 |   |   |   |
| PVD-F3-SW1 | 1 | 3A-01 | PH-2301 | 2 | 7 |   |   |   |
| PVD-F3-SW1 | 2 | 3A-02 | PH-2302 | 2 | 7 |   |   |   |
| PVD-F3-SW1 | 6 | 3A-06 | AP-F3-01 | 4 | 30 |   |   |   |
| PVD-F3-SW1 | 9 | 3A-09 | CAM-3-01 | 3 | 15.4 |   |   |   |
| PVD-F3-SW1 | 10 | 3A-10 | PH-2303 | 2 | 7 |   |   |   |
| PVD-F3-SW1 | 11 | 3A-11 | PH-2304 | 2 | 7 |   |   |   |
| PVD-F3-SW1 | 13 | 3A-13 | PH-2305 | 2 | 7 |   |   |   |
| PVD-F3-SW1 | 17 | 3A-17 | CAM-3-02 | 3 | 15.4 |   |   |   |
| PVD-F3-SW1 | 18 | 3A-18 | CAM-3-03 | 3 | 15.4 |   |   |   |
| PVD-F3-SW1 | 19 | 3A-19 | AP-F3-02 | 4 | 30 |   |   |   |
| PVD-F3-SW1 | 20 | 3A-20 | PH-2306 | 2 | 7 |   |   |   |

## PVD-F2-SW1.txt

[Open the file](output/PVD-F2-SW1.txt) · text, 19 KB

```
! PVD-F2-SW1   Floor 2 closet   C9200L-48P-4G-E   IOS XE 17.12.4
! Full configuration to NET-STD-03 rev D
!
! Before pasting:
!   1. Fill the four tokens in double angle brackets. Each one appears once.
!   2. Answer "no" to the setup dialog and get to the Switch# prompt. Paste from there.
!   3. Set a line delay of about 100 ms in the terminal program. The console has no
!      flow control and will drop characters at full speed.
! "Portfast" and "AutoQoS" warnings during the paste are normal.
!
configure terminal
!
hostname PVD-F2-SW1
!
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
no ip domain lookup
ip domain name promenadefindings.com
!
! ----- Login -----
enable algorithm-type scrypt secret <<ENABLE>>
username netadmin privilege 15 algorithm-type scrypt secret <<NETADMIN>>
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa authorization console
!
! ----- Time -----
clock timezone EST -5 0
clock summer-time EDT recurring
!
! ----- VLANs -----
vtp mode off
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PRODUCTION
!
vlan 50
 name CAMERAS
!
vlan 60
 name GUEST
!
vlan 70
 name FACILITIES
!
vlan 999
 name UNUSED
!
! ----- Spanning tree and error recovery -----
spanning-tree mode rapid-pvst
spanning-tree extend system-id
errdisable recovery cause bpduguard
errdisable recovery interval 300
!
! ----- DHCP snooping -----
ip dhcp snooping vlan 10,20,30,40,50,60,70
no ip dhcp snooping information option
ip dhcp snooping
!
! ----- Neighbor discovery -----
lldp run
cdp run
!
! ----- Management interface -----
no ip routing
ip default-gateway 10.24.10.1
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.24.10.22 255.255.255.0
 no shutdown
!
interface GigabitEthernet0/0
 no ip address
 shutdown
!
! ----- Uplink bundle to PVD-CORE-SW1 -----
interface Port-channel1
 description UPLINK PVD-CORE-SW1 Po12
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/1
 description UPLINK PVD-CORE-SW1 Gi1/1/1
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport nonegotiate
 cdp enable
 udld port aggressive
 ip dhcp snooping trust
 channel-group 1 mode active
 no shutdown
!
interface GigabitEthernet1/1/2
 description UPLINK PVD-CORE-SW1 Gi1/1/2
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport nonegotiate
 cdp enable
 udld port aggressive
 ip dhcp snooping trust
 channel-group 1 mode active
 no shutdown
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport mode access
 switchport access vlan 999
 no cdp enable
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
 switchport mode access
 switchport access vlan 999
 no cdp enable
 shutdown
!
! ----- Copper ports -----
interface GigabitEthernet1/0/1
 description 2A-01 WS-F2-SUP1/PH-2201
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/2
 description 2A-02 WS-F2-SUP2/PH-2202
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/3
 description 2A-03 PR-F2-01
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/4
 description 2A-04 WS-F2-QC1/PH-2203
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/5
 description 2A-05 WS-F2-QC2
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/6
 description 2A-06 XRF-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/7
 description 2A-07 CNC-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/8
 description 2A-08 CNC-02
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/9
 description 2A-09 CNC-03
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/10
 description 2A-10 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/11
 description 2A-11 ST-F2-01
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/12
 description 2A-12 EDM-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/13
 description 2A-13 CAM-2-01
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/14
 description 2A-14 CAM-2-02
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/15
 description 2A-15 LAS-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/16
 description 2A-16 LAS-02
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/17
 description 2A-17 CST-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/18
 description 2A-18 FRN-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/19
 description 2A-19 FRN-02
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/20
 description 2A-20 ST-F2-02
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/21
 description 2A-21 AP-F2-01
 switchport mode trunk
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
 no shutdown
!
interface GigabitEthernet1/0/22
 description 2A-22 CAM-2-03
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/23
 description 2A-23 PLT-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 speed 100
 duplex full
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/24
 description 2A-24 PLT-02
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/25
 description 2A-25 ST-F2-03
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/26
 description 2A-26 CAM-2-04
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/27
 description 2A-27 PH-2204
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/28
 description 2A-28 WWT-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 speed 100
 duplex full
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/29
 description 2A-29 SW-MINI-01
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/30
 description 2A-30 DCG-01
 switchport mode access
 switchport access vlan 70
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/31
 description 2A-31 CAM-2-05
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/32
 description 2A-32 AP-F2-02
 switchport mode trunk
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
 no shutdown
!
interface GigabitEthernet1/0/33
 description 2A-33 WS-F2-STK1/PH-2205
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/34
 description 2A-34 LP-F2-02
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/35
 description 2A-35 SCL-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/36
 description 2A-36 CAM-2-06
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/37
 description 2A-37 DR-F2-01
 switchport mode access
 switchport access vlan 70
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/38
 description 2A-38 DR-F2-02
 switchport mode access
 switchport access vlan 70
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/39
 description 2A-39 TC-F2-01
 switchport mode access
 switchport access vlan 70
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/40
 description 2A-40 PH-2206
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/41
 description 2A-41 WS-F2-MNT1/PH-2207
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/42
 description 2A-42 CAM-2-07
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/43
 description 2A-43 AP-F2-03
 switchport mode trunk
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
 no shutdown
!
interface GigabitEthernet1/0/44
 description 2A-44 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/45
 description 2A-45 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/46
 description 2A-46 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/47
 description 2A-47 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/48
 description LOCAL UPS-F2
 switchport mode access
 switchport access vlan 10
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
! ----- Remote access -----
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-ACCESS
 10 permit 10.24.10.0 0.0.0.255
 20 permit 10.24.20.15
!
banner login #
Promenade Findings & Chain, Inc. Authorized users only.
#
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-ACCESS in
 exec-timeout 10 0
 transport input ssh
!
! ----- Syslog, SNMP, NTP -----
logging trap informational
logging source-interface Vlan10
logging host 10.24.10.6
!
snmp-server group NETMON v3 priv
snmp-server user nmsread NETMON v3 auth sha <<SNMP-AUTH>> priv aes 128 <<SNMP-PRIV>>
snmp-server location Floor 2 closet
snmp-server contact Tamika Oliver
snmp-server trap-source Vlan10
snmp-server host 10.24.10.6 version 3 priv nmsread
snmp-server enable traps storm-control
!
ntp source Vlan10
ntp server 10.24.10.1
!
! ----- SSH key. Takes a few seconds. -----
crypto key generate rsa modulus 2048
!
!
!
ip ssh version 2
!
end
write memory
```

## PVD-F3-SW1.txt

[Open the file](output/PVD-F3-SW1.txt) · text, 12 KB

```
! PVD-F3-SW1   Floor 3 closet   C9200L-24P-4G-E   IOS XE 17.12.4
! Full configuration to NET-STD-03 rev D
!
! Before pasting:
!   1. Fill the four tokens in double angle brackets. Each one appears once.
!   2. Answer "no" to the setup dialog and get to the Switch# prompt. Paste from there.
!   3. Set a line delay of about 100 ms in the terminal program. The console has no
!      flow control and will drop characters at full speed.
! "Portfast" and "AutoQoS" warnings during the paste are normal.
!
configure terminal
!
hostname PVD-F3-SW1
!
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
no ip domain lookup
ip domain name promenadefindings.com
!
! ----- Login -----
enable algorithm-type scrypt secret <<ENABLE>>
username netadmin privilege 15 algorithm-type scrypt secret <<NETADMIN>>
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa authorization console
!
! ----- Time -----
clock timezone EST -5 0
clock summer-time EDT recurring
!
! ----- VLANs -----
vtp mode off
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PRODUCTION
!
vlan 50
 name CAMERAS
!
vlan 60
 name GUEST
!
vlan 999
 name UNUSED
!
! ----- Spanning tree and error recovery -----
spanning-tree mode rapid-pvst
spanning-tree extend system-id
errdisable recovery cause bpduguard
errdisable recovery interval 300
!
! ----- DHCP snooping -----
ip dhcp snooping vlan 10,20,30,40,50,60
no ip dhcp snooping information option
ip dhcp snooping
!
! ----- Neighbor discovery -----
lldp run
cdp run
!
! ----- Management interface -----
no ip routing
ip default-gateway 10.24.10.1
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.24.10.23 255.255.255.0
 no shutdown
!
interface GigabitEthernet0/0
 no ip address
 shutdown
!
! ----- Uplink bundle to PVD-CORE-SW1 -----
interface Port-channel1
 description UPLINK PVD-CORE-SW1 Po13
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/1
 description UPLINK PVD-CORE-SW1 Gi1/1/3
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport nonegotiate
 cdp enable
 udld port aggressive
 ip dhcp snooping trust
 channel-group 1 mode active
 no shutdown
!
interface GigabitEthernet1/1/2
 description UPLINK PVD-CORE-SW1 Gi1/1/4
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport nonegotiate
 cdp enable
 udld port aggressive
 ip dhcp snooping trust
 channel-group 1 mode active
 no shutdown
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport mode access
 switchport access vlan 999
 no cdp enable
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
 switchport mode access
 switchport access vlan 999
 no cdp enable
 shutdown
!
! ----- Copper ports -----
interface GigabitEthernet1/0/1
 description 3A-01 WS-F3-CAD1/PH-2301
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/2
 description 3A-02 WS-F3-CAD2/PH-2302
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/3
 description 3A-03 WS-F3-CAD3
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/4
 description 3A-04 WAX-01
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/5
 description 3A-05 PR-F3-01
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/6
 description 3A-06 AP-F3-01
 switchport mode trunk
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
 no shutdown
!
interface GigabitEthernet1/0/7
 description 3A-07 ST-F3-01
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/8
 description 3A-08 ST-F3-02
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/9
 description 3A-09 CAM-3-01
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/10
 description 3A-10 WS-F3-SMP1/PH-2303
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/11
 description 3A-11 PH-2304
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/12
 description 3A-12 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/13
 description 3A-13 WS-F3-PK1/PH-2305
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/14
 description 3A-14 LP-F3-01
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/15
 description 3A-15 LP-F3-02
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/16
 description 3A-16 SCL-02
 switchport mode access
 switchport access vlan 40
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/17
 description 3A-17 CAM-3-02
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/18
 description 3A-18 CAM-3-03
 switchport mode access
 switchport access vlan 50
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/19
 description 3A-19 AP-F3-02
 switchport mode trunk
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
 no shutdown
!
interface GigabitEthernet1/0/20
 description 3A-20 PH-2306
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 30
 switchport nonegotiate
 power inline auto
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 auto qos voip trust
 no shutdown
!
interface GigabitEthernet1/0/21
 description 3A-21 PR-F3-02
 switchport mode access
 switchport access vlan 20
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
interface GigabitEthernet1/0/22
 description 3A-22 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/23
 description 3A-23 PARKED
 switchport mode access
 switchport access vlan 999
 power inline never
 no cdp enable
 shutdown
!
interface GigabitEthernet1/0/24
 description LOCAL UPS-F3
 switchport mode access
 switchport access vlan 10
 switchport nonegotiate
 power inline never
 no cdp enable
 storm-control broadcast level 1.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
 no shutdown
!
! ----- Remote access -----
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-ACCESS
 10 permit 10.24.10.0 0.0.0.255
 20 permit 10.24.20.15
!
banner login #
Promenade Findings & Chain, Inc. Authorized users only.
#
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-ACCESS in
 exec-timeout 10 0
 transport input ssh
!
! ----- Syslog, SNMP, NTP -----
logging trap informational
logging source-interface Vlan10
logging host 10.24.10.6
!
snmp-server group NETMON v3 priv
snmp-server user nmsread NETMON v3 auth sha <<SNMP-AUTH>> priv aes 128 <<SNMP-PRIV>>
snmp-server location Floor 3 closet
snmp-server contact Tamika Oliver
snmp-server trap-source Vlan10
snmp-server host 10.24.10.6 version 3 priv nmsread
snmp-server enable traps storm-control
!
ntp source Vlan10
ntp server 10.24.10.1
!
! ----- SSH key. Takes a few seconds. -----
crypto key generate rsa modulus 2048
!
!
!
ip ssh version 2
!
end
write memory
```
