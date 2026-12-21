# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VR-26-014\_rev0\_WF-03\_Qualification\_Report.docx

[Open the file](output/VR-26-014_rev0_WF-03_Qualification_Report.docx) · Word document, 1.4 MB

**Qualification Report**

Walk-in Freezer WF-03, Finished Plasma Storage: IQ, OQ and PQ

| **Field**                    | **Entry**                                                                                                                                                            |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Equipment / system           | Walk-in freezer WF-03, finished plasma storage. Tri-Summit TS-0810-LT box with Arcadia ACU-300-LT condensing unit                                                    |
| Equipment ID                 | WF-03. Serial no. TS-26-0388 (box), ACU3-71940 (condensing unit)                                                                                                     |
| Location                     | Room 112, 2240 Innovation Court, Lexington, Kentucky                                                                                                                 |
| Protocol number and revision | VP-26-014 Rev. 1                                                                                                                                                     |
| Test dates                   | 8 to 26 June 2026. Logger checks 11 June and 29 to 30 June 2026                                                                                                      |
| Overall result               | **Pass.** All acceptance criteria were met. Two minor deviations, no test to repeat. Released plasma may be loaded only after the actions in section 8 are complete. |

**Table 1**. Logger check errors, °C (reading minus reference). Limit ±0.5 °C at each point. Bold: out of limit.

| **Role**         | **Name and title**                                 | **Signature** | **Date** |
|------------------|----------------------------------------------------|---------------|----------|
| Prepared by      | Selam Henderson, Biomedical Engineer               |               |          |
| Reviewed by      | Lawrence Dubois, Plasma Operations Manager         |               |          |
| Approved by      | Christine Hunter, Director of Technical Operations |               |          |
| Approved by (QA) | Judy Boudreaux, Quality Assurance Manager          |               |          |

**Table 2**. Results against the criteria in VP-26-014 section 7.

| **Rev.** | **Date**       | **Change**  |
|----------|----------------|-------------|
| 0        | On QA approval | First issue |

**Table 3**. OQ-1 results (FRM-038 Part B).

#### 1 Summary

WF-03 passed every acceptance criterion in VP-26-014 Rev. 1. It is suitable for finished frozen equine plasma at −35.0 to −18.0 °C, for up to 48 crates, once the actions in section 8 are complete. **It must not hold released plasma before then.**

- **Storage temperature.** Empty, every mapped location stayed between −27.9 and −18.9 °C. Loaded with 48 crates, the only readings above −18.0 °C followed a door left open for 22 min. The longest lasted 25 min, inside the 30 min allowed. The plasma simulators never rose above −21.8 °C in the loaded mapping.

- **Power loss.** The warmest simulator stayed at or below −18.0 °C for 6 h 25 min after the power was cut. The limit was 4 h.

- **The monitoring probe is in the wrong place.** It is on the rear wall, where the air is about 3 °C colder than at the warmest location, front right at 2.1 m. In the power-loss test an alarm from there would have sounded 4 h 20 min after the warmest location passed −18.0 °C. The protocol allows 30 min. The probe has to move, and its alarm has to be retested, before release.

- **The load limit is 48 crates, not 60.** The floor pallet position was empty in every test, so it is not qualified.

- **Deviations.** DEV-26-031 (door open 22 min) and DEV-26-033 (logger L11 out of limit after use) do not change any result. No test needs repeating, and both can be closed on approval of this report.

#### 2 System description

WF-03 is a walk-in freezer, 2.44 m wide x 3.05 m deep x 2.44 m high inside, with one ceiling evaporator at the rear wall blowing toward the door. The door is in the front wall toward the right side and has a strip curtain. The controller setpoint is −25.0 °C, with electric defrosts at 06:00, 14:00 and 22:00. PlantWatch channel 23 reads probe TE-WF03, installed on the rear wall at 1.5 m, with a high alarm at −18.0 °C after 15 min. Full details are in VP-26-014 section 4.

The storage range is −35.0 to −18.0 °C: the upper limit is from the Outline of Production and the lower from SPEC-117.

#### 3 Test equipment and calibration

Seventeen Meridian TL-20 loggers were used: L01 to L15 in the storage space, L16 beside TE-WF03 and L17 in Room 112. Three plasma simulators held probes in 950 mL bags. P1 was at L06, the warmest location in the empty mapping, P2 at L08, and P3 at L09, the coldest. Positions are on drawing WF03-LAY-02 Rev. A.

QC compared all 20 channels with reference thermometer TS-004 (certificate KM-25-1187, due 14 Feb 2027) before use on 11 June and after use on 29 to 30 June 2026. The limit is ±0.5 °C. All channels passed before use, with no error above 0.2 °C. After use, 19 passed, again with no error above 0.2 °C. **L11 failed at −0.6 and −0.7 °C**, so it was reading colder than true (DEV-26-033). L11 is therefore reported twice throughout: as recorded, and with +0.7 °C added to every reading, as VP-26-014 section 6.3 requires. No other channel is corrected.

[TABLE]

**Table 4**. OQ-2 statistics, °C. 289 readings per channel.

#### 4 Results against acceptance criteria

[TABLE]

**Table 5**. PQ-1 statistics, °C, all readings. 865 readings per channel.

VP-26-014 section 7.5 also asks for the time at which each channel first passes −18.0 °C after power loss. These times carry no limit and are in Table 8.

#### 5 Detailed results

##### 5.1 Installation qualification

T. Bergstrom completed FRM-038 Part A on 8 and 9 June 2026 and A. Black checked it on 9 June (record EQ-WF03-Q1). All 12 items conform, two of them after correction:

- **A3, door gasket.** A gap about 60 mm long at the lower latch corner. A. Black adjusted the hinge on 9 June. On recheck the gasket held the test paper all round.

- **A7, electrical supply.** The label on breaker 14, panel LP-2, was missing. It was fitted on 9 June.

##### 5.2 Operational qualification

**OQ-1, functions.** T. Bergstrom completed FRM-038 Part B from 10 to 12 June 2026. All eight items passed.

| **No.** | **Function**                         | **Limit**                                               | **Found**                                       |
|---------|--------------------------------------|---------------------------------------------------------|-------------------------------------------------|
| B1      | Pull-down, empty, to −25 °C          | Within 24 h                                             | 9 h 40 min, from 28.5 °C                        |
| B2      | Controller display against TS-004    | Within ±1.0 °C                                          | −0.4 °C                                         |
| B3      | PlantWatch channel 23 against TS-004 | Within ±1.0 °C                                          | −0.3 °C                                         |
| B4      | Defrost start and length             | Starts within 2 min, ends in 20 min or less             | Starts on time to 1 min late, 19 to 20 min long |
| B5      | High-temperature alarm               | Sounds 15 to 17 min after −18.0 °C, phone call received | 15 min 20 s, call received at 16 min            |
| B6      | Door-ajar alarm                      | 5 min ±30 s                                             | 5 min 4 s, local sounder only                   |
| B7      | Restart after power interruption     | Restarts unaided, settings kept                         | Restarted, settings kept                        |
| B8      | Probe-failure alarm                  | Within 5 min                                            | 2 min 10 s                                      |

**Table 6**. PQ-1 statistics without the DEV-26-031 event, °C. For information only.

B3 and B5 were done with TE-WF03 on the rear wall. They show that the channel and alarm work. They do not show that the alarm protects the warmest location, which is covered in section 7.2.

**OQ-2, empty mapping.** 15 June 08:00 to 16 June 08:00, 289 readings per channel at 5 min. The freezer had been closed at setpoint for more than 60 h. The record includes three defrosts and no door opening. L06 was the warmest location and L09 the coldest. The warmest reading, −18.9 °C at L06, came in the 14:00 defrost on 15 June.

(picture: Line plot of empty mapping temperatures over 24 hours with three defrosts; all locations between minus 35 and minus 18 degrees C)

**Figure 1**. OQ-2 empty mapping, as recorded.

| **Channel** | **Position**                     | **Min** | **Max** | **Mean** | **SD** |
|-------------|----------------------------------|---------|---------|----------|--------|
| L01         | Front left low                   | −25.6   | −22.9   | −24.8    | 0.43   |
| L02         | Front left mid                   | −25.0   | −21.7   | −24.2    | 0.48   |
| L03         | Front left high                  | −24.0   | −20.0   | −23.0    | 0.59   |
| L04         | Front right low                  | −25.0   | −22.3   | −24.1    | 0.43   |
| L05         | Front right mid                  | −24.1   | −20.5   | −23.2    | 0.53   |
| L06         | Front right high                 | −22.9   | −18.9   | −21.9    | 0.60   |
| L07         | Centre low                       | −26.3   | −23.6   | −25.5    | 0.43   |
| L08         | Centre mid                       | −26.5   | −23.2   | −25.7    | 0.52   |
| L09         | Centre high                      | −27.9   | −22.7   | −26.7    | 0.82   |
| L10         | Rear left low                    | −26.4   | −23.4   | −25.6    | 0.47   |
| L11         | Rear left mid                    | −26.0   | −22.6   | −25.2    | 0.50   |
| L11 corr.   | Rear left mid, corrected +0.7 °C | −25.3   | −21.9   | −24.5    | 0.50   |
| L12         | Rear left high                   | −26.1   | −20.8   | −25.0    | 0.79   |
| L13         | Rear right low                   | −26.6   | −23.7   | −25.8    | 0.45   |
| L14         | Rear right mid                   | −26.3   | −22.9   | −25.5    | 0.51   |
| L15         | Rear right high                  | −26.1   | −21.3   | −25.1    | 0.76   |
| L16         | Beside TE-WF03                   | −26.1   | −22.7   | −25.4    | 0.54   |
| L17         | Room 112                         | 24.8    | 32.8    | 28.6     | 2.48   |

**Table 7**. PQ-2 statistics, °C, whole recording. 121 readings per channel.

##### 5.3 Performance qualification

**PQ-1, loaded mapping.** 22 June 08:00 to 25 June 08:00, 865 readings per channel at 5 min. Forty-eight crates (576 bags) of rejected plasma, already frozen, had been in place for 92 h: 12 crates in each bay, the floor pallet position empty, top of load at 2.05 m. The record includes nine defrosts and 18 door openings. Seventeen openings lasted 1 to 3 min. The eighteenth lasted 22 min and is DEV-26-031.

L06 was again the warmest location and L09 the coldest. Apart from the 22 min opening, L06 never rose above −19.1 °C, reached in the 22:00 defrost on 23 June. The temperature record shows no sign of an opening that was not logged.

(picture: Line plot of loaded mapping over 72 hours with defrosts and door openings; only the 22 minute door opening on 23 June takes L06 above minus 18 degrees C)

**Figure 2**. PQ-1 loaded mapping, as recorded. Shaded bands are defrosts. The heavy mark is the 22 min opening.

| **Channel** | **Position**                     | **Min** | **Max** | **Mean** | **SD** | **Longest time above −18.0 °C (min)** |
|-------------|----------------------------------|---------|---------|----------|--------|---------------------------------------|
| L01         | Front left low                   | −25.3   | −21.1   | −24.4    | 0.48   | 0                                     |
| L02         | Front left mid                   | −24.9   | −20.0   | −23.9    | 0.56   | 0                                     |
| L03         | Front left high                  | −24.2   | −17.4   | −23.1    | 0.72   | 10                                    |
| L04         | Front right low                  | −24.8   | −19.8   | −23.8    | 0.52   | 0                                     |
| L05         | Front right mid                  | −24.1   | −16.7   | −23.2    | 0.70   | 15                                    |
| L06         | Front right high                 | −23.4   | −13.3   | −22.2    | 0.88   | 25                                    |
| L07         | Centre low                       | −25.9   | −22.6   | −25.1    | 0.46   | 0                                     |
| L08         | Centre mid                       | −26.3   | −22.4   | −25.3    | 0.57   | 0                                     |
| L09         | Centre high                      | −27.8   | −22.2   | −26.3    | 0.85   | 0                                     |
| L10         | Rear left low                    | −26.1   | −23.0   | −25.2    | 0.48   | 0                                     |
| L11         | Rear left mid                    | −25.8   | −22.3   | −24.9    | 0.54   | 0                                     |
| L11 corr.   | Rear left mid, corrected +0.7 °C | −25.1   | −21.6   | −24.2    | 0.54   | 0                                     |
| L12         | Rear left high                   | −25.9   | −20.7   | −24.7    | 0.81   | 0                                     |
| L13         | Rear right low                   | −26.3   | −23.3   | −25.5    | 0.47   | 0                                     |
| L14         | Rear right mid                   | −26.1   | −22.3   | −25.1    | 0.54   | 0                                     |
| L15         | Rear right high                  | −26.2   | −20.9   | −24.9    | 0.80   | 0                                     |
| L16         | Beside TE-WF03                   | −26.1   | −22.2   | −25.0    | 0.56   | 0                                     |
| L17         | Room 112                         | 24.5    | 33.9    | 29.1     | 2.47   | n/a                                   |
| P1          | In bag at L06                    | −22.5   | −21.8   | −22.2    | 0.13   | 0                                     |
| P2          | In bag at L08                    | −25.5   | −25.2   | −25.3    | 0.06   | 0                                     |
| P3          | In bag at L09                    | −26.5   | −26.1   | −26.3    | 0.07   | 0                                     |

**Table 8**. PQ-3 statistics, °C, whole recording, and times (h:min). 116 readings per channel.

| **Channel** | **Position**     | **Min** | **Max** | **Mean** | **SD** |
|-------------|------------------|---------|---------|----------|--------|
| L03         | Front left high  | −24.2   | −19.9   | −23.1    | 0.62   |
| L05         | Front right mid  | −24.1   | −20.7   | −23.2    | 0.56   |
| L06         | Front right high | −23.4   | −19.1   | −22.3    | 0.67   |
| L09         | Centre high      | −27.8   | −22.2   | −26.4    | 0.82   |
| L16         | Beside TE-WF03   | −26.1   | −22.2   | −25.0    | 0.55   |

**Table 9**. Deviations.

Excludes the nine readings from 10:15 to 10:55 on 23 June. The spread of location means stays at 4.1 °C. The acceptance results in section 4 use all readings.

**PQ-2, door open 10 min.** 25 June 09:30 to 11:30, 121 readings per channel at 1 min. The door was fully open from 10:00 to 10:10 with the strip curtain in place. Only L06 passed −18.0 °C. It was still at −18.4 °C after 5 min and passed the limit at 6 min. It was back at or below −18.0 °C 5 min after the door closed, and back in its normal range within 20 min.

(picture: Line plot of the 10 minute door opening test; L06 peaks at minus 15.5 degrees C and recovers in 5 minutes)

**Figure 3**. PQ-2 door open 10 min, as recorded.

| **Channel** | **Position**                     | **Min** | **Max** | **Mean** | **SD** |
|-------------|----------------------------------|---------|---------|----------|--------|
| L01         | Front left low                   | −25.2   | −22.3   | −24.3    | 0.65   |
| L02         | Front left mid                   | −24.6   | −21.2   | −23.7    | 0.80   |
| L03         | Front left high                  | −24.1   | −19.0   | −22.8    | 1.14   |
| L04         | Front right low                  | −24.5   | −20.6   | −23.6    | 0.80   |
| L05         | Front right mid                  | −24.2   | −18.3   | −22.8    | 1.27   |
| L06         | Front right high                 | −23.0   | −15.5   | −21.7    | 1.73   |
| L07         | Centre low                       | −25.9   | −23.5   | −25.0    | 0.55   |
| L08         | Centre mid                       | −26.1   | −23.3   | −25.2    | 0.65   |
| L09         | Centre high                      | −27.6   | −23.9   | −26.3    | 0.84   |
| L10         | Rear left low                    | −25.9   | −24.2   | −25.3    | 0.38   |
| L11         | Rear left mid                    | −25.6   | −23.7   | −24.9    | 0.49   |
| L11 corr.   | Rear left mid, corrected +0.7 °C | −24.9   | −23.0   | −24.2    | 0.49   |
| L12         | Rear left high                   | −25.7   | −23.3   | −24.8    | 0.58   |
| L13         | Rear right low                   | −26.3   | −24.4   | −25.5    | 0.43   |
| L14         | Rear right mid                   | −25.9   | −24.0   | −25.1    | 0.45   |
| L15         | Rear right high                  | −25.8   | −23.4   | −24.9    | 0.58   |
| L16         | Beside TE-WF03                   | −25.8   | −23.8   | −25.0    | 0.49   |
| L17         | Room 112                         | 27.5    | 30.2    | 28.8     | 0.65   |
| P1          | In bag at L06                    | −22.5   | −22.1   | −22.2    | 0.09   |
| P2          | In bag at L08                    | −25.4   | −25.2   | −25.3    | 0.04   |
| P3          | In bag at L09                    | −26.3   | −26.1   | −26.2    | 0.05   |

**Table 10**. L11 as recorded and corrected. The largest post-use error is −0.7 °C, so +0.7 °C is added to every reading.

L06 was above −18.0 °C for 9 min (10:06 to 10:15). No other location or simulator was above it at any time.

**PQ-3, power loss.** 26 June 07:30 to 17:05, 116 readings per channel at 5 min. With the same load and the door closed, breaker 14 was opened at 08:00. P1 was first warmer than −18.0 °C at 14:30, and power was restored at 14:35. Recovery was recorded for 2 h 30 min. The unit restarted unaided. It skipped the 14:00 defrost and did not make it up before recording stopped.

P1 kept warming after the power came back. It peaked at −17.7 °C and returned to −18.0 °C 1 h 40 min after restoration. The time allowed for Operations in section 7.4 takes this into account. In Table 8, L02, L07, L09 and L11 (as recorded) dipped back to the limit for one or two readings after first passing it, so the table gives the first crossing and the final return.

(picture: Line plot of the power loss test; L06 passes minus 18 degrees C after 50 minutes, L16 after 4 hours 55 minutes and simulator P1 after 6 hours 30 minutes)

**Figure 4**. PQ-3 power loss and recovery, as recorded. Triangles show when an alarm would sound from each probe position.

| **Channel** | **Position**                     | **Min** | **Max** | **Mean** | **SD** | **First warmer than −18.0 °C, after power loss** | **Back at or below, after power restored** |
|-------------|----------------------------------|---------|---------|----------|--------|--------------------------------------------------|--------------------------------------------|
| L01         | Front left low                   | −24.9   | −17.2   | −20.6    | 2.33   | 5:25                                             | 0:10                                       |
| L02         | Front left mid                   | −24.4   | −15.3   | −19.4    | 2.75   | 3:00                                             | 0:20                                       |
| L03         | Front left high                  | −23.7   | −13.0   | −17.8    | 3.22   | 1:20                                             | 0:30                                       |
| L04         | Front right low                  | −24.3   | −16.0   | −19.7    | 2.48   | 3:35                                             | 0:15                                       |
| L05         | Front right mid                  | −24.0   | −14.0   | −18.3    | 2.96   | 1:55                                             | 0:30                                       |
| L06         | Front right high                 | −23.1   | −11.5   | −16.5    | 3.49   | 0:50                                             | 0:50                                       |
| L07         | Centre low                       | −25.4   | −17.9   | −21.4    | 2.19   | 6:25                                             | 0:05                                       |
| L08         | Centre mid                       | −25.8   | −17.0   | −21.0    | 2.62   | 5:30                                             | 0:10                                       |
| L09         | Centre high                      | −27.2   | −16.1   | −20.9    | 3.26   | 4:20                                             | 0:10                                       |
| L10         | Rear left low                    | −26.0   | −18.1   | −21.5    | 2.30   | Not reached                                      | Not reached                                |
| L11         | Rear left mid                    | −25.4   | −16.5   | −20.5    | 2.69   | 4:30                                             | 0:10                                       |
| L11 corr.   | Rear left mid, corrected +0.7 °C | −24.7   | −15.8   | −19.8    | 2.69   | 3:40                                             | 0:15                                       |
| L12         | Rear left high                   | −25.3   | −14.8   | −19.3    | 3.28   | 2:45                                             | 0:20                                       |
| L13         | Rear right low                   | −25.9   | −18.3   | −21.7    | 2.24   | Not reached                                      | Not reached                                |
| L14         | Rear right mid                   | −25.6   | −16.8   | −20.7    | 2.66   | 4:55                                             | 0:10                                       |
| L15         | Rear right high                  | −25.7   | −14.9   | −19.5    | 3.28   | 2:45                                             | 0:20                                       |
| L16         | Beside TE-WF03                   | −25.6   | −16.8   | −20.7    | 2.64   | 4:55                                             | 0:10                                       |
| L17         | Room 112                         | 26.1    | 32.7    | 30.1     | 1.96   | n/a                                              | n/a                                        |
| P1          | In bag at L06                    | −22.4   | −17.7   | −19.8    | 1.68   | 6:30                                             | 1:40                                       |
| P2          | In bag at L08                    | −25.4   | −22.3   | −23.7    | 1.09   | Not reached                                      | Not reached                                |
| P3          | In bag at L09                    | −26.3   | −22.2   | −24.1    | 1.45   | Not reached                                      | Not reached                                |

**Table 11**. Operating conditions for WF-03.

#### 6 Deviations

[TABLE]

**Table 12**. Warmest and coldest locations, °C.

**DEV-26-031, door open 22 min.**

(picture: Detail of the 23 June door opening; L06 is above minus 18 degrees C for 25 minutes while simulator P1 stays near minus 22 degrees C)

**Figure 5**. DEV-26-031, 23 June 2026, 5 min readings as recorded.

- **Effect.** L06 passed −18.0 °C from 10:20 to 10:45 (25 min, peak −13.3 °C), L05 for 15 min (peak −16.7 °C) and L03 for 10 min (peak −17.4 °C). The cause is a recorded door opening, so the PQ-1a exception applies. With 5 min readings the true time at L06 lies between 20 and 30 min, so it is within the limit either way.

- **Product.** P1 sat in the same warm corner and went from −22.3 to −21.8 °C. The event was a harder test than PQ-2, and the simulators passed it.

- **Repeat test.** Not needed. The event is in the PQ-1 data and the criteria are met with it included. PQ-1b is 4.1 °C with or without it.

- **What it shows about monitoring.** Nobody at the dock heard the door-ajar sounder, and L16 on the rear wall only reached −23.1 °C, so the installed probe would not have alarmed either. Moving the probe (section 8) closes that gap. The floor marking and staff briefing were completed by 25 June.

- **Recommendation.** Close on approval of this report.

**DEV-26-033, logger L11 out of limit after use.**

| **Test** | **As recorded, °C** | **Corrected, °C** | **Result with corrected data**                                                                                                             |
|----------|---------------------|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| OQ-2     | −26.0 to −22.6      | −25.3 to −21.9    | OQ-2a met. OQ-2b unchanged at 4.7 °C (L11 mean −24.5 °C)                                                                                   |
| PQ-1     | −25.8 to −22.3      | −25.1 to −21.6    | PQ-1a met, never above −18.0 °C. PQ-1b unchanged at 4.1 °C (L11 mean −24.2 °C)                                                             |
| PQ-2     | −25.6 to −23.7      | −24.9 to −23.0    | PQ-2a met, never above −18.0 °C                                                                                                            |
| PQ-3     | −25.4 to −16.5      | −24.7 to −15.8    | PQ-3b met, back at or below −18.0 °C 15 min after power restored (10 min as recorded). First warmer at 3 h 40 min (4 h 30 min as recorded) |

**Table 13**. Alarm options tested against the mapping and power-loss data.

- **Effect.** The error made L11 look colder than it was, which is the unsafe direction, so the correction matters. With it applied, all four tests still pass and the warmest and coldest locations do not change.

- **Size of the error over time.** L11 stayed 0.2 to 0.3 °C warmer than L14, its counterpart at rear right, in all four tests. The data show no drift during testing, but they cannot show when the error began, so the correction is applied to all of it.

- **Repeat test.** Not needed. The other 14 locations were measured by loggers that passed both checks.

- **Recommendation.** Close on approval of this report.

#### 7 Operating conditions

Lawrence Dubois runs WF-03 to the limits in Table 11. Sections 7.1 to 7.5 give the data behind them.

| **Item**                         | **Setting or limit**                                                                                                                                             |
|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Storage range                    | −35.0 to −18.0 °C                                                                                                                                                |
| Setpoint and defrost             | −25.0 °C. Defrost at 06:00, 14:00 and 22:00. Do not change either without requalification                                                                        |
| Monitoring probe TE-WF03         | Front right, door side, 2.1 m high, beside the L06 position                                                                                                      |
| High alarm, channel 23           | −18.0 °C with a **10 min** delay (now 15 min), with phone call                                                                                                   |
| Door opening                     | **3 min at most.** At least 30 min between openings. No opening from the start of a defrost until 45 min later: 06:00 to 06:45, 14:00 to 14:45, 22:00 to 22:45   |
| Power loss, 48 crates            | If power is not back **1 h 30 min** after it failed, start moving plasma. Power back, or all plasma out, by **4 h**                                              |
| Power loss, fewer than 48 crates | Start moving plasma **at the alarm**. Anything still inside at 2 h goes on QA hold                                                                               |
| Load                             | **48 crates (576 bags) at most**, 12 per bay. Nothing on the floor pallet position. Top of load no higher than 2.05 m. Plasma already frozen to −18 °C or colder |
| Requalification                  | By **26 June 2029**, or sooner after any change listed in section 7.5                                                                                            |

**Table 14**. What to do after a power loss.

##### 7.1 Warmest and coldest locations

|                 | **Location**            | **Empty: mean (range)** | **Loaded: mean (range)** |
|-----------------|-------------------------|-------------------------|--------------------------|
| Warmest         | L06, front right, 2.1 m | −21.9 (−22.9 to −18.9)  | −22.2 (−23.4 to −13.3)   |
| Coldest         | L09, centre, 2.1 m      | −26.7 (−27.9 to −22.7)  | −26.3 (−27.8 to −22.2)   |
| Installed probe | L16, rear wall, 1.5 m   | −25.4 (−26.1 to −22.7)  | −25.0 (−26.1 to −22.2)   |

**Table 15**. Actions before release.

The load does not move either location. The coldest reading in any test was −27.9 °C, 7.1 °C above the PVC handling limit.

##### 7.2 Monitoring probe and alarm

The protocol requires an alarm no later than 30 min after the warmest location first passes −18.0 °C, and none in routine defrosts or normal traffic. Table 13 applies each option to the recorded data, with L16 and L06 standing in for the probe. The last column is the worst case: a probe reading 0.5 °C colder than true and an alarm that sounds 2 min late.

| **Probe position and alarm**            | **False alarms in OQ-2 and PQ-1** | **22 min door opening** | **Power loss: alarm after L06 passed −18.0 °C** | **Worst case** |
|-----------------------------------------|-----------------------------------|-------------------------|-------------------------------------------------|----------------|
| Rear wall, −18.0 °C, 15 min (installed) | None                              | No alarm                | 4 h 20 min                                      | 4 h 57 min     |
| Rear wall, −21.5 °C, 15 min             | None                              | No alarm                | 25 min                                          | 52 min         |
| L06, −18.0 °C, 15 min                   | None                              | Alarm                   | 15 min                                          | 32 min         |
| **L06, −18.0 °C, 10 min (selected)**    | **None**                          | **Alarm**               | **10 min**                                      | **27 min**     |

- **Position.** No setting makes the rear wall work. The air there hardly responds to the door, so a lower alarm setting would still miss a door left open.

- **Delay.** 15 min at L06 could exceed 30 min in the worst case. 10 min does not, and it costs nothing in false alarms: in routine use L06 never rose above −18.9 °C.

- **Retest.** The probe and delay both change, so FRM-038 items B3, B5 and B8 must be repeated before release. B3 needs a tighter limit of ±0.5 °C, because the worst case above assumes it.

(picture: Plan of WF-03 showing mean loaded temperatures at each location, the installed probe on the rear wall and the new probe position at front right, 2.1 m high)

**Figure 6**. Probe move, plan view, not to scale. Figures are PQ-1 means in °C as recorded at high (H), mid (M) and low (L) level.

##### 7.3 Door openings

- **3 min.** This is the longest opening tested in normal traffic. In the 17 routine openings L06 reached −19.6 °C at most. In PQ-2 it was −19.7 °C at 3 min, −18.4 °C at 5 min and −17.6 °C at 6 min. The door-ajar sounder at 5 min therefore comes just before the limit is passed.

- **30 min between openings.** L06 took about 20 min to return to its normal range after the 10 min opening. The closest routine openings in PQ-1 were 75 min apart, so loading has to be spread out.

- **Not during a defrost.** A defrost alone takes L06 to about −19 °C, and a 3 min opening adds nearly 3 °C. No opening was tested during a defrost.

##### 7.4 Power loss

- **What was measured.** P1 stayed at or below −18.0 °C for 6 h 25 min with 48 crates and the door closed.

- **Why the limit is 4 h.** P1 rose another 0.2 °C after power came back, so power must return while P1 is at −18.2 °C or colder: 6 h 15 min. P1 also started at −22.4 °C. From −21.8 °C, its warmest reading in PQ-1, there is about 1 h 15 min less, which leaves about 5 h. The last hour is margin for opening the door to move plasma.

- **Why start at 1 h 30 min.** Loading 48 crates took 2 h 30 min on 18 June. Moving them out by 4 h means starting by 1 h 30 min.

- **Fewer than 48 crates.** A smaller load warms faster, and its holding time was not measured. The 2 h limit is a precaution, not a test result.

| **Time after power loss** | **Action**                                                                                                                                         |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 0                         | Keep the door closed. Note the time. If nobody saw the power fail, count the alarm as 1 h. In a building-wide power cut, do not wait for an alarm. |
| About 1 h: alarm          | Call Facilities (A. Black). Fewer than 48 crates: start moving plasma now.                                                                         |
| 1 h 30 min                | 48 crates: if power is not back, start moving plasma to the backup freezer.                                                                        |
| 2 h                       | Fewer than 48 crates: put anything still inside on QA hold.                                                                                        |
| 4 h                       | 48 crates: power back or freezer empty. Put anything still inside on QA hold.                                                                      |

##### 7.5 Loading limits and requalification

**Loading.** The protocol lists a capacity of 60 crates. Testing covered 48, with the floor pallet position empty and the top of the load 150 mm below the evaporator fan line. A larger load, or any use of the floor position, needs a further loaded mapping and power-loss test first. WF-03 was tested with plasma that was already frozen, so it is not qualified to freeze plasma.

**Requalification.** SOP-052 sets 36 months, counted here from the last test on 26 June 2026. Requalify sooner after a change to refrigeration, controls, shelving or setpoint. The defrost schedule counts as a control. Moving TE-WF03 does not change the air in the freezer, so it needs the checks in section 8 but no new mapping.

#### 8 Actions before release

All five are needed before released plasma is loaded. Closed by 17 July, they allow loading from Monday 20 July 2026.

| **Action**                                                                                                                                                                                                                                                                      | **Owner**    | **Due**         | **Evidence**                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|-----------------|--------------------------------------------------------|
| **1.** Remove the 48 crates (576 bags) of rejected plasma, lots R-2207, R-2209 and R-2214, and reconcile the count. If already done, file the record.                                                                                                                           | L. Dubois    | Tue 14 Jul 2026 | Reconciliation record                                  |
| **2.** Move TE-WF03 to front right, 2.1 m, beside the L06 position, clear of crates and the door. Set the channel 23 high alarm to −18.0 °C with a 10 min delay. Update drawing WF03-LAY-02.                                                                                    | A. Black     | Tue 14 Jul 2026 | Change record, channel 23 settings, WF03-LAY-02 Rev. B |
| **3.** Repeat FRM-038 with the probe in its new position. B3: within ±0.5 °C of TS-004. B5: sounds 10 to 12 min after −18.0 °C and phone call received. B8: alarm within 5 min. Then record channel 23 for 24 h, with three defrosts and one 3 min door opening: no high alarm. | T. Bergstrom | Thu 16 Jul 2026 | FRM-038 Part B repeat, channel 23 trend                |
| **4.** Name the backup freezer for up to 48 crates. Post Tables 11 and 14 at WF-03 and brief the people who use it.                                                                                                                                                             | L. Dubois    | Thu 16 Jul 2026 | Posted copy, briefing record                           |
| **5.** With this report approved and DEV-26-031 and DEV-26-033 closed, check the evidence for actions 1 to 4 and release WF-03 for use.                                                                                                                                         | J. Boudreaux | Fri 17 Jul 2026 | Signed release in EQ-WF03                              |

**Follow-up, not needed for release**

- Connect the door-ajar alarm to a PlantWatch phone call. The dock cannot hear the local sounder. A. Black, 31 July 2026.

- Confirm that PlantWatch and its phone call keep working in a building-wide power cut. PQ-3 isolated breaker 14 only. A. Black, 31 July 2026.

- Add a battery check (3.0 V or above) to the before-use logger check on QCW-041. W. Nakamura, 31 July 2026.

#### 9 Conclusion

WF-03 is installed as specified, operates as intended and met every storage criterion in VP-26-014 Rev. 1. IQ, OQ and PQ are complete, and no test needs repeating. WF-03 is qualified to store finished frozen equine plasma in 950 mL PVC bags, up to 48 crates, under the operating conditions in section 7. Released plasma may be loaded once this report is approved and actions 1 to 5 in section 8 are complete.

#### 10 Attachments

- VP-26-014 Rev. 1, qualification protocol (VP-26-014_rev1_WF-03_Qualification_Protocol.docx)

- Record EQ-WF03-Q1, FRM-038 Parts A and B (WF-03_IQ_OQ_checklist_FRM-038.pdf)

- Logbook VLB-12, pages 41 to 43, run log with door openings (WF-03_validation_run_log.pdf)

- Logger data, one sheet per test (WF-03_logger_data.xlsx)

- QCW-041 logger checks, before and after use (WF-03_logger_checks_QCW-041.xlsx)

- DEV-26-031 and DEV-26-033 (WF-03_deviations_DEV-26-031_033.pdf)


… (the rest is in the original file)
