# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-014-F\_Eckington\_CR-118\_to\_CR-125.docx

[Open the file](output/ENG-014-F_Eckington_CR-118_to_CR-125.docx) · Word document, 51 KB

| **Member**            | Eckington Family Health Center                                                                                      |
|-----------------------|---------------------------------------------------------------------------------------------------------------------|
| **Requests reviewed** | CR-118 to CR-125 (eight requests)                                                                                   |
| **Change window**     | Saturday 10/24/2026, 18:00 to 24:00. Tiber engineer on site at Eckington; Brightwood and Deanwood by remote access. |
| **Review engineer**   | Mei Reyes                                                                                                           |
| **Date**              | 10/20/2026                                                                                                          |

#### 1. Decisions

| **Request** | **Asked for**                                                 | **Decision**             | **Why, in a sentence**                                                                                                                                         | **When**                                      |
|-------------|---------------------------------------------------------------|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| **CR-118**  | 12 phones and desks, room 312 (Winona Matthews)               | **Approve with changes** | All 12 desks go in, with the 8841 phone instead of the 8851. Twelve 8851s would overload the third-floor switch and its battery backup.                        | 10/24. Live Mon 11/02                         |
| **CR-119**  | Four pan-tilt-zoom cameras (Matthew Fisher)                   | **Approve with changes** | All four go in on the same cables, but plugged into a different switch. The ports they use now cannot give them enough power.                                  | 10/24, lift work 18:30 to 20:30               |
| **CR-120**  | 80 MHz Wi-Fi, all 14 access points (Dmitri Watkins)           | **Decline**              | There are only five 80 MHz channels for 14 access points, so neighbors would slow each other down. The freezing matches the overloaded link that CR-123 fixes. | Not on 10/24. Wi-Fi looked at again Mon 11/02 |
| **CR-121**  | Deanwood telehealth video in the voice queue (Dmitri Watkins) | **Approve with changes** | Video gets its own guaranteed lane. In the voice queue, the carrier would drop the excess and break up phone calls too.                                        | 10/24                                         |
| **CR-122**  | Network for Brightwood imaging rooms (Ann George)             | **Approve with changes** | Everything as asked except the addresses. The ones on the vendor sheet already belong to the Deanwood phones.                                                  | 10/24, ready for vendor Mon 11/09             |
| **CR-123**  | 10 gig uplink, second floor (Jordan Holmes)                   | **Approve with changes** | The 2004 fiber is too long for those 10 gig optics. A second 1 gig link beside the first doubles the capacity with parts on hand.                              | 10/24                                         |
| **CR-124**  | Phone lines from 46 to 23 (Lorraine Foster)                   | **Approve with changes** | You can drop to **39**. At 23, about one call in five would not get through in the busy hour once the appointment team starts.                                 | Order Wed 10/21, in effect Wed 11/04          |
| **CR-125**  | Brightwood evening hours (Yasmin Gonzales)                    | **Approve**              | Tuesdays and Thursdays to 8 pm, as asked. No change window needed.                                                                                             | Loaded Mon 11/02, live Tue 11/03              |

#### 2. Reviews

##### CR-118 Phones and desks for the appointment team

[TABLE]

**Checks**

| **Item checked**                | **Today**          | **As requested**      | **As approved**      | **Limit**            | **Result** |
|---------------------------------|--------------------|-----------------------|----------------------|----------------------|------------|
| Switch power, ECK-IDF3-SW1      | 417.8 W            | 777.8 W (over)        | 501.8 W              | 592 W (80% of 740)   | Pass       |
| Battery backup, ECK-UPS-IDF3    | 610 W              | 1,010 W (over)        | 703 W                | 800 W (80% of 1,000) | Pass       |
| Open ports, ECK-IDF3-SW1        | 15                 | 3                     | 3                    | At least 2           | Pass       |
| Voice addresses in use, VLAN 20 | 76 of 100 (76%)    | 88 of 100 (88%, over) | 88 of 150 (59%)      | 85%                  | Pass       |
| PC addresses in use, VLAN 10    | 81 of 200 (41%)    | 93 of 200 (47%)       | 93 of 200 (47%)      | 85%                  | Pass       |
| 911 location for room 312       | Not mapped by port | Front door, no floor  | ECK-3E, floor 3 east | Floor and room area  | Pass       |

[TABLE]

##### CR-119 Swap four cameras for pan-tilt-zoom

[TABLE]

**Checks**

| **Item checked**                     | **Today**   | **As requested**               | **As approved**                                      | **Limit**               | **Result** |
|--------------------------------------|-------------|--------------------------------|------------------------------------------------------|-------------------------|------------|
| Power per port                       | 15.4 W used | 60 W needed, 30 W port (fails) | 60 W port                                            | 60 W per class 6 camera | Pass       |
| Switch power, ECK-MDF-SW2            | 166.2 W     | No change                      | 406.2 W                                              | 664 W (80% of 830)      | Pass       |
| Battery backup, ECK-UPS-MDF          | 1,840 W     | 2,038 W                        | 2,038 W (2,107 W with no credit for the old cameras) | 2,160 W (80% of 2,700)  | Pass       |
| Open ports, ECK-MDF-SW2              | 9           | 9                              | 5                                                    | At least 2              | Pass       |
| Cable: Cat6 46, 71, 88 m; Cat5e 63 m | In use      | Within reach                   | Within reach                                         | 100 m, Cat5e or better  | Pass       |

[TABLE]

##### CR-120 Go to 80 MHz on the Eckington Wi-Fi

[TABLE]

**Checks**

| **Item checked**                                       | **Today**      | **As requested**      | **As approved** | **Limit**                                                | **Result**        |
|--------------------------------------------------------|----------------|-----------------------|-----------------|----------------------------------------------------------|-------------------|
| 5 GHz channels available                               | 20 at 20 MHz   | 5 at 80 MHz (too few) | 20, no change   | At least 6, one for each of the six that hear each other | Fail as requested |
| Access points sharing a channel at -75 dBm or stronger | None           | Cannot be avoided     | None            | None                                                     | Fail as requested |
| Floor 2 radios: busiest, weakest signal, most resends  | 49%, 32 dB, 8% | n/a                   | No change       | For information                                          | Healthy           |
| Floor 2 uplink, 95th percentile                        | 69%            | 69%, not touched      | 35% (CR-123)    | Under 50% after upgrade                                  | Likely cause      |

| **Approved build (ports, settings, addresses, parts)** | None. All 14 access points stay at 20 MHz on their present channels.                                                                                                                                          |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Member to do**                                       | Dmitri: make no Wi-Fi changes before 11/02, so we can tell whether CR-123 did the job. From Mon 10/26 to Fri 10/30, note the time, room and laptop for any visit that freezes, and send us the list on 11/02. |
| **Tiber to do**                                        | On 11/02, compare that list with the uplink figures and decide. If it is still needed, 40 MHz goes in the Saturday 11/14 window. After that the year-end freeze runs from 11/20 to 01/03.                     |
| **Test**                                               | No freezing between 13:00 and 16:00 on floor 2 for the five working days 10/26 to 10/30.                                                                                                                      |
| **Way back**                                           | Not needed. Nothing changes.                                                                                                                                                                                  |

##### CR-121 Put telehealth video in the voice queue

[TABLE]

**Checks**

| **Item checked**              | **Today**            | **As requested**                   | **As approved**        | **Limit**               | **Result**     |
|-------------------------------|----------------------|------------------------------------|------------------------|-------------------------|----------------|
| Traffic in the priority queue | 1.2 Mbps, voice only | 15.6 Mbps, voice and video (fails) | 1.2 Mbps, voice only   | Voice only, under 33%   | Pass           |
| Carrier share for EF          | 1.2 of 5 Mbps        | 15.6 of 5 Mbps (dropped)           | 1.2 of 5 Mbps          | 10% (5 Mbps)            | Pass           |
| Video: 6 x 2.0 Mbps plus 20%  | No guarantee         | 14.4 Mbps                          | 14.4 of 15 Mbps        | 30% carrier share, AF4x | Pass           |
| All reserved classes          | 45%                  | 67% (priority raised to 32%)       | 75% (10 + 5 + 30 + 30) | 75%                     | Pass, at limit |

[TABLE]

##### CR-122 Network for new imaging rooms

[TABLE]

**Checks**

| **Item checked**                    | **Today**                  | **As requested**                      | **As approved** | **Limit**                  | **Result**     |
|-------------------------------------|----------------------------|---------------------------------------|-----------------|----------------------------|----------------|
| Subnet                              | None at Brightwood         | 10.42.50.0/24 (Deanwood voice, clash) | 10.42.39.0/24   | Site block start 32 + 7    | Pass           |
| VLAN number                         | 70 is Imaging at Eckington | 70                                    | 70              | Same meaning at every site | Pass           |
| Open ports, BRT-SW2                 | 8                          | 2                                     | 2               | At least 2                 | Pass, at limit |
| Switch power, BRT-SW2               | 146.8 W                    | 146.8 W                               | 146.8 W         | 296 W (80% of 370)         | Pass           |
| Brightwood circuit, 95th percentile | 38 of 100 Mbps             | About 39 Mbps                         | About 39 Mbps   | For information            | Has room       |

[TABLE]

##### CR-123 10 gig uplink for the second floor

[TABLE]

**Checks**

| **Item checked**                      | **Today**            | **As requested**         | **As approved**      | **Limit**               | **Result** |
|---------------------------------------|----------------------|--------------------------|----------------------|-------------------------|------------|
| Optic reach on this fiber (92 m, OM1) | 1000BASE-SX, 275 m   | 10GBASE-SR, 33 m (fails) | 1000BASE-SX, 275 m   | Run of 92 m             | Pass       |
| Uplink load, 95th percentile          | 69% (0.69 of 1 Gbps) | 7%, if it worked         | 35% (0.69 of 2 Gbps) | Under 50% after upgrade | Pass       |
| Strand loss, F2-03 / F2-04            | 1.1 / 1.2 dB         | n/a                      | 1.1 / 1.2 dB         | 2.6 dB for 1000BASE-SX  | Pass       |
| Optics and cords held                 | 4 and 4              | 2 x SFP-10G-SR           | 2 and 2 used         | In stock                | Pass       |

[TABLE]

##### CR-124 Cut the phone lines from 46 to 23

[TABLE]

**Checks**

| **Item checked**                              | **Today**          | **As requested**    | **As approved** | **Limit**                 | **Result**           |
|-----------------------------------------------|--------------------|---------------------|-----------------|---------------------------|----------------------|
| Busy hour load: mean of the ten highest hours | 19.5 erlangs       | 19.5                | 19.5            | n/a                       | Measured             |
| Add CR-118: 80 calls x 4.2 min                | n/a                | 5.6                 | 5.6             | n/a                       | Total 25.1           |
| Add 10% growth                                | n/a                | 27.6 erlangs        | 27.6 erlangs    | n/a                       | Sizing load          |
| Calls blocked at that load                    | Under 0.1% with 46 | 25% with 23 (fails) | 0.8% with 39    | 1%                        | Pass (38 gives 1.2%) |
| Voice gateway session limit                   | 46                 | 23                  | 39              | Equal to paths contracted | Pass                 |

[TABLE]

##### CR-125 Evening hours at Brightwood

[TABLE]

**Checks**

| **Item checked**             | **Today**          | **As requested** | **As approved** | **Limit**                | **Result** |
|------------------------------|--------------------|------------------|-----------------|--------------------------|------------|
| Notice for a schedule change | n/a                | 9 business days  | 9 business days | At least 5 business days | Pass       |
| Holidays                     | Checked first      | Checked first    | Checked first   | Holiday calendar wins    | Pass       |
| Phone lines (CR-124)         | Busiest 9 to 11 am | No effect        | No effect       | Busy hour only           | Pass       |

[TABLE]

#### 3. Run order for the window

| **Order** | **Start** | **Minutes** | **Request and task**                                                                                                       | **Who**                                    | **Users affected**                                                            |
|-----------|-----------|-------------|----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|-------------------------------------------------------------------------------|
| 1         | 18:00     | 15          | Save settings on every switch and router to be touched. Check parts. Matthew sets up the lift at LOT-2.                    | All                                        | None                                                                          |
| 2         | 18:15     | 15          | **CR-119** Set ports Gi1/0/16 to 19 on ECK-MDF-SW2. Move the four camera cables across with the old cameras still up.      | Tiber engineer                             | Four outside cameras, about 2 min each                                        |
| 3         | 18:30     | 30          | **CR-123** Add and test the second uplink, then join the two.                                                              | Tiber engineer (MDF), Jordan Holmes (IDF2) | All of floor 2: phones, PCs, Wi-Fi off up to 10 min. Use a cell phone for 911 |
| 4         | 18:30     | 120         | **CR-119** Swap cameras, about 30 min each: LOT-2, GAR-1, ENT-1, AMB-1. Runs alongside steps 3, 5 and 6. Last start 20:30. | Matthew Fisher                             | One camera view at a time                                                     |
| 5         | 19:00     | 45          | **CR-118** Address pool, then 911 entries, then ports, then phones. Test calls, including 933.                             | Tiber engineer, Jordan Holmes              | None. Room 312 is empty                                                       |
| 6         | 19:45     | 45          | **CR-121** Video queue at DEA-RTR1 and ECK-RTR1. Timed reload set first.                                                   | Tiber engineer, remote                     | Deanwood, possible brief blip. Site closed                                    |
| 7         | 20:30     | 15          | **CR-119** Check all four cameras, power and recording. Shut the old ports. Lift is released by 21:00.                     | Tiber engineer, Matthew Fisher             | None                                                                          |
| 8         | 20:45     | 35          | **CR-122** VLAN 70, gateway and six ports at Brightwood.                                                                   | Tiber engineer, remote                     | None. New network                                                             |
| 9         | 21:20     | 30          | Final checks: phones at all three sites, Wi-Fi, cameras, battery backup load. Save settings.                               | Tiber engineer, Jordan Holmes              | None                                                                          |

Planned finish is 21:50. The time to 24:00 is for problems. Anything not working by 23:00 goes back the way it was. No wireless work, CR-124 or CR-125 on the night. Times are estimates.

#### 4. Work outside the window

| **Date**                    | **Request and task**                                                                                                                   | **Who**                |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Wed 10/21                   | **CR-124** Order 39 call paths from the carrier.                                                                                       | Tiber                  |
| Thu 10/22 to Fri 10/23 noon | **CR-119** Cameras arrive. Unbox, count and confirm.                                                                                   | Matthew Fisher         |
| By Fri 10/23                | **CR-118** Headset tried on an 8841. Appointment numbers, redirect and closed message confirmed.                                       | Winona Matthews        |
| By Fri 10/23                | **CR-121** Pull and check ECK-RTR1 settings.                                                                                           | Tiber                  |
| Mon 10/26                   | **CR-121** Six-cart test call before clinic opens.                                                                                     | Dmitri Watkins, Tiber  |
| Mon 10/26 to Fri 10/30      | **CR-123, CR-120** Watch the floor 2 uplink and log any frozen visits. No other changes on floor 2.                                    | Tiber, Dmitri Watkins  |
| By Mon 11/02                | **CR-122** New addresses confirmed with the x-ray vendor. PACS told.                                                                   | Ann George             |
| Mon 11/02                   | **CR-118** Appointment team live. Numbers redirected from the answering service.                                                       | Winona Matthews, Tiber |
| Mon 11/02                   | **CR-120** Decide whether Wi-Fi needs anything more.                                                                                   | Tiber, Dmitri Watkins  |
| Mon 11/02, after 17:30      | **CR-125** Load the schedule and record the greeting. Test calls Tue 11/03 and Wed 11/04.                                              | Tiber, Yasmin Gonzales |
| Wed 11/04                   | **CR-124** Carrier goes to 39. Gateway limit set to 39 the same day.                                                                   | Tiber                  |
| By Thu 11/05                | **CR-122** Test all six jacks at Brightwood.                                                                                           | Jordan Holmes          |
| Mon 11/09                   | **CR-122** Vendor install. **CR-124** Check line use after the first week of appointment calls.                                        | Ann George, Tiber      |
| Sat 11/14, 18:00 to 24:00   | Next window, held for **CR-119** if cameras are late and for 40 MHz Wi-Fi if still needed. Last one before the freeze, 11/20 to 01/03. | Tiber                  |

#### 5. Sign-off

| **Role**            | **Name**      | **Signature** | **Date** |
|---------------------|---------------|---------------|----------|
| Review engineer     | Mei Reyes     |               |          |
| Engineering manager | Melissa Burke |               |          |
