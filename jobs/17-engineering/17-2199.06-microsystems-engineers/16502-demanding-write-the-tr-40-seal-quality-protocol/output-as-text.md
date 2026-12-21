# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR-031-01\_Deviation\_request\_SQR-07\_5.3.1.docx

[Open the file](output/DR-031-01_Deviation_request_SQR-07_5.3.1.docx) · Word document, 39 KB

**Deviation Request DR-031-01: Argon Screen for TR-40**

| To   | Keisha Patel, Supplier Quality, Onondaga Resonant Instruments, Inc. | Date          | 06/16/26                  |
|------|---------------------------------------------------------------------|---------------|---------------------------|
| Copy | Arjun Robertson, Yolanda Estrada                                    | Answer needed | Fri 06/19/26 (SQR-07 7.2) |
| From | Black River Hermetics LLC                                           | PO            | 26-0418                   |

#### Clause

ORI-SQR-07 Rev C, **5.3.1**: helium fine and gross leak to MIL-STD-883 Method 1014 on all die, reject at 5E-8 atm cc/s He. This is the only clause we ask to depart from. The targets in 5.3.2 (reject 90 % of limit parts) and 5.3.3 (reject 0.5 % of good die at most) stay, and the method below is built to meet them. The helium test cannot meet 5.3.2.

#### What we propose instead

Read Q on every die. Hold the wafers in argon at 3.9 bar gauge (4.9 absolute) for 82 hours. Read Q again. The getter cannot take up argon, so a leaking die loses Q. Reject any die whose pressure rose 0.60 Pa or more: rise = 400,000 x (1/Q2 - 1/Q1). This covers fine and gross leaks. A die with no resonance at all cannot be screened and does not ship.

#### Basis

|                          | **Working**                                                                           | **Result**                                                               |
|--------------------------|---------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| Limit part               | Getter 0.0120 cm2 x 0.09 Torr cc/cm2 (320 C, 30 min) x 70 % / 760 / 3.156E8 s         | **3.15E-15 atm cc/s dry air**                                            |
| That part on Method 1014 | 2 h at 4 bar g, cavity 3.67E-4 cc. Helium leak 8.5E-15. Cavity fills to 8.2E-7 atm He | **Reads 7E-21.** Detector floor is 5E-11. Reject level is 5E-8           |
| That part in argon       | 3.15E-15 x 4.84 atm x 0.852 x 295,200 s / 3.67E-4 cc x 101,325                        | **Rises 1.06 Pa.** Q falls from 75,300 to 62,800                         |
| Prober noise             | Unload, reload, read again: 2.53 % of Q. Two readings: 3.58 %                         | 0.19 Pa (0.21 on a limit part)                                           |
| Limit part rejected      | (1.06 - 0.60) / 0.21 = 2.2 sigma                                                      | **98.5 %.** With every tolerance against us, 93 %, or 89.5 % at Q 62,000 |
| Good die rejected        | 0.60 / 0.19 = 3.2 sigma                                                               | **0.1 %.** 0.5 % at Q 62,000, the worst die                              |

**Parts.** Twelve E02 engineering die passed helium fine leak, gross leak and a 7-day air hold. Kept in room air, two lost their vacuum: E02-0219 between day 90 and 120, E02-0075 between day 180 and 210. Their early Q loss fits argon from air, at 45 and 28 times the limit leak. From those leaks the getter should have filled on day 115 and day 185. This corrects our 06/05 note that E02 was clean, 12 for 12. Our 82 h hold would have shown 48 and 30 Pa.

#### Effect on the product

The hold is inside ICD note 9 (6.0 bar absolute, 14 days, 30 C). Argon uses no getter capacity. A tight die takes in nothing. A limit part takes in 1.1 Pa at most and keeps it: 1.2 as sealed + 1.1 + 2.2 of argon from ten years of air = 4.5 Pa, against 5.0 allowed at end of life. The wafers stay whole. Method 1014 on our detector needs loose die.

#### Lots covered

TR-40 lots from T40-P11 on, through 09/30/26, on recipe BOND-AUAU-320 rev D, ZT-3 getter and TR40-ICD-03 Rev B. A change to any of these needs a new request. We will report argon rejects by wafer in every lot report, with raw Q for every die. Nothing ships until you accept (SQR-07 7.3). Full working is in QCP-031 Rev A, Appendix A2 to A7.

| Requested by | O. Hunt, president, Black River Hermetics | Signed and date |     |
|--------------|-------------------------------------------|-----------------|-----|
| ORI decision | Accepted \[ \] Not accepted \[ \]         | Signed and date |     |

## QCP-031\_RevA\_TR-40\_cap\_seal.docx

[Open the file](output/QCP-031_RevA_TR-40_cap_seal.docx) · Word document, 329 KB

**Quality Control Protocol: TR-40 Wafer Cap Seal**

| Protocol   | QCP-031                                    | Revision        | A, 06/16/26                         |
|------------|--------------------------------------------|-----------------|-------------------------------------|
| Product    | TR-40 resonator wafer, 412 die, sealed cap | Customer        | Onondaga Resonant Instruments (ORI) |
| Written by |                                            | Approved by     | O. Hunt                             |
| Supersedes | None, first issue                          | Work order form | F-31 (section 11)                   |
| Signed     |                                            | Date            |                                     |

#### 1. Purpose and scope

This protocol sets the checks, limits, records and reactions for sealing cap wafers to ORI device wafers, gold to gold, on recipe BOND-AUAU-320 rev D. It covers wafer receipt to lot release. Cavity volume is 0.00037 cc. Every cavity has a getter. The customer needs it at or below 5.0 Pa for ten years.

A lot is up to six wafer pairs, one recipe revision, one cap plating batch. Work from sections 5 to 11. Appendix A shows where each number came from. The TR-40 lot workbook applies these limits to the readings keyed into it.

#### 2. References

ORI-SQR-07 Rev C. TR40-ICD-03 Rev B (the ICD, which ranks over SQR-07). Deviation request DR-031-01. Recipe BOND-AUAU-320 rev D. Valsorb DS-ZT3 Rev 6. MIL-STD-883 Method 1014. ORI PO 26-0418.

#### 3. Who does what

| **Person**                   | **Duty**                                                                                                         |
|------------------------------|------------------------------------------------------------------------------------------------------------------|
| A. Bradley, receiving        | Identifies wafers in. Packs and ships                                                                            |
| C. Yang, bond operator       | Bonds, cap saws, runs the argon hold. Fills F-31 page 1                                                          |
| S. Carter, metrology         | Seal scan, bond line, alignment, both probes, shear. Keeps the charts and the workbook. Fills F-31 pages 2 and 3 |
| R. Delgado, process engineer | Decides every hold, signs release. Anyone may stop the lot, only the engineer restarts it                        |
| O. Hunt, president           | Approves this protocol. Decides holds and signs release when R. Delgado is out                                   |

#### 4. Steps and clock

ORI gives 240 clock hours from the last bond to their dock. The plan gets T40-P11 there on Thursday 07/02. The clock runs out Friday 07/03, the observed July 4 holiday.

| **Step** | **Operation**        | **Tool**   | **Who**    | **Hours** | **Plan for T40-P11**             | **Latest finish** |
|----------|----------------------|------------|------------|-----------|----------------------------------|-------------------|
| 10       | Receive, identify    |            | A. Bradley | 8         | Mon 06/22                        |                   |
| 20       | Bond, six runs       | SB-6       | C. Yang    | 24        | Tue 06/23, 07:10 to 18:30        | Clock starts      |
| 30       | Seal scan            | SAM-1      | S. Carter  | 16        | Tue 06/23 and Wed 06/24          | Wed 06/24 10:30   |
| 40       | Bond line, alignment | MX-2       | S. Carter  | 16        | Tue 06/23, as wafers come off    | Thu 06/25 02:30   |
| 50       | Cap saw              | DS-3       | C. Yang    | 24        | Wed 06/24 and Thu 06/25          | Fri 06/26 02:30   |
| 60       | First probe          | QP-2       | S. Carter  | 24        | Thu 06/25 and Fri 06/26          | Sat 06/27 02:30   |
| 70       | Argon hold           | PV-1       | C. Yang    | 84        | Fri 06/26 19:00, Tue 06/30 07:00 | Tue 06/30 14:30   |
| 80       | Second probe         | QP-2       | S. Carter  | 24        | Tue 06/30 and Wed 07/01          | Wed 07/01 14:30   |
| 90       | Cut and shear 45 die | DS-3, ST-1 | S. Carter  | 20        | Wed 07/01                        | Thu 07/02 10:30   |
| 100      | Lot report, release  |            | R. Delgado | 20        | Wed 07/01 or Thu 07/02           | Fri 07/03 06:30   |
| 110      | Pack on tape, ship   |            | A. Bradley | 12        | Thu 07/02                        | Fri 07/03 18:30   |

#### 5. Control plan

CC numbers are the critical characteristics of SQR-07 section 4. R codes are die rejects and A codes are reactions, both in section 10. In QCP-022, R1 to R4 mean reactions. Here they do not.

| **Step** | **Characteristic**            | **Limit**                                                                        | **Gauge**  | **Sample**                                 | **Record**  | **Reaction** |
|----------|-------------------------------|----------------------------------------------------------------------------------|------------|--------------------------------------------|-------------|--------------|
| 10       | Getter pack open time at bond | 45 days or less                                                                  | Pack label | Every pack                                 | F-31 p1     | A1           |
| 20       | Pressure before ramp          | 5.0E-5 mbar or less                                                              | SB-6 log   | Every run                                  | F-31 p1     | A1           |
| 20       | Soak, wafers apart            | 320.0 to 328.0 C for 30.0 to 35.0 min                                            | SB-6 log   | Every run                                  | F-31 p1     | A1           |
| 20       | Chamber before contact        | 1.0E-5 mbar or less                                                              | SB-6 log   | Every run                                  | F-31 p1     | A1           |
| 20       | Force in hold                 | 27.0 to 29.0 kN, pressed once                                                    | SB-6 log   | Every run                                  | F-31 p1     | A1           |
| 20       | Hold                          | 315 to 326 C, 25 to 28 min                                                       | SB-6 log   | Every run                                  | F-31 p1     | A1           |
| 30       | CC-3 Seal continuity          | No break in the ring. Narrowest bonded width 6 pixels (0.12 mm) or more          | SAM-1      | 100 % of die, every wafer                  | Reject list | R4           |
| 40       | CC-2 Bond line, each site     | 3.0 to 5.0 um                                                                    | MX-2       | 9 sites, every wafer                       | Workbook    | A2           |
| 40       | CC-2 Wafer mean chart         | 3.22 to 4.25 um                                                                  | MX-2       | Every wafer                                | Chart       | A3           |
| 40       | CC-2 Range chart              | 0.65 um or less                                                                  | MX-2       | Every wafer                                | Chart       | A3           |
| 40       | CC-5 Alignment                | X and Y within 5.0 um                                                            | MX-2       | E and W targets, every wafer               | Workbook    | A2           |
| 50       | Chips and cracks              | None into the cap or ring                                                        | Eye, scope | 100 % of die                               | Reject list | R5           |
| 60       | Frequency                     | 32,708 to 32,828 Hz                                                              | QP-2       | 100 % of die                               | Q1 file     | R2           |
| 60       | CC-1 Q, first probe           | 62,000 or more                                                                   | QP-2       | 100 % of die                               | Q1 file     | R3           |
| 60       | CC-1 As-sealed pressure       | Wafer median Q 71,700 or more (1.2 Pa)                                           | QP-2       | Every wafer                                | Q1 file     | A5           |
| 70       | Argon hold                    | 3.8 to 4.0 bar g argon, 82 h or more, 30 C or less                               | PV-1 gauge | Every lot                                  | F-31 p3     | A6           |
| 80       | CC-1 Argon rise               | Under 0.60 Pa                                                                    | QP-2       | 100 % of die                               | Q2 file     | R6           |
| 80       | CC-1 Q at shipment            | 62,000 or more                                                                   | QP-2       | 100 % of die                               | Q2 file     | R7           |
| 80       | CC-1 Seal screen failures     | 12 die or fewer per wafer                                                        | Workbook   | Every wafer                                | Lot report  | A7           |
| 80       | Prober shift                  | Wafer median rise within 0.10 Pa of zero                                         | QP-2       | Every wafer                                | Workbook    | A8           |
| 90       | CC-4 Cap shear                | 45 N or more, all 45                                                             | ST-1       | 45 die per lot, accept on 0                | Workbook    | A9           |
| All      | Gauge checks                  | MX-2 step 3.95 to 4.05 um. REF-1 Q 71,800 to 77,800. ST-1 49.5 to 50.5 N on 50 N | Standards  | Before use. MX-2 also after the last wafer | F-31        | A4           |

#### 6. Bond, step 20

**The bonder logs an alarm and carries on. It will not stop a bad run for you.** Read the log after every run and key it before the next wafer is loaded.

| **Setting**                              | **Set** | **Low**   | **High** | **Note**                                                              |
|------------------------------------------|---------|-----------|----------|-----------------------------------------------------------------------|
| Pressure before ramp, mbar               | 5.0E-5  |           | 5.0E-5   |                                                                       |
| Ramp, both chucks, C/min                 | 20      | 15        | 25       |                                                                       |
| Soak temperature, coldest and hottest, C | 322     | **320.0** | 328.0    | Bonder alarm is at 316. Our limit is tighter: getter life is set here |
| Soak time, min                           | 30.0    | 30.0      | 35.0     | Count only time with the coldest reading at 320.0 or over             |
| Chamber before contact, mbar             |         |           | 1.0E-5   |                                                                       |
| Force ramp, kN/s                         | 1.0     | 0.8       | 1.2      |                                                                       |
| Force in hold, kN                        | 28.0    | 27.0      | 29.0     |                                                                       |
| Hold temperature, C                      | 320     | 315       | 326      |                                                                       |
| Hold time, min                           | 25      | 25        | 28       |                                                                       |
| Release force at, C                      | 200     |           | 200      |                                                                       |
| Vent N2 at, C                            | 80      |           | 80       |                                                                       |

6.1 No liquid on a cap once the getter is on it. Keep opened packs in the nitrogen cabinet. A pack is good for 45 days after opening. The pack opened 05/18 can be bonded through 07/02.

6.2 One pair per run, cap up, getter side down. Check the screen says BOND-AUAU-320, D.

6.3 **W1 goes to MX-2 before W2 is loaded** (12 minutes). After that, each wafer's bond line must be on the chart before the wafer two behind it is loaded: W2 before W4, W3 before W5, W4 before W6.

6.4 Fault in the soak, before contact: stop the run with the wafers apart. Do not finish in manual. The cap is used up. The device wafer is still good, so tag it and keep it. Reaction A1.

6.5 Fault or abort once the wafers have touched: do not press again. Reaction A1.

6.6 Graphite sheet: 40 runs. The sheet on SB-6 went in after T40-P07 W6 and has 18 runs. P11 to P13 take it to 36. Change it before P14.

#### 7. Seal scan, bond line and alignment, steps 30 and 40

7.1 Read the 4.00 um step standard on MX-2 before the first wafer and after the last. Good is 3.95 to 4.05. This is as well as the Monday check.

7.2 Measure the nine fixed sites: centre, N E S W at 18 mm, then NE SE SW NW at 40 mm. Read X and Y at the E and W targets.

7.3 Scan the whole wafer on SAM-1. **Scan before cap saw, never after.** A pixel is 20 um. A ring with a break, or under 6 pixels wide anywhere, is R4.

7.4 Plot one point per wafer: the average of its nine sites. Plot the range of the nine sites below it. Limits in use from 06/16/26: **wafer mean 3.22 to 4.25 um, centre 3.73. Range up to 0.65 um, centre 0.36.**

7.5 A signal is a wafer mean outside its limits, a range over its limit, or eight wafers in a row on one side of 3.73. Reaction A3.

Each wafer is its own press run and its nine sites share that run, so the sites do not show how much one press differs from the next. The limits come from wafer-to-wafer change. Do not use the QCP-022 Xbar-R sums here: they would flag about half of all good wafers.

**Capability.** Long-term Ppk for CC-2 is **1.18. That is under the 1.33 target.** So, as SQR-07 5.1.3 asks, every wafer is measured at nine sites, any wafer with a site outside 3.0 to 5.0 um is held, and Ppk goes to ORI at the end of each quarter until the target is met. First report 09/30/26.

#### 8. Argon screen, steps 60 to 80

The getter eats nitrogen and oxygen, so a leaking die looks perfect until the getter is full. That can take months. It cannot take up argon. We press argon on the wafers for 82 hours and see whose Q has dropped. This replaces the helium test in SQR-07 5.3.1 under DR-031-01. **Never use nitrogen or room air for this hold, and do not follow QCP-022 section 6.**

8.1 First probe. Read REF-1. Then read all 412 die on every wafer, chuck 24.5 to 25.5 C. Save as T40-P11_Q1.csv and paste it into the workbook.

8.2 Keep back any wafer on hold. Load the rest in PV-1. Check at the panel and the cylinder that the gas is **argon**. Check the low-oxygen alarm is on.

8.3 Shut the door and write the time. Fill to 3.9 bar g and vent to zero, **twice**, to push the air out. Fill a third time to 3.9 bar g and write the time.

8.4 Hold at **3.9 bar g, 3.8 to 4.0, for 82 hours.** Do not set 4.0: that is the vessel's limit and a warm bay will push you over it. Write gauge and temperature at the start, each working morning and evening, and at the end. Time under 3.8 does not count.

8.5 Vent and open. Door shut to door open is 84 hours at most. Fill plus vent gets the other two.

8.6 Second probe. Read REF-1. Read all 412 die again. Save as T40-P11_Q2.csv. There is no rush as there is with helium: the argon stays in.

8.7 The workbook works out, for each die, **argon rise = 400,000 x (1/Q2 - 1/Q1)**, in Pa. At 0.60 or over the die is R6. A die under 62,000 at the second probe is R7.

8.8 **The first landing counts. Do not re-probe a reject to get a pass.** Re-read only a die with no resonance at the second probe (once), a die read with the chuck off temperature, or a whole wafer under reaction A8.

Lowest Q that passes at the second probe, for checking by hand:

| **Q at first probe** | **65,000** | **68,000** | **70,000** | **75,000** | **80,000** | **85,000** | **90,000** | **95,000** |
|----------------------|------------|------------|------------|------------|------------|------------|------------|------------|
| Lowest pass          | 62,000     | 62,000     | 63,349     | 67,416     | 71,429     | 75,389     | 79,296     | 83,151     |

A fixed percentage would be wrong. The same leak costs a 95,000 die more of its Q than a 65,000 die.

#### 9. Shear sample, step 90

9.1 Shear 45 die from the lot. None may fail. That is LTPD 5 at 90 % confidence, accept on zero.

9.2 Take die in this order, as listed on the Shear sheet: (1) all R1 and R2 die. Their fault is on the device wafer and their seal saw the same press as its neighbours. ORI does not want them back. (2) Passing die, **24 at most**, to bring every wafer up to the same count. They are spread evenly through the die numbers. (3) If still short of 45, R3 die with a clean seal scan. If that does not make 45, do not shear fewer: hold the lot and ask K. Patel to agree in writing to more passing die.

9.3 Never use R4, R5 or R6 die. They are known bad seals or damaged.

9.4 Wafers on hold are not in the sample. If ORI later agrees to take one, what it needs for shear goes in that agreement.

9.5 Push parallel to the 3.40 edge. Record force, failure location and photo for each part. 45 N or more passes.

#### 10. Reject codes and reactions

A die carries its first code only. "Seal screen failure" means R3, R6, or an R1 that is not on ORI's fault map. An R1 that ORI did not know about may be a gross leak, so it counts.

| **Die code** | **Meaning**                                                      |
|--------------|------------------------------------------------------------------|
| R1           | No resonance at first probe                                      |
| R2           | Frequency outside 32,708 to 32,828 Hz                            |
| R3           | Q under 62,000 at first probe                                    |
| R4           | Seal void, or bonded width under 6 pixels                        |
| R5           | Chipped or cracked                                               |
| R6           | Argon rise 0.60 Pa or more, or no resonance at second probe only |
| R7           | Argon rise in limit but Q under 62,000 at second probe           |

| **Code** | **When**                                                                                                 | **Do this**                                                                                                                                                                                                                                                                                                                                                  |
|----------|----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A1       | Any bond setting out of limit, run aborted or finished by hand, getter pack over 45 days                 | Stop. Tag the wafer. Do not load another until the engineer has signed F-31. A bonded wafer still gets its scan and bond line, then waits on hold. Soak under 320.0 C cannot be put right later                                                                                                                                                              |
| A2       | A site outside 3.0 to 5.0 um, or alignment over 5.0 um                                                   | Read the step standard. Unload, reload, measure once more. If it repeats, hold the wafer and stop bonding until the engineer has signed F-31                                                                                                                                                                                                                 |
| A3       | Chart signal                                                                                             | Re-measure as in A2. If a point outside a limit repeats, hold the wafer and stop bonding. Check in this order: force trace, soak log, pressed once, graphite sheet count, plating batch. The engineer clears it when the cause is written down and all nine sites are in limit. Eight in a row: hold nothing, make the same checks before the next wafer     |
| A4       | Gauge check out of limit                                                                                 | Do not measure. Put it right and check again. Read again everything that gauge has read since its last good check                                                                                                                                                                                                                                            |
| A5       | Wafer median Q under 71,700 at first probe                                                               | Read REF-1. If REF-1 is good, hold the wafer and keep it out of PV-1. The other wafers go on                                                                                                                                                                                                                                                                 |
| A6       | Argon hold short, high, warm or wrong gas                                                                | Under 82 counted hours: if you can still make the ship date, go back to 3.9 bar g and run the missing hours. Hours add up. 74 to 82: the engineer may accept. Under 74: hold the lot. Over 4.0 bar g: bring it down, engineer decides. Over 5.0 bar g or 30 C: hold the lot, tell ORI. Wrong gas: those hours count as zero. Low-oxygen alarm: leave the bay |
| A7       | 13 or more seal screen failures on one wafer (over 3 %)                                                  | Hold the wafer. Tell K. Patel at ORI within one working day. The other wafers go on                                                                                                                                                                                                                                                                          |
| A8       | Wafer median argon rise more than 0.10 Pa from zero, or five or more die whose frequency moved over 2 Hz | The prober moved, or it is the wrong wafer or map. The die are fine. Check REF-1, tips, wafer mark and map. Read the whole wafer again once. The new file replaces the old one for every die, and both files are kept                                                                                                                                        |
| A9       | Any shear part under 45 N                                                                                | Hold the lot. Photograph the joint. Tell K. Patel within one working day. Do not cut a second sample                                                                                                                                                                                                                                                         |

**Every hold:** red tag, hold box, name and time on F-31. Call R. Delgado, or O. Hunt if she is out. No ORI wafer is scrapped or reworked without ORI's written agreement. A wafer that stays on hold does not stop the others from shipping.

#### 11. Bench checklist F-31, page 1 of 3: receipt and bond (C. Yang)

| Lot               |     | ORI PO                          |     |
|-------------------|-----|---------------------------------|-----|
| Cap plating batch |     | Getter film lot and pack opened |     |

| **Before the first wafer**                                           | **Limit**                                      | **Reading** | **Initials** |
|----------------------------------------------------------------------|------------------------------------------------|-------------|--------------|
| Device wafers in, laser marks against packing list                   | Match                                          |             |              |
| ORI fault map in hand                                                | Yes. If not, every R1 counts as a seal failure |             |              |
| Six caps from one plating batch, no liquid since getter              | Yes                                            |             |              |
| Days since getter pack opened                                        | 45 or less on bond day                         |             |              |
| Recipe and revision on screen                                        | BOND-AUAU-320, D                               |             |              |
| SB-6, SAM-1, MX-2, QP-2, PV-1, ST-1 in calibration through ship date | Yes                                            |             |              |
| Runs on graphite sheet at end of this lot                            | 40 or less                                     |             |              |

| **Each wafer, from the SB-6 log** | **Limit**                | **W1** | **W2** | **W3** | **W4** | **W5** | **W6** |
|-----------------------------------|--------------------------|--------|--------|--------|--------|--------|--------|
| Start time                        |                          |        |        |        |        |        |        |
| Pressure before ramp, mbar        | 5.0E-5 or less           |        |        |        |        |        |        |
| Ramp, C/min                       | 15 to 25                 |        |        |        |        |        |        |
| Soak, coldest, C                  | 320.0 or more            |        |        |        |        |        |        |
| Soak, hottest, C                  | 328.0 or less            |        |        |        |        |        |        |
| Soak time, min                    | 30.0 to 35.0             |        |        |        |        |        |        |
| Chamber before contact, mbar      | 1.0E-5 or less           |        |        |        |        |        |        |
| Force ramp, kN/s                  | 0.8 to 1.2               |        |        |        |        |        |        |
| Force in hold, lowest, kN         | 27.0 or more             |        |        |        |        |        |        |
| Force in hold, highest, kN        | 29.0 or less             |        |        |        |        |        |        |
| Hold, coldest, C                  | 315 or more              |        |        |        |        |        |        |
| Hold, hottest, C                  | 326 or less              |        |        |        |        |        |        |
| Hold time, min                    | 25 to 28                 |        |        |        |        |        |        |
| Force released at, C              | 200 or less              |        |        |        |        |        |        |
| Vented at, C                      | 80 or less               |        |        |        |        |        |        |
| Pressed once, nothing by hand     | Yes                      |        |        |        |        |        |        |
| **OK to load this wafer**         | Bond line result in from | none   | W1     | W1     | W2     | W3     | W4     |
| Initials                          |                          |        |        |        |        |        |        |

Any box out of limit: stop, reaction A1. Do not load the next wafer.

#### Bench checklist F-31, page 2 of 3: scan and bond line (S. Carter)

| **Gauge check**              | **Limit**       | **Reading** | **Initials** |
|------------------------------|-----------------|-------------|--------------|
| MX-2 step standard before W1 | 3.95 to 4.05 um |             |              |
| MX-2 step standard after W6  | 3.95 to 4.05 um |             |              |

| **Each wafer**                | **Limit**        | **W1** | **W2** | **W3** | **W4** | **W5** | **W6** |
|-------------------------------|------------------|--------|--------|--------|--------|--------|--------|
| S1, centre                    | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S2, N 18 mm                   | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S3, E 18 mm                   | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S4, S 18 mm                   | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S5, W 18 mm                   | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S6, NE 40 mm                  | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S7, SE 40 mm                  | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S8, SW 40 mm                  | 3.0 to 5.0 um    |        |        |        |        |        |        |
| S9, NW 40 mm                  | 3.0 to 5.0 um    |        |        |        |        |        |        |
| Wafer mean                    | 3.22 to 4.25 um  |        |        |        |        |        |        |
| Range                         | 0.65 um or less  |        |        |        |        |        |        |
| Chart OK?                     | No signal        |        |        |        |        |        |        |
| E target, X                   | within 5.0 um    |        |        |        |        |        |        |
| E target, Y                   | within 5.0 um    |        |        |        |        |        |        |
| W target, X                   | within 5.0 um    |        |        |        |        |        |        |
| W target, Y                   | within 5.0 um    |        |        |        |        |        |        |
| SAM scan done, before cap saw | Yes              |        |        |        |        |        |        |
| Die failed at SAM (R4), count | List in workbook |        |        |        |        |        |        |
| Initials                      |                  |        |        |        |        |        |        |

| **First lot only, gauge studies (SQR-07 5.1.4)**                                                                             | **Limit**                             | **Result** | **Initials** |
|------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|------------|--------------|
| Alignment on MX-2: each wafer, both targets, X and Y, read twice by S. Carter and once by C. Yang, reloaded between readings | 6 sigma 3.0 um or less                |            |              |
| SAM-1: scan W1 twice, unloaded between scans                                                                                 | Same rings fail. Width within 1 pixel |            |              |

Site or alignment out: reaction A2. Chart signal: reaction A3. Step standard out: reaction A4.

#### Bench checklist F-31, page 3 of 3: saw, probe, argon, shear

| **Each wafer**                  | **Limit**        | **W1** | **W2** | **W3** | **W4** | **W5** | **W6** |
|---------------------------------|------------------|--------|--------|--------|--------|--------|--------|
| Cap saw done, chips (R5) listed | Yes              |        |        |        |        |        |        |
| First probe, die read           | 412              |        |        |        |        |        |        |
| Median Q, first probe           | 71,700 or more   |        |        |        |        |        |        |
| In PV-1? (not if on hold)       |                  |        |        |        |        |        |        |
| Second probe, die read          | 412              |        |        |        |        |        |        |
| Median argon rise, Pa           | within 0.10 of 0 |        |        |        |        |        |        |
| Seal screen failures            | 12 or fewer      |        |        |        |        |        |        |
| Wafer result                    | PASS or HOLD     |        |        |        |        |        |        |
| Initials                        |                  |        |        |        |        |        |        |

| **PV-1, argon (C. Yang)** | **Limit**              | **Date and time** | **Gauge, bar g** | **Temp, C** | **Initials** |
|---------------------------|------------------------|-------------------|------------------|-------------|--------------|
| Gas at panel and cylinder | ARGON                  |                   |                  |             |              |
| Door shut                 | Fri 06/26 by 19:00     |                   |                  |             |              |
| Purge 1, purge 2          | 3.9 then 0, twice      |                   |                  |             |              |
| At pressure, count starts | 3.8 to 4.0             |                   |                  |             |              |
| Check, Mon morning        | 3.8 to 4.0, 15 to 30 C |                   |                  |             |              |
| Check, Mon evening        | 3.8 to 4.0, 15 to 30 C |                   |                  |             |              |
| Check, other              | 3.8 to 4.0, 15 to 30 C |                   |                  |             |              |
| Vent starts               | 82 h or more           |                   |                  |             |              |
| Door open                 | 84 h or less from shut |                   |                  |             |              |

| **Probe and shear (S. Carter)**                             | **Limit**           | **Reading** | **Initials** |
|-------------------------------------------------------------|---------------------|-------------|--------------|
| REF-1 before first probe                                    | Q 71,800 to 77,800  |             |              |
| REF-1 before second probe                                   | Q 71,800 to 77,800  |             |              |
| Files saved: lot_Q1.csv and lot_Q2.csv                      | Yes                 |             |              |
| ST-1 on 50 N dead weight                                    | 49.5 to 50.5 N      |             |              |
| Die sheared, and how many were passing die                  | 45, and 24 or fewer |             |              |
| Lowest force                                                | 45 N or more        |             |              |
| Forces, locations and photos in the workbook and job folder | Yes                 |             |              |

| **Release**                   |                  |                 |
|-------------------------------|------------------|-----------------|
| ORI has accepted DR-031-01    | Date:            |                 |
| Lot workbook says OK TO SIGN  | Wafers released: | Wafers on hold: |
| Signed, R. Delgado or O. Hunt | Name:            | Date:           |

#### 12. Release, records and reports

**Release.** The lot is released when the workbook says OK TO SIGN and R. Delgado, or O. Hunt when she is out, has signed. Wafers on hold stay behind. Nothing ships until ORI has accepted DR-031-01 (SQR-07 7.3).

**With the wafers.** The lot report (last sheet of the workbook), the workbook itself, and the die map. The first sheet has one row per die, wafer and die number first, with raw Q from both probes. ORI's system reads that sheet.

**Keep.** F-31, bonder CSV logs, Q1 and Q2 files, SAM images, shear photos and the workbook, in the job folder under the PO number. Keep for seven years. Keep raw readings, not only pass or fail.

**Tell ORI.** Wafer held for seal failures, or shear failure: one working day. Ppk: each quarter end. Change to recipe, plating source, getter or screen: 30 days ahead.

#### 13. Choices that cost something

| **We chose**                                   | **What it costs**                                                                                                 | **Why not the other way**                                                                                                                                                                        |
|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Reject at an argon rise of 0.60 Pa             | Two or three good die per lot. About 15 limit parts in 1,000 get through                                          | At 0.50 we throw away about 12 good die a lot, right at ORI's 0.5 %. At 0.70 one limit part in 20 gets through. A leaker that ships is worse than a good die lost, so we sit nearer the good die |
| Use all 84 hours of slack for the hold         | No slack left. A late saw or probe eats the ship date                                                             | A 60 h hold would let one limit part in five through                                                                                                                                             |
| Soak limit 320.0 C, not the bonder's 316       | A wafer soaked at 318 is held though its bond may be sound. 59 of 60 runs would have passed, the closest by 0.4 C | Under 320 the data sheet only supports the 300 C figure. The getter would have 5/9 of the life and this screen would no longer catch a part that fails early                                     |
| Stay on recipe rev D                           | Ppk stays at 1.18 and the getter stays at 0.09                                                                    | A hotter soak or a lower force would help both, but needs 30 days' notice and 25 new wafers for the chart. Not before this lot                                                                   |
| W1 waits for MX-2, later wafers run one behind | Two wafers can be at risk from one fault                                                                          | Waiting after every wafer adds over an hour to an 11 hour day                                                                                                                                    |
| Shear electrical rejects first                 | Up to 24 shippable die a lot, 18 on the average lot                                                               | 45 passing die would break SQR-07 5.2.2. Fewer than 45 would not be LTPD 5                                                                                                                       |
| Leave lot P08 out of the chart limits          | Ppk reads 1.18, not 0.97                                                                                          | The gauge was failing when P08 was measured (A8). Keeping it would widen the limits with gauge error. Both figures are given                                                                     |
| Judge Q at 62,000 with no guard band           | A die a little under may read a little over                                                                       | It has to read 62,000 twice, on two days. A guard band would reject about 1 % more good die                                                                                                      |


… (the rest is in the original file)

## TR-40\_lot\_workbook\_T40-P11.xlsx

[Open the file](output/TR-40_lot_workbook_T40-P11.xlsx) · Excel workbook, 1.4 MB

**Sheet: Die data**

| Wafer | Die | Lot | Q\_probe1 | f0\_probe1\_Hz | Chuck\_probe1\_C | Q\_probe2 | f0\_probe2\_Hz | Chuck\_probe2\_C | Argon\_rise\_Pa | Code | Disposition | Probe1\_date | Probe2\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W1 | 1 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 2 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 3 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 4 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 5 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 6 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 7 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 8 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 9 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 10 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 11 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 12 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 13 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 14 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 15 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 16 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 17 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 18 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 19 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 20 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 21 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 22 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 23 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 24 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 25 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 26 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 27 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 28 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 29 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 30 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 31 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 32 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 33 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 34 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 35 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 36 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 37 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 38 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 39 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 40 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 41 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 42 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 43 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 44 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 45 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 46 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 47 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 48 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 49 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 50 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 51 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 52 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 53 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 54 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 55 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 56 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 57 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 58 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | 59 | T40-P11 |   |   |   |   |   |   |   |   |   |   |   |

… (2,413 more rows in the original file)

**Sheet: Verdict**

| Lot T40-P11: what passes, what is held |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lot status | NOT COMPLETE |   |   |   |   |   | How to use this workbook |
|   |   |   |   |   |   |   | 1. Fill only the yellow cells. Work left to right through the sheets. |
| Step | Result | What to do |   |   |   |   | 2. Setup: lot, dates, gauge checks. |
| Gauge checks in limit | NOT COMPLETE | Setup sheet. A check out of limit: reaction A4 |   |   |   |   | 3. Run record and Bond line: key each wafer as it comes off, before the next gate on checklist F-31. |
| Run record | NOT COMPLETE | Run record sheet. Out of limit: reaction A1, do not load the next wafer |   |   |   |   | 4. Rejects and map: list SAM and chip rejects. Paste ORI's fault map. |
| Seal scan, bond line, alignment | NOT COMPLETE | Bond line sheet, and list failed die on Rejects and map. Reactions A2 and A3 |   |   |   |   | 5. Probe 1, Argon hold, Probe 2: paste the QP-2 files as they are. |
| First probe, all die | NOT COMPLETE | Paste into Probe 1. Low wafer median: reaction A5, keep the wafer out of PV-1 |   |   |   |   | 6. Shear: cut the die the sheet lists, key wafer, die, force and failure location. |
| Argon hold | NOT COMPLETE | Argon hold sheet. Short, warm or wrong gas: reaction A6 |   |   |   |   | 7. This sheet tells you what is held and which reaction in QCP-031 section 10 applies. |
| Second probe, all die | NOT COMPLETE | Paste into Probe 2. Reactions A7 and A8. Do not re-probe a reject to get a pass |   |   |   |   | 8. Lot report (last sheet) fills itself. Print it or save it as PDF for ORI. |
| Shear sample | NOT COMPLETE | Shear sheet. Cut the die it lists. Any part under 45 N: reaction A9 |   |   |   |   | 9. Send this file too. ORI's system reads the first sheet, Die data, one row per die. |
| ORI acceptance of DR-031-01 | DO NOT SHIP | Key the date on Setup when K. Patel accepts. Nothing ships before that (SQR-07 7.3) |   |   |   |   | Keep this blank file as the master. Next lot: open the master, add the last lot's six Bond line rows to History (values only, Used Y, or N with the recorded cause), save as T40-P12. |
| Wafer by wafer | W1 | W2 | W3 | W4 | W5 | W6 |   |
| Run record | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Bond line, every site in 3.0 to 5.0 um | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Bond line charts | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Alignment | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Seal scan done | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Die read, first probe (412) | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Median Q, first probe |   |   |   |   |   |   |   |
| As-sealed pressure, median, Pa (1.2 at most) |   |   |   |   |   |   |   |
| First probe result | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Die read, second probe (412) | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Median argon rise, Pa (within 0.10 of 0) |   |   |   |   |   |   |   |
| Die that changed frequency over 2 Hz | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Readings with chuck outside 24.5 to 25.5 C | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Second probe result | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| R1 no resonance | 0 | 0 | 0 | 0 | 0 | 0 |   |
| R2 frequency | 0 | 0 | 0 | 0 | 0 | 0 |   |
| R3 Q under 62,000, first probe | 0 | 0 | 0 | 0 | 0 | 0 |   |
| R4 seal void or width | 0 | 0 | 0 | 0 | 0 | 0 |   |
| R5 chip or crack | 0 | 0 | 0 | 0 | 0 | 0 |   |
| R6 argon rise 0.60 Pa or more | 0 | 0 | 0 | 0 | 0 | 0 |   |
| R7 Q under 62,000, second probe only | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Rejected, total | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Seal screen failures (hold at 13) | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Die that pass | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Prime die used for shear | 0 | 0 | 0 | 0 | 0 | 0 |   |
| WAFER RESULT | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |
| Why held |   |   |   |   |   |   |   |
| Die to ship | 0 | 0 | 0 | 0 | 0 | 0 |   |

**Sheet: Setup**

| Setup |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells are yours to fill. White cells work themselves out. |   |   |   |   |   |   |
| Lot |   |   |   |   |   |   |
| Lot number | T40-P11 |   |   |   |   |   |
| ORI purchase order | 26-0418 |   | PO number is from the run log. Check it against the order for this lot. |   |   |   |
| Recipe and revision | BOND-AUAU-320 rev D |   |   |   |   |   |
| Cap plating batch (one for the lot) |   |   |   |   |   |   |
| Getter film lot |   |   |   |   |   |   |
| Getter pack opened |   |   | Last bond day |   | for this getter pack |   |
| Device wafers received |   |   |   |   |   |   |
| Last bond finished (date and time) |   |   | Due at ORI dock |   | 10 days from last bond |   |
| ORI accepted DR-031-01 on |   |   |   |   |   |   |
| Released or held by (name) |   |   |   |   |   |   |
| Release date |   |   |   |   |   |   |
| Wafers |   |   |   |   |   |   |
|   | W1 | W2 | W3 | W4 | W5 | W6 |
| ORI laser mark |   |   |   |   |   |   |
| In this lot? (Y or N) | Y | Y | Y | Y | Y | Y |
| Chart signal cleared by (engineer initials) |   |   |   |   |   |   |
| Held wafer: ORI written agreement to ship, reference |   |   |   |   |   |   |
| Gauge checks |   |   |   |   |   |   |
| Check | Reading | Low | High | Result |   |   |
| MX-2 step standard 4.00 um, before first wafer |   | 3.95 | 4.05 | NOT COMPLETE |   |   |
| MX-2 step standard 4.00 um, after last wafer |   | 3.95 | 4.05 | NOT COMPLETE |   |   |
| QP-2 reference die REF-1, before first probe |   | 71800 | 77800 | NOT COMPLETE |   |   |
| QP-2 reference die REF-1, before second probe |   | 71800 | 77800 | NOT COMPLETE |   |   |
| ST-1 with 50 N dead weight |   | 49.5 | 50.5 | NOT COMPLETE |   |   |
| Calibration dates |   |   |   |   |   |   |
| Tool | Due | In date through ship? |   |   |   |   |
| SB-6 | 2026-09-30 | NOT COMPLETE |   |   |   |   |
| SAM-1 | 2026-11-14 | NOT COMPLETE |   |   |   |   |
| MX-2 | 2027-02-12 | NOT COMPLETE |   |   |   |   |
| QP-2 | 2026-10-08 | NOT COMPLETE |   |   |   |   |
| PV-1 relief valve | 2027-03-03 | NOT COMPLETE |   |   |   |   |
| ST-1 | 2026-08-21 | NOT COMPLETE |   |   |   |   |

**Sheet: Run record**

| Run record, SB-6, recipe BOND-AUAU-320 rev D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read every value off the SB-6 log after the run. The bonder only logs an alarm, it does not stop. Out of limit turns red: reaction A1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting | Low | High | W1 | W2 | W3 | W4 | W5 | W6 |   |   |   |   |   |   |
| Bond date |   |   |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Start time |   |   |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Operator |   |   |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Recipe revision on screen | D | D |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Pressure before ramp, mbar |   | 0.0001 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Ramp, C/min | 15 | 25 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Soak temperature, lowest, C | 320 | 328 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Soak temperature, highest, C | 320 | 328 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Soak time, min | 30 | 35 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Chamber before contact, mbar |   | 0 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Force ramp, kN/s | 0.8 | 1.2 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Force in hold, lowest, kN | 27 | 29 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Force in hold, highest, kN | 27 | 29 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Hold temperature, lowest, C | 315 | 326 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Hold temperature, highest, C | 315 | 326 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Hold time, min | 25 | 28 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Force released at, C |   | 200 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Vented at, C |   | 80 |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Pressed once, no abort (Y) | Y | Y |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| No manual control (Y) | Y | Y |   |   |   |   |   |   | 2 | 2 | 2 | 2 | 2 | 2 |
| Wafer result |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |   |   |   |   |   |   |
| First setting out of limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Getter pack, days open at bond (45 at most) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bond line**

| Seal scan, bond line and alignment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nine fixed sites, um. Sites 1 to 5: centre, then N E S W at 18 mm. Sites 6 to 9: NE SE SW NW at 40 mm. Key W1 before W2 is loaded, and each later wafer before the wafer two behind it is loaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wafer | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | Mean | Range | Every site 3.0 to 5.0 | Wafer mean chart | Range chart | Run on one side |
| W1 |   |   |   |   |   |   |   |   |   |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |
| W2 |   |   |   |   |   |   |   |   |   |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |
| W3 |   |   |   |   |   |   |   |   |   |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |
| W4 |   |   |   |   |   |   |   |   |   |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |
| W5 |   |   |   |   |   |   |   |   |   |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |
| W6 |   |   |   |   |   |   |   |   |   |   |   | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE | NOT COMPLETE |
| Is the chart OK? |   |   |   | NOT COMPLETE |   |   |   |   |   |   |   |   |   |   |   |
| Bond-line capability, Ppk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| History (34 wafers) |   |   |   | 1.1809 |   | Target 1.33. Under target: nine sites on every wafer, hold any wafer with a site out, report to ORI each quarter (SQR-07 5.1.3). |   |   |   |   |   |   |   |   |   |
| History and this lot |   |   |   | 1.1809 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rejects and map**

| Scan and saw rejects, and the ORI die map |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Left: every die failed at SAM (R4) or chipped or cracked (R5). Right: paste ORI's map of known faults and, if they send it, Q in vacuum. |   |   |   |   |   |   |   |   |
| Wafer | Die | Code | Note (void, width in pixels, chip) | Wafer | Die | Known fault (Y) | ORI vacuum Q |   |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |
|   |   |   |   |   |   |   |   | - |

… (943 more rows in the original file)

**Sheet: Probe 1**

| date | operator | session | wafer | die | reading | chuck\_C | f0\_Hz | Q | key | How to fill |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   | W1 | 1 |   |   |   |   | W1-1 | Paste the QP-2 file here, columns in the order shown, values only (Paste Special, Values). |   |
|   |   |   | W1 | 2 |   |   |   |   | W1-2 |   |   |
|   |   |   | W1 | 3 |   |   |   |   | W1-3 |   |   |
|   |   |   | W1 | 4 |   |   |   |   | W1-4 | One file for the lot: paste at A2. One file per wafer: W1 at A2, W2 at A414, W3 at A826, W4 at A1238, W5 at A1650, W6 at A2062. |   |
|   |   |   | W1 | 5 |   |   |   |   | W1-5 |   |   |
|   |   |   | W1 | 6 |   |   |   |   | W1-6 |   |   |
|   |   |   | W1 | 7 |   |   |   |   | W1-7 | Any order of die is fine. The first reading of a die counts, later ones are ignored. |   |
|   |   |   | W1 | 8 |   |   |   |   | W1-8 |   |   |
|   |   |   | W1 | 9 |   |   |   |   | W1-9 |   |   |
|   |   |   | W1 | 10 |   |   |   |   | W1-10 | Keying by hand: wafer and die are already there. No resonance: key Q as 0. |   |
|   |   |   | W1 | 11 |   |   |   |   | W1-11 |   |   |
|   |   |   | W1 | 12 |   |   |   |   | W1-12 |   |   |
|   |   |   | W1 | 13 |   |   |   |   | W1-13 |   |   |
|   |   |   | W1 | 14 |   |   |   |   | W1-14 | Readings on this sheet | 0 |
|   |   |   | W1 | 15 |   |   |   |   | W1-15 | Die with no resonance (Q blank or 0) | 0 |
|   |   |   | W1 | 16 |   |   |   |   | W1-16 | Readings not matched to a die, or repeated | 0 |
|   |   |   | W1 | 17 |   |   |   |   | W1-17 | Must be 0. If not, the wafer or die column is wrong. |   |
|   |   |   | W1 | 18 |   |   |   |   | W1-18 |   |   |
|   |   |   | W1 | 19 |   |   |   |   | W1-19 |   |   |
|   |   |   | W1 | 20 |   |   |   |   | W1-20 |   |   |
|   |   |   | W1 | 21 |   |   |   |   | W1-21 |   |   |
|   |   |   | W1 | 22 |   |   |   |   | W1-22 |   |   |
|   |   |   | W1 | 23 |   |   |   |   | W1-23 |   |   |
|   |   |   | W1 | 24 |   |   |   |   | W1-24 |   |   |
|   |   |   | W1 | 25 |   |   |   |   | W1-25 |   |   |
|   |   |   | W1 | 26 |   |   |   |   | W1-26 |   |   |
|   |   |   | W1 | 27 |   |   |   |   | W1-27 |   |   |
|   |   |   | W1 | 28 |   |   |   |   | W1-28 |   |   |
|   |   |   | W1 | 29 |   |   |   |   | W1-29 |   |   |
|   |   |   | W1 | 30 |   |   |   |   | W1-30 |   |   |
|   |   |   | W1 | 31 |   |   |   |   | W1-31 |   |   |
|   |   |   | W1 | 32 |   |   |   |   | W1-32 |   |   |
|   |   |   | W1 | 33 |   |   |   |   | W1-33 |   |   |
|   |   |   | W1 | 34 |   |   |   |   | W1-34 |   |   |
|   |   |   | W1 | 35 |   |   |   |   | W1-35 |   |   |
|   |   |   | W1 | 36 |   |   |   |   | W1-36 |   |   |
|   |   |   | W1 | 37 |   |   |   |   | W1-37 |   |   |
|   |   |   | W1 | 38 |   |   |   |   | W1-38 |   |   |
|   |   |   | W1 | 39 |   |   |   |   | W1-39 |   |   |
|   |   |   | W1 | 40 |   |   |   |   | W1-40 |   |   |
|   |   |   | W1 | 41 |   |   |   |   | W1-41 |   |   |
|   |   |   | W1 | 42 |   |   |   |   | W1-42 |   |   |
|   |   |   | W1 | 43 |   |   |   |   | W1-43 |   |   |
|   |   |   | W1 | 44 |   |   |   |   | W1-44 |   |   |
|   |   |   | W1 | 45 |   |   |   |   | W1-45 |   |   |
|   |   |   | W1 | 46 |   |   |   |   | W1-46 |   |   |
|   |   |   | W1 | 47 |   |   |   |   | W1-47 |   |   |
|   |   |   | W1 | 48 |   |   |   |   | W1-48 |   |   |
|   |   |   | W1 | 49 |   |   |   |   | W1-49 |   |   |
|   |   |   | W1 | 50 |   |   |   |   | W1-50 |   |   |
|   |   |   | W1 | 51 |   |   |   |   | W1-51 |   |   |
|   |   |   | W1 | 52 |   |   |   |   | W1-52 |   |   |
|   |   |   | W1 | 53 |   |   |   |   | W1-53 |   |   |
|   |   |   | W1 | 54 |   |   |   |   | W1-54 |   |   |
|   |   |   | W1 | 55 |   |   |   |   | W1-55 |   |   |
|   |   |   | W1 | 56 |   |   |   |   | W1-56 |   |   |
|   |   |   | W1 | 57 |   |   |   |   | W1-57 |   |   |
|   |   |   | W1 | 58 |   |   |   |   | W1-58 |   |   |
|   |   |   | W1 | 59 |   |   |   |   | W1-59 |   |   |

… (2,741 more rows in the original file)

**Sheet: Argon hold**

| Argon hold, PV-1 |   |   |
|---|---|---|
| Set 3.9 bar gauge argon. Two purges. 82 counted hours. Door shut to door open no more than 84 h. |   |   |
| Entry | Reading | Limit and what to do |
| Gas confirmed at the panel and cylinder (type Ar) |   | Ar. Not nitrogen, not air: the getter eats those and hides the leak |
| Door shut |   | Lot P11 plan: Fri 06/26 by 19:00 |
| Purges done (fill to 3.9 bar g, vent to 0) |   | 2 or more |
| At 3.9 bar g |   | Count starts here |
| Lowest gauge reading, bar g |   | 3.8 or more |
| Highest gauge reading, bar g |   | 4.0 or less |
| Hours spent under 3.8 bar g |   | These do not count. Key 0 if none |
| Lowest vessel temperature, C |   | 15 or more |
| Highest vessel temperature, C |   | 30 or less (ICD note 9) |
| Vent started |   | Count stops here |
| Door open |   | Lot P11 plan: Tue 06/30 07:00 |
| Short or high hold accepted by (engineer initials) |   | Only for 74 to 82 h, or a reading over 4.0 bar g |
| Result |   |   |
| Counted hours at pressure |   | 82 or more. 74 to 82: engineer decides. Under 74: hold the lot |
| Door shut to door open, h |   | 84 or less, or the ship date is at risk |
| Argon a limit part takes up in this hold, Pa |   | 1.06 at 3.9 bar g and 82 h |
| Chance of rejecting a limit part (die with Q 75,300) |   | 90 % or more (SQR-07 5.3.2) |
| Argon hold result | NOT COMPLETE | Hold or engineer: reaction A6 |

**Sheet: Probe 2**

| date | operator | session | wafer | die | reading | chuck\_C | f0\_Hz | Q | key | How to fill |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   | W1 | 1 |   |   |   |   | W1-1 | Paste the QP-2 file here, columns in the order shown, values only (Paste Special, Values). |   |
|   |   |   | W1 | 2 |   |   |   |   | W1-2 |   |   |
|   |   |   | W1 | 3 |   |   |   |   | W1-3 |   |   |
|   |   |   | W1 | 4 |   |   |   |   | W1-4 | One file for the lot: paste at A2. One file per wafer: W1 at A2, W2 at A414, W3 at A826, W4 at A1238, W5 at A1650, W6 at A2062. |   |
|   |   |   | W1 | 5 |   |   |   |   | W1-5 |   |   |
|   |   |   | W1 | 6 |   |   |   |   | W1-6 |   |   |
|   |   |   | W1 | 7 |   |   |   |   | W1-7 | Any order of die is fine. The first reading of a die counts, later ones are ignored. |   |
|   |   |   | W1 | 8 |   |   |   |   | W1-8 |   |   |
|   |   |   | W1 | 9 |   |   |   |   | W1-9 |   |   |
|   |   |   | W1 | 10 |   |   |   |   | W1-10 | Keying by hand: wafer and die are already there. No resonance: key Q as 0. |   |
|   |   |   | W1 | 11 |   |   |   |   | W1-11 |   |   |
|   |   |   | W1 | 12 |   |   |   |   | W1-12 |   |   |
|   |   |   | W1 | 13 |   |   |   |   | W1-13 |   |   |
|   |   |   | W1 | 14 |   |   |   |   | W1-14 | Readings on this sheet | 0 |
|   |   |   | W1 | 15 |   |   |   |   | W1-15 | Die with no resonance (Q blank or 0) | 0 |
|   |   |   | W1 | 16 |   |   |   |   | W1-16 | Readings not matched to a die, or repeated | 0 |
|   |   |   | W1 | 17 |   |   |   |   | W1-17 | Must be 0. If not, the wafer or die column is wrong. |   |
|   |   |   | W1 | 18 |   |   |   |   | W1-18 |   |   |
|   |   |   | W1 | 19 |   |   |   |   | W1-19 |   |   |
|   |   |   | W1 | 20 |   |   |   |   | W1-20 |   |   |
|   |   |   | W1 | 21 |   |   |   |   | W1-21 |   |   |
|   |   |   | W1 | 22 |   |   |   |   | W1-22 |   |   |
|   |   |   | W1 | 23 |   |   |   |   | W1-23 |   |   |
|   |   |   | W1 | 24 |   |   |   |   | W1-24 |   |   |
|   |   |   | W1 | 25 |   |   |   |   | W1-25 |   |   |
|   |   |   | W1 | 26 |   |   |   |   | W1-26 |   |   |
|   |   |   | W1 | 27 |   |   |   |   | W1-27 |   |   |
|   |   |   | W1 | 28 |   |   |   |   | W1-28 |   |   |
|   |   |   | W1 | 29 |   |   |   |   | W1-29 |   |   |
|   |   |   | W1 | 30 |   |   |   |   | W1-30 |   |   |
|   |   |   | W1 | 31 |   |   |   |   | W1-31 |   |   |
|   |   |   | W1 | 32 |   |   |   |   | W1-32 |   |   |
|   |   |   | W1 | 33 |   |   |   |   | W1-33 |   |   |
|   |   |   | W1 | 34 |   |   |   |   | W1-34 |   |   |
|   |   |   | W1 | 35 |   |   |   |   | W1-35 |   |   |
|   |   |   | W1 | 36 |   |   |   |   | W1-36 |   |   |
|   |   |   | W1 | 37 |   |   |   |   | W1-37 |   |   |
|   |   |   | W1 | 38 |   |   |   |   | W1-38 |   |   |
|   |   |   | W1 | 39 |   |   |   |   | W1-39 |   |   |
|   |   |   | W1 | 40 |   |   |   |   | W1-40 |   |   |
|   |   |   | W1 | 41 |   |   |   |   | W1-41 |   |   |
|   |   |   | W1 | 42 |   |   |   |   | W1-42 |   |   |
|   |   |   | W1 | 43 |   |   |   |   | W1-43 |   |   |
|   |   |   | W1 | 44 |   |   |   |   | W1-44 |   |   |
|   |   |   | W1 | 45 |   |   |   |   | W1-45 |   |   |
|   |   |   | W1 | 46 |   |   |   |   | W1-46 |   |   |
|   |   |   | W1 | 47 |   |   |   |   | W1-47 |   |   |
|   |   |   | W1 | 48 |   |   |   |   | W1-48 |   |   |
|   |   |   | W1 | 49 |   |   |   |   | W1-49 |   |   |
|   |   |   | W1 | 50 |   |   |   |   | W1-50 |   |   |
|   |   |   | W1 | 51 |   |   |   |   | W1-51 |   |   |
|   |   |   | W1 | 52 |   |   |   |   | W1-52 |   |   |
|   |   |   | W1 | 53 |   |   |   |   | W1-53 |   |   |
|   |   |   | W1 | 54 |   |   |   |   | W1-54 |   |   |
|   |   |   | W1 | 55 |   |   |   |   | W1-55 |   |   |
|   |   |   | W1 | 56 |   |   |   |   | W1-56 |   |   |
|   |   |   | W1 | 57 |   |   |   |   | W1-57 |   |   |
|   |   |   | W1 | 58 |   |   |   |   | W1-58 |   |   |
|   |   |   | W1 | 59 |   |   |   |   | W1-59 |   |   |

… (2,741 more rows in the original file)

**Sheet: Shear**

| Shear sample: 45 die, none under 45 N |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cut list fills in once the second probe is complete. Copy wafer and die to the right-hand table as you cut them (Paste Special, Values), then key force and failure location. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result |   | NOT COMPLETE | 0 of 45 passed, 0 failed, 0 prime die used (24 at most) |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Wafer | Die | Why this die | No. | Wafer | Die | Force, N | Failure location | Check | Wafer | R1+R2 | Pass die | In sample? | Reject die used | Prime die used |
| 1 |   |   |   | 1 |   |   |   |   |   | W1 | 0 | 0 | 1 | 0 | 4 |
| 2 |   |   |   | 2 |   |   |   |   |   | W2 | 0 | 0 | 1 | 0 | 4 |
| 3 |   |   |   | 3 |   |   |   |   |   | W3 | 0 | 0 | 1 | 0 | 4 |
| 4 |   |   |   | 4 |   |   |   |   |   | W4 | 0 | 0 | 1 | 0 | 4 |
| 5 |   |   |   | 5 |   |   |   |   |   | W5 | 0 | 0 | 1 | 0 | 4 |
| 6 |   |   |   | 6 |   |   |   |   |   | W6 | 0 | 0 | 1 | 0 | 4 |
| 7 |   |   |   | 7 |   |   |   |   |   | Total | 0 | 0 |   | 0 | 24 |
| 8 |   |   |   | 8 |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   | 9 |   |   |   |   |   | Most reject die taken from one wafer |   |   |   |   | 45 |
| 10 |   |   |   | 10 |   |   |   |   |   | Prime die needed, 24 at most |   |   |   |   | 24 |
| 11 |   |   |   | 11 |   |   |   |   |   | Level each wafer is filled to |   |   |   |   | 4 |
| 12 |   |   |   | 12 |   |   |   |   |   | Left over, one more to each |   |   |   |   | 0 |
| 13 |   |   |   | 13 |   |   |   |   |   | R3 die to make up 45 |   |   |   |   | 21 |
| 14 |   |   |   | 14 |   |   |   |   |   | Second probe complete (1 = list is final) |   |   |   |   | 0 |
| 15 |   |   |   | 15 |   |   |   |   |   | level | rejects | prime |   |   |   |
| 16 |   |   |   | 16 |   |   |   |   |   | 1 | 0 | 6 |   |   |   |
| 17 |   |   |   | 17 |   |   |   |   |   | 2 | 0 | 12 |   |   |   |
| 18 |   |   |   | 18 |   |   |   |   |   | 3 | 0 | 18 |   |   |   |
| 19 |   |   |   | 19 |   |   |   |   |   | 4 | 0 | 24 |   |   |   |
| 20 |   |   |   | 20 |   |   |   |   |   | 5 | 0 | 30 |   |   |   |
| 21 |   |   |   | 21 |   |   |   |   |   | 6 | 0 | 36 |   |   |   |
| 22 |   |   |   | 22 |   |   |   |   |   | 7 | 0 | 42 |   |   |   |
| 23 |   |   |   | 23 |   |   |   |   |   | 8 | 0 | 48 |   |   |   |
| 24 |   |   |   | 24 |   |   |   |   |   | 9 | 0 | 54 |   |   |   |
| 25 |   |   |   | 25 |   |   |   |   |   | 10 | 0 | 60 |   |   |   |
| 26 |   |   |   | 26 |   |   |   |   |   | 11 | 0 | 66 |   |   |   |
| 27 |   |   |   | 27 |   |   |   |   |   | 12 | 0 | 72 |   |   |   |
| 28 |   |   |   | 28 |   |   |   |   |   | 13 | 0 | 78 |   |   |   |
| 29 |   |   |   | 29 |   |   |   |   |   | 14 | 0 | 84 |   |   |   |
| 30 |   |   |   | 30 |   |   |   |   |   | 15 | 0 | 90 |   |   |   |
| 31 |   |   |   | 31 |   |   |   |   |   | 16 | 0 | 96 |   |   |   |
| 32 |   |   |   | 32 |   |   |   |   |   | 17 | 0 | 102 |   |   |   |
| 33 |   |   |   | 33 |   |   |   |   |   | 18 | 0 | 108 |   |   |   |
| 34 |   |   |   | 34 |   |   |   |   |   | 19 | 0 | 114 |   |   |   |
| 35 |   |   |   | 35 |   |   |   |   |   | 20 | 0 | 120 |   |   |   |
| 36 |   |   |   | 36 |   |   |   |   |   | 21 | 0 | 126 |   |   |   |
| 37 |   |   |   | 37 |   |   |   |   |   | 22 | 0 | 132 |   |   |   |
| 38 |   |   |   | 38 |   |   |   |   |   | 23 | 0 | 138 |   |   |   |
| 39 |   |   |   | 39 |   |   |   |   |   | 24 | 0 | 144 |   |   |   |
| 40 |   |   |   | 40 |   |   |   |   |   | 25 | 0 | 150 |   |   |   |
| 41 |   |   |   | 41 |   |   |   |   |   | 26 | 0 | 156 |   |   |   |
| 42 |   |   |   | 42 |   |   |   |   |   | 27 | 0 | 162 |   |   |   |
| 43 |   |   |   | 43 |   |   |   |   |   | 28 | 0 | 168 |   |   |   |
| 44 |   |   |   | 44 |   |   |   |   |   | 29 | 0 | 174 |   |   |   |
| 45 |   |   |   | 45 |   |   |   |   |   | 30 | 0 | 180 |   |   |   |
|   |   |   |   | 46 |   |   |   |   |   | 31 | 0 | 186 |   |   |   |
|   |   |   |   | 47 |   |   |   |   |   | 32 | 0 | 192 |   |   |   |
|   |   |   |   | 48 |   |   |   |   |   | 33 | 0 | 198 |   |   |   |
|   |   |   |   | 49 |   |   |   |   |   | 34 | 0 | 204 |   |   |   |
|   |   |   |   | 50 |   |   |   |   |   | 35 | 0 | 210 |   |   |   |
|   |   |   |   | 51 |   |   |   |   |   | 36 | 0 | 216 |   |   |   |
|   |   |   |   | 52 |   |   |   |   |   | 37 | 0 | 222 |   |   |   |
|   |   |   |   | 53 |   |   |   |   |   | 38 | 0 | 228 |   |   |   |
|   |   |   |   | 54 |   |   |   |   |   | 39 | 0 | 234 |   |   |   |
|   |   |   |   | 55 |   |   |   |   |   | 40 | 0 | 240 |   |   |   |
|   |   |   |   | 56 |   |   |   |   |   | 41 | 0 | 246 |   |   |   |

… (4 more rows and more columns in the original file)

**Sheet: Charts**

| Bond-line charts, recipe rev D | wafer | history | left out | this lot | LCL | centre | UCL | range | range, this lot | range centre | range UCL | side | run | hist row | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Is the chart OK? NOT COMPLETE | P04-W1 | 3.3856 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.36 | -1 | 0.36 | 0.65 | -1 | 1 | 19 |   |
| One dot is one wafer. Each wafer is its own press run, so the wafer is what the bonder controls. Orange squares were left out of the limits for a recorded cause (History sheet). Last six places are this lot. | P04-W2 | 3.8622 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.36 | -1 | 0.36 | 0.65 | 1 | 1 | 20 |   |
|   | P04-W3 | 4.0478 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.41 | -1 | 0.36 | 0.65 | 1 | 2 | 21 |   |
|   | P04-W4 | 3.6456 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.38 | -1 | 0.36 | 0.65 | -1 | 1 | 22 |   |
|   | P04-W5 | 3.8156 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.38 | -1 | 0.36 | 0.65 | 1 | 1 | 23 |   |
|   | P04-W6 | 3.9778 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.36 | -1 | 0.36 | 0.65 | 1 | 2 | 24 |   |
|   | P05-W1 | 3.7044 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.39 | -1 | 0.36 | 0.65 | -1 | 1 | 25 |   |
|   | P05-W2 | 3.5811 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.32 | -1 | 0.36 | 0.65 | -1 | 2 | 26 |   |
|   | P05-W3 | 3.7167 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.29 | -1 | 0.36 | 0.65 | -1 | 3 | 27 |   |
|   | P05-W4 | 4.4633 | 4.4633 | -1 | 3.22 | 3.73 | 4.25 | 0.43 | -1 | 0.36 | 0.65 | -1 | 3 | 28 |   |
|   | P05-W5 | 3.7056 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.33 | -1 | 0.36 | 0.65 | -1 | 4 | 29 |   |
|   | P05-W6 | 3.5033 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.25 | -1 | 0.36 | 0.65 | -1 | 5 | 30 |   |
|   | P06-W1 | 3.3711 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.38 | -1 | 0.36 | 0.65 | -1 | 6 | 31 |   |
|   | P06-W2 | 3.8122 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.45 | -1 | 0.36 | 0.65 | 1 | 1 | 32 |   |
|   | P06-W3 | 3.6967 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.47 | -1 | 0.36 | 0.65 | -1 | 1 | 33 |   |
|   | P06-W4 | 3.5067 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.48 | -1 | 0.36 | 0.65 | -1 | 2 | 34 |   |
|   | P06-W5 | 3.8122 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.19 | -1 | 0.36 | 0.65 | 1 | 1 | 35 |   |
|   | P06-W6 | 3.5067 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.33 | -1 | 0.36 | 0.65 | -1 | 1 | 36 |   |
|   | P07-W1 | 3.7189 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.42 | -1 | 0.36 | 0.65 | -1 | 2 | 37 |   |
|   | P07-W2 | 3.8556 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.36 | -1 | 0.36 | 0.65 | 1 | 1 | 38 |   |
|   | P07-W3 | 3.6433 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.36 | -1 | 0.36 | 0.65 | -1 | 1 | 39 |   |
|   | P07-W4 | 3.9311 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.32 | -1 | 0.36 | 0.65 | 1 | 1 | 40 |   |
|   | P07-W5 | 3.7489 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.38 | -1 | 0.36 | 0.65 | 1 | 2 | 41 |   |
|   | P07-W6 | 3.6411 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.4 | -1 | 0.36 | 0.65 | -1 | 1 | 42 |   |
|   | P08-W1 | 3.4011 | 3.4011 | -1 | 3.22 | 3.73 | 4.25 | 0.42 | -1 | 0.36 | 0.65 | -1 | 1 | 43 |   |
|   | P08-W2 | 3.4411 | 3.4411 | -1 | 3.22 | 3.73 | 4.25 | 0.4 | -1 | 0.36 | 0.65 | -1 | 1 | 44 |   |
|   | P08-W3 | 3.3544 | 3.3544 | -1 | 3.22 | 3.73 | 4.25 | 0.3 | -1 | 0.36 | 0.65 | -1 | 1 | 45 |   |
|   | P08-W4 | 3.4911 | 3.4911 | -1 | 3.22 | 3.73 | 4.25 | 0.47 | -1 | 0.36 | 0.65 | -1 | 1 | 46 |   |
|   | P08-W5 | 3.1878 | 3.1878 | -1 | 3.22 | 3.73 | 4.25 | 0.39 | -1 | 0.36 | 0.65 | -1 | 1 | 47 |   |
|   | P08-W6 | 3.5044 | 3.5044 | -1 | 3.22 | 3.73 | 4.25 | 0.29 | -1 | 0.36 | 0.65 | -1 | 1 | 48 |   |
|   | P09-W1 | 3.7389 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.37 | -1 | 0.36 | 0.65 | 1 | 1 | 49 |   |
|   | P09-W2 | 3.1056 | 3.1056 | -1 | 3.22 | 3.73 | 4.25 | 0.25 | -1 | 0.36 | 0.65 | 1 | 1 | 50 |   |
|   | P09-W3 | 3.8056 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.47 | -1 | 0.36 | 0.65 | 1 | 2 | 51 |   |
|   | P09-W4 | 3.8678 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.31 | -1 | 0.36 | 0.65 | 1 | 3 | 52 |   |
|   | P09-W5 | 3.89 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.28 | -1 | 0.36 | 0.65 | 1 | 4 | 53 |   |
|   | P09-W6 | 3.7344 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.21 | -1 | 0.36 | 0.65 | 1 | 5 | 54 |   |
|   | P10-W1 | 3.7422 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.27 | -1 | 0.36 | 0.65 | 1 | 6 | 55 |   |
|   | P10-W2 | 3.6389 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.46 | -1 | 0.36 | 0.65 | -1 | 1 | 56 |   |
|   | P10-W3 | 3.4678 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.38 | -1 | 0.36 | 0.65 | -1 | 2 | 57 |   |
|   | P10-W4 | 4.02 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.28 | -1 | 0.36 | 0.65 | 1 | 1 | 58 |   |
|   | P10-W5 | 4.07 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.31 | -1 | 0.36 | 0.65 | 1 | 2 | 59 |   |
|   | P10-W6 | 3.7889 | -1 | -1 | 3.22 | 3.73 | 4.25 | 0.46 | -1 | 0.36 | 0.65 | 1 | 3 | 60 |   |
|   | P11-W1 |   |   | -1 | 3.22 | 3.73 | 4.25 |   | -1 | 0.36 | 0.65 | 1 | 3 |   |   |
|   | P11-W2 |   |   | -1 | 3.22 | 3.73 | 4.25 |   | -1 | 0.36 | 0.65 | 1 | 3 |   |   |
|   | P11-W3 |   |   | -1 | 3.22 | 3.73 | 4.25 |   | -1 | 0.36 | 0.65 | 1 | 3 |   |   |
|   | P11-W4 |   |   | -1 | 3.22 | 3.73 | 4.25 |   | -1 | 0.36 | 0.65 | 1 | 3 |   |   |
|   | P11-W5 |   |   | -1 | 3.22 | 3.73 | 4.25 |   | -1 | 0.36 | 0.65 | 1 | 3 |   |   |
|   | P11-W6 |   |   | -1 | 3.22 | 3.73 | 4.25 |   | -1 | 0.36 | 0.65 | 1 | 3 |   |   |

(2 charts on this sheet)

**Sheet: History**

| Bond-line history, um |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the run log workbook. Used = Y feeds the limits. Add finished lots underneath, values only. Limits need 25 wafers on the recipe in use (SQR-07 5.1.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Wafer | Bonded | Measured | Rev | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | Mean | Range |
| T40-P01 | W1 | 2026-02-10 | 2026-02-12 | C | 4.38 | 4.38 | 4.38 | 4.44 | 4.23 | 4.21 | 4.11 | 4.02 | 4.06 | 4.2456 | 0.42 |
| T40-P01 | W2 | 2026-02-10 | 2026-02-12 | C | 4.35 | 4.37 | 4.51 | 4.44 | 4.45 | 4.31 | 4.24 | 4.1 | 4.35 | 4.3467 | 0.41 |
| T40-P01 | W3 | 2026-02-10 | 2026-02-12 | C | 4.19 | 4.11 | 4.15 | 4.14 | 4.09 | 4.09 | 3.86 | 4.09 | 3.81 | 4.0589 | 0.38 |
| T40-P01 | W4 | 2026-02-10 | 2026-02-12 | C | 4.56 | 4.6 | 4.73 | 4.34 | 4.53 | 4.5 | 4.53 | 4.59 | 4.49 | 4.5411 | 0.39 |
| T40-P01 | W5 | 2026-02-10 | 2026-02-12 | C | 4.52 | 4.48 | 4.47 | 4.54 | 4.47 | 4.4 | 4.49 | 4.46 | 4.28 | 4.4567 | 0.26 |
| T40-P01 | W6 | 2026-02-10 | 2026-02-12 | C | 4.48 | 4.29 | 4.18 | 4.24 | 4.41 | 4.21 | 4.19 | 4.32 | 4.11 | 4.27 | 0.37 |
| T40-P02 | W1 | 2026-02-24 | 2026-02-26 | C | 4.8 | 4.71 | 4.96 | 4.62 | 4.69 | 4.61 | 4.52 | 4.6 | 4.66 | 4.6856 | 0.44 |
| T40-P02 | W2 | 2026-02-24 | 2026-02-26 | C | 4.44 | 4.5 | 4.6 | 4.54 | 4.19 | 4.42 | 4.35 | 4.33 | 4.16 | 4.3922 | 0.44 |
| T40-P02 | W3 | 2026-02-24 | 2026-02-26 | C | 4.32 | 4.16 | 4.43 | 4.37 | 4.29 | 4.08 | 4.3 | 4.25 | 4.26 | 4.2733 | 0.35 |
| T40-P02 | W4 | 2026-02-24 | 2026-02-26 | C | 4.59 | 4.29 | 4.51 | 4.09 | 4.33 | 4.19 | 3.92 | 4.13 | 4.04 | 4.2322 | 0.67 |
| T40-P02 | W5 | 2026-02-24 | 2026-02-26 | C | 4.11 | 4.02 | 4.18 | 4.17 | 4.16 | 3.94 | 3.96 | 4.2 | 3.96 | 4.0778 | 0.26 |
| T40-P02 | W6 | 2026-02-24 | 2026-02-26 | C | 4.36 | 4.42 | 4.47 | 4.44 | 4.41 | 4.32 | 4.22 | 4.32 | 4.13 | 4.3433 | 0.34 |
| T40-P03 | W1 | 2026-03-17 | 2026-03-19 | C | 4.52 | 4.29 | 4.47 | 4.41 | 4.26 | 4.1 | 4.09 | 4.17 | 4.28 | 4.2878 | 0.43 |
| T40-P03 | W2 | 2026-03-17 | 2026-03-19 | C | 4.58 | 4.64 | 4.37 | 4.2 | 4.26 | 4.09 | 4.21 | 4.25 | 4.4 | 4.3333 | 0.55 |
| T40-P03 | W3 | 2026-03-17 | 2026-03-19 | C | 4.15 | 4.1 | 4.12 | 4.05 | 4.33 | 3.98 | 3.99 | 4.08 | 4 | 4.0889 | 0.35 |
| T40-P03 | W4 | 2026-03-17 | 2026-03-19 | C | 4.59 | 4.64 | 4.62 | 4.64 | 4.75 | 4.48 | 4.34 | 4.56 | 4.42 | 4.56 | 0.41 |
| T40-P03 | W5 | 2026-03-17 | 2026-03-19 | C | 4.54 | 4.68 | 4.53 | 4.38 | 4.51 | 4.46 | 4.35 | 4.36 | 4.3 | 4.4567 | 0.38 |
| T40-P03 | W6 | 2026-03-17 | 2026-03-19 | C | 4.26 | 4.42 | 4.35 | 4.15 | 4.41 | 4.18 | 4.19 | 4.21 | 4.28 | 4.2722 | 0.27 |
| T40-P04 | W1 | 2026-04-14 | 2026-04-16 | D | 3.52 | 3.53 | 3.47 | 3.3 | 3.35 | 3.37 | 3.49 | 3.17 | 3.27 | 3.3856 | 0.36 |
| T40-P04 | W2 | 2026-04-14 | 2026-04-16 | D | 3.97 | 3.95 | 4.02 | 3.96 | 3.75 | 3.75 | 3.66 | 3.79 | 3.91 | 3.8622 | 0.36 |
| T40-P04 | W3 | 2026-04-14 | 2026-04-16 | D | 4.3 | 4.16 | 4.14 | 4.11 | 3.95 | 3.89 | 3.95 | 3.99 | 3.94 | 4.0478 | 0.41 |
| T40-P04 | W4 | 2026-04-14 | 2026-04-16 | D | 3.64 | 3.59 | 3.9 | 3.68 | 3.78 | 3.58 | 3.55 | 3.57 | 3.52 | 3.6456 | 0.38 |
| T40-P04 | W5 | 2026-04-14 | 2026-04-16 | D | 4 | 3.74 | 3.88 | 3.83 | 3.82 | 3.81 | 3.9 | 3.62 | 3.74 | 3.8156 | 0.38 |
| T40-P04 | W6 | 2026-04-14 | 2026-04-16 | D | 4.16 | 3.87 | 4.09 | 3.98 | 3.99 | 3.99 | 3.8 | 3.94 | 3.98 | 3.9778 | 0.36 |
| T40-P05 | W1 | 2026-04-22 | 2026-04-24 | D | 3.7 | 3.96 | 3.65 | 3.87 | 3.68 | 3.64 | 3.57 | 3.65 | 3.62 | 3.7044 | 0.39 |
| T40-P05 | W2 | 2026-04-22 | 2026-04-24 | D | 3.71 | 3.76 | 3.6 | 3.44 | 3.7 | 3.47 | 3.58 | 3.52 | 3.45 | 3.5811 | 0.32 |
| T40-P05 | W3 | 2026-04-22 | 2026-04-24 | D | 3.89 | 3.83 | 3.68 | 3.65 | 3.68 | 3.8 | 3.69 | 3.6 | 3.63 | 3.7167 | 0.29 |
| T40-P05 | W4 | 2026-04-22 | 2026-04-24 | D | 4.48 | 4.51 | 4.63 | 4.61 | 4.61 | 4.34 | 4.42 | 4.2 | 4.37 | 4.4633 | 0.43 |
| T40-P05 | W5 | 2026-04-22 | 2026-04-24 | D | 3.72 | 3.85 | 3.72 | 3.7 | 3.8 | 3.79 | 3.52 | 3.69 | 3.56 | 3.7056 | 0.33 |
| T40-P05 | W6 | 2026-04-22 | 2026-04-24 | D | 3.57 | 3.61 | 3.56 | 3.52 | 3.57 | 3.43 | 3.42 | 3.36 | 3.49 | 3.5033 | 0.25 |
| T40-P06 | W1 | 2026-04-29 | 2026-05-01 | D | 3.53 | 3.38 | 3.54 | 3.33 | 3.22 | 3.39 | 3.43 | 3.16 | 3.36 | 3.3711 | 0.38 |
| T40-P06 | W2 | 2026-04-29 | 2026-05-01 | D | 3.83 | 3.94 | 3.8 | 3.97 | 4 | 3.72 | 3.72 | 3.78 | 3.55 | 3.8122 | 0.45 |
| T40-P06 | W3 | 2026-04-29 | 2026-05-01 | D | 3.78 | 3.95 | 3.86 | 3.74 | 3.64 | 3.65 | 3.61 | 3.48 | 3.56 | 3.6967 | 0.47 |
| T40-P06 | W4 | 2026-04-29 | 2026-05-01 | D | 3.61 | 3.29 | 3.77 | 3.55 | 3.5 | 3.43 | 3.32 | 3.48 | 3.61 | 3.5067 | 0.48 |
| T40-P06 | W5 | 2026-04-29 | 2026-05-01 | D | 3.89 | 3.86 | 3.9 | 3.83 | 3.82 | 3.76 | 3.77 | 3.71 | 3.77 | 3.8122 | 0.19 |
| T40-P06 | W6 | 2026-04-29 | 2026-05-01 | D | 3.5 | 3.44 | 3.68 | 3.54 | 3.62 | 3.43 | 3.46 | 3.54 | 3.35 | 3.5067 | 0.33 |
| T40-P07 | W1 | 2026-05-05 | 2026-05-07 | D | 3.91 | 3.91 | 3.74 | 3.73 | 3.66 | 3.49 | 3.67 | 3.73 | 3.63 | 3.7189 | 0.42 |
| T40-P07 | W2 | 2026-05-05 | 2026-05-07 | D | 3.9 | 4.04 | 3.96 | 3.85 | 4.03 | 3.72 | 3.69 | 3.83 | 3.68 | 3.8556 | 0.36 |
| T40-P07 | W3 | 2026-05-05 | 2026-05-07 | D | 3.78 | 3.68 | 3.63 | 3.72 | 3.68 | 3.62 | 3.62 | 3.64 | 3.42 | 3.6433 | 0.36 |
| T40-P07 | W4 | 2026-05-05 | 2026-05-07 | D | 4.04 | 4.03 | 4 | 4.05 | 3.97 | 3.81 | 3.91 | 3.84 | 3.73 | 3.9311 | 0.32 |
| T40-P07 | W5 | 2026-05-05 | 2026-05-07 | D | 3.82 | 3.76 | 3.79 | 3.72 | 3.72 | 3.96 | 3.58 | 3.72 | 3.67 | 3.7489 | 0.38 |
| T40-P07 | W6 | 2026-05-05 | 2026-05-07 | D | 3.71 | 3.61 | 3.6 | 3.87 | 3.61 | 3.51 | 3.68 | 3.47 | 3.71 | 3.6411 | 0.4 |
| T40-P08 | W1 | 2026-05-12 | 2026-05-14 | D | 3.65 | 3.37 | 3.4 | 3.52 | 3.42 | 3.26 | 3.42 | 3.34 | 3.23 | 3.4011 | 0.42 |
| T40-P08 | W2 | 2026-05-12 | 2026-05-14 | D | 3.55 | 3.43 | 3.69 | 3.5 | 3.45 | 3.35 | 3.42 | 3.29 | 3.29 | 3.4411 | 0.4 |
| T40-P08 | W3 | 2026-05-12 | 2026-05-14 | D | 3.48 | 3.42 | 3.18 | 3.38 | 3.44 | 3.43 | 3.23 | 3.35 | 3.28 | 3.3544 | 0.3 |
| T40-P08 | W4 | 2026-05-12 | 2026-05-14 | D | 3.7 | 3.61 | 3.64 | 3.35 | 3.38 | 3.41 | 3.23 | 3.44 | 3.66 | 3.4911 | 0.47 |
| T40-P08 | W5 | 2026-05-12 | 2026-05-14 | D | 3.42 | 3.29 | 3.33 | 3.24 | 3.1 | 3.1 | 3.06 | 3.03 | 3.12 | 3.1878 | 0.39 |
| T40-P08 | W6 | 2026-05-12 | 2026-05-14 | D | 3.46 | 3.57 | 3.53 | 3.55 | 3.55 | 3.33 | 3.62 | 3.46 | 3.47 | 3.5044 | 0.29 |
| T40-P09 | W1 | 2026-05-20 | 2026-05-22 | D | 3.83 | 3.86 | 3.71 | 3.8 | 3.93 | 3.63 | 3.67 | 3.56 | 3.66 | 3.7389 | 0.37 |
| T40-P09 | W2 | 2026-05-20 | 2026-05-22 | D | 3.16 | 3.16 | 3.09 | 3.08 | 3.22 | 3.08 | 3.01 | 3.18 | 2.97 | 3.1056 | 0.25 |
| T40-P09 | W3 | 2026-05-20 | 2026-05-22 | D | 3.95 | 4.06 | 3.81 | 3.79 | 3.81 | 3.66 | 3.59 | 3.79 | 3.79 | 3.8056 | 0.47 |
| T40-P09 | W4 | 2026-05-20 | 2026-05-22 | D | 4.02 | 3.89 | 4.01 | 3.95 | 3.87 | 3.84 | 3.71 | 3.8 | 3.72 | 3.8678 | 0.31 |
| T40-P09 | W5 | 2026-05-20 | 2026-05-22 | D | 3.95 | 4 | 3.84 | 3.97 | 4.03 | 3.84 | 3.75 | 3.79 | 3.84 | 3.89 | 0.28 |
| T40-P09 | W6 | 2026-05-20 | 2026-05-22 | D | 3.84 | 3.69 | 3.7 | 3.78 | 3.75 | 3.73 | 3.77 | 3.72 | 3.63 | 3.7344 | 0.21 |
| T40-P10 | W1 | 2026-06-02 | 2026-06-04 | D | 3.88 | 3.61 | 3.86 | 3.83 | 3.72 | 3.66 | 3.65 | 3.78 | 3.69 | 3.7422 | 0.27 |
| T40-P10 | W2 | 2026-06-02 | 2026-06-04 | D | 3.45 | 3.91 | 3.8 | 3.65 | 3.55 | 3.54 | 3.47 | 3.73 | 3.65 | 3.6389 | 0.46 |
| T40-P10 | W3 | 2026-06-02 | 2026-06-04 | D | 3.64 | 3.49 | 3.58 | 3.46 | 3.34 | 3.26 | 3.4 | 3.51 | 3.53 | 3.4678 | 0.38 |

… (184 more rows and more columns in the original file)

… (3 more sheets in the original file: Limits, Calc, Lot report)
