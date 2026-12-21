# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-07\_DNC\_Transfer\_Sheet\_0420.xlsx

[Open the file](output/F-07_DNC_Transfer_Sheet_0420.xlsx) · Excel workbook, 15 KB

**Sheet: M1**

| DNC TRANSFER SHEET |   |   |   |   |   |   |   |   |   |   | Form F-07  Rev C |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machine | M1  Haas VF-4SS / NGC |   |   |   | Link | Net Share |   |   |   |   |   |   |   |   |
| Week of | 2026-04-20 |   |   |   | Staged by / date |   | K. Jimenez  04/17/2026 |   |   |   |   |   |   |   |
| Seq | Job | Part-Op | Rev | Prog No. | Main / Sub | Master file | Staged file | Size (bytes) | Action | Delete first | Notes | Sent (time) | By | Verified |
| 1 | 26-0402 | - | - | O7010 | Sub | RELEASED\\M1\\SUBS\\O07010.NC | O07010.nc | 93 | NEW | N | Called by O2451. Staging: % added top and bottom. |   |   |   |
| 2 | 26-0402 | 1345-10 | B | O2451 | Main | RELEASED\\M1\\1345-10\_RB.NC | O02451.nc | 2451 | REPLACE | N | Control has Rev C now. Job is Rev B per PO 77815, old bolt pattern. Check first line reads RB. |   |   |   |
| 3 | 26-0402, 26-0407,<br>26-0420 | - | - | O7012 | Sub | RELEASED\\M1\\SUBS\\O07012.NC | O07012.nc | 260 | REPLACE | N | Called by O2452, O2422, O2222. |   |   |   |
| 4 | 26-0402 | 1345-20 | B | O2452 | Main | RELEASED\\M1\\1345-20\_RB.NC | O02452.nc | 1450 | REPLACE | N | Control has Rev C now. Check first line reads RB. |   |   |   |
| 5 | 26-0407 | 1042-10 | D | O2421 | Main | RELEASED\\M1\\1042-10\_RD.NC | O02421.nc | 16401 | REPLACE | N | Control has Rev C now. |   |   |   |
| 6 | 26-0407 | 1042-20 | D | O2422 | Main | RELEASED\\M1\\1042-20\_RD.NC | O02422.nc | 1621 | REPLACE | N | Control has Rev C now. |   |   |   |
| 7 | 26-0420 | 1722-10 | A | O2221 | Main | RELEASED\\M1\\1722-10\_RA.NC | O02221.nc | 2498 | NEW | N | PROVE. |   |   |   |
| 8 | 26-0420 | 1722-20 | A | O2222 | Main | RELEASED\\M1\\1722-20\_RA.NC | O02222.nc | 1414 | NEW | N | PROVE. |   |   |   |
| 9 | 26-0427 | 1118-10 | C | O2181 | Main | RELEASED\\M1\\1118-10\_RC.NC | O02181.nc | 2229 | REPLACE | N | Staging: % added top and bottom, 8 blank lines removed, lower case to capitals. |   |   |   |

**Sheet: M2**

| DNC TRANSFER SHEET |   |   |   |   |   |   |   |   |   |   | Form F-07  Rev C |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machine | M2  Doosan Mynx 400 / Fanuc 0i-MC |   |   |   | Link | RS-232 |   |   |   |   |   |   |   |   |
| Week of | 2026-04-20 |   |   |   | Staged by / date |   | K. Jimenez  04/17/2026 |   |   |   |   |   |   |   |
| Seq | Job | Part-Op | Rev | Prog No. | Main / Sub | Master file | Staged file | Size (bytes) | Action | Delete first | Notes | Sent (time) | By | Verified |
| 1 | 26-0391 | 1310-10 | C | O3101 | Main | none | none | - | LEAVE | N | RUNNING, 14 of 40 done Thu. Do not send, do not clear. |   |   |   |
| 2 | 26-0410 | - | - | O7116 | Sub | RELEASED\\M2\\SUBS\\O7116.NC | O7116.NC | 109 | REPLACE | N | Called by O7115. |   |   |   |
| 3 | 26-0410 | - | - | O7115 | Sub | RELEASED\\M2\\SUBS\\O7115.NC | O7115.NC | 285 | NEW | N | Called by O3121. |   |   |   |
| 4 | 26-0410 | 1512-10 | B | O3121 | Main | RELEASED\\M2\\1512-10\_RB.NC | O3121.NC | 3288 | REPLACE | N | Control has Rev A now. |   |   |   |
| 5 | 26-0414, 26-0421 | - | - | O7110 | Sub | RELEASED\\M2\\SUBS\\O7110.NC | O7110.NC | 259 | REPLACE | N | Called by O3151, O3382. |   |   |   |
| 6 | 26-0414 | 1715-10 | B | O3151 | Main | RELEASED\\M2\\1715-10\_RB.NC | O3151.NC | 27703 | NEW | N | M2 post. The M1 program for this part is O2151. |   |   |   |
| 7 | 26-0421 | 1338-10 | A | O3381 | Main | RELEASED\\M2\\1338-10\_RA.NC | O3381.NC | 6235 | NEW | N |   |   |   |   |
| 8 | 26-0421 | 1338-20 | A | O3382 | Main | RELEASED\\M2\\1338-20\_RA.NC | O3382.NC | 3734 | NEW | N |   |   |   |   |
| 9 | 26-0426 | 1620-10 | C | O3201 | Main | RELEASED\\M2\\1620-10\_RC.NC | DRIP\\O3201.NC | 410022 | DRIP | N | Run from server in RMT. Do not load, it is bigger than the whole memory. |   |   |   |
| CONTROL MEMORY (characters) |   |   |   |   |   | DELETE AT CONTROL TO MAKE ROOM |   |   |   |   |   |   |   |   |
| Free now |   |   |   | 30747 |   | Program / comment | Prog No. | Size (char) | Last recv |   |   |   |   |   |
| Given back by programs being replaced |   |   |   | 3427 |   | 1741-10 RA SENSOR MOUNT | O3411 | 2317 | 2023-08-15 |   |   |   |   |   |
| Given back by deletes below |   |   |   | 46073 |   | 1519-10 RA CHAIN GUIDE SGL ROW 24 IN | O3191 | 3056 | 2024-04-09 |   |   |   |   |   |
| Going in this week |   |   |   | 41613 |   | 1331-10 RA RAIL SADDLE | O3311 | 4702 | 2024-07-30 |   |   |   |   |   |
| Free after send |   |   |   | 38634 |   | 1316-10 RA HOOK SLIDE BLOCK | O3161 | 35998 | 2024-10-22 |   |   |   |   |   |
| Reserve required |   |   |   | 15000 |   |   |   |   |   |   |   |   |   |   |
| NOT IN REGISTER, NO MASTER. DO NOT DELETE. Read up to the server and get it registered: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O3999  (SOFT JAW BORE JM)   742 characters   last received 05/17/2023 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: L1**

| DNC TRANSFER SHEET |   |   |   |   |   |   |   |   |   |   | Form F-07  Rev C |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machine | L1  Daewoo Puma 200 / Fanuc 0-TC |   |   |   | Link | RS-232 |   |   |   |   |   |   |   |   |
| Week of | 2026-04-20 |   |   |   | Staged by / date |   | K. Jimenez  04/17/2026 |   |   |   |   |   |   |   |
| Seq | Job | Part-Op | Rev | Prog No. | Main / Sub | Master file | Staged file | Size (bytes) | Action | Delete first | Notes | Sent (time) | By | Verified |
| 1 | 26-0388 | 1402-20 | D | O4022 | Main | none | none | - | LEAVE | N | RUNNING, 64 of 120 done Thu. Do not send, do not clear. |   |   |   |
| 2 | 26-0405, 26-0429 | 1415-10 | B | O4151 | Main | RELEASED\\L1\\1415-10\_RB.NC | O4151.NC | 1413 | REPLACE | Y | Send once, runs again Fri for 26-0429. Staging: % added top and bottom. |   |   |   |
| 3 | 26-0405, 26-0429 | 1415-20 | B | O4152 | Main | RELEASED\\L1\\1415-20\_RB.NC | O4152.NC | 979 | REPLACE | Y | Send once, runs again Fri for 26-0429. Staging: % added top and bottom. |   |   |   |
| 4 | 26-0411 | - | - | O7220 | Sub | RELEASED\\L1\\SUBS\\O7220.NC | O7220.NC | 102 | REPLACE | Y | Called by O4501. |   |   |   |
| 5 | 26-0411 | 1450-10 | C | O4501 | Main | RELEASED\\L1\\1450-10\_RC.NC | O4501.NC | 1479 | REPLACE | Y | Control has Rev B now. |   |   |   |
| 6 | 26-0416 | - | - | O7225 | Sub | RELEASED\\L1\\SUBS\\O7225.NC | O7225.NC | 166 | NEW | N | Called by O4331. Staging: % added top and bottom. |   |   |   |
| 7 | 26-0416 | 1433-10 | C | O4331 | Main | RELEASED\\L1\\1433-10\_RC.NC | O4331.NC | 2001 | NEW | N |   |   |   |   |
| 8 | 26-0416 | 1433-20 | C | O4332 | Main | RELEASED\\L1\\1433-20\_RC.NC | O4332.NC | 990 | NEW | N |   |   |   |   |
| 9 | 26-0423 | 1459-10 | B | O4591 | Main | RELEASED\\L1\\1459-10\_RB.NC | O4591.NC | 1550 | NEW | N | Staging: 7 blank lines removed, lower case to capitals. |   |   |   |
| 10 | 26-0423 | 1459-20 | B | O4592 | Main | RELEASED\\L1\\1459-20\_RB.NC | O4592.NC | 968 | NEW | N | Staging: 4 blank lines removed, lower case to capitals. |   |   |   |
| CONTROL MEMORY (characters) |   |   |   |   |   | DELETE AT CONTROL TO MAKE ROOM |   |   |   |   |   |   |   |   |
| Free now |   |   |   | 2010 |   | Program / comment | Prog No. | Size (char) | Last recv |   |   |   |   |   |
| Given back by programs being replaced |   |   |   | 3725 |   | 1421-10 RA PLAIN BUSHING 2.0 BORE | O4211 | 1262 | 2023-11-28 |   |   |   |   |   |
| Given back by deletes below |   |   |   | 7258 |   | 1446-10 RA SPACER SLEEVE | O4461 | 1247 | 2024-03-19 |   |   |   |   |   |
| Going in this week |   |   |   | 9648 |   | 1437-10 RA ROPE SHEAVE 6.0 | O4371 | 2551 | 2024-05-21 |   |   |   |   |   |
| Free after send |   |   |   | 3345 |   | 1437-20 RA ROPE SHEAVE 6.0 | O4372 | 904 | 2024-05-22 |   |   |   |   |   |
| Reserve required |   |   |   | 3000 |   | 1408-10 RB IDLER ROLLER 2.5 OD | O4081 | 1294 | 2024-09-11 |   |   |   |   |   |
| Lines marked Y in Delete first: delete that number too, just before you receive the new one, or the control gives alarm 073. They are counted above as replaced. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NOT IN REGISTER, NO MASTER. DO NOT DELETE. Read up to the server and get it registered: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O4777  (TEST THD YB)   518 characters   last received 02/08/2023 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: R1**

| DNC TRANSFER SHEET |   |   |   |   |   |   |   |   |   |   | Form F-07  Rev C |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machine | R1  Komo VR510 / Fanuc 18i-MB Data Server |   |   |   | Link | FTP |   |   |   |   |   |   |   |   |
| Week of | 2026-04-20 |   |   |   | Staged by / date |   | K. Jimenez  04/17/2026 |   |   |   |   |   |   |   |
| Seq | Job | Part-Op | Rev | Prog No. | Main / Sub | Master file | Staged file | Size (bytes) | Action | Delete first | Notes | Sent (time) | By | Verified |
| 1 | 26-0408 | - | - | O7310 | Sub | RELEASED\\R1\\SUBS\\O7310.NC | O7310 | 352 | REPLACE | N | Called by O5071. |   |   |   |
| 2 | 26-0408, 26-0413,<br>26-0417, 26-0418 | - | - | O7312 | Sub | RELEASED\\R1\\SUBS\\O7312.NC | O7312 | 259 | REPLACE | N | Called by O5071, O5331, O5061, O5081. |   |   |   |
| 3 | 26-0408 | 1207-10 | C | O5071 | Main | RELEASED\\R1\\1207-10\_RC.NC | O5071 | 3741 | REPLACE | N | Control has Rev B now. |   |   |   |
| 4 | 26-0413 | 1233-10 | B | O5331 | Main | RELEASED\\R1\\1233-10\_RB.NC | O5331 | 7620 | REPLACE | N | Staging: 9 inch marks (") to spaces. |   |   |   |
| 5 | 26-0417 | 1506-10 | A | O5061 | Main | RELEASED\\R1\\1506-10\_RA.NC | O5061 | 3616 | NEW | N | Staging: lower case to capitals, 7 inch marks (") to spaces. |   |   |   |
| 6 | 26-0418 | 1508-10 | A | O5081 | Main | RELEASED\\R1\\1508-10\_RA.NC | O5081 | 3737 | NEW | N | PROVE. |   |   |   |
| 7 | 26-0424 | 1525-10 | E | O5251 | Main | RELEASED\\R1\\1525-10\_RE.NC | O5251 | 29841 | REPLACE | N | Staging: % added top and bottom. |   |   |   |
| 8 | 26-0430 | 1547-10 | A | O5471 | Main | RELEASED\\R1\\1547-10\_RA.NC | O5471 | 17303 | NEW | N |   |   |   |   |

## SEND\_0420.zip

[Open the file](output/SEND_0420.zip) · ZIP archive, 132 KB

```
SEND/L1/O4151.NC  (1,413 bytes)
SEND/L1/O4152.NC  (979 bytes)
SEND/L1/O4331.NC  (2,001 bytes)
SEND/L1/O4332.NC  (990 bytes)
SEND/L1/O4501.NC  (1,479 bytes)
SEND/L1/O4591.NC  (1,550 bytes)
SEND/L1/O4592.NC  (968 bytes)
SEND/L1/O7220.NC  (102 bytes)
SEND/L1/O7225.NC  (166 bytes)
SEND/M1/O02181.nc  (2,229 bytes)
SEND/M1/O02221.nc  (2,498 bytes)
SEND/M1/O02222.nc  (1,414 bytes)
SEND/M1/O02421.nc  (16,401 bytes)
SEND/M1/O02422.nc  (1,621 bytes)
SEND/M1/O02451.nc  (2,451 bytes)
SEND/M1/O02452.nc  (1,450 bytes)
SEND/M1/O07010.nc  (93 bytes)
SEND/M1/O07012.nc  (260 bytes)
SEND/M2/O3121.NC  (3,288 bytes)
SEND/M2/O3151.NC  (27,703 bytes)
SEND/M2/O3381.NC  (6,235 bytes)
SEND/M2/O3382.NC  (3,734 bytes)
SEND/M2/O7110.NC  (259 bytes)
SEND/M2/O7115.NC  (285 bytes)
SEND/M2/O7116.NC  (109 bytes)
SEND/M2/DRIP/O3201.NC  (410,022 bytes)
SEND/R1/O5061  (3,616 bytes)
SEND/R1/O5071  (3,741 bytes)
SEND/R1/O5081  (3,737 bytes)
SEND/R1/O5251  (29,841 bytes)
SEND/R1/O5331  (7,620 bytes)
SEND/R1/O5471  (17,303 bytes)
SEND/R1/O7310  (352 bytes)
SEND/R1/O7312  (259 bytes)
```
