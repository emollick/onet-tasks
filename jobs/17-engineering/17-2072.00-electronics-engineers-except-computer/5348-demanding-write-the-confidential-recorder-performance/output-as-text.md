# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PLN-2026-07.docx

[Open the file](output/PLN-2026-07.docx) · Word document, 190 KB

**Performance Limitation Notice PLN-2026-07, 29 May 2026.** To Wayne Kelley, Contoocook Monitoring Systems, Inc. Copy: Luis Nelson. This notice replaces every earlier phone and support-desk answer on these subjects, including our time advice of 14 January, which was wrong.

[TABLE]

| **State of the recorder when the data were taken**                      | **Tag reads** | **Subtract from original tags** | **Subtract if you already added 12.5 ms** |
|-------------------------------------------------------------------------|---------------|---------------------------------|-------------------------------------------|
| Firmware 3.8.2; or 4.0.3 with dither off                                | right         | 0                               | \-                                        |
| 4.0.1, dither off, 200 sps                                              | 12.5 ms late  | **12.5 ms**                     | **25.0 ms**                               |
| 4.0.1, dither off, 500 sps (C-27 to C-30)                               | 5.0 ms late   | **5.0 ms**                      | **17.5 ms**                               |
| 4.0.1, dither on, 200 sps (G-12, G-20; also G-04 and G-17 after step 6) | 32.5 ms late  | **32.5 ms**                     | **45.0 ms**                               |
| 4.0.3, dither on, 200 sps                                               | 20.0 ms late  | **20.0 ms**                     | \-                                        |

**Do not** turn dither on at the crest. **Do not** switch off any unit listed in step 2 when it is colder than −20 °C. **Do not** change the gallery gain.

#### 1. Answers to your seven questions

Letters A to G refer to the conditions in section 2.

##### Question 1. Winter outages: same fault? Which units next?

Two different faults. **C-06, C-09, C-17 and C-20** have a main board that can fail to start in deep cold (A). **C-19 does not have that board.** Its old battery measured 9.6 V at rest, which is below the 12.6 V reconnect setpoint and below the recorder’s 10 V minimum. The recorder had no usable supply, and it started as soon as it had one. We have not examined the unit or the battery.

**Eleven crest units can do this next winter:** C-04 (624-1186), C-05 (624-1181), C-06 (624-1067), C-09 (624-1066), C-11 (624-1124), C-15 (624-1065), C-17 (624-1122), C-20 (624-1238), C-27 (624-1062), C-28 (624-1119), C-29 (624-1118). Four of them did in January. We cannot say which of the eleven will fail on a given night. C-01, C-02 and C-03 are not on the list because they carry other boards since their repairs.

##### Question 2. Frequencies and damping: what can Luis stand behind?

| **Hz**   | **Stand behind it?**                            | **Why**                                                                                                                                                                                                                                                                                         |
|----------|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **3.1**  | **Yes**                                         | In all six recorders at both gains, including G-09 with dither on. Does not move with gain.                                                                                                                                                                                                     |
| **5.4**  | **Yes**, the frequency                          | Same evidence. The 0.5 % damping at G-02 is not real. See below.                                                                                                                                                                                                                                |
| **8.3**  | **No.** Made by the recorder                    | Only in G-07. At gain 8 it moves to 4.8 Hz. The structure cannot know the gain.                                                                                                                                                                                                                 |
| **12.0** | **Real vibration. Not yet a natural frequency** | Same frequency and amplitude at both gains in all six recorders. It is as narrow as the record can show, like a machine. Unit 2 was running in both records. A shaft at 720 rpm gives 12.0 Hz: check the nameplate of Unit 2, then record with it stopped. If the line goes, it is the machine. |
| **19.6** | **No.** Made by the recorder                    | Only in G-11. At gain 8 it moves to 11.1 Hz.                                                                                                                                                                                                                                                    |

**Three more recorder lines are in the same records** at stations with dither off: G-02 at 5.5 Hz (3.4 Hz at gain 8), G-03 at 22.9 Hz (10.8 Hz) and G-05 at 0.3 Hz (1.8 Hz). G-02 is the damping answer: its line sits 0.06 Hz from the 5.4 Hz mode and sharpens the peak. At gain 8 the line has moved away and G-02 gives 2.0 %, against 1.9 to 2.2 % at the other five. So 1.9 % is a fair value and 0.5 % is not. A record of 150 s is short for damping: our twelve fits run from 1.9 to 2.6 %.

(picture: Spectra of G-07, G-02 and G-09 at gain 16 and gain 8. Recorder lines move with gain at G-07 and G-02. G-09, with dither on, has none. 3.1, 5.4 and 12.0 Hz do not move.)

**Figure 1.** Your records. What belongs to the dam stays put when the gain changes. What belongs to the recorder moves.

##### Question 3. Why does G-09 trail its neighbors?

Dither has been on at G-09 since 3 March, at our support desk’s request. In firmware 4.0.3 dither makes the tag 20.0 ms late (D). That is 86° at 12.0 Hz, 39° at 5.4 Hz and 22° at 3.1 Hz. Your records show the same delay: 19.9, 19.7 and 19.8 ms. The geophone is good. Subtract 20.0 ms and G-09 lines up. G-06, G-13, G-15, G-18 and G-21 are late by the same 20.0 ms. G-12 and G-20, still on 4.0.1, are late by 32.5 ms.

##### Question 4. Is the 12.5 ms correction right? Does 4.0.3 need nothing?

**Neither is confirmed.** Our advice had the wrong sign. Data from 4.0.1 are tagged **late**, so adding 12.5 ms doubled the error. The size was also wrong for C-27 to C-30, which run at 500 sps: there it is 5.0 ms. Units on 4.0.3 need nothing **only while dither is off**. The six with dither on need 20.0 ms taken off. Use the table on page one and Table A2. As a check, correct the quarry blast record and compare it again with the quarry’s own recorder.

##### Question 5. Does a 14-day clock set meet 2.4?

**No.** The 1 ms figure is for the first 24 hours at a constant 25 °C after 24 hours of lock. At 8 °C, two of our twelve test recorders were 5 ms apart after 6.0 days and 5.8 ms apart after 7 days, when the test ended. A visit every 7 days would not meet 2.4 either. **Correcting the data does:** with PPS_DELTA shared out over the interval, the largest error left at 7 days was 0.19 ms. You can keep the 14-day schedule if you follow steps 5 and 8. We have not measured 14 days (section 5).

##### Question 6. Permanent fixes: what and when?

Dates are in section 4. **Gallery outage: yes.** Firmware 4.1 has a target date of 16 September, inside your outage. **Crest before 1 November: not by rework.** Our board rework service has a target opening date of 19 October, and the first batch would be back on 9 November, after the road closes. **You can still have a permanent fix on the crest in September without it:** the gallery is never cold enough to matter, and it holds enough good units to exchange (Table A3).

##### Question 7. Any reason not to re-trim the crest sensors to zero?

**Yes. Do not trim to zero.** A standing level near zero is what puts the recorder’s false line inside your band (B), at up to 4.6 µV rms against your 1.5 µV limit. Trim every axis to +100 mV. The FB-4 zero can drift 30 mV between a 25 °C trim and −35 °C, and +100 mV stays well clear. It costs 0.5 % of full scale, or 20 mg, and your processing already removes the offset. Please change section 4.1 of the IRS to match.

#### 2. The conditions

“Erratum” means the recorder departs from its data sheet. “Limitation” means it meets the data sheet, or the data sheet is silent, and it does not meet your use. Measured values are the worst seen on our test units. They are not guaranteed limits.

##### A. Some units do not start in deep cold. Erratum

| **What happens** | One component in the start-up circuit of some main boards is weak at low temperature. When power comes on in deep cold, the unit can fail to start and keeps retrying. The data sheet promises start-up to −40 °C. Requirement 2.5 is not met. Table 1 gives our test results. |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**       | No data from switch-on until the unit warms or the supply is high enough. A stuck unit draws about 0.4 A, twice its normal load, so it takes 10 Ah a day from a battery that is trying to recover. A unit that has started keeps running, even with the supply down at 10.5 V. |
| **Your units**   | At risk: the eleven crest units in question 1. The same board is in ten gallery units (G-01, G-03, G-04, G-06, G-09, G-12, G-15, G-17, G-19, G-21) and in spares 624-1236 and 624-1240. Those are safe at 6 to 9 °C and must not go to the crest.                              |
| **Recognize it** | Battery above the reconnect setpoint, load connected, no light on the recorder, about 0.4 A drawn.                                                                                                                                                                             |
| **Do now**       | Steps 2 and 3. The higher setpoint makes the station wait longer after a run-down, but it then switches on at a voltage where all 14 started at −35 °C. The 0.5 V above 13.5 V allows for wiring. To free a stuck unit, warm it or raise its supply.                           |
| **Correction**   | Exchange with gallery units in September (Table A3), or board rework from 19 October (target). Rework is at no charge, freight included.                                                                                                                                       |

**Table 1. Units that failed to start, of 14 with this board.** One attempt in each condition. We tested 22 units with other boards in the same way and none failed.

| **Temperature**             | **11.0 V** | **12.0 V** | **13.5 V** |
|-----------------------------|------------|------------|------------|
| −20 °C                      | 0          | 0          | 0          |
| −30 °C                      | 5          | 1          | 0          |
| −35 °C (your crest minimum) | 11         | 6          | 0          |
| −40 °C                      | 13         | 10         | 3          |

##### B. With dither off, the recorder can add one false spectral line. Limitation

| **What happens** | The recorder adds one narrow line of its own. Its frequency depends on the small standing DC level on that channel and on the gain. It differs from channel to channel and moves when the level, the gain or the sensor temperature changes. The data sheet gives no figure for such lines. We are withholding the relation between level and frequency. It changes none of the steps. |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Size**         | Gallery, gain 16: up to 0.29 µV rms, limit 0.10. Your records show 0.27 to 0.28 µV, and 0.55 to 0.56 µV at gain 8. Crest, gain 1: up to 4.6 µV rms, limit 1.5. That is 0.9 µg at your sensor. Requirement 2.3 is not met.                                                                                                                                                              |
| **Effect**       | It can be read as a mode. On top of a mode it lowers the apparent damping. It can appear anywhere in 0.5 to 80 Hz, or outside it. On the crest it wanders with air temperature. It is far too small to matter in strong-motion records; it does matter in crest ambient spectra.                                                                                                       |
| **Your units**   | All gallery records made with dither off, back to installation, at any firmware. All crest channels trimmed near zero.                                                                                                                                                                                                                                                                 |
| **Recognize it** | It shows at one station only. Change the gain and it moves. Turn dither on and it goes.                                                                                                                                                                                                                                                                                                |
| **Do now**       | Gallery: step 6. With dither on, none of our 8 test runs showed a line (floor 0.03 µV at gain 16). Crest: step 4, then look at one quiet record per station. Dither is not the answer on the crest (G).                                                                                                                                                                                |
| **Correction**   | Dither on in the gallery and the +100 mV trim on the crest are the standing corrections. Firmware 4.1 removes their side effects (D, G).                                                                                                                                                                                                                                               |

##### C. Firmware 4.0.1 tags data late. Erratum

| **What happens** | The time tag is late by 12.5 ms at 200 sps and 5.0 ms at 500 sps. With dither on as well, 32.5 ms at 200 sps. Nine test runs in each state, on three units, agree to 0.03 ms. The data sheet says ±0.1 ms.                                                   |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**       | With your +12.5 ms added, 4.0.1 data are now 25.0 ms late at 200 sps, 17.5 ms at 500 sps and 45.0 ms at G-12 and G-20 since March. Arrival times, phase and mode shapes between stations are wrong by those amounts. Frequency and damping are not affected. |
| **Your units**   | All 52, from 11 to 13 November (crest) or 20 to 21 November (gallery) 2025 until each was loaded with 4.0.3. Still on 4.0.1: C-03, C-08, C-11, C-16, C-21, C-24, C-28, C-30, G-04, G-12, G-17, G-20 and all four spares.                                     |
| **Recognize it** | The state-of-health log records the firmware version.                                                                                                                                                                                                        |
| **Do now**       | Steps 1 and 7. The four gallery units cannot take firmware before September; correct their data until then.                                                                                                                                                  |
| **Correction**   | Done in 4.0.3, for dither off. Tested at 200 and 500 sps: no error above 0.03 ms.                                                                                                                                                                            |

##### D. Dither delays the time tag. Erratum

| **What happens** | With dither on, 4.0.3 tags data 20.0 ms late at 200 sps. 4.0.3 did not correct this, and our release check of 4.0.3 did not cover it. At 500 sps it is 8.0 ms, should you ever need it. |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**       | These stations trail the others: by 20.0 ms against a 5 ms limit in 2.4. Frequency and damping are not affected.                                                                        |
| **Your units**   | Since 3 March: G-06, G-09, G-12. Since 4 March: G-13, G-15, G-18, G-20, G-21. After step 6, all 22.                                                                                     |
| **Recognize it** | A lag that grows in proportion to frequency.                                                                                                                                            |
| **Do now**       | Step 7. Leave dither on. A fixed delay can be corrected afterwards and a false line cannot.                                                                                             |
| **Correction**   | Firmware 4.1, target 16 September.                                                                                                                                                      |

##### E. Clock drift without GNSS. Limitation

| **What happens** | With no GNSS, each clock drifts at its own rate and the rate slowly changes. At 25 °C our worst unit drifted 0.39 ms in 24 hours, inside the 1 ms on the data sheet. Your use is 14 days at 6 to 9 °C after a short lock, which the data sheet does not cover.      |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**       | At 8 °C, the worst single unit was 5.5 ms out at 7 days and the worst pair 5.8 ms apart. Crest clocks stay locked, so a gallery unit’s full drift also shows against the crest. Most units ran fast, which makes tags late. Frequency and damping are not affected. |
| **Your units**   | G-01 to G-22. Not the crest while GNSS is locked.                                                                                                                                                                                                                   |
| **Recognize it** | PPS_DELTA is the drift, in microseconds, since the last set. Positive means the recorder was ahead.                                                                                                                                                                 |
| **Do now**       | Steps 5 and 8. Add this to the correction in step 7. Do not use our drift figures for your units: our clocks were locked for 24 hours first and yours for minutes. PPS_DELTA measures your own.                                                                     |
| **Correction**   | None planned. Correction by PPS_DELTA is the standing method and is our published correction for 2.4.                                                                                                                                                               |

##### F. PPS_DELTA can be missing from the log. Erratum

| **What happens** | If the reference is unplugged less than 120 s after lock, the recorder steps its clock but does not write PPS_DELTA. The data sheet says it always writes it. Your procedure in IRS 5.2 disconnects at lock. |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**       | The drift since the last set is lost and cannot be recovered from the recorder. Those gallery data cannot be shown to meet 2.4.                                                                              |
| **Your units**   | G-01 to G-22. Look in each log for a PPS_DELTA line at every past visit. Where there is one, correct that interval.                                                                                          |
| **Recognize it** | A clock visit with no PPS_DELTA line after it.                                                                                                                                                               |
| **Do now**       | Step 5. Three minutes gives a margin over 120 s. Please change IRS 5.2 to match.                                                                                                                             |
| **Correction**   | The manual will be updated. No firmware change is scheduled.                                                                                                                                                 |

##### G. Dither adds noise. Limitation

| **What happens** | Dither raises the noise. Gallery, gain 16: 0.43 µV rms (0.36 with dither off). Crest, gain 1: 5.9 µV rms (4.4 with dither off). The data sheet figures are for dither off. They also use the peak of full scale where 2.1 uses the rms, so ours read 3.0 dB higher than yours for the same recorder. |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**       | Gallery with dither on: 126.2 dB against 127.0 in 2.1, short by 0.8 dB. Noise meets 2.2. Crest with dither on would fail both: 127.6 dB against 129.0, and 5.9 µV against 5.0.                                                                                                                       |
| **Your units**   | Gallery units with dither on. No crest unit as configured today.                                                                                                                                                                                                                                     |
| **Recognize it** | A higher noise floor between the peaks.                                                                                                                                                                                                                                                              |
| **Do now**       | Please accept in writing 126.2 dB for 2.1 in the gallery until 4.1 is loaded. It is the better trade: with dither off, the false line counted as noise would leave 125.7 dB. Other gains do not help. Gain 8 fails 2.2 and gain 32 fails 2.1.                                                        |
| **Correction**   | Firmware 4.1, target 16 September. Three units on test software gave 127.5 dB or better at gain 16.                                                                                                                                                                                                  |

#### 3. Where you stand against IRS-0091 section 2

|         | **Requirement** | **Crest today**     | **Crest after steps 1 to 4**     | **Gallery today**                   | **Gallery after steps 5 to 8** | **Gallery on 4.1** |
|---------|-----------------|---------------------|----------------------------------|-------------------------------------|--------------------------------|--------------------|
| **2.1** | Dynamic range   | Meets, 130.1 dB     | Meets                            | Dither off: meets, 127.9. On: 126.2 | **Short by 0.8 dB**            | Meets, 127.5 dB    |
| **2.2** | Noise           | Meets, 4.4 µV       | Meets                            | Meets, 0.36 off, 0.43 on            | Meets                          | Meets, 0.37 µV     |
| **2.3** | False line      | **Fails**, 4.6 µV   | Expected to meet; check a record | Dither off: **fails**, 0.29 µV      | Meets                          | Not yet tested     |
| **2.4** | Time alignment  | **Fails** on 4.0.1  | Meets                            | **Fails**                           | Meets when corrected           | Not yet tested     |
| **2.5** | Cold start      | **Fails**, 11 units | 9 units at risk, less often      | Meets                               | Meets                          | Meets              |

In 2.5, the setpoint keeps the crest away from the voltages where units failed. It does not make those nine units compliant from 11.0 V. The September exchange does.

#### 4. Permanent corrections and dates

| **Correction**     | **Cures** | **Target date**                            | **For you**                                                                                                                                             |
|--------------------|-----------|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Firmware 4.0.3** | C         | Released 9 February 2026                   | Crest: load now. Gallery: if 4.1 is not out by 21 September, load 4.0.3 on G-04, G-12, G-17 and G-20 before the outage ends.                            |
| **Firmware 4.1**   | D, G      | **16 September 2026**                      | Gallery: inside the outage, with 8 working days left. The next outage is April 2027. Crest: can be loaded over the network, but it is not needed there. |
| **Unit exchange**  | A         | In your hands: June and 14 to 25 September | Two crest units in June, nine in September. All 30 crest stations then have good boards.                                                                |
| **Board rework**   | A         | **Opens 19 October 2026**                  | 15 working days for a batch of up to 12. First batch back 9 November. Needed only if you choose not to exchange.                                        |

These dates are targets and not commitments. If one moves we will tell you in writing.

#### 5. What our data do not settle

- **12.0 Hz.** Machine or mode. Only a record with Unit 2 stopped will tell.

- **The other gallery stations.** We have records from six. At the nine others with dither off, expect a recorder line and look for it. We cannot say where it is.

- **Fourteen days without GNSS.** Our test ran 7 days. We expect the error left after correction to stay well below 5 ms at 14 days, but that is a calculation and not a measurement.

- **The +100 mV trim.** Our test used a quiet DC source up to 15 mV, not your sensor. Beyond that, freedom from lines is our engineering judgment. Check a record after the trim.

- **500 sps.** Time tags were tested at 500 sps. Noise, dynamic range and false lines were tested at 200 sps only.

- **Cold start at 13.5 V.** All 14 units started at −35 °C, with one attempt each. That does not prove it for every unit, and 3 of 14 failed at −40 °C.

- **Firmware 4.1.** Noise was measured on three units. Its false lines and time tags have not been tested yet. When we release it we will tell you in writing whether its data still need a time correction.

- **Network streams.** We have a report, under test, that streams stall when four clients connect to one recorder. No cause or date yet. On the crest, keep to three clients.

#### 6. Use of this notice

**This notice cannot be attached to the 19 June report.** It is Confidential Information under MNDA 2024-031. Section 3.2 lets you share it with your own employees who need it. It does not let you pass it to the dam owner, or to consultants or contractors, without our prior written consent. We are not giving that consent here, because a dam safety filing may be open to others. If a law or an agency requires disclosure, section 4 asks you to tell us first.

You will need something for the owner. **Ask us in writing by Friday 5 June and we will send, by Friday 12 June, a separate statement written for the owner and the filing.** Your own measurements, and your own conclusions about the dam, stay yours to report.

The agreement covers disclosures until 3 June 2026. Updates to this notice, including changes to the dates above, need it extended. We will send an amendment for your signature.

Send questions in writing to Tyler Matthews, tmatthews@appletreepoint.com.

| Released for Appletree Point Instruments, Inc. | Director of Engineering: | Date: |
|------------------------------------------------|--------------------------|-------|

#### Appendix. Your 56 recorders by serial number

**Table A1. State and action.** Configuration as of your list of 8 May 2026. “Subtract now” is for data recorded in that state with original tags. It excludes clock drift. Step numbers are those on page one.

| **Serial**  | **Station** | **Firm-ware** | **sps** | **Dither** | **Cold start**        | **False line possible** | **Subtract now, ms** | **Exchange with** | **Steps on page one** |
|-------------|-------------|---------------|---------|------------|-----------------------|-------------------------|----------------------|-------------------|-----------------------|
| **Crest**   |             |               |         |            |                       |                         |                      |                   |                       |
| 624-1068    | C-01        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1121    | C-02        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1242    | C-03        | 4.0.1         | 200     | Off        | Not affected          | Yes                     | 12.5                 | \-                | 1, 4, 7               |
| 624-1186    | C-04        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-05        | 2, 4, 7, 10           |
| 624-1181    | C-05        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-07        | 2, 4, 7, 10           |
| 624-1067    | C-06        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | June, spare       | 2, 3, 4, 7            |
| 624-1288    | C-07        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1348    | C-08        | 4.0.1         | 200     | Off        | Not affected          | Yes                     | 12.5                 | \-                | 1, 4, 7               |
| 624-1066    | C-09        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | June, spare       | 2, 3, 4, 7            |
| 624-1177    | C-10        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1124    | C-11        | 4.0.1         | 200     | Off        | **At risk**           | Yes                     | 12.5                 | Sept, G-08        | 1, 2, 4, 7, 10        |
| 624-1345    | C-12        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1292    | C-13        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1347    | C-14        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1065    | C-15        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-10        | 2, 4, 7, 10           |
| 624-1295    | C-16        | 4.0.1         | 200     | Off        | Not affected          | Yes                     | 12.5                 | \-                | 1, 4, 7               |
| 624-1122    | C-17        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-11        | 2, 4, 7, 10           |
| 624-1343    | C-18        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1346    | C-19        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1238    | C-20        | 4.0.3         | 200     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-13        | 2, 4, 7, 10           |
| 624-1184    | C-21        | 4.0.1         | 200     | Off        | Not affected          | Yes                     | 12.5                 | \-                | 1, 4, 7               |
| 624-1289    | C-22        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1294    | C-23        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1185    | C-24        | 4.0.1         | 200     | Off        | Not affected          | Yes                     | 12.5                 | \-                | 1, 4, 7               |
| 624-1179    | C-25        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1290    | C-26        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 4, 7                  |
| 624-1062    | C-27        | 4.0.3         | 500     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-14        | 2, 4, 7, 10           |
| 624-1119    | C-28        | 4.0.1         | 500     | Off        | **At risk**           | Yes                     | 5.0                  | Sept, G-16        | 1, 2, 4, 7, 10        |
| 624-1118    | C-29        | 4.0.3         | 500     | Off        | **At risk**           | Yes                     | 0                    | Sept, G-22        | 2, 4, 7, 10           |
| 624-1293    | C-30        | 4.0.1         | 500     | Off        | Not affected          | Yes                     | 5.0                  | \-                | 1, 4, 7               |
| **Gallery** |             |               |         |            |                       |                         |                      |                   |                       |
| 624-1239    | G-01        | 4.0.3         | 200     | Off        | Same board, safe here | Yes                     | 0                    | \-                | 5, 6, 7, 8, 10        |
| 624-1297    | G-02        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | \-                | 5, 6, 7, 8, 10        |
| 624-1243    | G-03        | 4.0.3         | 200     | Off        | Same board, safe here | Yes                     | 0                    | \-                | 5, 6, 7, 8, 10        |
| 624-1064    | G-04        | 4.0.1         | 200     | Off        | Same board, safe here | Yes                     | 12.5                 | \-                | 5, 6, 7, 8, 10        |
| 624-1175    | G-05        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-04        | 5, 6, 7, 8, 10        |
| 624-1235    | G-06        | 4.0.3         | 200     | On         | Same board, safe here | No                      | 20.0                 | \-                | 5, 7, 8, 10           |
| 624-1182    | G-07        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-05        | 5, 6, 7, 8, 10        |
| 624-1349    | G-08        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-11        | 5, 6, 7, 8, 10        |
| 624-1241    | G-09        | 4.0.3         | 200     | On         | Same board, safe here | No                      | 20.0                 | \-                | 5, 7, 8, 10           |
| 624-1174    | G-10        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-15        | 5, 6, 7, 8, 10        |
| 624-1344    | G-11        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-17        | 5, 6, 7, 8, 10        |
| 624-1069    | G-12        | 4.0.1         | 200     | On         | Same board, safe here | No                      | 32.5                 | \-                | 5, 7, 8, 10           |
| 624-1176    | G-13        | 4.0.3         | 200     | On         | Not affected          | No                      | 20.0                 | Sept, C-20        | 5, 7, 8, 10           |
| 624-1287    | G-14        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-27        | 5, 6, 7, 8, 10        |
| 624-1123    | G-15        | 4.0.3         | 200     | On         | Same board, safe here | No                      | 20.0                 | \-                | 5, 7, 8, 10           |
| 624-1291    | G-16        | 4.0.3         | 200     | Off        | Not affected          | Yes                     | 0                    | Sept, C-28        | 5, 6, 7, 8, 10        |
| 624-1063    | G-17        | 4.0.1         | 200     | Off        | Same board, safe here | Yes                     | 12.5                 | \-                | 5, 6, 7, 8, 10        |
| 624-1178    | G-18        | 4.0.3         | 200     | On         | Not affected          | No                      | 20.0                 | \-                | 5, 7, 8, 10           |
| 624-1120    | G-19        | 4.0.3         | 200     | Off        | Same board, safe here | Yes                     | 0                    | \-                | 5, 6, 7, 8, 10        |
| 624-1180    | G-20        | 4.0.1         | 200     | On         | Not affected          | No                      | 32.5                 | \-                | 5, 7, 8, 10           |

… (the rest is in the original file)

## PLN-2026-07\_internal.docx

[Open the file](output/PLN-2026-07_internal.docx) · Word document, 42 KB

**To:** Frank Stewart **For:** release on Friday 29 May 2026 to Contoocook, under MNDA 2024-031 **Prepared by:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

The notice is finished and ready for Beverly’s check. **Two things cannot wait: the agreement stops covering new disclosures on 3 June, and Wayne plans to put our notice in a dam safety filing, which the agreement forbids without our consent.** The short answer Tyler suggested would be wrong: 4.0.3 fixed the timing only with dither off, and we asked Contoocook to turn dither on.

#### Decisions you make by signing

|     | **Decision**              | **What the notice says**                                                  | **Why**                                                                                                                                                                            |
|-----|---------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | MNDA extension            | An amendment will follow                                                  | Section 5.1 ends it on 3 June, three working days after release. Every later update, including the 4.1 release in September, falls outside it. Send the amendment with the notice. |
| 2   | Owner’s report            | No consent. We offer a separate statement by 12 June if he asks by 5 June | Section 3.2 bars the owner and the filing. You and Beverly decide what the statement may say. If you prefer to consent, change section 6.                                          |
| 3   | Chamber 2: firmware first | 4.1 on 16 September. Rework opens 19 October                              | See below.                                                                                                                                                                         |
| 4   | Crest fix by exchange     | 11 crest units replaced by 2 spares and 9 gallery units                   | Solves the crest by 25 September at no hardware cost. Needs Wayne’s crew.                                                                                                          |
| 5   | Rework at no charge       | “At no charge, freight included”                                          | It is an erratum, and the plan already books freight to us. Cost below.                                                                                                            |
| 6   | IRS 2.1 shortfall         | Asks him to accept 126.2 dB against 127.0 until 4.1                       | Dither is the only cure for false lines in the gallery. He owns the waiver.                                                                                                        |
| 7   | Admissions                | Says our 14 January advice was wrong and our 4.0.3 check missed dither    | His data are wrong because of it. Section 6.2 asks for good faith on fitness.                                                                                                      |

#### Chamber 2 order: firmware regression (F4) before board qualification (H3)

|                                              | **F4 first (chosen)**                                                      | **H3 first**                                                               |
|----------------------------------------------|----------------------------------------------------------------------------|----------------------------------------------------------------------------|
| **Chamber runs**                             | F4 20 July to 4 August; H3 5 to 14 August                                  | H3 20 to 29 July; F4 30 July to 14 August                                  |
| **Firmware 4.1: computed, then external**    | 1 September, then **16 September**. Inside the outage, 8 working days left | 14 September, then **28 September**. Misses the outage; next is April 2027 |
| **Rework opens: computed, then external**    | 5 October, then **19 October**                                             | 17 September, then **1 October**                                           |
| **First batch back, from the external date** | 9 November. Misses 1 November                                              | 22 October. Makes 1 November                                               |

Neither order delivers both. The crest has another permanent route, the exchange, and the gallery has none: miss September and it waits until April. No earlier slot exists. The week of 6 July has only 5 free days. F7 can slip 7 working days before the external date leaves the outage, and H3 ends 5 working days before the 24 August booking. The March dates (15 July and 7 August) are dead; nobody should quote them. If Wayne refuses the exchange, H3 first is the better order. Ask him early: the chamber opens on 20 July.

#### What I withheld, and why

| **Withheld**                                                | **Reason (DC-07 section 3)**                                                                                                                                                         |
|-------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| How line frequency relates to DC level                      | Restricted. With the published full scale it gives the modulator clock. The notice says it is withheld. Wayne’s own two records hold enough to work it out; I did not point to that. |
| Dither and filter design                                    | Restricted. He gets the delays in full, because section 4.1 does not let us hold back an effect.                                                                                     |
| Capacitor, date code 2417, the supplier and its 8D report   | Restricted and internal. The 8D is under the supplier’s terms. The notice says “one component in the start-up circuit”.                                                              |
| Other customers, field numbers, reel and work order records | Internal.                                                                                                                                                                            |
| Costs, chamber conflicts, Basswood                          | Restricted. He gets dates only, marked as targets.                                                                                                                                   |

#### Cost exposure

|                                                              | **Units** | **USD**       |
|--------------------------------------------------------------|-----------|---------------|
| Contoocook, crest only                                       | 11        | 2,840.64      |
| Contoocook, all with the affected lot                        | 23        | 5,939.52      |
| Contoocook with the one-time 6,500.00                        | 23        | **12,439.52** |
| Other customers, affected                                    | 110       | 28,406.40     |
| Other customers, reel change not settled (MB-30284 to 30288) | 5         | 1,291.20      |
| Whole field with the one-time cost                           | 138       | **42,137.12** |

Rework is 258.24 a unit. The field is 12 batches. Fallback if the exchange fails: 11 units from the 38 good ones in our stock, 16,348.20 at standard cost. **Hold the 17 affected units in our own stock (3,132.08 to rework) and service spares MB-30239, MB-30406 and MB-30425.**

#### Technical calls in the notice

- **Setpoint 14.0 V, floor 13.5 V.** All 14 affected units started at −35 °C on 13.5 V at the recorder. 14.0 V is the top of his range and leaves 0.5 V for wiring. The cost is a longer wait after a run-down.

- **Crest trim +100 mV.** Sensor drift of 30 mV, the trim tolerance and the 500 sps band need at least 60 mV. Our sweep stopped at 15 mV, so this is judgment and the notice says so.

- **14-day clock visits stay**, with correction by PPS_DELTA. Weekly visits without correction would still miss 5 ms.

- **Network stream stall (AP-1251)** is mentioned as unsettled, without its source.

#### Where our own records are wrong

- **AP-1191.** Support said 4.0.1 reads early. All bench runs read late. Contoocook’s 200 sps data are now 25.0 ms out. Find everyone else who was given this.

- **AP-1231.** Closed on 200 sps, dither off. Reopen it: dither adds 20.0 ms at 200 sps and 8.0 ms at 500 sps.

- **AP-1195.** Opened as five dead stations with one fault. C-19 is a battery. C-04 and C-05 are at risk and the build record does not show it, because their boards came in at RMA.

- **AP-1223.** “Behaves as designed” contradicts the data sheet. It has probably cost Contoocook its past clock corrections.

- **AP-1240.** His second gallery record was received on 23 April and not looked at. It settles the 8.3 and 19.6 Hz question.

#### Actions that follow

- **Other customers need notices.** AP-1236 (Baie Bleue, one station 8 ms late at 500 sps, dither on) is our dither delay. AP-1131, 1157 and 1170 look like the false line. AP-1187 looks like the cold start, and AP-1198 may be. AP-1178 is the holdover limit.

- **Add two tests to F3: a line sweep and time-tag runs on dither v2.** Neither exists. Without them we cannot say 4.1 meets 2.3 or 2.4. At gain 1 the beta clears 2.1 by only 0.4 dB, on three units.

- **Run a 14-day holdover at 8 °C.** Chamber 1 can do it. We measured 7 days. I calculate about 12 ms of spread at 14 days, and 0.7 ms left after correction. The notice gives neither figure.

- **Examine MB-30362 and MB-30513** (RMA-420, RMA-474). Both were cold no-starts and neither is from lot 2417. They are the one sign that the lot is not the whole story. RMA-420 was also closed by fitting an affected board.

- **Cold-start margin.** 0 failures in 14 at −35 °C and 13.5 V still allows a 19 % failure rate at 95 % confidence. That is why the notice does not call the setpoint a cure.

## PLN-2026-07\_workbook.xlsx

[Open the file](output/PLN-2026-07_workbook.xlsx) · Excel workbook, 171 KB

**Sheet: Read me**

| PLN-2026-07 workbook |   |
|---|---|
| APPLETREE POINT RESTRICTED. Holds cost, supplier-lot, converter and other-customer data. It stays inside the company. |   |
| Purpose | Calculations behind PLN-2026-07.docx and PLN-2026-07\_internal.docx. |
| Class | RESTRICTED (DC-07 section 3). Do not send with the notice. |
| Colors | Blue = typed input. Black = text, copied record or formula. Yellow fill = computed result. |
| Trace | Every figure printed in the two documents, linked to the cell that produces it. |
| Units | One row for each of the 56 recorders: board, lot, state, errors, actions. |
| Time segments | Correction by serial number and date. |
| Reel log, Boards, RMA | Trace of capacitor lot to board to unit. |
| Time tag, Cold start, Noise, Line sweep, Holdover | EN-0412 raw rows with the reductions beside them. |
| Gallery records | Fits to the customer records and the checks on them. |
| Schedule | Both Chamber 2 orders. |
| Costs | Recipient and field exposure. |
| IRS compliance | Worst measured values against IRS-0091 section 2. |
| DC-07 check | Clause by clause, for Contracts. |
| Calls and gaps | Judgments made, source conflicts, what is not settled. |
| Sources | EN-0412 (13 May 2026); AP-624\_board\_build\_and\_RMA (14 May 2026); AP-624\_sustaining\_plan (15 May 2026); CMS\_recorder\_fleet (8 May 2026); CMS\_gallery\_records (21 and 22 April 2026); CMS-IRS-0091 rev C; TN-188 rev 4; DS-624 rev 7; DC-07 rev F; MNDA 2024-031; issue tracker (14 May 2026). |

**Sheet: Trace**

| Trace of every number in the notice and the memo |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Printed = the figure in the document. Workbook value = live link. Check = the printed figure equals the workbook value at the printed precision. |   |   |   |   |   |   |   |
| # | Document | Statement | Printed | Workbook value | Check | Name or cell | Location |
|   |   | Cold start (A, Table 1) |   |   |   |   |   |
| 1 | Notice | Affected units failing at -20 C, 11.0 V | 0 | 0 | OK | cs\_fail\_a20\_11 | Cold start!M5 |
| 2 | Notice | -20 C, 12.0 V | 0 | 0 | OK | cs\_fail\_a20\_12 | Cold start!M6 |
| 3 | Notice | -20 C, 13.5 V | 0 | 0 | OK | cs\_fail\_a20\_135 | Cold start!M7 |
| 4 | Notice | -30 C, 11.0 V | 5 | 5 | OK | cs\_fail\_a30\_11 | Cold start!M8 |
| 5 | Notice | -30 C, 12.0 V | 1 | 1 | OK | cs\_fail\_a30\_12 | Cold start!M9 |
| 6 | Notice | -30 C, 13.5 V | 0 | 0 | OK | cs\_fail\_a30\_135 | Cold start!M10 |
| 7 | Notice | -35 C, 11.0 V | 11 | 11 | OK | cs\_fail\_a35\_11 | Cold start!M11 |
| 8 | Notice | -35 C, 12.0 V | 6 | 6 | OK | cs\_fail\_a35\_12 | Cold start!M12 |
| 9 | Notice, memo | -35 C, 13.5 V | 0 | 0 | OK | cs\_fail\_a35\_135 | Cold start!M13 |
| 10 | Notice | -40 C, 11.0 V | 13 | 13 | OK | cs\_fail\_a40\_11 | Cold start!M14 |
| 11 | Notice | -40 C, 12.0 V | 10 | 10 | OK | cs\_fail\_a40\_12 | Cold start!M15 |
| 12 | Notice | -40 C, 13.5 V | 3 | 3 | OK | cs\_fail\_a40\_135 | Cold start!M16 |
| 13 | Notice, memo | Affected units tested | 14 | 14 | OK | cs\_n\_a35\_11 | Cold start!K11 |
| 14 | Notice | Other units tested | 22 | 22 | OK | cs\_n\_u35\_11 | Cold start!K23 |
| 15 | Notice | Failures among the other units | 0 | 0 | OK | cs\_unfail | Cold start!M30 |
| 16 | Notice, memo | Crest units at risk | 11 | 11 | OK | n\_c | Units!E63 |
| 17 | Notice | Crest stations that stay at 12.6 V | 19 | 19 | OK | n\_okc | Units!E76 |
| 18 | Notice | Gallery units with the same board | 10 | 10 | OK | n\_g | Units!E64 |
| 19 | Notice | Spares with the same board | 2 | 2 | OK | n\_s | Units!E65 |
| 20 | Notice | Good spares | 2 | 2 | OK | n\_oks | Units!E69 |
| 21 | Notice, memo | Crest units to exchange in September | 9 | 9 | OK | n\_sw | Units!E70 |
| 22 | Notice | Stuck unit draw, A | 0.4 | 0.4 | OK | hic\_A | Cold start!M34 |
| 23 | Notice | Normal load at 12 V, A (half of 0.4) | 0.2 | 0.2 | OK | norm\_A | Cold start!M37 |
| 24 | Notice | Drain, Ah a day | 10 | 9.6 | OK | hic\_Ah | Cold start!M35 |
| 25 | Notice, memo | Reconnect setpoint, V | 14 | 14 | OK | set\_v | Cold start!M41 |
| 26 | Notice, memo | Setpoint floor, V | 13.5 | 13.5 | OK | set\_min | Cold start!M40 |
| 27 | Notice, memo | Allowance for wiring, V | 0.5 | 0.5 | OK | set\_all | Cold start!M42 |
|   |   | Time tags (C, D, questions 3 and 4) |   |   |   |   |   |
| 28 | Notice | 4.0.1, dither off, 200 sps, ms late | 12.5 | 12.5 | OK | tag\_401\_200\_Off | Time tag!R10 |
| 29 | Notice | 4.0.1, dither off, 500 sps | 5 | 5 | OK | tag\_401\_500\_Off | Time tag!R12 |
| 30 | Notice | 4.0.1, dither on, 200 sps | 32.5 | 32.5 | OK | tag\_401\_200\_On | Time tag!R11 |
| 31 | Notice, memo | 4.0.3, dither on, 200 sps | 20 | 20 | OK | tag\_403\_200\_On | Time tag!R17 |
| 32 | Notice, memo | 4.0.3, dither on, 500 sps | 8 | 8 | OK | tag\_403\_500\_On | Time tag!R19 |
| 33 | Notice | 4.0.3, dither off, 200 sps | 0 | 0 | OK | tag\_403\_200\_Off | Time tag!R16 |
| 34 | Notice | 4.0.3, dither off, 500 sps | 0 | 0 | OK | tag\_403\_500\_Off | Time tag!R18 |
| 35 | Notice | 3.8.2, 200 sps | 0 | 0 | OK | tag\_382\_200\_Off | Time tag!R6 |
| 36 | Notice | 3.8.2, 500 sps | 0 | 0 | OK | tag\_382\_500\_Off | Time tag!R7 |
| 37 | Notice | Agreement of the runs, ms | 0.03 | 0.032 | OK | tag\_scatter | Time tag!O21 |
| 38 | Notice, memo | To subtract after +12.5: 200 sps | 25 | 25 | OK | sh\_a | Time tag!O30 |
| 39 | Notice | 500 sps | 17.5 | 17.5 | OK | sh\_b | Time tag!O31 |
| 40 | Notice | dither on, G-12 and G-20 | 45 | 45 | OK | sh\_c | Time tag!O32 |
| 41 | Notice | Lag at 3.1 Hz, degrees | 22 | 22.32 | OK | lag\_0 | Time tag!L25 |
| 42 | Notice | Lag at 5.4 Hz | 39 | 38.88 | OK | lag\_1 | Time tag!L26 |
| 43 | Notice | Lag at 12.0 Hz | 86 | 86.4 | OK | lag\_2 | Time tag!L27 |
| 44 | Notice | Delay in the customer record at 12.0 Hz, ms | 19.9 | 19.9189 | OK | glag2 | Gallery records!H49 |
| 45 | Notice | at 5.4 Hz | 19.7 | 19.7169 | OK | glag1 | Gallery records!F49 |
| 46 | Notice | at 3.1 Hz | 19.8 | 19.7627 | OK | glag0 | Gallery records!D49 |
| 47 | Notice | Gallery units on 4.0.3 with dither on | 6 | 6 | OK | n\_d403 | Units!E75 |
| 48 | Notice | Gallery units with dither on | 8 | 8 | OK | n\_don | Units!E73 |
| 49 | Notice | Gallery units with dither off (step 6) | 14 | 14 | OK | n\_doff | Units!E74 |
| 50 | Notice | Crest units still on 4.0.1 (step 1) | 8 | 8 | OK | n\_c401 | Units!E71 |
| 51 | Notice | Gallery units still on 4.0.1 | 4 | 4 | OK | n\_g401 | Units!E72 |
| 52 | Notice | Dither-off gallery stations with no record supplied (14 less 5) | 9 | 9 | OK | n\_doff-5 | see name |
| 53 | Notice | Crest stations | 30 | 30 | OK | n\_ct | Units!E77 |
|   |   | Frequencies and false lines (B, questions 2 and 7) |   |   |   |   |   |
| 54 | Notice | 3.1 Hz mode | 3.1 | 3.1144 | OK | m\_31 | Gallery records!H22 |

… (125 more rows in the original file)

**Sheet: Units**

| Unit-by-unit table - 56 recorders held by Contoocook |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Board now = build record corrected by RMA exchanges. Lot and tag error are formulas. State as of 8 May 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Station | Location | Board as built | Board now | RMA trail | Lot now (DC) | Cold-start group | Can fail to start at this location | Firmware | sps | Gain | Dither | Tag error now, ms late | False line now | Clock drift applies |
| 624-1068 | C-01 | Crest | MB-30192 | MB-30139 | RMA-441 2025-08-21: MB-30192 out, MB-30139 in | 2409 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1121 | C-02 | Crest | MB-30250 | MB-30158 | RMA-444 2025-09-09: MB-30250 out, MB-30158 in | 2409 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1242 | C-03 | Crest | MB-30381 | MB-30182 | RMA-462 2025-10-14: MB-30381 out, MB-30182 in | 2446 (refurb) | Not affected | No | 4.0.1 | 200 | 1 | Off | 12.5 | Yes | No, GNSS |
| 624-1186 | C-04 | Crest | MB-30320 | MB-30201 | RMA-450 2025-09-16: MB-30320 out, MB-30201 in | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1181 | C-05 | Crest | MB-30315 | MB-30263 | RMA-456 2025-10-07: MB-30315 out, MB-30263 in | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1067 | C-06 | Crest | MB-30191 | MB-30191 | RMA-453 2025-09-25: same board | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1288 | C-07 | Crest | MB-30432 | MB-30432 | none | 2446 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1348 | C-08 | Crest | MB-30497 | MB-30497 | none | 2446 or 2503 | Not affected | No | 4.0.1 | 200 | 1 | Off | 12.5 | Yes | No, GNSS |
| 624-1066 | C-09 | Crest | MB-30190 | MB-30190 | none | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1177 | C-10 | Crest | MB-30311 | MB-30311 | none | 2422 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1124 | C-11 | Crest | MB-30253 | MB-30253 | none | 2417 | Affected | YES | 4.0.1 | 200 | 1 | Off | 12.5 | Yes | No, GNSS |
| 624-1345 | C-12 | Crest | MB-30494 | MB-30494 | none | 2446 or 2503 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1292 | C-13 | Crest | MB-30436 | MB-30436 | none | 2446 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1347 | C-14 | Crest | MB-30496 | MB-30496 | none | 2446 or 2503 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1065 | C-15 | Crest | MB-30189 | MB-30189 | none | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1295 | C-16 | Crest | MB-30439 | MB-30439 | none | 2446 | Not affected | No | 4.0.1 | 200 | 1 | Off | 12.5 | Yes | No, GNSS |
| 624-1122 | C-17 | Crest | MB-30251 | MB-30251 | none | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1343 | C-18 | Crest | MB-30492 | MB-30492 | none | 2446 or 2503 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1346 | C-19 | Crest | MB-30495 | MB-30495 | none | 2446 or 2503 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1238 | C-20 | Crest | MB-30377 | MB-30377 | none | 2417 | Affected | YES | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1184 | C-21 | Crest | MB-30318 | MB-30318 | none | 2422 | Not affected | No | 4.0.1 | 200 | 1 | Off | 12.5 | Yes | No, GNSS |
| 624-1289 | C-22 | Crest | MB-30433 | MB-30433 | none | 2446 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1294 | C-23 | Crest | MB-30438 | MB-30438 | none | 2446 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1185 | C-24 | Crest | MB-30319 | MB-30319 | none | 2422 | Not affected | No | 4.0.1 | 200 | 1 | Off | 12.5 | Yes | No, GNSS |
| 624-1179 | C-25 | Crest | MB-30313 | MB-30313 | none | 2422 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1290 | C-26 | Crest | MB-30434 | MB-30434 | none | 2446 | Not affected | No | 4.0.3 | 200 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1062 | C-27 | Crest | MB-30186 | MB-30186 | none | 2417 | Affected | YES | 4.0.3 | 500 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1119 | C-28 | Crest | MB-30248 | MB-30248 | none | 2417 | Affected | YES | 4.0.1 | 500 | 1 | Off | 5 | Yes | No, GNSS |
| 624-1118 | C-29 | Crest | MB-30247 | MB-30247 | none | 2417 | Affected | YES | 4.0.3 | 500 | 1 | Off | 0 | Yes | No, GNSS |
| 624-1293 | C-30 | Crest | MB-30437 | MB-30437 | none | 2446 | Not affected | No | 4.0.1 | 500 | 1 | Off | 5 | Yes | No, GNSS |
| 624-1239 | G-01 | Gallery | MB-30378 | MB-30378 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1297 | G-02 | Gallery | MB-30441 | MB-30177 | RMA-435 2025-07-30: MB-30441 out, MB-30239 in; RMA-465 2025-10-22: MB-30239 out, MB-30177 in | 2409 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1243 | G-03 | Gallery | MB-30382 | MB-30382 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1064 | G-04 | Gallery | MB-30188 | MB-30188 | none | 2417 | Affected | No, 6 to 9 C | 4.0.1 | 200 | 16 | Off | 12.5 | Yes | Yes |
| 624-1175 | G-05 | Gallery | MB-30309 | MB-30309 | none | 2422 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1235 | G-06 | Gallery | MB-30374 | MB-30374 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | On | 20 | No | Yes |
| 624-1182 | G-07 | Gallery | MB-30316 | MB-30316 | none | 2422 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1349 | G-08 | Gallery | MB-30498 | MB-30498 | none | 2446 or 2503 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1241 | G-09 | Gallery | MB-30380 | MB-30380 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | On | 20 | No | Yes |
| 624-1174 | G-10 | Gallery | MB-30308 | MB-30308 | none | 2422 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1344 | G-11 | Gallery | MB-30493 | MB-30493 | none | 2446 or 2503 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1069 | G-12 | Gallery | MB-30193 | MB-30193 | none | 2417 | Affected | No, 6 to 9 C | 4.0.1 | 200 | 16 | On | 32.5 | No | Yes |
| 624-1176 | G-13 | Gallery | MB-30310 | MB-30310 | none | 2422 | Not affected | No | 4.0.3 | 200 | 16 | On | 20 | No | Yes |
| 624-1287 | G-14 | Gallery | MB-30431 | MB-30431 | none | 2446 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1123 | G-15 | Gallery | MB-30252 | MB-30252 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | On | 20 | No | Yes |
| 624-1291 | G-16 | Gallery | MB-30435 | MB-30435 | none | 2446 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1063 | G-17 | Gallery | MB-30187 | MB-30187 | none | 2417 | Affected | No, 6 to 9 C | 4.0.1 | 200 | 16 | Off | 12.5 | Yes | Yes |
| 624-1178 | G-18 | Gallery | MB-30312 | MB-30312 | none | 2422 | Not affected | No | 4.0.3 | 200 | 16 | On | 20 | No | Yes |
| 624-1120 | G-19 | Gallery | MB-30249 | MB-30249 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1180 | G-20 | Gallery | MB-30314 | MB-30314 | none | 2422 | Not affected | No | 4.0.1 | 200 | 16 | On | 32.5 | No | Yes |
| 624-1237 | G-21 | Gallery | MB-30376 | MB-30376 | none | 2417 | Affected | No, 6 to 9 C | 4.0.3 | 200 | 16 | On | 20 | No | Yes |
| 624-1187 | G-22 | Gallery | MB-30321 | MB-30321 | none | 2422 | Not affected | No | 4.0.3 | 200 | 16 | Off | 0 | Yes | Yes |
| 624-1296 | SP-1 | Stores | MB-30440 | MB-30440 | none | 2446 | Not affected | No | 4.0.1 | - | - | Off | - | - | - |
| 624-1183 | SP-2 | Stores | MB-30317 | MB-30317 | none | 2422 | Not affected | No | 4.0.1 | - | - | Off | - | - | - |
| 624-1236 | SP-3 | Stores | MB-30375 | MB-30375 | none | 2417 | Affected | Yes if on crest | 4.0.1 | - | - | Off | - | - | - |
| 624-1240 | SP-4 | Stores | MB-30379 | MB-30379 | none | 2417 | Affected | Yes if on crest | 4.0.1 | - | - | Off | - | - | - |
| Counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (16 more rows and more columns in the original file)

**Sheet: Time segments**

| Time-tag correction by serial number and date |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From the customer configuration log. Every change took effect 00:00 UTC. Late = tag reads later than true time, so the correction is subtracted. |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Station | From (00:00 UTC) | To (00:00 UTC) | Firmware | sps | Gain | Dither | Tag is late by, ms | Subtract from original tags, ms | Customer added, ms | Subtract from tags already shifted, ms |
| 624-1068 | C-01 | 2025-08-30 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1068 | C-01 | 2025-11-12 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1068 | C-01 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1121 | C-02 | 2025-09-18 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1121 | C-02 | 2025-11-13 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1121 | C-02 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1242 | C-03 | 2025-10-23 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1242 | C-03 | 2025-11-11 | now | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1186 | C-04 | 2025-09-25 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1186 | C-04 | 2025-11-12 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1186 | C-04 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1181 | C-05 | 2025-10-16 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1181 | C-05 | 2025-11-13 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1181 | C-05 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1067 | C-06 | 2025-10-04 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1067 | C-06 | 2025-11-11 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1067 | C-06 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1288 | C-07 | 2025-09-05 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1288 | C-07 | 2025-11-12 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1288 | C-07 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1348 | C-08 | 2025-09-06 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1348 | C-08 | 2025-11-13 | now | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1066 | C-09 | 2025-09-08 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1066 | C-09 | 2025-11-11 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1066 | C-09 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1177 | C-10 | 2025-09-10 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1177 | C-10 | 2025-11-12 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1177 | C-10 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1124 | C-11 | 2025-09-11 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1124 | C-11 | 2025-11-13 | now | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1345 | C-12 | 2025-09-13 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1345 | C-12 | 2025-11-11 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1345 | C-12 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1292 | C-13 | 2025-09-14 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1292 | C-13 | 2025-11-12 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1292 | C-13 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1347 | C-14 | 2025-09-16 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1347 | C-14 | 2025-11-13 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1347 | C-14 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1065 | C-15 | 2025-09-18 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1065 | C-15 | 2025-11-11 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1065 | C-15 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1295 | C-16 | 2025-09-19 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1295 | C-16 | 2025-11-12 | now | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1122 | C-17 | 2025-09-21 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1122 | C-17 | 2025-11-13 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1122 | C-17 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1343 | C-18 | 2025-09-22 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1343 | C-18 | 2025-11-11 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1343 | C-18 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1346 | C-19 | 2025-09-24 | 2025-11-12 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1346 | C-19 | 2025-11-12 | 2026-02-18 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1346 | C-19 | 2026-02-18 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1238 | C-20 | 2025-09-26 | 2025-11-13 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1238 | C-20 | 2025-11-13 | 2026-02-17 | 4.0.1 | 200 | 1 | Off | 12.5 | 12.5 | 12.5 | 25 |
| 624-1238 | C-20 | 2026-02-17 | now | 4.0.3 | 200 | 1 | Off | 0 | 0 | 0 | 0 |
| 624-1184 | C-21 | 2025-09-27 | 2025-11-11 | 3.8.2 | 200 | 1 | Off | 0 | 0 | 0 | 0 |

… (91 more rows in the original file)

**Sheet: Reel log**

| Hold-up capacitor reels and the work order split (RESTRICTED) |   |   |   |   |   |
|---|---|---|---|---|---|
| Copied from the build record file. The split inside WO-2433 is bracketed by the date codes read off parts in EN-0412. |   |   |   |   |   |
| Reel | Date code | Work order | Loaded | Removed | Remark |
| R-5490 | DC 2409 | WO-2427 | 2024-04-08 |   | Run complete |
| R-5521 | DC 2417 | WO-2431 | 2024-06-10 | 2024-06-14 | Run complete, reel returned part used |
| R-5521 | DC 2417 | WO-2433 | 2024-08-19 | 2024-08-21 | Reel ran out during run, replaced with R-5529. Panel at changeover not recorded. |
| R-5529 | DC 2422 | WO-2433 | 2024-08-21 | 2024-08-23 | Finished the run |
| R-5529 | DC 2422 | WO-2436 | 2024-10-14 | 2024-10-18 | Run complete |
| R-5538 | DC 2417 | WO-2440 | 2024-12-09 | 2024-12-13 | Second reel received under same supplier delivery as R-5521 |
| R-5560 | DC 2446 | WO-2447 | 2025-03-17 | 2025-03-21 | Run complete |
| R-5560 | DC 2446 | WO-2452 | 2025-06-02 | 2025-06-04 |   |
| R-5571 | DC 2503 | WO-2452 | 2025-06-04 | 2025-06-06 |   |
| WO-2433: where the reel ran out |   |   |   |   |   |
| Last board read as DC 2417 |   |   | 30283 |   | EN-0412 cold start, MB-30283 (624-1152) |
| First board read as DC 2422 |   |   | 30289 |   | EN-0412 cold start, MB-30289 (624-1158) |
| Boards not settled |   |   | 5 |   | MB-30284 to MB-30288. Treated as affected. None is in a Contoocook unit. Assumes boards were loaded in number order. |
| Note |   |   |   |   | The reel log says the reel ran out on 2024-08-21; boards dated 2024-08-22 still carry DC 2417. The date code read off the part is used. |

**Sheet: Boards**

| All 420 main boards, lot and present location (INTERNAL / RESTRICTED) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot is a formula: work order plus the WO-2433 split, with MB-30182 overridden because RMA-462 replaced its capacitors from reel R-5560. |   |   |   |   |   |   |   |   |   |   |   |   |
| Main board | Work order | Build date | PCB rev | Unit as built | Status as built | Shipped to | Number | Lot (DC) | Group | Unit now | Status now | Held by now |
| MB-30120 | WO-2427 | 2024-04-08 | D | 624-1001 | Shipped | Saranac Rail Geotech | 30120 | 2409 | Not affected | 624-1001 | Shipped | Saranac Rail Geotech |
| MB-30121 | WO-2427 | 2024-04-08 | D | 624-1002 | Shipped | Saranac Rail Geotech | 30121 | 2409 | Not affected | 624-1002 | Shipped | Saranac Rail Geotech |
| MB-30122 | WO-2427 | 2024-04-08 | D | 624-1003 | Shipped | Saranac Rail Geotech | 30122 | 2409 | Not affected | 624-1003 | Shipped | Saranac Rail Geotech |
| MB-30123 | WO-2427 | 2024-04-08 | D | 624-1004 | Shipped | Saranac Rail Geotech | 30123 | 2409 | Not affected | 624-1004 | Shipped | Saranac Rail Geotech |
| MB-30124 | WO-2427 | 2024-04-08 | D | 624-1005 | Shipped | Saranac Rail Geotech | 30124 | 2409 | Not affected | 624-1005 | Shipped | Saranac Rail Geotech |
| MB-30125 | WO-2427 | 2024-04-08 | D | 624-1006 | Shipped | Saranac Rail Geotech | 30125 | 2409 | Not affected | 624-1006 | Shipped | Saranac Rail Geotech |
| MB-30126 | WO-2427 | 2024-04-08 | D | 624-1007 | Shipped | Saranac Rail Geotech | 30126 | 2409 | Not affected | 624-1007 | Shipped | Saranac Rail Geotech |
| MB-30127 | WO-2427 | 2024-04-08 | D | 624-1008 | Shipped | Penobscot Basin Survey | 30127 | 2409 | Not affected | 624-1008 | Shipped | Penobscot Basin Survey |
| MB-30128 | WO-2427 | 2024-04-08 | D | 624-1009 | Shipped | Penobscot Basin Survey | 30128 | 2409 | Not affected | 624-1009 | Shipped | Penobscot Basin Survey |
| MB-30129 | WO-2427 | 2024-04-08 | D | 624-1010 | Shipped | Penobscot Basin Survey | 30129 | 2409 | Not affected | 624-1010 | Shipped | Penobscot Basin Survey |
| MB-30130 | WO-2427 | 2024-04-08 | D | 624-1011 | Shipped | Penobscot Basin Survey | 30130 | 2409 | Not affected | 624-1011 | Shipped | Penobscot Basin Survey |
| MB-30131 | WO-2427 | 2024-04-08 | D | 624-1012 | Scrapped |   | 30131 | 2409 | Not affected | 624-1012 | Scrapped |   |
| MB-30132 | WO-2427 | 2024-04-09 | D | 624-1013 | Shipped | Penobscot Basin Survey | 30132 | 2409 | Not affected | 624-1013 | Shipped | Penobscot Basin Survey |
| MB-30133 | WO-2427 | 2024-04-09 | D | 624-1014 | Shipped | Penobscot Basin Survey | 30133 | 2409 | Not affected | 624-1014 | Shipped | Penobscot Basin Survey |
| MB-30134 | WO-2427 | 2024-04-09 | D | 624-1015 | Shipped | Harmon Tunnel JV | 30134 | 2409 | Not affected | 624-1015 | Shipped | Harmon Tunnel JV |
| MB-30135 | WO-2427 | 2024-04-09 | D | 624-1016 | Shipped | Harmon Tunnel JV | 30135 | 2409 | Not affected | 624-1016 | Shipped | Harmon Tunnel JV |
| MB-30136 | WO-2427 | 2024-04-09 | D | 624-1017 | Shipped | Harmon Tunnel JV | 30136 | 2409 | Not affected | 624-1017 | Shipped | Harmon Tunnel JV |
| MB-30137 | WO-2427 | 2024-04-09 | D | 624-1018 | Shipped | Harmon Tunnel JV | 30137 | 2409 | Not affected | 624-1018 | Shipped | Harmon Tunnel JV |
| MB-30138 | WO-2427 | 2024-04-09 | D | 624-1019 | Shipped | Harmon Tunnel JV | 30138 | 2409 | Not affected | - | Removed at RMA |   |
| MB-30139 | WO-2427 | 2024-04-09 | D | (service spare) | Service stock |   | 30139 | 2409 | Not affected | 624-1068 | Shipped | Contoocook Monitoring Systems |
| MB-30140 | WO-2427 | 2024-04-09 | D | 624-1020 | Shipped | Harmon Tunnel JV | 30140 | 2409 | Not affected | 624-1020 | Shipped | Harmon Tunnel JV |
| MB-30141 | WO-2427 | 2024-04-09 | D | 624-1021 | Shipped | Harmon Tunnel JV | 30141 | 2409 | Not affected | 624-1021 | Shipped | Harmon Tunnel JV |
| MB-30142 | WO-2427 | 2024-04-09 | D | 624-1022 | Shipped | Distributor - EU | 30142 | 2409 | Not affected | 624-1022 | Shipped | Distributor - EU |
| MB-30143 | WO-2427 | 2024-04-09 | D | 624-1023 | Shipped | Distributor - EU | 30143 | 2409 | Not affected | 624-1023 | Shipped | Distributor - EU |
| MB-30144 | WO-2427 | 2024-04-10 | D | 624-1024 | Shipped | Distributor - EU | 30144 | 2409 | Not affected | 624-1024 | Shipped | Distributor - EU |
| MB-30145 | WO-2427 | 2024-04-10 | D | 624-1025 | Shipped | Distributor - EU | 30145 | 2409 | Not affected | 624-1025 | Shipped | Distributor - EU |
| MB-30146 | WO-2427 | 2024-04-10 | D | 624-1026 | Shipped | Distributor - EU | 30146 | 2409 | Not affected | 624-1026 | Shipped | Distributor - EU |
| MB-30147 | WO-2427 | 2024-04-10 | D | 624-1027 | Shipped | Distributor - EU | 30147 | 2409 | Not affected | 624-1027 | Shipped | Distributor - EU |
| MB-30148 | WO-2427 | 2024-04-10 | D | 624-1028 | Shipped | Distributor - EU | 30148 | 2409 | Not affected | 624-1028 | Shipped | Distributor - EU |
| MB-30149 | WO-2427 | 2024-04-10 | D | 624-1029 | Shipped | Distributor - Pacific | 30149 | 2409 | Not affected | 624-1029 | Shipped | Distributor - Pacific |
| MB-30150 | WO-2427 | 2024-04-10 | D | 624-1030 | Shipped | Distributor - Pacific | 30150 | 2409 | Not affected | 624-1030 | Shipped | Distributor - Pacific |
| MB-30151 | WO-2427 | 2024-04-10 | D | 624-1031 | Shipped | Distributor - Pacific | 30151 | 2409 | Not affected | 624-1031 | Shipped | Distributor - Pacific |
| MB-30152 | WO-2427 | 2024-04-10 | D | 624-1032 | Stock |   | 30152 | 2409 | Not affected | 624-1032 | Stock |   |
| MB-30153 | WO-2427 | 2024-04-10 | D | 624-1033 | Shipped | Distributor - Pacific | 30153 | 2409 | Not affected | 624-1033 | Shipped | Distributor - Pacific |
| MB-30154 | WO-2427 | 2024-04-10 | D | 624-1034 | Shipped | Distributor - Pacific | 30154 | 2409 | Not affected | 624-1034 | Shipped | Distributor - Pacific |
| MB-30155 | WO-2427 | 2024-04-10 | D | 624-1035 | Shipped | Distributor - Pacific | 30155 | 2409 | Not affected | 624-1035 | Shipped | Distributor - Pacific |
| MB-30156 | WO-2427 | 2024-04-11 | D | 624-1036 | Shipped | Ossipee Quarry Services | 30156 | 2409 | Not affected | 624-1036 | Shipped | Ossipee Quarry Services |
| MB-30157 | WO-2427 | 2024-04-11 | D | 624-1037 | Shipped | Ossipee Quarry Services | 30157 | 2409 | Not affected | 624-1037 | Shipped | Ossipee Quarry Services |
| MB-30158 | WO-2427 | 2024-04-11 | D | (service spare) | Service stock |   | 30158 | 2409 | Not affected | 624-1121 | Shipped | Contoocook Monitoring Systems |
| MB-30159 | WO-2427 | 2024-04-11 | D | 624-1038 | Shipped | Ossipee Quarry Services | 30159 | 2409 | Not affected | 624-1038 | Shipped | Ossipee Quarry Services |
| MB-30160 | WO-2427 | 2024-04-11 | D | 624-1039 | Shipped | Ossipee Quarry Services | 30160 | 2409 | Not affected | 624-1039 | Shipped | Ossipee Quarry Services |
| MB-30161 | WO-2427 | 2024-04-11 | D | 624-1040 | Shipped | Ossipee Quarry Services | 30161 | 2409 | Not affected | 624-1040 | Shipped | Ossipee Quarry Services |
| MB-30162 | WO-2427 | 2024-04-11 | D | 624-1041 | Shipped | Ossipee Quarry Services | 30162 | 2409 | Not affected | 624-1041 | Shipped | Ossipee Quarry Services |
| MB-30163 | WO-2427 | 2024-04-11 | D | 624-1042 | Shipped | Ossipee Quarry Services | 30163 | 2409 | Not affected | 624-1042 | Shipped | Ossipee Quarry Services |
| MB-30164 | WO-2427 | 2024-04-11 | D | 624-1043 | Shipped | Baie Bleue Sismique | 30164 | 2409 | Not affected | 624-1043 | Shipped | Baie Bleue Sismique |
| MB-30165 | WO-2427 | 2024-04-11 | D | 624-1044 | Shipped | Baie Bleue Sismique | 30165 | 2409 | Not affected | 624-1044 | Shipped | Baie Bleue Sismique |
| MB-30166 | WO-2427 | 2024-04-11 | D | 624-1045 | Shipped | Baie Bleue Sismique | 30166 | 2409 | Not affected | 624-1045 | Shipped | Baie Bleue Sismique |
| MB-30167 | WO-2427 | 2024-04-11 | D | 624-1046 | Shipped | Baie Bleue Sismique | 30167 | 2409 | Not affected | 624-1046 | Shipped | Baie Bleue Sismique |
| MB-30168 | WO-2427 | 2024-04-12 | D | 624-1047 | Shipped | Baie Bleue Sismique | 30168 | 2409 | Not affected | 624-1047 | Shipped | Baie Bleue Sismique |
| MB-30169 | WO-2427 | 2024-04-12 | D | 624-1048 | Shipped | Baie Bleue Sismique | 30169 | 2409 | Not affected | 624-1048 | Shipped | Baie Bleue Sismique |
| MB-30170 | WO-2427 | 2024-04-12 | D | 624-1049 | Shipped | Baie Bleue Sismique | 30170 | 2409 | Not affected | 624-1049 | Shipped | Baie Bleue Sismique |
| MB-30171 | WO-2427 | 2024-04-12 | D | 624-1050 | Shipped | Tri-Notch Geothermal | 30171 | 2409 | Not affected | 624-1050 | Shipped | Tri-Notch Geothermal |
| MB-30172 | WO-2427 | 2024-04-12 | D | 624-1051 | Shipped | Tri-Notch Geothermal | 30172 | 2409 | Not affected | 624-1051 | Shipped | Tri-Notch Geothermal |
| MB-30173 | WO-2427 | 2024-04-12 | D | 624-1052 | Shipped | Tri-Notch Geothermal | 30173 | 2409 | Not affected | 624-1052 | Shipped | Tri-Notch Geothermal |
| MB-30174 | WO-2427 | 2024-04-12 | D | 624-1053 | Stock |   | 30174 | 2409 | Not affected | 624-1053 | Stock |   |
| MB-30175 | WO-2427 | 2024-04-12 | D | 624-1054 | Shipped | Tri-Notch Geothermal | 30175 | 2409 | Not affected | 624-1054 | Shipped | Tri-Notch Geothermal |
| MB-30176 | WO-2427 | 2024-04-12 | D | 624-1055 | Shipped | Tri-Notch Geothermal | 30176 | 2409 | Not affected | 624-1055 | Shipped | Tri-Notch Geothermal |

… (363 more rows in the original file)

**Sheet: RMA**

| RMA board history |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from the build record file. Six Contoocook units carry a different board from the one they were built with; 624-1297 was exchanged twice. |   |   |   |   |   |   |   |
| RMA | Closed | Unit serial | Customer | Reported fault | Board removed / examined | Board fitted | Work done |
| RMA-411 | 2025-01-20 | 624-1316 | Saranac Rail Geotech | Ethernet PHY failed | MB-30461 | (same board returned) | Repaired, same board |
| RMA-414 | 2025-02-18 | 624-1232 | Ossipee Quarry Services | Ch 2 gain error | MB-30371 | MB-30325 | Main board exchanged |
| RMA-417 | 2025-03-19 | 624-1140 | Penobscot Basin Survey | Water ingress | MB-30270 | (same board returned) | Reprogrammed |
| RMA-420 | 2025-04-17 | 624-1226 | Saranac Rail Geotech | Will not start, cold site | MB-30362 | MB-30282 | Main board exchanged |
| RMA-423 | 2025-05-16 | 624-1365 | Distributor - Pacific | No GNSS lock | MB-30515 | MB-30344 | Main board exchanged |
| RMA-426 | 2025-06-14 | 624-1312 | Tri-Notch Geothermal | USB port damaged | MB-30457 | (same board returned) | Reprogrammed |
| RMA-429 | 2025-06-18 | 624-1058 | Distributor - Pacific | Lightning damage on inputs | MB-30182 | MB-30220 | Main board exchanged |
| RMA-432 | 2025-07-13 | 624-1211 | Baie Bleue Sismique | Lightning damage on inputs | MB-30347 | (same board returned) | Repaired, same board |
| RMA-435 | 2025-07-30 | 624-1297 | Contoocook Monitoring Systems | GNSS receiver no lock | MB-30441 | MB-30239 | Main board exchanged |
| RMA-438 | 2025-08-11 | 624-1019 | Harmon Tunnel JV | Firmware corrupted | MB-30138 | MB-30301 | Main board exchanged |
| RMA-441 | 2025-08-21 | 624-1068 | Contoocook Monitoring Systems | Ch 4 dead on arrival | MB-30192 | MB-30139 | Main board exchanged |
| RMA-444 | 2025-09-09 | 624-1121 | Contoocook Monitoring Systems | Connector J3 damaged at install | MB-30250 | MB-30158 | Main board exchanged |
| RMA-447 | 2025-09-09 | 624-1141 | Penobscot Basin Survey | Battery reversed | MB-30271 | MB-30363 | Main board exchanged |
| RMA-450 | 2025-09-16 | 624-1186 | Contoocook Monitoring Systems | Water ingress, board corroded | MB-30320 | MB-30201 | Main board exchanged |
| RMA-453 | 2025-09-25 | 624-1067 | Contoocook Monitoring Systems | Ch 6 intermittent | MB-30191 | (same board returned) | J6 reseated and retained, no board change |
| RMA-456 | 2025-10-07 | 624-1181 | Contoocook Monitoring Systems | SD socket failed | MB-30315 | MB-30263 | Main board exchanged |
| RMA-459 | 2025-10-08 | 624-1030 | Distributor - Pacific | Ethernet PHY failed | MB-30150 | (same board returned) | Repaired, same board |
| RMA-462 | 2025-10-14 | 624-1242 | Contoocook Monitoring Systems | Ch 1-3 noisy | MB-30381 | MB-30182 | Main board exchanged for refurbished unit. Refurb record: input protection replaced, C117/C118 replaced from R-5560, retested. |
| RMA-465 | 2025-10-22 | 624-1297 | Contoocook Monitoring Systems | Returned again, intermittent Ethernet | MB-30239 | MB-30177 | Main board exchanged |
| RMA-468 | 2025-11-06 | 624-1309 | Tri-Notch Geothermal | Ch 2 gain error | MB-30454 | (same board returned) | No fault found |
| RMA-471 | 2025-12-05 | 624-1162 | Distributor - Pacific | Water ingress | MB-30293 | MB-30387 | Main board exchanged |
| RMA-474 | 2026-01-03 | 624-1363 | Distributor - EU | Will not start, cold site | MB-30513 | MB-30449 | Main board exchanged |
| RMA-477 | 2026-02-01 | 624-1324 | Penobscot Basin Survey | No GNSS lock | MB-30470 | (same board returned) | No fault found |
| RMA-480 | 2026-03-02 | 624-1156 | Distributor - EU | USB port damaged | MB-30287 | (same board returned) | Reprogrammed |

**Sheet: Time tag**

| Time-tag error, EN-0412 step tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Error = record crossing minus source edge. Positive = the tag is late. 3 units x 3 runs per condition. Fixture uncertainty 0.02 ms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Unit | Firmware | sps | Dither | Source edge, UTC | Record crossing, UTC | Error, ms | Firmware | sps | Dither | Runs | Mean, ms | Min, ms | Max, ms |
| 1 | 2026-04-27 | 624-1284 | 3.8.2 | 100 | Off | 13:05:53.000000 | 13:05:53.000026 | 0.026 | 3.8.2 | 100 | Off | 9 | -0.006 | -0.021 | 0.026 |
| 2 | 2026-04-27 | 624-1284 | 3.8.2 | 100 | Off | 13:15:59.000000 | 13:15:58.999988 | -0.012 | 3.8.2 | 200 | Off | 9 | 0.0029 | -0.01 | 0.019 |
| 3 | 2026-04-27 | 624-1284 | 3.8.2 | 100 | Off | 13:17:49.000000 | 13:17:48.999992 | -0.008 | 3.8.2 | 500 | Off | 9 | 0.0066 | -0.009 | 0.015 |
| 4 | 2026-04-27 | 624-1373 | 3.8.2 | 100 | Off | 13:20:21.000000 | 13:20:20.999993 | -0.007 | 4.0.1 | 100 | Off | 9 | 24.9986 | 24.988 | 25.016 |
| 5 | 2026-04-27 | 624-1373 | 3.8.2 | 100 | Off | 13:25:33.000000 | 13:25:32.999990 | -0.01 | 4.0.1 | 100 | On | 9 | 65.0013 | 64.973 | 65.028 |
| 6 | 2026-04-27 | 624-1373 | 3.8.2 | 100 | Off | 13:27:20.000000 | 13:27:19.999979 | -0.021 | 4.0.1 | 200 | Off | 9 | 12.4972 | 12.478 | 12.507 |
| 7 | 2026-04-27 | 624-1169 | 3.8.2 | 100 | Off | 13:31:07.000000 | 13:31:06.999995 | -0.005 | 4.0.1 | 200 | On | 9 | 32.5079 | 32.497 | 32.517 |
| 8 | 2026-04-27 | 624-1169 | 3.8.2 | 100 | Off | 13:34:15.000000 | 13:34:14.999996 | -0.004 | 4.0.1 | 500 | Off | 9 | 4.9941 | 4.97 | 5.024 |
| 9 | 2026-04-27 | 624-1169 | 3.8.2 | 100 | Off | 13:40:35.000000 | 13:40:34.999987 | -0.013 | 4.0.1 | 500 | On | 9 | 13.0018 | 12.988 | 13.018 |
| 10 | 2026-04-27 | 624-1284 | 3.8.2 | 200 | Off | 13:42:57.000000 | 13:42:57.000005 | 0.005 | 4.0.3 | 100 | Off | 9 | 0.0039 | -0.008 | 0.021 |
| 11 | 2026-04-27 | 624-1284 | 3.8.2 | 200 | Off | 13:49:26.000000 | 13:49:26.000002 | 0.002 | 4.0.3 | 100 | On | 9 | 39.9916 | 39.975 | 40.01 |
| 12 | 2026-04-27 | 624-1284 | 3.8.2 | 200 | Off | 13:58:02.000000 | 13:58:02.000019 | 0.019 | 4.0.3 | 200 | Off | 9 | -0.0058 | -0.027 | 0.005 |
| 13 | 2026-04-27 | 624-1373 | 3.8.2 | 200 | Off | 14:05:26.000000 | 14:05:25.999994 | -0.006 | 4.0.3 | 200 | On | 9 | 19.9948 | 19.978 | 20.013 |
| 14 | 2026-04-27 | 624-1373 | 3.8.2 | 200 | Off | 14:14:33.000000 | 14:14:33.000010 | 0.01 | 4.0.3 | 500 | Off | 9 | 0.0056 | -0.011 | 0.021 |
| 15 | 2026-04-27 | 624-1373 | 3.8.2 | 200 | Off | 14:19:01.000000 | 14:19:01.000004 | 0.004 | 4.0.3 | 500 | On | 9 | 7.9998 | 7.985 | 8.014 |
| 16 | 2026-04-27 | 624-1169 | 3.8.2 | 200 | Off | 14:20:37.000000 | 14:20:36.999990 | -0.01 |   |   |   |   |   |   |   |
| 17 | 2026-04-27 | 624-1169 | 3.8.2 | 200 | Off | 14:31:49.000000 | 14:31:48.999994 | -0.006 | Largest scatter about the mean, ms |   |   |   | 0.032 |   |   |
| 18 | 2026-04-27 | 624-1169 | 3.8.2 | 200 | Off | 14:37:30.000000 | 14:37:30.000008 | 0.008 |   |   |   |   |   |   |   |
| 19 | 2026-04-27 | 624-1284 | 3.8.2 | 500 | Off | 14:44:48.000000 | 14:44:48.000013 | 0.013 | Phase lag that 20 ms produces, against what the customer record shows |   |   |   |   |   |   |
| 20 | 2026-04-27 | 624-1284 | 3.8.2 | 500 | Off | 14:55:24.000000 | 14:55:24.000007 | 0.007 | Hz | Lag, deg | Cycles |   |   |   |   |
| 21 | 2026-04-27 | 624-1284 | 3.8.2 | 500 | Off | 15:00:16.000000 | 15:00:16.000008 | 0.008 | 3.1 | 22.32 | 0.062 |   |   |   |   |
| 22 | 2026-04-27 | 624-1373 | 3.8.2 | 500 | Off | 15:07:04.000000 | 15:07:04.000015 | 0.015 | 5.4 | 38.88 | 0.108 |   |   |   |   |
| 23 | 2026-04-27 | 624-1373 | 3.8.2 | 500 | Off | 15:16:53.000000 | 15:16:52.999991 | -0.009 | 12 | 86.4 | 0.24 |   |   |   |   |
| 24 | 2026-04-27 | 624-1373 | 3.8.2 | 500 | Off | 15:19:46.000000 | 15:19:46.000013 | 0.013 |   |   |   |   |   |   |   |
| 25 | 2026-04-27 | 624-1169 | 3.8.2 | 500 | Off | 15:30:55.000000 | 15:30:55.000012 | 0.012 | Customer added, ms |   |   |   | 12.5 |   |   |
| 26 | 2026-04-27 | 624-1169 | 3.8.2 | 500 | Off | 15:33:30.000000 | 15:33:29.999999 | -0.001 | 4.0.1 / 200 sps / dither off: to subtract after the +12.5 |   |   |   | 25 |   |   |
| 27 | 2026-04-27 | 624-1169 | 3.8.2 | 500 | Off | 15:43:56.000000 | 15:43:56.000001 | 0.001 | 4.0.1 / 500 sps / dither off |   |   |   | 17.5 |   |   |
| 28 | 2026-04-28 | 624-1284 | 4.0.1 | 100 | Off | 09:54:30.000000 | 09:54:30.024996 | 24.996 | 4.0.1 / 200 sps / dither on |   |   |   | 45 |   |   |
| 29 | 2026-04-28 | 624-1284 | 4.0.1 | 100 | Off | 10:01:12.000000 | 10:01:12.024999 | 24.999 |   |   |   |   |   |   |   |
| 30 | 2026-04-28 | 624-1284 | 4.0.1 | 100 | Off | 10:11:47.000000 | 10:11:47.024998 | 24.998 |   |   |   |   |   |   |   |
| 31 | 2026-04-28 | 624-1373 | 4.0.1 | 100 | Off | 10:19:48.000000 | 10:19:48.025010 | 25.01 |   |   |   |   |   |   |   |
| 32 | 2026-04-28 | 624-1373 | 4.0.1 | 100 | Off | 10:24:55.000000 | 10:24:55.024993 | 24.993 |   |   |   |   |   |   |   |
| 33 | 2026-04-28 | 624-1373 | 4.0.1 | 100 | Off | 10:32:01.000000 | 10:32:01.024993 | 24.993 |   |   |   |   |   |   |   |
| 34 | 2026-04-28 | 624-1169 | 4.0.1 | 100 | Off | 10:34:40.000000 | 10:34:40.024988 | 24.988 |   |   |   |   |   |   |   |
| 35 | 2026-04-28 | 624-1169 | 4.0.1 | 100 | Off | 10:36:54.000000 | 10:36:54.025016 | 25.016 |   |   |   |   |   |   |   |
| 36 | 2026-04-28 | 624-1169 | 4.0.1 | 100 | Off | 10:46:38.000000 | 10:46:38.024994 | 24.994 |   |   |   |   |   |   |   |
| 37 | 2026-04-28 | 624-1284 | 4.0.1 | 100 | On | 10:52:21.000000 | 10:52:21.064973 | 64.973 |   |   |   |   |   |   |   |
| 38 | 2026-04-28 | 624-1284 | 4.0.1 | 100 | On | 10:58:55.000000 | 10:58:55.065004 | 65.004 |   |   |   |   |   |   |   |
| 39 | 2026-04-28 | 624-1284 | 4.0.1 | 100 | On | 11:04:24.000000 | 11:04:24.065009 | 65.009 |   |   |   |   |   |   |   |
| 40 | 2026-04-28 | 624-1373 | 4.0.1 | 100 | On | 11:15:01.000000 | 11:15:01.064996 | 64.996 |   |   |   |   |   |   |   |
| 41 | 2026-04-28 | 624-1373 | 4.0.1 | 100 | On | 11:18:01.000000 | 11:18:01.065013 | 65.013 |   |   |   |   |   |   |   |
| 42 | 2026-04-28 | 624-1373 | 4.0.1 | 100 | On | 11:25:42.000000 | 11:25:42.065028 | 65.028 |   |   |   |   |   |   |   |
| 43 | 2026-04-28 | 624-1169 | 4.0.1 | 100 | On | 11:32:47.000000 | 11:32:47.064997 | 64.997 |   |   |   |   |   |   |   |
| 44 | 2026-04-28 | 624-1169 | 4.0.1 | 100 | On | 11:37:37.000000 | 11:37:37.064978 | 64.978 |   |   |   |   |   |   |   |
| 45 | 2026-04-28 | 624-1169 | 4.0.1 | 100 | On | 11:41:01.000000 | 11:41:01.065014 | 65.014 |   |   |   |   |   |   |   |
| 46 | 2026-04-28 | 624-1284 | 4.0.1 | 200 | Off | 11:49:59.000000 | 11:49:59.012507 | 12.507 |   |   |   |   |   |   |   |
| 47 | 2026-04-28 | 624-1284 | 4.0.1 | 200 | Off | 11:53:30.000000 | 11:53:30.012499 | 12.499 |   |   |   |   |   |   |   |
| 48 | 2026-04-28 | 624-1284 | 4.0.1 | 200 | Off | 11:59:27.000000 | 11:59:27.012499 | 12.499 |   |   |   |   |   |   |   |
| 49 | 2026-04-28 | 624-1373 | 4.0.1 | 200 | Off | 12:03:00.000000 | 12:03:00.012496 | 12.496 |   |   |   |   |   |   |   |
| 50 | 2026-04-28 | 624-1373 | 4.0.1 | 200 | Off | 12:12:06.000000 | 12:12:06.012478 | 12.478 |   |   |   |   |   |   |   |
| 51 | 2026-04-28 | 624-1373 | 4.0.1 | 200 | Off | 12:14:46.000000 | 12:14:46.012503 | 12.503 |   |   |   |   |   |   |   |
| 52 | 2026-04-28 | 624-1169 | 4.0.1 | 200 | Off | 12:19:34.000000 | 12:19:34.012501 | 12.501 |   |   |   |   |   |   |   |
| 53 | 2026-04-28 | 624-1169 | 4.0.1 | 200 | Off | 12:22:31.000000 | 12:22:31.012486 | 12.486 |   |   |   |   |   |   |   |
| 54 | 2026-04-28 | 624-1169 | 4.0.1 | 200 | Off | 12:30:06.000000 | 12:30:06.012506 | 12.506 |   |   |   |   |   |   |   |
| 55 | 2026-04-28 | 624-1284 | 4.0.1 | 200 | On | 12:39:13.000000 | 12:39:13.032508 | 32.508 |   |   |   |   |   |   |   |
| 56 | 2026-04-28 | 624-1284 | 4.0.1 | 200 | On | 12:43:10.000000 | 12:43:10.032507 | 32.507 |   |   |   |   |   |   |   |
| 57 | 2026-04-28 | 624-1284 | 4.0.1 | 200 | On | 12:49:50.000000 | 12:49:50.032508 | 32.508 |   |   |   |   |   |   |   |

… (78 more rows and more columns in the original file)

**Sheet: Cold start**

| Cold-start tests, EN-0412 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One attempt per cell. Affected = lot 2417 read off the part. Counts are COUNTIFS on the raw rows at left. |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Main board | C117 DC | Soak, C | Supply, V | Result | Group | Soak, C | Supply, V | Tested | Started | Failed | Failed, % |
| 624-1089 | MB-30214 | 2417 | -20 | 11 | START | Affected | -20 | 11 | 14 | 14 | 0 | 0 |
| 624-1089 | MB-30214 | 2417 | -20 | 12 | START | Affected | -20 | 12 | 14 | 14 | 0 | 0 |
| 624-1089 | MB-30214 | 2417 | -20 | 13.5 | START | Affected | -20 | 13.5 | 14 | 14 | 0 | 0 |
| 624-1089 | MB-30214 | 2417 | -30 | 11 | NO START | Affected | -30 | 11 | 14 | 9 | 5 | 0.3571 |
| 624-1089 | MB-30214 | 2417 | -30 | 12 | START | Affected | -30 | 12 | 14 | 13 | 1 | 0.0714 |
| 624-1089 | MB-30214 | 2417 | -30 | 13.5 | START | Affected | -30 | 13.5 | 14 | 14 | 0 | 0 |
| 624-1089 | MB-30214 | 2417 | -35 | 11 | NO START | Affected | -35 | 11 | 14 | 3 | 11 | 0.7857 |
| 624-1089 | MB-30214 | 2417 | -35 | 12 | NO START | Affected | -35 | 12 | 14 | 8 | 6 | 0.4286 |
| 624-1089 | MB-30214 | 2417 | -35 | 13.5 | START | Affected | -35 | 13.5 | 14 | 14 | 0 | 0 |
| 624-1089 | MB-30214 | 2417 | -40 | 11 | NO START | Affected | -40 | 11 | 14 | 1 | 13 | 0.9286 |
| 624-1089 | MB-30214 | 2417 | -40 | 12 | NO START | Affected | -40 | 12 | 14 | 4 | 10 | 0.7143 |
| 624-1089 | MB-30214 | 2417 | -40 | 13.5 | START | Affected | -40 | 13.5 | 14 | 11 | 3 | 0.2143 |
| 624-1102 | MB-30228 | 2417 | -20 | 11 | START | Not affected | -20 | 11 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -20 | 12 | START | Not affected | -20 | 12 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -20 | 13.5 | START | Not affected | -20 | 13.5 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -30 | 11 | NO START | Not affected | -30 | 11 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -30 | 12 | START | Not affected | -30 | 12 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -30 | 13.5 | START | Not affected | -30 | 13.5 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -35 | 11 | NO START | Not affected | -35 | 11 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -35 | 12 | NO START | Not affected | -35 | 12 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -35 | 13.5 | START | Not affected | -35 | 13.5 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -40 | 11 | NO START | Not affected | -40 | 11 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -40 | 12 | NO START | Not affected | -40 | 12 | 22 | 22 | 0 | 0 |
| 624-1102 | MB-30228 | 2417 | -40 | 13.5 | START | Not affected | -40 | 13.5 | 22 | 22 | 0 | 0 |
| 624-1105 | MB-30231 | 2417 | -20 | 11 | START |   |   |   |   |   |   |   |
| 624-1105 | MB-30231 | 2417 | -20 | 12 | START | Failures in the not-affected group, all conditions |   |   |   |   | 0 |   |
| 624-1105 | MB-30231 | 2417 | -20 | 13.5 | START | 95 % upper bound on failure rate, 0 of 14 at -35 C, 13.5 V |   |   |   |   | 0.1926 |   |
| 624-1105 | MB-30231 | 2417 | -30 | 11 | START |   |   |   |   |   |   |   |
| 624-1105 | MB-30231 | 2417 | -30 | 12 | START | Battery drain of a unit stuck in failed start (TN-188) |   |   |   |   |   |   |
| 624-1105 | MB-30231 | 2417 | -30 | 13.5 | START | Average current, A |   |   |   |   | 0.4 |   |
| 624-1105 | MB-30231 | 2417 | -35 | 11 | NO START | Drain per day, Ah |   |   |   |   | 9.6 |   |
| 624-1105 | MB-30231 | 2417 | -35 | 12 | START | Normal load, W (data sheet, typical) |   |   |   |   | 2.4 |   |
| 624-1105 | MB-30231 | 2417 | -35 | 13.5 | START | Normal load at 12 V, A |   |   |   |   | 0.2 |   |
| 624-1105 | MB-30231 | 2417 | -40 | 11 | NO START |   |   |   |   |   |   |   |
| 624-1105 | MB-30231 | 2417 | -40 | 12 | START | Reconnect setpoint |   |   |   |   |   |   |
| 624-1105 | MB-30231 | 2417 | -40 | 13.5 | START | Lowest supply at which every affected unit started at -35 C, V |   |   |   |   | 13.5 |   |
| 624-1110 | MB-30236 | 2417 | -20 | 11 | START | Setpoint called, V (top of the customer range, IRS section 3) |   |   |   |   | 14 |   |
| 624-1110 | MB-30236 | 2417 | -20 | 12 | START | Allowance for wiring and battery sag, V |   |   |   |   | 0.5 |   |
| 624-1110 | MB-30236 | 2417 | -20 | 13.5 | START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -30 | 11 | START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -30 | 12 | START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -30 | 13.5 | START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -35 | 11 | NO START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -35 | 12 | NO START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -35 | 13.5 | START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -40 | 11 | NO START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -40 | 12 | NO START |   |   |   |   |   |   |   |
| 624-1110 | MB-30236 | 2417 | -40 | 13.5 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -20 | 11 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -20 | 12 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -20 | 13.5 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -30 | 11 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -30 | 12 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -30 | 13.5 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -35 | 11 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -35 | 12 | START |   |   |   |   |   |   |   |
| 624-1111 | MB-30237 | 2417 | -35 | 13.5 | START |   |   |   |   |   |   |   |

… (375 more rows in the original file)

**Sheet: Noise**

| Noise and dynamic range, EN-0412 restated to the customer definition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AP data sheet: full-scale PEAK over rms noise. IRS-0091 2.1: rms of a full-scale SINE over rms noise, 3.01 dB lower. Lines are removed before integration. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Gain | Dither | Noise, uV rms | DR, AP def, dB (EN-0412) | DR, IRS 2.1, dB | Gain | Dither | Units | Noise max, uV | Noise min, uV | DR min (IRS), dB | DR max (IRS), dB | Limit noise, uV | Limit DR, dB | Meets 2.2 |
| 624-1284 | 1 | Off | 4.242 | 133.5 | 130.459 | 1 | Off | 12 | 4.42 | 4.125 | 130.102 | 130.702 | 5 | 129 | Yes |
| 624-1373 | 1 | Off | 4.327 | 133.3 | 130.287 | 1 | On | 12 | 5.882 | 5.456 | 127.62 | 128.273 | 5 | 129 | NO |
| 624-1169 | 1 | Off | 4.42 | 133.1 | 130.102 | 1 | On (v2) | 3 | 4.772 | 4.644 | 129.436 | 129.673 | 5 | 129 | Yes |
| 624-1264 | 1 | Off | 4.332 | 133.3 | 130.276 | 8 | Off | 12 | 0.598 | 0.557 | 129.415 | 130.031 | 0.5 | 127 | NO |
| 624-1146 | 1 | Off | 4.335 | 133.3 | 130.27 | 8 | On | 12 | 0.771 | 0.719 | 127.207 | 127.814 | 0.5 | 127 | NO |
| 624-1205 | 1 | Off | 4.261 | 133.4 | 130.42 | 16 | Off | 12 | 0.357 | 0.332 | 127.874 | 128.505 | 0.5 | 127 | Yes |
| 624-1271 | 1 | Off | 4.125 | 133.7 | 130.702 | 16 | On | 12 | 0.432 | 0.403 | 126.218 | 126.822 | 0.5 | 127 | Yes |
| 624-1152 | 1 | Off | 4.415 | 133.1 | 130.112 | 16 | On (v2) | 3 | 0.372 | 0.362 | 127.517 | 127.754 | 0.5 | 127 | Yes |
| 624-1380 | 1 | Off | 4.364 | 133.2 | 130.213 | 32 | Off | 12 | 0.265 | 0.247 | 124.442 | 125.053 | 0.5 | 127 | Yes |
| 624-1112 | 1 | Off | 4.357 | 133.2 | 130.226 | 32 | On | 12 | 0.291 | 0.269 | 123.629 | 124.312 | 0.5 | 127 | Yes |
| 624-1317 | 1 | Off | 4.36 | 133.2 | 130.221 |   |   |   |   |   |   |   |   |   |   |
| 624-1212 | 1 | Off | 4.2 | 133.6 | 130.545 | Definition difference, dB |   |   | 3.0103 |   |   |   |   |   |   |
| 624-1284 | 1 | On | 5.59 | 131.1 | 128.062 | Gallery shortfall in 2.1 with dither on, dB |   |   | 0.7818 |   |   |   |   |   |   |
| 624-1373 | 1 | On | 5.828 | 130.7 | 127.7 | Gallery, dither off, if the line is counted as noise, dB |   |   | 125.674 |   |   |   |   |   |   |
| 624-1169 | 1 | On | 5.882 | 130.6 | 127.62 |   |   |   |   |   |   |   |   |   |   |
| 624-1264 | 1 | On | 5.721 | 130.9 | 127.861 |   |   |   |   |   |   |   |   |   |   |
| 624-1146 | 1 | On | 5.781 | 130.8 | 127.77 |   |   |   |   |   |   |   |   |   |   |
| 624-1205 | 1 | On | 5.652 | 131 | 127.966 |   |   |   |   |   |   |   |   |   |   |
| 624-1271 | 1 | On | 5.456 | 131.3 | 128.273 |   |   |   |   |   |   |   |   |   |   |
| 624-1152 | 1 | On | 5.861 | 130.7 | 127.651 |   |   |   |   |   |   |   |   |   |   |
| 624-1380 | 1 | On | 5.787 | 130.8 | 127.761 |   |   |   |   |   |   |   |   |   |   |
| 624-1112 | 1 | On | 5.802 | 130.7 | 127.739 |   |   |   |   |   |   |   |   |   |   |
| 624-1317 | 1 | On | 5.819 | 130.7 | 127.713 |   |   |   |   |   |   |   |   |   |   |
| 624-1212 | 1 | On | 5.546 | 131.1 | 128.131 |   |   |   |   |   |   |   |   |   |   |
| 624-1284 | 8 | Off | 0.566 | 132.9 | 129.892 |   |   |   |   |   |   |   |   |   |   |
| 624-1373 | 8 | Off | 0.589 | 132.6 | 129.546 |   |   |   |   |   |   |   |   |   |   |
| 624-1169 | 8 | Off | 0.598 | 132.4 | 129.415 |   |   |   |   |   |   |   |   |   |   |
| 624-1264 | 8 | Off | 0.583 | 132.6 | 129.635 |   |   |   |   |   |   |   |   |   |   |
| 624-1146 | 8 | Off | 0.585 | 132.6 | 129.605 |   |   |   |   |   |   |   |   |   |   |
| 624-1205 | 8 | Off | 0.572 | 132.8 | 129.801 |   |   |   |   |   |   |   |   |   |   |
| 624-1271 | 8 | Off | 0.557 | 133 | 130.031 |   |   |   |   |   |   |   |   |   |   |
| 624-1152 | 8 | Off | 0.595 | 132.5 | 129.458 |   |   |   |   |   |   |   |   |   |   |
| 624-1380 | 8 | Off | 0.585 | 132.6 | 129.605 |   |   |   |   |   |   |   |   |   |   |
| 624-1112 | 8 | Off | 0.593 | 132.5 | 129.487 |   |   |   |   |   |   |   |   |   |   |
| 624-1317 | 8 | Off | 0.582 | 132.7 | 129.65 |   |   |   |   |   |   |   |   |   |   |
| 624-1212 | 8 | Off | 0.564 | 132.9 | 129.923 |   |   |   |   |   |   |   |   |   |   |
| 624-1284 | 8 | On | 0.729 | 130.7 | 127.694 |   |   |   |   |   |   |   |   |   |   |
| 624-1373 | 8 | On | 0.759 | 130.4 | 127.344 |   |   |   |   |   |   |   |   |   |   |
| 624-1169 | 8 | On | 0.771 | 130.2 | 127.207 |   |   |   |   |   |   |   |   |   |   |
| 624-1264 | 8 | On | 0.755 | 130.4 | 127.39 |   |   |   |   |   |   |   |   |   |   |
| 624-1146 | 8 | On | 0.757 | 130.4 | 127.367 |   |   |   |   |   |   |   |   |   |   |
| 624-1205 | 8 | On | 0.743 | 130.5 | 127.529 |   |   |   |   |   |   |   |   |   |   |
| 624-1271 | 8 | On | 0.719 | 130.8 | 127.814 |   |   |   |   |   |   |   |   |   |   |
| 624-1152 | 8 | On | 0.762 | 130.3 | 127.309 |   |   |   |   |   |   |   |   |   |   |
| 624-1380 | 8 | On | 0.764 | 130.3 | 127.287 |   |   |   |   |   |   |   |   |   |   |
| 624-1112 | 8 | On | 0.757 | 130.4 | 127.367 |   |   |   |   |   |   |   |   |   |   |
| 624-1317 | 8 | On | 0.753 | 130.4 | 127.413 |   |   |   |   |   |   |   |   |   |   |
| 624-1212 | 8 | On | 0.733 | 130.7 | 127.646 |   |   |   |   |   |   |   |   |   |   |
| 624-1284 | 16 | Off | 0.343 | 131.2 | 128.222 |   |   |   |   |   |   |   |   |   |   |
| 624-1373 | 16 | Off | 0.351 | 131 | 128.022 |   |   |   |   |   |   |   |   |   |   |
| 624-1169 | 16 | Off | 0.357 | 130.9 | 127.874 |   |   |   |   |   |   |   |   |   |   |
| 624-1264 | 16 | Off | 0.351 | 131 | 128.022 |   |   |   |   |   |   |   |   |   |   |
| 624-1146 | 16 | Off | 0.351 | 131 | 128.022 |   |   |   |   |   |   |   |   |   |   |
| 624-1205 | 16 | Off | 0.342 | 131.3 | 128.247 |   |   |   |   |   |   |   |   |   |   |
| 624-1271 | 16 | Off | 0.332 | 131.5 | 128.505 |   |   |   |   |   |   |   |   |   |   |
| 624-1152 | 16 | Off | 0.354 | 131 | 127.948 |   |   |   |   |   |   |   |   |   |   |
| 624-1380 | 16 | Off | 0.351 | 131 | 128.022 |   |   |   |   |   |   |   |   |   |   |

… (45 more rows and more columns in the original file)

**Sheet: Line sweep**

| Recorder-made line against applied DC, EN-0412 (RESTRICTED: the slope yields the converter clock) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Two units, dither off unless stated. Frequency against offset must not go to the customer: with the published full scale it gives a Restricted figure. |   |   |   |   |   |   |   |   |   |
| Unit | Gain | Applied DC, mV | Dither | Largest line, Hz | Amplitude, uV rms | Result | Gain 1 | Gain 16 | IRS limits |
| 624-1146 | 1 | -15 | Off | n.d. | n.d. | Largest line, uV rms | 4.627 | 0.29 | 1.5 / 0.10 |
| 624-1146 | 1 | -10 | Off | n.d. | n.d. | Detection floor, uV rms (Read me, EN-0412) | 0.4 | 0.03 |   |
| 624-1146 | 1 | -8 | Off | n.d. | n.d. | Runs with dither on | 4 | 4 |   |
| 624-1146 | 1 | -7 | Off | n.d. | n.d. | of which showed a line | 0 | 0 |   |
| 624-1146 | 1 | -6 | Off | 72.66 | 3.333 | Largest offset with a line, either sign, mV | 6 | 0.4 |   |
| 624-1146 | 1 | -5 | Off | 59.87 | 3.515 | Largest offset swept, mV | 15 | 0.6 |   |
| 624-1146 | 1 | -4 | Off | 47.04 | 3.783 | Slope, 624-1146, Hz per mV (RESTRICTED) | 12.7967 | 204.85 |   |
| 624-1146 | 1 | -3 | Off | 34.29 | 4.037 | Line at gain 1 as acceleration at 5 V per g, micro-g rms | 0.9254 |   |   |
| 624-1146 | 1 | -2 | Off | 21.49 | 4.01 | FB-4 own noise, 0.5 to 80 Hz, micro-g rms (0.3 micro-g per root Hz) | 2.6749 |   |   |
| 624-1146 | 1 | -1 | Off | 8.74 | 4.478 |   |   |   |   |
| 624-1146 | 1 | -0.5 | Off | 2.27 | 4.59 | Crest trim target (question 7) |   |   |   |
| 624-1146 | 1 | 0 | Off | 4.12 | 4.509 | Sensor sensitivity, V per g (IRS 1) | 5 |   |   |
| 624-1146 | 1 | 0.5 | Off | 10.54 | 4.357 | Sensor zero drift, micro-g per C maximum (IRS 4.3) | 100 |   |   |
| 624-1146 | 1 | 1 | Off | 16.9 | 4.331 | Largest swing from trim to site limit: 25 C down to -35 C, C | 60 |   |   |
| 624-1146 | 1 | 2 | Off | 29.73 | 3.953 | Worst offset drift, mV | 30 |   |   |
| 624-1146 | 1 | 3 | Off | 42.51 | 4.058 | Trim tolerance given, mV | 10 |   |   |
| 624-1146 | 1 | 4 | Off | 55.31 | 3.362 | Largest offset that showed a line at gain 1 (bench), mV | 6 |   |   |
| 624-1146 | 1 | 5 | Off | 68.12 | 3.707 | Same, scaled to the 250 Hz Nyquist of the 500 sps stations, mV | 19.5363 |   |   |
| 624-1146 | 1 | 6 | Off | n.d. | n.d. | Smallest target that clears all of these, mV | 59.5363 |   |   |
| 624-1146 | 1 | 7 | Off | n.d. | n.d. | Target called, mV | 100 |   |   |
| 624-1146 | 1 | 8 | Off | n.d. | n.d. | Least offset left in worst case, mV | 60 |   |   |
| 624-1146 | 1 | 10 | Off | n.d. | n.d. | Target as acceleration, milli-g | 20 |   |   |
| 624-1146 | 1 | 15 | Off | n.d. | n.d. | Target as share of full scale, % | 0.5 |   |   |
| 624-1146 | 16 | -0.6 | Off | n.d. | n.d. |   |   |   |   |
| 624-1146 | 16 | -0.5 | Off | n.d. | n.d. | The sweep stopped at 15 mV. Freedom from lines at 70 mV and beyond is engineering judgment from the slope, not a measurement. |   |   |   |
| 624-1146 | 16 | -0.4 | Off | 75.49 | 0.216 |   |   |   |   |
| 624-1146 | 16 | -0.35 | Off | 65.25 | 0.207 |   |   |   |   |
| 624-1146 | 16 | -0.3 | Off | 55 | 0.231 |   |   |   |   |
| 624-1146 | 16 | -0.25 | Off | 44.74 | 0.234 |   |   |   |   |
| 624-1146 | 16 | -0.2 | Off | 34.5 | 0.252 |   |   |   |   |
| 624-1146 | 16 | -0.15 | Off | 24.28 | 0.262 |   |   |   |   |
| 624-1146 | 16 | -0.1 | Off | 14.02 | 0.273 |   |   |   |   |
| 624-1146 | 16 | -0.05 | Off | 3.83 | 0.287 |   |   |   |   |
| 624-1146 | 16 | 0 | Off | 6.4 | 0.288 |   |   |   |   |
| 624-1146 | 16 | 0.05 | Off | 16.65 | 0.257 |   |   |   |   |
| 624-1146 | 16 | 0.1 | Off | 26.91 | 0.257 |   |   |   |   |
| 624-1146 | 16 | 0.15 | Off | 37.14 | 0.26 |   |   |   |   |
| 624-1146 | 16 | 0.2 | Off | 47.39 | 0.225 |   |   |   |   |
| 624-1146 | 16 | 0.25 | Off | 57.63 | 0.227 |   |   |   |   |
| 624-1146 | 16 | 0.3 | Off | 67.88 | 0.206 |   |   |   |   |
| 624-1146 | 16 | 0.35 | Off | 78.1 | 0.2 |   |   |   |   |
| 624-1146 | 16 | 0.4 | Off | n.d. | n.d. |   |   |   |   |
| 624-1146 | 16 | 0.5 | Off | n.d. | n.d. |   |   |   |   |
| 624-1146 | 16 | 0.6 | Off | n.d. | n.d. |   |   |   |   |
| 624-1146 | 1 | 0 | On | n.d. | n.d. |   |   |   |   |
| 624-1146 | 1 | 2 | On | n.d. | n.d. |   |   |   |   |
| 624-1146 | 16 | 0 | On | n.d. | n.d. |   |   |   |   |
| 624-1146 | 16 | 0.1 | On | n.d. | n.d. |   |   |   |   |
| 624-1112 | 1 | -15 | Off | n.d. | n.d. |   |   |   |   |
| 624-1112 | 1 | -10 | Off | n.d. | n.d. |   |   |   |   |
| 624-1112 | 1 | -8 | Off | n.d. | n.d. |   |   |   |   |
| 624-1112 | 1 | -7 | Off | n.d. | n.d. |   |   |   |   |
| 624-1112 | 1 | -6 | Off | 79.91 | 3.444 |   |   |   |   |
| 624-1112 | 1 | -5 | Off | 67.12 | 3.387 |   |   |   |   |
| 624-1112 | 1 | -4 | Off | 54.25 | 3.673 |   |   |   |   |
| 624-1112 | 1 | -3 | Off | 41.5 | 3.347 |   |   |   |   |
| 624-1112 | 1 | -2 | Off | 28.68 | 3.969 |   |   |   |   |

… (39 more rows in the original file)

**Sheet: Gallery records**

| Fits to the customer gallery records, 21 and 22 April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts x 2.384 uV / gain. Line: peak of Hann-windowed DFT, least-squares amplitude. Modes: Whittle fit of one resonance plus floor after removing the fitted lines. Done in Python; results pasted, checks are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Record | Gain | Dither | Mean, uV RTI | 12 Hz line, Hz | 12 Hz, uV rms | Recorder line, Hz | Recorder line, uV rms | 5.4 mode, Hz | Damping, % | 3.1 mode, Hz | 12 Hz amplitude scatter over five 30 s blocks, % | Line at gain 16 predicted from gain 8 record, Hz | Difference, Hz |
| G-02 | A | 16 | Off | 20.4936 | 12 | 0.337 | 5.4697 | 0.3125 | 5.4058 | 2.1203 | 3.1116 | 1.4103 | 5.4705 | -0.0008 |
| G-02 | B | 8 | Off | 20.4994 | 12 | 0.3359 | 3.3725 | 0.551 | 5.4086 | 1.9935 | 3.116 | 1.7128 |   |   |
| G-03 | A | 16 | Off | 117.992 | 11.9999 | 0.4178 | 22.8843 | 0.2744 | 5.4098 | 2.2937 | 3.1099 | 0.7977 | 22.8822 | 0.0022 |
| G-03 | B | 8 | Off | 117.998 | 12 | 0.4235 | 10.803 | 0.5589 | 5.4097 | 2.1445 | 3.1161 | 1.3413 |   |   |
| G-05 | A | 16 | Off | -15.0103 | 12 | 0.508 | 0.3078 | 0.2718 | 5.4074 | 2.2238 | 3.1137 | 0.4298 | 0.3096 | -0.0018 |
| G-05 | B | 8 | Off | -14.9922 | 12 | 0.5065 | 1.8462 | 0.5514 | 5.4077 | 2.0961 | 3.115 | 1.1419 |   |   |
| G-07 | A | 16 | Off | 34.1967 | 12 | 0.4586 | 8.2895 | 0.2752 | 5.4102 | 2.4232 | 3.1171 | 1.2665 | 8.2901 | -0.0007 |
| G-07 | B | 8 | Off | 34.2121 | 12 | 0.46 | 4.7893 | 0.5537 | 5.4113 | 1.897 | 3.1156 | 1.576 |   |   |
| G-09 | A | 16 | On | 39.9936 | 12.0001 | 0.376 | none | none | 5.4069 | 2.5592 | 3.1153 | 1.8036 |   |   |
| G-09 | B | 8 | On | 40.0106 | 11.9999 | 0.378 | none | none | 5.4214 | 2.1953 | 3.1171 | 2.2791 |   |   |
| G-11 | A | 16 | Off | 83.2437 | 11.9999 | 0.2949 | 19.602 | 0.2781 | 5.4065 | 2.4293 | 3.1105 | 2.1105 | 19.6005 | 0.0015 |
| G-11 | B | 8 | Off | 83.248 | 12.0001 | 0.2923 | 11.0786 | 0.5647 | 5.4086 | 2.1507 | 3.1152 | 2.6672 |   |   |
| Columns N and O: the gain 8 to gain 16 shift follows from each channel's own mean and the bench slope, to within 0.02 Hz at all five stations. The lines are made in the recorder. This check uses Restricted data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean 5.4 Hz mode frequency, 12 fits |   |   |   |   |   |   | 5.4095 |   |   |   |   |   |   |   |
| Mean 3.1 Hz mode frequency, 12 fits |   |   |   |   |   |   | 3.1144 |   |   |   |   |   |   |   |
| Damping at G-02, gain 8 (line moved away), % |   |   |   |   |   |   | 1.9935 |   |   |   |   |   |   |   |
| Damping, other five, gain 8: lowest, % |   |   |   |   |   |   | 1.897 |   |   |   |   |   |   |   |
| Damping, other five, gain 8: highest, % |   |   |   |   |   |   | 2.1953 |   |   |   |   |   |   |   |
| Damping, all 12 fits: lowest, % |   |   |   |   |   |   | 1.897 |   |   |   |   |   |   |   |
| Damping, all 12 fits: highest, % |   |   |   |   |   |   | 2.5592 |   |   |   |   |   |   |   |
| G-02 line minus 5.4 mode, Hz |   |   |   |   |   |   | 0.0602 |   |   |   |   |   |   |   |
| Largest change in 12 Hz amplitude from gain 16 to gain 8, % |   |   |   |   |   |   | 1.3713 |   |   |   |   |   |   |   |
| Recorder line amplitude at gain 16, lowest (G-05, G-03, G-07, G-11), uV |   |   |   |   |   |   | 0.2718 |   |   |   |   |   |   |   |
| Same, highest |   |   |   |   |   |   | 0.2781 |   |   |   |   |   |   |   |
| Recorder line amplitude at gain 8, lowest, uV |   |   |   |   |   |   | 0.551 |   |   |   |   |   |   |   |
| Same, highest |   |   |   |   |   |   | 0.5647 |   |   |   |   |   |   |   |
| Shaft speed that gives 12.0 Hz once per turn, rpm |   |   |   |   |   |   | 720 |   |   |   |   |   |   |   |
| Lag of G-09 behind each neighbor (cross-spectrum; 12 Hz from fitted phase). Opposite mode sign removed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Record | Against | 3.1 Hz, deg | 3.1 Hz, ms | 5.4 Hz, deg | 5.4 Hz, ms | 12 Hz, deg | 12 Hz, ms |   |   |   |   |   |   |   |
| A | G-02 | -22.4526 | 20.0541 | -37.8954 | 19.4575 | -87.9813 | 20.366 |   |   |   |   |   |   |   |
| A | G-03 | -22.7126 | 20.2864 | -39.4588 | 20.2602 | -89.6836 | 20.7601 |   |   |   |   |   |   |   |
| A | G-05 | -22.8061 | 20.3699 | -39.4054 | 20.2328 | -87.7205 | 20.3057 |   |   |   |   |   |   |   |
| A | G-07 | -22.0559 | 19.6998 | -40.0797 | 20.579 | -87.2925 | 20.2066 |   |   |   |   |   |   |   |
| A | G-11 | -22.1028 | 19.7417 | -38.1367 | 19.5814 | -89.8382 | 20.7959 |   |   |   |   |   |   |   |
| B | G-02 | -22.6004 | 20.1861 | -37.6615 | 19.3374 | -83.673 | 19.3688 |   |   |   |   |   |   |   |
| B | G-03 | -22.0735 | 19.7155 | -38.1999 | 19.6138 | -83.1706 | 19.2525 |   |   |   |   |   |   |   |
| B | G-05 | -21.2528 | 18.9825 | -37.3895 | 19.1977 | -84.6497 | 19.5948 |   |   |   |   |   |   |   |
| B | G-07 | -22.1961 | 19.825 | -37.7803 | 19.3984 | -84.2764 | 19.5084 |   |   |   |   |   |   |   |
| B | G-11 | -21.0103 | 18.7659 | -37.9986 | 19.5105 | -82.2123 | 19.0306 |   |   |   |   |   |   |   |
| Mean |   | -22.1263 | 19.7627 | -38.4006 | 19.7169 | -86.0498 | 19.9189 |   |   |   |   |   |   |   |

… (6 more sheets in the original file: Holdover, Schedule, Costs, IRS compliance, Calls and gaps, DC-07 check)
