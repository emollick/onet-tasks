# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MOP-2026-014\_Firmware\_Rollout.xlsx

[Open the file](output/MOP-2026-014_Firmware_Rollout.xlsx) · Excel workbook, 50 KB

**Sheet: Plan**

| NX 8.2.1 firmware rollout, with MOP-2026-014 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Built from the 8/10/2026 phone export and status capture. Draft for change review 8/13/2026. |   |   |   |   |   |   |   |
| Night | Batches | First start | Last finish | Min spare | Loads | What gets done | Where we are |
| 2026-08-17 | 9 | 18:00 | 21:14 | 46 | 29 | Shelf spares as pilot. BG-20s at CC, DON, RAV and LC (LC takes two loads). DON, RAV and LC phones. | Both at OPS |
| 2026-08-18 | 11 | 18:00 | 21:14 | 46 | 44 | OPS phones, fire/SCADA and gate ATAs, four consoles one at a time, Load Mgmt Desk. CC ATA and phones. | One at OPS. One at CC for the fire panel test, then OPS |
| 2026-08-19 | 5 | 18:00 | 19:54 | 126 | 57 | STP phones. Four unregistered phones on the bench. HQ phones and elevator ATA. | OPS bench until 18:30, then both at HQ |
| 2026-08-20 | 0 | - | - | 240 | 0 | Reserve for reruns. No CC work (irrigator meeting until 21:30). LC after 20:00. | As needed |
| 2026-08-22 | 1 | 22:25 | 22:40 | MOP | 1 | BG-60 at 22:25, inside the MOP window. Then the server pair. | HQ and OPS |
| 2026-08-24 | 4 | 18:00 | 19:15 | 165 | 49 | 6.2.3 starts once 8.2.1 is signed off. Bench pilot, OPS phones, HQ common areas. | One at OPS, one at HQ from 19:00 |
| 2026-08-25 | 5 | 18:00 | 19:49 | 131 | 60 | CC, DON, STP. HQ Customer Service, offices and Engineering. | Both at HQ |
| 2026-08-26 | 7 | 18:00 | 20:59 | 61 | 19 | RAV, four consoles one at a time, LC after 20:00, Load Mgmt Desk. | Both at OPS |
| 2026-08-27 | 0 | - | - | 240 | 0 | Reserve for reruns. Everything finished tonight. LC after 20:00. | As needed |
| Total | 42 |   |   |   | 259 |   |   |
| Model | Units | Goes to | 0 loads | 1 load | 2 loads | Note |   |
| BG-60 | 1 | 4.6.2 | 0 | 1 | 0 | Saturday window |   |
| BG-20 | 5 | 4.6.2 | 1 | 3 | 1 | STP is already there. LC takes two loads. |   |
| N450 | 11 | 6.2.3 | 0 | 3 | 8 |   |   |
| N420 | 64 | 6.2.3 | 0 | 15 | 49 | Includes 3 shelf spares |   |
| N410 rev B, C | 51 | 6.2.3 | 0 | 8 | 43 | Rev B and C. Includes 1 shelf spare and 3 unregistered phones |   |
| N410 rev A | 17 | 5.12.4 | 4 | 13 | 0 | Rev A. Includes 1 shelf spare and 1 unregistered phone. Last release for this hardware |   |
| N60C | 7 | 3.4.1 | 1 | 6 | 0 |   |   |
| A4 | 11 | 2.8.0 | 3 | 8 | 0 | Includes 1 shelf spare |   |
| Total | 167 |   | 9 | 57 | 101 | 6 gateways + 155 assigned phones and ATAs + 6 shelf spares |   |
| Read before running |   |   |   |   |   |   |   |
| 1.  Rev A N410s (17) stop at 5.12.4. They run on 8.2.1, but Norvane support ends 3/31/2027, so they need replacing before then. Filter Devices on N410, rev A. |   |   |   |   |   |   |   |
| 2.  No 6.x goes on any phone until K Payne signs off 8.2.1 on Mon 8/24. A phone on 6.x will not go back to a 7.4 server. |   |   |   |   |   |   |   |
| 3.  A phone or ATA below minimum at Saturday's switchover will not register. It then needs the bench port: endpoint bench-load &lt;MAC&gt; &lt;file&gt;, about 10 min per load. |   |   |   |   |   |   |   |
| 4.  The four unregistered phones are loaded on the OPS Comm Shop bench, not at their jacks. Someone has to bring them in by Wed 8/19 17:00, including one each from DON and RAV. |   |   |   |   |   |   |   |
| 5.  CC has no rerun night after Wed 8/19 before the window (irrigator meeting Thu 8/20). LC is after 20:00 every night. |   |   |   |   |   |   |   |
| 6.  If a pilot fails, stop for the night. If more than two devices in a list do not come back, do not start the next list. |   |   |   |   |   |   |   |
| 7.  Start times leave a few minutes between batches to check the last one. If a batch runs over, push the rest back; every night has at least 45 min spare. |   |   |   |   |   |   |   |
| 8.  Run the fire panel, elevator and console batches only after the calls in the "Before you start" column are made. |   |   |   |   |   |   |   |
| Colors: green = before the window, blue = Saturday window, orange = after. |   |   |   |   |   |   |   |

**Sheet: Devices**

| Ext | Name | Site | Location | Type | Model | HW rev | MAC / serial | Status 8/10 | On now | Goes to | Loads | Load 1 | Night | Batch | Start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | GI-HQ gateway | GI-HQ | Telecom Room 118 | Gateway | BG-60 |   | BG6-004418 | UP | 4.5.1 | 4.6.2 | 1 | bg-4.6.2.bin | 2026-08-22 | 0822-BG | 22:25 |
|   | CC gateway | CC | Comm closet | Gateway | BG-20 |   | BG2-020933 | UP | 4.5.1 | 4.6.2 | 1 | bg-4.6.2.bin | 2026-08-17 | 0817-02 | 18:15 |
|   | DON gateway | DON | Comm closet | Gateway | BG-20 |   | BG2-020935 | UP | 4.5.1 | 4.6.2 | 1 | bg-4.6.2.bin | 2026-08-17 | 0817-03 | 18:35 |
|   | STP gateway | STP | Comm closet | Gateway | BG-20 |   | BG2-031276 | UP | 4.6.2 | 4.6.2 | 0 | None |   |   |   |
|   | RAV gateway | RAV | Comm closet | Gateway | BG-20 |   | BG2-020938 | UP | 4.5.1 | 4.6.2 | 1 | bg-4.6.2.bin | 2026-08-17 | 0817-04 | 18:55 |
|   | LC gateway | LC | Comm closet | Gateway | BG-20 |   | BG2-017702 | UP | 4.3.0 | 4.6.2 | 2 | bg-4.4.2.bin | 2026-08-17 | 0817-07 | 20:15 |
| 1001 | Reception | GI-HQ | Lobby | Phone | N450 | B | 7C:4E:56:1A:EC:06 | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-04 | 19:10 |
| 1002 | CSR 1 | GI-HQ | Customer Service | Phone | N420 | B | 7C:4E:56:1B:A1:7D | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1003 | CSR 2 | GI-HQ | Customer Service | Phone | N420 | B | 7C:4E:56:1A:0A:59 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1004 | CSR 3 | GI-HQ | Customer Service | Phone | N420 | C | 7C:4E:56:1B:02:21 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1005 | CSR 4 | GI-HQ | Customer Service | Phone | N420 | B | 7C:4E:56:23:00:17 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1006 | CSR 5 | GI-HQ | Customer Service | Phone | N420 | B | 7C:4E:56:1B:86:57 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1007 | CSR 6 | GI-HQ | Customer Service | Phone | N420 | C | 7C:4E:56:23:8F:BF | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1008 | CSR 7 | GI-HQ | Customer Service | Phone | N420 | B | 7C:4E:56:31:A2:C6 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1009 | CSR 8 | GI-HQ | Customer Service | Phone | N420 | B | 7C:4E:56:1A:8C:79 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1010 | CSR 9 | GI-HQ | Customer Service | Phone | N420 | C | 7C:4E:56:2C:82:E8 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1011 | K Hanson | GI-HQ | Customer Service | Phone | N450 | B | 7C:4E:56:31:0B:20 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1012 | L Rivera | GI-HQ | Customer Service | Phone | N420 | C | 7C:4E:56:1A:74:78 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1013 | Drive-up Window | GI-HQ | Customer Service | Phone | N410 | A | 7C:4E:56:31:C6:AD | Registered | 5.10.2 | 5.12.4 | 1 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1014 | Billing 1 | GI-HQ | Billing | Phone | N420 | B | 7C:4E:56:31:2D:A6 | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-04 | 19:10 |
| 1015 | Billing 2 | GI-HQ | Billing | Phone | N420 | C | 7C:4E:56:31:45:C2 | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-04 | 19:10 |
| 1016 | Billing 3 | GI-HQ | Billing | Phone | N420 | B | 7C:4E:56:23:02:F2 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1017 | Billing 4 | GI-HQ | Billing | Phone | N420 | C | 7C:4E:56:23:05:6D | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1018 | Billing 5 | GI-HQ | Billing | Phone | N420 | B | 7C:4E:56:1A:06:AF | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-04 | 19:10 |
| 1019 | Accounting 1 | GI-HQ | Accounting | Phone | N420 | B | 7C:4E:56:1B:24:81 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1020 | Accounting 2 | GI-HQ | Accounting | Phone | N420 | B | 7C:4E:56:1B:C2:2D | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1021 | Accounting 3 | GI-HQ | Accounting | Phone | N420 | B | 7C:4E:56:23:E2:0C | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1022 | Accounting 4 | GI-HQ | Accounting | Phone | N420 | B | 7C:4E:56:2C:6C:BD | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-05 | 19:35 |
| 1023 | Accounting 5 | GI-HQ | Accounting | Phone | N420 | B | 7C:4E:56:23:8E:61 | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-05 | 19:35 |
| 1024 | Engineering 1 | GI-HQ | Engineering 2nd Fl | Phone | N420 | C | 7C:4E:56:1A:60:2B | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-05 | 19:35 |
| 1025 | Engineering 2 | GI-HQ | Engineering 2nd Fl | Phone | N420 | B | 7C:4E:56:31:F7:0B | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1026 | Engineering 3 | GI-HQ | Engineering 2nd Fl | Phone | N420 | C | 7C:4E:56:1A:4D:AB | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1027 | Engineering 4 | GI-HQ | Engineering 2nd Fl | Phone | N420 | B | 7C:4E:56:23:8D:C2 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1028 | Engineering 5 | GI-HQ | Engineering 2nd Fl | Phone | N420 | C | 7C:4E:56:31:2F:0A | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-05 | 19:35 |
| 1029 | Engineering 6 | GI-HQ | Engineering 2nd Fl | Phone | N420 | B | 7C:4E:56:31:E6:C5 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1030 | Engineering 7 | GI-HQ | Engineering 2nd Fl | Phone | N420 | C | 7C:4E:56:31:76:6D | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1031 | Mapping/GIS | GI-HQ | Engineering 2nd Fl | Phone | N420 | B | 7C:4E:56:23:8F:87 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1032 | Staking Desk 1 | GI-HQ | Engineering 2nd Fl | Phone | N410 | B | 7C:4E:56:2C:3E:B8 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1033 | Staking Desk 2 | GI-HQ | Engineering 2nd Fl | Phone | N410 | A | 7C:4E:56:2C:D0:DA | Registered | 5.10.2 | 5.12.4 | 1 | n4-5.12.4.fw | 2026-08-19 | 0819-03 | 19:05 |
| 1034 | General Manager | GI-HQ | Admin | Phone | N450 | B | 7C:4E:56:2C:11:8E | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-05 | 19:35 |
| 1035 | Admin Asst | GI-HQ | Admin | Phone | N450 | C | 7C:4E:56:1A:37:00 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1036 | HR | GI-HQ | Admin | Phone | N420 | C | 7C:4E:56:31:D4:7E | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1037 | Board Room Wall | GI-HQ | Board Room | Phone | N410 | A | 7C:4E:56:1A:82:11 | Registered | 5.12.4 | 5.12.4 | 0 | None |   |   |   |
| 1038 | L Novak | GI-HQ | IT | Phone | N450 | C | 7C:4E:56:1B:E5:4A | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1039 | IT Bench | GI-HQ | IT | Phone | N410 | C | 7C:4E:56:1B:25:09 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1040 | Server Room Wall | GI-HQ | Server Room | Phone | N410 | B | 7C:4E:56:1B:4D:4B | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1041 | Telecom Rm Wall | GI-HQ | Telecom Room | Phone | N410 | A | 7C:4E:56:2C:05:A0 | Registered | 5.8.1 | 5.12.4 | 1 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1042 | Mail Room | GI-HQ | 1st Fl | Phone | N410 | B | 7C:4E:56:31:0E:56 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1043 | Break Room 1 | GI-HQ | 1st Fl | Phone | N410 | B | 7C:4E:56:1A:DB:B0 | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-24 | 0824-04 | 19:05 |
| 1044 | Break Room 2 | GI-HQ | 2nd Fl | Phone | N410 | C | 7C:4E:56:31:00:9B | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1045 | Copy Room | GI-HQ | 2nd Fl | Phone | N410 | B | 7C:4E:56:31:D5:0B | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1046 | Hall Phone E | GI-HQ | 1st Fl | Phone | N410 | A | 7C:4E:56:1B:97:D4 | Registered | 5.12.4 | 5.12.4 | 0 | None |   |   |   |
| 1047 | Hall Phone W | GI-HQ | 1st Fl | Phone | N410 | B | 7C:4E:56:2C:E3:3D | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1048 | Interview Rm | GI-HQ | 1st Fl | Phone | N410 | C | 7C:4E:56:1B:8B:E6 | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1049 | Safety Office | GI-HQ | 1st Fl | Phone | N420 | C | 7C:4E:56:23:58:62 | Registered | 5.10.2 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1050 | O Khoury | GI-HQ | Safety | Phone | N420 | B | 7C:4E:56:1A:9E:BE | Registered | 5.12.4 | 6.2.3 | 1 | n4-6.2.3.fw | 2026-08-25 | 0825-05 | 19:35 |
| 1051 | Energy Services 1 | GI-HQ | 1st Fl | Phone | N410 | C | 7C:4E:56:31:CE:4D | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1052 | Energy Services 2 | GI-HQ | 1st Fl | Phone | N410 | C | 7C:4E:56:1B:26:BD | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |
| 1053 | Energy Services 3 | GI-HQ | 1st Fl | Phone | N410 | B | 7C:4E:56:23:E8:AE | Registered | 5.8.1 | 6.2.3 | 2 | n4-5.12.4.fw | 2026-08-19 | 0819-04 | 19:25 |

… (108 more rows and more columns in the original file)

**Sheet: Batches**

| Batches in running order. One list or gateway at a time; one site per list; 25 devices at most. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Save each list as &lt;batch&gt;.csv: filter Devices on the batch, one MAC and one file per line. Before the window type at NX-A&gt;. After it NX-B is active, so type at NX-B&gt;. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Night | Start | End | Min | Site | What | Devices | 5.12.4 | 6.2.3 | N60C | A4 | MB | Mbps | Extra min | Command |
| 0817-01 | 2026-08-17 | 18:00 | 18:09 | 9 | GI-OPS | Shelf spares on Comm Shop bench (pilot) | 4 | 3 | 0 | 0 | 1 | 166 | 100 | 0 | NX-A&gt; endpoint load --list 0817-01.csv --at "2026-08-17 18:00" |
| 0817-02 | 2026-08-17 | 18:15 | 18:30 | 15 | CC | Gateway BG-20 | 1 |   |   |   |   |   |   |   | NX-A&gt; gateway load CC bg-4.6.2.bin |
| 0817-03 | 2026-08-17 | 18:35 | 18:50 | 15 | DON | Gateway BG-20 | 1 |   |   |   |   |   |   |   | NX-A&gt; gateway load DON bg-4.6.2.bin |
| 0817-04 | 2026-08-17 | 18:55 | 19:10 | 15 | RAV | Gateway BG-20 | 1 |   |   |   |   |   |   |   | NX-A&gt; gateway load RAV bg-4.6.2.bin |
| 0817-05 | 2026-08-17 | 19:15 | 19:27 | 12 | DON | Phones below minimum | 6 | 6 | 0 | 0 | 0 | 288 | 10 | 0 | NX-A&gt; endpoint load --list 0817-05.csv --at "2026-08-17 19:15" |
| 0817-06 | 2026-08-17 | 19:35 | 19:52 | 17 | RAV | Phones and ATA below minimum | 6 | 5 | 0 | 0 | 1 | 262 | 4 | 0 | NX-A&gt; endpoint load --list 0817-06.csv --at "2026-08-17 19:35" |
| 0817-07 | 2026-08-17 | 20:15 | 20:30 | 15 | LC | Gateway BG-20, first load (4.4.2) | 1 |   |   |   |   |   |   |   | NX-A&gt; gateway load LC bg-4.4.2.bin |
| 0817-08 | 2026-08-17 | 20:30 | 20:45 | 15 | LC | Gateway BG-20, second load (4.6.2) | 1 |   |   |   |   |   |   |   | NX-A&gt; gateway load LC bg-4.6.2.bin |
| 0817-09 | 2026-08-17 | 20:50 | 21:14 | 24 | LC | Phones and ATA below minimum | 8 | 7 | 0 | 0 | 1 | 358 | 3 | 0 | NX-A&gt; endpoint load --list 0817-09.csv --at "2026-08-17 20:50" |
| 0818-01 | 2026-08-18 | 18:00 | 18:10 | 10 | GI-OPS | Phones below minimum: line, crew, warehouse, shops | 18 | 18 | 0 | 0 | 0 | 864 | 100 | 0 | NX-A&gt; endpoint load --list 0818-01.csv --at "2026-08-18 18:00" |
| 0818-02 | 2026-08-18 | 18:20 | 18:29 | 9 | CC | ATA CC-1 (fire panel dialer, fax) | 1 | 0 | 0 | 0 | 1 | 22 | 10 | 0 | NX-A&gt; endpoint load --list 0818-02.csv --at "2026-08-18 18:20" |
| 0818-03 | 2026-08-18 | 18:40 | 18:54 | 14 | CC | Phones below minimum, community room conference phone | 9 | 8 | 0 | 1 | 0 | 439 | 10 | 0 | NX-A&gt; endpoint load --list 0818-03.csv --at "2026-08-18 18:40" |
| 0818-04 | 2026-08-18 | 19:00 | 19:09 | 9 | GI-OPS | ATA OPS-1 (fire panel dialer, SCADA dial backup) | 1 | 0 | 0 | 0 | 1 | 22 | 100 | 0 | NX-A&gt; endpoint load --list 0818-04.csv --at "2026-08-18 19:00" |
| 0818-05 | 2026-08-18 | 19:20 | 19:29 | 9 | GI-OPS | ATA OPS-2 (gate phones) | 1 | 0 | 0 | 0 | 1 | 22 | 100 | 0 | NX-A&gt; endpoint load --list 0818-05.csv --at "2026-08-18 19:20" |
| 0818-06 | 2026-08-18 | 19:40 | 19:49 | 9 | GI-OPS | Control Center console Pos 1 | 1 | 1 | 0 | 0 | 0 | 48 | 100 | 0 | NX-A&gt; endpoint load --list 0818-06.csv --at "2026-08-18 19:40" |
| 0818-07 | 2026-08-18 | 19:55 | 20:04 | 9 | GI-OPS | Control Center console Pos 2 | 1 | 1 | 0 | 0 | 0 | 48 | 100 | 0 | NX-A&gt; endpoint load --list 0818-07.csv --at "2026-08-18 19:55" |
| 0818-08 | 2026-08-18 | 20:10 | 20:19 | 9 | GI-OPS | Control Center console Pos 3 | 1 | 1 | 0 | 0 | 0 | 48 | 100 | 0 | NX-A&gt; endpoint load --list 0818-08.csv --at "2026-08-18 20:10" |
| 0818-09 | 2026-08-18 | 20:25 | 20:34 | 9 | GI-OPS | Control Center console Pos 4 | 1 | 1 | 0 | 0 | 0 | 48 | 100 | 0 | NX-A&gt; endpoint load --list 0818-09.csv --at "2026-08-18 20:25" |
| 0818-10 | 2026-08-18 | 20:45 | 20:54 | 9 | GI-OPS | Phones below minimum: Control Center wall, offices, storm and training rooms | 9 | 8 | 0 | 1 | 0 | 439 | 100 | 0 | NX-A&gt; endpoint load --list 0818-10.csv --at "2026-08-18 20:45" |
| 0818-11 | 2026-08-18 | 21:05 | 21:14 | 9 | GI-OPS | Load Mgmt Desk | 1 | 1 | 0 | 0 | 0 | 48 | 100 | 0 | NX-A&gt; endpoint load --list 0818-11.csv --at "2026-08-18 21:05" |
| 0819-01 | 2026-08-19 | 18:00 | 18:15 | 15 | STP | Phones and ATA below minimum | 7 | 6 | 0 | 0 | 1 | 310 | 6 | 0 | NX-A&gt; endpoint load --list 0819-01.csv --at "2026-08-19 18:00" |
| 0819-02 | 2026-08-19 | 18:20 | 18:29 | 9 | GI-OPS | The four unregistered phones, on Comm Shop bench | 4 | 4 | 0 | 0 | 0 | 192 | 100 | 0 | NX-A&gt; endpoint load --list 0819-02.csv --at "2026-08-19 18:20" |
| 0819-03 | 2026-08-19 | 19:05 | 19:15 | 10 | GI-HQ | Phones below minimum: Customer Service, Billing, Accounting, Engineering | 25 | 25 | 0 | 0 | 0 | 1200 | 100 | 0 | NX-A&gt; endpoint load --list 0819-03.csv --at "2026-08-19 19:05" |
| 0819-04 | 2026-08-19 | 19:25 | 19:35 | 10 | GI-HQ | Phones below minimum: Admin, IT, 1st floor, basement, 2nd floor, conference | 20 | 18 | 0 | 2 | 0 | 974 | 100 | 0 | NX-A&gt; endpoint load --list 0819-04.csv --at "2026-08-19 19:25" |
| 0819-05 | 2026-08-19 | 19:45 | 19:54 | 9 | GI-HQ | ATA HQ-1 (elevator phone, fax) | 1 | 0 | 0 | 0 | 1 | 22 | 100 | 0 | NX-A&gt; endpoint load --list 0819-05.csv --at "2026-08-19 19:45" |
| 0822-BG | 2026-08-22 | 22:25 | 22:40 | 15 | GI-HQ | Gateway BG-60 (all outside trunks) | 1 |   |   |   |   |   |   |   | NX-A&gt; gateway load GI-HQ bg-4.6.2.bin |
| 0824-01 | 2026-08-24 | 18:00 | 18:09 | 9 | GI-OPS | Shelf spares and bench phones (6.x pilot) | 7 | 0 | 7 | 0 | 0 | 434 | 100 | 0 | NX-B&gt; endpoint load --list 0824-01.csv --at "2026-08-24 18:00" |
| 0824-02 | 2026-08-24 | 18:20 | 18:33 | 13 | GI-OPS | Comm Shop, Operations, line, crew, Control Center wall | 11 | 0 | 11 | 0 | 0 | 682 | 100 | 4 | NX-B&gt; endpoint load --list 0824-02.csv --at "2026-08-24 18:20" |
| 0824-03 | 2026-08-24 | 18:45 | 18:55 | 10 | GI-OPS | Warehouse, meter shop, substation, fleet, storm and training rooms | 15 | 0 | 15 | 0 | 0 | 930 | 100 | 0 | NX-B&gt; endpoint load --list 0824-03.csv --at "2026-08-24 18:45" |
| 0824-04 | 2026-08-24 | 19:05 | 19:15 | 10 | GI-HQ | 1st and 2nd floor common areas, Energy Services, records, server room, conference 201 | 16 | 0 | 15 | 1 | 0 | 985 | 100 | 0 | NX-B&gt; endpoint load --list 0824-04.csv --at "2026-08-24 19:05" |
| 0825-01 | 2026-08-25 | 18:00 | 18:17 | 17 | CC | All CC phones that take 6.x | 10 | 0 | 10 | 0 | 0 | 620 | 10 | 0 | NX-B&gt; endpoint load --list 0825-01.csv --at "2026-08-25 18:00" |
| 0825-02 | 2026-08-25 | 18:25 | 18:39 | 14 | DON | All DON phones that take 6.x, conference phone | 7 | 0 | 6 | 1 | 0 | 427 | 10 | 0 | NX-B&gt; endpoint load --list 0825-02.csv --at "2026-08-25 18:25" |
| 0825-03 | 2026-08-25 | 18:45 | 19:02 | 17 | STP | All STP phones that take 6.x | 6 | 0 | 6 | 0 | 0 | 372 | 6 | 0 | NX-B&gt; endpoint load --list 0825-03.csv --at "2026-08-25 18:45" |
| 0825-04 | 2026-08-25 | 19:10 | 19:24 | 14 | GI-HQ | Reception, Customer Service, Billing | 17 | 0 | 17 | 0 | 0 | 1054 | 100 | 4 | NX-B&gt; endpoint load --list 0825-04.csv --at "2026-08-25 19:10" |
| 0825-05 | 2026-08-25 | 19:35 | 19:49 | 14 | GI-HQ | Accounting, Engineering, Admin, IT, Safety | 20 | 0 | 20 | 0 | 0 | 1240 | 100 | 4 | NX-B&gt; endpoint load --list 0825-05.csv --at "2026-08-25 19:35" |
| 0826-01 | 2026-08-26 | 18:00 | 18:23 | 23 | RAV | All RAV phones that take 6.x | 7 | 0 | 7 | 0 | 0 | 434 | 4 | 0 | NX-B&gt; endpoint load --list 0826-01.csv --at "2026-08-26 18:00" |
| 0826-02 | 2026-08-26 | 18:45 | 18:58 | 13 | GI-OPS | Control Center console Pos 1 | 1 | 0 | 1 | 0 | 0 | 62 | 100 | 4 | NX-B&gt; endpoint load --list 0826-02.csv --at "2026-08-26 18:45" |
| 0826-03 | 2026-08-26 | 19:05 | 19:18 | 13 | GI-OPS | Control Center console Pos 2 | 1 | 0 | 1 | 0 | 0 | 62 | 100 | 4 | NX-B&gt; endpoint load --list 0826-03.csv --at "2026-08-26 19:05" |
| 0826-04 | 2026-08-26 | 19:25 | 19:38 | 13 | GI-OPS | Control Center console Pos 3 | 1 | 0 | 1 | 0 | 0 | 62 | 100 | 4 | NX-B&gt; endpoint load --list 0826-04.csv --at "2026-08-26 19:25" |
| 0826-05 | 2026-08-26 | 19:45 | 19:58 | 13 | GI-OPS | Control Center console Pos 4 | 1 | 0 | 1 | 0 | 0 | 62 | 100 | 4 | NX-B&gt; endpoint load --list 0826-05.csv --at "2026-08-26 19:45" |
| 0826-06 | 2026-08-26 | 20:15 | 20:43 | 28 | LC | All LC phones that take 6.x | 7 | 0 | 7 | 0 | 0 | 434 | 3 | 0 | NX-B&gt; endpoint load --list 0826-06.csv --at "2026-08-26 20:15" |
| 0826-07 | 2026-08-26 | 20:50 | 20:59 | 9 | GI-OPS | Load Mgmt Desk | 1 | 0 | 1 | 0 | 0 | 62 | 100 | 0 | NX-B&gt; endpoint load --list 0826-07.csv --at "2026-08-26 20:50" |

… (more columns in the original file)

**Sheet: Rules**

| Load rules, file sizes and link allowances |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue cells are inputs; times on the Batches sheet recalculate from them. |   |   |   |   |   |
| File | Size (MB) | Site | Firmware allowance (Mbps) |   |   |
| n4-5.12.4.fw | 48 | GI-HQ | 100 |   |   |
| n4-6.2.3.fw | 62 | GI-OPS | 100 |   |   |
| n60c-3.4.1.fw | 55 | CC | 10 |   |   |
| a4-2.8.0.fw | 22 | DON | 10 |   |   |
| bg-4.4.2.bin | 71 | STP | 6 |   |   |
| bg-4.6.2.bin | 84 | RAV | 4 |   |   |
|   |   | LC | 3 |   |   |
| Time allowance | Minutes |   |   |   |   |
| Flash, restart, register (per list) | 8 |   |   |   |   |
| Gateway, each load | 15 |   |   |   |   |
| N450 second restart after 6.2.3 | 4 |   |   |   |   |
| List minutes = (total MB x 8) / (Mbps x 60) + 8, rounded up (Upgrade Guide 5.11) |   |   |   |   |   |
| Equipment | Minimum for 8.2.1 | Goes to | Runs with 7.4.2? | Loads, in order | When |
| BG-20, BG-60 | 4.6.0 | 4.6.2 | Yes | From 4.4.0 or later: bg-4.6.2.bin. Below 4.4.0: bg-4.4.2.bin, then bg-4.6.2.bin | Before cutover. BG-20s weeknight, BG-60 in the Saturday window |
| N410 rev B and later, N420, N450 | 5.12.0 | 6.2.3 | 5.12.4 yes, 6.x no | Below 5.12.0: n4-5.12.4.fw, then n4-6.2.3.fw. On 5.12.4: n4-6.2.3.fw | 5.12.4 before cutover. 6.2.3 only after 8.2.1 is accepted |
| N410 rev A | 5.12.0 | 5.12.4 | Yes | n4-5.12.4.fw only. 64 MB flash cannot hold 6.x | Before cutover |
| N60C | 3.2.0 | 3.4.1 | Yes | n60c-3.4.1.fw | Units on 3.0.5 before cutover. The two on 3.2.2 after |
| A4 | 2.6.0 | 2.8.0 | Yes | a4-2.8.0.fw | Before cutover |
| Source: Release Notes 8.2.1 section 4, Upgrade Guide Ch. 5 sections 5.10 to 5.12, site sheet rev 8/7/2026. |   |   |   |   |   |

## MOP-2026-014\_NX\_Upgrade\_8.2.1.docx

[Open the file](output/MOP-2026-014_NX_Upgrade_8.2.1.docx) · Word document, 55 KB

| **MOP no.**       | MOP-2026-014                                          | **Date prepared**      | 8/11/2026               |
|-------------------|-------------------------------------------------------|------------------------|-------------------------|
| **Title**         | NX-400 upgrade, 7.4.2 to 8.2.1, with Schedule Routing | **Prepared by**        |                         |
| **System / site** | NX-A (GI-HQ), NX-B (GI-OPS), BG-60 (GI-HQ)            | **Change review date** | 8/13/2026               |
| **Window start**  | Sat 8/22/2026 22:00 CDT                               | **Window end**         | Sun 8/23/2026 04:00 CDT |

#### 1. Purpose and scope

*What is being changed, from what to what, and why.*

Both NX-400 servers go from 7.4.2 to 8.2.1 by way of 7.4.6. The HQ trunk gateway (BG-60) goes from 4.5.1 to 4.6.2. The Schedule Routing module is added, Customer Service's schedule for nine numbers is loaded, and Night Service is turned off.

Why: after hours and on holidays, the outage line 308-555-0111 must ring the Control Center directly instead of the after-hours menu. Schedule Routing does that and it needs 8.2. Release 7.4 also leaves maintenance on 12/31/2026.

Branch gateways, phones and ATAs are done on weeknights before and after the window. Those are in MOP-2026-014_Firmware_Rollout.xlsx. Anything still below its minimum at switchover will not register.

**Times that matter:** switchover 00:45. Accept or back out at 01:30. Do not start loading NX-A after 01:40. Last back-out start is 03:25 if NX-A has not been touched, 02:38 once it has. Planned finish on the servers 02:30, all work 03:35.

#### 2. Service impact

*What goes down, where, for how long, and what covers it.*

| **Service**                                           | **Sites**  | **Expected outage**                       | **When**                        | **Cover**                                                                                                 |
|-------------------------------------------------------|------------|-------------------------------------------|---------------------------------|-----------------------------------------------------------------------------------------------------------|
| All outside calls, in and out, including 911          | All        | About 5 min                               | About 22:35, BG-60 restart      | Outage line forwarded by the carrier to the Control Center copper line 308-555-0177. Cell phones for 911. |
| Every phone, ATA and console. Calls in progress drop. | All        | Up to 10 min. Phones come back in groups. | 00:45 to 00:55, switchover      | Same forward, still on. Control Center works from 0177 and radio. Cell phones for 911.                    |
| Control Center consoles, all four at once             | GI-OPS     | Inside the 10 min above                   | 00:45 to 00:55                  | Copper line 0177. Not a shift-change time. R Guerrero to confirm he accepts this.                         |
| Fire panel dialers, OPS and CC                        | GI-OPS, CC | Both outages above                        | On test from 21:55 until tested | Accounts 40-2217 and 40-2231 on test with Alarm Central. O Khoury decides on fire watch.                  |
| Elevator phone                                        | GI-HQ      | Both outages above                        | Sign up 21:55 to about 01:30    | Out of service sign on the elevator.                                                                      |
| SCADA dial backup, gate phones                        | GI-OPS     | Both outages above                        | As above                        | SCADA primary is fiber. Main gate stays on badge reader.                                                  |
| Standby server                                        | All        | 3 h 36 min with one server                | 22:45 to 02:21                  | None. The outage line stays forwarded until 02:00.                                                        |
| Adds, moves, changes                                  | All        | Locked                                    | 22:00 to 02:22                  | Changes, voicemail and call records after the 22:05 backup are lost if we restore from it.                |

#### 3. People

*Who is where, and how to reach them during the window.*

[TABLE]

**If the HQ tech is out sick,** Billy Hudson takes every HQ line below and K Payne names someone for the OPS lines. The 8/10 capture shows both nodes reached from one workstation, so Billy can type the NX-B commands too. The OPS person is still needed for the consoles, gate phones and fire panels.

**Phone numbers.** These are the site sheet numbers. Only 0177 is sure to work while the NX is down. Write cell numbers beside the others before Saturday.

#### 4. Software and files

*Exact file names. Checksum for each.*

[TABLE]

Files are on stage01 in /srv/norvane, except schedule_routes.csv, which still has to be put there. "Match 8/10" means the stage01 checksum in the 8/10 capture matches release notes section 7.

#### 5. Work before the window

*Anything that must be finished before window start, with date done.*

[TABLE]

#### 6. Go / no-go at window start

*Conditions that must be true to begin.*

> ☐ Roger Jordan did not scrub by 21:00. Shift operator says no storm and gives the OK.
>
> ☐ show license: software support ACTIVE.
>
> ☐ show pair: IN-SYNC. show db: 0 errors.
>
> ☐ show disk: at least 8 GB free on /var on both nodes.
>
> ☐ show clock on both nodes: ntp synced.
>
> ☐ show gateways: all five BG-20s UP on 4.6.2. BG-60 UP on 4.5.1.
>
> ☐ show endpoints summary: A4 2.8.0 (10), N410 5.12.4 (62), N420 5.12.4 (61), N450 5.12.4 (11), N60C 3.4.1 (5) and 3.2.2 (2). 151 in all, based on 8/10, plus any bench phones still plugged in. Anything below minimum is on the list in section 5 and is not a console, an ATA or the only phone at a site.
>
> ☐ Server files, license and schedule file verified on stage01. nx400-7.4.2-full.npk is one of them.
>
> ☐ Middle Platte has taken the forward order. Norvane case is open.
>
> ☐ Both techs in place and in touch by cell or radio.

Any box not checked: do not start. HQ tech calls K Payne, and cancels the forward if the window is off.

#### 7. Procedure

*One action per line. Commands exactly as typed. Mark decision points and the last time to back out.*

Every command is one line even where it wraps here. Type only what follows the prompt. Steps with an overlapping start time run side by side.

[TABLE]

#### 8. Tests

*Each test with the expected result. Write in what you got.*

[TABLE]

#### 9. Back-out

*When to back out, who decides, how long it takes, and the steps.*

**Who decides.** Before midnight, call K Payne first. After midnight the HQ tech makes the call, backs out, then calls him.

**Back out if,** after switchover, any of these cannot be fixed in 15 minutes: the trunk will not stay up, a 911 or 933 test fails, 6200 does not ring the consoles, or a whole site does not register. Any of those after NX-A is loaded means C.

**Wrong routing alone is not a reason to back out.** Keep the carrier forward on, fix the schedule, or turn Night Service back on. Its table is kept, and after-hours calls go to the menu as they do today.

**Nothing at the branches has to be undone.** 4.6.2, 5.12.4, 3.4.1 and 2.8.0 all run with 7.4.2. Do not load any 6.2.3 until a later upgrade is accepted.

[TABLE]

#### 10. Notifications

*Before, during, after.*

[TABLE]

#### 11. After the window

*Follow-up work, records to update, open items.*

**Follow-up**

> • Mon 8/24: check calls M1 to M6. K Payne signs off 8.2.1 before 18:00. No 6.2.3 goes on a phone before that, because a phone on 6.x will not go back to a 7.4 server.
>
> • Mon 8/24 to Wed 8/26: second half of the rollout, with Thu 8/27 spare. Commands are typed at NX-B\>.
>
> • Take a full backup of both nodes on 8.2.1. Keep the 7.4.2 image and Saturday's backups until the rollout is finished.
>
> • Close the Norvane case.

**Records**

> • Phone inventory: firmware, and the four unregistered phones. Site sheet: NX-B active, releases, after-hours routing. File the session log and this MOP with the actuals filled in.

**To settle at change review**

> • Backups are assumed to go in /srv/norvane on stage01. If L Novak wants them elsewhere, change steps 3 and 4 and C4.
>
> • There is no way back for BG-60 on file. Norvane to say what it is (section 5, item 1).
>
> • R Guerrero accepts all four consoles down together at 00:45. The site rule is one at a time, and switchover cannot do that.
>
> • O Khoury decides on fire watch while the two panels are on test.
>
> • Who covers OPS if Billy has to run the window from HQ.
>
> • Minutes come from guide 5.12. My own estimates: 5 for settings, 10 for route tests, 35 for live tests, 5 to split a rejoined pair, 40 to drive to CC.

**Open items, not for this window**

> • 17 N410 rev A phones stay on 5.12.4. Norvane supports them through 3/31/2027. They need replacing by then.
>
> • The holiday list ends 1/1/2027. K Hanson to send the rest of 2027 before the next holiday.
>
> • RAV Crew Room 2 jack needs repair before ext 3405 goes back.

#### 12. Sign-off

|                           | **Name**         | **Signature** | **Date** |
|---------------------------|------------------|---------------|----------|
| Prepared by               |                  |               |          |
| Communications Supervisor | Kenneth Payne    |               |          |
| System Operations         | Russell Guerrero |               |          |
| Work completed            |                  |               |          |
