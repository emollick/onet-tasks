# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-07\_hardware\_repair\_replacement.docx

[Open the file](inputs/IT-07_hardware_repair_replacement.docx) · Word document, 38 KB

#### IT-07 Hardware Repair and Replacement

Covers servers, storage and UPS units at HQ and the five terminals. Reviews are in February, May, August and November. Each one covers the three full months before it. Owner: Melissa Willis, IT Manager.

##### 1. Decisions

| Decision | Meaning                                                                              |
|----------|--------------------------------------------------------------------------------------|
| OK       | Nothing to do.                                                                       |
| Watch    | No work now. Name what to look at next time.                                         |
| Repair   | Fit a part, or clean or service the unit. Includes warranty parts and UPS batteries. |
| Replace  | Retire the whole unit and buy a new one.                                             |

| Priority | Use it when                                                                                  |
|----------|----------------------------------------------------------------------------------------------|
| P1       | A part has failed or is reporting faults now. Open the case or place the order the same day. |
| P2       | Will go past a limit in this standard before the end of the next review month.               |
| P3       | Everything else. Next site visit.                                                            |

##### 2. Who pays

- Under warranty: open a Dell case. Buy nothing.

- SSDs worn out by normal writes are not a warranty fault. Dell replaces an SSD that fails or reports a SMART failure, but we buy the ones that reach the wear limit.

- Out of warranty: we buy the part, if it passes section 3.

- Take a part from the shelf if we have one, and order another to bring the shelf back to its minimum.

##### 3. Repair or replace

Add the price of the parts we have to buy now to what we spent on parts for that unit in the 12 months before the review. If the sum is more than 40% of the price of a replacement unit, replace it. Use current reseller prices before tax. Age alone is not a reason to replace a server. That belongs in the yearly refresh plan.

If a server has a retire date less than 6 months away, spend money only on faults that put data at risk (drives, memory, RAID battery). For lost redundancy, mark it Watch and run it to the retire date.

##### 4. Limits

"By the next review" means by the last day of the next review month. Project with a straight line.

| Part         | Replace it when                                                                                                                                                                                                | Watch it when                                                   |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Hard drive   | Predictive failure is flagged, or uncorrected errors rose in each of the last two monthly readings, or grown defects rose by 50 or more in the review period.                                                  | More than 20 grown defects, steady.                             |
| SSD          | Predictive failure is flagged, or life remaining is 10% or less now or by the next review (line through the monthly readings in the drive file).                                                               | Life remaining under 30%.                                       |
| Memory       | Correctable errors on two or more days in the review period. First swap the module with another slot. If the errors follow the module, replace the module. If they stay with the slot, it is the system board. | Errors on one day only.                                         |
| Power supply | It reports failed. "Power input lost" is the feed, not the supply. Check the UPS or street power at that time.                                                                                                 | \-                                                              |
| Fan          | Below the critical RPM threshold.                                                                                                                                                                              | Below the warning threshold only.                               |
| Cooling      | CPU peak up 10 C or more over the period with inlet air within 3 C: airflow is blocked. Clean the filter and heat sink before ordering parts. Filter media is on the shelf.                                    | \-                                                              |
| UPS battery  | Self-test failed, or runtime is below the required minutes now or by the next review (line through the last three tests), or the battery will be 5 years old by the next review.                               | Battery over 4 years old, or runtime down because load went up. |
| UPS unit     | It logs charger or output faults, or a battery under 24 months old misses a battery limit. A new battery will not fix it, so replace the unit. Also replace any unit over 10 years old that needs parts.       | \-                                                              |

## Riverbluff\_quote\_RQ-26-0793.pdf

[Open the file](inputs/Riverbluff_quote_RQ-26-0793.pdf) · PDF, 4 KB

```
Riverbluff Technology Supply
Memphis, TN
Quote RQ-26-0793, 6 August 2026. Prices good through 15 September 2026.
To: Loosahatchie River Terminals, LLC, attn. Sanjay Reyes. From: Lars Kowalski, account rep.
Parts
Part no.
Description
Fits
Each
Lead time
RB-HD8N-35
8TB 7.2K NL-SAS 3.5in drive, PowerEdge carrier
R740xd
$412.00
2 business days
RB-HD8S-35
8TB 7.2K SATA 3.5in drive, PowerEdge carrier
R540
$244.00
2 business days
RB-HD1N-35
1TB 7.2K NL-SAS 3.5in drive, PowerEdge carrier
R340, R350
$268.00
2 business days
RB-HD12-25
1.2TB 10K SAS 2.5in drive, PowerEdge carrier
R440
$236.00
3 business days
RB-SS19-ME4
1.92TB SAS SSD, PowerVault ME4 carrier
ME4024
$1,420.00
7 business days
RB-PS350-R3
Power supply 350W hot-plug
R340
$214.00
3 business days
RB-PS550-R4
Power supply 550W hot-plug
R440, R540
$231.00
3 business days
RB-FAN-R3
Fan assembly
R340
$64.00
3 business days
RB-MB-R340
System board, refurbished, 90-day warranty
R340
$742.00
8 business days
RB-MEM32-R
32GB RDIMM DDR4-3200
R650
$338.00
2 business days
APCRBC133
Battery cartridge RBC133
SMT1500RM2U
$265.00
3 business days
APCRBC43
Battery cartridge RBC43
SMT3000RM2U
$465.00
3 business days
Complete units
Part no.
Description
Fits
Each
Lead time
RB-UPS15-2U
Smart-UPS SMT1500RM2UC, 2U, batteries and
rail kit included
Replaces
SMT1500RM2U
$1,215.00
5 business days
RB-UPS30-2U
Smart-UPS SMT3000RM2UC, 2U, batteries and
rail kit included
Replaces
SMT3000RM2U
$2,240.00
5 business days
RB-R360-LRT
PowerEdge R360, 32GB, 4 x 1TB NL-SAS, dual
power supply, rails, 5-yr ProSupport NBD
Replaces R340
$3,980.00
10 business
days
RB-R760-LRT
PowerEdge R760xd2, 12 x 8TB NL-SAS, dual
power supply, rails, 5-yr ProSupport
Replaces R740xd
$16,900.00
20 business
days
RB-R560-LRT
PowerEdge R560, 8 x 8TB SATA, dual power
supply, rails, 5-yr ProSupport
Replaces R540
$9,350.00
15 business
days
RB-ME5-LRT
PowerVault ME5024, 24 x 1.92TB SAS SSD, dual
controller, 5-yr ProSupport
Replaces ME4024
$44,800.00
25 business
days
Prices are each, delivered to HQ or any of the five terminals, before tax. Lead times run from the day we receive the PO. Hard
drives are new with a one-year warranty. We take old UPS units and batteries back for recycling at no charge with a like purchase.
```

## drive\_health\_2026-02\_to\_07.csv

[Open the file](inputs/drive_health_2026-02_to_07.csv) · CSV table, 25 KB

| reading\_date | host | slot | serial | type | capacity | power\_on\_hours | grown\_defects | uncorrected\_errors | predictive\_failure | ssd\_life\_remaining\_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-28 | LRT-VH01 | 0 | PHB2NK07 | M.2 SSD | 480GB | 34686 | 0 | 0 | N | 91 |
| 2026-02-28 | LRT-VH01 | 1 | PHALNAJC | M.2 SSD | 480GB | 34688 | 0 | 0 | N | 91 |
| 2026-02-28 | LRT-VH02 | 0 | PHTAYXP1 | M.2 SSD | 480GB | 34586 | 0 | 0 | N | 90 |
| 2026-02-28 | LRT-VH02 | 1 | PHP2VP8Y | M.2 SSD | 480GB | 34676 | 0 | 0 | N | 90 |
| 2026-02-28 | LRT-VH03 | 0 | PHGC5YA7 | M.2 SSD | 480GB | 34623 | 0 | 0 | N | 92 |
| 2026-02-28 | LRT-VH03 | 1 | PHTM100G | M.2 SSD | 480GB | 34703 | 0 | 0 | N | 92 |
| 2026-02-28 | LRT-SAN01 | 0 | S4A0YKHN | SAS SSD | 1.92TB | 52660 | 0 | 0 | N | 19 |
| 2026-02-28 | LRT-SAN01 | 1 | S4CZJCLR | SAS SSD | 1.92TB | 52642 | 0 | 0 | N | 18 |
| 2026-02-28 | LRT-SAN01 | 2 | S4C4PECY | SAS SSD | 1.92TB | 52672 | 0 | 0 | N | 20 |
| 2026-02-28 | LRT-SAN01 | 3 | S4RVJ33V | SAS SSD | 1.92TB | 52587 | 0 | 0 | N | 19 |
| 2026-02-28 | LRT-SAN01 | 4 | S4BBMXKZ | SAS SSD | 1.92TB | 52601 | 0 | 0 | N | 72 |
| 2026-02-28 | LRT-SAN01 | 5 | S4W1ZJ3F | SAS SSD | 1.92TB | 52620 | 0 | 0 | N | 71 |
| 2026-02-28 | LRT-SAN01 | 6 | S49FCD26 | SAS SSD | 1.92TB | 52610 | 0 | 0 | N | 70 |
| 2026-02-28 | LRT-SAN01 | 7 | S4EJ1XBB | SAS SSD | 1.92TB | 52583 | 0 | 0 | N | 71 |
| 2026-02-28 | LRT-SAN01 | 8 | S4AMVMR7 | SAS SSD | 1.92TB | 52586 | 0 | 0 | N | 71 |
| 2026-02-28 | LRT-SAN01 | 9 | S45YL11F | SAS SSD | 1.92TB | 52679 | 0 | 0 | N | 70 |
| 2026-02-28 | LRT-SAN01 | 10 | S48BJ5R8 | SAS SSD | 1.92TB | 52655 | 0 | 0 | N | 71 |
| 2026-02-28 | LRT-SAN01 | 11 | S4DJH5NT | SAS SSD | 1.92TB | 52616 | 0 | 0 | N | 70 |
| 2026-02-28 | LRT-SAN01 | 12 | S45PBVFG | SAS SSD | 1.92TB | 52634 | 0 | 0 | N | 72 |
| 2026-02-28 | LRT-SAN01 | 13 | S4F03X2G | SAS SSD | 1.92TB | 52643 | 0 | 0 | N | 73 |
| 2026-02-28 | LRT-SAN01 | 14 | S41BVZTG | SAS SSD | 1.92TB | 52666 | 0 | 0 | N | 72 |
| 2026-02-28 | LRT-SAN01 | 15 | S4NE8FJ7 | SAS SSD | 1.92TB | 52633 | 0 | 0 | N | 73 |
| 2026-02-28 | LRT-SAN01 | 16 | S4V0WY9P | SAS SSD | 1.92TB | 52648 | 0 | 0 | N | 71 |
| 2026-02-28 | LRT-SAN01 | 17 | S4D6XEKW | SAS SSD | 1.92TB | 52647 | 0 | 0 | N | 72 |
| 2026-02-28 | LRT-SAN01 | 18 | S40RB0WK | SAS SSD | 1.92TB | 52679 | 0 | 0 | N | 71 |
| 2026-02-28 | LRT-SAN01 | 19 | S4HFWCMJ | SAS SSD | 1.92TB | 52611 | 0 | 0 | N | 70 |
| 2026-02-28 | LRT-SAN01 | 20 | S4HYWXL3 | SAS SSD | 1.92TB | 52640 | 0 | 0 | N | 73 |
| 2026-02-28 | LRT-SAN01 | 21 | S4RRJPK3 | SAS SSD | 1.92TB | 52588 | 0 | 0 | N | 72 |
| 2026-02-28 | LRT-SAN01 | 22 | S4W4ZBC9 | SAS SSD | 1.92TB | 52548 | 0 | 0 | N | 99 |
| 2026-02-28 | LRT-SAN01 | 23 | S4Y1CNRR | SAS SSD | 1.92TB | 52669 | 0 | 0 | N | 99 |
| 2026-02-28 | LRT-BK01 | 0 | ZAZJEF02 | NL-SAS | 8TB | 50115 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 1 | ZA7MZ01A | NL-SAS | 8TB | 50038 | 2 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 2 | ZAB8F8FE | NL-SAS | 8TB | 2287 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 3 | ZA7G3DJ1 | NL-SAS | 8TB | 50151 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 4 | ZADK812H | NL-SAS | 8TB | 50124 | 3 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 5 | ZAP05CZ8 | NL-SAS | 8TB | 50086 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 6 | ZAKW9RX7 | NL-SAS | 8TB | 50056 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 7 | ZA02GELR | NL-SAS | 8TB | 50162 | 38 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 8 | ZA3FHKBG | NL-SAS | 8TB | 50160 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 9 | ZA99ZK1G | NL-SAS | 8TB | 50117 | 2 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 10 | ZACFM83B | NL-SAS | 8TB | 50091 | 0 | 0 | N |   |
| 2026-02-28 | LRT-BK01 | 11 | ZAAXF1AH | NL-SAS | 8TB | 50153 | 2 | 0 | N |   |
| 2026-02-28 | LRT-DC01 | 0 | WF03VRMJ | SAS10K | 1.2TB | 67339 | 5 | 0 | N |   |
| 2026-02-28 | LRT-DC01 | 1 | WFAT4WJ2 | SAS10K | 1.2TB | 67417 | 0 | 0 | N |   |
| 2026-02-28 | LRT-DC01 | 2 | WFTW4JFX | SAS10K | 1.2TB | 67411 | 11 | 0 | N |   |
| 2026-02-28 | LRT-DC01 | 3 | WFJHL1VL | SAS10K | 1.2TB | 67360 | 2 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 0 | VR92X9J5 | SATA | 8TB | 37589 | 0 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 1 | VR11F746 | SATA | 8TB | 37575 | 0 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 2 | VR34HG3Y | SATA | 8TB | 37586 | 12 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 3 | VR85BJ9X | SATA | 8TB | 37686 | 0 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 4 | VRL7KBH5 | SATA | 8TB | 37694 | 0 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 5 | VR58TKR3 | SATA | 8TB | 37605 | 2 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 6 | VRYF47BL | SATA | 8TB | 37698 | 8 | 0 | N |   |
| 2026-02-28 | LRT-NVR01 | 7 | VRZ3WXHJ | SATA | 8TB | 37577 | 0 | 0 | N |   |
| 2026-02-28 | EDG-PI | 0 | ZAMRHV7B | NL-SAS | 1TB | 24382 | 0 | 0 | N |   |
| 2026-02-28 | EDG-PI | 1 | ZAE6Z8NK | NL-SAS | 1TB | 24459 | 3 | 0 | N |   |
| 2026-02-28 | EDG-PI | 2 | ZAKNP1PJ | NL-SAS | 1TB | 24361 | 0 | 0 | N |   |
| 2026-02-28 | EDG-PI | 3 | ZA9YDWJK | NL-SAS | 1TB | 24443 | 1 | 0 | N |   |
| 2026-02-28 | EDG-WM | 0 | ZABD260V | NL-SAS | 1TB | 46854 | 4 | 0 | N |   |

… (385 more rows in the original file)

## hardware\_events\_2026-05\_to\_07.csv

[Open the file](inputs/hardware_events_2026-05_to_07.csv) · CSV table, 36 KB

| event\_no | local\_time | host | source | severity | message |
|---|---|---|---|---|---|
| 118204 | 2026-05-01 00:05:00 | LRT-VH01 | iDRAC | Critical | Power supply redundancy is lost. |
| 118205 | 2026-05-02 01:00:04 | LRT-SAN01 | ME4 | Informational | A disk group scrub was started. (disk group: dg01) |
| 118206 | 2026-05-02 01:00:04 | LRT-SAN01 | ME4 | Informational | A disk group scrub was started. (disk group: dg02) |
| 118207 | 2026-05-02 04:10:04 | LRT-SAN01 | ME4 | Informational | A disk group scrub completed, no errors found. (disk group: dg01) |
| 118208 | 2026-05-02 15:06:04 | LRT-SAN01 | ME4 | Informational | A disk group scrub completed, no errors found. (disk group: dg02) |
| 118209 | 2026-05-03 02:10:44 | LRT-NVR01 | iDRAC | Warning | Predictive failure reported for Disk 2 in Backplane 1 of RAID Controller in Slot 4. |
| 118210 | 2026-05-04 02:00:09 | UPS-HQ-A | APC NMC | Informational | UPS: Passed a self-test. |
| 118211 | 2026-05-05 02:01:13 | UPS-HQ-B | APC NMC | Informational | UPS: Passed a self-test. |
| 118212 | 2026-05-06 02:02:14 | UPS-PI | APC NMC | Informational | UPS: Passed a self-test. |
| 118213 | 2026-05-07 02:03:12 | UPS-WM | APC NMC | Informational | UPS: Passed a self-test. |
| 118214 | 2026-05-08 02:04:10 | UPS-HE | APC NMC | Informational | UPS: Passed a self-test. |
| 118215 | 2026-05-08 10:16:20 | LRT-VH01 | iDRAC | Critical | Power supply 1 is absent. |
| 118216 | 2026-05-08 10:17:55 | LRT-VH01 | iDRAC | Informational | Power supply 1 is present. |
| 118217 | 2026-05-08 10:18:01 | LRT-VH01 | iDRAC | Informational | Power supply 1 is operating normally. |
| 118218 | 2026-05-08 10:18:02 | LRT-VH01 | iDRAC | Informational | The power supplies are redundant. |
| 118219 | 2026-05-09 02:05:09 | UPS-RO | APC NMC | Informational | UPS: Passed a self-test. |
| 118220 | 2026-05-09 03:00:00 | LRT-BK01 | iDRAC | Informational | The patrol read operation started. |
| 118221 | 2026-05-09 03:00:07 | LRT-DC01 | iDRAC | Informational | The patrol read operation started. |
| 118222 | 2026-05-09 03:00:14 | LRT-NVR01 | iDRAC | Informational | The patrol read operation started. |
| 118223 | 2026-05-09 03:00:21 | EDG-PI | iDRAC | Informational | The patrol read operation started. |
| 118224 | 2026-05-09 03:00:28 | EDG-WM | iDRAC | Informational | The patrol read operation started. |
| 118225 | 2026-05-09 03:00:35 | EDG-HE | iDRAC | Informational | The patrol read operation started. |
| 118226 | 2026-05-09 03:00:42 | EDG-RO | iDRAC | Informational | The patrol read operation started. |
| 118227 | 2026-05-09 03:00:49 | EDG-OS | iDRAC | Informational | The patrol read operation started. |
| 118228 | 2026-05-09 07:15:10 | EDG-HE | iDRAC | Informational | The patrol read operation completed. |
| 118229 | 2026-05-09 07:28:21 | EDG-RO | iDRAC | Informational | The patrol read operation completed. |
| 118230 | 2026-05-09 07:29:08 | EDG-PI | iDRAC | Informational | The patrol read operation completed. |
| 118231 | 2026-05-09 07:29:15 | EDG-WM | iDRAC | Informational | The patrol read operation completed. |
| 118232 | 2026-05-09 07:43:16 | EDG-OS | iDRAC | Informational | The patrol read operation completed. |
| 118233 | 2026-05-09 08:27:23 | LRT-DC01 | iDRAC | Informational | The patrol read operation completed. |
| 118234 | 2026-05-09 14:30:28 | UPS-HE | APC NMC | Warning | UPS: Switched to battery power in response to loss of input power. |
| 118235 | 2026-05-09 14:30:28 | EDG-HE | iDRAC | Critical | The power input for power supply 1 is lost. |
| 118236 | 2026-05-09 14:30:29 | EDG-HE | iDRAC | Critical | Power supply redundancy is lost. |
| 118237 | 2026-05-09 14:31:36 | EDG-HE | iDRAC | Informational | The input power for power supply 1 has been restored. |
| 118238 | 2026-05-09 14:31:37 | UPS-HE | APC NMC | Informational | UPS: No longer on battery power. |
| 118239 | 2026-05-09 14:31:37 | EDG-HE | iDRAC | Informational | The power supplies are redundant. |
| 118240 | 2026-05-10 02:06:10 | UPS-OS | APC NMC | Informational | UPS: Passed a self-test. |
| 118241 | 2026-05-10 06:44:33 | LRT-NVR01 | iDRAC | Informational | The patrol read operation completed. |
| 118242 | 2026-05-10 10:34:07 | LRT-BK01 | iDRAC | Informational | The patrol read operation completed. |
| 118243 | 2026-05-11 04:40:19 | EDG-WM | iDRAC | Warning | An unrecoverable disk media error occurred on Disk 3 in Backplane 1 of RAID Controller in Slot 1. |
| 118244 | 2026-05-12 06:11:03 | UPS-RO | APC NMC | Warning | UPS: Compensating for a low input voltage. |
| 118245 | 2026-05-12 06:12:19 | UPS-RO | APC NMC | Informational | UPS: No longer compensating for a low input voltage. |
| 118246 | 2026-05-14 03:22:41 | LRT-VH02 | iDRAC | Warning | Correctable memory error rate exceeded for DIMM\_A5. |
| 118247 | 2026-05-16 08:31:05 | LRT-NVR01 | iDRAC | Critical | Disk 2 in Backplane 1 of RAID Controller in Slot 4 is removed. |
| 118248 | 2026-05-16 08:33:45 | LRT-NVR01 | iDRAC | Informational | Disk 2 in Backplane 1 of RAID Controller in Slot 4 is inserted. |
| 118249 | 2026-05-16 08:34:00 | LRT-NVR01 | iDRAC | Informational | Virtual Disk 1 rebuild has started. |
| 118250 | 2026-05-16 23:04:09 | LRT-BK01 | iDRAC | Warning | An unrecoverable disk media error occurred on Disk 9 in Backplane 1 of RAID Controller in Slot 6. |
| 118251 | 2026-05-17 03:43:05 | LRT-NVR01 | iDRAC | Informational | Virtual Disk 1 rebuild has completed. |
| 118252 | 2026-05-17 11:02:44 | UPS-HE | APC NMC | Warning | UPS: Compensating for a low input voltage. |
| 118253 | 2026-05-17 11:03:43 | UPS-HE | APC NMC | Informational | UPS: No longer compensating for a low input voltage. |
| 118254 | 2026-05-18 02:00:08 | UPS-HQ-A | APC NMC | Informational | UPS: Passed a self-test. |
| 118255 | 2026-05-19 02:01:08 | UPS-HQ-B | APC NMC | Informational | UPS: Passed a self-test. |
| 118256 | 2026-05-19 18:26:14 | LRT-VH03 | iDRAC | Warning | Correctable memory error rate exceeded for DIMM\_B2. |
| 118257 | 2026-05-20 02:02:12 | UPS-PI | APC NMC | Informational | UPS: Passed a self-test. |
| 118258 | 2026-05-20 13:40:55 | UPS-WM | APC NMC | Warning | UPS: Compensating for a low input voltage. |
| 118259 | 2026-05-20 13:41:57 | UPS-WM | APC NMC | Informational | UPS: No longer compensating for a low input voltage. |
| 118260 | 2026-05-21 02:03:08 | UPS-WM | APC NMC | Informational | UPS: Passed a self-test. |
| 118261 | 2026-05-22 02:04:14 | UPS-HE | APC NMC | Informational | UPS: Passed a self-test. |
| 118262 | 2026-05-23 02:05:11 | UPS-RO | APC NMC | Informational | UPS: Passed a self-test. |

… (313 more rows in the original file)

## hardware\_register.xlsx

[Open the file](inputs/hardware_register.xlsx) · Excel workbook, 12 KB

**Sheet: Servers and storage**

| Asset no. | Host | Site | Model | Service tag | In service | Warranty ends | Warranty | Role | Drives | Power feeds | Retire date | Purchase cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LT-0412 | LRT-VH01 | HQ (Memphis) | PowerEdge R650 | 7KQ4VX3 | 2022-03-14 | 2027-03-13 | ProSupport 4h | VMware host | 2 x 480GB M.2 SSD (boot) | PS1 UPS-HQ-A / PS2 UPS-HQ-B |   | 11480 |
| LT-0413 | LRT-VH02 | HQ (Memphis) | PowerEdge R650 | 7KQ5VX3 | 2022-03-14 | 2027-03-13 | ProSupport 4h | VMware host | 2 x 480GB M.2 SSD (boot) | PS1 UPS-HQ-A / PS2 UPS-HQ-B |   | 11480 |
| LT-0414 | LRT-VH03 | HQ (Memphis) | PowerEdge R650 | 7KQ6VX3 | 2022-03-14 | 2027-03-13 | ProSupport 4h | VMware host | 2 x 480GB M.2 SSD (boot) | PS1 UPS-HQ-A / PS2 UPS-HQ-B |   | 11480 |
| LT-0377 | LRT-SAN01 | HQ (Memphis) | PowerVault ME4024 | CJ8N2T2 | 2020-02-24 | 2027-02-28 | ProSupport 4h (ext. 2025) | VM storage | 24 x 1.92TB SAS SSD: dg01 RAID 10 slots 0-3 (SCALEDB); dg02 ADAPT slots 4-21; global spares 22-23 | PS1 UPS-HQ-A / PS2 UPS-HQ-B |   | 41250 |
| LT-0381 | LRT-BK01 | HQ (Memphis) | PowerEdge R740xd | 9D3M4Z2 | 2020-06-08 | 2025-06-07 | Expired | Backup repository | 12 x 8TB NL-SAS, RAID 6, slots 0-11 | PS1 UPS-HQ-A / PS2 UPS-HQ-B |   | 13920 |
| LT-0309 | LRT-DC01 | HQ (Memphis) | PowerEdge R440 | 5TR8LN2 | 2018-06-18 | 2023-06-17 | Expired | Domain controller, print | 4 x 1.2TB 10K SAS, RAID 10, slots 0-3 | PS1 UPS-HQ-A / PS2 UPS-HQ-B | 2026-10-30 | 5870 |
| LT-0402 | LRT-NVR01 | HQ (Memphis) | PowerEdge R540 | HW61PD3 | 2021-11-09 | 2024-11-08 | Expired | Camera recording, all sites | 8 x 8TB SATA, RAID 6, slots 0-7 | PS1 UPS-HQ-A / PS2 UPS-HQ-B |   | 8760 |
| LT-0436 | EDG-PI | Presidents Island | PowerEdge R350 | 2FN7QW3 | 2023-05-15 | 2028-05-14 | ProSupport NBD | Scale house / terminal system | 4 x 1TB NL-SAS, RAID 10, slots 0-3 | PS1 wall / PS2 UPS-PI |   | 4310 |
| LT-0388 | EDG-WM | West Memphis | PowerEdge R340 | FZ42K13 | 2020-10-19 | 2025-10-18 | Expired | Scale house / terminal system | 4 x 1TB NL-SAS, RAID 10, slots 0-3 | PS1 wall / PS2 UPS-WM |   | 3645 |
| LT-0389 | EDG-HE | Helena | PowerEdge R340 | FZ43K13 | 2020-10-26 | 2025-10-25 | Expired | Scale house / terminal system | 4 x 1TB NL-SAS, RAID 10, slots 0-3 | PS1 wall / PS2 UPS-HE |   | 3645 |
| LT-0390 | EDG-RO | Rosedale | PowerEdge R340 | FZ44K13 | 2020-11-02 | 2025-11-01 | Expired | Scale house / terminal system | 4 x 1TB NL-SAS, RAID 10, slots 0-3 | PS1 wall / PS2 UPS-RO |   | 3645 |
| LT-0437 | EDG-OS | Osceola | PowerEdge R350 | 2FN8QW3 | 2023-05-22 | 2028-05-21 | ProSupport NBD | Scale house / terminal system | 4 x 1TB NL-SAS, RAID 10, slots 0-3 | PS1 wall / PS2 UPS-OS |   | 4310 |

**Sheet: UPS**

| Asset no. | Unit | Site | Model | Serial no. | In service | Warranty ends | Battery installed | Battery cartridge | Required runtime (min) | Purchase cost |
|---|---|---|---|---|---|---|---|---|---|---|
| LT-0395 | UPS-HQ-A | HQ (Memphis) | Smart-UPS SMT3000RM2U | AS2118224067 | 2021-05-11 | 2024-05-10 | 2023-11-08 | RBC43 | 8 | 1780 |
| LT-0398 | UPS-HQ-B | HQ (Memphis) | Smart-UPS SMT3000RM2U | AS2131240918 | 2021-09-14 | 2024-09-13 | 2021-09-14 | RBC43 | 8 | 1780 |
| LT-0384 | UPS-PI | Presidents Island | Smart-UPS SMT1500RM2U | AS2009113352 | 2020-03-17 | 2023-03-16 | 2023-02-21 | RBC133 | 15 | 845 |
| LT-0391 | UPS-WM | West Memphis | Smart-UPS SMT1500RM2U | AS2036170443 | 2020-10-19 | 2023-10-18 | 2022-01-20 | RBC133 | 15 | 845 |
| LT-0268 | UPS-HE | Helena | Smart-UPS SMT1500RM2U | AS1547261809 | 2016-03-08 | 2019-03-07 | 2025-10-02 | RBC133 | 15 | 720 |
| LT-0392 | UPS-RO | Rosedale | Smart-UPS SMT1500RM2U | AS2036170451 | 2020-11-02 | 2023-11-01 | 2024-03-12 | RBC133 | 15 | 845 |
| LT-0438 | UPS-OS | Osceola | Smart-UPS SMT1500RM2U | AS2248191276 | 2023-05-22 | 2026-05-21 | 2023-05-22 | RBC133 | 15 | 965 |

**Sheet: Parts fitted**

| Date | Host / unit | Part | Qty | Cost | Paid by |
|---|---|---|---|---|---|
| 2022-01-20 | UPS-WM | RBC133 battery cartridge | 1 | 214 | Us |
| 2023-02-21 | UPS-PI | RBC133 battery cartridge | 1 | 221 | Us |
| 2023-11-08 | UPS-HQ-A | RBC43 battery cartridge | 1 | 418 | Us |
| 2024-03-12 | UPS-RO | RBC133 battery cartridge | 1 | 235 | Us |
| 2024-06-11 | EDG-WM | Fan assembly | 1 | 58 | Us |
| 2024-09-24 | LRT-BK01 | 8TB NL-SAS drive, slot 11 | 1 | 0 | Dell warranty |
| 2025-10-02 | UPS-HE | RBC133 battery cartridge | 1 | 248 | Us |
| 2025-11-18 | LRT-BK01 | 8TB NL-SAS drive, slot 2 | 1 | 389 | Us |
| 2026-01-13 | EDG-WM | 1TB NL-SAS drive, slot 2 | 1 | 268 | Us |
| 2026-02-19 | EDG-WM | System board, R340 | 1 | 742 | Us |
| 2026-05-08 | LRT-VH01 | Power supply 800W, PS1 | 1 | 0 | Dell warranty |
| 2026-05-16 | LRT-NVR01 | 8TB SATA drive, slot 2 | 1 | 244 | Us |

**Sheet: Maintenance notes**

| Date | Host / unit | By | Note |
|---|---|---|---|
| 2025-08-07 | EDG-RO | JW | Annual clean. Front filter matted with rice dust, heat sink packed. CPU peak went from 80 to 61 C same day. |
| 2025-08-12 | EDG-HE | JW | Annual clean. Light dust. |
| 2026-01-13 | EDG-WM | JW | Slot 2 drive failed outright, replaced. Rebuild 3 h. |
| 2026-02-19 | EDG-WM | JW | Board replaced after no-POST. Scale house on paper tickets 2 days waiting for the part. |
| 2026-05-08 | LRT-VH01 | SR | Dell tech swapped PS1. Case closed. |
| 2026-05-16 | LRT-NVR01 | SR | Slot 2 replaced per May review. Rebuild clean. |
| 2026-05-28 | EDG-WM | JW | Annual clean. Filter changed. |
| 2026-06-04 | EDG-PI | JW | Annual clean, filter changed. Done hot, no outage. |
| 2026-06-20 | LRT-VH02 | SR | Maintenance night. Swapped DIMM A5 and DIMM B5 (32GB each) because of the A5 errors. Module that was in A5, s/n 35C1A7E2, is now in B5. Event log cleared, memory test passed. |
| 2026-06-20 | LRT-VH01 / VH03 | SR | BIOS updates. |
| 2026-07-01 | UPS-OS | JW | New dock camera switch and two PoE injectors plugged into UPS-OS. About 120 W more. |
| 2026-07-20 | EDG-HE | JW | Server was down about 10 min Saturday night. Street power was out 14 min and the UPS quit first. Server and data OK after restart. |
| 2026-07-30 | UPS-HE | JW | S. Ruiz says the UPS clicks off and back on by itself. Reseated battery connector and input cord on the 24th. It did it again on the 29th. |

**Sheet: Shelf spares**

| Part | Fits | On hand | Minimum |
|---|---|---|---|
| 8TB NL-SAS drive | LRT-BK01 | 1 | 1 |
| Power supply 800W | R650 hosts | 1 | 1 |
| 10Gb SFP+ optic | HQ switches | 4 | 2 |
| Filter media, R340/R350 bezel | EDG servers | 6 | 4 |

## hardware\_review\_2026-05.xlsx

[Open the file](inputs/hardware_review_2026-05.xlsx) · Excel workbook, 12 KB

**Sheet: Review**

| Hardware review, May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Period 1 Feb to 30 Apr 2026. Prepared 7 May 2026, S. Reyes. Next review August 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset no. | Host / unit | Site | Model | In service | Warranty ends | Last review | Findings | Decision | Action | Paid by | Cost to us | Priority | Do by |
| LT-0412 | LRT-VH01 | HQ (Memphis) | PowerEdge R650 | 2022-03-14 | 2027-03-13 | OK | PS1 failed 30 Apr. Running on PS2 only. Drives 90% life. | Repair | Dell to replace PS1 | Dell warranty | 0 | P1 | 2026-05-08 |
| LT-0413 | LRT-VH02 | HQ (Memphis) | PowerEdge R650 | 2022-03-14 | 2027-03-13 | OK | One correctable memory error, DIMM\_A5, 22 Apr. Nothing before it. Drives 90% life. | Watch | Recheck in August. Swap with B5 if it comes back. | - | 0 |   |   |
| LT-0414 | LRT-VH03 | HQ (Memphis) | PowerEdge R650 | 2022-03-14 | 2027-03-13 | OK | No hardware events. Drives 92% life. | OK |   | - | 0 |   |   |
| LT-0377 | LRT-SAN01 | HQ (Memphis) | PowerVault ME4024 | 2020-02-24 | 2027-02-28 | Watch | dg01 SSDs (slots 0-3) at 16-17% life, losing about 1.2 points a month. About 12% by 31 Aug, so above 10% until then. dg02 69-72%. | Watch | Plot dg01 wear again in August | - | 0 |   |   |
| LT-0381 | LRT-BK01 | HQ (Memphis) | PowerEdge R740xd | 2020-06-08 | 2025-06-07 | Watch | Slot 7 has 38 grown defects, no change since February, no uncorrected errors. Others clean. | Watch | Recheck slot 7 | - | 0 |   |   |
| LT-0309 | LRT-DC01 | HQ (Memphis) | PowerEdge R440 | 2018-06-18 | 2023-06-17 | OK | No hardware events. Drives clean. | OK |   | - | 0 |   |   |
| LT-0402 | LRT-NVR01 | HQ (Memphis) | PowerEdge R540 | 2021-11-09 | 2024-11-08 | OK | Slot 2 predictive failure 24 Apr. Grown defects 12 to 104 since February, 4 uncorrected errors. Cost test: \$244 is 3% of replacement. | Repair | Replace slot 2, 8TB SATA | Us | 244 | P1 | 2026-05-18 |
| LT-0436 | EDG-PI | Presidents Island | PowerEdge R350 | 2023-05-15 | 2028-05-14 | OK | No hardware events. Temps flat. | OK |   | - | 0 |   |   |
| LT-0388 | EDG-WM | West Memphis | PowerEdge R340 | 2020-10-19 | 2025-10-18 | OK | Clean since the new board in February. Drives clean. | OK |   | - | 0 |   |   |
| LT-0389 | EDG-HE | Helena | PowerEdge R340 | 2020-10-26 | 2025-10-25 | OK | No hardware events. Temps flat. | OK |   | - | 0 |   |   |
| LT-0390 | EDG-RO | Rosedale | PowerEdge R340 | 2020-11-02 | 2025-11-01 | OK | CPU peak 61-62 C. Temps flat. | OK |   | - | 0 |   |   |
| LT-0437 | EDG-OS | Osceola | PowerEdge R350 | 2023-05-22 | 2028-05-21 | OK | No hardware events. Temps flat. | OK |   | - | 0 |   |   |
| LT-0395 | UPS-HQ-A | HQ (Memphis) | Smart-UPS SMT3000RM2U | 2021-05-11 | 2024-05-10 | OK | 13.0 min at 1,160 W. Needs 8. | OK |   | - | 0 |   |   |
| LT-0398 | UPS-HQ-B | HQ (Memphis) | Smart-UPS SMT3000RM2U | 2021-09-14 | 2024-09-13 | Watch | 9.1 min at 1,140 W, down from 10.4 in October. Line gives 8.1 at 31 Aug, needs 8. Battery is 4 yr 7 mo and turns 5 on 14 Sep. | Watch | Expect to buy RBC43 in August | - | 0 |   |   |
| LT-0384 | UPS-PI | Presidents Island | Smart-UPS SMT1500RM2U | 2020-03-17 | 2023-03-16 | OK | 37.6 min at 268 W. Needs 15. | OK |   | - | 0 |   |   |
| LT-0391 | UPS-WM | West Memphis | Smart-UPS SMT1500RM2U | 2020-10-19 | 2023-10-18 | Watch | 26.6 min at 309 W. Needs 15. Battery 4 yr 3 mo. | Watch | Battery age | - | 0 |   |   |
| LT-0268 | UPS-HE | Helena | Smart-UPS SMT1500RM2U | 2016-03-08 | 2019-03-07 | OK | 27.0 min at 292 W, down from 37.2 when the battery was new in October. Still above 15. Too fast a drop for a 6-month-old battery. | Watch | Look at charger and output events in August | - | 0 |   |   |
| LT-0392 | UPS-RO | Rosedale | Smart-UPS SMT1500RM2U | 2020-11-02 | 2023-11-01 | OK | 36.5 min at 288 W. Needs 15. | OK |   | - | 0 |   |   |
| LT-0438 | UPS-OS | Osceola | Smart-UPS SMT1500RM2U | 2023-05-22 | 2026-05-21 | OK | 41.6 min at 251 W. Needs 15. | OK |   | - | 0 |   |   |

**Sheet: Orders**

| Orders, May 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Riverbluff quote RQ-26-0417. Before tax. |   |   |   |   |   |   |   |   |
| Line | For | Reseller part no. | Description | Qty | Unit price | Total | Lead time | Reason |
| 1 | LRT-NVR01 | RB-HD8S-35 | 8TB 7.2K SATA 3.5in drive, PowerEdge carrier | 1 | 244 | 244 | 2 business days | Slot 2 predictive failure |
|   |   |   |   |   | Total | 244 |   |   |

**Sheet: Warranty cases**

| Warranty cases, May 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Text for each case goes to Dell as written. |   |   |   |   |   |   |   |
| Host / unit | Service tag | Coverage | Fault | Evidence | Already tried | Part requested | Case no. |
| LRT-VH01 | 7KQ4VX3 | ProSupport 4h, to 2027-03-13 | Power supply 1 failed | Event log 30 Apr 06:12 "Power supply 1 failed." and redundancy lost. Same after reseat. | Reseated PS1, swapped power cord, moved to another PDU outlet | Power supply 800W, qty 1 | 208114736 |

## server\_sensors\_weekly.csv

[Open the file](inputs/server_sensors_weekly.csv) · CSV table, 6 KB

| week\_ending | host | inlet\_temp\_c\_avg | cpu\_temp\_c\_avg\_daily\_peak | fan\_rpm\_avg | fan\_rpm\_slowest | power\_w\_avg |
|---|---|---|---|---|---|---|
| 2026-05-03 | LRT-VH01 | 21.6 | 64 | 8880 | 8710 | 517 |
| 2026-05-03 | LRT-VH02 | 21.6 | 64 | 9010 | 8880 | 539 |
| 2026-05-03 | LRT-VH03 | 21.5 | 62 | 8880 | 8730 | 500 |
| 2026-05-03 | LRT-BK01 | 21.7 | 58 | 8070 | 7920 | 415 |
| 2026-05-03 | LRT-DC01 | 22.1 | 52 | 7470 | 7330 | 168 |
| 2026-05-03 | LRT-NVR01 | 21.9 | 55 | 7570 | 7500 | 267 |
| 2026-05-03 | EDG-PI | 23.2 | 58 | 6350 | 6290 | 106 |
| 2026-05-03 | EDG-WM | 23.7 | 60 | 6460 | 6340 | 120 |
| 2026-05-03 | EDG-HE | 23.6 | 60 | 6430 | 6270 | 117 |
| 2026-05-03 | EDG-RO | 25.7 | 62 | 6680 | 6550 | 112 |
| 2026-05-03 | EDG-OS | 23.2 | 60 | 6350 | 6230 | 108 |
| 2026-05-10 | LRT-VH01 | 21.7 | 63 | 8830 | 8750 | 525 |
| 2026-05-10 | LRT-VH02 | 21.4 | 64 | 8870 | 8800 | 534 |
| 2026-05-10 | LRT-VH03 | 21.3 | 62 | 8840 | 8780 | 500 |
| 2026-05-10 | LRT-BK01 | 22.1 | 56 | 8040 | 7980 | 410 |
| 2026-05-10 | LRT-DC01 | 22.0 | 52 | 7330 | 7200 | 163 |
| 2026-05-10 | LRT-NVR01 | 22.1 | 55 | 7640 | 7570 | 267 |
| 2026-05-10 | EDG-PI | 23.1 | 58 | 6290 | 6150 | 107 |
| 2026-05-10 | EDG-WM | 23.9 | 60 | 6600 | 6500 | 122 |
| 2026-05-10 | EDG-HE | 24.3 | 61 | 6420 | 6310 | 113 |
| 2026-05-10 | EDG-RO | 25.4 | 62 | 6560 | 6430 | 116 |
| 2026-05-10 | EDG-OS | 23.2 | 59 | 6400 | 6280 | 101 |
| 2026-05-17 | LRT-VH01 | 21.7 | 63 | 8950 | 8830 | 521 |
| 2026-05-17 | LRT-VH02 | 21.6 | 64 | 9030 | 8860 | 536 |
| 2026-05-17 | LRT-VH03 | 21.7 | 61 | 8870 | 8810 | 501 |
| 2026-05-17 | LRT-BK01 | 22.0 | 57 | 8100 | 7970 | 409 |
| 2026-05-17 | LRT-DC01 | 22.2 | 52 | 7440 | 7300 | 168 |
| 2026-05-17 | LRT-NVR01 | 22.4 | 54 | 7590 | 7450 | 265 |
| 2026-05-17 | EDG-PI | 23.2 | 59 | 6340 | 6210 | 108 |
| 2026-05-17 | EDG-WM | 24.0 | 61 | 6520 | 6370 | 113 |
| 2026-05-17 | EDG-HE | 24.2 | 60 | 6460 | 6370 | 112 |
| 2026-05-17 | EDG-RO | 25.7 | 63 | 6540 | 6410 | 109 |
| 2026-05-17 | EDG-OS | 23.6 | 60 | 6370 | 6250 | 109 |
| 2026-05-24 | LRT-VH01 | 21.7 | 63 | 8960 | 8840 | 524 |
| 2026-05-24 | LRT-VH02 | 21.5 | 64 | 8920 | 8800 | 538 |
| 2026-05-24 | LRT-VH03 | 21.3 | 62 | 8890 | 8780 | 494 |
| 2026-05-24 | LRT-BK01 | 21.9 | 57 | 8170 | 8060 | 416 |
| 2026-05-24 | LRT-DC01 | 22.1 | 52 | 7320 | 7180 | 170 |
| 2026-05-24 | LRT-NVR01 | 22.3 | 54 | 7590 | 7520 | 266 |
| 2026-05-24 | EDG-PI | 23.5 | 59 | 6350 | 6260 | 104 |
| 2026-05-24 | EDG-WM | 24.1 | 60 | 6490 | 6320 | 120 |
| 2026-05-24 | EDG-HE | 24.3 | 60 | 6590 | 6510 | 109 |
| 2026-05-24 | EDG-RO | 25.6 | 64 | 7140 | 7010 | 114 |
| 2026-05-24 | EDG-OS | 23.7 | 59 | 6390 | 6270 | 105 |
| 2026-05-31 | LRT-VH01 | 21.3 | 63 | 8860 | 8770 | 515 |
| 2026-05-31 | LRT-VH02 | 21.7 | 63 | 8950 | 8880 | 530 |
| 2026-05-31 | LRT-VH03 | 21.5 | 63 | 8880 | 8780 | 494 |
| 2026-05-31 | LRT-BK01 | 21.7 | 57 | 8020 | 7860 | 418 |
| 2026-05-31 | LRT-DC01 | 22.3 | 51 | 7340 | 7190 | 164 |
| 2026-05-31 | LRT-NVR01 | 22.4 | 55 | 7550 | 7400 | 270 |
| 2026-05-31 | EDG-PI | 23.9 | 58 | 6370 | 6310 | 107 |
| 2026-05-31 | EDG-WM | 24.4 | 61 | 6540 | 6380 | 117 |
| 2026-05-31 | EDG-HE | 24.8 | 61 | 6570 | 6410 | 114 |
| 2026-05-31 | EDG-RO | 26.0 | 65 | 7620 | 7490 | 116 |
| 2026-05-31 | EDG-OS | 24.2 | 60 | 6310 | 5760 | 107 |
| 2026-06-07 | LRT-VH01 | 21.5 | 63 | 8880 | 8770 | 525 |
| 2026-06-07 | LRT-VH02 | 21.7 | 65 | 8970 | 8900 | 530 |
| 2026-06-07 | LRT-VH03 | 21.2 | 62 | 8930 | 8850 | 501 |
| 2026-06-07 | LRT-BK01 | 21.8 | 57 | 8090 | 7930 | 408 |

… (84 more rows in the original file)

## ups\_runtime\_tests.csv

[Open the file](inputs/ups_runtime_tests.csv) · CSV table, 3 KB

| test\_date | ups | battery\_installed | load\_w | measured\_runtime\_min | new\_battery\_runtime\_at\_load\_min | required\_runtime\_min | self\_test | battery\_temp\_c | tested\_by | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 2024-10-07 | UPS-HE | 2021-06-15 | 288 | 27.9 | 38.8 | 15 | Pass | 25 | JW |   |
| 2024-10-07 | UPS-HQ-A | 2023-11-08 | 1110 | 14.1 | 14.6 | 8 | Pass | 21 | SR |   |
| 2024-10-08 | UPS-HQ-B | 2021-09-14 | 1090 | 12.4 | 14.8 | 8 | Pass | 22 | SR |   |
| 2024-10-09 | UPS-PI | 2023-02-21 | 262 | 41.0 | 42.8 | 15 | Pass | 24 | JW |   |
| 2024-10-09 | UPS-WM | 2022-01-20 | 305 | 31.6 | 36.6 | 15 | Pass | 24 | JW |   |
| 2024-10-10 | UPS-RO | 2024-03-12 | 281 | 39.0 | 39.7 | 15 | Pass | 25 | JW |   |
| 2024-10-14 | UPS-OS | 2023-05-22 | 246 | 44.1 | 45.2 | 15 | Pass | 24 | JW |   |
| 2025-01-06 | UPS-HE | 2021-06-15 | 290 | 26.4 | 38.6 | 15 | Pass | 22 | JW |   |
| 2025-01-07 | UPS-HQ-A | 2023-11-08 | 1120 | 14.0 | 14.4 | 8 | Pass | 21 | SR |   |
| 2025-01-08 | UPS-HQ-B | 2021-09-14 | 1105 | 12.1 | 14.6 | 8 | Pass | 21 | SR |   |
| 2025-01-09 | UPS-PI | 2023-02-21 | 265 | 40.3 | 42.4 | 15 | Pass | 20 | JW |   |
| 2025-01-09 | UPS-WM | 2022-01-20 | 302 | 31.2 | 37.0 | 15 | Pass | 21 | JW |   |
| 2025-01-10 | UPS-RO | 2024-03-12 | 279 | 38.8 | 40.0 | 15 | Pass | 22 | JW |   |
| 2025-01-13 | UPS-OS | 2023-05-22 | 244 | 44.0 | 45.5 | 15 | Pass | 21 | JW |   |
| 2025-04-07 | UPS-HE | 2021-06-15 | 293 | 24.2 | 38.2 | 15 | Pass | 22 | JW |   |
| 2025-04-07 | UPS-HQ-A | 2023-11-08 | 1135 | 13.8 | 14.2 | 8 | Pass | 22 | SR |   |
| 2025-04-08 | UPS-HQ-B | 2021-09-14 | 1110 | 11.6 | 14.6 | 8 | Pass | 22 | SR |   |
| 2025-04-09 | UPS-PI | 2023-02-21 | 260 | 40.2 | 43.1 | 15 | Pass | 22 | JW |   |
| 2025-04-09 | UPS-WM | 2022-01-20 | 308 | 30.1 | 36.3 | 15 | Pass | 24 | JW |   |
| 2025-04-10 | UPS-RO | 2024-03-12 | 284 | 38.1 | 39.3 | 15 | Pass | 22 | JW |   |
| 2025-04-14 | UPS-OS | 2023-05-22 | 249 | 43.2 | 44.8 | 15 | Pass | 23 | JW |   |
| 2025-07-07 | UPS-HE | 2021-06-15 | 291 | 21.8 | 38.4 | 15 | Pass | 26 | JW |   |
| 2025-07-07 | UPS-HQ-A | 2023-11-08 | 1140 | 13.6 | 14.1 | 8 | Pass | 21 | SR |   |
| 2025-07-08 | UPS-HQ-B | 2021-09-14 | 1125 | 11.1 | 14.3 | 8 | Pass | 21 | SR |   |
| 2025-07-09 | UPS-PI | 2023-02-21 | 268 | 39.1 | 42.0 | 15 | Pass | 27 | JW |   |
| 2025-07-09 | UPS-WM | 2022-01-20 | 310 | 29.2 | 36.0 | 15 | Pass | 27 | JW |   |
| 2025-07-10 | UPS-RO | 2024-03-12 | 286 | 37.6 | 39.1 | 15 | Pass | 26 | JW |   |
| 2025-07-14 | UPS-OS | 2023-05-22 | 247 | 43.1 | 45.1 | 15 | Pass | 26 | JW |   |
| 2025-10-06 | UPS-HE | 2025-10-02 | 290 | 37.2 | 38.6 | 15 | Pass | 24 | JW | First test on new battery set |
| 2025-10-07 | UPS-HQ-A | 2023-11-08 | 1150 | 13.4 | 14.0 | 8 | Pass | 21 | SR |   |
| 2025-10-08 | UPS-HQ-B | 2021-09-14 | 1130 | 10.4 | 14.2 | 8 | Pass | 21 | SR |   |
| 2025-10-09 | UPS-PI | 2023-02-21 | 266 | 38.7 | 42.2 | 15 | Pass | 24 | JW |   |
| 2025-10-09 | UPS-WM | 2022-01-20 | 306 | 28.5 | 36.5 | 15 | Pass | 23 | JW |   |
| 2025-10-10 | UPS-RO | 2024-03-12 | 283 | 37.7 | 39.4 | 15 | Pass | 24 | JW |   |
| 2025-10-13 | UPS-OS | 2023-05-22 | 250 | 42.4 | 44.6 | 15 | Pass | 23 | JW |   |
| 2026-01-06 | UPS-HE | 2025-10-02 | 294 | 33.5 | 38.1 | 15 | Pass | 21 | JW |   |
| 2026-01-07 | UPS-HQ-A | 2023-11-08 | 1145 | 13.3 | 14.0 | 8 | Pass | 21 | SR |   |
| 2026-01-08 | UPS-HQ-B | 2021-09-14 | 1130 | 9.8 | 14.2 | 8 | Pass | 21 | SR |   |
| 2026-01-09 | UPS-PI | 2023-02-21 | 270 | 38.0 | 41.7 | 15 | Pass | 20 | JW |   |
| 2026-01-09 | UPS-WM | 2022-01-20 | 311 | 27.4 | 35.9 | 15 | Pass | 20 | JW |   |
| 2026-01-12 | UPS-RO | 2024-03-12 | 285 | 37.2 | 39.2 | 15 | Pass | 22 | JW |   |
| 2026-01-13 | UPS-OS | 2023-05-22 | 248 | 42.2 | 44.9 | 15 | Pass | 21 | JW |   |
| 2026-04-06 | UPS-HE | 2025-10-02 | 292 | 27.0 | 38.3 | 15 | Pass | 23 | JW |   |
| 2026-04-07 | UPS-HQ-A | 2023-11-08 | 1160 | 13.0 | 13.8 | 8 | Pass | 22 | SR |   |
| 2026-04-08 | UPS-HQ-B | 2021-09-14 | 1140 | 9.1 | 14.1 | 8 | Pass | 22 | SR |   |
| 2026-04-09 | UPS-PI | 2023-02-21 | 268 | 37.6 | 42.0 | 15 | Pass | 24 | JW |   |
| 2026-04-09 | UPS-WM | 2022-01-20 | 309 | 26.6 | 36.1 | 15 | Pass | 23 | JW |   |
| 2026-04-10 | UPS-RO | 2024-03-12 | 288 | 36.5 | 38.9 | 15 | Pass | 24 | JW |   |
| 2026-04-13 | UPS-OS | 2023-05-22 | 251 | 41.6 | 44.5 | 15 | Pass | 23 | JW |   |
| 2026-07-06 | UPS-HE | 2025-10-02 | 295 | 11.6 | 37.9 | 15 | Pass | 27 | JW | Case warm to touch at battery end |
| 2026-07-07 | UPS-HQ-A | 2023-11-08 | 1165 | 12.9 | 13.8 | 8 | Pass | 21 | SR |   |
| 2026-07-08 | UPS-HQ-B | 2021-09-14 | 1145 | 8.4 | 14.1 | 8 | Pass | 21 | SR |   |
| 2026-07-09 | UPS-PI | 2023-02-21 | 271 | 36.9 | 41.6 | 15 | Pass | 27 | JW |   |
| 2026-07-09 | UPS-WM | 2022-01-20 | 312 | 25.7 | 35.8 | 15 | Pass | 27 | JW |   |
| 2026-07-10 | UPS-RO | 2024-03-12 | 287 | 36.4 | 39.0 | 15 | Pass | 27 | JW |   |
| 2026-07-13 | UPS-OS | 2023-05-22 | 372 | 26.9 | 29.2 | 15 | Pass | 28 | JW | Load up, see maint. notes 7/1 |
