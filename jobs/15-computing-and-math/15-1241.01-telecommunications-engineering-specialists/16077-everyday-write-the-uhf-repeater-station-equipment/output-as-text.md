# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-RF-031\_RevA\_DRAFT\_UHF\_DMR\_Repeater\_Station.docx

[Open the file](output/TS-RF-031_RevA_DRAFT_UHF_DMR_Repeater_Station.docx) · Word document, 59 KB

**TS-RF-031**

**UHF DMR Repeater Station, 50 W**

[TABLE]

#### 1. Scope

1.1 This standard covers the UHF (450–470 MHz) single-channel DMR repeater station built on the Norvane NR-5500U. The station is the repeater, site gateway, duplexer, arrestor, charger and battery, working into the antenna and feedline already at the site.

1.2 It applies to the ten Phase 1 mills, R01 to R10, listed in Appendix A.

1.3 It replaces TS-RF-009 Rev C one site at a time, at each Phase 1 site from the day that site cuts over. Planned cutovers run from 08/18/2026 (R01) to 10/13/2026 (R10). Appendix A gives the date for each site.

1.4 Until it cuts over, a Phase 1 site stays under TS-RF-009. Every other company repeater station stays under TS-RF-009 until further notice.

1.5 It does not cover leased tower sites, control stations, portables, mobiles, or links between sites. There is no site linking in Phase 1. Heppner (R11) is no longer in Phase 1.

1.6 Installation and programming steps are in MOP-RF-044, not here.

1.7 Source codes in the tables: M = manufacturer’s published value; B = our bench or pilot result; L = FCC license; R = rule in TS-000; C = calculated in Appendix B.

#### 2. References

##### Our documents

- TS-000 Rev D, Rules for Telecom Equipment Standards

- TS-RF-009 Rev C, UHF Analog Repeater Station, 100 W

- MOP-RF-044, installation and programming of this station (due out 08/07/2026)

- NR-5500U bench and pilot results, April to June 2026; accepted configuration signed off 06/18/2026

- Phase 1 site data, as-built from June 2026 site visits

- FCC ULS license extract, 07/06/2026

##### Manufacturer documents

- Norvane NR5500U-DS-06, January 2026 (repeater), and NG20-DS-03, September 2025 (gateway)

- Telwick RF catalog page D-14, 2025 (duplexer)

- Cut sheets, Telecom Engineering file, May 2026: Lodestar LP-UHF-NFF, Sierra Vale SV-450, Cabrillo CF Series, Corliss CP-1200R, Granite Volt GV12 and SK-5

##### FCC rules and industry standards

- 47 CFR Part 90, including 90.425 (station identification)

- 47 CFR 1.1310 (RF exposure limits) and FCC OET Bulletin 65

- ETSI TS 102 361-1, -2 and -3 (DMR)

- ANSI/TIA-603-E, Land Mobile FM or PM Communications Equipment – Measurement and Performance Standards

- Motorola R56, Standards and Guidelines for Communication Sites

- NFPA 70, National Electrical Code (NEC), Articles 250 and 810

#### 3. Approved equipment

**Table 3-1. Equipment for one station**

| **Item**                                                                      | **Manufacturer**      | **Model or part number**            | **Qty** | **Firmware** |
|-------------------------------------------------------------------------------|-----------------------|-------------------------------------|---------|--------------|
| Repeater, 50 W, DC input                                                      | Norvane               | NR-5500U2-50D                       | 1       | R03.12.08    |
| Site gateway, with NG-TP6 temperature probe                                   | Norvane               | NG-20                               | 1       | 2.8.1        |
| Duplexer, 6-cavity, lab tuned to the site pair                                | Telwick RF            | DB-4560-6                           | 1       | —            |
| Charger, 25 A, with low-voltage disconnect and temperature sensor             | Corliss Power Systems | CP-1225R                            | 1       | —            |
| Battery, 12 V AGM, 100 Ah                                                     | Granite Volt          | GV12-100                            | 1       | —            |
| Battery shelf                                                                 | Granite Volt          | SK-5                                | 1       | —            |
| Arrestor                                                                      | Lodestar              | LP-UHF-NFF                          | 1       | —            |
| Jumper, 6 ft, N male both ends: repeater TX to duplexer, duplexer to arrestor | Cabrillo Cable        | CFJ12-NN-6                          | 2       | —            |
| Receive cable, duplexer to repeater RX                                        | Any                   | 50 Ω coax, N male to BNC male       | 1       | —            |
| DC fuse or breaker for the repeater feed                                      | Any listed            | 20 A, with a means to lock it open  | 1       | —            |
| Antenna, omni (existing, stays in place)                                      | Sierra Vale           | SV-450-3 or SV-450-6, per Table A-2 | 1       | —            |
| Feedline, foam, 50 Ω (existing, stays in place)                               | Cabrillo Cable        | CF12-50 or CF78-50, per Table A-2   | 1 run   | —            |

3.1 Only the items in Table 3-1 shall be used in the station.

3.2 Repeater and gateway firmware shall be the release in Table 3-1.

3.3 The arrestor and both jumpers shall be new at every site.

3.4 The duplexer shall be tuned to the site pair in the Boise radio lab before it is shipped.

3.5 The duplexer shall not be retuned in the field without a network analyzer.

3.6 At R01, the battery and charger borrowed for the pilot shall be replaced with the models in Table 3-1 by cutover. The pilot repeater stays.

#### 4. Technical specifications

The specification is the manufacturer’s guaranteed value. Bench results are shown only where this standard uses them for a setting or a load.

##### 4.1 RF and modulation

**Table 4-1. RF and modulation**

| **Parameter**                               | **Requirement**                                            | **Source** |
|---------------------------------------------|------------------------------------------------------------|------------|
| Frequency range                             | 450–470 MHz, transmit and receive                          | M          |
| Frequencies in use                          | TX 451.2375 to 452.7625 MHz; RX 5 MHz above TX             | L          |
| Channel bandwidth                           | 12.5 kHz, digital and analog                               | M          |
| Protocol and vocoder                        | DMR Tier II, ETSI TS 102 361-1, -2, -3; AMBE+2             | M          |
| Emissions                                   | Digital 7K60FXE (voice) and 7K60FXD (data); analog 11K2F3E | M, L       |
| Rated output                                | 50 W; adjustable 5 to 50 W in 1 W steps                    | M          |
| Highest output used                         | 40 W (80% of rated)                                        | R          |
| Duty cycle                                  | 100% at rated output to +60 °C                             | M          |
| Frequency stability                         | ±0.5 ppm, −30 to +60 °C                                    | M          |
| 4FSK modulation fidelity                    | FSK error 5% or less; magnitude error 1% or less           | M          |
| Maximum deviation, analog                   | ±2.5 kHz                                                   | M          |
| Conducted and radiated emissions            | −36 dBm below 1 GHz; −30 dBm above 1 GHz                   | M          |
| Adjacent channel power                      | −60 dB at 12.5 kHz                                         | M          |
| FM hum and noise                            | −45 dB at 12.5 kHz                                         | M          |
| Audio distortion, TX and RX                 | 3% or less                                                 | M          |
| VSWR protection                             | Output folds back above 3:1                                | M          |
| PA thermal protection                       | Foldback starts at 85 °C; shutdown at 95 °C                | M          |
| Analog sensitivity, 12 dB SINAD             | −119.0 dBm (0.25 µV) at the repeater RX port               | M; dBm C   |
| Digital sensitivity, 5% BER                 | −119.0 dBm (0.25 µV) at the repeater RX port               | M; dBm C   |
| Adjacent channel selectivity                | 55 dB, single tone, TIA-603-E, 12.5 kHz                    | M          |
| Intermodulation; spurious; blocking         | 82 dB; 95 dB; 110 dB                                       | M          |
| Duplexer insertion loss, TX and RX          | 1.6 dB maximum (bench average 1.40 dB each way)            | M; B       |
| Duplexer TX noise suppression; RX isolation | 90 dB minimum each                                         | M          |
| Duplexer power; VSWR                        | 100 W continuous; 1.25:1 maximum                           | M          |
| Arrestor                                    | 0.1 dB loss; 250 W continuous; 20 kA, 8/20 µs              | M          |
| Jumper loss                                 | 0.15 dB each                                               | R          |
| Antenna gain                                | SV-450-3: 3.0 dBd. SV-450-6: 6.0 dBd                       | M          |
| Antenna range; VSWR; power                  | 450–460 MHz; 1.5:1 maximum; 300 W                          | M          |
| Feedline attenuation at 450 MHz             | CF12-50: 1.50 dB per 100 ft. CF78-50: 0.82 dB per 100 ft   | M          |

##### 4.2 DC power and battery

**Table 4-2. DC power and battery**

| **Parameter**                                   | **Requirement**                                                     | **Source** |
|-------------------------------------------------|---------------------------------------------------------------------|------------|
| DC bus                                          | 13.6 V nominal, negative ground                                     | M          |
| Repeater DC input range                         | 10.8 to 15.6 V                                                      | M          |
| Repeater current at 13.6 V, maximum             | Standby 1.0 A; 40 W 9.9 A; 50 W 11.8 A                              | M          |
| Repeater current used for sizing                | Standby 0.90 A; 40 W 9.4 A (bench average)                          | B          |
| NG-20 current                                   | 0.7 A maximum; 0.6 A used for sizing                                | M; B       |
| Design load, 50% TX and 50% standby             | 5.75 A                                                              | C          |
| Load at 100% TX, 40 W                           | 10.0 A                                                              | C          |
| Autonomy                                        | 8 hours at a battery temperature of 10 °C or above                  | R          |
| Battery capacity, 8 h to 1.85 V per cell, 25 °C | Required 70.3 Ah; GV12-100 gives 84 Ah                              | C; M       |
| Charger output                                  | Required 20.0 A; CP-1225R gives 25 A                                | C; M       |
| Battery charge current                          | 25 A maximum                                                        | M          |
| Charger AC input                                | 90–264 V, 47–63 Hz; 3.4 A at full output, 120 V                     | M          |
| Charger efficiency                              | 88%                                                                 | M          |
| Repeater DC feed                                | 20 A supply-side fuse or breaker; 8 AWG copper for runs up to 10 ft | M          |

##### 4.3 Mechanical

**Table 4-3. Rack space and weight (all values M; totals C)**

| **Item**                           | **Rack units** | **Weight, lb** |
|------------------------------------|----------------|----------------|
| Repeater NR-5500U2-50D             | 2U             | 33             |
| Gateway NG-20                      | 1U             | 4              |
| Duplexer DB-4560-6                 | 4U             | 24             |
| Charger CP-1225R                   | 2U             | 14             |
| Shelf SK-5, with the battery on it | 5U             | 9              |
| Battery GV12-100                   | on the shelf   | 68             |
| **Station total**                  | **14U**        | **152**        |

All items mount in a 19-inch rack. The repeater is the deepest of the items with a published depth, at 16.5 in. The total leaves out the rack, arrestor, jumpers and wiring.

##### 4.4 Environmental

**Table 4-4. Environmental limits (item values M; station envelope R)**

| **Item**             | **Temperature**                | **Humidity, non-condensing** | **Altitude**  |
|----------------------|--------------------------------|------------------------------|---------------|
| Repeater             | −30 to +60 °C (−22 to +140 °F) | 5 to 95%                     | 15,000 ft     |
| NG-20                | 0 to +50 °C (32 to 122 °F)     | 5 to 90%                     | 10,000 ft     |
| Duplexer             | −30 to +60 °C (−22 to +140 °F) | to 95%                       | not published |
| Charger              | −20 to +50 °C (−4 to +122 °F)  | to 95%                       | not published |
| Battery              | −20 to +50 °C (−4 to +122 °F)  | to 95%                       | not published |
| **Station envelope** | **0 to +50 °C (32 to 122 °F)** | **5 to 90%**                 | **10,000 ft** |

4.4.1 The NG-20 sets the low end of the temperature envelope, 0 °C. The NG-20, charger and battery all set the high end, +50 °C. The NG-20 also sets the upper humidity limit and the altitude limit.

4.4.2 The radio rooms are held at 10 to 29 °C (50 to 84 °F), inside the envelope. The highest Phase 1 site is R10, at 4,774 ft.

##### 4.5 Heat load

**Table 4-5. Heat load**

| **Parameter**                                                           | **Value**         | **Source** |
|-------------------------------------------------------------------------|-------------------|------------|
| Heat into the radio room, worst case: 100% TX at 40 W, battery on float | 127 W (432 BTU/h) | C          |

#### 5. Operating standards

##### 5.1 Radio settings common to all sites

5.1.1 Every station shall be set to the values in Table 5-1. Values marked “per site” are in Appendix A.

**Table 5-1. Common settings**

| **Group**                  | **Setting**                                | **Value**                                                            | **Source** |
|----------------------------|--------------------------------------------|----------------------------------------------------------------------|------------|
| Mode                       | Digital                                    | DMR Tier II conventional, single site, two-slot                      | B          |
| Mode                       | Mixed (automatic analog/digital)           | Off                                                                  | B          |
| Digital                    | Color code; repeater radio ID; talk groups | Per site                                                             | —          |
| Digital                    | Slot use                                   | Slot 1 production; slot 2 maintenance and yard                       | B          |
| Digital                    | Group call hang time                       | 3 s                                                                  | B          |
| Digital                    | Private call hang time                     | 4 s                                                                  | B          |
| Digital                    | Emergency call hang time                   | 5 s                                                                  | B          |
| Digital                    | Subscriber inactivity timer                | 5 s                                                                  | B          |
| Digital and analog         | Transmit time-out timer                    | 120 s                                                                | B          |
| Digital and analog         | Call sign identification                   | Morse, every 15 min while active, 20 wpm; call sign per site         | B, L       |
| Digital and analog         | High and low power levels                  | Both at the site power setting                                       | B          |
| Analog (R10 only, see 7.4) | Channel bandwidth                          | 12.5 kHz                                                             | B          |
| Analog (R10 only)          | CTCSS, encode and decode                   | 123.0 Hz                                                             | B          |
| Analog (R10 only)          | Tail (hang) time                           | 2 s                                                                  | B          |
| Management                 | SNMP                                       | v3 only, 5-minute poll; credentials are in the vault                 | B          |
| Management                 | IP address                                 | DHCP reservation, from the IP address team at cutover                | B          |
| Management                 | Clock                                      | NTP through the NG-20, UTC                                           | B          |
| Charger                    | Float voltage                              | 13.62 V at 25 °C, −18 mV per °C; sensor on the battery negative post | M, B       |
| Charger                    | Low-voltage disconnect                     | Opens at 11.1 V (1.85 V per cell). Reconnects at 12.8 V (fixed)      | R; M       |
| Charger                    | Relays                                     | AC fail to NG-20 input 1; LVD open to NG-20 input 2                  | B          |
| NG-20                      | Temperature probe                          | NG-TP6 on temperature input 1                                        | M          |

##### 5.2 Power setting rule

5.2.1 Each repeater shall be set to the power in Table A-1 for its site.

5.2.2 The Table A-1 setting is the highest whole watt at which the calculated ERP is not above the licensed ERP, the repeater output is not above the licensed output power, and the repeater output is not above 40 W.

5.2.3 If the antenna, feedline, duplexer model or license at a site changes, the setting shall be recalculated and Appendix A revised before the station goes back on the air.

##### 5.3 Alarm points, thresholds and severity

5.3.1 The NOC shall load the alarms in Table 5-2, with the forward and reflected watts for each site from Table A-1.

5.3.2 The Norvane factory default thresholds shall not be left in place at any site.

**Table 5-2. Alarms**

| **Alarm**                       | **Object name** | **Threshold**                                        | **Severity** | **Source** |
|---------------------------------|-----------------|------------------------------------------------------|--------------|------------|
| Forward power low               | nrTxFwdLow      | At or below the site’s “Fwd Minor” watts, Table A-1  | Minor        | R, C       |
| Forward power low               | nrTxFwdLow      | At or below the site’s “Fwd Major” watts, Table A-1  | Major        | R, C       |
| Reflected power high            | nrTxReflHigh    | At or above the site’s “Refl Minor” watts, Table A-1 | Minor        | R, C       |
| Reflected power high            | nrTxReflHigh    | At or above the site’s “Refl Major” watts, Table A-1 | Major        | R, C       |
| PA temperature high             | nrPaTempHigh    | 70 °C                                                | Minor        | R, C       |
| PA temperature high             | nrPaTempHigh    | 80 °C                                                | Major        | R, C       |
| DC bus low                      | nrDcLow         | 12.6 V                                               | Minor        | R, C       |
| DC bus low                      | nrDcLow         | 11.7 V                                               | Major        | R, C       |
| Battery disconnected (LVD open) | ngDi2LvdOpen    | Contact input 2; LVD set to open at 11.1 V           | Critical     | R, C       |
| DC bus high                     | nrDcHigh        | 14.4 V                                               | Major        | R, C       |
| Commercial AC failed            | ngDi1AcFail     | Contact input 1, on loss                             | Minor        | R          |
| Room temperature high           | ngTemp1High     | 45 °C                                                | Minor        | R, C       |
| Room temperature high           | ngTemp1High     | 50 °C                                                | Major        | R, C       |
| Room temperature low            | ngTemp1Low      | 5 °C                                                 | Minor        | R, C       |
| Room temperature low            | ngTemp1Low      | 0 °C                                                 | Major        | R, C       |
| Fan failed                      | nrFanFail       | On failure                                           | Major        | R          |
| Station not reachable           | ngHeartbeat     | Two missed polls (10 minutes)                        | Critical     | R          |
| VSWR foldback active            | nrVswrFold      | On (output folds back above 3:1)                     | Major        | Note 1     |
| Receiver reference unlocked     | nrRefUnlock     | On                                                   | Major        | Note 1     |

Note 1: this alarm is not in TS-000 section 5.4. The Manager, Telecommunications Engineering and the NOC Lead agreed on Major, and this standard sets it.

Forward and reflected power are read by the repeater’s internal coupler at its TX connector, accurate to ±5% of reading (M). DC bus voltage is read at the repeater DC input. Room temperature is read at the NG-TP6 probe.

5.3.3 Response shall follow severity. Critical: call out at once, day or night. Major: on site within 4 hours during mill operating hours. Minor: next business day.

5.3.4 If the LVD opens during a power failure, the NG-20 can lose its supply before it reports. “Station not reachable” with “Commercial AC failed” already active should be treated as a drained battery.

#### 6. Acceptance and maintenance limits

6.1 A new or repaired station shall meet the acceptance limits in Table 6-1 before it is put in service.

6.2 A station in service shall meet the maintenance limits in Table 6-1 at each interval.

**Table 6-1. Acceptance and maintenance limits**

| **Measurement**                                            | **Acceptance**                                         | **Maintenance**                                                             | **Where measured**    | **Interval**                              | **Source** |
|------------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------|-----------------------|-------------------------------------------|------------|
| Repeater output power                                      | 0 to −0.5 dB from the site setting; watts in Table A-1 | 0 to −1.0 dB from the site setting; lower limit is “Fwd Minor” in Table A-1 | Repeater TX port      | 12 months                                 | R, C       |
| Transmit frequency error                                   | ±0.25 ppm (±113 Hz)                                    | ±0.5 ppm (±226 Hz)                                                          | Repeater TX port      | 12 months                                 | R, M, C    |
| Receiver sensitivity, at the repeater                      | −119.0 dBm (0.25 µV) or better                         | −117.0 dBm (0.31 µV) or better                                              | Repeater RX port      | 12 months                                 | M, R, C    |
| Receiver sensitivity, through the duplexer                 | −117.6 dBm (0.29 µV) or better                         | −115.6 dBm (0.37 µV) or better                                              | Duplexer antenna port | 12 months                                 | R, B, C    |
| VSWR                                                       | 1.3:1 or less                                          | 1.5:1 or less                                                               | Repeater TX port      | 12 months                                 | R          |
| Float voltage                                              | 13.62 V ±0.1 V at 25 °C; see Table 6-2                 | 13.62 V ±0.2 V at 25 °C; see Table 6-2                                      | Battery terminals     | 12 months                                 | M, R       |
| Battery capacity, 8-hour rate (10.5 A) to 11.1 V, at 25 °C | 84 Ah or more                                          | Replace below 67.2 Ah                                                       | Battery terminals     | At acceptance, at year 3, then every year | M, R, C    |

Sensitivity is at 5% BER in digital and 12 dB SINAD in analog; the limit is the same for both. The hertz figures hold at all ten transmit frequencies.

**Table 6-2. Float voltage by battery temperature (C: 13.62 V at 25 °C, −18 mV per °C)**

| **Battery temperature** | **10 °C**   | **15 °C**   | **20 °C**   | **25 °C**   | **30 °C**   |
|-------------------------|-------------|-------------|-------------|-------------|-------------|
| Float target, V         | 13.89       | 13.80       | 13.71       | 13.62       | 13.53       |
| Acceptance, ±0.1 V      | 13.79–13.99 | 13.70–13.90 | 13.61–13.81 | 13.52–13.72 | 13.43–13.63 |
| Maintenance, ±0.2 V     | 13.69–14.09 | 13.60–14.00 | 13.51–13.91 | 13.42–13.82 | 13.33–13.73 |

#### 7. Regulatory and safety

##### Licensing

7.1 A copy of the current station license shall be kept in the radio room.

7.2 Any change to power, frequency, emission, antenna height or location shall go to the FCC Licensing Coordinator before it is made.

7.3 R06 Priest River, R07 Colville and R08 Omak are north of Line A, and their power and antenna height were coordinated with Canada. Any change to either shall be coordinated again before the license is modified.

7.4 R10 Lakeview (WQVH133) shall run analog only, emission 11K2F3E, until the FCC grants the pending modification that adds 7K60FXE and 7K60FXD (file number 0012104418, filed 06/22/2026).

7.5 R10 shall not be changed to digital until the FCC Licensing Coordinator has emailed the Field Radio Supervisor and the NOC Lead that the grant has posted.

7.6 The FCC Licensing Coordinator handles renewals. The next two are R09 John Day and R10 Lakeview, which both expire 02/06/2028.

##### Station identification

7.7 The repeater shall send the site’s call sign in Morse code at intervals of 15 minutes or less while active.

##### RF exposure

**Table 7-1. Minimum distance from the antenna while the repeater can transmit**

| **Who**                                   | **Distance to keep** | **Calculated**  | **Exposure limit, 47 CFR 1.1310** | **Source** |
|-------------------------------------------|----------------------|-----------------|-----------------------------------|------------|
| Occupational: people trained in RF safety | **3 ft**             | 2.6 ft (0.80 m) | 1.50 mW/cm²                       | C          |
| General population: everyone else         | **6 ft**             | 5.9 ft (1.78 m) | 0.30 mW/cm²                       | C          |

One pair of distances covers all ten sites. They are worked for the highest ERP (R03) and rounded up to the next whole foot. They replace the 4 ft in TS-RF-009.

7.8 The repeater shall be keyed off and locked out before anyone climbs the antenna mast or tower.

7.9 The lockout shall be on the repeater’s DC feed. Opening the AC circuit does not stop the transmitter, because the battery carries the station for 8 hours or more.

7.10 While the repeater can transmit, nobody shall be closer to the antenna than the Table 7-1 distance that applies to them.

7.11 At R04 Orofino, where the antenna is on the log-crane tower, the crane shall also be locked out for tower work.

##### Electrical

7.12 The station shall be fed from the dedicated 120 V, 20 A circuit in the radio room.

7.13 Nothing else shall be connected to that circuit.

7.14 The repeater DC feed shall have a 20 A supply-side fuse or breaker.

7.15 The station shall be bonded to the radio room ground bar.

7.16 Site grounding shall follow R56 and NEC Articles 250 and 810.

#### 8. Spares and support

**Table 8-1. Spares**

| **Depot** | **Sites covered**       | **Held at the depot**                      |
|-----------|-------------------------|--------------------------------------------|
| Emmett    | R01, R02, R03, R09, R10 | 1 repeater, 1 duplexer, 1 charger, 1 NG-20 |
| Colville  | R04, R05, R06, R07, R08 | 1 repeater, 1 duplexer, 1 charger, 1 NG-20 |

8.1 Each depot shall hold the spares in Table 8-1, in the models listed in Table 3-1.

8.2 A spare duplexer shall be tuned to the site pair by the Boise radio lab before it ships. Allow 2 business days.

8.3 A spare repeater shall be set to the site’s Table A-1 values before it is connected to the antenna.

8.4 Spare batteries are not stocked, because they deteriorate in storage. They are ordered when needed.

**Table 8-2. Manufacturer support (all values M)**

| **Item**                   | **Warranty**          | **Support term**                                                                                                                                     |
|----------------------------|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Repeater NR-5500U          | 5 years from shipment | Parts and repair for 7 years after the last sale date. No last sale date announced. Firmware supported for the current release and the one before it |
| Gateway NG-20              | 5 years               | Not published                                                                                                                                        |
| Duplexer, charger, battery | 3 years each          | Not published                                                                                                                                        |
| Arrestor, jumpers          | Not published         | Not published                                                                                                                                        |

#### 9. Revision history

| **Rev** | **Date** | **Change**                                                                       | **By**   |
|---------|----------|----------------------------------------------------------------------------------|----------|
| A       |          | First issue. Replaces TS-RF-009 Rev C at the Phase 1 sites as each one cuts over | E. Lopez |

#### Appendix A. Site settings

**Table A-1. Values to set, one row per site**

[TABLE]

1 R10 Lakeview: until the FCC Licensing Coordinator gives notice that the digital grant has posted (7.4, 7.5), set analog FM, 12.5 kHz, CTCSS 123.0 Hz encode and decode, tail time 2 s. On notice, change to DMR with the shaded values in the row. Power and alarm watts are the same in both modes.

2 R01 Emmett: the pilot repeater is running at 30 W. Reset it to 32 W at cutover.

3 Set, W: enter it for both the high and the low power level. At acceptance, output at the TX port shall read between “Accept min” and “Set”. In service it shall read between “Fwd Minor” and “Set”.

4 Alarm watts are entered as shown. Fwd: alarm at or below. Refl: alarm at or above. All other alarms are the same at every site (Table 5-2).

5 Slot 1 is production. Slot 2 is “Maintenance and yard” at every site.

6 Sources: call sign, TX and RX, L; power and alarm watts, C under rules R; cutover dates and DMR values, Phase 1 site data, June 2026.

**Table A-2. Antenna system, license limits and support, one row per site**

| **Site** | **City**         | **Antenna** | **Gain, dBd** | **Height AGL, ft** | **Feedline** | **Length, ft** | **Licensed output, W** | **Licensed ERP, W** | **Calculated ERP, W** | **Licensed emissions** | **License expires** | **Spares depot** | **Remarks**                                                          |
|----------|------------------|-------------|---------------|--------------------|--------------|----------------|------------------------|---------------------|-----------------------|------------------------|---------------------|------------------|----------------------------------------------------------------------|
| **R01**  | Emmett, ID       | SV-450-6    | 6.0           | 80                 | CF12-50      | 105            | 50                     | 60                  | 58.6                  | Digital and analog     | 03/14/2030          | Emmett           | Pilot site; replace borrowed battery and charger (3.6)               |
| **R02**  | Council, ID      | SV-450-3    | 3.0           | 65                 | CF12-50      | 85             | 40                     | 35                  | 34.4                  | Digital and analog     | 03/14/2030          | Emmett           | —                                                                    |
| **R03**  | Grangeville, ID  | SV-450-6    | 6.0           | 100                | CF78-50      | 135            | 50                     | 75                  | 73.4                  | Digital and analog     | 11/02/2031          | Emmett           | —                                                                    |
| **R04**  | Orofino, ID      | SV-450-6    | 6.0           | 120                | CF78-50      | 165            | 35                     | 100                 | 67.4                  | Digital and analog     | 11/02/2031          | Colville         | Antenna on log-crane tower; lock out the crane for tower work (7.11) |
| **R05**  | St. Maries, ID   | SV-450-6    | 6.0           | 60                 | CF12-50      | 80             | 50                     | 45                  | 43.9                  | Digital and analog     | 05/19/2032          | Colville         | —                                                                    |
| **R06**  | Priest River, ID | SV-450-6    | 6.0           | 90                 | CF78-50      | 130            | 30                     | 50                  | 49.4                  | Digital and analog     | 05/19/2032          | Colville         | North of Line A (7.3)                                                |
| **R07**  | Colville, WA     | SV-450-6    | 6.0           | 150                | CF78-50      | 210            | 50                     | 100                 | 70.8                  | Digital and analog     | 08/23/2033          | Colville         | North of Line A (7.3)                                                |
| **R08**  | Omak, WA         | SV-450-3    | 3.0           | 70                 | CF12-50      | 110            | 50                     | 60                  | 36.1                  | Digital and analog     | 08/23/2033          | Colville         | North of Line A (7.3)                                                |
| **R09**  | John Day, OR     | SV-450-3    | 3.0           | 50                 | CF12-50      | 75             | 50                     | 30                  | 29.5                  | Digital and analog     | 02/06/2028          | Emmett           | —                                                                    |
| **R10**  | Lakeview, OR     | SV-450-6    | 6.0           | 110                | CF78-50      | 150            | 50                     | 50                  | 49.5                  | Analog only            | 02/06/2028          | Emmett           | Digital emission pending (7.4)                                       |

1 Antennas and feedlines stay as installed. Measured heights match the licensed heights at all ten sites.

2 Sources: license output, ERP, emissions and expiry, L; antenna gain, M; calculated ERP, C; antenna, height, feedline and length, Phase 1 site data, June 2026.

#### Appendix B. Calculations

Results are carried unrounded and rounded only where shown.

##### B.1 Inputs

**Table B-1. Inputs**

| **Input**                           | **Value**                  | **Where it comes from**                        | **Source** |
|-------------------------------------|----------------------------|------------------------------------------------|------------|
| Duplexer TX loss                    | 1.40 dB                    | Average of 1.38, 1.41 and 1.41 dB, three units | B          |
| Duplexer RX loss                    | 1.40 dB                    | Average of 1.42, 1.36 and 1.42 dB, three units | B          |
| Jumpers                             | 2 × 0.15 dB                | TS-000 5.3                                     | R          |
| Arrestor                            | 0.1 dB                     | Lodestar cut sheet                             | M          |
| Feedline at 450 MHz                 | 1.50 or 0.82 dB per 100 ft | Cabrillo cut sheet, CF12-50 or CF78-50         | M          |
| Antenna gain                        | 3.0 or 6.0 dBd             | Sierra Vale cut sheet, SV-450-3 or SV-450-6    | M          |
| Repeater standby current            | 0.90 A                     | Average of 0.88 and 0.92 A                     | B          |
| Repeater current at 40 W            | 9.4 A                      | Average of 9.3 and 9.5 A                       | B          |
| NG-20 current                       | 0.6 A                      | Both units 0.6 A                               | B          |
| Battery temperature factor at 10 °C | 0.90                       | Granite Volt cut sheet                         | M          |
| Charger efficiency                  | 88%                        | Corliss cut sheet, CP-1225R                    | M          |

##### B.2 Power setting and alarm watts, worked through for R01 Emmett

**Table B-2. R01 Emmett: SV-450-6, 105 ft of CF12-50, licensed 50 W output and 60 W ERP**

| **Step**                     | **Working**                                     | **Result**      |
|------------------------------|-------------------------------------------------|-----------------|
| Feedline loss                | 105 ft × 1.50 dB ÷ 100 ft                       | 1.575 dB        |
| Total loss                   | 1.40 + (2 × 0.15) + 0.1 + 1.575                 | 3.375 dB        |
| Net gain                     | 6.0 − 3.375                                     | 2.625 dBd       |
| Limit 1: licensed ERP        | 60 W ÷ 10^(2.625 ÷ 10) = 60 ÷ 1.830             | 32.8 W, so 32 W |
| Limit 2: licensed output     | From the license                                | 50 W            |
| Limit 3: 80% of rated output | 0.80 × 50 W                                     | 40 W            |
| Power setting                | Lowest of 32, 50 and 40 W                       | 32 W            |
| Calculated ERP               | 32 W × 1.830                                    | 58.6 W          |
| Check, one watt higher       | 33 W × 1.830 = 60.4 W, above the licensed 60 W  | 32 W stands     |
| Acceptance minimum           | 32 W × 10^(−0.5 ÷ 10)                           | 28.5 W          |
| Forward low, Minor           | 32 W × 10^(−1.0 ÷ 10)                           | 25.4 W          |
| Forward low, Major           | 32 W × 10^(−3.0 ÷ 10)                           | 16.0 W          |
| Reflected high, Minor        | 32 W × \[(1.5 − 1) ÷ (1.5 + 1)\]² = 32 × 0.0400 | 1.3 W           |

… (the rest is in the original file)
