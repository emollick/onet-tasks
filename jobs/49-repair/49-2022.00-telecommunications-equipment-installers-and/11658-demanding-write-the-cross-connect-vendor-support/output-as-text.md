# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Support\_Request\_Tessaline\_OCC-DCS-01.docx

[Open the file](output/1_Support_Request_Tessaline_OCC-DCS-01.docx) · Word document, 171 KB

[TABLE]

#### The trouble

Since November 17, 2026 the shelf clock has not followed either reference. Sync status says MODE=NORM with a reference selected, and no alarm stands. The five DS1s whose far end has its own clock (1-1, 1-2, 2-1, 2-2, 4-2) take controlled slips together. The three that take timing from the shelf (3-1, 3-2, 4-1) take none. It is still present: at the last reading, December 11 at 16:55 UTC, each of the five had 8 slips per 15 minutes, about 774 a day. No DS1 is down.

#### What we need from you

1.  Why the clock reports NORM and does not follow its reference, and whether this is known in R7.4.2 after a holdover.

2.  A way to get it following again, without a cold restart if there is one. We have not done TAP-114 step 9 (controller switch). We want to do it with you on the line.

3.  A revision D or later clock module, in exchange for CK3C-08812 under FN-26-031. We have no good spare.

#### Why we say it is the shelf clock

- **It began at a holdover.** On November 17 at 18:42:08 UTC the shelf lost both references and went to HOLDOVER. It selected REF-1 again at 18:56:33, MODE NORM. Slips were first counted that UTC day. There were none from November 10 to 16.

- **The correction word stopped.** The CLK-A word moved between 32,377 and 32,409 every day until then. All 337 hourly readings from November 17, 18:00 to December 1, 18:00 UTC are 32,400 (0x7E90).

- **Forced to REF-2, it still slipped against REF-2.** REF-2 is port 1-2. With the shelf forced to it for 51 minutes, port 1-2 itself took 14 slips per 15 minutes. A clock following 1-2 cannot do that.

- **Both references are good.** Our GPS timing supply and the carrier measured the same frequency. The shelf output measured 3.0 Hz lower. The slip count works out to 3.0 Hz too.

- **Two good-revision modules did the same.** CK3E-21440 and CK3E-21457 are both revision E, firmware 3.2.

#### Before you start

- **The active clock module is now a revision C, firmware 2.6** (CK3C-08812, fitted December 4, our only spare). FN-26-031 covers it, so it may explain the slips since December 4. It does not explain November 17 to December 4. Please do not close this case against the field notice.

- **We have not restarted the shelf, and do not want to as a first step.** A restart erases the clock history. Please tell us what you want captured first.

#### 1. Clock history and slip rate

(picture: Two charts on one time axis, November 10 to December 10, 2026 UTC. Top: CLK-A correction word varies daily until November 17, then is constant at 32,400. Bottom: slips per day on port 1-1, zero until November 17, rising to 202 on December 1, about 1,345 a day on module B, about 774 a day on the revision C spare.)

| **Active clock module**            | **Active (UTC)**             | **Slips per 15 min** | **Slips per day**          | **Shelf error**        |
|------------------------------------|------------------------------|----------------------|----------------------------|------------------------|
| CK3E-21440, rev E, FW 3.2 (slot A) | To Dec 2, 22:10              | 0.2 rising to 2.2    | 20 (Nov 18) to 202 (Dec 1) | 0.03 to 0.29 ppm slow  |
| CK3E-21457, rev E, FW 3.2 (slot B) | Dec 2, 22:10 to Dec 4, 21:31 | 14.0                 | 1,345                      | 1.95 ppm slow (3.0 Hz) |
| CK3C-08812, rev C, FW 2.6 (slot A) | Since Dec 4, 21:31           | 8.1                  | 774                        | 1.12 ppm fast (1.7 Hz) |

Each module runs at its own steady or slowly drifting rate, which is what we would expect from three free-running oscillators. One slip is 125 microseconds. Both gateways, timed from the carrier, counted exactly the same slips as the shelf over the same 24 hours (1,174 on December 2 to 3, 773 on December 10 to 11).

#### 2. What happened on November 17 (UTC)

| **Time** | **Event**                                                                                                                  |
|----------|----------------------------------------------------------------------------------------------------------------------------|
| 18:22:41 | REF-2 (DS1-1-2) disqualified. The carrier had severe errors on that DS1 from about 18:20. Separate trouble, see section 7. |
| 18:42:05 | Our Radio Shop took out output module 1 of the timing supply. BITS-1 lost. The supply itself stayed locked to GPS.         |
| 18:42:08 | NO QUALIFIED REFERENCE. CLK-A MODE HOLDOVER.                                                                               |
| 18:51:33 | BITS-1 good again. WTR 5 minutes.                                                                                          |
| 18:56:33 | REF-1 (BITS-1) selected. CLK-A MODE NORM. Trouble present from here on.                                                    |

Eight days earlier, on November 9, we pulled BITS-1 on R7.4.2. The shelf went to REF-2 and back with no holdover and no slips. So the November 17 event is the first holdover in the log since R7.4.2 was loaded. On December 1 and 3 the shelf went to REF-2 and back four more times. The slips did not stop.

#### 3. Changes in the 30 days before

- November 8: software R7.2.5 to R7.4.2 (CHG-26-1098). R7.4.2 active and controller switched A to B at 09:31:02 UTC.

- November 17: timing supply output module 1 changed, outputs off from 18:42:05 to 18:51:31 UTC.

- We have no record of any other change.

#### 4. Clock and controller modules in the shelf now

| **Slot** | **Part**  | **Serial** | **Rev** | **Release / FW** | **Role**                                     |
|----------|-----------|------------|---------|------------------|----------------------------------------------|
| CTLR-A   | 3310-CTL2 | CT2H-07719 | H       | R7.4.2           | Standby                                      |
| CTLR-B   | 3310-CTL2 | CT2H-07754 | H       | R7.4.2           | Active since Nov 8                           |
| CLK-A    | 3310-CLK3 | CK3C-08812 | C       | 2.6              | **Active** since Dec 4. Covered by FN-26-031 |
| CLK-B    | 3310-CLK3 | CK3E-21457 | E       | 3.2              | Standby                                      |

The original CLK-A, CK3E-21440 (rev E, FW 3.2), is out of the shelf. We are holding it here for you and will not return it for repair, because your depot erases modules on arrival. The slot 2 DS1 card was also changed, on December 3: DQF-118816 out, DQF-120455 in.

#### 5. TAP-114 steps

| **Step**               | **Done (UTC)**        | **Result**                                                                                                     | **Note**                                                                   |
|------------------------|-----------------------|----------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| 1 Timing supply        | Dec 11, 17:31         | Good. Locked to GPS, no holdover in 90 days, output 1 on, no alarms.                                           | Pellworth report attached.                                                 |
| 2 Status, alarms, PM   | Nov 30, Dec 3, Dec 11 | NORM, REF-1, both references QUAL. No alarms. Slips on five ports. No line code violations (CV-L) on any port. | Errored seconds on four of the five are the slips. 1-2 also has section 7. |
| 3 BITS cable           | Dec 1, 19:12          | Replaced. Terminations checked. No change.                                                                     | Shield ground check not recorded.                                          |
| 4 Other BITS output    | Dec 1, 19:34 to 20:22 | Output 1 to output 2. No change.                                                                               | Both are on output module 1.                                               |
| 5 Force to REF-2       | Dec 3, 22:45 to 23:36 | NORM on REF-2. 14 to 15 slips per 15 minutes on all five, in both full intervals.                              | Released to AUTO.                                                          |
| 6 Standby clock module | Dec 2, 22:10          | CLK-B active, NORM. Slips rose from 2 to 14 per 15 minutes.                                                    | Left on until Dec 4, 21:31.                                                |
| 7 Replace clock module | Dec 4, 21:31          | Slips fell to 8 per 15 minutes and reversed, SLIP-OVF to SLIP-UNF.                                             | Spare is rev C. **Does not count as a valid step 7.**                      |
| 8 Output frequency     | Dec 3, 22:06 to 22:27 | Carrier 1,544,003.1 Hz. Timing supply 1,544,003.1 Hz. Shelf (3-1) 1,544,000.1 Hz.                              | Test set on its internal clock. Only the 3.0 Hz difference counts.         |
| 9 Standby controller   | **Not done**          |                                                                                                                | Want to do it with you.                                                    |
| 10 Cold restart        | **Not done**          |                                                                                                                | Held back on purpose.                                                      |

Other checks: the DS1 card in slot 2 was replaced with no change. A 30-minute loopback test on 2-1 ran clean, but a loopback returns the test set its own timing, so it says nothing about the shelf clock.

#### 6. What we do not know

- Why the clock stopped following. A fault shared by both modules, such as the controller or R7.4.2, fits what we see. We have not proved it.

- Whether the correction word is also stuck on CLK-B and on the revision C module. The only record is from December 1, for CK3E-21440.

- Whether a controller switch or a restart would clear it.

- The exact minute of the first slip. Our 15-minute records start November 27.

#### 7. Separate trouble on DS1-1-2

This carrier DS1 (71/HCGS/104517//SCT) had bursts of path errors on November 17 and 23 and December 5 and 9, of 54 to 90 minutes each. REF-2 was disqualified in each one. We are reporting these to the carrier. They are not the steady slips, which run at the same rate on all five ports with or without a burst.

#### 8. Effect on service

63 of the 69 cross-connected circuits use a slipping port. Reported so far: clicks on the fire dispatch ringdown and a platform emergency telephone, failed elevator phone modem tests, a fire and intrusion dialer missing check-ins, lost fax pages, and 24 to 30 traction power RTU communication alarms a day against a normal 0 or 1. Calls stay up and RTUs recover on the next poll or the one after.

#### 9. Working with us

- **Work that does not affect service:** any time in contact hours above. A qualified person will be at the shelf if you call ahead.

- **Work that affects service:** 01:00 to 03:00 Pacific, with an approved change. No window is booked yet. Tell us what you need and we will request it.

- **A question on relief:** may we put CK3E-21440 back in slot A while you work? It slipped 202 times on December 1, and was rising by about 14 a day each day. The module in there now slips 774 times a day. We will not do it unless you agree.

#### 10. Files sent with this request

| **File**                                 | **What it is**                                                                                                                                                                                        |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| dcs_diag_collect_2026-12-14_redacted.txt | **Current DIAG COLLECT**, with the modules now in the shelf. Taken December 14, 2026 at \[hh:mm\] UTC.                                                                                                |
| 2_Supporting_Workbook_OCC-DCS-01.xlsx    | Timeline in UTC, slip calculations, tests, tickets.                                                                                                                                                   |
| 3_Files_for_Tessaline_OCC-DCS-01.zip     | Event log, 15-minute and daily PM (CSV), TL1 sessions, gateway captures, timing supply report, and the December 1 DIAG COLLECT with the original modules. A README lists each file and its time zone. |

Passwords, keys and community names are replaced with \[REDACTED\] in all files. Nothing else was changed.

## 2\_Supporting\_Workbook\_OCC-DCS-01.xlsx

[Open the file](output/2_Supporting_Workbook_OCC-DCS-01.xlsx) · Excel workbook, 55 KB

**Sheet: Read first**

| OCC-DCS-01 controlled slips: supporting workbook |   |
|---|---|
| Salish Regional Transit. Goes with the support request to Tessaline Networks dated December 14, 2026. Data through December 11, 2026, 17:00 UTC. |   |
| What it shows |   |
| Finding | The TX-3310 shelf clock has not followed either reference since the holdover of November 17, 18:42 to 18:56 UTC. Synchronization status still reads MODE=NORM. |
| Ports | The five T1s whose far end has its own clock slip together, at the same rate: 1-1, 1-2, 2-1, 2-2, 4-2. The three that take timing from the shelf do not: 3-1, 3-2, 4-1. |
| Rate now | About 8 slips per 15 minutes on each of the five ports, 774 a day. The shelf is running about 1.1 parts per million fast. |
| Clock module now | CLK-A is now CK3C-08812, revision C, firmware 2.6. Field Notice FN-26-031 says that module may not lock under R7.4. It explains the rate since December 4. It does not explain November 17 to December 4, when both modules were revision E, firmware 3.2. |
| Not the same trouble | T1 1-2 also had four bursts of errors from the SCT side. Those are a separate trouble, for SCT. See the sheet "SCT T1 1-2". |
| Sheets |   |
| Timeline | Everything in order, in UTC. |
| Slip numbers | Slips turned into clock error, and two independent checks on the answer. |
| Slips by day | Daily count for every port, with a chart. |
| Clock word | The correction word of the original CLK-A, hourly, with a chart. This is where it stops moving. |
| Tests | Each test, what it shows and what it does not. |
| Tickets | All 23 tickets from November 10 to December 9, sorted into this trouble, SCT trouble, our own work, or unrelated. |
| SCT T1 1-2 | The four error bursts on circuit 71/HCGS/104517//SCT. |
| How to read it |   |
| Time | UTC is the working time zone. The shelf, its PM files and the timing supply all log in UTC. Pacific Standard Time is UTC minus 8 hours; where a Pacific column appears it is the same moment, worked out from the UTC column. |
| Blue numbers | Typed in from the source files. Black numbers are formulas. |
| Slip | One controlled slip is one DS1 frame: 193 bits, or 125 microseconds. |
| Direction | SLIP-OVF: bits arrive faster than the shelf reads them, so the shelf is slow. SLIP-UNF: the shelf is fast. |

**Sheet: Timeline**

| Timeline |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One time zone: UTC. The Pacific column is the same moment (UTC minus 8 h). Shaded rows are where the trouble began. |   |   |   |   |   |   |
| # | UTC | Pacific (PST) | Area | What happened | What it tells us | Source |
| 1 | 2026-11-08 09:31 | 2026-11-08 01:31 | Change | Release R7.4.2 made active; controller switched A to B. Upgrade from R7.2.5, CHG-26-1098. | Nine days before the trouble. No slips after it until Nov 17. | dcs\_event\_log, SEQ 5 |
| 2 | 2026-11-09 11:05 | 2026-11-09 03:05 | Test | Upgrade check: BITS-1 pulled. Shelf went to REF-2, then back to REF-1 at 11:22:31. | Switching between two good references worked on R7.4.2. The shelf did not go into holdover in this check. | dcs\_event\_log, SEQ 12 to 15; site workbook |
| 3 | 2026-11-10 | 2026-11-09 16:00 | Shelf clock | First day in the daily PM export. No slips on any port through Nov 16. | Clean baseline on R7.4.2. | dcs\_pm\_daily |
| 4 | 2026-11-17 18:20 | 2026-11-17 10:20 | SCT T1 1-2 | Severely errored seconds on port 1-2. REF-2 disqualified at 18:22:41. | SCT trouble, burst 1 of 4. It took away the second reference. | dcs\_event\_log, SEQ 36, 37 |
| 5 | 2026-11-17 18:42 | 2026-11-17 10:42 | Timing supply | Radio Shop removed output module 1 in the Pellworth. Outputs 1 to 4 off, including BITS-1. | Planned radio work. The unit itself stayed locked to GPS. | pellworth\_status\_report; Radio Shop email |
| 6 | 2026-11-17 18:42 | 2026-11-17 10:42 | Shelf clock | NO QUALIFIED REFERENCE. CLK-A to HOLDOVER. | Both references gone at once. First holdover in the log on R7.4.2. | dcs\_event\_log, SEQ 40 |
| 7 | 2026-11-17 18:51 | 2026-11-17 10:51 | Timing supply | Output module 1 back in. Outputs on. Shelf saw BITS-1 clear at 18:51:33. | Reference was good again after about 9.5 minutes. | pellworth\_status\_report; dcs\_event\_log, SEQ 42 |
| 8 | 2026-11-17 18:56 | 2026-11-17 10:56 | Shelf clock | REF-1 (BITS-1) selected, CLK-A MODE NORM. | Status says normal. The correction word never moves again (0x7E90 in every reading to Dec 1 18:00). | dcs\_event\_log, SEQ 43; dcs\_diag\_collect sec. 4 |
| 9 | 2026-11-17 19:14 | 2026-11-17 11:14 | SCT T1 1-2 | REF-2 qualified again. | End of SCT burst 1. | dcs\_event\_log, SEQ 45 |
| 10 | 2026-11-18 | 2026-11-17 16:00 | Shelf clock | First full day of slips: 20 on each of the five ports. | Two slips were counted on Nov 17 (UTC). The exact minute of the first is not known: 15-minute records start Nov 27. | dcs\_pm\_daily |
| 11 | 2026-11-20 15:40 | 2026-11-20 07:40 | Service | First ticket that fits this trouble: Rainier Vista dialer missed two overnight check-ins. | Ten days before the master ticket. | Ticket TT-26-08817 |
| 12 | 2026-11-23 13:32 | 2026-11-23 05:32 | SCT T1 1-2 | Error burst on 1-2. REF-2 out until 14:51:20. | SCT burst 2 of 4. REF-1 stayed good, so no holdover. | dcs\_event\_log, SEQ 60 to 66 |
| 13 | 2026-11-30 19:56 | 2026-11-30 11:56 | Service | OMF Stores fax losing pages. Master ticket opened. | 185 slips a day by now, about one every 8 minutes. | Ticket TT-26-08871 |
| 14 | 2026-11-30 21:20 | 2026-11-30 13:20 | Test | First look at PM: slips on 1-1, 1-2, 2-1, 2-2, 4-2. No alarms, sync status NORM. | The five ports are the ones with their own clock at the far end. | Site log (kept on site) |
| 15 | 2026-12-01 18:06 | 2026-12-01 10:06 | Test | DIAG COLLECT taken. | Holds the only record of the CLK-A correction word. Original clock modules. | dcs\_diag\_collect |
| 16 | 2026-12-01 19:12 | 2026-12-01 11:12 | Test | BITS cable replaced. BITS-1 off until 19:15:52; shelf used REF-2 meanwhile. Back on REF-1 at 19:20:52. | No change in slips. Not the cable. The shelf changed reference and still did not follow. | dcs\_event\_log, SEQ 93 to 96; Site log (kept on site) |
| 17 | 2026-12-01 19:34 | 2026-12-01 11:34 | Test | BITS feed moved to Pellworth output 2. | No change in slips. Outputs 1 and 2 are on the same output module. | dcs\_event\_log, SEQ 97 to 100; pellworth\_status\_report |
| 18 | 2026-12-01 20:22 | 2026-12-01 12:22 | Test | BITS feed moved back to output 1. | No change. | dcs\_event\_log, SEQ 101 to 104; pellworth\_status\_report |
| 19 | 2026-12-02 22:10 | 2026-12-02 14:10 | Test | Switched to CLK-B (CK3E-21457, rev E, FW 3.2). MODE NORM, REF-1. | Slips went from about 2 to 14 per 15 minutes. The second module does not follow the reference either. | dcs\_event\_log, SEQ 109; dcs\_pm\_15min |
| 20 | 2026-12-02 22:11 | 2026-12-02 14:11 | Shelf clock | First slip threshold alert (T-CSS-P, 4 in 15 minutes). | The shelf gave no slip alert for 15 days: the rate was under 4 per 15 minutes and the daily threshold is off. | dcs\_event\_log, SEQ 111; dcs\_tl1\_session |
| 21 | 2026-12-03 01:05 | 2026-12-02 17:05 | Service | SCADA alarm screen flooded with comm fail alarms. | Follows the jump to 14 per 15 minutes. | Ticket TT-26-08893 |
| 22 | 2026-12-03 18:40 | 2026-12-03 10:40 | Test | GW-OCC checked: no slips on its SCT line, 1,174 in 24 h on the tie to the shelf. | The gateway and SCT agree. The shelf counted the same 1,174 over the same 24 hours. | gateway\_t1\_captures |
| 23 | 2026-12-03 19:06 | 2026-12-03 11:06 | Test | DS1 card in slot 2 replaced. 2-1 and 2-2 down until 19:10:04. | No change in slips. Not the card. OCC to OMF calls dropped during the change. | dcs\_event\_log, SEQ 540 to 547 |
| 24 | 2026-12-03 22:06 | 2026-12-03 14:06 | Test | Frequency check, 22:06 to 22:27: SCT 1,544,003.1 Hz, Pellworth output 1 1,544,003.1 Hz, shelf output 3-1 1,544,000.1 Hz. | SCT and Pellworth agree. The shelf is 3.0 Hz slow against both. Only the differences count: the test set was on its own oscillator. | Site log (kept on site) |
| 25 | 2026-12-03 22:45 | 2026-12-03 14:45 | Test | Shelf forced to REF-2 (port 1-2). MODE NORM, CURREF REF-2. | 14 slips per 15 minutes on all five, including 1-2 itself. The clock was not following REF-2. | dcs\_event\_log, SEQ 618; dcs\_tl1\_session |
| 26 | 2026-12-03 23:36 | 2026-12-03 15:36 | Test | Forced switch released. Back to REF-1. | Forced for 51 minutes, including two full 15-minute intervals. | dcs\_event\_log, SEQ 639 |
| 27 | 2026-12-04 21:19 | 2026-12-04 13:19 | Change | Original CLK-A (CK3E-21440) removed. Spare CK3C-08812, rev C, FW 2.6, fitted at 21:23:15. | It was the only spare clock module on hand. FN-26-031 lists it as affected. | dcs\_event\_log, SEQ 1079, 1080; spares list |
| 28 | 2026-12-04 21:31 | 2026-12-04 13:31 | Test | Switched to the spare in slot A. MODE NORM, REF-1. | Slips went from 14 to 8 per 15 minutes and changed direction: the shelf is now fast. A different error, not a partial repair. | dcs\_event\_log, SEQ 1082; dcs\_pm\_15min |
| 29 | 2026-12-05 15:49 | 2026-12-05 07:49 | SCT T1 1-2 | Error burst on 1-2. REF-2 out until 17:19:20. | SCT burst 3 of 4. | dcs\_event\_log, SEQ 1454 to 1491 |
| 30 | 2026-12-09 12:58 | 2026-12-09 04:58 | SCT T1 1-2 | Error burst on 1-2. REF-2 out until 14:00:20. | SCT burst 4 of 4. | dcs\_event\_log, SEQ 3338 to 3364 |
| 31 | 2026-12-11 16:20 | 2026-12-11 08:20 | Test | GW-OCC checked: no slips on its SCT line, 773 in 24 h on the tie. GW-OMF at 16:31:05: the same. | Both gateways agree with the shelf count, and both now delete frames instead of repeating them. | gateway\_t1\_captures |
| 32 | 2026-12-11 16:54 | 2026-12-11 08:54 | Shelf clock | Status: CLK-A active, MODE NORM, REF-1. No standing alarms. 8 slips in the 16:30 interval on all five ports. | Trouble present. Last status reading we have. | dcs\_tl1\_session |
| 33 | 2026-12-11 17:31 | 2026-12-11 09:31 | Timing supply | Pellworth report: locked to GPS, no holdover in 90 days, no alarms, all outputs on. | The office timing supply is good. | pellworth\_status\_report |

**Sheet: Slip numbers**

| Slip numbers |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Slips per interval turned into the frequency error of the shelf clock. |   |   |   |   |   |   |   |   |   |   |   |
| Constants |   |   |   |   |   |   |   |   |   |   |   |
| Seconds in one slip (one frame) | 0.0001 |   |   |   |   |   |   |   |   |   |   |
| DS1 rate, bits per second | 1544000 |   |   |   |   |   |   |   |   |   |   |
| Frequency error = slips x 0.000125 / seconds counted. Hertz = that x 1,544,000. Full intervals only, so the interval in which a module was switched is left out. |   |   |   |   |   |   |   |   |   |   |   |
| A. Shelf clock error by clock module |   |   |   |   |   |   |   |   |   |   |   |
| Active clock module | Port counted | From (UTC) | To (UTC) | Slips | Hours | Slips per 15 min | Slips per day | Seconds between slips | Error, ppm | Error, Hz at DS1 | Shelf runs |
| CLK-A original, CK3E-21440, rev E, FW 3.2: first full day | 1-1 | 2026-11-18 | 2026-11-19 | 20 | 24 | 0.2083 | 20 | 4320 | -0.0289 | -0.0447 | Slow (SLIP-OVF) |
| Same module: day the master ticket opened | 1-1 | 2026-11-30 | 2026-12-01 | 185 | 24 | 1.9271 | 185 | 467.027 | -0.2677 | -0.4133 | Slow (SLIP-OVF) |
| Same module: last full day | 1-1 | 2026-12-01 | 2026-12-02 | 202 | 24 | 2.1042 | 202 | 427.723 | -0.2922 | -0.4512 | Slow (SLIP-OVF) |
| CLK-B, CK3E-21457, rev E, FW 3.2: whole time active | 1-1 | 2026-12-02 22:15 | 2026-12-04 21:30 | 2648 | 47.25 | 14.0106 | 1345.02 | 64.2372 | -1.9459 | -3.0045 | Slow (SLIP-OVF) |
| Same module: forced to REF-2, full intervals. Port 1-2 is REF-2 | 1-2 | 2026-12-03 23:00 | 2026-12-03 23:30 | 28 | 0.5 | 14 | 1344 | 64.2857 | -1.9444 | -3.0022 | Slow (SLIP-OVF) |
| Spare in slot A, CK3C-08812, rev C, FW 2.6: Dec 4 to Dec 11 | 1-1 | 2026-12-04 21:45 | 2026-12-11 17:00 | 5265 | 163.25 | 8.0628 | 774.028 | 111.624 | 1.1198 | 1.729 | Fast (SLIP-UNF) |
| The original CLK-A drifted: from 20 slips a day on Nov 18 to 202 on Dec 1, close to a straight line, about 14 more each day. CLK-B and the spare each hold a steady rate. Three modules, three different errors: each is running at its own free speed. |   |   |   |   |   |   |   |   |   |   |   |
| B. Check against the frequency measurements of December 3, 22:06 to 22:27 UTC (CLK-B active) |   |   |   |   |   |   |   |   |   |   |   |
| Point measured | Reading, Hz | Against Pellworth output 1, Hz | Comment |   |   |   |   |   |   |   |   |
| Pellworth output 1 (BITS feed), 22:15 | 1,544,003.10 | 0 | Locked to GPS within 2.1E-13, so this is the true 1,544,000.0. It reads 3.1 high because the test set ran on its own oscillator, which is about 2 ppm low. |   |   |   |   |   |   |   |   |
| 1-1, incoming from SCT, 22:06 | 1,544,003.10 | 0 | Same as the Pellworth. |   |   |   |   |   |   |   |   |
| 3-1, outgoing from the shelf, 22:27 | 1,544,000.10 | -3 | This is the one that is off. It looks exact only because of the test set error. |   |   |   |   |   |   |   |   |
| From slips, table A, CLK-B |   | -3.0045 | Two separate methods give the same answer. |   |   |   |   |   |   |   |   |
| C. Check against the gateways: same 24 hours, counted at the other end of the cable |   |   |   |   |   |   |   |   |   |   |   |
| Gateway and port | Shelf port | 24 h from (UTC) | 24 h to (UTC) | Gateway count | Shelf count | Difference | Gateway buffer |   |   |   |   |
| GW-OCC T1 0/1, Dec 3 | 2-1 | 2026-12-02 18:30 | 2026-12-03 18:30 | 1174 | 1174 | 0 | Frames repeated: the shelf was slow |   |   |   |   |
| GW-OCC T1 0/1, Dec 11 | 2-1 | 2026-12-10 16:15 | 2026-12-11 16:15 | 773 | 773 | 0 | Frames deleted: the shelf is fast |   |   |   |   |
| GW-OMF T1 0/1, Dec 11 | 2-2 | 2026-12-10 16:30 | 2026-12-11 16:30 | 773 | 773 | 0 | Frames deleted: the shelf is fast |   |   |   |   |
| Both gateways take their clock from SCT and show no slips on their SCT lines in the same 24 hours. |   |   |   |   |   |   |   |   |   |   |   |
| D. Which T1s slip, and why |   |   |   |   |   |   |   |   |   |   |   |
| Far end | Shelf port | Far-end clock | Circuit | Slips, Dec 10 | Slips? | Reason |   |   |   |   |   |
| Sound &amp; Cascade Telephone (SCT) | 1-1 | SCT network | 71/HCGS/104482//SCT | 773 | Yes | Far end has its own good clock, so it shows the shelf clock error. |   |   |   |   |   |
| SCT, bus bases. Also REF-2 | 1-2 | SCT network | 71/HCGS/104517//SCT | 773 | Yes | Far end has its own good clock, so it shows the shelf clock error. |   |   |   |   |   |
| Kelwood gateway GW-OCC | 2-1 | SCT, by its own PRI | House cable | 773 | Yes | Far end has its own good clock, so it shows the shelf clock error. |   |   |   |   |   |
| Kelwood gateway GW-OMF | 2-2 | SCT, by its own PRI | Agency fiber | 774 | Yes | Far end has its own good clock, so it shows the shelf clock error. |   |   |   |   |   |
| Station channel bank, north | 3-1 | Follows the shelf | Agency fiber | 0 | No | Far end copies the shelf clock, error and all, so nothing slips. |   |   |   |   |   |
| Station channel bank, south | 3-2 | Follows the shelf | Agency fiber | 0 | No | Far end copies the shelf clock, error and all, so nothing slips. |   |   |   |   |   |
| Traction power RTU channel bank | 4-1 | Follows the shelf | Agency fiber | 0 | No | Far end copies the shelf clock, error and all, so nothing slips. |   |   |   |   |   |
| Radio mux, service T1-2 | 4-2 | Pellworth output 5 | House cable | 773 | Yes | Far end has its own good clock, so it shows the shelf clock error. |   |   |   |   |   |
| 63 of the 69 cross-connected circuits pass through at least one of the five slipping ports. The other six (HOT-01 to HOT-04, PWR-PH-01, PWR-PH-02) do not. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Slips by day**

| Slips by day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Controlled slips (CSS-P) per UTC day, from dcs\_pm\_daily. Clock error is worked out from port 1-1. |   |   |   |   |   |   |   |   |   |   |   |
| UTC day | 1-1 | 1-2 | 2-1 | 2-2 | 3-1 | 3-2 | 4-1 | 4-2 | Active clock module | Shelf error, ppm | RTU comm fail alarms a day, 12 sites |
| 2026-11-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CK3E-21440 (A, rev E) | 0 | 0 to 1 |
| 2026-11-17 | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 2 | CK3E-21440 (A, rev E) | -0.0029 | 0 to 1 |
| 2026-11-18 | 20 | 20 | 20 | 20 | 0 | 0 | 0 | 20 | CK3E-21440 (A, rev E) | -0.0289 |   |
| 2026-11-19 | 33 | 33 | 33 | 33 | 0 | 0 | 0 | 33 | CK3E-21440 (A, rev E) | -0.0477 |   |
| 2026-11-20 | 46 | 45 | 46 | 46 | 0 | 0 | 0 | 45 | CK3E-21440 (A, rev E) | -0.0666 |   |
| 2026-11-21 | 57 | 58 | 57 | 57 | 0 | 0 | 0 | 57 | CK3E-21440 (A, rev E) | -0.0825 |   |
| 2026-11-22 | 75 | 74 | 75 | 75 | 0 | 0 | 0 | 75 | CK3E-21440 (A, rev E) | -0.1085 |   |
| 2026-11-23 | 90 | 91 | 90 | 90 | 0 | 0 | 0 | 91 | CK3E-21440 (A, rev E) | -0.1302 |   |
| 2026-11-24 | 108 | 108 | 108 | 108 | 0 | 0 | 0 | 108 | CK3E-21440 (A, rev E) | -0.1562 |   |
| 2026-11-25 | 117 | 116 | 116 | 117 | 0 | 0 | 0 | 116 | CK3E-21440 (A, rev E) | -0.1693 |   |
| 2026-11-26 | 135 | 135 | 136 | 135 | 0 | 0 | 0 | 135 | CK3E-21440 (A, rev E) | -0.1953 | 3 to 5 |
| 2026-11-27 | 143 | 144 | 143 | 143 | 0 | 0 | 0 | 144 | CK3E-21440 (A, rev E) | -0.2069 |   |
| 2026-11-28 | 158 | 158 | 158 | 158 | 0 | 0 | 0 | 158 | CK3E-21440 (A, rev E) | -0.2286 |   |
| 2026-11-29 | 174 | 173 | 173 | 174 | 0 | 0 | 0 | 173 | CK3E-21440 (A, rev E) | -0.2517 |   |
| 2026-11-30 | 185 | 186 | 186 | 185 | 0 | 0 | 0 | 186 | CK3E-21440 (A, rev E) | -0.2677 |   |
| 2026-12-01 | 202 | 201 | 202 | 202 | 0 | 0 | 0 | 201 | CK3E-21440 (A, rev E) | -0.2922 |   |
| 2026-12-02 | 299 | 300 | 299 | 299 | 0 | 0 | 0 | 300 | A to B at 22:10 | module changed |   |
| 2026-12-03 | 1346 | 1346 | 1346 | 1346 | 0 | 0 | 0 | 1345 | CK3E-21457 (B, rev E) | -1.9473 | 47 |
| 2026-12-04 | 1282 | 1282 | 1282 | 1282 | 0 | 0 | 0 | 1283 | B to spare at 21:31 | module changed |   |
| 2026-12-05 | 775 | 776 | 775 | 775 | 0 | 0 | 0 | 776 | CK3C-08812 (A, rev C) | 1.1212 | 24 to 30 |
| 2026-12-06 | 775 | 774 | 775 | 775 | 0 | 0 | 0 | 774 | CK3C-08812 (A, rev C) | 1.1212 | 24 to 30 |
| 2026-12-07 | 776 | 776 | 776 | 776 | 0 | 0 | 0 | 776 | CK3C-08812 (A, rev C) | 1.1227 | 24 to 30 |
| 2026-12-08 | 773 | 774 | 773 | 773 | 0 | 0 | 0 | 774 | CK3C-08812 (A, rev C) | 1.1183 | 24 to 30 |
| 2026-12-09 | 774 | 773 | 774 | 773 | 0 | 0 | 0 | 773 | CK3C-08812 (A, rev C) | 1.1198 | 24 to 30 |
| 2026-12-10 | 773 | 773 | 773 | 774 | 0 | 0 | 0 | 773 | CK3C-08812 (A, rev C) | 1.1183 | 24 to 30 |
| RTU alarm counts are from our SCADA engineer, for the dates he gave. Blank means no figure. His days are taken to be Pacific days. The alarms rise and fall with the slip rate. |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Clock word**

| Clock word |   |   |   |   |   |
|---|---|---|---|---|---|
| CLK-A oscillator correction word, original module CK3E-21440. From dcs\_diag\_collect\_2026-12-01, section 4. |   |   |   |   |   |
| UTC | Hex | Decimal |   | Before | After |
| 2026-11-10 23:00 | 0x7E86 | 32390 | Readings | 163 | 337 |
| 2026-11-11 | 0x7E87 | 32391 | Lowest | 32377 | 32400 |
| 2026-11-11 01:00 | 0x7E85 | 32389 | Highest | 32409 | 32400 |
| 2026-11-11 02:00 | 0x7E84 | 32388 | Split at the reading of |   | 2026-11-17 18:00 |
| 2026-11-11 03:00 | 0x7E87 | 32391 |   |   |   |
| 2026-11-11 04:00 | 0x7E7D | 32381 | A clock that follows a reference keeps adjusting. This one moved up and down every day with room temperature until November 17. The holdover started at 18:42 UTC. The 18:00 reading and every one after it are the same, 32,400. |   |   |
| 2026-11-11 05:00 | 0x7E80 | 32384 | Room temperature still swung between 22.0 and 29.5 C in the last week of the record, so a working clock would have kept moving. |   |   |
| 2026-11-11 06:00 | 0x7E7F | 32383 | There is no such record for CLK-B, or for the spare now in slot A. |   |   |
| 2026-11-11 07:00 | 0x7E85 | 32389 |   |   |   |
| 2026-11-11 08:00 | 0x7E8B | 32395 |   |   |   |
| 2026-11-11 09:00 | 0x7E8A | 32394 |   |   |   |
| 2026-11-11 10:00 | 0x7E8E | 32398 |   |   |   |
| 2026-11-11 11:00 | 0x7E88 | 32392 |   |   |   |
| 2026-11-11 12:00 | 0x7E91 | 32401 |   |   |   |
| 2026-11-11 13:00 | 0x7E8F | 32399 |   |   |   |
| 2026-11-11 14:00 | 0x7E99 | 32409 |   |   |   |
| 2026-11-11 15:00 | 0x7E96 | 32406 |   |   |   |
| 2026-11-11 16:00 | 0x7E96 | 32406 |   |   |   |
| 2026-11-11 17:00 | 0x7E92 | 32402 |   |   |   |
| 2026-11-11 18:00 | 0x7E92 | 32402 |   |   |   |
| 2026-11-11 19:00 | 0x7E91 | 32401 |   |   |   |
| 2026-11-11 20:00 | 0x7E8B | 32395 |   |   |   |
| 2026-11-11 21:00 | 0x7E88 | 32392 |   |   |   |
| 2026-11-11 22:00 | 0x7E87 | 32391 |   |   |   |
| 2026-11-11 23:00 | 0x7E83 | 32387 |   |   |   |
| 2026-11-12 | 0x7E82 | 32386 |   |   |   |
| 2026-11-12 01:00 | 0x7E81 | 32385 |   |   |   |
| 2026-11-12 02:00 | 0x7E7F | 32383 |   |   |   |
| 2026-11-12 03:00 | 0x7E84 | 32388 |   |   |   |
| 2026-11-12 04:00 | 0x7E7C | 32380 |   |   |   |
| 2026-11-12 05:00 | 0x7E85 | 32389 |   |   |   |
| 2026-11-12 06:00 | 0x7E82 | 32386 |   |   |   |
| 2026-11-12 07:00 | 0x7E84 | 32388 |   |   |   |
| 2026-11-12 08:00 | 0x7E83 | 32387 |   |   |   |
| 2026-11-12 09:00 | 0x7E8A | 32394 |   |   |   |
| 2026-11-12 10:00 | 0x7E8B | 32395 |   |   |   |
| 2026-11-12 11:00 | 0x7E8F | 32399 |   |   |   |
| 2026-11-12 12:00 | 0x7E8F | 32399 |   |   |   |
| 2026-11-12 13:00 | 0x7E92 | 32402 |   |   |   |
| 2026-11-12 14:00 | 0x7E99 | 32409 |   |   |   |
| 2026-11-12 15:00 | 0x7E94 | 32404 |   |   |   |
| 2026-11-12 16:00 | 0x7E91 | 32401 |   |   |   |
| 2026-11-12 17:00 | 0x7E95 | 32405 |   |   |   |
| 2026-11-12 18:00 | 0x7E90 | 32400 |   |   |   |
| 2026-11-12 19:00 | 0x7E90 | 32400 |   |   |   |
| 2026-11-12 20:00 | 0x7E8E | 32398 |   |   |   |
| 2026-11-12 21:00 | 0x7E89 | 32393 |   |   |   |
| 2026-11-12 22:00 | 0x7E81 | 32385 |   |   |   |
| 2026-11-12 23:00 | 0x7E84 | 32388 |   |   |   |
| 2026-11-13 | 0x7E85 | 32389 |   |   |   |
| 2026-11-13 01:00 | 0x7E81 | 32385 |   |   |   |
| 2026-11-13 02:00 | 0x7E83 | 32387 |   |   |   |
| 2026-11-13 03:00 | 0x7E84 | 32388 |   |   |   |
| 2026-11-13 04:00 | 0x7E7F | 32383 |   |   |   |
| 2026-11-13 05:00 | 0x7E86 | 32390 |   |   |   |
| 2026-11-13 06:00 | 0x7E89 | 32393 |   |   |   |
| 2026-11-13 07:00 | 0x7E89 | 32393 |   |   |   |

… (443 more rows in the original file)

(1 chart on this sheet)

**Sheet: Tests**

| Tests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| What was done, in order, and what each result can and cannot tell us. TAP is Tessaline procedure TAP-114. Times are UTC. |   |   |   |   |   |   |
| # | When (UTC) | TAP step | Test | Result | What it shows | What it does not show |
| 1 | Nov 9, 11:05 | None | Upgrade check on R7.4.2: BITS-1 pulled, shelf to REF-2 and back. | Normal. No slips in the days after. | The shelf could change between two good references on R7.4.2. | Recovery from holdover. It was not tested. |
| 2 | Nov 30, 21:20 | 2 | DS1 PM, alarms and sync status read. | Slips on five ports. ES-P up by the same count. No line or path errors to match (CV-L zero). No alarms. MODE NORM. | A clock difference, not a line fault. The errored seconds are the slips themselves. | That the clock is healthy. MODE=NORM has been shown wrong by the other tests. |
| 3 | Dec 1, 19:12 | 3 | BITS cable replaced. Terminations checked with a meter. | No change, 2 slips per 15 minutes. | Not the BITS cable. | Whether the shield ground was checked. The log does not say. |
| 4 | Dec 1, 19:34 to 20:22 | 4 | BITS feed moved from Pellworth output 1 to output 2, then back. | No change over 48 minutes. | Not output 1 alone. | Anything about output module 1 as a whole: both outputs are on it. The frequency check and the Pellworth report cover that. |
| 5 | Dec 1, time not recorded | None | 30-minute bit error test toward port 2-1, line loopback at the shelf, test set on its internal clock. | No errors, no slips. | The cable and port 2-1 carry bits cleanly. | Anything about the shelf clock. In a loopback the test set gets its own timing back, so it cannot see a slip. Also, the shelf log and PM show no break on 2-1 that day, so we cannot place the test in time. |
| 6 | Dec 2, 22:10 | 6 | Switched to standby clock module CLK-B, CK3E-21457, rev E, FW 3.2. | MODE NORM at once. Slips up from 2 to 14 per 15 minutes, steady for 47 hours. | A second good-revision module does not follow the reference either. Points to something the two modules share. | Which shared part: controller, software or backplane. |
| 7 | Dec 3, 18:40 | None | Gateway GW-OCC checked. | No slips on its SCT line. 1,174 in 24 h on the tie. | The gateway and SCT are in step. The shelf is not. | GW-OMF was not captured that day. It was on Dec 11, with the same result. |
| 8 | Dec 3, 19:06 | None | DS1 card in slot 2 replaced (DQF-118816 out, DQF-120455 in). | No change. Ties down 4 minutes. | Not the slot 2 card. | Nothing about the clock. |
| 9 | Dec 3, 22:06 to 22:27 | 8 | Frequency measured on SCT 1-1 incoming, Pellworth output 1, and shelf output 3-1. | 1,544,003.1, 1,544,003.1 and 1,544,000.1 Hz. | SCT and the Pellworth agree. The shelf is 3.0 Hz (1.9 ppm) slow against both, the same as the slip count gives. | True frequency. The test set was on its own oscillator, about 2 ppm low. The shelf reading of 1,544,000.1 is not proof that it is right. |
| 10 | Dec 3, 22:45 to 23:36 | 5 | Shelf forced to REF-2, the SCT T1 on port 1-2. Full intervals 23:00 and 23:15 read. | MODE NORM, CURREF REF-2. 14 to 15 slips per 15 minutes on all five, including 1-2. | The strongest single test. A clock that follows 1-2 cannot slip against 1-2. The shelf said it had switched and did not follow. | That both references are bad. They agree with each other. |
| 11 | Dec 4, 21:31 | 7 | Active clock module replaced with the only spare, CK3C-08812, rev C, FW 2.6. | Slips down from 14 to 8 per 15 minutes, and reversed in direction. | Only that this module runs at a different free speed. FN-26-031 says it may not lock under R7.4. | Whether the original CLK-A is bad. The step needs a rev D or later module to count, and we have none to spare. |
| 12 | Dec 11, 16:20 and 16:31 | None | Both gateways checked. | No slips on either SCT line. 773 in 24 h on each tie, frames deleted. | Same answer from two sites. The shelf is now fast. | Nothing further. |
| 13 | Dec 11, 17:31 | 1 | Pellworth status report pulled. | Locked to GPS, 24 h average +2.1E-13, no holdover in 90 days, output 1 on at +6 ns. | The office timing supply is good. Its log shows nothing but the Nov 17 module change and our own Dec 1 and Dec 3 work. | What the outputs carried while module 1 was out on Nov 17, 18:42 to 18:51. |
| 14 | Reported Dec 9 | None | Radio Shop: radio mux T1-1, timed from Pellworth output 5, direct to SCT. | No slips since October. T1-2, to shelf port 4-2, slips. | Pellworth and SCT agree over weeks. Only the T1 through the shelf slips. | We have this by email only, not a capture. |
| 15 | Not done | 9 | Switch to the standby controller (SW-DX CTLR). | Not done. | Open. We would like to do it with Tessaline on the line. | With the rev C module active the result would not be clear: that module may not lock either way. |
| 16 | Not done, on purpose | 10 | Cold restart (INIT-SYS). | Not done. | Drops every circuit for 6 to 9 minutes and erases the clock history. |   |

**Sheet: Tickets**

| Tickets |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All 23 tickets in the export, November 10 to December 9, 2026. A circuit can belong to this trouble only if it passes through a slipping port. |   |   |   |   |   |   |   |   |
| Group | Tickets |   |   |   |   |   |   |   |
| This trouble | 10 |   |   |   |   |   |   |   |
| SCT, T1 1-2 | 4 |   |   |   |   |   |   |   |
| Our own work | 1 |   |   |   |   |   |   |   |
| Not related | 8 |   |   |   |   |   |   |   |
| Total | 23 |   |   |   |   |   |   |   |
| Ticket | Opened (UTC) | Opened (Pacific) | Location | Circuits | Reported trouble | Belongs to | Why | Status |
| TT-26-08760 | 2026-11-10 17:14 | 2026-11-10 09:14 | PBX | None listed | Voicemail light stays on, ext 4410 | Not related | PBX setting. No T1 involved. | Closed |
| TT-26-08769 | 2026-11-12 14:48 | 2026-11-12 06:48 | TPSS 02 | SCADA-TPSS-02 | RTU comm fail, solid, not coming back | Not related | Before the trouble. Failed 48 V converter, solid outage. | Closed |
| TT-26-08795 | 2026-11-17 18:31 | 2026-11-17 10:31 | South Bus Base | OPX-BB-01, OPX-BB-02, OPX-BB-03 | Phones garbled, then dead, all three at once | SCT, T1 1-2 | All on 1-2, during SCT burst 1 (18:20 to 19:14 UTC). Cleared with it. | Closed |
| TT-26-08817 | 2026-11-20 15:40 | 2026-11-20 07:40 | Rainier Vista comm room | DIAL-02 | Fire/intrusion dialer missed overnight check-in twice, then got through | This trouble | Probable. Circuit goes 1-1 to 3-2. Came and went, line tested good. 33 to 46 slips a day by then. First ticket that fits. | Closed |
| TT-26-08836 | 2026-11-23 13:52 | 2026-11-23 05:52 | East Bus Base | OPX-BB-04, OPX-BB-08, RAD-BB-04 | Radio position and phones cutting in and out since about 05:35 | SCT, T1 1-2 | All on 1-2, during SCT burst 2 (13:32 to 14:51 UTC). | Closed |
| TT-26-08846 | 2026-11-25 21:05 | 2026-11-25 13:05 | OCC floor | None listed | Cordless handsets drop when walking to the break room | Not related | Wi-Fi coverage. | Closed |
| TT-26-08871 | 2026-11-30 19:56 | 2026-11-30 11:56 | OMF Stores | FX-OMF-01 | Fax to the parts supplier stops partway, lost pages on 3 of 8 sends | This trouble | Master ticket. 1-1 to 2-2. Each slip can end a fax page run. | Open |
| TT-26-08880 | 2026-12-01 16:22 | 2026-12-01 08:22 | TPSS 07 | SCADA-TPSS-07 | RTU drops and comes right back, 5 times since midnight | This trouble | 4-1 to 2-2. Drops and comes right back, line good. | Open |
| TT-26-08884 | 2026-12-01 22:10 | 2026-12-01 14:10 | OCC console 3 | RD-01 | Clicking on the Fire ringdown during a long call. Call stayed up. | This trouble | 1-1 to 2-1. One click per slip. At one slip every 7 minutes a short call would not show it. | Open |
| TT-26-08890 | 2026-12-02 17:33 | 2026-12-02 09:33 | Interbay SB platform | PET-04 | Emergency telephone no dial tone | Not related | Handset cord cut. On 2-1, but solid and fixed by the repair. | Closed |
| TT-26-08893 | 2026-12-03 01:05 | 2026-12-02 17:05 | OMF | SCADA-TPSS-03, SCADA-TPSS-05, SCADA-TPSS-07, SCADA-TPSS-11 | Comm fail alarms on many RTUs, in and out, alarm screen hard to use | This trouble | 4-1 to 2-2. Began after the switch to CLK-B at 22:10 UTC, when slips rose to 14 per 15 minutes. | Open |
| TT-26-08899 | 2026-12-03 17:20 | 2026-12-03 09:20 | OCC | RAD-TIE-01 | Pops on radio to phone patch | This trouble | 4-2 to 2-1. Both ports slip. | Open |
| TT-26-08902 | 2026-12-03 17:48 | 2026-12-03 09:48 | Harbor Steps | ELEV-04, ELEV-05 | Nightly phone auto test failed, modem handshake. Voice test by hand is good. | This trouble | 1-1 to 3-1. Modem test fails, voice is good: what slips do. | Open |
| TT-26-08905 | 2026-12-03 18:15 | 2026-12-03 10:15 | OMF room 210 | None listed | Conference phone dead | Not related | Unplugged. | Closed |
| TT-26-08908 | 2026-12-03 19:09 | 2026-12-03 11:09 | OCC, OMF | None listed | Calls between OCC and OMF dropped, back in a few minutes | Our own work | Slot 2 card change, 19:06 to 19:10 UTC. Caused by the repair work, not by the fault. | Closed |
| TT-26-08911 | 2026-12-04 15:15 | 2026-12-04 07:15 | Elliott Bay NB platform | PET-02 | Clicks on the emergency telephone during the weekly test, talk is fine | This trouble | 3-1 to 2-1. Clicks, talk is fine. | Open |
| TT-26-08917 | 2026-12-05 16:06 | 2026-12-05 08:06 | South Bus Base | OPX-BB-01, RAD-BB-01, RAD-BB-02 | Phones and radio positions garbled, dropping | SCT, T1 1-2 | All on 1-2, during SCT burst 3 (15:49 to 17:19 UTC). | Open |
| TT-26-08919 | 2026-12-06 23:27 | 2026-12-06 15:27 | Interbay | HOT-02 | Loud hum on the hotline to Marginal Way, all the time | Not related | Goes 3-1 to 3-2, and neither port slips. Steady hum is not a slip symptom. Needs its own ticket work. | Open |
| TT-26-08926 | 2026-12-07 14:55 | 2026-12-07 06:55 | Georgetown comm room | DIAL-01 | Dialer fails check-in most nights, fire panel trouble light on | This trouble | 1-1 to 3-2. Modem call fails most nights. | Open |
| TT-26-08929 | 2026-12-07 18:02 | 2026-12-07 10:02 | OCC 3rd floor | None listed | Move two desk phones | Not related | Desk move. | Closed |
| TT-26-08934 | 2026-12-08 16:30 | 2026-12-08 08:30 | OMF | FX-OMF-03 | Modem to the time clock service will not stay up | This trouble | 1-1 to 2-2. Modem will not stay up. | Open |
| TT-26-08938 | 2026-12-08 22:44 | 2026-12-08 14:44 | OCC | None listed | Outbound caller ID shows the old main number | Not related | PBX setting. | Open |
| TT-26-08941 | 2026-12-09 13:12 | 2026-12-09 05:12 | East Bus Base | OPX-BB-04, OPX-BB-05, TIE-BB-02 | Phones garbled, same as last time | SCT, T1 1-2 | All on 1-2, during SCT burst 4 (12:58 to 14:00 UTC). | Open |

**Sheet: SCT T1 1-2**

| SCT T1 1-2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A separate trouble. Circuit 71/HCGS/104517//SCT, smartjack SJ-5, OCC room 114. |   |   |   |   |   |   |   |   |
| Burst | First alert (UTC) | REF-2 good again (UTC) | Minutes | CV-P, that day | Severely errored sec. | Unavailable sec. | CV-L, that day | Tickets |
| 1 | 2026-11-17 18:20 | 2026-11-17 19:14 | 53.9833 | 234948 | 520 | 58 | 0 | TT-26-08795 |
| 2 | 2026-11-23 13:32 | 2026-11-23 14:51 | 78.5833 | 332557 | 750 | 58 | 0 | TT-26-08836 |
| 3 | 2026-12-05 15:49 | 2026-12-05 17:19 | 89.8333 | 403612 | 854 | 83 | 0 | TT-26-08917 |
| 4 | 2026-12-09 12:58 | 2026-12-09 14:00 | 62.1667 | 236953 | 524 | 40 | 0 | TT-26-08941 |
| Path errors (CV-P) with no line code errors (CV-L) usually means the errors came in from beyond the smartjack, on the SCT side. SCT has to confirm that. |   |   |   |   |   |   |   |   |
| These bursts take down or garble the bus base phones and radio positions for about an hour at a time. They are not the cause of the steady slips: those carry on between bursts at the same rate on four other T1s. |   |   |   |   |   |   |   |   |
| Burst 1 matters to the shelf trouble for one reason. It had already taken away REF-2 when BITS-1 was lost on November 17, and that put the shelf into holdover. |   |   |   |   |   |   |   |   |
| We do not know the cause of the bursts. No SCT ticket number is in our records. |   |   |   |   |   |   |   |   |

## 3\_Files\_for\_Tessaline\_OCC-DCS-01.zip

[Open the file](output/3_Files_for_Tessaline_OCC-DCS-01.zip) · ZIP archive, 79 KB

```
OCC-DCS-01_files/00_README.txt  (2,522 bytes)
OCC-DCS-01_files/dcs_diag_collect_2026-12-01_redacted.txt  (31,329 bytes)
OCC-DCS-01_files/dcs_event_log_redacted.txt  (351,585 bytes)
OCC-DCS-01_files/dcs_pm_15min.csv  (562,311 bytes)
OCC-DCS-01_files/dcs_pm_daily.csv  (11,759 bytes)
OCC-DCS-01_files/dcs_tl1_session_redacted.txt  (6,225 bytes)
OCC-DCS-01_files/gateway_t1_captures_redacted.txt  (4,631 bytes)
OCC-DCS-01_files/pellworth_status_report.pdf  (3,567 bytes)
```

## 4\_Note\_to\_Roy.docx

[Open the file](output/4_Note_to_Roy.docx) · Word document, 37 KB

To: Roy Choi From: Jennifer Harper Saturday, December 12, 2026

#### Needed from you today, by 17:00

**Ask Isabella to pull the Sunday 01:00 restart (CHG-26-1187).** It drops every circuit for 6 to 9 minutes, including the Fire line and the platform emergency phones. It erases the clock history Tessaline needs. And the clock card in there now may not lock on our software even after a restart. If the restart goes ahead, the request is no longer right and I will have to redo it.

#### What I decided and why

- **Tessaline, not Pellworth or SCT.** The Pellworth is locked to GPS, and SCT’s clock agrees with it. The cross-connect is the one that is off, while its own screen says normal.

- **It began November 17, not November 30.** The Radio Shop had the Pellworth feed off for nine minutes while SCT’s bus base T1 was also in trouble. The cross-connect lost both references and has not followed one since.

- **The clock card swap was not a partial fix.** The spare is an old revision that Tessaline says not to use with our software. Each bad T1 now slips about 774 times a day. On November 30 it was 185.

- **Severity 2, not 1.** Severity 1 is for a shelf that is down or most T1s dead. Ours all carry traffic. Severity 2 gets an engineer’s call within 4 hours and daily work, but only if we phone first.

- **The bus base outages are a separate SCT trouble** and need their own SCT ticket.

#### Who does what

- **You, today:** send Madison the contract email, and ask Facilities to put the Rainier Vista fire panel on hourly checks. Only Georgetown is on them now, as far as our tickets show.

- **Me, Monday 07:00:** take a new diagnostic file (ten minutes, no effect on service), strip the passwords, and pull the old clock card out of the repair bin. Tessaline’s depot would erase it. **07:30:** phone Tessaline, then send the package.

- **Madison, Monday 08:00:** have Tessaline correct our contract. It lists the shelf they replaced in 2025. Until that is fixed, about four business hours, our call may be billed. I don’t know the rate. I plan to call anyway, so tell me if you object.

- **Benjamin, Monday 13:00:** open the SCT ticket, and cover Tessaline’s calls until 21:30. Vikram is on leave from Monday. This week, look at the Interbay hotline hum (TT-26-08919). It is not part of this.

- **Everyone:** no more changes to the cross-connect or the Pellworth until Tessaline asks.

- **Madison, by December 31:** the contract ends that day and the renewal will be late. Get cover for this case in writing.

- **Benjamin, by December 18:** change the cross-connect and gateway passwords. They are in plain text in our logs. I took them out of what we send.

#### What we don’t know

Why the clock won’t follow, or whether Tessaline has a fix. The new software is a suspect, not proven. Whether the old clock card is still in the bin. What is wrong on the SCT line. When it will be fixed.

Two yellow blanks in the request get filled Monday: the case number and the diagnostic time. File 5 has the messages to send and my Monday steps.

## 5\_Messages\_and\_Monday\_Steps\_INTERNAL.docx

[Open the file](output/5_Messages_and_Monday_Steps_INTERNAL.docx) · Word document, 40 KB

Internal. Copy and paste what you need. All times Pacific.

#### A. Roy to Isabella: today, before 17:00

Isabella, please pull CHG-26-1187, the Sunday restart of OCC-DCS-01. We are opening a case with Tessaline on Monday. A restart would erase the clock history they need, and it would drop every circuit for 6 to 9 minutes. The clock card in there now is on a Tessaline field notice and may not lock even after a restart, so the test would tell us nothing. We don’t need the Sunday window for anything else. Tessaline may ask for a 01:00 to 03:00 window later in the week. I will let you know as soon as they do. Benjamin is copied so he knows not to come in.

#### B. Roy to Madison: today. She sends the second part Monday at 08:00

Madison, our Tessaline contract lists the wrong cross-connect. They replaced the shelf last year and the list was never updated. Please send the text below to entitlement@tessaline-tac.com first thing Monday and copy Jennifer. The renewal needs the new serial too. Also, please ask Tessaline to confirm in writing that a case opened now stays covered after December 31 if the renewal is late.

**Text for Tessaline:** Contract TSC-204418, Salish Regional Transit. Please correct the covered serial for our TX-3310. Remove TX33-0616-2291. Add TX33-1025-0088. Tessaline replaced the first with the second under RMA 4471902, in service August 22, 2025. We are opening a Severity 2 case on the new serial this morning, so please treat this as urgent and confirm by reply.

#### C. Roy to Hassan: today

Hassan, this goes to Tessaline, who make the cross-connect, first thing Monday. It goes in at their Severity 2: an engineer calls back within 4 hours and they work it daily. Their Severity 1 is only for a shelf that is down or most lines dead, and ours are carrying traffic. I will send you the case number and the engineer’s name on Monday. Until it is fixed, expect clicks, SCADA alarms that clear by themselves, and failed modem tests on the elevator phones. All eight elevator phones use this path, so each should be tested by voice every day until it is fixed. Our ticket only covers the two at Harbor Steps. The bus base outages are a separate phone company trouble and we are opening that one too.

#### D. Jennifer: Monday, December 14

| **Time** | **Step**                                                                                                                                                                                                                                                                                                                                                          |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 07:00    | At the shelf, run DIAG COLLECT. Write down the UTC time. Also export the event log and the 15-minute PM again. The shelf keeps only 7 days of PM, so anything after December 11, 09:00 is lost from December 18. Keep the originals on our share.                                                                                                                 |
| 07:10    | Make a copy of the collect named dcs_diag_collect_2026-12-14_redacted.txt. In section 2 CONFIG, replace seven values with \[REDACTED\]: the ENT-NTP key, both ENT-SNMP community names, the ENT-RADIUS secret, and all three ENT-USER passwords. Then search the copy for each old value. If Tessaline asks for the new event log, clean SEQ 000533 the same way. |
| 07:20    | Take clock module CK3E-21440 out of the Tessaline repair bin. Tag it HOLD FOR TAC. CLK-B stays in the shelf. If the module has already shipped, tell Roy, try to stop it, and correct section 4 and the relief question in section 9 of the request.                                                                                                              |
| 07:30    | Phone 800-555-0142. Say: Severity 2, contract TSC-204418, shelf TX33-1025-0088, replaced under RMA 4471902, clock not following its reference, traffic carried but impaired. Get the case number. Ask when the 4 hours started.                                                                                                                                   |
| 07:45    | Fill in the two yellow blanks in the request. Remove the yellow. Email cases@tessaline-tac.com with the case number in the subject line. Attach four files: the request, the workbook, the zip and the new collect. Do not attach file 4 or this file.                                                                                                            |
| 08:15    | Check that Madison has sent the contract email.                                                                                                                                                                                                                                                                                                                   |
| 11:30    | If no engineer has called, phone again and tell Roy. If one has, send Roy the name for Hassan.                                                                                                                                                                                                                                                                    |
| 15:30    | Hand over to Benjamin by phone.                                                                                                                                                                                                                                                                                                                                   |

#### E. Benjamin to SCT Business Repair: Monday, 13:00

Phone 800-555-0177, account 206-T01-4471. Circuit **71/HCGS/104517//SCT**, smartjack SJ-5, OCC room 114, 2100 Occidental Yard Way S, Seattle.

**Trouble:** comes and goes. Four bursts of errors received from SCT, with severely errored and unavailable seconds. Phones and radio at South and East bus bases garble or drop. Clear between bursts.

| **Date** | **Start** | **End** | **Path errors that UTC day** | **Ticket**  |
|----------|-----------|---------|------------------------------|-------------|
| Nov 17   | 10:20     | 11:14   | 234,948                      | TT-26-08795 |
| Nov 23   | 05:32     | 06:51   | 332,557                      | TT-26-08836 |
| Dec 5    | 07:49     | 09:19   | 403,612                      | TT-26-08917 |
| Dec 9    | 04:58     | 06:00   | 236,953                      | TT-26-08941 |

We see path errors but no line code errors at our end, which points past the smartjack to SCT’s side. Ask them to check their records for those times and to monitor the circuit. The other SCT T1, 71/HCGS/104482//SCT, had no bursts.

**No intrusive tests yet.** This T1 is also the cross-connect’s second reference. Agree a time with Tessaline and Roy first.
