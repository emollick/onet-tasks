# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ATP-25-0417-01\_RevA\_East\_Tower\_ERCES.docx

[Open the file](output/ATP-25-0417-01_RevA_East_Tower_ERCES.docx) · Word document, 1.3 MB

Makana Pacific Medical Center, Honolulu

Acceptance Test Procedure

East Tower Emergency Responder Communication Enhancement System (ERCES)

| **Document**    | ATP-25-0417-01      | **Revision**        | A, issued for review           |
|-----------------|---------------------|---------------------|--------------------------------|
| **Project**     | 25-0417, East Tower | **Date**            | January 22, 2026               |
| **Fire permit** | ERCES-2025-0388     | **License consent** | OPSRO-C-0612                   |
| **Standard**    | CEE-STD-014 Rev 3   | **Contractor**      | Nuuanu Wireless & Signal, Inc. |

**Approvals**

[TABLE]

**Revisions**

| **Rev** | **Date**     | **Description**                                         | **Prepared by** |
|---------|--------------|---------------------------------------------------------|-----------------|
| A       | Jan 22, 2026 | Issued for review                                       | J. Arnold       |
| 0       |              | Released for testing (after review comments are closed) |                 |

| **Key settings and times.** Outbound gain 66 dB, inbound gain 62 dB. Isolation at least 86 dB before unmuting. Low battery setpoint 33.6 Ah. Electronic load 1.20 A. Battery test on February 10 starts at **12:30 AM**; low battery is due at 8:54 AM and the 12-hour reading at 12:30 PM. |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**Contents**

[**1. Scope, system and references 4**](#scope-system-and-references)

> [1.1 System 4](#system)
>
> [1.2 Terms 4](#terms)
>
> [1.3 Reference documents 4](#reference-documents)

[**2. Roles and contacts 5**](#roles-and-contacts)

[**3. Conditions before testing 5**](#conditions-before-testing)

> [3.1 Notices to OPSRO 6](#notices-to-opsro)
>
> [3.2 Items to confirm before Rev 0 6](#items-to-confirm-before-rev-0)

[**4. Instruments 6**](#instruments)

[**5. Safety and leaving the system 7**](#safety-and-leaving-the-system)

> [5.1 End of each day 7](#end-of-each-day)

[**6. Schedule and hold points 8**](#schedule-and-hold-points)

> [6.1 Key dates 8](#key-dates)
>
> [6.2 Hold points 8](#hold-points)
>
> [6.3 Tuesday, February 3: inspection, lines and alarms 9](#tuesday-february-3-inspection-lines-and-alarms)
>
> [6.4 Wednesday, February 4: booster set-up, coverage on Levels 4 and 3 9](#wednesday-february-4-booster-set-up-coverage-on-levels-4-and-3)
>
> [6.5 Thursday, February 5: trial battery run, coverage on Levels 2, 1 and B1 10](#thursday-february-5-trial-battery-run-coverage-on-levels-2-1-and-b1)
>
> [6.6 Friday, February 6 and Monday, February 9: get ready 10](#friday-february-6-and-monday-february-9-get-ready)
>
> [6.7 Tuesday, February 10: witnessed test 11](#tuesday-february-10-witnessed-test)

[**7. Tests 12**](#tests)

> [T1. Installation inspection 12](#t1.-installation-inspection)
>
> [T2. Return loss \[RF\] 12](#t2.-return-loss-rf)
>
> [T3. Line loss \[RF\] 13](#t3.-line-loss-rf)
>
> [T4. Alarm signals 14](#t4.-alarm-signals)
>
> [T5. Donor signal and gain setting 14](#t5.-donor-signal-and-gain-setting)
>
> [T6. Antenna isolation \[RF\] 15](#t6.-antenna-isolation-rf)
>
> [T7. Inbound noise 16](#t7.-inbound-noise)
>
> [T8. Outbound level at the DAS port 16](#t8.-outbound-level-at-the-das-port)
>
> [T9. Inbound power \[RF\] 17](#t9.-inbound-power-rf)
>
> [T10. Radio coverage \[RF\] 17](#t10.-radio-coverage-rf)
>
> [T11. Standby power and low battery signal 19](#t11.-standby-power-and-low-battery-signal)

[**8. When a test fails 20**](#when-a-test-fails)

> [8.1 After acceptance 20](#after-acceptance)

[**Appendix A. Data sheets 21**](#appendix-a.-data-sheets)

> [Sheet 0 Readiness, hold points and duty desk calls 22](#sheet-0-readiness-hold-points-and-duty-desk-calls)
>
> [Sheet 1 Installation inspection 23](#sheet-1-installation-inspection)
>
> [Sheet 2 Return loss 25](#sheet-2-return-loss)
>
> [Sheet 3 Line loss 26](#sheet-3-line-loss)
>
> [Sheet 4 Alarm signals, February 3 27](#sheet-4-alarm-signals-february-3)
>
> [Sheet 5 Donor signal and gain setting 28](#sheet-5-donor-signal-and-gain-setting)
>
> [Sheet 6 Antenna isolation 29](#sheet-6-antenna-isolation)
>
> [Sheets 7, 8 and 9 Booster measurements 30](#sheets-7-8-and-9-booster-measurements)
>
> [Sheet 10 Coverage survey, Level 4 31](#sheet-10-coverage-survey-level-4)
>
> [Sheet 10 Coverage survey, Level 3 32](#sheet-10-coverage-survey-level-3)
>
> [Sheet 10 Coverage survey, Level 2 33](#sheet-10-coverage-survey-level-2)
>
> [Sheet 10 Coverage survey, Level 1 34](#sheet-10-coverage-survey-level-1)
>
> [Sheet 10 Coverage survey, Basement Level B1 35](#sheet-10-coverage-survey-basement-level-b1)
>
> [Sheet 11A Trial battery run, February 5 36](#sheet-11a-trial-battery-run-february-5)
>
> [Sheet 11B Witnessed battery run, February 10 37](#sheet-11b-witnessed-battery-run-february-10)
>
> [Sheet 12 Witnessed coverage, page 1: critical areas 38](#sheet-12-witnessed-coverage-page-1-critical-areas)
>
> [Sheet 13 Witnessed alarm signals, February 10 40](#sheet-13-witnessed-alarm-signals-february-10)
>
> [Sheet 14 Final settings and acceptance 41](#sheet-14-final-settings-and-acceptance)
>
> [Sheet 15 Failure log 42](#sheet-15-failure-log)

[**Appendix B. Calculations 43**](#appendix-b.-calculations)

> [B.1 Donor line 43](#b.1-donor-line)
>
> [B.2 Loss from the DAS port to each splitter output 43](#b.2-loss-from-the-das-port-to-each-splitter-output)
>
> [B.3 Loss from the DAS port to each ceiling antenna 44](#b.3-loss-from-the-das-port-to-each-ceiling-antenna)
>
> [B.4 Donor level, gain and isolation 44](#b.4-donor-level-gain-and-isolation)
>
> [B.5 Inbound noise limit moved to the donor port 44](#b.5-inbound-noise-limit-moved-to-the-donor-port)
>
> [B.6 Inbound power limit moved to Palolo Ridge 45](#b.6-inbound-power-limit-moved-to-palolo-ridge)
>
> [B.7 Coverage check 45](#b.7-coverage-check)
>
> [B.8 Battery 45](#b.8-battery)
>
> [B.9 Start time on February 10 46](#b.9-start-time-on-february-10)
>
> [B.10 Isolation estimate 46](#b.10-isolation-estimate)

[**Appendix C. Marked-up plans 47**](#appendix-c.-marked-up-plans)

> [C-1 One-line diagram with calculated losses (base: E-601 Rev C) 47](#c-1-one-line-diagram-with-calculated-losses-base-e-601-rev-c)
>
> [C-2 Basement Level B1: 20 test areas (40 x 30 ft, 1,200 sq ft each) 48](#c-2-basement-level-b1-20-test-areas-40-x-30-ft-1200-sq-ft-each)
>
> [C-3 Level 1: 20 test areas (40 x 30 ft, 1,200 sq ft each) 49](#c-3-level-1-20-test-areas-40-x-30-ft-1200-sq-ft-each)
>
> [C-4 Level 2: 20 test areas (40 x 30 ft, 1,200 sq ft each) 50](#c-4-level-2-20-test-areas-40-x-30-ft-1200-sq-ft-each)
>
> [C-5 Level 3: 20 test areas (40 x 30 ft, 1,200 sq ft each) 51](#c-5-level-3-20-test-areas-40-x-30-ft-1200-sq-ft-each)
>
> [C-6 Level 4: 20 test areas (32 x 30 ft, 960 sq ft each) 52](#c-6-level-4-20-test-areas-32-x-30-ft-960-sq-ft-each)

#### 1. Scope, system and references

This procedure proves that the East Tower emergency responder radio system meets the fire permit conditions, the radio licensee's consent letter and CEE-STD-014. It covers the contractor's full run on February 3 to 5, 2026 and the test witnessed by the Fire Prevention Bureau on Tuesday, February 10, 2026.

##### 1.1 System

A roof antenna (DA-1) receives six P25 channels from the Palolo Ridge site, 3.1 miles away. A Corvane CV-8824 Class A booster (BDA-1) in room TR-4 amplifies them and feeds 20 ceiling antennas, four on each of five levels, through couplers and splitters. The same path carries portable radios back to the site. An 80 Ah, 24 V battery bank carries the system when AC fails. A monitor (BM-1) sends seven alarms to the annunciator (AP-1) in the fire command center and to the fire alarm control panel. The one-line diagram is in Appendix C, page C-1.

| **Channel** | **Outbound, MHz** | **Inbound, MHz** | **Use**              |
|-------------|-------------------|------------------|----------------------|
| 1           | 851.4125          | 806.4125         | Control              |
| 2           | 852.1375          | 807.1375         | Voice / alt. control |
| 3           | 853.2625          | 808.2625         | Voice                |
| 4           | 856.2375          | 811.2375         | Voice                |
| 5           | 857.7625          | 812.7625         | Voice                |
| 6           | 859.2125          | 814.2125         | Voice                |

##### 1.2 Terms

| **Term**                  | **Meaning**                                                                                        |
|---------------------------|----------------------------------------------------------------------------------------------------|
| **Outbound**              | Site to portable (downlink), 851 to 869 MHz                                                        |
| **Inbound**               | Portable to site (uplink), 806 to 824 MHz                                                          |
| **DAS**                   | The indoor antenna system: riser, couplers, splitters, coax and ceiling antennas                   |
| **Donor port / DAS port** | The two RF connectors on the booster: roof side and building side                                  |
| **Control channel**       | 851.4125 MHz, always on. If the site moves it to channel 2, retune to 852.1375 MHz and note it.    |
| **DAQ**                   | Delivered audio quality, 1 (unusable) to 5 (perfect). Pass is 3.0. The scale is at the end of T10. |
| **FACP**                  | Fire alarm control panel                                                                           |
| **Pad**                   | CEE-0158, the 30 dB, 50 W attenuator                                                               |

##### 1.3 Reference documents

| **Document**                                                  | **Used for**                                                  |
|---------------------------------------------------------------|---------------------------------------------------------------|
| OFPB letter, Permit ERCES-2025-0388, Dec 18, 2025             | Coverage, isolation, battery and alarm limits; witnessed test |
| OPSRO consent letter C-0612, Dec 22, 2025                     | Channels, power and noise limits, mute and notice rules       |
| CEE-STD-014 Rev 3, May 6, 2024                                | Procedure content, coax limits, test rules, failure classes   |
| Drawings 25-0417 Rev C, E-601 and E-100 to E-104, Jan 9, 2026 | As-installed layout; base for the marked plans                |
| As-installed data workbook 25-0417 Rev C, Jan 9, 2026         | Lengths, losses, loads, alarm addresses                       |
| Corvane data sheet 8824-DS Rev F, March 2025                  | Booster limits and alarm test methods                         |
| CEE instrument register, Jan 5, 2026                          | Instruments and calibration dates                             |
| H. Reed email to M. Lucas, Jan 12, 2026                       | System status, crew and access                                |

#### 2. Roles and contacts

[TABLE]

#### 3. Conditions before testing

The test lead checks these at hold point HP-1 and records them on Sheet 0.

|     | **Condition**                                                                                                                                                                                                     | **Owner**           | **Needed by**        |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|----------------------|
| 1   | This procedure is released as Rev 0 and all reviewers have signed.                                                                                                                                                | M. Coleman          | Mon Feb 2            |
| 2   | Ceiling tile on Levels 2 and 4 is complete (promised January 30). The coverage survey is not valid without it. One tile at each antenna can come out for T3.                                                      | H. Reed             | Mon Feb 2            |
| 3   | All 20 ceiling antennas, the donor antenna and every line are connected and tagged. Riser firestopping record of January 6 is on hand.                                                                            | H. Reed             | Tue Feb 3            |
| 4   | Booster on AC power, RF MUTE on, gains at 50 / 50 dB, six channels programmed and matching section 1.1.                                                                                                           | Z. Harris           | Tue Feb 3            |
| 5   | Batteries on float (27.2 V) for at least 24 hours, BM-1 count at zero.                                                                                                                                            | Z. Harris           | 24 h before each T11 |
| 6   | **Low battery setpoint 33.6 Ah entered in BM-1.** The field is blank today. (Do not use 56 Ah, which is 70 percent of the bank rating. The permit asks for 70 percent of the 48 Ah used in 12 hours.)             | Z. Harris           | Tue Feb 3            |
| 7   | Fire panel put in test with the monitoring company at the start of every test day, **including overnight February 9 to 10**. Opening the AC disconnect or taking coax off the booster sends a supervisory signal. | B. Mendez           | Each time            |
| 8   | OPSRO has assigned OPS TEST 3, lent three 3 W portables with speaker microphones, and confirmed its technician at Palolo Ridge.                                                                                   | J. Arnold           | Mon Feb 2            |
| 9   | Keys drawn. For the night start, draw the TR-4 key by 4:00 PM on Monday, February 9.                                                                                                                              | J. Arnold           | Each day             |
| 10  | Scissor lift on site for Levels B1 and 1. It leaves after February 6.                                                                                                                                             | H. Reed             | Feb 3-6              |
| 11  | Instruments in section 4 on hand and in calibration. Contractor brings ladders, adapters and jumpers.                                                                                                             | J. Arnold / H. Reed | Tue Feb 3            |

##### 3.1 Notices to OPSRO

Call the OPSRO duty desk, (808) 555-0147, **30 minutes before** any step marked **\[RF\]** and again when finished. Log each call on Sheet 0. If OPSRO reports interference, mute the booster and turn the generator off at once.

The booster stays in RF MUTE until isolation is measured (T6) and Elijah Perez releases it. Test carriers go only on **859.9875 MHz** and **814.9875 MHz**, at **+10 dBm or less**, for **under 15 minutes** each time. Never put a test carrier on a channel in section 1.1.

##### 3.2 Items to confirm before Rev 0

These are working assumptions in Rev A. Each one needs a yes from the person named.

|     | **Assumption used here**                                                                                                                                   | **Confirm with**  |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| A   | Return loss sweeps (T2) at the analyzer's lowest output power are acceptable with duty desk notice. The sweeps step around all twelve channel frequencies. | E. Perez, OPSRO   |
| B   | The site can key voice channels 2 to 6 for a few minutes each on February 4 for T5 and T8.                                                                 | E. Perez, OPSRO   |
| C   | The booster may be on the air during both battery runs, including midnight to 8:00 AM on February 10, and the duty desk is staffed then.                   | E. Perez, OPSRO   |
| D   | CEE will name a night watch for TR-4, 12:15 to 7:30 AM on February 10.                                                                                     | M. Coleman        |
| E   | CEE and QA will stay to 7:30 PM on February 5 to finish the trial battery run. The crew leaves at 4:30.                                                    | B. Mendez         |
| F   | Zachary Harris can work 11:45 PM to about 1:15 AM, then return at 8:00 AM on February 10.                                                                  | H. Reed           |
| G   | BM-1 accepts 33.6 Ah with a decimal. If it takes whole numbers only, enter 33 so the alarm is never late.                                                  | H. Reed           |
| H   | The low battery signal passes at 33.6 Ah, plus or minus 1.0 Ah (15 minutes at 4.00 A). The permit gives no tolerance; this one is proposed by CEE.         | O. Thompson, OFPB |

#### 4. Instruments

Every instrument must be in calibration through February 10, 2026. Check the sticker against this table at HP-1.

| **Asset tag** | **Instrument**                            | **Make / model**   | **Cal due**  | **Used in**                        |
|---------------|-------------------------------------------|--------------------|--------------|------------------------------------|
| **CEE-0097**  | Torque wrench, N and 7/16 DIN             | Times TW-DIN       | Jun 10, 2026 | All reconnections                  |
| **CEE-0112**  | Cable and antenna analyzer                | Anritsu S331E      | Aug 14, 2026 | T2                                 |
| **CEE-0113**  | Open/short/load kit, N                    | Anritsu OSLN50-1   | Aug 14, 2026 | T2                                 |
| **CEE-0131**  | LMR test set with 800 MHz whip, 0 dBd     | Anritsu S412E      | Jul 22, 2026 | T5, T8, T10                        |
| **CEE-0140**  | Handheld spectrum analyzer                | Keysight N9342C    | May 19, 2026 | T3, T6, T7                         |
| **CEE-0142**  | RF signal generator (bench unit, on cart) | Keysight N5171B    | Sep 30, 2026 | T3, T6, T7                         |
| **CEE-0155**  | USB power sensor (needs a laptop)         | Keysight U2001A    | Nov 4, 2026  | T3, T6                             |
| **CEE-0158**  | Attenuator, 30 dB, 50 W, N                | Bird 50-A-MFN-30   | Nov 4, 2026  | T7, T8                             |
| **CEE-0160**  | DC electronic load                        | BK Precision 8601  | Oct 15, 2026 | T11                                |
| **CEE-0163**  | Digital multimeter                        | Fluke 87V          | Oct 15, 2026 | T1, T11                            |
| **CEE-0164**  | Clamp meter, AC/DC                        | Fluke 376 FC       | Oct 15, 2026 | T11 cross-check                    |
| **CEE-0167**  | DC shunt, 10 A / 100 mV                   | Empro HA-10-100    | Oct 15, 2026 | T11                                |
| **CEE-0170**  | Data logger, 10 channel                   | Graphtec GL240     | Dec 2, 2026  | T11                                |
| **CEE-0176**  | Ground resistance clamp                   | Fluke 1630-2 FC    | Apr 8, 2026  | T1                                 |
| **CEE-0181**  | 50 ohm terminations, N                    | Bird 5-T-MN        | Not required | T7; check with CEE-0112 first      |
| **CEE-0183**  | UHF two-way radios, set of 6              | Motorola XPR 7550e | Not required | Crew talk only, never for coverage |

**Do not use CEE-0118**, the other S412E. Its calibration ends January 30 and it leaves for the lab January 26.

Also bring a stopwatch, tape measure, room thermometer, laptop with the power sensor software, fuse puller, the 30 dB pad's calibration sheet, and three OPSRO portables. None of these sets a pass limit that needs calibration.

#### 5. Safety and leaving the system

- **RF MUTE on before any coax comes off the booster.** Disconnecting with RF on can destroy the amplifiers. Mute, confirm, then disconnect.

- Roof: two people, harness, RF muted. When the system is on the air, stay 3 feet clear of the front of the donor antenna (calculation B.6).

- Ladder and lift work: two people. Use the 8 ft ladder on Levels 2 to 4 and the scissor lift on B1 and Level 1.

- Batteries: insulated tools, eye protection, no jewelry. The bank can deliver a very high fault current. Pull fuse F2 with a fuse puller.

- While DS-1 is open for a test, hang an "Under test, do not close" tag on it. Plug the electronic load, logger and other instruments into a circuit other than EL-4 circuit 12.

- The test lead or the QA witness can stop the test at any time.

- A real fire alarm ends the test. Restore AC, mute the booster and follow building instructions.

##### 5.1 End of each day

1.  RF MUTE on. Generator off.

2.  All coax back on, torqued with CEE-0097. DS-1 closed, F2 in, CB1 closed, J4 plugged in.

3.  AP-1 and the panel show normal. After a battery run, LOW BATTERY stays in until the bank is recharged; tell the panel technician and the monitoring company.

4.  BM-1 shows charging or float. UL GATE in AUTO. Gains match Sheet 5.

5.  Call the OPSRO duty desk: finished for the day.

6.  Bryan Mendez takes the panel out of test.

7.  Lock TR-4 and the roof hatch. Return keys. Copy the logger file and photograph the signed sheets.

From the end of February 5 to the start on February 10, the system stays powered, muted and on float. Nobody changes gains, channels or antennas.

#### 6. Schedule and hold points

##### 6.1 Key dates

| **Date**                | **Event**                                                                                                                        |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Thu Jan 22              | Rev A to Marilyn Coleman and Bryan Mendez                                                                                        |
| Mon Jan 26              | Review comments closed                                                                                                           |
| **Tue Jan 27**          | **Last day to send the procedure to OFPB** (10 business days before February 10). Copy to OPSRO and Nuuanu Wireless.             |
| Fri Jan 30              | Ceiling tile complete on Levels 2 and 4                                                                                          |
| Mon Feb 2               | Rev 0 released                                                                                                                   |
| Tue Feb 3 to Thu Feb 5  | Full run, T1 to T11                                                                                                              |
| Fri Feb 6               | Spare day for fixes. Last day with the scissor lift. OPSRO's technician is not booked, so a coverage retest needs a new booking. |
| **Mon Feb 9, 12:30 AM** | **Batteries must be on float from here** to have 24 hours before the start. The logger shows it.                                 |
| Mon Feb 9               | Float check, TR-4 key by 4:00 PM, panel in test overnight, instruments set out                                                   |
| Tue Feb 10              | Witnessed test. Battery run starts 12:30 AM.                                                                                     |

##### 6.2 Hold points

Work does not pass a hold point until the named person signs Sheet 0.

| **Point** | **Before**                | **Needs**                                                                                                                         | **Signed by**                   |
|-----------|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| **HP-1**  | Any test                  | Section 3 conditions met, instruments checked                                                                                     | J. Arnold, B. Mendez            |
| **HP-2**  | Any RF (T2)               | T1 inspection complete, no open Class 1 item                                                                                      | J. Arnold, B. Mendez            |
| **HP-3**  | Unmuting the booster (T7) | T6 isolation at least the higher gain + 20 dB, result given to Elijah Perez, release received                                     | J. Arnold; OPSRO release logged |
| **HP-4**  | Coverage survey (T10)     | T7, T8 and T9 pass. Gains recorded and frozen.                                                                                    | J. Arnold, B. Mendez            |
| **HP-5**  | Witnessed test            | Coverage passed on all levels and sheets signed. Trial battery run and all alarms passed. Float for 24 hours shown by the logger. | J. Arnold, B. Mendez            |

##### 6.3 Tuesday, February 3: inspection, lines and alarms

| **Time**     | **Work**                                                                    | **Who**                                     |
|--------------|-----------------------------------------------------------------------------|---------------------------------------------|
| **7:00 AM**  | Keys, briefing, HP-1. Panel in test.                                        | All                                         |
| **7:20 AM**  | T1: roof, then riser and firestopping, then fit the shunt and logger (T1.6) | Reed, Harris                                |
| **7:20 AM**  | T1: TR-4, then antenna positions on all levels                              | Arnold, Mendez                              |
| **8:30 AM**  | Call OPSRO duty desk for RF from 9:00                                       | Arnold                                      |
| **8:50 AM**  | HP-2                                                                        | Arnold, Mendez                              |
| **9:00 AM**  | T2 \[RF\]: return loss, donor line then DAS                                 | Arnold in TR-4                              |
| **9:45 AM**  | T3 part A: donor line loss                                                  | Reed, Harris on roof; Arnold in TR-4        |
| **10:15 AM** | T3 part B \[RF\]: Levels 4 and 3 (8 antennas, 10 minutes each)              | Reed, Harris; Arnold at generator           |
| **11:45 AM** | Lunch                                                                       |                                             |
| **12:15 PM** | T3 part B \[RF\]: Levels 2, 1 and B1 (12 antennas)                          | Same                                        |
| **2:15 PM**  | All antennas back on and torqued. Call duty desk: finished.                 | Reed, Arnold                                |
| **2:30 PM**  | T4: six alarms (all but low battery), 15 minutes each                       | Harris in TR-4; Mendez and panel technician |
| **4:00 PM**  | End of day (5.1). BM-1 back to float.                                       | All                                         |

##### 6.4 Wednesday, February 4: booster set-up, coverage on Levels 4 and 3

| **Time**     | **Work**                                                                                                     | **Who**                   |
|--------------|--------------------------------------------------------------------------------------------------------------|---------------------------|
| **7:00 AM**  | Briefing. Panel in test. Record float voltage and BM-1 count (zero), which starts the 24 hours for tomorrow. | Harris, Mendez            |
| **7:30 AM**  | Call OPSRO duty desk for RF from 8:00                                                                        | Arnold                    |
| **8:00 AM**  | T5: donor signal. Work out and enter gains, still muted.                                                     | Harris, Palolo Ridge tech |
| **8:30 AM**  | T6 \[RF\]: isolation, both bands                                                                             | Harris, Arnold            |
| **9:30 AM**  | Give the result to Elijah Perez. **HP-3**: he releases the booster and stays on the line while we unmute.    | Arnold                    |
| **10:00 AM** | T7: inbound noise at the donor port                                                                          | Harris                    |
| **10:45 AM** | T8: outbound level at the DAS port                                                                           | Harris, Palolo Ridge tech |
| **11:30 AM** | T9 \[RF\]: inbound power. HP-4. Gains frozen.                                                                | Harris, Palolo Ridge tech |
| **12:00 PM** | Lunch                                                                                                        |                           |
| **12:30 PM** | T10 \[RF\]: Level 4 then Level 3 (46 points, about 4 minutes each)                                           | Harris, Arnold; Mendez    |
| **3:35 PM**  | Retests. Set out the electronic load for tomorrow, not connected.                                            | Reed, Harris              |
| **4:15 PM**  | End of day (5.1)                                                                                             | All                       |

##### 6.5 Thursday, February 5: trial battery run, coverage on Levels 2, 1 and B1

| **Time**    | **Work**                                                                                      | **Who**                  |
|-------------|-----------------------------------------------------------------------------------------------|--------------------------|
| **6:30 AM** | Call OPSRO duty desk for RF from 7:00. Panel in test.                                         | Arnold, Mendez           |
| **7:00 AM** | Check float, connect the electronic load, unmute                                              | Harris                   |
| **7:15 AM** | **T11 starts: open DS-1.** Readings every 30 minutes.                                         | Harris; Reed reads       |
| **8:00 AM** | T10 \[RF\]: Level 2 (23), Level 1 (25), Level B1 (25), about 4 minutes each. 30-minute lunch. | Harris, Arnold; Mendez   |
| **1:30 PM** | Retests. Finish and sign coverage sheets.                                                     | All                      |
| **3:39 PM** | **Low battery signal due** (33.6 Ah). Be at the fire command center from 3:15.                | Mendez, panel technician |
| **4:30 PM** | Crew leaves                                                                                   |                          |
| **7:15 PM** | **12-hour voltage reading, then restore AC**                                                  | Arnold, Mendez           |
| **7:30 PM** | End of day (5.1). Recharge starts. Leave the logger running.                                  | Arnold, Mendez           |

##### 6.6 Friday, February 6 and Monday, February 9: get ready

| **Time**           | **Work**                                                                                                | **Who**        |
|--------------------|---------------------------------------------------------------------------------------------------------|----------------|
| **Fri 2:00 PM**    | BM-1 count back to zero and charger in float. If not, call Hector Reed the same day.                    | Arnold         |
| **Fri**            | Lift work or repairs on B1 and Level 1, if any. Class 1 and 2 items closed.                             | Reed           |
| **Mon 9:00 AM**    | Check the logger: on float since before 12:30 AM today. Sign HP-5.                                      | Arnold, Mendez |
| **Mon by 4:00 PM** | Draw the TR-4 key. Put signed sheets, plans and blank Sheets 11B, 12 and 13 in the fire command center. | Arnold         |
| **Mon 4:00 PM**    | Tell the monitoring company the panel will be in test from 11:30 PM Monday to 3:00 PM Tuesday           | Mendez         |

##### 6.7 Tuesday, February 10: witnessed test

| **Time**         | **Work**                                                                                                                                                                 | **Who**                                          |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| **10:45 PM Mon** | Call Security, 555-0110, one hour ahead                                                                                                                                  | Harris                                           |
| **11:30 PM Mon** | Panel in test                                                                                                                                                            | Mendez (by phone)                                |
| **11:45 PM Mon** | Arrive. Loading dock door. Set up in TR-4.                                                                                                                               | Harris; night watch from 12:15                   |
| **11:50 PM Mon** | Call OPSRO duty desk for RF from 12:20 AM                                                                                                                                | Harris                                           |
| **12:20 AM**     | Unmute. Check gains against Sheet 5. Electronic load to 1.20 A.                                                                                                          | Harris                                           |
| **12:30 AM**     | **Open DS-1. The battery test starts.** Confirm at least 4.00 A total.                                                                                                   | Harris                                           |
| **1:15 AM**      | Handover. Zachary goes home and is back at 8:00.                                                                                                                         | Harris to night watch                            |
| **To 7:30 AM**   | Readings every 30 minutes. The night watch can mute the booster if OPSRO calls.                                                                                          | Night watch                                      |
| **7:30 AM**      | Day crew takes over. Bryan Mendez checks the start against the logger file. Work out the low battery time from the count (T11.9). Call duty desk for coverage from 8:00. | Arnold, Reed, Mendez                             |
| **8:00 AM**      | Opal Thompson arrives. Briefing in the fire command center. Hand over signed survey sheets. She picks five areas on each level.                                          | All                                              |
| **8:20 AM**      | T10 witnessed \[RF\]: Level 1 (5 critical + 5 areas). Stay near the fire command center.                                                                                 | Harris, Arnold, Mendez, Thompson                 |
| **8:54 AM**      | **Low battery signal due.** Reed radios at 33.0 Ah (about 8:45) and everyone returns to the panel.                                                                       | Thompson, Mendez, panel technician; Reed in TR-4 |
| **9:20 AM**      | Level B1 (10 points)                                                                                                                                                     | Harris, Arnold, Mendez, Thompson                 |
| **10:05 AM**     | Level 2 (8 points)                                                                                                                                                       | Same                                             |
| **10:40 AM**     | Level 3 (8 points)                                                                                                                                                       | Same                                             |
| **11:15 AM**     | Level 4 (8 points)                                                                                                                                                       | Same                                             |
| **11:50 AM**     | Break                                                                                                                                                                    |                                                  |
| **12:20 PM**     | Meet in TR-4                                                                                                                                                             | Thompson, Mendez, Harris, Arnold                 |
| **12:30 PM**     | **12-hour voltage reading, under load**                                                                                                                                  | Harris; Thompson witnesses                       |
| **12:35 PM**     | Electronic load off, RF MUTE on, close DS-1. Wait for LOSS OF AC to clear.                                                                                               | Harris                                           |
| **12:45 PM**     | T4 witnessed: six alarms, one at a time, about 10 minutes each                                                                                                           | Harris, Reed in TR-4; others at the panel        |
| **1:45 PM**      | Sign sheets. Open items agreed. Call duty desk: finished.                                                                                                                | All                                              |
| **2:15 PM**      | Spare 15 minutes. OFPB and OPSRO leave at 2:30.                                                                                                                          |                                                  |

**Why 12:30 AM.** Low battery comes in 8 hours 24 minutes after the start and the last reading is at 12 hours. Both must fall between 8:00 AM and 2:30 PM, with about 90 minutes left for the six alarms. A start at 12:30 AM leaves 54 minutes of margin at the front and about 30 at the end. Start between 12:15 and 12:45 AM. Outside that window, call Jordan Arnold first. The figures are in B.9.

#### 7. Tests

Tests run in number order. Steps marked \[RF\] need the duty desk call in 3.1. Failure classes are explained in section 8.

##### T1. Installation inspection

| **Purpose**        | Confirm the system is built as drawn and safe to test, before any RF.                                                                               |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Instruments**    | CEE-0176, CEE-0163, tape measure, thermometer                                                                                                       |
| **Expected value** | As-installed drawings Rev C and antenna table on Sheet 1                                                                                            |

… (the rest is in the original file)
