# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## load\_package.zip

[Open the file](output/load_package.zip) · ZIP archive, 648 KB

```
V1/O7420.NC  (80,748 bytes)
V1/O7421.NC  (24,611 bytes)
V1/O7422.NC  (3,911 bytes)
V1/O7390.NC  (179 bytes)
V2/O7720.NC  (240,070 bytes)
V2/O7790.NC  (130 bytes)
V2/O7510.NC  (5,368 bytes)
V2/O7511.NC  (3,526 bytes)
V2/O8100.NC  (331 bytes)
V2/O9010.NC  (1,945 bytes)
V3/O7310  (36,565 bytes)
V3/O7311  (1,558,967 bytes)
V3/O7390  (179 bytes)
H1/O7610.NC  (1,072 bytes)
H1/O7611.NC  (12,328 bytes)
H1/O7612.NC  (15,005 bytes)
H1/O7390.NC  (179 bytes)
H1/O8100.NC  (387 bytes)
G1/O17010.NC  (1,771 bytes)
G1/O17011.NC  (721 bytes)
```

## load\_plan.xlsx

[Open the file](output/load_plan.xlsx) · Excel workbook, 35 KB

**Sheet: Load plan**

| Pier 48 rolling canopy, ship set 1: load plan, Fri 22 to Sat 23 May 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every transfer in the order it happens. UP is control to DNC01, DOWN is DNC01 to control. Evening and Saturday people: use your own sheet (Fri evening, Saturday), it has everything you need. This sheet is the record. |   |   |   |   |   |   |   |   |   |   |   |
| V1, V2, H1 and L1 share one line. One control has it at a time, until its transfer or its program ends. If a program does not look the way this plan says, do not run it. Nobody edits, renumbers or swaps a file. |   |   |   |   |   |   |   |   |   |   |   |
| Char counts are file sizes. A control may read up to 5 less (it does not count the % lines) and may cut the comment short. Anything further off is a bad load. |   |   |   |   |   |   |   |   |   |   |   |
| Step | When | Who | Control | Action | File or program | From and to | Link settings | Size and line time | It is right when | If it is not right | Done: time, initials |
| 1 | 2026-05-22 13:00 | Tamika Ortega | DNC01 | SET | load\_package.zip, all 20 files | Unzip to one folder per control. Then put O7720.NC in OUTBOX\\V2 and the 2224 O8100.NC (387 bytes) in OUTBOX\\H1. | None |   | Byte counts and SHA-256 match the Files sheet. OUTBOX\\V2 and OUTBOX\\H1 hold one file each and nothing else. | Unzip again. Do not take a file from SUPERSEDED or WIP. |   |
| 2 | 2026-05-22 13:10 | Tamika Ortega | DNC01 | SET | dnc\_ports.ini, \[V1\] | baud 19200 changed to 9600. frame stays 7,E,2. | V1 has parameter 0020 = 1, so it uses 0111-0113: 2 stop bits, code 11 = 9600. (0103 reads 19200 but V1 is not using it.) |   | Profile saved. Proved by step 16, the first file back from V1. | Match the profile to the V1 punch. Do not touch V1 parameters. |   |
| 3 | 2026-05-22 13:15 | Tamika Ortega | DNC01 | SET | dnc\_ports.ini, \[H1\] | baud 9600 changed to 19200. frame 7,E,2 changed to 7,E,1. | H1 has parameter 0020 = 2, so it uses 0121-0123: 1 stop bit, code 12 = 19200. |   | Profile saved. Proved by step 4, the first file to H1. \[V2\] and \[L1\] already match their controls, leave them. | Match the profile to the H1 punch. Do not touch H1 parameters. |   |
| 4 | 2026-05-22 13:30 | Tamika Ortega | H1 | DOWN | O7390.NC | DNC01 to H1 memory, background edit while 26-0498 cuts | SWITCH-1 port C<br>19200, 7,E,1, XON/XOFF, LF | 179 chars<br>under 5 s on the line | Directory shows O7390 (SPINDLE WARM AND WASHDOWN - ALL HK STEEL/BRZ), about 179 chars. Line 2 reads (REV C  2026-04-27  DA). Last block is M99. | Alarm or garbled text: stop the read, delete the part program, check 19200 7,E,1. 26-0498 keeps cutting. |   |
| 5 | 2026-05-22 13:33 | Tamika Ortega | H1 | DOWN | O7611.NC | DNC01 to H1 memory, background edit | SWITCH-1 port C<br>19200, 7,E,1, XON/XOFF, LF | 12,328 chars<br>6 s on the line | Directory shows O7611 (HK-2224 TRUNNION B0 FACE), about 12,328 chars. Line 2 reads (REV B  2026-05-11  DA). Last block is M99. | Alarm or garbled text: stop the read, delete the part program, check 19200 7,E,1. 26-0498 keeps cutting. |   |
| 6 | 2026-05-22 13:36 | Tamika Ortega | H1 | DOWN | O7612.NC | DNC01 to H1 memory, background edit | SWITCH-1 port C<br>19200, 7,E,1, XON/XOFF, LF | 15,005 chars<br>8 s on the line | Directory shows O7612 (HK-2224 TRUNNION B90 FACE), about 15,005 chars. Line 2 reads (REV B  2026-05-11  DA). Last block is M99. | Alarm or garbled text: stop the read, delete the part program, check 19200 7,E,1. 26-0498 keeps cutting. |   |
| 7 | 2026-05-22 13:39 | Tamika Ortega | H1 | DOWN | O7610.NC | DNC01 to H1 memory, background edit | SWITCH-1 port C<br>19200, 7,E,1, XON/XOFF, LF | 1,072 chars<br>under 5 s on the line | Directory shows O7610 (HK-2224 TRUNNION MAIN), about 1,072 chars. Line 2 reads (REV B  2026-05-11  DA). Last block is M30. Free is now about 217,157. | Alarm or garbled text: stop the read, delete the part program, check 19200 7,E,1. 26-0498 keeps cutting. |   |
| 8 | 2026-05-22 13:42 | Tamika Ortega | H1 | CHECK | O8100 already in H1 | Do NOT send O8100 today. 26-0498 is calling its own O8100 until Saturday 09:05, and H1 overwrites a same-number program without asking (3201 bit 2 is on). | None |   | Directory still shows O8100 (M12 THREADMILL PATTERN), 1,127 chars, dated 18 May. Tag on H1: "Do not start O7610 before Harold loads O8100 Saturday." | If it has changed, stop 26-0498, reload O8100 from our archive (1,127 chars, 18 May) and tell Harold Nguyen. |   |
| 9 | 2026-05-22 14:00 | Tamika Ortega | V3 | DOWN | O7311 | DNC01 to V3 data server, /DATASV. Named O7311 with no .NC, because V3 looks it up by O number. Contents are the released O7311.NC. | Ethernet, FTP to 10.20.4.33, /DATASV<br>(not on the shared line) | 1,558,967 chars<br>no line time | /DATASV lists O7311 at 1,558,967 bytes. It stays on the data server: V3 memory has 333,239 free. O7310 calls it from there (M198). | Delete it from /DATASV and send again. FTP in binary. |   |
| 10 | 2026-05-22 14:02 | Tamika Ortega | V3 | DOWN | O7310 | DNC01 to V3 data server, /DATASV. Named O7310 with no .NC, because V3 looks it up by O number. Contents are the released O7310.NC. | Ethernet, FTP to 10.20.4.33, /DATASV<br>(not on the shared line) | 36,565 chars<br>no line time | /DATASV lists O7310 at 36,565 bytes. | Delete it from /DATASV and send again. FTP in binary. |   |
| 11 | 2026-05-22 14:03 | Tamika Ortega | V3 | DOWN | O7390 | DNC01 to V3 data server, /DATASV. Named O7390 with no .NC, because V3 looks it up by O number. Contents are the released O7390.NC. | Ethernet, FTP to 10.20.4.33, /DATASV<br>(not on the shared line) | 179 chars<br>no line time | /DATASV lists O7390 at 179 bytes. | Delete it from /DATASV and send again. FTP in binary. |   |
| 12 | 2026-05-22 14:05 | Tamika Ortega | V3 | DOWN | O7390 | V3 /DATASV to V3 part program memory | None. Read at V3 from its own data server | 179 chars<br>no line time | Directory shows O7390 (SPINDLE WARM AND WASHDOWN - ALL HK STEEL/BRZ), about 179 chars. Line 2 reads (REV C  2026-04-27  DA). Last block is M99. | Delete and read in again. |   |
| 13 | 2026-05-22 14:07 | Tamika Ortega | V3 | DOWN | O7310 | V3 /DATASV to V3 part program memory | None. Read at V3 from its own data server | 36,565 chars<br>no line time | Directory shows O7310 (HK-2207 PIVOT NODE MAIN + ROUGH), about 36,565 chars. Line 2 reads (REV D  2026-05-12  DA). Last block is M30. Free is now about 296,495. | Delete and read in again. |   |
| 14 | 2026-05-22 14:15 | Tamika Ortega | G1 | DOWN | O17011.NC | DNC01 to G1 memory. Copy to the share, then copy to memory from LIST PROG | Ethernet, \\\\DNC01\\HAAS\_G1<br>(not on the shared line) | 721 chars<br>no line time | Directory shows O17011 (HK-2241 CLIP PROFILE), about 721 chars. Line 2 reads (REV A  2026-04-29  DA). Last block is M99. | Delete and copy again. |   |
| 15 | 2026-05-22 14:18 | Tamika Ortega | G1 | DOWN | O17010.NC | DNC01 to G1 memory, same way | Ethernet, \\\\DNC01\\HAAS\_G1<br>(not on the shared line) | 1,771 chars<br>no line time | Directory shows O17010 (HK-2241 FASCIA CLIP), about 1,771 chars. Line 2 reads (REV A  2026-04-29  DA). Last block is M30. Free is now about 997,987. | Delete and copy again. |   |
| 16 | 2026-05-22 14:30 | Tamika Ortega | V1 | UP | O5120 NEWEL CAP CONTOUR | Once 26-0509 is off. V1 memory to the program archive. Save as a new version dated 22 May. Keep the 2 March version. | SWITCH-1 port A<br>9600, 7,E,2, XON/XOFF, LF | 44,318 chars<br>about 1 min on the line | File opens and closes with %, and counts about 44,318 characters leaving out carriage returns (V1 sends two with every line end). Archive copy is 43,902 from 2 March, so this one is the only good copy. | Send it up again. Do not clear O5120 until the copy is good. |   |
| 17 | 2026-05-22 14:33 | Tamika Ortega | V1 | UP | O5061 FINIAL BASE | V1 memory to the program archive, new version dated 22 May. Keep the 28 January version. | SWITCH-1 port A<br>9600, 7,E,2, XON/XOFF, LF | 8,842 chars<br>about 12 s on the line | File opens and closes with %, about 8,842 characters leaving out carriage returns. Same count as the archive but V1 was written 6 February, after the archive copy. | Send it up again. Do not clear O5061 until the copy is good. |   |
| 18 | 2026-05-22 14:35 | Tamika Ortega | V1 | CLEAR | O7390 (old, 151 chars), O5044, O5045, O5061, O5077, O5078, O5090, O5120 | Delete these 8 from V1 memory. The old O7390 has to go first or the new one alarms.<br>Leave O5190: its job is closed, but O5230 calls it Tuesday 07:00. | None | 75,231 chars freed | Directory reads 16 used, about 112,661 chars free. O5190, O5230 and O5231 are still listed. | If free is under 109,449, check all 8 are gone before loading. |   |
| 19 | 2026-05-22 14:40 | Tamika Ortega | V1 | DOWN | O7390.NC | DNC01 to V1 memory | SWITCH-1 port A<br>9600, 7,E,2, XON/XOFF, LF | 179 chars<br>under 5 s on the line | Directory shows O7390 (SPINDLE WARM AND WASHDOWN - ALL HK STEEL/BRZ), about 179 chars. Line 2 reads (REV C  2026-04-27  DA). Last block is M99. Not the old 151-character one. | Delete it and send again. Memory-full alarm: clear O5201 and O5202 too (archive matches, next run 4 June). |   |
| 20 | 2026-05-22 14:42 | Tamika Ortega | V1 | DOWN | O7422.NC | DNC01 to V1 memory | SWITCH-1 port A<br>9600, 7,E,2, XON/XOFF, LF | 3,911 chars<br>under 5 s on the line | Directory shows O7422 (HK-2212 DRIVE PLATE CHAMFER), about 3,911 chars. Line 2 reads (REV C  2026-03-30  DA). Last block is M99. | Delete it and send again. Memory-full alarm: clear O5201 and O5202 too (archive matches, next run 4 June). |   |
| 21 | 2026-05-22 14:44 | Tamika Ortega | V1 | DOWN | O7421.NC | DNC01 to V1 memory | SWITCH-1 port A<br>9600, 7,E,2, XON/XOFF, LF | 24,611 chars<br>28 s on the line | Directory shows O7421 (HK-2212 DRIVE PLATE CAM PROFILE FINISH), about 24,611 chars. Line 2 reads (REV E  2026-05-15  DA). Last block is M99. | Delete it and send again. Memory-full alarm: clear O5201 and O5202 too (archive matches, next run 4 June). |   |
| 22 | 2026-05-22 14:46 | Tamika Ortega | V1 | DOWN | O7420.NC | DNC01 to V1 memory | SWITCH-1 port A<br>9600, 7,E,2, XON/XOFF, LF | 80,748 chars<br>93 s on the line | Directory shows O7420 (HK-2212 DRIVE PLATE MAIN), about 80,748 chars. Line 2 reads (REV E  2026-05-15  DA). Last block is M30. Directory reads 20 used, about 3,212 free. | Delete it and send again. Memory-full alarm: clear O5201 and O5202 too (archive matches, next run 4 June). |   |
| 23 | 2026-05-22 14:50 | Tamika Ortega | DNC01 | CHECK, ONLY IF | Reposted O7710 from Danielle Austin, if it is in by 14:45 | Check it before it goes anywhere. The O7710 Rev C in the release folder does not go to L1. | None |   | Her email gives the revision and byte count and both match the file. New revision, number still O7710. Uses G50, G90 cycles, G99 and G28 U0 W0. No G77, G91, G92 or G95. Bore still X1.2510, oil groove still X1.3310 at Z-1.0500. | Not in, or any of these off: it does not load. Skip step 33, L1 stays empty. |   |
| 24 | 2026-05-22 15:00 | Tamika Ortega | V2 | CLEAR | O3012, O3013, O3140, O3141, O3277 | Delete these 5 from V2 memory, once 26-0189 is off.<br>Leave O3301: its job is closed, but O3038, O3052 and O3075 call it. | None | 8,657 chars and 5 program slots freed | Directory reads 118 used, 7 free, about 14,871 chars free. O3301 is still listed. | All 5 match the archive. If one is missing already, go on. |   |
| 25 | 2026-05-22 15:04 | Tamika Ortega | V2 | SET | Parameter 3202 | 00010001 changed to 00000000. This opens the 8000 and 9000 program locks for the next loads. | None |   | 3202 reads 00000000. Opening time and initials in the lock log, Clear and set sheet. | O8100 and O9010 will not load while the locks are on. |   |
| 26 | 2026-05-22 15:06 | Tamika Ortega | V2 | DOWN | O7790.NC | DNC01 to V2 memory | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 130 chars<br>under 5 s on the line | Directory shows O7790 (RAIL CLAMP CONFIRM), about 130 chars. Line 2 reads (REV A  2026-03-03  DA). Last block is M99. | Delete it, send it again once. Wrong twice: stop and check the port profile. |   |
| 27 | 2026-05-22 15:07 | Tamika Ortega | V2 | DOWN | O8100.NC | DNC01 to V2 memory | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 331 chars<br>under 5 s on the line | Directory shows O8100 (HOLE PATTERN 4X M6 - 2218/2219 HOUSINGS), about 331 chars. Line 2 reads (REV B  2026-02-11  DA). Last block is M99. This is the 4X M6 one from COMMON, 331 chars. The 387-character O8100 is for H1 only. | Delete it, send it again once. Wrong twice: stop and check the port profile. |   |
| 28 | 2026-05-22 15:08 | Tamika Ortega | V2 | DOWN | O9010.NC | DNC01 to V2 memory | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 1,945 chars<br>under 5 s on the line | Directory shows O9010 (SERIAL ENGRAVE - HALYARD STD), about 1,945 chars. Line 2 reads (REV F  2025-11-18  DA). Last block is M99. Parameter 6050 reads 110, so G110 runs this program. | Delete it, send it again once. Wrong twice: stop and check the port profile. |   |
| 29 | 2026-05-22 15:10 | Tamika Ortega | V2 | DOWN | O7511.NC | DNC01 to V2 memory | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 3,526 chars<br>8 s on the line | Directory shows O7511 (HK-2218 LATCH HOUSING BOLT POCKET FINISH), about 3,526 chars. Line 2 reads (REV B  2026-04-02  DA). Last block is M99. | Delete it, send it again once. Wrong twice: stop and check the port profile. |   |
| 30 | 2026-05-22 15:11 | Tamika Ortega | V2 | DOWN | O7510.NC | DNC01 to V2 memory | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 5,368 chars<br>12 s on the line | Directory shows O7510 (HK-2218 LATCH HOUSING OP10), about 5,368 chars. Line 2 reads (REV C  2026-05-06  DA). Last block is M30. Directory reads 123 used, 2 free, about 3,571 chars free. | Delete it, send it again once. Wrong twice: stop and check the port profile. |   |
| 31 | 2026-05-22 15:13 | Tamika Ortega | V2 | SET | Parameter 3202 | Back to 00010001. Parameter write off. | None |   | 3202 reads 00010001. Closing time and initials in the lock log. | Do not leave V2 with the locks open. |   |
| 32 | 2026-05-22 15:15 | Tamika Ortega | V2 | SET | Macro variable #500 | Write the value found here: \_\_\_\_\_\_\_\_. Then set it to 412, the last Halyard serial engraved. | None |   | #500 reads 412. The program adds 1 before it engraves, so the first housing is 0413 and the tenth is 0422. | Wrong value here means wrong serials on the parts. |   |
| 33 | 2026-05-22 15:20 | Tamika Ortega | L1 | DOWN, ONLY IF | Reposted O7710, only if step 23 passed | DNC01 to L1 memory | SWITCH-1 port D<br>9600, 7,E,2, XON/XOFF, LF | about 900 chars<br>under 5 s on the line | Directory shows O7710 (HK-2235 THRUST BUSHING) at the byte count in her email. Tag on L1: "O7710 is good, run bushings first", with the revision. | Delete it. No O7710 on L1 means no bushings Saturday. |   |
| 34 | 2026-05-22 15:25 | Tamika Ortega | DNC01 | CHECK | OUTBOX and SWITCH-1 | Last look before 15:30. | None |   | OUTBOX\\V2 holds only O7720.NC (240,070 bytes). OUTBOX\\H1 holds only O8100.NC (387 bytes). Line is free. Shift sheets are at the machines. | Fix it before leaving. Nobody later may change a set. |   |
| 35 | 2026-05-22 16:10 | Theresa Knight | V2 | RUN FROM LINE | O7720.NC, bar 1 of 3 | Called from OUTBOX\\V2 and cut as it arrives (RMT mode). It is never stored: 240,070 chars, V2 holds 131,072. | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 240,070 chars<br>line held 16:10-19:00 | Screen reads O7720 (HK-2230 LOUVER RAIL OP10), (REV B  2026-05-08  DA). V2 stops at M0 (CHECK 6 TOE CLAMPS AND CENTER SUPPORT) at the start and again at the end. Press start both times. Bar is done, and the line free, only when M30 is reached. | Wrong header at the first M0: reset, do not cut. Never stop inside a louver by choice, it leaves a step that shows. |   |
| 36 | 2026-05-22 19:15 | Theresa Knight | V2 | RUN FROM LINE | O7720.NC, bar 2 of 3 | Called from OUTBOX\\V2 and cut as it arrives (RMT mode). It is never stored: 240,070 chars, V2 holds 131,072. | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 240,070 chars<br>line held 19:15-22:05 | Screen reads O7720 (HK-2230 LOUVER RAIL OP10), (REV B  2026-05-08  DA). V2 stops at M0 (CHECK 6 TOE CLAMPS AND CENTER SUPPORT) at the start and again at the end. Press start both times. Bar is done, and the line free, only when M30 is reached. Not cutting by 20:40: do not start it. | Wrong header at the first M0: reset, do not cut. Never stop inside a louver by choice, it leaves a step that shows. |   |
| 37 | 2026-05-23 07:00 | Cheyenne Harris | V2 | RUN FROM LINE | O7720.NC, bar 3 of 3 | Called from OUTBOX\\V2 and cut as it arrives (RMT mode). It is never stored: 240,070 chars, V2 holds 131,072. | SWITCH-1 port B<br>4800, 7,E,2, XON/XOFF, LF | 240,070 chars<br>line held 07:00-09:50 | Screen reads O7720 (HK-2230 LOUVER RAIL OP10), (REV B  2026-05-08  DA). V2 stops at M0 (CHECK 6 TOE CLAMPS AND CENTER SUPPORT) at the start and again at the end. Press start both times. Bar is done, and the line free, only when M30 is reached. Tell Harold when M30 is reached, H1 is waiting for the … | Wrong header at the first M0: reset, do not cut. Never stop inside a louver by choice, it leaves a step that shows. |   |
| 38 | 2026-05-23 09:50 | Harold Nguyen | H1 | DOWN | O8100.NC | DNC01 to H1 memory, edit mode. Called from OUTBOX\\H1 | SWITCH-1 port C<br>19200, 7,E,1, XON/XOFF, LF | 387 chars<br>under 5 s on the line | Directory shows O8100 (HOLE PATTERN 6X .5156 ON 3.500 BC - 2224 ONLY), about 387 chars. Line 2 reads (REV A  2026-05-11  DA). Last block is M99. It has replaced the 1,127-character M12 THREADMILL PATTERN. Then O7610 can start. | Call it once more. Still M12 THREADMILL or alarmed: do not start O7610. |   |

**Sheet: Fri evening**

| Friday 22 May, 15:30 to 23:30 |   |   |   |
|---|---|---|---|
| If a screen does not match this sheet: do not run that job. Leave the machine as it is, write what the screen shows on the weekend board, and carry on with your other jobs. Nobody edits a program, renumbers one, changes a parameter or picks another file. A count on the screen may read up to 5 lower … |   |   |   |
| The only transfer tonight is O7720 to V2. Everything else is already in the controls. The shared line belongs to V2 all evening, so nobody sends or calls anything at V1, H1 or L1. |   |   |   |
| Sara Hughes: V3 and V1 |   |   |   |
| When | Control | Do this | Right when, and what to do if not |
| 2026-05-22 15:30 | V3, pivot nodes | Check the programs. Then set up PN-07 on 28 pallets, 1 h 30. Job 26-0511. | Memory directory: O7310 (HK-2207 PIVOT NODE MAIN + ROUGH), about 36,565, and O7390 (SPINDLE WARM...), about 179. Data server /DATASV: O7311, 1,558,967 bytes. Any one missing: do not start V3. |
| 2026-05-22 17:00 | V3 | Start O7310 from memory for all 28 pallets. Never start O7311 on its own. | The spindle warm-up runs first, about 4 minutes. After roughing, V3 calls O7311 from its data server and cuts with T2 at F100. Watch that change on the first piece. First piece is off about 18:45. Alarm at the call: stop V3 and leave it. |
| 2026-05-22 17:00 | V1, drive plates | While V3 cuts, check the programs. Then set up DP-02 on 14 pallets, 2 h. Job 26-0512. | Directory: O7420 (MAIN) about 80,748, O7421 (CAM PROFILE FINISH) about 24,611, O7422 (CHAMFER) about 3,911, O7390 about 179. Any one missing: do not start V1. |
| 2026-05-22 19:00 | V1 | Start O7420 from memory for all 14 pallets. Stay for slot 1 of the first plate and watch the slug. | First plate is off about 22:25. |
| 2026-05-22 23:15 | V3 and V1 | Before you go: both cutting, every remaining pallet called up, coolant and chips good. Nobody is assigned to these two again until Tuesday. | Write pieces done on the board. Expect 3 pivot nodes and 1 drive plate finished. V3 ends about Sunday 18:00, V1 about Sunday 18:50. |
| Theresa Knight: V2, louver rails, job 26-0515 |   |   |   |
| When | Control | Do this | Right when, and what to do if not |
| 2026-05-22 15:30 | V2 | Set up LR-01 and bar 1, 40 min. | Directory lists O7790 (RAIL CLAMP CONFIRM), about 130. The rail program calls it. If it is missing, do not start. |
| 2026-05-22 16:10 | V2, bar 1 | Put V2 in RMT mode. Call O7720 from OUTBOX\\V2 on DNC01. Port B, 4800, 7,E,2, already set. It cuts straight from the line, so do not read it into memory. Stay at V2 the whole 2 h 50; Sara stands in if you must step away. | First thing is an M0: CHECK 6 TOE CLAMPS AND CENTER SUPPORT. Screen reads O7720 (HK-2230 LOUVER RAIL OP10), REV B 2026-05-08. Check the clamps, press start. Wrong header: reset, do not cut. |
| 2026-05-22 19:00 | V2 | The program stops at a second M0 at the end. Press start again so it runs out to M30. | M30 reached. That frees the line. Swap bars, 15 min. |
| 2026-05-22 19:15 | V2, bar 2 | Same call again: O7720 from OUTBOX\\V2. A started bar is always finished, so the last moment to start one is 20:40. | Same as bar 1. If it is not cutting by 20:40, do not start it. Leave it clamped and write it on the board. |
| 2026-05-22 22:05 | V2 | Start through the last M0 to M30. Swap to bar 3 and clamp it. Do NOT start bar 3: it would run to 01:10 with nobody here. | Board reads: 2 rails done, bar 3 clamped, not started. |

**Sheet: Saturday**

| Saturday 23 May |   |   |   |
|---|---|---|---|
| If a screen does not match this sheet: do not run that job. Leave the machine as it is, write what the screen shows on the weekend board, and carry on with your other jobs. Nobody edits a program, renumbers one, changes a parameter or picks another file. A count on the screen may read up to 5 lower … |   |   |   |
| Harold Nguyen is in 08:30 to 12:30. The shared line belongs to V2 until bar 3 reaches M30, about 09:50. Then H1 gets it for one short load. After that there are no more transfers. The building is locked Sunday and Monday. |   |   |   |
| Cheyenne Harris: V2 |   |   |   |
| When | Control | Do this | Right when, and what to do if not |
| 2026-05-23 07:00 | V2, bar 3 | Check the 6 clamps and center support, then put V2 in RMT mode and call O7720 from OUTBOX\\V2 on DNC01. Port B, 4800, 7,E,2, already set. Do not read it into memory. Stay at V2 the whole 2 h 50. | Screen reads O7720 (HK-2230 LOUVER RAIL OP10), REV B 2026-05-08, and stops at M0 (CHECK 6 TOE CLAMPS...). Press start. Wrong header: reset, do not cut. If the board says bar 2 was not run, do that bar now and ask Harold at 08:30 about the other. |
| 2026-05-23 09:50 | V2 | Press start at the second M0 so it runs out to M30. Tell Harold the line is free. | M30 reached. Until then H1 cannot load. Last start that still fits the housings is 07:55. If bar 3 cannot start by then, see Harold at 08:30. |
| 2026-05-23 09:50 | V2, latch housings | Change over to vise VF-12, 45 min. Job 26-0513. T1 and T2 are different cutters from the rail job, so change both and set them. | Directory: O7510 (LATCH HOUSING OP10) about 5,368, O7511 about 3,526, O8100 (HOLE PATTERN 4X M6...) about 331, O9010 (SERIAL ENGRAVE) about 1,945. #500 reads 412. If anything differs, do not start. |
| 2026-05-23 10:35 | V2 | Run O7510 from memory, 10 pieces, 24 min each. | First piece is engraved 0413, the tenth 0422. #500 reads 422 at the end. Every run uses up a number, so write down any serial on a scrapped piece. Done about 14:35. |
| Harold Nguyen: H1, trunnions, job 26-0514 |   |   |   |
| When | Control | Do this | Right when, and what to do if not |
| 2026-05-23 09:05 | H1 | Wait for the last 26-0498 pallet to come off. Write down G54 and G55 for 26-0498, because O7610 overwrites them. Then set up TB-3, 40 min. | No 26-0498 pallet is left to cut. Directory lists O7610 about 1,072, O7611 about 12,328, O7612 about 15,005 and O7390 about 179. |
| 2026-05-23 09:50 | H1 | When Cheyenne says the line is free: edit mode, call O8100 from OUTBOX\\H1 on DNC01. Port C, 19200, 7,E,1, already set. It takes under 5 seconds. H1 replaces the old O8100 without asking. | Directory shows O8100 (HOLE PATTERN 6X .5156 ON 3.500 BC - 2224 ONLY), about 387. If it still says M12 THREADMILL PATTERN, 1,127, the load did not happen. Call it once more. |
| 2026-05-23 10:00 | H1 | Start O7610 from memory, 10 pallets. Do not start it with the old O8100: it would cut the wrong hole pattern. | Watch the first hole pattern before you go at 12:30. All 10 pallets end about Monday 08:40. If O8100 is not right by 12:15, leave H1 stopped and write it on the board. |
| Monique Johnson: L1 and G1 |   |   |   |
| When | Control | Do this | Right when, and what to do if not |
| 2026-05-23 07:00 | L1 | Look at the L1 directory for O7710 (HK-2235 THRUST BUSHING). | Listed, and Tamika's tag is on the machine: run the bushings first, next line. Not listed: no bushings today. L1 stays off, go straight to G1. |
| 2026-05-23 07:00 | L1, only if O7710 is there | Job 26-0516. Set up soft jaws, 45 min. Run O7710 from memory, 30 pieces, 8 min each. First piece in single block, this is a new posting. Then G1. | Bore gauges to the print on piece 1 and every fifth (programmed 1.2510). Done about 11:45. If piece 1 is wrong, stop L1 and go to G1. |
| 2026-05-23 07:00 | G1, fascia clips | Job 26-0517. With no bushings start now, otherwise about 11:45. Set up the vac plate, 30 min. Run O17010 from memory, 3 sheets, 55 min each. Stay with it. Last start that fits is 12:15. | Directory: O17010 (HK-2241 FASCIA CLIP) about 1,771 and O17011 (HK-2241 CLIP PROFILE) about 721. Done about 10:15, or 15:00 after bushings. |

**Sheet: Clear and set**

| What is cleared, what is set, and the room it makes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counts and dates are from this morning's directory report and the archive index. A program is cleared only if the archive copy matches, or after it has been sent up. |   |   |   |   |   |   |   |   |   |
| Control | Program | What it is | Chars in control | Chars in archive | Written at control | Archive copy dated | Our job | Next run | Action |
| V1 | O7390 | Spindle warm, old Halyard copy | 151 | 151 | 2026-02-17 | 2026-02-17 | 26-0219 |   | Delete, then load Rev C (179). V1 alarms on a same-number load. |
| V1 | O5044 | Hinge leaf OP10 | 5214 | 5214 | 2026-01-14 | 2026-01-14 | 26-0031 |   | Delete |
| V1 | O5045 | Hinge leaf OP20 | 3377 | 3377 | 2026-01-14 | 2026-01-14 | 26-0031 |   | Delete |
| V1 | O5061 | Finial base | 8842 | 8842 | 2026-02-06 | 2026-01-28 | 26-0077 |   | SEND UP FIRST, then delete. Written after the archive copy. |
| V1 | O5077 | Sign letter blank S | 2951 | 2951 | 2026-02-09 | 2026-02-09 | 26-0104 |   | Delete |
| V1 | O5078 | Sign letter blank L | 4108 | 4108 | 2026-02-09 | 2026-02-09 | 26-0104 |   | Delete |
| V1 | O5090 | Plaque border | 6270 | 6270 | 2026-02-20 | 2026-02-20 | 26-0140 |   | Delete |
| V1 | O5120 | Newel cap contour | 44318 | 43902 | 2026-05-14 | 2026-03-02 | 26-0488 | 2026-06-15 | SEND UP FIRST, then delete. Changed at V1 on 14 May. Has to go back before 15 June. |
| V2 | O3012 | Mast step OP10 | 1904 | 1904 | 2025-10-09 | 2025-10-09 | 25-1088 |   | Delete |
| V2 | O3013 | Mast step OP20 | 1216 | 1216 | 2025-10-09 | 2025-10-09 | 25-1088 |   | Delete |
| V2 | O3140 | Awning arm slot | 2377 | 2377 | 2025-12-03 | 2025-12-03 | 25-1204 |   | Delete |
| V2 | O3141 | Awning arm drill | 1102 | 1102 | 2025-12-03 | 2025-12-03 | 25-1204 |   | Delete |
| V2 | O3277 | Flagpole shoe | 2058 | 2058 | 2026-02-12 | 2026-02-12 | 26-0122 |   | Delete |
| Closed or changed programs that stay |   |   |   |   |   |   |   |   |   |
| V1 O5190 hinge bore cycle |   |   | Job closed, but O5230 calls it. O5230 starts Tuesday 07:00. |   |   |   |   |   |   |
| V2 O3301 4X .375 pattern |   |   | Job closed, but O3038, O3052 and O3075 call it. |   |   |   |   |   |   |
| V2 O3055 and O3198 |   |   | Jobs closed, but both were written at V2 after the archive copy. Not needed for room, so they stay. |   |   |   |   |   |   |
| V1 O9010 tool break check |   |   | Every V1 job uses it. Halyard's O9010 has the same number and a different purpose, so it never goes to V1. |   |   |   |   |   |   |
| Room in memory |   |   |   |   |   |   |   |   |   |
| Control |   | Memory, chars | Used this morning | Cleared | Loaded | Free after | Programs used after | Programs max | Loaded files |
| V1 |   | 262144 | 224714 | 75231 | 109449 | 3212 | 20 | 400 | O7420, O7421, O7422, O7390 |
| V2 |   | 131072 | 124858 | 8657 | 11300 | 3571 | 123 | 125 | O7510, O7511, O7790, O8100, O9010. O7720 is not stored. |
| V3 |   | 524288 | 191049 | 0 | 36744 | 296495 | 44 | 400 | O7310, O7390. O7311 goes on the data server (412 MB free). |
| H1 |   | 524288 | 278547 | 1127 | 28971 | 217897 | 55 | 400 | O7610, O7611, O7612, O7390 Friday. O8100 Saturday replaces ours (1,127). |
| G1 |   | 1048576 | 48097 | 0 | 2492 | 997987 | 6 | 500 | O17010, O17011 |
| V2 program lock log, parameter 3202 |   |   |   |   |   |   |   |   |   |
| Control |   | Change | Planned | Time | Initials |   |   |   |   |
| V2 |   | 00010001 to 00000000, open | 2026-05-22 15:04 |   |   |   |   |   |   |
| V2 |   | 00000000 to 00010001, closed | 2026-05-22 15:13 |   |   |   |   |   |   |
| Still open, DNC desk |   |   |   |   |   |   |   |   |   |
| Before 15:30 Friday |   |   | Settle with Harold Nguyen who unloads V1, V3 and H1 for the 06:00 truck Tuesday. The board has nobody in before 06:00. |   |   |   |   |   |   |
| H1 O8100, before 8 June |   |   | Put our own O8100 back from the archive (1,127 chars, 18 May) once the trunnions are done. 26-0498 runs again 8 June and calls it. |   |   |   |   |   |   |
| V1 O5120, before 15 June |   |   | Put it back from the copy sent up Friday, 44,318 chars. Not the March one. |   |   |   |   |   |   |
| L1 bushings |   |   | If O7710 did not make Friday, load the corrected release Tuesday 06:00, if it is in. |   |   |   |   |   |   |

**Sheet: Link settings**

| Link settings, matched to this morning's parameter punch |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Parameter 0020 picks which set of port parameters the control really uses. DNC01 is set to match the control. No control port parameter is changed. |   |   |   |   |   |   |
| Control | Port | dnc\_ports.ini this morning | Set to | Read from the punch | Chars per second | Note |
| V1 | SWITCH-1, A | 19200, 7,E,2 | 9600, 7,E,2  CHANGE | 0020 = 1. 0111 bit 0 = 1 (2 stop), 0113 = 11 (9600) | 872.727 | 0103 = 12 belongs to channel 0, which V1 is not using. |
| V2 | SWITCH-1, B | 4800, 7,E,2 | 4800, 7,E,2  no change | 0020 = 0. 0101 bit 0 = 1 (2 stop), 0103 = 10 (4800) | 436.364 | O7720 uses about 24 chars per second at its programmed feed. The line keeps up easily. |
| H1 | SWITCH-1, C | 9600, 7,E,2 | 19200, 7,E,1  CHANGE | 0020 = 2. 0121 bit 0 = 0 (1 stop), 0123 = 12 (19200) | 1920 | Baud and stop bits are both different. |
| L1 | SWITCH-1, D | 9600, 7,E,2 | 9600, 7,E,2  no change | 0020 = 0. 0101 bit 0 = 1 (2 stop), 0103 = 11 (9600) | 872.727 | Used only if the reposted O7710 arrives in time. |
| V3 | Ethernet | FTP 10.20.4.33, /DATASV | no change | 0020 = 5 (data server). 3404 bit 2 = 1, so M198 P is a program number |   | M198 P7311 in O7310 finds O7311 on the data server. |
| G1 | Ethernet | Share \\\\DNC01\\HAAS\_G1 | no change | Haas, not in the punch |   | Copy to memory from the LIST PROG page. |
| Flow is XON/XOFF and line end is LF on all four serial ports, no change. A character is 11 bits with 2 stop bits and 10 bits with 1. |   |   |   |   |   |   |

**Sheet: Times and reasons**

| When each job finishes, and why three jobs moved |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Setup and run times are from the setup sheets. The truck is Tuesday 26 May 06:00. |   |   |   |   |   |   |   |   |   |
| Job | Control | Who | Start | Setup, h | Cycles | Hours per cycle | Swap, h | Finish | Hours before truck |
| 26-0511 Pivot node, 28 | V3 | Sara Hughes | 2026-05-22 15:30 | 1.5 | 28 | 1.75 | 0 | 2026-05-24 18:00 | 36 |
| 26-0512 Drive plate, 14 | V1 | Sara Hughes | 2026-05-22 17:00 | 2 | 14 | 3.4167 | 0 | 2026-05-24 18:50 | 35.1667 |
| 26-0515 Louver rail, bars 1 and 2 | V2 | Theresa Knight | 2026-05-22 15:30 | 0.6667 | 2 | 2.8333 | 0.25 | 2026-05-22 22:05 | 79.9167 |
| 26-0515 Louver rail, bar 3 | V2 | Cheyenne Harris | 2026-05-23 07:00 | 0 | 1 | 2.8333 | 0 | 2026-05-23 09:50 | 68.1667 |
| 26-0513 Latch housing, 10 | V2 | Cheyenne Harris | 2026-05-23 09:50 | 0.75 | 10 | 0.4 | 0 | 2026-05-23 14:35 | 63.4167 |
| 26-0514 Trunnion, 40 (10 pallets). Setup is done 09:05-09:45 | H1 | Harold Nguyen | 2026-05-23 10:00 | 0 | 10 | 4.6667 | 0 | 2026-05-25 08:40 | 21.3333 |
| 26-0517 Fascia clip, 120 (3 sheets), no bushings | G1 | Monique Johnson | 2026-05-23 07:00 | 0.5 | 3 | 0.9167 | 0 | 2026-05-23 10:15 | 67.75 |
| 26-0516 Thrust bushing, 30, only if reposted by 14:45 Fri | L1 | Monique Johnson | 2026-05-23 07:00 | 0.75 | 30 | 0.1333 | 0 | 2026-05-23 11:45 | 66.25 |
| 26-0517 Fascia clip, after bushings | G1 | Monique Johnson | 2026-05-23 11:45 | 0.5 | 3 | 0.9167 | 0 | 2026-05-23 15:00 | 63 |
| Pivot node: R7 had V1, going to V3 |   |   |   |   |   |   |   |   |   |
| O7311 size, chars |   | 1558967 | V1 memory is 262,144 in all, so on V1 the finish pass would have to run from the line. |   |   |   |   |   |   |
| Lines of code in O7311 |   | 72105 |   |   |   |   |   |   |   |
| Lines per second at F100, .012 in apart |   | 138.889 |   |   |   |   |   |   |   |
| Chars per second needed |   | 3002.89 |   |   |   |   |   |   |   |
| Chars per second V1 gets |   | 872.727 | 9600 baud, 11 bits a character. |   |   |   |   |   |   |
| Feed V1 could hold, in/min |   | 29.0629 | Programmed F100. This is the show face and no hand blending is allowed. |   |   |   |   |   |   |
| Pallets: V1 / needed |   | 16 / 28 | V1 would run out of pallets with nobody here Sunday and Monday. An operator would also have to stand at V1 for every finish pass. |   |   |   |   |   |   |
| Drive plate: R7 had V3, going to V1 |   |   |   |   |   |   |   |   |   |
| Hours for both jobs on V3 |   | 100.333 | Both setups and both runs. |   |   |   |   |   |   |
| Hours V3 has before the truck |   | 88 | From Friday 14:00. The two jobs do not fit on one machine. V1 takes 14 plates on 16 pallets. |   |   |   |   |   |   |
| Latch housing: R7 had V1, going to V2 |   |   |   |   |   |   |   |   |   |
| Serial engraving, O9010 |   | O9010 | O7510 engraves with G110, which runs O9010. On V1 that is our own tool break check, used by every V1 job. V2 has the number free and G110 already points to it (6050 = 110). |   |   |   |   |   |   |
| Thrust bushing: O7710 Rev C does not run on L1 as posted |   |   |   |   |   |   |   |   |   |
| L1 parameter 3401 |   | 00000000 | That is lathe G-code system A. O7710 Rev C is posted in system B (G77, G91, G92 S, G95), where the same codes mean something else. In system A G92 is threading, G90 is a turning cycle, and G91 is not a valid code. Rev B was posted in system A, but Rev B parts are scrap. |   |   |   |   |   |   |
| Who can change 3401 |   | 27 May | Willie Richardson only (DNC-07 section 3), back Wednesday. Halyard does not allow edits either. Halyard has to repost it. |   |   |   |   |   |   |

**Sheet: Files**

| Files in load\_package.zip |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Unchanged from the Halyard export of 21 May. The three V3 files drop .NC from the file name only. |   |   |   |   |   |   |   |
| Control | File | Title line | Rev | Bytes | Waits in | Source in the Halyard export | SHA-256 |
| V1 | O7420.NC | O7420 (HK-2212 DRIVE PLATE MAIN) | E | 80748 | loaded Fri | RELEASED/0512\_DRIVE\_PLATE/O7420.NC | 43d53bb1064d7bb39e206bfa946e096b4877c0422cdbe917444ef7a2fb4095f4 |
| V1 | O7421.NC | O7421 (HK-2212 DRIVE PLATE CAM PROFILE FINISH) | E | 24611 | loaded Fri | RELEASED/0512\_DRIVE\_PLATE/O7421.NC | 4a1e08acd11f9fa3abf2f4378b144e1c2d3fb91d68aa61167d76849b14e77c78 |
| V1 | O7422.NC | O7422 (HK-2212 DRIVE PLATE CHAMFER) | C | 3911 | loaded Fri | RELEASED/0512\_DRIVE\_PLATE/O7422.NC | 1e76b4bf0db68c728b4ae25415985074ad8f263827fde15ccd90080d196888f4 |
| V1 | O7390.NC | O7390 (SPINDLE WARM AND WASHDOWN - ALL HK STEEL/BRZ) | C | 179 | loaded Fri | RELEASED/COMMON/O7390.NC | e86f5a626f2cc4011b84680e278a422fd666142988299ccf73be335dac95cc57 |
| V2 | O7720.NC | O7720 (HK-2230 LOUVER RAIL OP10) | B | 240070 | OUTBOX\\V2 | RELEASED/0515\_LOUVER\_RAIL/O7720.NC | 41d2a8d9d51a1e50b9681ba291fb372aa5b1f39a0a6c5d40cc1231e9aab3c88e |
| V2 | O7790.NC | O7790 (RAIL CLAMP CONFIRM) | A | 130 | loaded Fri | RELEASED/COMMON/O7790.NC | f012235f1ba7069fb899d89da235e81922cbdc7a837d9e8e75ad798ce40383aa |
| V2 | O7510.NC | O7510 (HK-2218 LATCH HOUSING OP10) | C | 5368 | loaded Fri | RELEASED/0513\_LATCH\_HOUSING/O7510.NC | 9127f4698c6d60b73e0ca494b2e811435047d48e3add61ecacbe15242a23fbc3 |
| V2 | O7511.NC | O7511 (HK-2218 LATCH HOUSING BOLT POCKET FINISH) | B | 3526 | loaded Fri | RELEASED/0513\_LATCH\_HOUSING/O7511.NC | f43b3a6170b197dc17f9a69882cca3007f4cbc2b624daba74817179518e6f50c |
| V2 | O8100.NC | O8100 (HOLE PATTERN 4X M6 - 2218/2219 HOUSINGS) | B | 331 | loaded Fri | RELEASED/COMMON/O8100.NC | 54463849fa6c27d6ba31ba150a6f819703041e8f3b53bac57b67f429a79d7faf |
| V2 | O9010.NC | O9010 (SERIAL ENGRAVE - HALYARD STD) | F | 1945 | loaded Fri | RELEASED/COMMON/O9010.NC | a4d87c24c86c7d5fce55a6eb22869077fea726e52cfd9bf2eb8f67aa20f00701 |
| V3 | O7310 | O7310 (HK-2207 PIVOT NODE MAIN + ROUGH) | D | 36565 | loaded Fri | RELEASED/0511\_PIVOT\_NODE/O7310.NC | 56a9f1e45d8b72fd2d586ab38b1bf214c456b19c5a5e6bf0cef91ee683f2b073 |
| V3 | O7311 | O7311 (HK-2207 PIVOT NODE FINISH SURFACE) | D | 1558967 | loaded Fri | RELEASED/0511\_PIVOT\_NODE/O7311.NC | e8d44bd1934cdc2c023c1a355491c9c70bb62efb7a876b2c1ff1485bd7f047ad |
| V3 | O7390 | O7390 (SPINDLE WARM AND WASHDOWN - ALL HK STEEL/BRZ) | C | 179 | loaded Fri | RELEASED/COMMON/O7390.NC | e86f5a626f2cc4011b84680e278a422fd666142988299ccf73be335dac95cc57 |
| H1 | O7610.NC | O7610 (HK-2224 TRUNNION MAIN) | B | 1072 | loaded Fri | RELEASED/0514\_TRUNNION/O7610.NC | 714089cc9e4c898b3b828a4c84fea91c2aba032d9a33f6672bb7d50a2ea15de1 |
| H1 | O7611.NC | O7611 (HK-2224 TRUNNION B0 FACE) | B | 12328 | loaded Fri | RELEASED/0514\_TRUNNION/O7611.NC | 1f1758f4102fb033b6496c3fdb7b411887f07e95f86b830adfaa90130a89eca3 |
| H1 | O7612.NC | O7612 (HK-2224 TRUNNION B90 FACE) | B | 15005 | loaded Fri | RELEASED/0514\_TRUNNION/O7612.NC | b19301f9f6b04b57f145f5aa32399fe8eab1581ad7206297b0537f3f2a49c333 |
| H1 | O7390.NC | O7390 (SPINDLE WARM AND WASHDOWN - ALL HK STEEL/BRZ) | C | 179 | loaded Fri | RELEASED/COMMON/O7390.NC | e86f5a626f2cc4011b84680e278a422fd666142988299ccf73be335dac95cc57 |
| H1 | O8100.NC | O8100 (HOLE PATTERN 6X .5156 ON 3.500 BC - 2224 ONLY) | A | 387 | OUTBOX\\H1 | RELEASED/0514\_TRUNNION/O8100.NC | 65935268c275e9c751078d66d76612fea5c083b41b715cc30db781121f1ea9b1 |
| G1 | O17010.NC | O17010 (HK-2241 FASCIA CLIP) | A | 1771 | loaded Fri | RELEASED/0517\_FASCIA\_CLIP/O17010.NC | 3b6f2f5b45ed15507c89ee0019d028d032388c4ef49cdf1c2aa8b1e15d24a5bc |
| G1 | O17011.NC | O17011 (HK-2241 CLIP PROFILE) | A | 721 | loaded Fri | RELEASED/0517\_FASCIA\_CLIP/O17011.NC | aef711eab6c9536b234c2901f926ed27828978e868d9d57a60e656ec84699ea5 |
| Not going |   |   |   |   |   |   |   |
| O7710 Rev C (bushing): wrong G-code system for L1. See Times and reasons. |   |   |   |   |   |   |   |
| O7395 (COMMON): no program on R7 calls it. |   |   |   |   |   |   |   |
| Everything in SUPERSEDED and WIP, including the O7420 Rev F and O7510 Rev D drafts. R7 releases Rev E and Rev C. |   |   |   |   |   |   |   |
| Two different O8100 files go out. V2 gets the 4X M6 pattern from COMMON (331). H1 gets the 6X pattern from 0514\_TRUNNION (387). They are never swapped. |   |   |   |   |   |   |   |

## reply.docx

[Open the file](output/reply.docx) · Word document, 38 KB

**To:** Danielle Austin, Halyard Kinetics  
**From:** Tamika Ortega, DNC desk, Islais Creek Metalcraft  
**Date:** Friday, May 22, 2026  
**Subject:** Pier 48 ship set 1: what loads where, and what makes Tuesday's truck

Danielle,

Six of the seven parts are planned to be cut in full for the truck on Tuesday, May 26 at 6:00 AM. **The 30 thrust bushings will not be on it unless I have a corrected O7710 from you by 2:45 PM today.**

##### What I need from you by 2:45 PM today

Email dnc@islaiscreekmetalcraft.com a new revision of O7710, same number, reposted in **lathe G-code system A**, with its revision and byte count. Your Rev B was posted that way (G50 speed clamp, G90 turning cycle, G99 feed, U and W moves). Keep the Rev C 1.2510 bore and oil groove.

Rev C is posted in system B (G77, G91, G92, G95). Our lathe L1 is set to system A, where those codes are invalid or mean something else: G92 is threading. Only Willie Richardson, our controls maintenance man, can change that setting, and he is out until Wednesday. L1 is the only machine approved for this part.

With the file by 2:45, L1 cuts all 30 on Saturday by 11:45 AM. A file sent tonight or Saturday is too late, because nobody here can release a program after I leave at 3:30. The next chance is Tuesday: file in by 6:00 AM, parts about 11:00 AM if Harold can staff L1. That is a second delivery, the day before your crew starts.

##### Where each job goes

| **Part**                   | **Qty** | **R7** | **Going to**         | **Cutting done**               | **On the truck**  |
|----------------------------|---------|--------|----------------------|--------------------------------|-------------------|
| HK-2207 Pivot node         | 28      | V1     | **V3**               | Sun 6:00 PM                    | Yes               |
| HK-2212 Drive plate        | 14      | V3     | **V1**               | Sun 6:50 PM                    | Yes               |
| HK-2218 Latch housing      | 10      | V1     | **V2**               | Sat 2:35 PM                    | Yes               |
| HK-2224 Trunnion           | 40      | H1     | H1                   | Mon 8:40 AM                    | Yes               |
| HK-2230 Louver rail        | 3       | V2     | V2                   | Sat 9:50 AM                    | Yes               |
| HK-2241 Fascia clip        | 120     | G1     | G1                   | Sat 10:15 AM \*                | Yes               |
| **HK-2235 Thrust bushing** | **30**  | **L1** | **Rev C not loaded** | **Sat 11:45 AM with new file** | **No, see above** |

\* 3:00 PM if the bushings run first. V1, V2, V3 and G1 are vertical mills, H1 is a horizontal mill, L1 is a lathe.

##### Why three jobs moved

- **Pivot node, V1 to V3.** The finish program is 1.56 million characters and V1 holds 262,144, so V1 would have to cut it straight off its serial line. At your F100 feed it needs about 3,000 characters a second and V1 gets about 870. The show face would cut at about F29. V1 also has 16 pallets for 28 parts. V3 holds the program on its own data server and has 32 pallets.

- **Drive plate, V3 to V1.** Both jobs on V3 take 100 hours and V3 has 88 before the truck. V1 has room for all 14.

- **Latch housing, V1 to V2.** Your program engraves serials with macro O9010. On V1 that number is our tool break check, used by every V1 job. On V2 it is free. Serials will be 0413 to 0422.

##### What could still change this

- V1, V3 and H1 cut unattended with the building locked Sunday and Monday. If one stops, we find out Tuesday.

- Their parts (28 nodes, 14 plates, 40 trunnions) still have to come off the pallets, and nobody is scheduled in before 6:00 AM Tuesday. I am settling that with Harold before I leave today. Until it is settled, the truck may have to wait while we unload.

- The trunnion hole pattern, O8100, has the same number as a program H1 is using until Saturday 9:05 AM. Harold loads yours about 9:50 AM, then starts the 40.

Everything I load is your R7 release, with no block edited and no program renumbered. The attached plan and package have every file and step.

Tamika
