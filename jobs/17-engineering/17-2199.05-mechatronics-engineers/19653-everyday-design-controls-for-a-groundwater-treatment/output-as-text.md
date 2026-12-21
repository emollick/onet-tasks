# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Control\_Narrative\_Rev0.docx

[Open the file](output/26-0417_Control_Narrative_Rev0.docx) · Word document, 202 KB

**KAHILTNA ENVIRONMENTAL GROUP, INC.**

Control Narrative

Post Road Groundwater Treatment System, PLC-900

| **Item**            | **Detail**                                                                                            |
|---------------------|-------------------------------------------------------------------------------------------------------|
| Project             | 26-0417, Former Post Road Bulk Fuel Terminal, Anchorage                                               |
| Revision and status | Rev 0, issued for panel design, 2026-09-17                                                            |
| Goes with           | 26-0417 Controls Workbook, Rev 0: I/O list, setpoints, cause and effect, calculations, field settings |
| Standard            | KEG-CS-410 Rev 3                                                                                      |
| Drawings            | P&ID I-101 and I-102, Rev B, 2026-08-28                                                               |
| Prepared by         |                                                                                                       |
| Checked by          |                                                                                                       |

#### 1 How to use this document

This narrative tells the programmer what PLC-900 must do. The workbook holds every point, setpoint and trip. Each setpoint is named here by its tag and value, followed by its number in the setpoint schedule (SP-xxx). If the two files ever disagree, stop and ask; do not pick one.

Section 6 covers trips in words. The Cause and Effect sheet is the full list. Times are set by the schedule, and no setpoint should be typed into logic as a bare number.

Three words have one meaning throughout:

- **Interlock**: a condition that stops or holds equipment and clears by itself.

- **Latched trip**: a stop that stays until the cause has cleared and someone presses PB-901 at the panel.

- **Air proven**: B301_RUN is closed and PSLL301_ON has been closed for 120 s without a break (SP-025). It is lost at once if B301_RUN opens, or when PSLL-301 has been open for 5 s.

#### 2 System overview

Three well pumps (P-101, P-102, P-103) send up to 42 gpm of petroleum-contaminated groundwater to equalization tank T-201. One of two transfer pumps (P-201A, P-201B) moves the water in 60 gpm batches through a bag filter to the trays of air stripper AS-301. Blower B-301 pushes room air up through the trays. Treated water falls to the stripper sump, and variable speed pump P-301 sends it through carbon vessels C-501A and C-501B to the sanitary sewer. Off-gas is warmed by duct heater H-401 and passes through vapor carbon C-401 to atmosphere.

The system runs around the clock with one operator visit a week. There are no actuated valves. The PLC controls the process only by starting, stopping and changing the speed of motors, and by the heater.

PLC-900 is a CompactLogix 5069-L320ER with eight local I/O modules: 37 DI, 12 DO, 16 AI and 2 AO used, with 11, 4, 8 and 2 spares.

#### 3 Operating modes

| **Mode**    | **Set by**     | **What happens**                                                                                                                                                                                           |
|-------------|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| System OFF  | HS-901 open    | Controlled shut-down (section 7), then all automatic commands stay off. Gas detection, EF-901, the leak float, building temperature and lost-signal alarms stay active. A broken HS-901 wire reads as OFF. |
| System AUTO | HS-901 closed  | The PLC runs the system as in sections 4 to 9. Each motor also needs its own selector in AUTO.                                                                                                             |
| Motor OFF   | HOA at starter | That motor is stopped. The PLC drops its command and shows a message. No alarm, no latch, no call.                                                                                                         |
| Motor HAND  | HOA at starter | The motor runs from the starter. PLC interlocks do not act. Only the emergency stop, the motor overload and, for P-301, a drive fault can stop it.                                                         |

H-401 has no selector and runs only in AUTO. Its high limit and airflow contacts are wired in the contactor coil circuit, so they act even if the PLC fails.

**HAND risks to show on the HMI.** In HAND the PLC does not protect wells from running dry, keep water off the trays when the blower is off, stop both transfer pumps running together, or hold the discharge limits. FIT-501 still totals the flow. A motor left in HAND also restarts by itself the moment power returns.

When a selector leaves AUTO, clear that motor's start request and fail timers. When it returns to AUTO, the motor starts if its process conditions call for it. A run contact that is closed in HAND is not a fail-to-stop alarm.

#### 4 Start-up order

The same start routine is used after HS-901 is turned to AUTO, after a reset, and after a power failure. Any two motor starts are at least 10 s apart (SP-066), whatever the reason for the start. A unit that is not ready is passed over and does not hold up the ones behind it.

1.  **Checks.** HS-900 and JS-901 healthy, no latched trip that stops the blower, and LSHH-301 closed (sump below 20.0 in).

2.  **B-301.** Start the blower. Not more than 4 starts in any 60 minutes (SP-038). If the limit is reached, wait and show the time left.

3.  **H-401.** Enable the heater when B301_RUN and FSL401_ON are both closed. Start the temperature loop.

4.  **Air proven.** Wait until PSLL-301 has been closed for 120 s. PSLL-301 and FSL-401 alarms are ignored for the first 30 s after the blower starts (SP-023), but water is still held.

5.  **P-301.** Free to run on sump level.

6.  **P-201A or P-201B.** Free to start a batch when T-201 calls for one and the sump is below the release level.

7.  **P-101, P-102, P-103,** in that order. The wells do not wait for the air to be proven, because they only fill T-201.

EF-901 is not part of this order. It starts whenever gas calls for it and goes first if it is waiting along with others.

#### 5 Normal operation

##### 5.1 Wells EW-1, EW-2 and EW-3

Each well works alone. LIT-101, LIT-102 and LIT-103 read feet of water above the sensor, so the number falls as the well is drawn down.

| **Well** | **Stop pump, falling**     | **Allow start, rising**     | **Low flow trip**           |
|----------|----------------------------|-----------------------------|-----------------------------|
| EW-1     | LIT-101 at 6.0 ft (SP-001) | LIT-101 at 11.0 ft (SP-002) | FIT-101 at 3.0 gpm (SP-007) |
| EW-2     | LIT-102 at 6.5 ft (SP-003) | LIT-102 at 11.5 ft (SP-004) | FIT-102 at 3.0 gpm (SP-008) |
| EW-3     | LIT-103 at 5.5 ft (SP-005) | LIT-103 at 9.5 ft (SP-006)  | FIT-103 at 3.0 gpm (SP-009) |

- Every start needs the well at or above its start level, T-201 not full, and at least 10 min since that pump last stopped (SP-010). The timer runs after any stop, including a power failure. If the PLC itself lost power, start the timer again from zero.

- Stopping on low well level is normal cycling and is not an alarm.

- Low flow means the pump has run for 60 s with its flow below 3.0 gpm. Stop and latch that well only. The other wells keep running. This is the frozen line case.

- **FIT-102 is scaled 0-50 gpm.** FIT-101 and FIT-103 are 0-30 gpm.

- All wells stop when T-201 is full, LIT-201 at 5.75 ft (SP-014). They are released at 4.75 ft (SP-015) and restart without help.

##### 5.2 T-201, transfer pumps and bag filters

The transfer pumps work in batches. A batch is called when LIT-201 rises to 3.50 ft (SP-013) and ends when it falls to 1.50 ft (SP-012). Hold the batch call between those two levels, so that an interrupted batch carries on when it can.

- **Duty and standby.** Swap the duty pump at the start of every batch. If the duty pump fails or is out of AUTO, the other one takes over. If it fails during a batch, start the other after 10 s.

- Never command both pumps at once. The stripper is rated for 75 gpm and the two together would give about 120 gpm.

- A transfer pump may run only while air is proven.

- **Sump hold.** Hold the transfer pumps when LIT-301 rises to 12.0 in (SP-032) and release them when it falls to 10.0 in (SP-033). After a sump hold, the next start also waits until 30 min after the last batch start (SP-022), so the stripper never sees more than two batch starts an hour. This wait does not apply to a standby takeover, a selector put back in AUTO, a reset, or the first batch after a power failure.

- **Bags.** PDIT-201 at 12.0 psid (SP-018) is the change-bags alarm. PDIT-201 at 18.0 psid (SP-019) stops both pumps and latches.

**Bag change.** The operator puts both transfer selectors in OFF, changes over and swaps bags, and puts them back in AUTO. The PLC shows “Both transfer pumps out of AUTO” and does nothing else: no latch, no horn, no dialer (SP-020). With all wells on there are at least 20 minutes between the batch start level and the tank-full level, so a 15 minute change does not stop the wells. The batch carries on when a pump is back in AUTO.

**Tank full alarm.** LIT-201 at or above 5.75 ft for 10 s (SP-016) calls at priority 1, because treatment has stopped and nothing else has said so. Hold it back if an active trip that has already alarmed explains it, or if both transfer pumps are out of AUTO.

##### 5.3 Air stripper, blower and P-301 level loop

B-301 runs the whole time the system is in AUTO, between batches as well. The trays hold 64 gal only while air is flowing. When the blower stops, that water drops into the sump and raises it 6.84 in in under a minute. The sump levels are chosen so that this never reaches the LSHH-301 float from a normal level (Figure 1).

P-301 starts when LIT-301 rises to 9.5 in (SP-031) and stops when it falls to 7.0 in (SP-030). It may run only while air is proven. Between batches the sump falls and P-301 stops. That is normal and is not an alarm.

| **P-301 level loop** | **Requirement**                                                                                                                                                                                                                   |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Process variable     | LIT-301, 0-36 in above sump floor                                                                                                                                                                                                 |
| Setpoint             | 9.5 in (SP-031)                                                                                                                                                                                                                   |
| Output               | P301_OUT, 4-20 mA = 0-60 Hz                                                                                                                                                                                                       |
| Action               | Direct: level up, speed up                                                                                                                                                                                                        |
| Output limits        | Low 30.0 Hz (SP-036), 12.0 mA. High 56.0 Hz (SP-037), 18.9 mA, trimmed at start-up                                                                                                                                                |
| On start             | Begin at 30 Hz with the integral term set to match, then release to automatic. The drive ramps 10 s up and down while running                                                                                                     |
| On stop              | Drop the run command and let the pump coast. Send 4.0 mA, hold the loop in manual and do not let it integrate                                                                                                                     |
| Starting tuning      | Gain 6 %/% (percent of output per percent of span), reset 3.0 min, no derivative. In Calculations section 6. Trim at start-up with 60 gpm batches: the sump should stay below 12.0 in and the flow should settle without swinging |

| **P-301 flow limiter** | **Requirement**                                                                                                                                                                             |
|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Process variable       | FIT-501, 0-100 gpm                                                                                                                                                                          |
| Setpoint               | 65.0 gpm (SP-048)                                                                                                                                                                           |
| Output                 | Low select with the level loop. The lower speed goes to the drive                                                                                                                           |
| Action                 | Reverse: flow up, speed down                                                                                                                                                                |
| Output limits          | Same as the level loop                                                                                                                                                                      |
| On start and stop      | Starts at the high limit so it does not hold back a normal start. Stops with the level loop. Whichever loop is not selected follows the selected output so that the change-over has no bump |
| Starting tuning        | Gain 0.4 %/%, reset 0.1 min, no derivative. Trim at start-up by lowering the setpoint to 50 gpm for the test, then put it back                                                              |

(picture)

Figure 1. Working levels and float heights, to scale. Blue: PLC levels. Red: field-set floats. Grey: limits and calculated levels.

**Air pressure alarms.** PIT-301 at 14.0 in w.c. (SP-026) is read only after a transfer pump has run 5 min without a stop. PIT-301 at 26.0 in w.c. (SP-028) means the trays are fouling and is for the weekly visit. PIT-301 at 30.0 in w.c. (SP-029) stops the transfer pumps and latches.

**Sump high alarm.** LIT-301 at 12.0 in (SP-034) means P-301 is not keeping up. Hold it back while P-301 is stopped by its own trip or limit. Hold it back also for 10 minutes after air is proven, since the sump starts high with drained tray water after a stop.

##### 5.4 Off-gas heater H-401 temperature loop

H-401 is enabled only while B301_RUN and FSL401_ON are closed and TSHH401_OK is healthy. It runs between batches as well. Losing it does not stop treatment.

| **H-401 loop**   | **Requirement**                                                                                                              |
|------------------|------------------------------------------------------------------------------------------------------------------------------|
| Process variable | TIT-401, 0-200 degF                                                                                                          |
| Setpoint         | 69 degF (SP-041)                                                                                                             |
| Output           | H401_OUT, 4-20 mA = 0-100 % SCR output                                                                                       |
| Action           | Reverse: temperature up, output down                                                                                         |
| Output limits    | 0 to 100 %                                                                                                                   |
| On start         | Begin at 0 % when H401_RUN closes, with the integral term cleared                                                            |
| On stop          | Output to 0 % first, then drop H401_CMD. Hold the loop in manual                                                             |
| Starting tuning  | Gain 4 %/%, reset 1.0 min, no derivative. In Calculations section 8. Confirm with a 20 % output step with the blower running |

After the heater goes off, the blower runs at least 5 min more (SP-040) whenever it is able and allowed to. It is not allowed to after an emergency stop or a gas trip. If H401_RUN stays closed with no command, keep B-301 running.

TIT-401 at 64 degF (SP-042) and TIT-401 at 100 degF (SP-043) are alarms only. Read the low alarm only after the heater has been on for 15 minutes.

##### 5.5 Liquid carbon and discharge

- **Vessel pressure.** PIT-501 at 25.0 psig (SP-046) means the lead vessel needs a backwash or change. PIT-501 at 40.0 psig (SP-047) stops P-301 and latches.

- **Discharge rate.** Average FIT-501 over a rolling 60 s from one-second samples. FIT-501 at 68.0 gpm (SP-049) stops P-301 and latches. The permit limit is 70 gpm.

- **Daily volume.** Warn at 66,000 gal (SP-050). Stop P-301 at 71,500 gal (SP-051). It stays stopped until midnight local time and then restarts by itself. The permit limit is 72,000 gal per calendar day.

- **pH.** Alarms at 6.5 pH and 8.5 pH. P-301 stops and latches below 6.0 pH (SP-054) or above 9.0 pH (SP-055) after 120 s with P-301 running. Hold the count, do not clear it, when P-301 stops between batches. Clear it when pH has been back in range for 60 s with P-301 running.

Alarms that depend on flow (PDIT-201, PIT-301 and PIT-501 high, and pH) are read only with the related pump running. Keep their last state between batches. Otherwise one dirty bag would raise a new alarm on every batch.

When P-301 is stopped for any of these reasons the sump fills to 12.0 in and the transfer pumps hold. T-201 then fills to 5.75 ft and the wells hold. These follow-on holds are not alarmed.

##### 5.6 Building

- **Gas.** AIT-901 at 10 % LEL (SP-056) raises an alarm and starts EF-901. AIT-901 at 25 % LEL (SP-057) stops all process equipment at once, with no blower run-on, and keeps EF-901 running. Both have no delay, and both latch. EF-901 runs until reset.

- **EF-901 fails to run when called.** Alarm and latch, but leave the command on. This is a deliberate exception to KEG-CS-410 7.4, so that a bad current switch cannot turn off a running fan. Raise it in any selector position.

- **Temperature.** TIT-901 at 45 degF (SP-059) calls at any hour. TIT-901 at 38 degF (SP-060) is a trip (section 6). UH-901 runs from its own thermostat and is not connected.

- **Leak.** LSH-901 stops every pump that moves water and latches. The blower and heater may keep running.

- **Heat trace.** XA-101 open for 10 s is priority 2 from October 1 to April 30 and priority 3 for the rest of the year (SP-011).

#### 6 Trips and interlocks

PLC trips act in AUTO only. Emergency stop, motor overload, heater high limit and heater airflow are hard-wired as well and act in HAND and AUTO. The table lists the trips that stop treatment or protect people, the building or the permit. All others, with their delays, are on the Cause and Effect sheet.

| **Cause**                                        | **What stops**                                                                                             | **Latch**                            | **Pr.** |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------|--------------------------------------|---------|
| HS-900 emergency stop                            | Everything except EF-901, by MCR-900 and the PLC. No run-on                                                | Latched                              | 1       |
| AIT-901 at 25 % LEL (SP-057)                     | Everything, no run-on. EF-901 runs                                                                         | Latched                              | 1       |
| LSH-901 at 3 in (SP-058)                         | P-101, P-102, P-103, P-201A, P-201B, P-301                                                                 | Latched                              | 1       |
| TIT-901 at 38 degF (SP-060)                      | Wells, transfer pumps and H-401 at once. P-301 and B-301 5 min later. P-301 pumps down on level until then | Latched                              | 1       |
| LSHH-201 at 6.25 ft (SP-017)                     | All wells. Transfer pumps keep running                                                                     | Latched                              | 1       |
| PDIT-201 at 18.0 psid (SP-019)                   | Both transfer pumps                                                                                        | Latched                              | 1       |
| B-301 not running, any reason                    | Transfer pumps, P-301 and H-401 at once                                                                    | Clears itself                        | \-      |
| B-301 overload or fail to run                    | B-301, transfer pumps, P-301 and H-401                                                                     | Latched                              | 1       |
| PSLL-301 at 6.0 in w.c. (SP-024)                 | Transfer pumps and P-301, 5 s after the switch opens. Blower stays on                                      | Latched                              | 1       |
| PIT-301 at 30.0 in w.c. (SP-029)                 | Both transfer pumps                                                                                        | Latched                              | 1       |
| LSHH-301 at 20.0 in (SP-035)                     | Both transfer pumps. If the blower is off, its start is also held                                          | Latched                              | 1       |
| P-301 drive fault or fail to run                 | P-301                                                                                                      | Latched                              | 1       |
| PIT-501 at 40.0 psig (SP-047)                    | P-301                                                                                                      | Latched                              | 1       |
| FIT-501 at 68.0 gpm (SP-049), one-minute average | P-301                                                                                                      | Latched                              | 1       |
| FIT-501 at 71,500 gal today (SP-051)             | P-301                                                                                                      | Clears itself at midnight            | 1       |
| AIT-501 below 6.0 pH or above 9.0 pH for 120 s   | P-301                                                                                                      | Latched                              | 1       |
| One transfer pump fails                          | That pump. The other takes over                                                                            | Latched                              | 2       |
| A failure leaves no transfer pump                | Both transfer pumps                                                                                        | Latched                              | 1       |
| One well pump fails or has low flow              | That well pump                                                                                             | Latched                              | 2       |
| TSHH-401 at 150 degF                             | H-401. Treatment continues                                                                                 | Latched; also manual reset at heater | 2       |
| FSL-401 open                                     | H-401. Treatment continues                                                                                 | Clears itself                        | 2       |

**Fail to start or stop.** A command and its run contact that disagree for 5 s is a failure. A motor that fails to start or trips on overload latches out until reset.

**PSLL-301** is active only while B301_CMD is on and the start-up bypass has ended. When the blower is stopped on purpose, or by another trip, the switch opens as expected and must not latch a trip.

**LSHH-301 tripped with the blower stopped.** P-301 cannot pump without air, and the blower cannot start with the float up. An operator has to lower the sump by hand before the reset will work. This can only follow a failure of LIT-301 or of a transfer pump to stop.

**Reset.** One press of PB-901 clears every latched trip whose cause has cleared. Act on the press, not on a held button. Equipment then restarts in the order of section 4. There is no reset on the HMI or by remote access.

#### 7 Shut-down order

This is the controlled stop used when HS-901 goes to OFF.

1.  Stop P-101, P-102, P-103 and the running transfer pump. No more water goes on the trays.

2.  Set H-401 output to 0 % and drop its enable.

3.  Keep B-301 running for 10 min (SP-039) to strip the water left on the trays and cool the heater.

4.  Run P-301 on level during this time. At the end of it, run P-301 at 30 Hz until the sump is down to 7.0 in, then stop it. Allow up to 5 more minutes for this.

5.  Stop B-301. The tray water drops into the sump and stays there until the next start.

A building freezing trip uses the same order with a 5 min blower run-on in place of 10 minutes. The design basis wants the blower off quickly because it pulls in cold air, and 5 minutes is the least the heater needs.

Emergency stop, gas trip, power failure and blower failure do not follow this order. Everything they stop, stops at once.

#### 8 Power failure and restart

UPS-901 keeps the PLC, HMI, modem and instruments alive for about 30 minutes.

1.  When JS901_OK opens, drop every run command at once and clear the motor fail timers. Log it. There is no call-out.

2.  Hold back all alarms that follow from the loss of power: fail to run, low air pressure, low airflow, heater contactor, heat trace and tank full.

3.  When JS901_OK has been closed for 60 s without a break (SP-065), run the start-up order in section 4, one motor at a time, at least 10 s apart.

4.  Trips that were latched before the failure stay latched. Keep latched trips, totals, the date, the blower start count and the duty pump choice in memory that survives a loss of PLC power.

5.  If power is still out after 15 minutes, call at priority 1 (SP-067). Half the UPS time is left and the building has no heat.

| **Time after power is healthy** | **What happens**                                                                |
|---------------------------------|---------------------------------------------------------------------------------|
| 0 s                             | JS901_OK closes. 60 s timer starts                                              |
| 60 s                            | EF-901 first if gas is latched, then B-301                                      |
| about 70 s                      | H-401 enabled once airflow is proven                                            |
| about 3 min 10 s                | Air proven. P-301 starts and pumps out the drained tray water                   |
| after that                      | Transfer pump starts when the sump is below 10.0 in and T-201 calls for a batch |
| 10 min after they stopped       | P-101, P-102 and P-103, at least 10 s apart                                     |

**Short dips.** A dip can drop the starters without opening JS-901. If the commands stay on, every starter pulls back in together. So if two or more motors lose their run contact within 1 s, treat it as a power failure and restart as above (SP-064). Compare the run contacts with the commands as they stood 1 s earlier, so that an interlock acting in the same scan does not hide the dip. Do not use this rule if HS-900, an overload or the drive fault input has opened.

**PLC power-up.** If the UPS ran out, hold all motor starts and all lost-signal trips for 120 s after the PLC starts (SP-071). The gas detector and meters need time to warm up. Set all outputs to turn off on a PLC fault or program mode.

#### 9 Lost signals

An analog input below 3.6 mA or above 21.0 mA for 2 s is a lost signal. Every one alarms. Between 3.6 and 4.0 mA read the bottom of the range, and between 20.0 and 21.0 mA read the top. A lost signal clears after 60 s back in range, and latches only if the trip it stands in for latches.

| **Signal** | **Action**                              | **Latch**     | **Pr.** |
|------------|-----------------------------------------|---------------|---------|
| LIT-101    | Stop P-101                              | Clears itself | 2       |
| LIT-102    | Stop P-102                              | Clears itself | 2       |
| LIT-103    | Stop P-103                              | Clears itself | 2       |
| FIT-101    | Stop P-101                              | Latched       | 2       |
| FIT-102    | Stop P-102                              | Latched       | 2       |
| FIT-103    | Stop P-103                              | Latched       | 2       |
| LIT-201    | Stop wells and transfer pumps           | Clears itself | 1       |
| PDIT-201   | Stop transfer pumps                     | Latched       | 1       |
| PIT-301    | Stop transfer pumps                     | Latched       | 1       |
| LIT-301    | Stop transfer pumps and P-301           | Clears itself | 1       |
| TIT-401    | Heater off, output 0 %                  | Clears itself | 2       |
| PIT-501    | Stop P-301                              | Latched       | 1       |
| FIT-501    | Stop P-301                              | Latched       | 1       |
| AIT-501    | Stop P-301                              | Latched       | 1       |
| AIT-901    | As 25 % LEL trip, run EF-901            | Latched       | 1       |
| TIT-901    | As 38 degF trip, blower off after 5 min | Latched       | 1       |

The gas detector sends 2 mA when it has a fault, so a detector fault stops the plant and starts the fan. That is intended: without the detector, gas cannot be ruled out.

#### 10 Alarms, dialer, beacon and horn

| **Priority** | **Dialer**        | **Beacon and horn** | **Examples**                                                       |
|--------------|-------------------|---------------------|--------------------------------------------------------------------|
| 1            | Any hour          | On                  | Gas, leak, 45 degF building, blower or P-301 failure, permit trips |
| 2            | 0700 to 1900 only | Off                 | Dirty bags, one well out, one transfer pump out, heater            |
| 3            | Never             | Off                 | Trays fouling, power bump, selectors out of AUTO                   |

- **XA-901 is reversed.** It is energized when there is nothing to call about and drops out to call. A stopped or unpowered PLC therefore calls.

- A priority 2 alarm raised at night calls at 0700 if it is still active. If it has cleared, it stays in the log only.

- XA-901 stays dropped out until the alarm is acknowledged at the HMI or the dialer. If a new calling alarm comes in meanwhile, energize XA-901 for 5 s and drop it out again. One alarm makes one call until it is acknowledged, even if it comes and goes.

- Send the alarm text to the dialer by Ethernet.

- The beacon stays on while any priority 1 alarm is active or not yet reset. PB-902 silences the horn. A new priority 1 alarm sounds it again.

- Pumps starting and stopping on their own levels are never alarms.

**Alarms to hold back.** Alarms on a motor that is not meant to be running. Follow-on alarms from another trip: fail-to-run alarms after an emergency stop or power loss; FSL-401 and PSLL-301 when the blower is off; the H-401 contactor when FSL-401 or TSHH-401 is open; tank full and sump high when another trip explains them.

#### 11 Totals

- Total FIT-101, FIT-102, FIT-103 and FIT-501 in gallons, for today, for yesterday and since start-up. Ignore flow below 1 % of the meter range.

- The day runs midnight to midnight, Anchorage local time. At midnight, store the day total with its date and start again from zero. If the PLC was off at midnight, do this at power-up by comparing the stored date with the clock.

- Keep at least 13 months of daily totals that can be exported. FIT-501 is the meter of record for discharge authorization DA-26-031.

- While a flow signal is lost, hold its total and mark that day as incomplete.

- Also total run hours and starts for each motor, from the run contacts.

#### 12 HMI needs

- **Overview:** all levels, flows, pressures and temperatures, motor states, which transfer pump is duty, and T-201 and sump levels with their setpoints marked.

- **Why is it stopped:** for each motor, a plain line saying what is holding it, including timers with time left.

- **Alarms:** active, latched and history, with time, priority and the text sent to the dialer. Acknowledge is allowed here. Reset is not.

- **Loops:** process variable, setpoint, output, mode and tuning for the three loops. Manual mode needs a supervisor login.

- **Discharge:** FIT-501 now, one-minute average, today's total against 71,500 and 72,000 gal, and pH.

- **Setpoints:** all values on the schedule, shown by SP number. Changes need a supervisor login and are logged with old and new value. Do not allow changes on the HMI to AIT-901, LSH-901, TIT-901 at 38 degF, FIT-501 or AIT-501 trips, or to PIT-501 at 40 psig.

- **Trends:** every analog input at 10 s or better, kept for 13 months.

#### 13 Where the operations requests are built in

| **Request (N. Gonzales, September 10)**               | **Where**                                                                                                |
|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| 1 Come back after a power bump, one motor at a time   | Section 8. SP-063, SP-064, SP-065, SP-066                                                                |
| 2 Frozen well line, under 3 gpm, that well only       | Section 5.1. SP-007 to SP-009. Latched. Calls in the daytime, since the other wells keep treatment going |
| 3 Building heat, call at 45 at any hour               | Section 5.6. SP-059, SP-060                                                                              |
| 4 Bag changes without a latch or call                 | Section 5.2. SP-020                                                                                      |
| 5 Fewer dialer calls                                  | Section 10. Priority 1 calls at any hour, dirty bags at 12 psid in the daytime                           |
| 6 Reset at the panel after a leak or gas alarm        | Section 6. SP-056, SP-057, SP-058                                                                        |
| 7 Run on the other transfer pump, call in the daytime | Section 5.2. SP-081, SP-084                                                                              |
| Heat trace in the daytime, October through April      | Section 5.6. SP-011                                                                                      |

#### 14 Open items

None of these holds up the panel or the program. The values in this issue stand until changed by revision.

| **Item**                                                                                                                                                                                                                                                        | **For**       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| **Transfer pumps left in OFF.** As asked, nothing calls when both are in OFF. If they are forgotten after a bag change, the tank fills, the wells hold, and the site stays down until the next visit with no call. A call after 60 minutes would cover it.      | N. Gonzales   |
| **Freeze trip run-on.** 5 minutes is used at 38 degF in place of the 10 minutes Tamarack asks for. Confirm that is acceptable.                                                                                                                                  | D. Andrews    |
| **P-301 and the 40 psig trip.** The pump is rated 70 ft (30 psig) at 75 gpm. If its curve tops out below about 92 ft, it can never reach 40 psig and the trip cannot act. The 25 psig alarm and the sump levels still protect the system. Check the pump curve. | D. Andrews    |
| **JS-901 trip delay.** It must be 2 s or less, so that it acts before the 5 s motor fail timers.                                                                                                                                                                | V. Rios       |
| **LSHH-301 cage.** Confirm the top of the cage is piped to the sump air space. Vented to the room, it would read about 20 in high with the blower on.                                                                                                           | V. Rios       |
| **Gas detector calibration.** 10 and 25 % LEL are used as the detector shows them. It is calibrated for methane, and the site gas is petroleum vapor. Confirm whether a correction is needed.                                                                   | V. Rios       |
| **P-301 speed limits.** At start-up, set the high limit with clean carbon, and check that 30 Hz still gives forward flow through the carbon.                                                                                                                    | Start-up team |

## 26-0417\_Controls\_Workbook\_Rev0.xlsx

[Open the file](output/26-0417_Controls_Workbook_Rev0.xlsx) · Excel workbook, 213 KB

**Sheet: Cover**

| KAHILTNA ENVIRONMENTAL GROUP, INC. |   |   |   |
|---|---|---|---|
| Controls Design Workbook |   |   |   |
| Post Road Groundwater Treatment System, PLC-900 |   |   |   |
| Project | 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system | Revision | Rev 0 |
| Status | Issued for panel design | Date | 2026-09-17 |
| Standard | KEG-CS-410 Rev 3, effective 2025-11-03 | Goes with | 26-0417 Control Narrative, Rev 0 |
| Prepared by |   | Checked by |   |
| Sheets |   |   |   |
| Sheet | What it holds |   |   |
| IO Summary | Point counts, spare check and slot layout |   |   |
| IO List | 92 installed points: 67 used, 25 spare |   |   |
| Setpoints | 107 setpoints, alarms, trips and timers with mA, delay, reset, priority, latch and basis |   |   |
| Cause and Effect | 85 causes against 12 effects |   |   |
| Calculations | Worked setpoints with live checks |   |   |
| Field Settings | Float heights, switch settings and drive settings for the installer |   |   |
| Source documents |   |   |   |
| Document | Revision used |   |   |
| P&amp;ID I-101, I-102 | Rev B, 2026-08-28 |   |   |
| Process Design Basis | Rev B, 2026-08-28 (D. Andrews). Called "basis" in this workbook |   |   |
| Equipment and Instrument List | Rev B, 2026-08-28 (V. Rios) |   |   |
| Well Pump and Sensor Settings | 2026-08-12 (S. Mendez) |   |   |
| Tamarack TLP-4-600-OM | Section 4, Rev F |   |   |
| Operations requests | N. Gonzales email, 2026-09-10 |   |   |
| Departures from the KEG-CS-410 default |   |   |   |
| Item | What was done and why |   |   |
| EF-901 fail to run (7.4) | The alarm latches but the run command stays on. Dropping the command could turn off a running fan during a gas alarm if only the current switch had failed. |   |   |
| FIT-501 rate trip (5.3) | No 5 s delay. The one-minute average is already the delay, and 5 s more could pass the 70 gpm limit. |   |   |
| AIT-501 pH trip (5.3) | 120 s in place of 5 s. It rides through bubbles and still stops well inside the 5 min reporting time. |   |   |
| Checks |   |   |   |
| Calculation checks | 41 OK, 0 to check |   |   |
| I/O spare checks | 5 OK, 0 to check |   |   |

**Sheet: IO Summary**

| I/O SUMMARY AND MODULE LAYOUT |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system     Rev 0, issued for panel design     2026-09-17 |   |   |   |   |   |   |   |   |   |
| Counts are read from the I/O List sheet. Spare rule: KEG-CS-410 2.2, at least 20 percent of the points used of each type. |   |   |   |   |   |   |   |   |   |
| Type | Module | Points per module | Used | Spares needed (20 %, rounded up) | Modules fitted | Points installed | Spares fitted | Spare % of used | Check |
| DI | 5069-IB16 | 16 | 37 | 8 | 3 | 48 | 11 | 0.2973 | OK |
| DO | 5069-OW16 | 16 | 12 | 3 | 1 | 16 | 4 | 0.3333 | OK |
| AI | 5069-IF8 | 8 | 16 | 4 | 3 | 24 | 8 | 0.5 | OK |
| AO | 5069-OF4 | 4 | 2 | 1 | 1 | 4 | 2 | 1 | OK |
| Total |   |   | 67 | 16 | 8 | 92 | 25 |   | OK |
| Slot layout, counting from the processor |   |   |   |   |   |   |   |   |   |
| Slot | Module | Type | Used | Spare | What is on it |   |   |   |   |
| 1 | 5069-IB16 | DI | 14 | 2 | P-101, P-102, P-103, P-201A, heat trace, T-201 float |   |   |   |   |
| 2 | 5069-IB16 | DI | 14 | 2 | P-201B, B-301, P-301, H-401, stripper and off-gas switches |   |   |   |   |
| 3 | 5069-IB16 | DI | 9 | 7 | EF-901, containment float, panel devices, power and UPS status |   |   |   |   |
| 4 | 5069-OW16 | DO | 12 | 4 | Points 0 to 7: loads behind MCR-900. Points 8 to 11: EF-901 and alarm devices, not behind MCR-900 |   |   |   |   |
| 5 | 5069-IF8 | AI | 6 | 2 | Well levels and flows |   |   |   |   |
| 6 | 5069-IF8 | AI | 5 | 3 | T-201, bag filter, stripper, off-gas temperature |   |   |   |   |
| 7 | 5069-IF8 | AI | 5 | 3 | Discharge, gas, building temperature |   |   |   |   |
| 8 | 5069-OF4 | AO | 2 | 2 | P-301 speed, H-401 output |   |   |   |   |
| Processor 5069-L320ER takes up to 16 local I/O modules. 8 are used. |   |   |   |   |   |   |   |   |   |
| Two AI modules would hold the 16 analog inputs with no spares, so three are fitted. |   |   |   |   |   |   |   |   |   |
| P-201A inputs are on slot 1 and P-201B inputs are on slot 2 (KEG-CS-410 2.4). There is only one DO module, so the two run commands share it. |   |   |   |   |   |   |   |   |   |
| Not PLC points: PI-201 (gauge), UH-901 (own thermostat), HT-101 (own controller, status only through XA-101), MCR-900 (hard-wired relay). |   |   |   |   |   |   |   |   |   |
| EF-901 has no overload contact, and H-401 has no selector, so neither has that input. |   |   |   |   |   |   |   |   |   |

**Sheet: IO List**

| I/O LIST |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system     Rev 0, issued for panel design     2026-09-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PLC-900, CompactLogix 5069-L320ER. Slots count from 1. Points and channels count from 0. Grey rows are installed spares, wired to terminals. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | PLC tag | Device tag | Description | I/O type | Slot | Point | Signal | Range low | Range high | Units | State when energized or closed | P&amp;ID | Remarks |
| 1 | P101\_RUN | P-101 | EW-1 well pump running | DI | 1 | 0 | 24 VDC, dry contact |   |   |   | Closed = running | I-101 |   |
| 2 | P101\_OK | P-101 | EW-1 well pump overload | DI | 1 | 1 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on overload trip | I-101 | Overload also trips the starter by hard wire |
| 3 | P101\_AUTO | P-101 | EW-1 well pump selector in AUTO | DI | 1 | 2 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-101 |   |
| 4 | P102\_RUN | P-102 | EW-2 well pump running | DI | 1 | 3 | 24 VDC, dry contact |   |   |   | Closed = running | I-101 |   |
| 5 | P102\_OK | P-102 | EW-2 well pump overload | DI | 1 | 4 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on overload trip | I-101 | Overload also trips the starter by hard wire |
| 6 | P102\_AUTO | P-102 | EW-2 well pump selector in AUTO | DI | 1 | 5 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-101 |   |
| 7 | P103\_RUN | P-103 | EW-3 well pump running | DI | 1 | 6 | 24 VDC, dry contact |   |   |   | Closed = running | I-101 |   |
| 8 | P103\_OK | P-103 | EW-3 well pump overload | DI | 1 | 7 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on overload trip | I-101 | Overload also trips the starter by hard wire |
| 9 | P103\_AUTO | P-103 | EW-3 well pump selector in AUTO | DI | 1 | 8 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-101 |   |
| 10 | P201A\_RUN | P-201A | Transfer pump A running | DI | 1 | 9 | 24 VDC, dry contact |   |   |   | Closed = running | I-101 |   |
| 11 | P201A\_OK | P-201A | Transfer pump A overload | DI | 1 | 10 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on overload trip | I-101 | Overload also trips the starter by hard wire |
| 12 | P201A\_AUTO | P-201A | Transfer pump A selector in AUTO | DI | 1 | 11 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-101 |   |
| 13 | XA101\_OK | XA-101 | Well line heat trace controller HTC-101 status | DI | 1 | 12 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on ground fault, low temperature or power loss | I-101 | Relay in HTC-101 |
| 14 | LSHH201\_OK | LSHH-201 | T-201 high-high level float | DI | 1 | 13 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on high level | I-101 | Set 6 ft 3 in above tank floor. See Field Settings |
| 15 | SPARE | - | Installed spare | DI | 1 | 14 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 16 | SPARE | - | Installed spare | DI | 1 | 15 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 17 | P201B\_RUN | P-201B | Transfer pump B running | DI | 2 | 0 | 24 VDC, dry contact |   |   |   | Closed = running | I-101 |   |
| 18 | P201B\_OK | P-201B | Transfer pump B overload | DI | 2 | 1 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on overload trip | I-101 | Overload also trips the starter by hard wire |
| 19 | P201B\_AUTO | P-201B | Transfer pump B selector in AUTO | DI | 2 | 2 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-101 |   |
| 20 | B301\_RUN | B-301 | Stripper blower running | DI | 2 | 3 | 24 VDC, dry contact |   |   |   | Closed = running | I-102 |   |
| 21 | B301\_OK | B-301 | Stripper blower overload | DI | 2 | 4 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on overload trip | I-102 | Overload also trips the starter by hard wire |
| 22 | B301\_AUTO | B-301 | Stripper blower selector in AUTO | DI | 2 | 5 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-102 |   |
| 23 | P301\_RUN | P-301 | Stripper discharge pump running | DI | 2 | 6 | 24 VDC, dry contact |   |   |   | Closed = running | I-102 |   |
| 24 | P301\_OK | P-301 | Stripper discharge pump drive fault | DI | 2 | 7 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on drive fault | I-102 | Drive FAULT relay NC |
| 25 | P301\_AUTO | P-301 | Stripper discharge pump selector in AUTO | DI | 2 | 8 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-102 |   |
| 26 | H401\_RUN | H-401 | Off-gas heater contactor closed | DI | 2 | 9 | 24 VDC, dry contact |   |   |   | Closed = contactor in | I-102 | Heater has no selector. Contactor aux NO |
| 27 | PSLL301\_ON | PSLL-301 | AS-301 low-low air pressure switch | DI | 2 | 10 | 24 VDC, dry contact |   |   |   | Closed = air pressure present, opens at 6 in w.c. falling | I-102 | PSL-301 on Rev A. Adjustable, set in field |
| 28 | LSHH301\_OK | LSHH-301 | AS-301 sump high-high level float | DI | 2 | 11 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on high level | I-102 | Set 20 in above sump floor. See Field Settings |
| 29 | FSL401\_ON | FSL-401 | Off-gas duct airflow switch | DI | 2 | 12 | 24 VDC, dry contact |   |   |   | Closed = airflow, opens below 350 cfm (fixed) | I-102 | Second pole is in the H-401 coil circuit |
| 30 | TSHH401\_OK | TSHH-401 | H-401 high limit | DI | 2 | 13 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens at 150 degF (fixed) | I-102 | Manual reset at heater. Second pole is in the H-401 coil circuit |
| 31 | SPARE | - | Installed spare | DI | 2 | 14 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 32 | SPARE | - | Installed spare | DI | 2 | 15 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 33 | EF901\_RUN | EF-901 | Building exhaust fan running | DI | 3 | 0 | 24 VDC, dry contact |   |   |   | Closed = running | I-102 |   |
| 34 | EF901\_AUTO | EF-901 | Building exhaust fan selector in AUTO | DI | 3 | 1 | 24 VDC, dry contact |   |   |   | Closed = in AUTO | I-102 |   |
| 35 | LSH901\_OK | LSH-901 | Containment sump float | DI | 3 | 2 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on high level | I-102 | Fixed, 3 in above sump floor. Also receives T-201 overflow |
| 36 | HS900\_OK | HS-900 | Emergency stop pushbutton, second contact | DI | 3 | 3 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens when pressed | I-102 | First contact breaks the MCR-900 coil. Maintained, twist to release |
| 37 | HS901\_AUTO | HS-901 | System OFF / AUTO selector | DI | 3 | 4 | 24 VDC, dry contact |   |   |   | Closed = AUTO | I-102 |   |
| 38 | PB901\_PB | PB-901 | Alarm reset pushbutton | DI | 3 | 5 | 24 VDC, dry contact |   |   |   | Closed = pressed | I-102 | Panel door. Only place a latched trip can be reset |
| 39 | PB902\_PB | PB-902 | Horn silence pushbutton | DI | 3 | 6 | 24 VDC, dry contact |   |   |   | Closed = pressed | I-102 | Panel door |
| 40 | XS901\_OK | XS-901 | UPS-901 on utility power | DI | 3 | 7 | 24 VDC, dry contact |   |   |   | Closed = on utility power, opens on battery | I-102 | UPS carries PLC, HMI, modem and instruments for 30 min |
| 41 | JS901\_OK | JS-901 | Incoming 480 V power monitor | DI | 3 | 8 | 24 VDC, dry contact |   |   |   | Closed = healthy, opens on phase loss, low voltage or reversal | I-102 |   |
| 42 | SPARE | - | Installed spare | DI | 3 | 9 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 43 | SPARE | - | Installed spare | DI | 3 | 10 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 44 | SPARE | - | Installed spare | DI | 3 | 11 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 45 | SPARE | - | Installed spare | DI | 3 | 12 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 46 | SPARE | - | Installed spare | DI | 3 | 13 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 47 | SPARE | - | Installed spare | DI | 3 | 14 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 48 | SPARE | - | Installed spare | DI | 3 | 15 | 24 VDC, dry contact |   |   |   |   | - | Wired to terminals |
| 49 | P101\_CMD | P-101 | EW-1 well pump run command | DO | 4 | 0 | Relay contact, interposing relay to starter coil |   |   |   | Energized = run | I-101 | Circuit is behind MCR-900 |
| 50 | P102\_CMD | P-102 | EW-2 well pump run command | DO | 4 | 1 | Relay contact, interposing relay to starter coil |   |   |   | Energized = run | I-101 | Circuit is behind MCR-900 |
| 51 | P103\_CMD | P-103 | EW-3 well pump run command | DO | 4 | 2 | Relay contact, interposing relay to starter coil |   |   |   | Energized = run | I-101 | Circuit is behind MCR-900 |
| 52 | P201A\_CMD | P-201A | Transfer pump A run command | DO | 4 | 3 | Relay contact, interposing relay to starter coil |   |   |   | Energized = run | I-101 | Circuit is behind MCR-900. Never energize with P201B\_CMD |
| 53 | P201B\_CMD | P-201B | Transfer pump B run command | DO | 4 | 4 | Relay contact, interposing relay to starter coil |   |   |   | Energized = run | I-101 | Circuit is behind MCR-900. Never energize with P201A\_CMD |
| 54 | B301\_CMD | B-301 | Stripper blower run command | DO | 4 | 5 | Relay contact, interposing relay to starter coil |   |   |   | Energized = run | I-102 | Circuit is behind MCR-900 |
| 55 | P301\_CMD | P-301 | Stripper discharge pump run command | DO | 4 | 6 | Relay contact to drive run input |   |   |   | Energized = run | I-102 | MCR-900 drops the drive enable |
| 56 | H401\_CMD | H-401 | Off-gas heater enable | DO | 4 | 7 | Relay contact, interposing relay to contactor coil |   |   |   | Energized = enable | I-102 | Behind MCR-900, in series with FSL-401 and TSHH-401 |

… (36 more rows in the original file)

**Sheet: Setpoints**

| SETPOINT AND ALARM SCHEDULE |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system     Rev 0, issued for panel design     2026-09-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| mA = 4 + 16 x (value - low) / (high - low), using the range on the I/O List sheet. P-301 speed limits show the output to the drive. FIELD-SET and FIXED switches are not PLC settings. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tag | Function | Type | Value | Units | mA | Direction | Delay | Deadband or reset | Priority | Latch | Basis |
| Wells EW-1, EW-2, EW-3 |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-001 | LIT-101 | Stop P-101, low well level | Control | 6 | ft | 7.2 | Falling | 5 s | Restart at 11.0 ft | None | Self-clearing | Well settings (Mendez): stop at 36 ft btoc, sensor at 42 ft. 42 - 36 = 6.0 ft. Normal cycling, so no alarm (KEG-CS-410 6.1). Calc 1 |
| SP-002 | LIT-101 | Permit P-101 to start, well recovered | Control | 11 | ft | 9.8667 | Rising | 5 s | Stop at 6.0 ft | None | Self-clearing | Well settings (Mendez): restart at 31 ft btoc. 42 - 31 = 11.0 ft. Calc 1 |
| SP-003 | LIT-102 | Stop P-102, low well level | Control | 6.5 | ft | 7.4667 | Falling | 5 s | Restart at 11.5 ft | None | Self-clearing | Well settings (Mendez): stop at 41.5 ft btoc, sensor at 48 ft. 48 - 41.5 = 6.5 ft. Normal cycling, so no alarm (KEG-CS-410 6.1). Calc 1 |
| SP-004 | LIT-102 | Permit P-102 to start, well recovered | Control | 11.5 | ft | 10.1333 | Rising | 5 s | Stop at 6.5 ft | None | Self-clearing | Well settings (Mendez): restart at 36.5 ft btoc. 48 - 36.5 = 11.5 ft. Calc 1 |
| SP-005 | LIT-103 | Stop P-103, low well level | Control | 5.5 | ft | 6.9333 | Falling | 5 s | Restart at 9.5 ft | None | Self-clearing | Well settings (Mendez): stop at 32 ft btoc, sensor at 37.5 ft. 37.5 - 32 = 5.5 ft. Normal cycling, so no alarm (KEG-CS-410 6.1). Calc 1 |
| SP-006 | LIT-103 | Permit P-103 to start, well recovered | Control | 9.5 | ft | 9.0667 | Rising | 5 s | Stop at 5.5 ft | None | Self-clearing | Well settings (Mendez): restart at 28 ft btoc. 37.5 - 28 = 9.5 ft. Calc 1 |
| SP-007 | FIT-101 | Stop P-101, low flow with pump running (frozen or blocked line) | Trip | 3 | gpm | 5.6 | Falling | 60 s | PB-901 reset | 2 | Latched | Gonzales item 2: about 3 gpm, that well only, wants to look before it runs again. Delay KEG-CS-410 5.3. Priority 2 because the other wells keep treatment going (6.1 table) |
| SP-008 | FIT-102 | Stop P-102, low flow with pump running (frozen or blocked line) | Trip | 3 | gpm | 4.96 | Falling | 60 s | PB-901 reset | 2 | Latched | Gonzales item 2: about 3 gpm, that well only, wants to look before it runs again. Delay KEG-CS-410 5.3. Priority 2 because the other wells keep treatment going (6.1 table). This meter is 0-50 gpm, so the mA value differs from EW-1 and EW-3 |
| SP-009 | FIT-103 | Stop P-103, low flow with pump running (frozen or blocked line) | Trip | 3 | gpm | 5.6 | Falling | 60 s | PB-901 reset | 2 | Latched | Gonzales item 2: about 3 gpm, that well only, wants to look before it runs again. Delay KEG-CS-410 5.3. Priority 2 because the other wells keep treatment going (6.1 table) |
| SP-010 | P-101/102/103 | Minimum time between a stop and the next start, each pump | Timer | 10 | min | n/a | Timer | - | - | None | Self-clearing | Pump maker, in well settings workbook. Applies after a power failure too |
| SP-011 | XA-101 | Well line heat trace fault | Alarm | Open | contact | n/a | Opens | 10 s | Closes on recovery | 2 Oct 1 to Apr 30; 3 rest of year | Self-clearing | Gonzales closing note. KEG-CS-410 gives no delay for a status contact; 10 s used, same as an analog alarm. Held back while JS-901 is open and for 2 min after |
| Equalization tank T-201, transfer pumps and bag filters |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-012 | LIT-201 | End batch, stop transfer pump | Control | 1.5 | ft | 7 | Falling | 5 s | Next batch starts at 3.50 ft | None | Self-clearing | Basis 3.1: never below 1.0 ft. 0.5 ft added so the pump stops well clear of it. Calc 2 |
| SP-013 | LIT-201 | Start batch, start duty transfer pump | Control | 3.5 | ft | 11 | Rising | 5 s | Batch ends at 1.50 ft | None | Self-clearing | Basis 3.2: smallest band is 450 gal (1.20 ft). 2.00 ft (752 gal) used, 1.2 starts per hour at worst. Low enough to leave a 15 min bag change below the well hold. Calc 2 and 3 |
| SP-014 | LIT-201 | Tank full, hold all wells | Control | 5.75 | ft | 15.5 | Rising | 5 s | Wells released at 4.75 ft | None | Self-clearing | Basis 3.1: wells pump until full, hold, then restart without help. Set 0.5 ft under LSHH-201. Calc 3 |
| SP-015 | LIT-201 | Room in tank, release wells | Control | 4.75 | ft | 13.5 | Falling | 5 s | Wells held at 5.75 ft | None | Self-clearing | Design choice. 1.0 ft (376 gal) is 9 min of full well flow, so the wells do not cycle on the hold level |
| SP-016 | LIT-201 | Alarm, tank full and wells held with no other cause already alarmed | Alarm | 5.75 | ft | 15.5 | Rising | 10 s | Below 4.75 ft | 1 | Self-clearing | Gonzales item 5: call if the system is down. Held back when another active trip already explains it (KEG-CS-410 6.2) or when both transfer pumps are out of AUTO (Gonzales item 4) |
| SP-017 | LSHH-201 | High-high float, stop all wells | Field switch | 6.25 | ft above tank floor | n/a | Rising | 3 s | PB-901 reset | 1 | Latched | FIELD-SET: 6 ft 3 in above tank floor. Basis 3.1: 10 min at 42 gpm is 420 gal, so not above 6.38 ft. Gives 11.2 min. Latched because LIT-201 should have held the wells at 5.75 ft, so something has failed. Calc 2 |
| SP-018 | PDIT-201 | Alarm, change bags | Alarm | 12 | psid | 10.4 | Rising | 10 s | Below 10 psid with a pump running | 2 | Self-clearing | Basis 3.2 and Gonzales item 5. Read only with a transfer pump running and held between batches, so one dirty bag makes one call |
| SP-019 | PDIT-201 | Stop transfer pumps, bag rupture risk | Trip | 18 | psid | 13.6 | Rising | 5 s | PB-901 reset | 1 | Latched | Basis 3.2. Latched because differential falls to zero when the pump stops and would restart on the same bag. Priority 1 because treatment is stopped |
| SP-020 | P-201A/B | Message, both transfer pumps out of AUTO (bag change) | Alarm | Both | not in AUTO | n/a | State | None | Either selector back in AUTO | 3 | Self-clearing | Gonzales item 4: HMI message only, no latch, no dialer |
| SP-021 | P-201A/B | Alarm, a pump failure has left no transfer pump available | Alarm | None | available | n/a | State | None | PB-901 reset | 1 | Latched | Basis 3.2, KEG-CS-410 6: treatment is stopped. Raised by a failure only, never by a selector being moved |
| SP-022 | P-201A/B | Earliest next batch start after a LIT-301 high-level hold, counted from the last batch start | Timer | 30 | min | n/a | Timer | - | - | None | Self-clearing | Basis 3.2: no more than two batch starts an hour. The tank band does this in normal running; this covers short cycling on the sump level |
| Air stripper AS-301, blower B-301 and discharge pump P-301 |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-023 | B-301 | Start-up bypass for PSLL-301 and FSL-401 alarms, from blower start | Timer | 30 | s | n/a | Timer | - | - | None | Self-clearing | Design choice. Time for blower to reach speed and the switches to close. Water is still held during the bypass |
| SP-024 | PSLL-301 | Low-low air pressure, stop water on and off the stripper | Field switch | 6 | in w.c. | n/a | Falling | 5 s | Switch recloses about 7.5 in w.c.; then PB-901 reset | 1 | Latched | FIELD-SET. Tamarack 4.3: open at 6 in w.c., stop water within 10 s. Delay KEG-CS-410 5.3. Latched: belt, damper or seals need a look. Active only with the blower commanded on and past the bypass |
| SP-025 | PSLL-301 | Air proven: switch closed this long before water is admitted | Timer | 120 | s | n/a | Timer | - | - | None | Self-clearing | Tamarack 4.4 start step 3 |
| SP-026 | PIT-301 | Alarm, low air pressure with water on | Alarm | 14 | in w.c. | 9.6 | Falling | 10 s | Above 15 in w.c. | 2 | Self-clearing | Tamarack 4.3: check damper, belt, tray seals. Read only after a transfer pump has run 5 min without a stop |
| SP-027 | PIT-301 | Water-on time before the low pressure alarm is read | Timer | 5 | min | n/a | Timer | - | - | None | Self-clearing | Tamarack 4.3 |
| SP-028 | PIT-301 | Alarm, trays fouling | Alarm | 26 | in w.c. | 14.4 | Rising | 10 s | Below 24 in w.c. | 3 | Self-clearing | Tamarack 4.3: clean at next visit, which is priority 3 in KEG-CS-410 6. Read with a transfer pump running and held between batches |
| SP-029 | PIT-301 | Stop transfer pumps, trays blocked | Trip | 30 | in w.c. | 16 | Rising | 5 s | PB-901 reset | 1 | Latched | Tamarack 4.3: stop water. Latched because pressure falls as soon as water stops and the trays still need cleaning |
| SP-030 | LIT-301 | Stop P-301, sump low | Control | 7 | in | 7.1111 | Falling | 5 s | P-301 starts at 9.5 in | None | Self-clearing | Tamarack 4.2: at least 6 in (1 in over the outlet nozzle). 7.0 in is still above 6 in after the delay at 70 gpm. Normal cycling between batches, no alarm. Calc 4 |
| SP-031 | LIT-301 | P-301 level loop setpoint, and P-301 start level | Control | 9.5 | in | 8.2222 | Rising to start | None | P-301 stops at 7.0 in | None | Self-clearing | Midway between the 7.0 in stop and 12.0 in hold. Kept low so that tray water fits under LSHH-301. Calc 4 and 6 |
| SP-032 | LIT-301 | Hold transfer pumps, sump high | Control | 12 | in | 9.3333 | Rising | 5 s | Released at 10.0 in | None | Self-clearing | Highest level from which a blower stop still leaves the drained tray water below LSHH-301. Without that, every power failure would trip the float and the blower could not restart. Calc 4 |
| SP-033 | LIT-301 | Release transfer pumps | Control | 10 | in | 8.4444 | Falling | 5 s | Held at 12.0 in | None | Self-clearing | Design choice. Just above the 9.5 in loop setpoint so P-301 always reaches it |
| SP-034 | LIT-301 | Alarm, sump high, P-301 not keeping up | Alarm | 12 | in | 9.3333 | Rising | 10 s | Below 10.0 in | 2 | Self-clearing | Early warning; transfer pumps hold and T-201 rides through. Held back when P-301 is stopped by its own trip or limit, and for 10 min after air is proven while the drained tray water is pumped out |
| SP-035 | LSHH-301 | Sump high-high float, stop transfer pumps and hold off a blower start | Field switch | 20 | in above sump floor | n/a | Rising | 3 s | PB-901 reset | 1 | Latched | FIELD-SET: 20 in above sump floor, 10 in below the air inlet. Tamarack 4.2: water not above 28 in with 64 gal (6.84 in) of tray water added. Reaches 27.4 in. Latched because LIT-301 should have held water at 12.0 in. Calc 4 |
| SP-036 | P-301 | Lowest speed | Control | 30 | Hz | 12 | Output limit | - | - | None | Self-clearing | Equipment list. The mA value is the output to the drive |
| SP-037 | P-301 | Highest speed, starting value | Control | 56 | Hz | 18.9333 | Output limit | - | - | None | Self-clearing | Basis 3.3: never over 70 gpm. 60 Hz x 70 / 75 gpm = 56 Hz. Trim at start-up with clean carbon so FIT-501 stays at or below 68 gpm. Calc 5 |
| SP-038 | B-301 | Most blower starts in any 60 min | Control | 4 | starts | n/a | Limit | - | - | None | Self-clearing | Tamarack 4.1 and equipment list. Count every start on B301\_RUN, including HAND |
| SP-039 | B-301 | Blower run-on after water stops, normal shutdown | Timer | 10 | min | n/a | Timer | - | - | None | Self-clearing | Tamarack 4.4 stop step 2. Also covers the 5 min heater cool-down. Extended up to 5 min more if P-301 has not reached 7.0 in |
| SP-040 | B-301 | Blower run-on after heater off, low building temperature trip | Timer | 5 | min | n/a | Timer | - | - | None | Self-clearing | Basis 3.4: 5 min after heater off. The 10 min Tamarack stripping time is cut short here because basis section 4 wants the blower off to slow freezing |
| Off-gas heater H-401 and vapor carbon C-401 |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-041 | TIT-401 | H-401 temperature loop setpoint | Control | 69 | degF | 9.52 | Loop | - | - | None | Self-clearing | Basis 3.4: 45 degF saturated air is at 50 % RH at 64.0 degF, plus 5 degF. Calc 7 |
| SP-042 | TIT-401 | Alarm, off-gas not dry enough | Alarm | 64 | degF | 9.12 | Falling | 10 s | Above 66 degF | 2 | Self-clearing | Temperature at 50 % RH, Calc 7. Carbon takes damp gas for a few days (basis 3.4), so daytime call. Read only after the heater has been on 15 min |
| SP-043 | TIT-401 | Alarm, off-gas too warm for C-401 | Alarm | 100 | degF | 12 | Rising | 10 s | Below 95 degF | 2 | Self-clearing | Basis 3.4 |
| SP-044 | FSL-401 | Low duct airflow, heater off | Field switch | 350 | cfm | n/a | Falling | 5 s; hard-wired contact acts at once | Closes on airflow | 2 | Self-clearing | FIXED SWITCH. Equipment list; basis 3.4. Treatment continues. Self-clearing because the heater is safe again once air is moving |
| SP-045 | TSHH-401 | Heater high limit, heater off | Field switch | 150 | degF | n/a | Rising | None, hard-wired | Manual reset at heater, then PB-901 | 2 | Latched | FIXED SWITCH. Equipment list. Treatment continues without the heater (basis 3.4) |
| Liquid carbon C-501A/B and sewer discharge |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-046 | PIT-501 | Alarm, lead vessel needs backwash or change | Alarm | 25 | psig | 10.6667 | Rising | 10 s | Below 22 psig with P-301 running | 2 | Self-clearing | Basis 3.5. Read only with P-301 running and held between batches |
| SP-047 | PIT-501 | Stop P-301, high vessel inlet pressure | Trip | 40 | psig | 14.6667 | Rising | 5 s | PB-901 reset | 1 | Latched | Basis 3.5. Latched because pressure falls when the pump stops and the blockage is still there |
| SP-048 | FIT-501 | P-301 flow limiter setpoint (takes speed over from the level loop) | Control | 65 | gpm | 14.4 | Loop | - | - | None | Self-clearing | Basis 3.3. Above the 60 gpm batch so the sump can recover, 5 gpm under the 70 gpm limit. Calc 5 |
| SP-049 | FIT-501 | Stop P-301, high discharge rate, rolling one-minute average | Trip | 68 | gpm | 14.88 | Rising | None, the average is the delay | PB-901 reset | 1 | Latched | Basis 2: 70 gpm one-minute average. 2 gpm left for pump coast-down, Calc 5. Standard 5 s not added because it would use up that margin. Latched because the limiter should have prevented it |
| SP-050 | FIT-501 | Alarm, daily volume nearing limit | Alarm | 66000 | gal today | n/a | Rising | None | Midnight | 2 | Self-clearing | Design choice. Normal maximum is 60,480 gal/day, so this means something is wrong. About 1.4 h of warning at 65 gpm. Calc 5 |
| SP-051 | FIT-501 | Stop P-301, daily volume limit | Trip | 71500 | gal today | n/a | Rising | None | Midnight, local time | 1 | Self-clearing | Basis 2: 72,000 gal per calendar day. 500 gal (0.7 %) left for meter error and coast-down. Self-clears at midnight as the basis asks. Calc 5 |

… (60 more rows in the original file)

**Sheet: Cause and Effect**

| CAUSE AND EFFECT MATRIX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system     Rev 0, issued for panel design     2026-09-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S = stop or hold off     D = stop after a run-on delay (see notes)     R = run     A = alarm device on     blank = no direct effect.     PLC actions apply in AUTO. Hard-wired stops apply in HAND and AUTO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Cause tag | Cause | Setpoint | Delay | Latch | Priority | P-101 | P-102 | P-103 | P-201A | P-201B | P-301 | B-301 | H-401 | EF-901 |
| Safety, building and power |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | HS-900 | Emergency stop pressed | Open | None, hard-wired | Latched | 1 | S | S | S | S | S | S | S | S |   |
| 2 | AIT-901 | Combustible gas, alarm | 10 % LEL | None | Latched | 1 |   |   |   |   |   |   |   |   | R |
| 3 | AIT-901 | Combustible gas, trip | 25 % LEL | None | Latched | 1 | S | S | S | S | S | S | S | S | R |
| 4 | LSH-901 | Leak or tank overflow | 3 in | 3 s | Latched | 1 | S | S | S | S | S | S |   |   |   |
| 5 | TIT-901 | Building temperature low | 45 degF | 10 s | Self-clearing | 1 |   |   |   |   |   |   |   |   |   |
| 6 | TIT-901 | Building freezing | 38 degF | 5 s | Latched | 1 | S | S | S | S | S | D | D | S |   |
| 7 | JS-901 | 480 V power lost | Open | None | Self-clearing | 3 | S | S | S | S | S | S | S | S | S |
| 8 | Run contacts | Power dip, 2 or more motors drop out within 1 s | 2 motors within 1 s | None | Self-clearing | 3 | S | S | S | S | S | S | S | S | S |
| 9 | JS-901 | 480 V power still out | Open | 15 min | Self-clearing | 1 |   |   |   |   |   |   |   |   |   |
| 10 | XS-901 | UPS on battery | Open | 15 min | Self-clearing | 1 |   |   |   |   |   |   |   |   |   |
| 11 | HS-901 | System selector to OFF | OFF | None | Self-clearing | 3 | S | S | S | S | S | D | D | S |   |
| Wells |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | LIT-101 | EW-1 level low | 6.0 ft | 5 s | Self-clearing | None | S |   |   |   |   |   |   |   |   |
| 13 | FIT-101 | EW-1 low flow with pump running | 3.0 gpm | 60 s | Latched | 2 | S |   |   |   |   |   |   |   |   |
| 14 | P-101 | Overload | Open | None, hard-wired | Latched | 2 | S |   |   |   |   |   |   |   |   |
| 15 | P-101 | Fail to start or stop | Disagree | 5 s | Latched | 2 | S |   |   |   |   |   |   |   |   |
| 16 | LIT-102 | EW-2 level low | 6.5 ft | 5 s | Self-clearing | None |   | S |   |   |   |   |   |   |   |
| 17 | FIT-102 | EW-2 low flow with pump running | 3.0 gpm | 60 s | Latched | 2 |   | S |   |   |   |   |   |   |   |
| 18 | P-102 | Overload | Open | None, hard-wired | Latched | 2 |   | S |   |   |   |   |   |   |   |
| 19 | P-102 | Fail to start or stop | Disagree | 5 s | Latched | 2 |   | S |   |   |   |   |   |   |   |
| 20 | LIT-103 | EW-3 level low | 5.5 ft | 5 s | Self-clearing | None |   |   | S |   |   |   |   |   |   |
| 21 | FIT-103 | EW-3 low flow with pump running | 3.0 gpm | 60 s | Latched | 2 |   |   | S |   |   |   |   |   |   |
| 22 | P-103 | Overload | Open | None, hard-wired | Latched | 2 |   |   | S |   |   |   |   |   |   |
| 23 | P-103 | Fail to start or stop | Disagree | 5 s | Latched | 2 |   |   | S |   |   |   |   |   |   |
| Equalization tank, transfer pumps and bag filters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 | LIT-201 | T-201 low, end of batch | 1.50 ft | 5 s | Self-clearing | None |   |   |   | S | S |   |   |   |   |
| 25 | LIT-201 | T-201 full | 5.75 ft | 5 s | Self-clearing | None | S | S | S |   |   |   |   |   |   |
| 26 | LIT-201 | T-201 full with no other cause alarmed | 5.75 ft | 10 s | Self-clearing | 1 |   |   |   |   |   |   |   |   |   |
| 27 | LSHH-201 | T-201 high-high float | 6.25 ft | 3 s | Latched | 1 | S | S | S |   |   |   |   |   |   |
| 28 | PDIT-201 | Bag differential high-high | 18.0 psid | 5 s | Latched | 1 |   |   |   | S | S |   |   |   |   |
| 29 | P-201A | Overload | Open | None, hard-wired | Latched | 2 |   |   |   | S | R |   |   |   |   |
| 30 | P-201A | Fail to start | Disagree | 5 s | Latched | 2 |   |   |   | S | R |   |   |   |   |
| 31 | P-201A | Fail to stop | Disagree | 5 s | Latched | 1 |   |   |   | S | S |   |   |   |   |
| 32 | P-201B | Overload | Open | None, hard-wired | Latched | 2 |   |   |   | R | S |   |   |   |   |
| 33 | P-201B | Fail to start | Disagree | 5 s | Latched | 2 |   |   |   | R | S |   |   |   |   |
| 34 | P-201B | Fail to stop | Disagree | 5 s | Latched | 1 |   |   |   | S | S |   |   |   |   |
| 35 | P-201A/B | A failure leaves no transfer pump | None | None | Latched | 1 |   |   |   | S | S |   |   |   |   |
| 36 | P-201A/B | Both out of AUTO, bag change | Both | None | Self-clearing | 3 |   |   |   | S | S |   |   |   |   |
| Air stripper, blower and discharge pump |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 | B-301 | Blower not running, any reason | RUN open | None | Self-clearing | None |   |   |   | S | S | S |   | S |   |
| 38 | PSLL-301 | Air not yet proven | Closed &lt; 120 s | 120 s | Self-clearing | None |   |   |   | S | S | S |   |   |   |
| 39 | B-301 | Overload | Open | None, hard-wired | Latched | 1 |   |   |   | S | S | S | S | S |   |
| 40 | B-301 | Fail to start or stop | Disagree | 5 s | Latched | 1 |   |   |   | S | S | S | S | S |   |
| 41 | PSLL-301 | Air pressure low-low | 6.0 in w.c. | 5 s | Latched | 1 |   |   |   | S | S | S |   |   |   |
| 42 | PIT-301 | Air pressure high-high | 30.0 in w.c. | 5 s | Latched | 1 |   |   |   | S | S |   |   |   |   |
| 43 | LIT-301 | Sump low | 7.0 in | 5 s | Self-clearing | None |   |   |   |   |   | S |   |   |   |
| 44 | LIT-301 | Sump high, transfer hold | 12.0 in | 5 s | Self-clearing | None |   |   |   | S | S |   |   |   |   |
| 45 | LIT-301 | Sump high alarm | 12.0 in | 10 s | Self-clearing | 2 |   |   |   |   |   |   |   |   |   |
| 46 | LSHH-301 | Sump high-high float, blower running | 20.0 in | 3 s | Latched | 1 |   |   |   | S | S |   |   |   |   |
| 47 | LSHH-301 | Sump high-high float, blower stopped | 20.0 in | 3 s | Latched | 1 |   |   |   | S | S |   | S |   |   |
| 48 | P-301 | Drive fault | Open | None | Latched | 1 |   |   |   |   |   | S |   |   |   |
| 49 | P-301 | Fail to start or stop | Disagree | 5 s | Latched | 1 |   |   |   |   |   | S |   |   |   |
| Off-gas heater |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 | FSL-401 | Duct airflow low | 350 cfm | 5 s; hard-wired contact acts at once | Self-clearing | 2 |   |   |   |   |   |   |   | S |   |
| 51 | TSHH-401 | Heater high limit | 150 degF | None, hard-wired | Latched | 2 |   |   |   |   |   |   |   | S |   |

… (38 more rows and more columns in the original file)

**Sheet: Calculations**

| SETPOINT CALCULATIONS |   |   |   |   |
|---|---|---|---|---|
| 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system     Rev 0, issued for panel design     2026-09-17 |   |   |   |   |
| Cream cells are inputs from the source named. Chosen setpoints are read from the Setpoints sheet, so a change there rechecks here. |   |   |   |   |
| Item | Value | Units | Source or formula | Check |
| 1  Well levels: reading = sensor depth - depth to water |   |   |   |   |
| EW-1 sensor depth | 42 | ft btoc | Well settings workbook |   |
| EW-1 stop depth | 36 | ft btoc | Well settings workbook |   |
| EW-1 restart depth | 31 | ft btoc | Well settings workbook |   |
| EW-1 pump intake depth | 44 | ft btoc | Well settings workbook |   |
| EW-1 expected pumping level at design rate | 32.6 | ft btoc | Well settings workbook |   |
| EW-1 static level | 18.4 | ft btoc | Well settings workbook |   |
| LIT-101 stop | 6 | ft | Sensor depth - stop depth. Must equal SP-001 | OK |
| LIT-101 restart | 11 | ft | Sensor depth - restart depth. Must equal SP-002 | OK |
| EW-1 water over pump intake at stop | 8 | ft | Intake - stop. Pump maker needs at least 5 ft | OK |
| LIT-101 reading at static level | 23.6 | ft | Must be inside the 0-30 ft range | OK |
| EW-2 sensor depth | 48 | ft btoc | Well settings workbook |   |
| EW-2 stop depth | 41.5 | ft btoc | Well settings workbook |   |
| EW-2 restart depth | 36.5 | ft btoc | Well settings workbook |   |
| EW-2 pump intake depth | 50 | ft btoc | Well settings workbook |   |
| EW-2 expected pumping level at design rate | 38.4 | ft btoc | Well settings workbook |   |
| EW-2 static level | 19.7 | ft btoc | Well settings workbook |   |
| LIT-102 stop | 6.5 | ft | Sensor depth - stop depth. Must equal SP-003 | OK |
| LIT-102 restart | 11.5 | ft | Sensor depth - restart depth. Must equal SP-004 | OK |
| EW-2 water over pump intake at stop | 8.5 | ft | Intake - stop. Pump maker needs at least 5 ft | OK |
| LIT-102 reading at static level | 28.3 | ft | Must be inside the 0-30 ft range | OK |
| EW-3 sensor depth | 37.5 | ft btoc | Well settings workbook |   |
| EW-3 stop depth | 32 | ft btoc | Well settings workbook |   |
| EW-3 restart depth | 28 | ft btoc | Well settings workbook |   |
| EW-3 pump intake depth | 39.5 | ft btoc | Well settings workbook |   |
| EW-3 expected pumping level at design rate | 28.9 | ft btoc | Well settings workbook |   |
| EW-3 static level | 17.2 | ft btoc | Well settings workbook |   |
| LIT-103 stop | 5.5 | ft | Sensor depth - stop depth. Must equal SP-005 | OK |
| LIT-103 restart | 9.5 | ft | Sensor depth - restart depth. Must equal SP-006 | OK |
| EW-3 water over pump intake at stop | 7.5 | ft | Intake - stop. Pump maker needs at least 5 ft | OK |
| LIT-103 reading at static level | 20.3 | ft | Must be inside the 0-30 ft range | OK |
| 2  T-201 volume, batch band and high-high float |   |   |   |   |
| Tank inside diameter | 8 | ft | Design basis 3.1 |   |
| Gallons per cubic foot | 7.4805 | gal/ft3 | Constant |   |
| Tank volume per foot | 376.011 | gal/ft | pi/4 x D^2 x 7.4805 |   |
| Full well field flow | 42 | gpm | Design basis 2 |   |
| Transfer pump rate | 60 | gpm | Design basis 3.2 |   |
| Most batch starts per hour | 2 | per h | Design basis 3.2 |   |
| Well flow that gives the most starts | 30 | gpm | Cycle time = V/q + V/(Qp - q). It is shortest at q = Qp/2, which is inside 0 to 42 gpm. The 42 gpm case gives only 378 gal and is not the limit |   |
| Smallest batch volume | 450 | gal | Cycle at q = Qp/2 is 4V/Qp. Set to 30 min: V = 30 x 60 / 4 |   |
| Smallest batch band | 1.1968 | ft | Volume / gallons per foot |   |
| Batch stop | 1.5 | ft | SP-012. At least 1.0 ft plus 5 s delay and 2 s coast-down at 60 gpm (0.02 ft) | OK |
| Batch start | 3.5 | ft | SP-013 |   |
| Band used | 2 | ft | Start - stop | OK |
| Batch volume used | 752.022 | gal |   |   |
| Batch starts per hour, worst case | 1.1968 | per h | 60 / (4V/Qp) | OK |
| Check across the range of well flow | starts/h | well flow | Cycle time = V/q + V/(60 - q) |   |
| Any one or more wells running, or throttled | 0.6649 | 10 |   | OK |
| Any one or more wells running, or throttled | 0.8564 | 14 |   | OK |
| Any one or more wells running, or throttled | 1.0053 | 18 |   | OK |
| Any one or more wells running, or throttled | 1.1489 | 24 |   | OK |
| Any one or more wells running, or throttled | 1.1915 | 28 |   | OK |
| Worst case | 1.1968 | 30 |   | OK |
| Any one or more wells running, or throttled | 1.1915 | 32 |   | OK |
| Any one or more wells running, or throttled | 1.0053 | 42 |   | OK |
| Overflow invert | 7.5 | ft | Design basis 3.1 |   |

… (73 more rows in the original file)

**Sheet: Field Settings**

| FIELD SETTINGS FOR THE INSTALLER |   |   |   |   |
|---|---|---|---|---|
| 26-0417  Former Post Road Bulk Fuel Terminal, groundwater treatment system     Rev 0, issued for panel design     2026-09-17 |   |   |   |   |
| Switches, floats and drive settings that are set at the device, not in the PLC. |   |   |   |   |
| Device | Setting | Measured from | How to set and check | Tolerance or limit |
| LSHH-201 float, T-201 | 6 ft 3 in (6.25 ft) | Tank floor. Same as 1 ft 3 in below the overflow invert | Set the height on the stilling rod at which the contact opens on rising water. Check with a water test. | +/- 1 in. Never above 6 ft 4-1/2 in |
| LSHH-301 float, AS-301 sump | 20 in | Sump floor. Same as 10 in below the air inlet invert | Set the height in the cage at which the contact opens on rising water. The top of the cage must be piped to the sump air space. If it is open to the room, sump air pressure will push the water in the cage up by 17 to 21 in and the float will trip. | +/- 1/4 in. Never above 20-1/2 in |
| PSLL-301 air pressure switch | 6 in w.c., opens on falling pressure | - | Set with a manometer. It should reclose at about 7.5 in w.c. rising. | Adjustable 2 to 20 in w.c. |
| LSH-901 containment float | 3 in, fixed | Containment sump floor | Check the contact opens on rising water. | Fixed |
| FSL-401 duct airflow switch | 350 cfm, fixed | - | Check the contact closes with the blower running and opens when it stops. | Fixed |
| TSHH-401 heater high limit | 150 degF, fixed | - | Check that opening it drops the H-401 contactor and the PLC input. Manual reset at the heater. | Fixed |
| UH-901 unit heater thermostat | 55 degF | - | Own thermostat, not wired to the PLC. | - |
| P-301 drive | Lowest 30 Hz, highest 56 Hz to start | 4-20 mA = 0-60 Hz | Speed ramp 10 s up and 10 s down while running. Coast to stop when the run command drops. Trim the highest speed at start-up with clean carbon so FIT-501 stays at or below 68 gpm, then enter the same value in the PLC. | Keep the drive and PLC limits the same |
| JS-901 power monitor | Trip delay 2 s or less | - | It must open before the 5 s fail-to-run timers in the PLC, or a power bump will latch motor failures. Restore delay at minimum, because the PLC times the 60 s. | See electrical design |
| FIT-102 flow transmitter | 0-50 gpm = 4-20 mA | - | Reused Tank 7 meter. Check the range in the meter matches. FIT-101 and FIT-103 are 0-30 gpm. | - |
| AIT-901 gas detector | 0-100 % LEL = 4-20 mA | Near the floor at AS-301 | Check that a detector fault sends 2 mA and gives the full gas trip. | - |
| Level diagram, to scale |   |   |   |   |
