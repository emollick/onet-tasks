# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B4\_CEMS\_QAQC\_Plan\_Rev5.docx

[Open the file](inputs/B4_CEMS_QAQC_Plan_Rev5.docx) · Word document, 118 KB

**Haystack Valley Foods, Inc.**

**Mapleton Plant, Mapleton, Maine**

**Boiler 4 Continuous Emission Monitoring System**

**Quality Assurance / Quality Control Plan**

**Revision 5, 13 March 2023**

| **Role**    | **Name**                                      | **Signature / date**    |
|-------------|-----------------------------------------------|-------------------------|
| Prepared by | Thuy Stephens, Air Program Engineer           | T. Stephens 13 Mar 2023 |
| Reviewed by | Steven Long, Instrument & Controls Supervisor | S. Long 14 Mar 2023     |
| Approved by | Samuel White, VP Manufacturing                | S. White 16 Mar 2023    |

##### Revision history

| **Rev** | **Date**    | **Change**                                                                      |
|---------|-------------|---------------------------------------------------------------------------------|
| 3       | Aug 2016    | New NOx analyzer (Halden 4200).                                                 |
| 4       | Nov 2019    | DAS replaced. Drift limits moved from analyzer to DAS alarm.                    |
| 5       | 13 Mar 2023 | O2 analyzer replaced. Alternate cal gas route for bad weather added. Editorial. |

#### 1. Purpose and scope

This plan sets out how Haystack Valley Foods (HVF) keeps the Boiler 4 CEMS accurate. It covers NOx, CO and O2. The CEMS is used to show continuous compliance with the boiler’s air emission license. The license requires the plan to meet 40 CFR Part 60, Appendix F, Procedure 1.

#### 2. Responsibilities

| **Role**                           | **Name**       | **Duties**                                                                      |
|------------------------------------|----------------|---------------------------------------------------------------------------------|
| Responsible Official               | Samuel White   | Approves this plan. Certifies quarterly reports.                                |
| Director, Environmental Compliance | Bonnie Snyder  | Owns the license and contact with the Maine DEP.                                |
| CEMS QA Coordinator                | Thuy Stephens  | Maintains this plan. Reviews audits and drift data. Prepares quarterly reports. |
| Instrument & Controls Supervisor   | Steven Long    | Assigns technicians. Approves repairs and purchases.                            |
| CEMS Technician                    | Dylan Morris   | Daily, weekly and quarterly checks. Cylinder gas audits. Keeps the logbook.     |
| Powerhouse Superintendent          | Keith Sorensen | Boiler operation and load for audits.                                           |

#### 3. System description

The CEMS is a dry extractive system. Sample is drawn from the stack through a heated probe and filter, down a heated umbilical to the shelter at grade, dried in a chiller and pumped to three analyzers on a common manifold. A data acquisition system (DAS) polls each analyzer every 10 seconds and computes one-minute and hourly averages. The DAS clock stays on Eastern Standard Time all year.

(picture)

Figure 1. Boiler 4 CEMS flow schematic (DWG B4-CEMS-01 rev C).

| **Channel** | **Manufacturer / model** | **Method**                       | **Installed** | **Analyzer range**       | **Span value** |
|-------------|--------------------------|----------------------------------|---------------|--------------------------|----------------|
| NOx         | Halden 4200              | Chemiluminescence, NO2 converter | 2016          | 0 to 500 ppm, selectable | 400 ppm        |
| CO          | Halden 4800              | Gas filter correlation infrared  | 2014          | 0 to 2,000 ppm           | 1,000 ppm      |
| O2          | Servane 540              | Paramagnetic                     | 2022          | 0 to 25 %                | 25 %           |

| **Tag** | **Description**                                                                                |
|---------|------------------------------------------------------------------------------------------------|
| SV-3    | Solenoid valve, cal gas to the probe. Gas enters upstream of the probe filter. DAS selectable. |
| SV-7    | Solenoid valve, cal gas to the rack manifold. DAS selectable.                                  |
| VG-1    | Vacuum gauge, sample line between chiller and pump.                                            |
| P-1     | Sample pump, diaphragm, 2.0 L/min to the manifold.                                             |

Hourly emissions are calculated by Method 19 on a dry basis:

E = C × K × Fd × 20.9 / (20.9 − %O2)

where E is lb/MMBtu, C is ppmvd, K is 1.194 × 10⁻⁷ for NOx and 7.268 × 10⁻⁸ for CO, and Fd is 9,240 dscf/MMBtu.

#### 4. Calibration gases

Daily checks use a zero gas and a high gas at about 90 percent of span. Cylinder gas audits use separate EPA Protocol cylinders at 20 to 30 percent and 50 to 60 percent of span for NOx and CO, and at 4 to 6 percent and 8 to 12 percent O2. Audit cylinders are not used for daily checks. Return any cylinder below 150 psig. Do not use a cylinder past its expiry date.

#### 5. Analyzer calibration

Calibrate an analyzer at commissioning, after repair, and whenever the daily check calls for it.

> 1\. Put the channel in maintenance in the DAS.
>
> 2\. Select zero gas through SV-7. Wait for a stable reading, at least three minutes. Set zero.
>
> 3\. Select high gas through SV-7. Wait for a stable reading. Set the span coefficient.
>
> 4\. Repeat zero and high gas without adjusting. Both must be within the limits in Section 6.
>
> 5\. Return the channel to service. Record old and new coefficients in the logbook.

#### 6. Daily calibration drift check

##### 6.1 Procedure

The DAS runs the check automatically at about 07:00 each day the boiler operates. It selects zero gas, then high gas, through SV-7 and stores each response before any adjustment. The technician reviews the result by 09:00.

##### 6.2 Limits

| **Channel** | **Drift specification** | **Adjust when drift exceeds (2×)** | **Out of control when drift exceeds (4×)** |
|-------------|-------------------------|------------------------------------|--------------------------------------------|
| NOx         | 5 % of span (20 ppm)    | 40 ppm                             | 80 ppm                                     |
| CO          | 5 % of span (50 ppm)    | 100 ppm                            | 200 ppm                                    |
| O2          | 0.5 % O2                | 1.0 % O2                           | 2.0 % O2                                   |

Drift is the difference between the response and the certified value, at either level.

##### 6.3 Out of control

A channel is out of control from the time of the failed daily check that exceeds the 4× limit until a repeat check is within limits. The DAS alarm marks the channel. The technician enters the period in the logbook and the QA Coordinator includes it in the quarterly report.

#### 7. Accuracy audits

##### 7.1 Schedule

Audit each channel once in every calendar quarter, at any time in the quarter that suits operations. A relative accuracy test audit (RATA) is done once each calendar year. A cylinder gas audit (CGA) is done in each of the other quarters. Arrange the RATA around the summer shutdown.

##### 7.2 Cylinder gas audit procedure

> 1\. Tell the control room. Put the CEMS in QA mode in the DAS.
>
> 2\. Connect the audit cylinders. Purge the regulators three times.
>
> 3\. Select SV-3 and set the regulator for a small overflow at the probe. Where the probe platform or cal line cannot be used because of weather, select SV-7 instead.
>
> 4\. Introduce the low NO/CO gas, wait for a stable reading, and record it on form QA-4. Repeat with the mid NO/CO gas. Alternate until each has been read three times.
>
> 5\. Do the same with the low and mid O2 gases.
>
> 6\. Record the readings of all channels for each gas.
>
> 7\. Calculate the error as in Section 7.3. Return the CEMS to service.

##### 7.3 Cylinder gas audit acceptance

Error (%) = (mean response − certified value) / span × 100. The audit passes if every error is within ±15 percent.

##### 7.4 RATA

The RATA is done by an outside stack test firm, using at least nine runs and the reference methods named in the performance specifications. Relative accuracy must be no more than 20 percent of the mean reference method value for NOx (PS 2) and 10 percent for CO (PS 4). The O2 channel must agree within 20 percent of the mean reference value or 1.0 percent O2 (PS 3).

##### 7.5 Failed audit

If an audit fails, recalibrate the channel and note it in the logbook. The channel is out of control from the following day until it has been recalibrated.

#### 8. Preventive maintenance

| **Interval**          | **Task**                                                                                                      |
|-----------------------|---------------------------------------------------------------------------------------------------------------|
| Daily                 | Review drift check and DAS alarms.                                                                            |
| Weekly                | Record VG-1 vacuum and sample flow. Check chiller temperature and drip pot. Check cylinder pressures.         |
| Quarterly             | Change probe filter element and O-rings. Check blowback. Change rack filter and peristaltic tubing.           |
| Annually, at shutdown | Change pump diaphragm. Inspect umbilical and heat trace. Test NOx converter efficiency (at least 90 percent). |
| As needed             | Clean ozonator capillary. Replace reaction cell window.                                                       |

A list of spare parts is kept in the I&C shop.

#### 9. Corrective action

If the CEMS fails a check or stops working, the technician finds the fault, repairs it and records the work in the logbook. The I&C Supervisor is told if the repair will take more than one shift. Outside service is arranged through Penobscot Process Analyzers.

#### 10. Data handling and reporting

The DAS marks each operating hour V (valid), M (maintenance or malfunction) or Q (audit). D marks hours when the boiler is down. Availability is V hours divided by operating hours. The QA Coordinator prepares the quarterly report, which gives availability, emissions, out-of-control periods and the results of the quarter’s audit. The license minimum is 90 percent availability for each pollutant in each calendar quarter.

#### 11. Records

Keep calibration, audit, maintenance and hourly records for five years. The DAS is backed up nightly to the plant server. Keep the logbook and the audit field sheets in the CEMS shelter.

#### 12. Plan review

The QA Coordinator reviews this plan every three years, and after any change to the CEMS or the license.

#### Attachment A. Forms

##### QA-2 Weekly round

| **Date / time** | **VG-1 (in Hg)** | **Flow (L/min)** | **Chiller (°C)** | **Drip pot** | **Cylinder pressures** | **Initials** |
|-----------------|------------------|------------------|------------------|--------------|------------------------|--------------|
|                 |                  |                  |                  |              |                        |              |
|                 |                  |                  |                  |              |                        |              |
|                 |                  |                  |                  |              |                        |              |

##### QA-3 Calibration adjustment

| **Date / time** | **Channel** | **Reason** | **Old zero / span coefficient** | **New zero / span coefficient** | **Repeat check** | **Initials** |
|-----------------|-------------|------------|---------------------------------|---------------------------------|------------------|--------------|
|                 |             |            |                                 |                                 |                  |              |
|                 |             |            |                                 |                                 |                  |              |
|                 |             |            |                                 |                                 |                  |              |

##### QA-4 Cylinder gas audit

Audit: \_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_ Technician: \_\_\_\_\_\_\_\_ Gas introduced at: \_\_\_\_\_\_\_\_ Steam load: \_\_\_\_\_\_\_\_

| **Time** | **Gas** | **Level** | **Rep** | **Cylinder** | **Cert NOx / CO / O2** | **Response NOx** | **Response CO** | **Response O2** |
|----------|---------|-----------|---------|--------------|------------------------|------------------|-----------------|-----------------|
|          |         |           |         |              |                        |                  |                 |                 |
|          |         |           |         |              |                        |                  |                 |                 |
|          |         |           |         |              |                        |                  |                 |                 |
|          |         |           |         |              |                        |                  |                 |                 |
|          |         |           |         |              |                        |                  |                 |                 |
|          |         |           |         |              |                        |                  |                 |                 |

## B4\_CEMS\_logbook\_and\_spares.xlsx

[Open the file](inputs/B4_CEMS_logbook_and_spares.xlsx) · Excel workbook, 10 KB

**Sheet: Logbook**

| Date | Time (EST) | By | VG-1 vacuum (in Hg) | Sample flow (L/min) | Entry |
|---|---|---|---|---|---|
| 2025-06-02 | 09:48 | DM | 10.4 | 2 | Weekly round. OK. |
| 2025-06-09 | 09:17 | DM | 10.1 | 1.9 | Weekly round. Chiller 4 C. OK. |
| 2025-06-13 | 14:30 | DM |   |   | Boiler down for annual shutdown. Rack left on zero air. |
| 2025-07-10 | 08:40 | DM |   |   | Probe pulled for port weld inspection. Umbilical unmade at the probe box and tied back to the handrail. |
| 2025-07-17 | 15:20 | DM |   |   | Probe back in. Umbilical remade at the probe box, heat trace on. |
| 2025-07-18 | 10:05 | DM |   |   | Changed pump diaphragm, rack filter, chiller peristaltic tubing. All three analyzers calibrated at the rack. |
| 2025-07-21 | 09:47 | DM | 7.7 | 2 | Weekly round. Back on line with the boiler this morning. Gases on, flow set to 2.0. |
| 2025-07-23 | 14:05 | DM |   |   | DAS lost comms to O2 analyzer, reseated card. Back at 14:00. |
| 2025-07-28 | 09:39 | DM | 7.5 | 2 | Weekly round. OK. |
| 2025-08-02 | 10:40 | DM |   |   | NOx high cal been creeping up all week, DAS never flagged it. Adjusted NOx span pot/coefficient. Recheck good. |
| 2025-08-04 | 09:11 | DM | 7.6 | 2 | Weekly round. OK. |
| 2025-08-11 | 09:21 | DM | 7.5 | 2 | Weekly round, no issues. |
| 2025-08-12 | 13:55 | DM |   |   | DAS called ADJ on NOx this morning. Ozonator flow low, cleaned capillary, reset coefficient. Recheck 13:48 good. |
| 2025-08-18 | 09:07 | DM | 7.6 | 2.1 | Weekly round. Bottles staged for audit tomorrow. |
| 2025-08-19 | 14:40 | DM |   |   | Q3 CGA done, from the probe. Sheet in audit file. |
| 2025-08-25 | 09:07 | DM | 7.6 | 2 | Weekly round. OK. |
| 2025-08-27 | 08:50 | DM |   |   | Chiller alarm overnight, high temp. Reset breaker, data lost 03:00-09:00. |
| 2025-09-08 | 09:44 | DM | 7.5 | 2 | Weekly round. OK. |
| 2025-09-08 | 13:50 | DM | 10.1 | 2 | Chasing a heat trace alarm. Heated line fitting at the probe box found hand tight. Remade with new ferrules. |
| 2025-09-09 | 12:05 | DM |   |   | Ran the audit bottles again at the probe after yesterday. Sheet in audit file. |
| 2025-09-15 | 09:45 | DM | 9.9 | 2 | Weekly round. OK. |
| 2025-09-22 | 09:07 | DM | 10 | 2 | Weekly round, no issues. |
| 2025-09-24 | 13:00 | DM |   |   | Quarterly PM: probe filter element, O-rings. Blowback checked. |
| 2025-09-29 | 09:18 | DM | 10.2 | 2 | Weekly round. Chiller 4 C. OK. |
| 2025-10-06 | 09:19 | DM | 10 | 2.1 | Weekly round. Printer paper changed. OK. |
| 2025-10-13 | 09:39 | DM | 10.1 | 2 | Weekly round. Probe filter element looks fine, leave to quarterly. |
| 2025-10-20 | 09:27 | DM | 10.2 | 2 | Weekly round. Printer paper changed. OK. |
| 2025-10-22 | 15:40 | DM |   |   | O2 OOC on the daily. Cell heater relay. Replaced relay, recal, recheck 15:36 good. |
| 2025-10-27 | 09:17 | DM | 10.1 | 2 | Weekly round. Printer paper changed. OK. |
| 2025-11-03 | 09:11 | DM | 10.2 | 2.1 | Weekly round. Printer paper changed. OK. |
| 2025-11-05 | 13:10 | DM |   |   | DAS server patch by IT. Down 08:00 to 13:00. |
| 2025-11-10 | 09:27 | DM | 10.3 | 1.9 | Weekly round. OK. |
| 2025-11-12 | 07:20 | DM |   |   | Heat trace breaker tripped overnight, line went cold around 01:00. Reset, line back to temp about 07:00. |
| 2025-11-17 | 09:30 | DM | 7.2 | 2 | Weekly round. Chiller drip pot emptied, less in it than usual. |
| 2025-11-18 | 13:50 | DM |   |   | Q4 CGA done, from the probe. |
| 2025-11-24 | 09:07 | DM | 7.2 | 2.1 | Weekly round, no issues. |
| 2025-12-01 | 09:33 | DM | 7.1 | 2.1 | Weekly round, no issues. |
| 2025-12-08 | 09:23 | DM | 7.1 | 1.9 | Weekly round. OK. |
| 2025-12-09 | 09:15 | DM |   |   | Quarterly PM: probe filter element, O-rings. Very windy, quick job. |
| 2025-12-15 | 09:23 | DM | 7.2 | 1.9 | Weekly round. OK. |
| 2025-12-17 | 07:10 | DM |   |   | UPS fault, rack down since 22:00. Swapped UPS battery. |
| 2025-12-22 | 09:29 | DM | 7.1 | 2.1 | Weekly round, no issues. |
| 2025-12-29 | 09:14 | RL | 7.2 | 2 | Weekly round. Covering for Dylan. KS crew. |
| 2026-01-05 | 09:46 | DM | 7.2 | 2 | Weekly round. OK. |
| 2026-01-08 | 13:20 | SL |   |   | NOx converter efficiency test, 97.8 %. OK. |
| 2026-01-12 | 09:32 | DM | 7.1 | 2 | Weekly round. OK. |
| 2026-01-19 | 09:39 | DM | 7.1 | 2 | Weekly round, no issues. |
| 2026-01-26 | 09:39 | DM | 7.4 | 1.9 | Weekly round, no issues. |
| 2026-01-27 | 08:15 | DM |   |   | Sample pump seized. Spare pump in. Used last spare diaphragm kit. |
| 2026-02-02 | 09:41 | DM | 7 | 2 | Weekly round, no issues. |
| 2026-02-09 | 09:11 | DM | 7.1 | 2 | Weekly round. Wind chill -31 F. Platform closed by safety. |
| 2026-02-10 | 10:55 | DM |   |   | Q1 CGA done. Cal line to the probe would not pass gas, frozen at the box most likely. Ran it from the rack. |
| 2026-02-16 | 09:40 | DM | 7 | 2 | Weekly round. Printer paper changed. OK. |
| 2026-02-19 | 14:10 | DM |   |   | Rack filter, peristaltic tubing. |
| 2026-02-23 | 09:16 | DM | 7.1 | 2.1 | Weekly round. OK. |
| 2026-03-01 | 10:00 | DM |   |   | NOx high cal up again, reset coefficient. Recheck 10:22 good. |
| 2026-03-02 | 09:38 | DM | 7 | 2 | Weekly round. Chiller 4 C. OK. |
| 2026-03-09 | 09:06 | DM | 7 | 2.1 | Weekly round, no issues. |
| 2026-03-16 | 09:45 | DM | 7 | 1.9 | Weekly round. Chiller 4 C. OK. |

… (11 more rows in the original file)

**Sheet: Spares count 4 May**

| Part | Fits | On hand | Vendor lead time | Remark |
|---|---|---|---|---|
| Sample pump, complete | P-1 | 0 | 3 weeks | Spare went in 27 Jan |
| Pump diaphragm kit | P-1 | 0 | 1 week |   |
| Probe filter element, 2 micron | Probe | 3 | 2 weeks |   |
| Probe O-ring set | Probe | 0 | 1 week |   |
| Heated line fitting, 3/8 in, with ferrules | Probe box | 1 | 2 weeks |   |
| Peristaltic tubing | Chiller | 4 | 1 week |   |
| Rack filter element | Rack | 6 | 1 week |   |
| Ozonator capillary | NOx analyzer | 1 | 4 weeks |   |
| NOx reaction cell window and O-rings | NOx analyzer | 1 | 4 weeks |   |
| CO source and chopper motor | CO analyzer | 0 | 6 weeks | Never stocked |
| O2 cell heater relay | O2 analyzer | 1 | 2 weeks |   |
| Heat trace controller, 120 V | Umbilical | 0 | 5 weeks |   |
| Solenoid valve, 3-way | SV-3, SV-7 | 1 | 2 weeks |   |
| UPS battery | Rack | 0 | 1 week | Used 17 Dec |

## B4\_CGA\_field\_sheets.xlsx

[Open the file](inputs/B4_CGA_field_sheets.xlsx) · Excel workbook, 17 KB

**Sheet: Q3 2025**

| HAYSTACK VALLEY FOODS – MAPLETON PLANT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Boiler 4 CEMS – Cylinder Gas Audit field sheet (form QA-4, Rev 5) |   |   |   |   |   |   |   |   |   |   |   |
| Audit |   | Q3 2025 |   |   |   |   |   |   |   |   |   |
| Date |   | 19 Aug 2025 |   |   |   |   |   |   |   |   |   |
| Technician |   | D. Morris |   |   |   |   |   |   |   |   |   |
| First gas on / last reading (EST) |   | 11:19 / 14:26 |   |   |   |   |   |   |   |   |   |
| Gas introduced at |   | SV-3 |   |   |   |   |   |   |   |   |   |
| NOx / CO / O2 span |   | 400 ppm / 1000 ppm / 25 % |   |   |   |   |   |   |   |   |   |
| Boiler steam load |   | 109 klb/hr |   |   |   |   |   |   |   |   |   |
| Reading taken | Gas | Level | Rep | Cylinder | NOx cert (ppm) | NOx response | CO cert (ppm) | CO response | O2 cert (%) | O2 response | Time to stable (s) |
| 11:19 | NO/CO in N2 | Low | 1 | CC-441207 | 101.6 | 84.6 | 251 | 208 |   | 3.5 | 120 |
| 11:36 | NO/CO in N2 | Mid | 1 | CC-441219 | 219.4 | 181.6 | 548 | 454 |   | 3.5 | 123 |
| 11:52 | NO/CO in N2 | Low | 2 | CC-441207 | 101.6 | 84.3 | 251 | 210 |   | 3.5 | 120 |
| 12:08 | NO/CO in N2 | Mid | 2 | CC-441219 | 219.4 | 181.9 | 548 | 455 |   | 3.5 | 118 |
| 12:24 | NO/CO in N2 | Low | 3 | CC-441207 | 101.6 | 84.1 | 251 | 207 |   | 3.5 | 119 |
| 12:42 | NO/CO in N2 | Mid | 3 | CC-441219 | 219.4 | 182.9 | 548 | 457 |   | 3.4 | 113 |
| 12:59 | O2 in N2 | Low | 1 | CC-438850 |   |   |   |   | 5.02 | 7.6 | 115 |
| 13:17 | O2 in N2 | Mid | 1 | CC-438861 |   |   |   |   | 9.97 | 11.8 | 114 |
| 13:35 | O2 in N2 | Low | 2 | CC-438850 |   |   |   |   | 5.02 | 7.6 | 124 |
| 13:51 | O2 in N2 | Mid | 2 | CC-438861 |   |   |   |   | 9.97 | 11.8 | 116 |
| 14:08 | O2 in N2 | Low | 3 | CC-438850 |   |   |   |   | 5.02 | 7.6 | 115 |
| 14:26 | O2 in N2 | Mid | 3 | CC-438861 |   |   |   |   | 9.97 | 11.8 | 121 |
| Evaluation |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Level | Cert | Mean response | Span | Error, % of span | Limit | Result |   |   |   |   |
| NOx | Low | 101.6 | 84.3333 | 400 | -4.3167 | ±15 | PASS |   |   |   |   |
| NOx | Mid | 219.4 | 182.133 | 400 | -9.3167 | ±15 | PASS |   |   |   |   |
| CO | Low | 251 | 208.333 | 1000 | -4.2667 | ±15 | PASS |   |   |   |   |
| CO | Mid | 548 | 455.333 | 1000 | -9.2667 | ±15 | PASS |   |   |   |   |
| O2 | Low | 5.02 | 7.6 | 25 | 10.32 | ±15 | PASS |   |   |   |   |
| O2 | Mid | 9.97 | 11.8 | 25 | 7.32 | ±15 | PASS |   |   |   |   |
| Remarks |   | Regs set at 25 psi, overflow confirmed at probe. All pass. |   |   |   |   |   |   |   |   |   |
| Signed |   | D. Morris |   |   |   |   |   |   |   |   |   |
| Reviewed |   | T. Stephens |   |   |   |   |   |   |   |   |   |

**Sheet: Post-maint Sep 2025**

| HAYSTACK VALLEY FOODS – MAPLETON PLANT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Boiler 4 CEMS – Cylinder Gas Audit field sheet (form QA-4, Rev 5) |   |   |   |   |   |   |   |   |   |   |   |
| Audit |   | Post-maint Sep 2025 |   |   |   |   |   |   |   |   |   |
| Date |   | 09 Sep 2025 |   |   |   |   |   |   |   |   |   |
| Technician |   | D. Morris |   |   |   |   |   |   |   |   |   |
| First gas on / last reading (EST) |   | 08:59 / 11:52 |   |   |   |   |   |   |   |   |   |
| Gas introduced at |   | SV-3 |   |   |   |   |   |   |   |   |   |
| NOx / CO / O2 span |   | 400 ppm / 1000 ppm / 25 % |   |   |   |   |   |   |   |   |   |
| Boiler steam load |   | 111 klb/hr |   |   |   |   |   |   |   |   |   |
| Reading taken | Gas | Level | Rep | Cylinder | NOx cert (ppm) | NOx response | CO cert (ppm) | CO response | O2 cert (%) | O2 response | Time to stable (s) |
| 08:59 | NO/CO in N2 | Low | 1 | CC-441207 | 101.6 | 100.4 | 251 | 248 |   | 0.1 | 113 |
| 09:14 | NO/CO in N2 | Mid | 1 | CC-441219 | 219.4 | 217.2 | 548 | 543 |   | 0.1 | 108 |
| 09:30 | NO/CO in N2 | Low | 2 | CC-441207 | 101.6 | 100.4 | 251 | 247 |   | 0.2 | 110 |
| 09:47 | NO/CO in N2 | Mid | 2 | CC-441219 | 219.4 | 216 | 548 | 541 |   | 0.2 | 117 |
| 10:03 | NO/CO in N2 | Low | 3 | CC-441207 | 101.6 | 100.1 | 251 | 247 |   | 0.2 | 111 |
| 10:18 | NO/CO in N2 | Mid | 3 | CC-441219 | 219.4 | 216.4 | 548 | 542 |   | 0.2 | 116 |
| 10:34 | O2 in N2 | Low | 1 | CC-438850 |   |   |   |   | 5.02 | 5.1 | 112 |
| 10:50 | O2 in N2 | Mid | 1 | CC-438861 |   |   |   |   | 9.97 | 10.1 | 114 |
| 11:05 | O2 in N2 | Low | 2 | CC-438850 |   |   |   |   | 5.02 | 5.2 | 110 |
| 11:22 | O2 in N2 | Mid | 2 | CC-438861 |   |   |   |   | 9.97 | 10.1 | 118 |
| 11:37 | O2 in N2 | Low | 3 | CC-438850 |   |   |   |   | 5.02 | 5.2 | 117 |
| 11:52 | O2 in N2 | Mid | 3 | CC-438861 |   |   |   |   | 9.97 | 10.1 | 111 |
| Evaluation |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Level | Cert | Mean response | Span | Error, % of span | Limit | Result |   |   |   |   |
| NOx | Low | 101.6 | 100.3 | 400 | -0.325 | ±15 | PASS |   |   |   |   |
| NOx | Mid | 219.4 | 216.533 | 400 | -0.7167 | ±15 | PASS |   |   |   |   |
| CO | Low | 251 | 247.333 | 1000 | -0.3667 | ±15 | PASS |   |   |   |   |
| CO | Mid | 548 | 542 | 1000 | -0.6 | ±15 | PASS |   |   |   |   |
| O2 | Low | 5.02 | 5.1667 | 25 | 0.5867 | ±15 | PASS |   |   |   |   |
| O2 | Mid | 9.97 | 10.1 | 25 | 0.52 | ±15 | PASS |   |   |   |   |
| Remarks |   | Ran after yesterday's fitting work. Own information, not in the quarterly report. |   |   |   |   |   |   |   |   |   |
| Signed |   | D. Morris |   |   |   |   |   |   |   |   |   |

**Sheet: Q4 2025**

| HAYSTACK VALLEY FOODS – MAPLETON PLANT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Boiler 4 CEMS – Cylinder Gas Audit field sheet (form QA-4, Rev 5) |   |   |   |   |   |   |   |   |   |   |   |
| Audit |   | Q4 2025 |   |   |   |   |   |   |   |   |   |
| Date |   | 18 Nov 2025 |   |   |   |   |   |   |   |   |   |
| Technician |   | D. Morris |   |   |   |   |   |   |   |   |   |
| First gas on / last reading (EST) |   | 10:28 / 13:37 |   |   |   |   |   |   |   |   |   |
| Gas introduced at |   | SV-3 |   |   |   |   |   |   |   |   |   |
| NOx / CO / O2 span |   | 400 ppm / 1000 ppm / 25 % |   |   |   |   |   |   |   |   |   |
| Boiler steam load |   | 107 klb/hr |   |   |   |   |   |   |   |   |   |
| Reading taken | Gas | Level | Rep | Cylinder | NOx cert (ppm) | NOx response | CO cert (ppm) | CO response | O2 cert (%) | O2 response | Time to stable (s) |
| 10:28 | NO/CO in N2 | Low | 1 | CC-441207 | 101.6 | 83.8 | 251 | 207 |   | 3.7 | 117 |
| 10:45 | NO/CO in N2 | Mid | 1 | CC-441219 | 219.4 | 180.4 | 548 | 450 |   | 3.8 | 123 |
| 11:03 | NO/CO in N2 | Low | 2 | CC-441207 | 101.6 | 84.2 | 251 | 208 |   | 3.7 | 119 |
| 11:19 | NO/CO in N2 | Mid | 2 | CC-441219 | 219.4 | 181.1 | 548 | 452 |   | 3.7 | 123 |
| 11:35 | NO/CO in N2 | Low | 3 | CC-441207 | 101.6 | 83.8 | 251 | 207 |   | 3.8 | 121 |
| 11:53 | NO/CO in N2 | Mid | 3 | CC-441219 | 219.4 | 180.6 | 548 | 450 |   | 3.7 | 116 |
| 12:11 | O2 in N2 | Low | 1 | CC-438850 |   |   |   |   | 5.02 | 7.8 | 123 |
| 12:29 | O2 in N2 | Mid | 1 | CC-438861 |   |   |   |   | 9.97 | 11.9 | 117 |
| 12:46 | O2 in N2 | Low | 2 | CC-438850 |   |   |   |   | 5.02 | 7.8 | 123 |
| 13:03 | O2 in N2 | Mid | 2 | CC-438861 |   |   |   |   | 9.97 | 11.9 | 125 |
| 13:19 | O2 in N2 | Low | 3 | CC-438850 |   |   |   |   | 5.02 | 7.8 | 116 |
| 13:37 | O2 in N2 | Mid | 3 | CC-438861 |   |   |   |   | 9.97 | 11.9 | 122 |
| Evaluation |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Level | Cert | Mean response | Span | Error, % of span | Limit | Result |   |   |   |   |
| NOx | Low | 101.6 | 83.9333 | 400 | -4.4167 | ±15 | PASS |   |   |   |   |
| NOx | Mid | 219.4 | 180.7 | 400 | -9.675 | ±15 | PASS |   |   |   |   |
| CO | Low | 251 | 207.333 | 1000 | -4.3667 | ±15 | PASS |   |   |   |   |
| CO | Mid | 548 | 450.667 | 1000 | -9.7333 | ±15 | PASS |   |   |   |   |
| O2 | Low | 5.02 | 7.8 | 25 | 11.12 | ±15 | PASS |   |   |   |   |
| O2 | Mid | 9.97 | 11.9 | 25 | 7.72 | ±15 | PASS |   |   |   |   |
| Remarks |   | Cold. Gave each gas extra time. All pass. NOx reads a bit low again, told Steven. |   |   |   |   |   |   |   |   |   |
| Signed |   | D. Morris |   |   |   |   |   |   |   |   |   |
| Reviewed |   | T. Stephens |   |   |   |   |   |   |   |   |   |

**Sheet: Q1 2026**

| HAYSTACK VALLEY FOODS – MAPLETON PLANT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Boiler 4 CEMS – Cylinder Gas Audit field sheet (form QA-4, Rev 5) |   |   |   |   |   |   |   |   |   |   |   |
| Audit |   | Q1 2026 |   |   |   |   |   |   |   |   |   |
| Date |   | 10 Feb 2026 |   |   |   |   |   |   |   |   |   |
| Technician |   | D. Morris |   |   |   |   |   |   |   |   |   |
| First gas on / last reading (EST) |   | 09:08 / 10:41 |   |   |   |   |   |   |   |   |   |
| Gas introduced at |   | SV-7 |   |   |   |   |   |   |   |   |   |
| NOx / CO / O2 span |   | 400 ppm / 1000 ppm / 25 % |   |   |   |   |   |   |   |   |   |
| Boiler steam load |   | 110 klb/hr |   |   |   |   |   |   |   |   |   |
| Reading taken | Gas | Level | Rep | Cylinder | NOx cert (ppm) | NOx response | CO cert (ppm) | CO response | O2 cert (%) | O2 response | Time to stable (s) |
| 09:08 | NO/CO in N2 | Low | 1 | CC-441207 | 101.6 | 100.8 | 251 | 252 |   | 0 | 21 |
| 09:17 | NO/CO in N2 | Mid | 1 | CC-441219 | 219.4 | 217.4 | 548 | 545 |   | 0.1 | 32 |
| 09:24 | NO/CO in N2 | Low | 2 | CC-441207 | 101.6 | 101.3 | 251 | 250 |   | 0 | 30 |
| 09:32 | NO/CO in N2 | Mid | 2 | CC-441219 | 219.4 | 219 | 548 | 545 |   | 0 | 30 |
| 09:40 | NO/CO in N2 | Low | 3 | CC-441207 | 101.6 | 101.3 | 251 | 249 |   | 0 | 23 |
| 09:49 | NO/CO in N2 | Mid | 3 | CC-441219 | 219.4 | 218.9 | 548 | 547 |   | 0 | 28 |
| 09:58 | O2 in N2 | Low | 1 | CC-438850 |   |   |   |   | 5.02 | 5 | 20 |
| 10:07 | O2 in N2 | Mid | 1 | CC-438861 |   |   |   |   | 9.97 | 10 | 29 |
| 10:16 | O2 in N2 | Low | 2 | CC-438850 |   |   |   |   | 5.02 | 5.1 | 29 |
| 10:25 | O2 in N2 | Mid | 2 | CC-438861 |   |   |   |   | 9.97 | 10 | 28 |
| 10:33 | O2 in N2 | Low | 3 | CC-438850 |   |   |   |   | 5.02 | 5 | 28 |
| 10:41 | O2 in N2 | Mid | 3 | CC-438861 |   |   |   |   | 9.97 | 9.9 | 25 |
| Evaluation |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Level | Cert | Mean response | Span | Error, % of span | Limit | Result |   |   |   |   |
| NOx | Low | 101.6 | 101.133 | 400 | -0.1167 | ±15 | PASS |   |   |   |   |
| NOx | Mid | 219.4 | 218.433 | 400 | -0.2417 | ±15 | PASS |   |   |   |   |
| CO | Low | 251 | 250.333 | 1000 | -0.0667 | ±15 | PASS |   |   |   |   |
| CO | Mid | 548 | 545.667 | 1000 | -0.2333 | ±15 | PASS |   |   |   |   |
| O2 | Low | 5.02 | 5.0333 | 25 | 0.0533 | ±15 | PASS |   |   |   |   |
| O2 | Mid | 9.97 | 9.9667 | 25 | -0.0133 | ±15 | PASS |   |   |   |   |
| Remarks |   | Platform closed, ice. Cal line to probe not passing gas. All pass, best one yet. |   |   |   |   |   |   |   |   |   |
| Signed |   | D. Morris |   |   |   |   |   |   |   |   |   |
| Reviewed |   | S. Long |   |   |   |   |   |   |   |   |   |

## B4\_DAS\_hourly\_2025-07-01\_to\_2026-05-10.csv

[Open the file](inputs/B4_DAS_hourly_2025-07-01_to_2026-05-10.csv) · CSV table, 385 KB

| hour\_beginning\_EST | steam\_klb\_hr | NOx\_ppmvd | CO\_ppmvd | O2\_pct\_dry | NOx\_lb\_MMBtu | CO\_lb\_MMBtu | status |
|---|---|---|---|---|---|---|---|
| 2025-07-01 00:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 01:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 02:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 03:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 04:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 05:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 06:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 07:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 08:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 09:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 10:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 11:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 12:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 13:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 14:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 15:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 16:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 17:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 18:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 19:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 20:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 21:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 22:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-01 23:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 00:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 01:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 02:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 03:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 04:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 05:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 06:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 07:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 08:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 09:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 10:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 11:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 12:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 13:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 14:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 15:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 16:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 17:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 18:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 19:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 20:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 21:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 22:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-02 23:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 00:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 01:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 02:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 03:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 04:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 05:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 06:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 07:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 08:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 09:00 | 0.0 |   |   |   |   |   | D |
| 2025-07-03 10:00 | 0.0 |   |   |   |   |   | D |

… (7,477 more rows in the original file)

## B4\_cylinder\_inventory\_2026-05-04.xlsx

[Open the file](inputs/B4_cylinder_inventory_2026-05-04.xlsx) · Excel workbook, 6 KB

**Sheet: Cylinders**

| Boiler 4 CEMS gas cylinders, count of 4 May 2026 (D. Morris) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cylinder | Contents (balance N2 unless noted) | NO (ppm) | CO (ppm) | O2 (%) | Certification | Cert date | Expires | Pressure (psig) | Use / location |
| CC-440093 | NO / CO | 359.2 | 902 |   | EPA Protocol | 2025-06-24 | 2028-06-24 | 940 | In service, daily high. Rack |
| CC-440101 | NO / CO | 359.2 | 902 |   | EPA Protocol | 2025-06-24 | 2028-06-24 | 1980 | Spare daily high. Cage |
| CC-427715 | Zero N2 (UHP) | 0 | 0 | 0 | Zero grade | 2025-11-03 |   | 1210 | In service, daily zero. Rack |
| CC-427716 | Zero N2 (UHP) | 0 | 0 | 0 | Zero grade | 2025-11-03 |   | 2240 | Spare. Cage |
| — | Instrument air, dried |   |   | 20.9 | n/a |   |   | plant header | Daily high for O2 |
| CC-441207 | NO / CO | 101.6 | 251 |   | EPA Protocol | 2025-07-02 | 2028-07-02 | 1150 | Audit only. Cage |
| CC-441219 | NO / CO | 219.4 | 548 |   | EPA Protocol | 2025-07-02 | 2028-07-02 | 1120 | Audit only. Cage |
| CC-438850 | O2 |   |   | 5.02 | EPA Protocol | 2025-06-30 | 2033-06-30 | 1420 | Audit only. Cage |
| CC-438861 | O2 |   |   | 9.97 | EPA Protocol | 2025-06-30 | 2033-06-30 | 1390 | Audit only. Cage |
| CC-402915 | NO / CO | 48.6 | 96.3 |   | EPA Protocol | 2023-04-11 | 2026-04-11 | 610 | Left by stack testers. Cage |
| CC-455610 | NO / CO | 112 | 296 |   | EPA Protocol | 2025-10-20 | 2028-10-20 | 1760 | Sent in error Oct 2025, never opened. Cage |
| CC-398842 | NO / CO | 361 | 897 |   | EPA Protocol | 2022-06-08 | 2025-06-08 | 60 | Empty, return to vendor |
| Supplier quotes 6 weeks from order for an EPA Protocol NO/CO blend at any concentration, about \$640 a cylinder. O2 and zero gas 1 week. |   |   |   |   |   |   |   |   |   |
| One full audit uses roughly 150 psi from each audit cylinder. |   |   |   |   |   |   |   |   |   |

## B4\_daily\_calibration\_log.csv

[Open the file](inputs/B4_daily_calibration_log.csv) · CSV table, 51 KB

| date | completed\_EST | channel | units | zero\_ref | zero\_found | high\_ref | high\_found | das\_status | adjusted | check\_type |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025-07-21 | 2025-07-21 07:10 | NOx | ppm | 0 | 0.1 | 359.2 | 359.1 | OK | N | daily |
| 2025-07-21 | 2025-07-21 07:10 | CO | ppm | 0 | 1 | 902.0 | 927 | OK | N | daily |
| 2025-07-21 | 2025-07-21 07:10 | O2 | % | 0 | 0 | 20.9 | 21 | OK | N | daily |
| 2025-07-22 | 2025-07-22 07:08 | NOx | ppm | 0 | 0.5 | 359.2 | 370.7 | OK | N | daily |
| 2025-07-22 | 2025-07-22 07:08 | CO | ppm | 0 | 7 | 902.0 | 882 | OK | N | daily |
| 2025-07-22 | 2025-07-22 07:08 | O2 | % | 0 | 0 | 20.9 | 21.1 | OK | N | daily |
| 2025-07-23 | 2025-07-23 07:13 | NOx | ppm | 0 | 0.9 | 359.2 | 366.8 | OK | N | daily |
| 2025-07-23 | 2025-07-23 07:13 | CO | ppm | 0 | -1 | 902.0 | 916 | OK | N | daily |
| 2025-07-23 | 2025-07-23 07:13 | O2 | % | 0 | 0 | 20.9 | 20.9 | OK | N | daily |
| 2025-07-24 | 2025-07-24 07:08 | NOx | ppm | 0 | 0.4 | 359.2 | 358.6 | OK | N | daily |
| 2025-07-24 | 2025-07-24 07:08 | CO | ppm | 0 | -1 | 902.0 | 923 | OK | N | daily |
| 2025-07-24 | 2025-07-24 07:08 | O2 | % | 0 | 0 | 20.9 | 20.8 | OK | N | daily |
| 2025-07-25 | 2025-07-25 07:15 | NOx | ppm | 0 | -0.4 | 359.2 | 359 | OK | N | daily |
| 2025-07-25 | 2025-07-25 07:15 | CO | ppm | 0 | 4 | 902.0 | 894 | OK | N | daily |
| 2025-07-25 | 2025-07-25 07:15 | O2 | % | 0 | 0 | 20.9 | 21 | OK | N | daily |
| 2025-07-26 | 2025-07-26 07:12 | NOx | ppm | 0 | 0.5 | 359.2 | 377.6 | OK | N | daily |
| 2025-07-26 | 2025-07-26 07:12 | CO | ppm | 0 | 2 | 902.0 | 910 | OK | N | daily |
| 2025-07-26 | 2025-07-26 07:12 | O2 | % | 0 | 0 | 20.9 | 21 | OK | N | daily |
| 2025-07-27 | 2025-07-27 07:09 | NOx | ppm | 0 | -2.3 | 359.2 | 380.8 | OK | N | daily |
| 2025-07-27 | 2025-07-27 07:09 | CO | ppm | 0 | 1 | 902.0 | 878 | OK | N | daily |
| 2025-07-27 | 2025-07-27 07:09 | O2 | % | 0 | 0.1 | 20.9 | 20.8 | OK | N | daily |
| 2025-07-28 | 2025-07-28 07:08 | NOx | ppm | 0 | 0.8 | 359.2 | 382.3 | OK | N | daily |
| 2025-07-28 | 2025-07-28 07:08 | CO | ppm | 0 | 3 | 902.0 | 908 | OK | N | daily |
| 2025-07-28 | 2025-07-28 07:08 | O2 | % | 0 | 0 | 20.9 | 20.8 | OK | N | daily |
| 2025-07-29 | 2025-07-29 07:08 | NOx | ppm | 0 | -0.6 | 359.2 | 383.2 | OK | N | daily |
| 2025-07-29 | 2025-07-29 07:08 | CO | ppm | 0 | -1 | 902.0 | 900 | OK | N | daily |
| 2025-07-29 | 2025-07-29 07:08 | O2 | % | 0 | 0.1 | 20.9 | 20.9 | OK | N | daily |
| 2025-07-30 | 2025-07-30 07:15 | NOx | ppm | 0 | 0.9 | 359.2 | 385.1 | OK | N | daily |
| 2025-07-30 | 2025-07-30 07:15 | CO | ppm | 0 | -3 | 902.0 | 892 | OK | N | daily |
| 2025-07-30 | 2025-07-30 07:15 | O2 | % | 0 | 0 | 20.9 | 20.9 | OK | N | daily |
| 2025-07-31 | 2025-07-31 07:13 | NOx | ppm | 0 | -0.9 | 359.2 | 386.4 | OK | N | daily |
| 2025-07-31 | 2025-07-31 07:13 | CO | ppm | 0 | -6 | 902.0 | 886 | OK | N | daily |
| 2025-07-31 | 2025-07-31 07:13 | O2 | % | 0 | 0.1 | 20.9 | 20.9 | OK | N | daily |
| 2025-08-01 | 2025-08-01 07:08 | NOx | ppm | 0 | 0.7 | 359.2 | 387.7 | OK | N | daily |
| 2025-08-01 | 2025-08-01 07:08 | CO | ppm | 0 | 0 | 902.0 | 904 | OK | N | daily |
| 2025-08-01 | 2025-08-01 07:08 | O2 | % | 0 | 0.1 | 20.9 | 20.7 | OK | N | daily |
| 2025-08-02 | 2025-08-02 07:11 | NOx | ppm | 0 | 0.2 | 359.2 | 389.5 | OK | Y | daily |
| 2025-08-02 | 2025-08-02 07:11 | CO | ppm | 0 | -1 | 902.0 | 919 | OK | N | daily |
| 2025-08-02 | 2025-08-02 07:11 | O2 | % | 0 | 0 | 20.9 | 20.8 | OK | N | daily |
| 2025-08-02 | 2025-08-02 11:05 | NOx | ppm | 0 | 0.2 | 359.2 | 361.3 | OK | N | recheck |
| 2025-08-03 | 2025-08-03 07:12 | NOx | ppm | 0 | 0.4 | 359.2 | 362.5 | OK | N | daily |
| 2025-08-03 | 2025-08-03 07:12 | CO | ppm | 0 | 1 | 902.0 | 890 | OK | N | daily |
| 2025-08-03 | 2025-08-03 07:12 | O2 | % | 0 | 0 | 20.9 | 21 | OK | N | daily |
| 2025-08-04 | 2025-08-04 07:13 | NOx | ppm | 0 | 1.2 | 359.2 | 364.9 | OK | N | daily |
| 2025-08-04 | 2025-08-04 07:13 | CO | ppm | 0 | -2 | 902.0 | 906 | OK | N | daily |
| 2025-08-04 | 2025-08-04 07:13 | O2 | % | 0 | 0 | 20.9 | 21 | OK | N | daily |
| 2025-08-05 | 2025-08-05 07:15 | NOx | ppm | 0 | 1.6 | 359.2 | 366.5 | OK | N | daily |
| 2025-08-05 | 2025-08-05 07:15 | CO | ppm | 0 | -3 | 902.0 | 912 | OK | N | daily |
| 2025-08-05 | 2025-08-05 07:15 | O2 | % | 0 | 0 | 20.9 | 21.1 | OK | N | daily |
| 2025-08-06 | 2025-08-06 07:09 | NOx | ppm | 0 | -0.6 | 359.2 | 363.9 | OK | N | daily |
| 2025-08-06 | 2025-08-06 07:09 | CO | ppm | 0 | 3 | 902.0 | 864 | OK | N | daily |
| 2025-08-06 | 2025-08-06 07:09 | O2 | % | 0 | 0 | 20.9 | 21 | OK | N | daily |
| 2025-08-07 | 2025-08-07 07:13 | NOx | ppm | 0 | 0.8 | 359.2 | 357.7 | OK | N | daily |
| 2025-08-07 | 2025-08-07 07:13 | CO | ppm | 0 | -1 | 902.0 | 919 | OK | N | daily |
| 2025-08-07 | 2025-08-07 07:13 | O2 | % | 0 | 0.1 | 20.9 | 21 | OK | N | daily |
| 2025-08-08 | 2025-08-08 07:14 | NOx | ppm | 0 | 0.6 | 359.2 | 355.8 | OK | N | daily |
| 2025-08-08 | 2025-08-08 07:14 | CO | ppm | 0 | 0 | 902.0 | 882 | OK | N | daily |
| 2025-08-08 | 2025-08-08 07:14 | O2 | % | 0 | 0 | 20.9 | 20.7 | OK | N | daily |
| 2025-08-09 | 2025-08-09 07:13 | NOx | ppm | 0 | 0.9 | 359.2 | 369 | OK | N | daily |

… (800 more rows in the original file)

## DEP\_letter\_2026-05-06.pdf

[Open the file](inputs/DEP_letter_2026-05-06.pdf) · PDF, 3 KB

```
Maine DEP, Bureau of Air Quality
Page 1
STATE OF MAINE
DEPARTMENT OF ENVIRONMENTAL PROTECTION
Bureau of Air Quality, Northern Maine Regional Office, Presque Isle
May 6, 2026
Bonnie Snyder
Director, Environmental Compliance
Haystack Valley Foods, Inc.
Mapleton, Maine
Re: Boiler 4 CEMS Quality Assurance Plan, License A-0847-70-K-A, Condition (17)
Dear Ms. Snyder:
Thank you for your time during my visit on April 22. I have since read the Boiler 4 CEMS QA/QC Plan,
Revision 5, dated March 13, 2023. Under Condition (17) the Department requests a revised plan. My
comments are:
1. Revision 5 predates Amendment #3. The revised plan must reflect the amended limits and the CEMS
configuration that will apply under each.
2. The responsibilities section names staff who no longer hold those roles.
3. The plan refers to a spare parts list “kept in the I&C shop.” Procedure 1 makes the spare parts inventory
part of the written plan.
4. The corrective action section is one paragraph. The Department expects a program: what triggers action,
who acts, what is recorded, and how the system is returned to service.
5. Procedures should be complete enough to be followed by a qualified person who is new to the system, and
the forms should be included.
Please submit the revised plan, signed by the responsible official, on or before Friday, May 29, 2026.
Please include the dates of the accuracy audits you plan for the four calendar quarters after the current one.
Your third and fourth quarter 2025 and first quarter 2026 reports are on file. I have not yet reviewed them in
detail.
Sincerely,
Rachel Park
Environmental Specialist III, Compliance
```

## License\_A-0847-70-K-A\_excerpt.pdf

[Open the file](inputs/License_A-0847-70-K-A_excerpt.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
A-0847-70-K-A   Haystack Valley Foods, Inc.   Part 70 Air Emission License, Amendment #3
Page 1
STATE OF MAINE
DEPARTMENT OF ENVIRONMENTAL PROTECTION
Haystack Valley Foods, Inc.
Aroostook County, Mapleton, Maine
A-0847-70-K-A
Departmental Findings of Fact and Order
Part 70 Air Emission License, Amendment #3 (excerpt: Boiler 4 and monitoring
conditions)
FINDINGS OF FACT (extract)
A. Introduction. Haystack Valley Foods, Inc. (HVF) operates a frozen potato processing facility in
Mapleton. HVF has requested an amendment to install selective non-catalytic reduction (SNCR) and revised
overfire air on Boiler 4 and to lower the boiler’s NOx limit.
B. Boiler 4. Boiler 4 is a spreader stoker firing whole-tree chips and bark, installed in 2004, with a
maximum heat input of 182 MMBtu/hr and a rated steam output of 125,000 lb/hr. Normal production load is
105,000 to 112,000 lb/hr. Exhaust passes through multiclones and an electrostatic precipitator to a 160-foot
stack. The SNCR system will be installed during the 2026 annual shutdown.
C. Monitoring. Compliance with the NOx and CO limits is determined on a continuous basis by the Boiler
4 continuous emission monitoring system (CEMS). The CEMS is a dry, extractive system that measures
NOx, CO and O2 in a single conditioned sample.
ORDER (extract)
(14) Boiler 4 emission limits
Pollutant
Limit
Averaging period
In effect
NOx (as NO2)
0.30 lb/MMBtu
30-day rolling
Until the 2026 annual shutdown begins
NOx (as NO2)
0.15 lb/MMBtu
30-day rolling
From first operation of Boiler 4 after the 2026 annual
shutdown, and no later than August 1, 2026
CO
0.45 lb/MMBtu
30-day rolling
At all times
The 30-day rolling average is the mean of all valid hourly averages recorded during the 30 most recent
boiler operating days. [06-096 C.M.R. ch. 140, BPT]
(15) Boiler 4 CEMS
A. HVF shall install, certify, operate and maintain a CEMS for NOx, CO and O2 at the Boiler 4 stack in
accordance with 40 C.F.R. § 60.13 and 40 C.F.R. Part 60, Appendix B, Performance Specifications 2 (NOx),
3 (O2) and 4 (CO).
B. The quality assurance requirements of 40 C.F.R. Part 60, Appendix F, Procedure 1 apply to each CEMS
channel.
C. Span values are 1,000 ppm for CO and 25 percent for O2. The NOx span value shall be determined in
accordance with Performance Specification 2 for the emission limit in effect.
D. Hourly emissions in lb/MMBtu shall be calculated by 40 C.F.R. Part 60, Appendix A, Method 19, on a
dry basis with O2 as the diluent and Fd = 9,240 dscf/MMBtu.

--- page 2 of 2 ---
A-0847-70-K-A   Haystack Valley Foods, Inc.   Part 70 Air Emission License, Amendment #3
Page 2
(16) Data availability. For each pollutant, HVF shall obtain valid hourly averages in the units of the limit
for at least 90 percent of Boiler 4 operating hours in each calendar quarter. Availability is the number of
valid hours divided by the number of boiler operating hours. A valid hour is one for which every
measurement used in the calculation is valid under Procedure 1. Hours lost to calibration, audits,
malfunction or maintenance are operating hours without valid data.
(17) Quality assurance plan. HVF shall maintain a written CEMS quality assurance and quality control
plan that meets Procedure 1, keep it at the facility, revise it whenever Procedure 1 requires, and submit a
revision to the Department on request.
(18) Quarterly reports. Within 30 days after the end of each calendar quarter HVF shall submit a report
giving, for Boiler 4: operating hours; excess emissions; CEMS availability by pollutant; each period during
which a CEMS channel was inoperative or out of control, with start, end, cause and corrective action; and
the results of each drift and accuracy assessment made during the quarter.
(19) Deviations. HVF shall report each deviation from a condition of this license in writing within ten
working days of learning of it.
(20) Corrected information. If HVF learns that a report or certification it has submitted is incomplete or
incorrect, it shall submit the corrected information within 30 days. A corrected report shall be certified by
the responsible official.
(21) Records. Records required by this license, including all CEMS calibration, audit, maintenance and
hourly data, shall be kept for at least six years.
(22) Notice of testing. HVF shall give the Regional Office at least ten days’ written notice of any relative
accuracy test audit.
DONE AND DATED IN AUGUSTA, MAINE THIS 24th DAY OF FEBRUARY, 2026.
The term of this amendment is concurrent with the term of License A-0847-70-H-R/A.
```

## Penobscot\_service\_report\_FS-26-0317.pdf

[Open the file](inputs/Penobscot_service_report_FS-26-0317.pdf) · PDF, 4 KB

```
PPA FS-26-0317 / Q-2291
Page 1
PENOBSCOT PROCESS ANALYZERS
Brewer, Maine
Field Service Report FS-26-0317 and Quotation Q-2291
Customer: Haystack Valley Foods, Mapleton    System: Boiler 4 CEMS
Visit: March 17, 2026, 09:00 to 15:00    Engineer: Gary Kim    Site contact: Steven Long
Reason for visit
Customer reports that NOx read low on the August and November cylinder audits (about 84 ppm on a 101.6
ppm bottle). Asked to check the NOx analyzer.
Work done
Put zero, mid and high gas to the analyzer rack and recorded as-found response. No adjustments were
needed.
Channel
Gas
Certified
As found
NOx
CC-441219
219.4 ppm
218.1 ppm
NOx
CC-440093
359.2 ppm
357.6 ppm
CO
CC-441219
548 ppm
546 ppm
CO
CC-440093
902 ppm
899 ppm
O2
CC-438861
9.97 %
9.96 %
O2
Instrument air
20.9 %
20.9 %
All
Zero N2
0
NOx 0.2, CO 1, O2 0.0
NOx photomultiplier cooler 4 °C, converter temperature 325 °C, reaction cell vacuum normal. Sample flow
2.0 L/min. VG-1 reading 7.0 in Hg with the pump drawing from the probe.
Assessment
The Halden 4200 was installed in 2016. At ten years the photomultiplier is past its typical service life, and
loss of sensitivity shows up as a low reading. It tested well on the day but these faults are often intermittent.
The low NOx results in August and November are in keeping with an ageing detector. We recommend
replacement.
Quotation Q-2291
Item
Price
Halden 4200i NOx analyzer, supplied and installed
$38,400
Rack integration, DAS configuration, start-up
$5,900
One-year service plan
$2,500
Total
$46,800
Delivery 8 to 10 weeks from order. Quotation valid to May 31, 2026.
Gary Kim
March 20, 2026
```

## Quarterly\_CEMS\_reports\_Q3-2025\_to\_Q1-2026.pdf

[Open the file](inputs/Quarterly_CEMS_reports_Q3-2025_to_Q1-2026.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
HVF Boiler 4 CEMS quarterly reports, file copy as submitted
Page 1
HAYSTACK VALLEY FOODS, INC.
Boiler 4 CEMS Quarterly Report
Third Quarter 2025
License A-0847-70-H-R/A
1. Operation and availability
Boiler operating
hours
CEMS
maintenance or
malfunction
hours
Audit hours
Valid hours
Availability, NOx
Availability, CO
1704
24
8
1672
98.1 %
98.1 %
Downtime causes: DAS comms 23 Jul; NOx maintenance 2 and 12 Aug; chiller 27 Aug; heated line 8 Sep;
PM 24 Sep.
2. Emissions
Pollutant
Limit, 30-day rolling
Quarter mean
Exceedances
NOx
0.30 lb/MMBtu
0.201 lb/MMBtu
None
CO
0.45 lb/MMBtu
0.270 lb/MMBtu
None
3. Out-of-control periods
None.
4. Accuracy assessment
Cylinder gas audit, August 19, 2025. Acceptance ±15 percent of span (QA/QC Plan Rev 5, Section 7.3).
Channel
Level
Certified
Mean response
Error
Result
NOx
Low
101.6
84.3
-4.3 % of span
Pass
NOx
Mid
219.4
182.1
-9.3 % of span
Pass
CO
Low
251
208.3
-4.3 % of span
Pass
CO
Mid
548
455.3
-9.3 % of span
Pass
O2
Low
5.02
7.6
+10.3 % of span
Pass
O2
Mid
9.97
11.8
+7.3 % of span
Pass
5. Calibration drift
Daily checks performed on every boiler operating day. Results are held in the plant DAS.
Prepared by: T. Stephens     Submitted: October 27, 2025
Certified by: Samuel White, Vice President, Manufacturing, Responsible Official

--- page 2 of 3 ---
HVF Boiler 4 CEMS quarterly reports, file copy as submitted
Page 2
HAYSTACK VALLEY FOODS, INC.
Boiler 4 CEMS Quarterly Report
Fourth Quarter 2025
License A-0847-70-H-R/A
1. Operation and availability
Boiler operating
hours
CEMS
maintenance or
malfunction
hours
Audit hours
Valid hours
Availability, NOx
Availability, CO
2108
31
4
2073
98.3 %
98.3 %
Downtime causes: O2 relay 22 Oct; DAS patch 5 Nov; heat trace 12 Nov; PM 9 Dec; UPS 16–17 Dec.
2. Emissions
Pollutant
Limit, 30-day rolling
Quarter mean
Exceedances
NOx
0.30 lb/MMBtu
0.200 lb/MMBtu
None
CO
0.45 lb/MMBtu
0.272 lb/MMBtu
None
3. Out-of-control periods
O2: October 22, 07:14 to 15:36. Cell heater relay failed and was replaced.
4. Accuracy assessment
Cylinder gas audit, November 18, 2025. Acceptance ±15 percent of span (QA/QC Plan Rev 5, Section 7.3).
Channel
Level
Certified
Mean response
Error
Result
NOx
Low
101.6
83.9
-4.4 % of span
Pass
NOx
Mid
219.4
180.7
-9.7 % of span
Pass
CO
Low
251
207.3
-4.4 % of span
Pass
CO
Mid
548
450.7
-9.7 % of span
Pass
O2
Low
5.02
7.8
+11.1 % of span
Pass
O2
Mid
9.97
11.9
+7.7 % of span
Pass
5. Calibration drift
Daily checks performed on every boiler operating day. Results are held in the plant DAS.
Prepared by: T. Stephens     Submitted: January 26, 2026
Certified by: Samuel White, Vice President, Manufacturing, Responsible Official

--- page 3 of 3 ---
HVF Boiler 4 CEMS quarterly reports, file copy as submitted
Page 3
HAYSTACK VALLEY FOODS, INC.
Boiler 4 CEMS Quarterly Report
First Quarter 2026
License A-0847-70-K-A
1. Operation and availability
Boiler operating
hours
CEMS
maintenance or
malfunction
hours
Audit hours
Valid hours
Availability, NOx
Availability, CO
2106
22
2
2082
98.9 %
98.9 %
Downtime causes: Converter test 8 Jan; pump 27 Jan; PM 19 Feb; NOx 1 Mar; vendor service 17 Mar.
2. Emissions
Pollutant
Limit, 30-day rolling
Quarter mean
Exceedances
NOx
0.30 lb/MMBtu
0.201 lb/MMBtu
None
CO
0.45 lb/MMBtu
0.262 lb/MMBtu
None
3. Out-of-control periods
None.
4. Accuracy assessment
Cylinder gas audit, February 10, 2026. Acceptance ±15 percent of span (QA/QC Plan Rev 5, Section 7.3).
Channel
Level
Certified
Mean response
Error
Result
NOx
Low
101.6
101.1
-0.1 % of span
Pass
NOx
Mid
219.4
218.4
-0.2 % of span
Pass
CO
Low
251
250.3
-0.1 % of span
Pass
CO
Mid
548
545.7
-0.2 % of span
Pass
O2
Low
5.02
5.0
+0.1 % of span
Pass
O2
Mid
9.97
10.0
-0.0 % of span
Pass
5. Calibration drift
Daily checks performed on every boiler operating day. Results are held in the plant DAS.
Prepared by: S. Long     Submitted: April 28, 2026
Certified by: Samuel White, Vice President, Manufacturing, Responsible Official
```

## RATA\_report\_25-061\_May2025.pdf

[Open the file](inputs/RATA_report_25-061_May2025.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
KVST report 25-061
Page 1
KENNEBEC VALLEY SOURCE TESTING
Waterville, Maine
Relative Accuracy Test Audit
Haystack Valley Foods, Inc., Mapleton, Maine, Boiler 4
Test date: May 14, 2025    Report 25-061
1. Summary
Channe
l
Units
Mean
reference
method
Mean
CEMS
Mean
difference
Std.
deviation
Confidence
coefficient
Relative
accuracy
Specification
Resul
t
NOx
lb/MMBtu
0.2000
0.1956
0.0044
0.0025
0.0019
3.2 % of
RM
PS 2
Pass
CO
lb/MMBtu
0.2538
0.2476
0.0062
0.0047
0.0036
3.9 % of
RM
PS 4
Pass
O2
% dry
6.44
6.55
-0.11
0.04
0.03
2.2 % of
RM
PS 3
Pass
Nine of the ten runs are used. Run 4 is excluded: the reference method NOx converter lost temperature part
way through. The run is reported below and the system was checked before run 5.
2. Process and CEMS
Boiler 4 fired whole-tree chips and bark at normal production load throughout, averaging 105 klb/hr steam.
CEMS values are one-minute DAS averages over each run, taken from the system as found. NOx span 400
ppm, CO span 1,000 ppm, O2 span 25 percent. The facility’s sampling system was leak checked through the
probe at 07:20 and passed.
3. Reference methods
NOx by Method 7E, CO by Method 10, O2 by Method 3A, emission rates by Method 19 with Fd = 9,240
dscf/MMBtu. Sampling at three traverse points, 21 minutes a run. Pre- and post-run bias and drift checks
were within method limits on all reported runs except run 4.
4. Run data
Run
Start
End
Steam
klb/hr
RM NOx
ppmvd
RM CO
ppmvd
RM O2
%
CEMS
NOx
ppmvd
CEMS
CO
ppmvd
CEMS
O2 %
1
08:05
08:26
109.2
123.9
282
6.83
119.5
270
6.89
2
08:41
09:02
106.1
120.9
225
6.72
118.2
222
6.85
3
09:14
09:35
102.8
122.5
246
6.49
117.6
237
6.57
4*
09:52
10:13
104.2
102.7
252
6.63
116.9
245
6.80
5
10:25
10:46
106.2
131.0
310
6.08
129.4
300
6.12
6
11:01
11:22
102.9
128.9
281
6.56
125.1
275
6.70
7
11:39
12:00
103.8
129.7
271
6.40
128.3
259
6.57
8
12:15
12:36
104.1
128.2
238
6.25
123.0
238
6.35
9
12:48
13:09
102.6
123.5
263
6.32
118.3
248
6.44
10
13:23
13:44
109.0
119.8
237
6.35
115.8
229
6.50

--- page 2 of 2 ---
KVST report 25-061
Page 2
Run
RM NOx lb/MMBtu
CEMS NOx
lb/MMBtu
RM CO lb/MMBtu
CEMS CO
lb/MMBtu
1
0.2030
0.1967
0.2813
0.2705
2
0.1966
0.1940
0.2227
0.2218
3
0.1960
0.1892
0.2396
0.2321
4*
0.1659
0.1912
0.2479
0.2439
5
0.2038
0.2019
0.2936
0.2849
6
0.2073
0.2031
0.2750
0.2718
7
0.2063
0.2064
0.2623
0.2537
8
0.2018
0.1949
0.2280
0.2296
9
0.1953
0.1886
0.2532
0.2407
10
0.1899
0.1854
0.2286
0.2232
* excluded
5. Calculation
E = C × K × Fd × 20.9 / (20.9 − %O2), with K = 1.194 × 10−7 for NOx and 7.268 × 10−8 for CO. RA =
(|mean difference| + |CC|) / mean reference method × 100. CC = t × S / √n, t = 2.306 for nine runs.
Dmitri Ferguson
Project Manager, Kennebec Valley Source Testing
June 4, 2025
```

## RE\_Boiler\_4\_RATA\_dates.eml

[Open the file](inputs/RE_Boiler_4_RATA_dates.eml) · email, 3 KB

```
From: Keith Sorensen <keith.sorensen@haystackvalleyfoods.com>
To: Bonnie Snyder <bonnie.snyder@haystackvalleyfoods.com>
Cc: Dmitri Ferguson <dferguson@kennebecvalleysourcetesting.com>, Steven Long <steven.long@haystackvalleyfoods.com>
Date: Tue, 12 May 2026 15:42:00 -0400
Subject: RE: Boiler 4 RATA dates / summer shutdown

Bonnie,

Shutdown is fixed. SNCR contractor is booked and the potato contracts end when they end.

  Through Sun 7 June   normal, 105 to 112 klb/hr
  Mon 8 June           Line 2 stops. One fryer line finishing raw storage, about 45 klb/hr
  Fri 12 June 06:00    boiler off
  Mon 20 July          boiler back on, both lines by Wed 22 July
  After that           normal running, no outages planned except
                       26-27 Nov, 24-26 Dec, and the 2027 shutdown, which
                       starts Fri 11 June 2027

I can keep Line 2 running to the night of Wed 10 June if somebody gives me a
reason. That holds 105 or so. It means buying in raw, call it $11,000. I need to
know by Friday 22 May to get the trucks.

Keith Sorensen
Powerhouse Superintendent

-----Original Message-----
From: Dmitri Ferguson <dferguson@kennebecvalleysourcetesting.com>
Sent: Tuesday, May 12, 2026 10:18 AM
To: Bonnie Snyder <bonnie.snyder@haystackvalleyfoods.com>
Cc: Keith Sorensen <keith.sorensen@haystackvalleyfoods.com>
Subject: RE: Boiler 4 RATA dates / summer shutdown

Bonnie,

We are flat out in Rumford and Baileyville through Saturday 6 June. What I have:

  - Tue-Wed 9-10 June. I would have to split a crew, so base price ($9,200)
    plus $4,800. Need a PO by Friday 22 May.
  - Tue-Wed 23-24 June. Base price.
  - Tue-Wed 28-29 July. Base price.

Ten runs is one long day on your stack. The second day is cover for weather or
a bad run.

If you are down in June, don't sweat it. When a unit is off line the RATA can be
done in the quarter it starts back up. I would pencil in 28 July and save you
the $4,800.

Dmitri Ferguson
Kennebec Valley Source Testing

-----Original Message-----
From: Bonnie Snyder <bonnie.snyder@haystackvalleyfoods.com>
Sent: Monday, May 11, 2026 4:05 PM
To: Dmitri Ferguson <dferguson@kennebecvalleysourcetesting.com>; Keith Sorensen <keith.sorensen@haystackvalleyfoods.com>
Subject: Boiler 4 RATA dates / summer shutdown

Dmitri, Keith,

Last RATA was 14 May 2025. I need this year's date. Keith, send the shutdown
dates and loads. Dmitri, send your open dates and prices.

Bonnie Snyder
```
