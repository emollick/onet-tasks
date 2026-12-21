# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CEMS\_QAQC\_Plan\_Rev5\_2026-05-29.docx

[Open the file](output/CEMS_QAQC_Plan_Rev5_2026-05-29.docx) · Word document, 65 KB

**Continuous Emission Monitoring System**

**Quality Assurance / Quality Control Plan**

Boilers 1 and 2 (EU01 and EU02)

Central Utility Plant, Massabesic University

140 Candia Street, Manchester, New Hampshire 03109

Title V Operating Permit TV-0147

**Document KFES-MU-QAP-001, Revision 5**

May 29, 2026

Prepared for Massabesic University by

**Kelley Falls Energy Services, Inc.**

75 Bedford Street, Suite 400, Manchester, New Hampshire 03101

**Approvals**

| **Role**                                                                                  | **Name**        | **Signature** | **Date** |
|-------------------------------------------------------------------------------------------|-----------------|---------------|----------|
| Prepared by: Environmental Engineer, Kelley Falls Energy Services                         | Sophia Harrison |               |          |
| Reviewed by: Plant Manager, Kelley Falls Energy Services                                  | John Rose       |               |          |
| Approved by: Director, Environmental Compliance and Quality, Kelley Falls Energy Services | Peggy Boyd      |               |          |
| Accepted for the Owner: Director of Utilities and Energy, Massabesic University           | Carol Castro    |               |          |

**Revision history**

| **Rev.** | **Date**   | **Description**                                                                                                                                                                                                                                                                                       | **Sections**            |
|----------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| 0        | 10/05/2009 | Initial issue with start-up of CEMS on Boilers 1 and 2                                                                                                                                                                                                                                                | All                     |
| 1        | 02/17/2013 | DAHS replaced; calculation section rewritten                                                                                                                                                                                                                                                          | 2, 6                    |
| 2        | 06/30/2017 | Analyzers replaced on both boilers (Corvane 900 series). Operator changed to Kelley Falls Energy Services                                                                                                                                                                                             | All                     |
| 3        | 04/22/2021 | Annual review. Spare parts list updated; ULSD replaces No. 2 oil                                                                                                                                                                                                                                      | 2, 5, 6                 |
| 4        | 03/12/2024 | Annual review. Audit schedule, contacts and DAHS version updated                                                                                                                                                                                                                                      | 1, 2, 4, App. D, App. E |
| 5        | 05/29/2026 | New Boiler 2 CEMS (Halvorsen HX-400 series, April 2026) described separately from Boiler 1. Limits and gas concentrations given in ppm and percent O2. Comments B1 to B9 in the NHDES letter of May 8, 2026 answered. Annual review of May 12, 2026 included. Each change is listed on the next page. | All                     |

**Contents**

[1 Introduction [4](#introduction)](#introduction)

[2 System description [5](#system-description)](#system-description)

[3 Calibration and calibration drift [7](#calibration-and-calibration-drift)](#calibration-and-calibration-drift)

[4 Accuracy audits [9](#accuracy-audits)](#accuracy-audits)

[5 Preventive maintenance [12](#preventive-maintenance)](#preventive-maintenance)

[6 Data recording, calculation and reporting [14](#data-recording-calculation-and-reporting)](#data-recording-calculation-and-reporting)

[7 Corrective action [16](#corrective-action)](#corrective-action)

[8 Training and plan review [17](#training-and-plan-review)](#training-and-plan-review)

[Appendix A Daily calibration drift record [18](#appendix-a-daily-calibration-drift-record)](#appendix-a-daily-calibration-drift-record)

[Appendix B Cylinder gas audit record [20](#appendix-b-cylinder-gas-audit-record)](#appendix-b-cylinder-gas-audit-record)

[Appendix C Corrective action report [22](#appendix-c-corrective-action-report)](#appendix-c-corrective-action-report)

[Appendix D Calibration and audit gas cylinders in service [23](#appendix-d-calibration-and-audit-gas-cylinders-in-service)](#appendix-d-calibration-and-audit-gas-cylinders-in-service)

[Appendix E Contacts [24](#appendix-e-contacts)](#appendix-e-contacts)

**Changes in Revision 5**

Sources: B1 to B9 are the comments in the NHDES letter of May 8, 2026, and A1 to A5 its conditions of approval. “Review” is the annual plan review of May 12, 2026. “Halvorsen” is commissioning report FS-26-0418. “Permit” is TV-0147 as amended October 17, 2025.

| **Section** | **What changed**                                                                                                                                                                                                                                          | **Source**            |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| 1.2         | Performance Specification 4A added for CO on Boiler 2, and the NHDES letter of May 8, 2026 added. Table 1-1 gives limits for each boiler; Boiler 2 limits are now 0.036 and 0.10 lb/MMBtu NOx and 100 ppmvd CO. NOx limit on days with both fuels stated. | B1, Permit            |
| 1.3         | Jerry Hamilton is CEMS Technician. The shift supervisor on duty is the backup. Arjun Le’s title updated.                                                                                                                                                  | Review                |
| 1.4         | Submittal of revisions to the Department and prior approval of span and equipment changes stated.                                                                                                                                                         | Permit                |
| 2.1 to 2.3  | The two systems are no longer described as identical. Separate analyzer inventories (Tables 2-1 and 2-2) and a comparison of the sample systems (Table 2-3).                                                                                              | B1, A1, Halvorsen     |
| 2.4, 2.5    | StackLedger version 7.1. New Section 2.5 on NOx range switching, Boiler 2.                                                                                                                                                                                | B1, A1, Halvorsen     |
| 3.1         | Check times 05:00 (Boiler 1) and 05:30 (Boiler 2). Gas enters at the probe. Both Boiler 2 NOx ranges checked every day. Gas levels in ppm and percent O2 (Table 3-1) and the sequence for each boiler (Table 3-2).                                        | Review, A2, Halvorsen |
| 3.2         | Drift read first in ppm; span for each range stated.                                                                                                                                                                                                      | B2                    |
| 3.3         | Table 3-3 gives every limit in ppm or percent O2. Log entry and search for cause after two days in a row above the specification.                                                                                                                         | B2, Review            |
| 3.4         | Start and end of out-of-control periods defined for drift and for failed audits. Treatment of data stated. Each Boiler 2 NOx range treated as a separate monitor.                                                                                         | B3, A4                |
| 4.1         | Schedule extended through the second quarter of 2027, with 2026 audits shown. Boiler 2 RATA and high range audit rules added.                                                                                                                             | B5, A3, A5, Review    |
| 4.2         | Audit windows in ppm and percent O2. Three challenges at each point, alternating, with gas entering at the probe. Criterion completed with the 5 ppm alternative. Table 4-3 gives the allowable difference for the cylinders in service.                  | B4, Review            |
| 4.3         | RATA criteria for each boiler, including PS-4A for CO on Boiler 2.                                                                                                                                                                                        | B6, A3                |
| 4.4         | Allowable difference to be worked out again when an audit cylinder is replaced.                                                                                                                                                                           | B4                    |
| 5           | Separate maintenance schedule and spare parts list for Boiler 2. Boiler 1 tasks unchanged; its minimum stock is lower.                                                                                                                                    | B7, Review, Halvorsen |
| 6.1, 6.2    | Probe blowback data excluded. NOx range used in the calculation and the limit for days with both fuels stated. Equations and F factors unchanged.                                                                                                         | Halvorsen, Permit     |
| 6.3, 6.4    | Out-of-control data do not count toward availability. Status codes H and B added for Boiler 2.                                                                                                                                                            | B3, Halvorsen         |
| 6.5         | Percentage data availability added to the quarterly report. NOx ranges listed separately in the DAR.                                                                                                                                                      | Permit, A4            |
| 6.6         | Electronic CEMS log, scanning of forms within five working days, nightly DAHS backup.                                                                                                                                                                     | Review                |
| 7           | Field service for each boiler. Notice to the Department by the next business day. Action after excessive audit inaccuracy in two consecutive quarters (Section 7.3).                                                                                      | B8, Review, Permit    |
| 8           | Courses completed on each system. Shift supervisors trained as backup.                                                                                                                                                                                    | Review                |
| App. A      | Separate form for each boiler, with limits in ppm and percent O2.                                                                                                                                                                                         | B9                    |
| App. B      | Separate form for each boiler, with audit windows in ppm and percent O2, six alternating runs and the 5 ppm criterion.                                                                                                                                    | B9, B4                |
| App. C      | Lines added for NOx range, start and end of the out-of-control period, and a failed audit in the previous quarter.                                                                                                                                        | B3, B8                |
| App. D      | Cylinders in service on May 12, 2026, by boiler and range.                                                                                                                                                                                                | B9                    |
| App. E      | Contacts updated. Halvorsen, control room and NHDES program engineer added.                                                                                                                                                                               | Review                |

#### 1 Introduction

##### 1.1 Purpose and scope

This plan sets out the quality assurance and quality control (QA/QC) program for the continuous emission monitoring systems (CEMS) that measure nitrogen oxides (NOx), carbon monoxide (CO) and oxygen (O2) in the stacks of Boilers 1 and 2 at the Massabesic University Central Utility Plant. It covers the sample probes, sample transport and conditioning equipment, analyzers, calibration gas system and data acquisition and handling system (DAHS).

Quality control is the set of routine activities that keep the data good: daily calibration checks, adjustment and preventive maintenance. Quality assurance is the periodic, independent check that quality control is working: cylinder gas audits (CGA) and relative accuracy test audits (RATA).

##### 1.2 Regulatory basis

The plan is required by Title V Operating Permit TV-0147 and is written to meet:

- 40 CFR Part 60, Appendix F, Procedure 1, Quality Assurance Requirements for Gas Continuous Emission Monitoring Systems Used for Compliance Determination;

- 40 CFR Part 60, Appendix B, Performance Specifications (PS) 2 (NOx, both boilers), 3 (O2, both boilers), 4 (CO, Boiler 1) and 4A (CO, Boiler 2);

- 40 CFR 60.13 and 40 CFR Part 60, Subpart Db;

- New Hampshire Code of Administrative Rules Env-A 808, Continuous Emission Monitoring; and

- the conditions in the letter of May 8, 2026 from the New Hampshire Department of Environmental Services (NHDES, the Department) approving the Boiler 2 CEMS.

The CEMS is used to demonstrate continuous compliance with the limits in Table 1-1.

Table 1-1 Emission limits monitored by CEMS

| **Boiler**      | **Pollutant** | **Natural gas**    | **ULSD**           | **Averaging period**                    |
|-----------------|---------------|--------------------|--------------------|-----------------------------------------|
| Boiler 1 (EU01) | NOx           | 0.10 lb/MMBtu      | 0.15 lb/MMBtu      | 30 boiler operating day rolling average |
|                 | CO            | 200 ppmvd at 3% O2 | 200 ppmvd at 3% O2 | 24-hour block average                   |
| Boiler 2 (EU02) | NOx           | 0.036 lb/MMBtu     | 0.10 lb/MMBtu      | 30 boiler operating day rolling average |
|                 | CO            | 100 ppmvd at 3% O2 | 100 ppmvd at 3% O2 | 24-hour block average                   |

On a boiler operating day when both fuels are fired, the NOx limit is prorated by the heat input from each fuel (Section 6.2).

##### 1.3 Responsibilities

Table 1-2 Roles and responsibilities

| **Role**                                              | **Name**                 | **Responsibilities**                                                                                                       |
|-------------------------------------------------------|--------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Plant Manager (KFES)                                  | John Rose                | Overall operation of the CEMS. Provides staff, parts and outage time. Notified of every out-of-control period.             |
| CEMS Technician (KFES)                                | Jerry Hamilton           | Daily calibration review, adjustment, preventive maintenance, CGAs, cylinder control, CEMS log, corrective action reports. |
| Backup to the CEMS Technician (KFES)                  | Shift supervisor on duty | Covers the CEMS Technician’s duties during absence. Reached through the control room, staffed at all hours.                |
| Environmental Engineer (KFES)                         | Sophia Harrison          | Maintains this plan. Reviews drift and audit results, schedules RATAs, prepares quarterly and semiannual reports.          |
| Director, Environmental Compliance and Quality (KFES) | Peggy Boyd               | Approves this plan. Independent review of audit results.                                                                   |
| Director of Utilities and Energy (University)         | Carol Castro             | Owner’s representative. Accepts this plan and signs submittals to the Department.                                          |
| Associate Director, EHS Compliance (University)       | Arjun Le                 | Receives copies of reports and corrective action reports. Keeps the permit file.                                           |

##### 1.4 Document control

The Environmental Engineer holds the master copy. Controlled copies are kept in the CEMS shelter, the plant control room and the University permit file. The plan is reviewed at least once each calendar year and whenever monitoring equipment, spans, procedures, permit conditions or staff change. Revisions are submitted to the Department. Superseded copies are marked and kept for five years.

Span values, and any change of analyzer, range or sampling location, need the Department’s written approval before they are used (Permit Condition C.4).

#### 2 System description

##### 2.1 Sources

Boilers 1 and 2 are water-tube boilers rated at 118 MMBtu/h each. Both fire natural gas as the primary fuel and ultra-low sulfur diesel (ULSD) as backup. Boiler 2 has had a low-NOx burner with flue gas recirculation since September 2025. Each boiler exhausts through its own stack and has its own dedicated extractive CEMS. Both systems are housed in a climate-controlled shelter at the base of the stacks.

The two systems are different. Boiler 1 has a Corvane Analytical 900 series system, with analyzers installed in 2017. Boiler 2 has a Halvorsen Instruments HX-400 series system installed in April 2026. Spans, limits, cylinders and parts for one boiler must not be used for the other, except the two O2 audit cylinders, which are shared.

##### 2.2 Analyzers

Table 2-1 Boiler 1 analyzers (Corvane Analytical)

| **Parameter** | **Model** | **Principle**                    | **Span**      | **Serial no.** |
|---------------|-----------|----------------------------------|---------------|----------------|
| NOx           | 910       | Chemiluminescence, NO2 converter | 0–500 ppmvd   | 910-17-0426    |
| CO            | 930       | Gas filter correlation infrared  | 0–500 ppmvd   | 930-17-0318    |
| O2            | 950       | Paramagnetic                     | 0–25% O2, dry | 950-17-0209    |

Boiler 1 system response time to 95 percent of a step change, measured from the probe, is 105 seconds (checked February 2026).

Table 2-2 Boiler 2 analyzers (Halvorsen Instruments)

[TABLE]

\* Measured with gas introduced at the probe, upscale and downscale; the longer time is shown.

##### 2.3 Sample system

Each system draws sample through a heated probe, a heated line and a two-stage chiller. Dry sample goes to the analyzers and condensate is removed by pump. Calibration and audit gases enter at the probe, upstream of the probe filter, on both boilers. Table 2-3 gives the settings.

Table 2-3 Sample system settings

| **Item**              | **Boiler 1**                                                       | **Boiler 2**                                                                                                                                      |
|-----------------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| Probe and filter      | Heated stainless steel probe, 2-micron ceramic filter              | Heated probe HXP-12, s/n HXP12-25-0340, 2-micron sintered filter                                                                                  |
| Heated line           | 250 ± 15 °F                                                        | 320 ± 15 °F (85 ft)                                                                                                                               |
| Chiller               | Two-stage thermoelectric, 39 °F or lower                           | Two-stage, set at 36 °F. Normal 34 to 39 °F; alarm at 41 °F                                                                                       |
| Flow to each analyzer | 1.0 L/min                                                          | 0.8 ± 0.1 L/min                                                                                                                                   |
| Probe cleaning        | Back-purged by hand with instrument air during monthly maintenance | Automatic blowback with instrument air for 60 seconds every 4 hours. The PLC holds the readings for 3 minutes afterward while the sample recovers |
| Gas entry point       | At the probe, upstream of the filter                               | At the probe, upstream of the filter, through one manifold                                                                                        |

##### 2.4 Data acquisition and handling system

The DAHS for both boilers is StackLedger version 7.1 (upgraded April 15, 2026) running on a dedicated workstation in the control room, with a programmable logic controller (PLC) in the shelter. The PLC controls the calibration sequence, reads the analyzers every 10 seconds and holds 30 days of one-minute averages if the link to the workstation is lost.

##### 2.5 NOx range switching, Boiler 2

The Boiler 2 NOx analyzer reports both ranges to the PLC all the time. The PLC chooses which range to record from the fuel selector position and the low range reading. Boiler 1 has one NOx range and does not switch.

Table 2-4 NOx range recorded, Boiler 2

| **Fuel**    | **Condition**                       | **Range recorded**                                                                                                | **Status code** |
|-------------|-------------------------------------|-------------------------------------------------------------------------------------------------------------------|-----------------|
| Natural gas | Normal operation                    | Low, 0–100 ppm                                                                                                    | V               |
| Natural gas | Low range reading goes above 95 ppm | High, 0–200 ppm, until the reading has stayed below 85 ppm for 5 minutes. Recording then returns to the low range | H               |
| ULSD        | At all times                        | High, 0–200 ppm                                                                                                   | H               |

#### 3 Calibration and calibration drift

##### 3.1 Daily calibration drift check

The calibration drift (CD) of every analyzer is checked automatically every day, including days when the boiler is not operating if the CEMS is energized. The check starts at 05:00 on Boiler 1 and at 05:30 on Boiler 2. On Boiler 2 both NOx ranges are checked every day, whichever fuel is fired.

Calibration gas is introduced at the probe, upstream of the probe filter, and held until the response is stable. On Boiler 2 each gas is held for 4 minutes and the last minute is averaged. Two levels are checked:

- Zero level: 0 to 20 percent of span. Zero-grade nitrogen is used.

- High level: 50 to 100 percent of span. Cylinders are ordered at about 80 to 85 percent of span.

Table 3-1 Calibration gas levels

| **Boiler** | **Analyzer and range** | **Span** | **Zero level** | **High level** | **Order high level at about** |
|------------|------------------------|----------|----------------|----------------|-------------------------------|
| Boiler 1   | NOx                    | 500 ppm  | 0 to 100 ppm   | 250 to 500 ppm | 400 ppm                       |
|            | CO                     | 500 ppm  | 0 to 100 ppm   | 250 to 500 ppm | 400 ppm                       |
|            | O2                     | 25% O2   | 0 to 5% O2     | 12.5 to 25% O2 | 20.9% O2                      |
| Boiler 2   | NOx low                | 100 ppm  | 0 to 20 ppm    | 50 to 100 ppm  | 80 to 85 ppm                  |
|            | NOx high               | 200 ppm  | 0 to 40 ppm    | 100 to 200 ppm | 160 to 170 ppm                |
|            | CO                     | 200 ppm  | 0 to 40 ppm    | 100 to 200 ppm | 160 to 170 ppm                |
|            | O2                     | 25% O2   | 0 to 5% O2     | 12.5 to 25% O2 | 20.9% O2                      |

Table 3-2 Daily calibration sequence, with cylinder values in service on May 12, 2026

| **Step** | **Boiler 1, starts 05:00**                             | **Boiler 2, starts 05:30**                                        |
|----------|--------------------------------------------------------|-------------------------------------------------------------------|
| 1        | Zero nitrogen: NOx, CO and O2, zero level              | Zero nitrogen: NOx low, NOx high, CO and O2, zero level           |
| 2        | NOx 405 ppm / CO 402 ppm blend: NOx and CO, high level | NOx 84.6 ppm: NOx low range, high level                           |
| 3        | O2 20.9%: O2, high level                               | NOx 171 ppm / CO 168 ppm blend: NOx high range and CO, high level |
| 4        | None                                                   | O2 20.9%: O2, high level                                          |
| Time     | About 15 minutes                                       | About 16 minutes                                                  |

##### 3.2 Calculation of drift

Drift is first read in the units of the analyzer, as the absolute difference \|R − A\|, where R is the analyzer response and A is the cylinder value. This is the figure to compare with Table 3-3. For O2 it is in percent O2.

For NOx and CO, drift is also reported in percent of span:

CD = \|R − A\| ÷ S × 100

where CD is drift in percent of span and S is the span of the range being checked: 500 ppm for NOx and CO on Boiler 1, 100 ppm for NOx low range on Boiler 2, and 200 ppm for NOx high range and CO on Boiler 2. For example, a response of 88.1 ppm to the 84.6 ppm cylinder is a drift of 3.5 ppm, or 3.5 percent of the 100 ppm span.

##### 3.3 Drift specifications and adjustment

Table 3-3 Calibration drift limits, for both zero and high level

| **Boiler** | **Analyzer and range** | **Span** | **Performance specification** | **Drift specification** | **Adjustment required above** | **Out of control above, any one check** |
|------------|------------------------|----------|-------------------------------|-------------------------|-------------------------------|-----------------------------------------|
| Boiler 1   | NOx                    | 500 ppm  | PS-2                          | 12.5 ppm                | 25.0 ppm                      | 50.0 ppm                                |
|            | CO                     | 500 ppm  | PS-4                          | 25.0 ppm                | 50.0 ppm                      | 100.0 ppm                               |
|            | O2                     | 25% O2   | PS-3                          | 0.5% O2                 | 1.0% O2                       | 2.0% O2                                 |
| Boiler 2   | NOx low                | 100 ppm  | PS-2                          | 2.5 ppm                 | 5.0 ppm                       | 10.0 ppm                                |
|            | NOx high               | 200 ppm  | PS-2                          | 5.0 ppm                 | 10.0 ppm                      | 20.0 ppm                                |
|            | CO                     | 200 ppm  | PS-4A                         | 10.0 ppm                | 20.0 ppm                      | 40.0 ppm                                |
|            | O2                     | 25% O2   | PS-3                          | 0.5% O2                 | 1.0% O2                       | 2.0% O2                                 |

These figures are 2.5, 5 and 10 percent of span for NOx and 5, 10 and 20 percent of span for CO. An analyzer above the “adjustment required” figure on five consecutive daily checks is also out of control (Section 3.4).

The technician reviews the results at the start of the day shift. An analyzer whose drift is above the specification but not above the adjustment figure is watched and may be adjusted at the technician’s discretion. If drift is above the specification on two days in a row, the technician opens an entry in the CEMS log and looks for the cause, even if no adjustment is required.

An analyzer whose zero or high-level drift is above the adjustment figure must be adjusted and the check repeated. The as-found values are always recorded before any adjustment.

##### 3.4 Out-of-control condition

An analyzer is out of control when its zero or high-level drift is above the out-of-control figure in Table 3-3 on any one check (four times the specification), when its zero or high-level drift is above the adjustment figure on five consecutive daily checks (twice the specification), or when it fails an accuracy audit under Section 4. The period begins and ends as follows (Procedure 1, Sections 4.3 and 5.2).

Table 3-4 Beginning and end of an out-of-control period

| **Cause**                                                          | **Begins**                                                 | **Ends**                                                                                                                    |
|--------------------------------------------------------------------|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Drift above the out-of-control figure on any one check             | When the daily check before the failed check was completed | When a drift check after corrective action is completed with both zero and high level at or below the out-of-control figure |
| Drift above the adjustment figure on five consecutive daily checks | When the fifth check is completed                          | When a drift check after corrective action is completed with both zero and high level at or below the adjustment figure     |
| Failed CGA                                                         | When sampling for the failed audit is completed            | When sampling for the next successful audit is completed                                                                    |
| Failed RATA                                                        | When sampling for the failed RATA is completed             | When sampling for the next successful RATA is completed. A CGA is not enough                                                |

In the first case the period reaches back to the day before. For example, if the 05:30 check on Tuesday fails, the period begins when Monday’s check was completed. An analyzer brought back within the out-of-control figure but still above the adjustment figure must still be adjusted (Section 3.3).

Data from an out-of-control period are coded O in the DAHS from the beginning of the period. They are not used to calculate compliance with the emission limits and do not count toward the minimum data availability in Section 6.3. The period is reported as CEMS downtime and listed in the data assessment report (Section 6.5). The technician takes corrective action under Section 7.

When an O2 analyzer is out of control, NOx in lb/MMBtu and CO at 3 percent O2 cannot be calculated for that boiler, and those averages are not valid either.

On Boiler 2 each NOx range is treated as a separate monitor. An out-of-control condition on one range does not invalidate data from the other. The high range is approved for ULSD and for readings above the low range; it is not used to fill gaps in low range data on natural gas.

#### 4 Accuracy audits

##### 4.1 Audit schedule

The accuracy of each CEMS is audited once every calendar quarter. A RATA is done at least once every four calendar quarters. CGAs are done in the other three. Successive quarterly audits are at least two months apart.

Boiler 2 has these further requirements from the Department’s letter of May 8, 2026:

- The RATA may be done on natural gas only, on the low NOx range.

- The high NOx range is audited by CGA in every calendar quarter in which the boiler operates, including the quarter of the RATA.

- The certification RATA of April 28, 2026 is accepted as the accuracy audit for the second quarter of 2026. The next RATA is due no later than the second quarter of 2027.

Table 4-1 Accuracy audit schedule

[TABLE]

The last Boiler 1 RATA was completed on August 19, 2025. After the RATA of August 2026, the next Boiler 1 RATA is due no later than the third quarter of 2027.

##### 4.2 Cylinder gas audit

Each analyzer and range is challenged with audit gas at two points. Audit gases are introduced at the probe, upstream of the probe filter, on both boilers.

Table 4-2 CGA audit points: permitted cylinder concentrations

| **Boiler** | **Analyzer and range**               | **Audit point 1** | **Audit point 2** |
|------------|--------------------------------------|-------------------|-------------------|
| Boiler 1   | NOx and CO (span 500 ppm)            | 100 to 150 ppm    | 250 to 300 ppm    |
|            | O2                                   | 4 to 6% O2        | 8 to 12% O2       |
| Boiler 2   | NOx low range (span 100 ppm)         | 20 to 30 ppm      | 50 to 60 ppm      |
|            | NOx high range and CO (span 200 ppm) | 40 to 60 ppm      | 100 to 120 ppm    |
|            | O2                                   | 4 to 6% O2        | 8 to 12% O2       |

For NOx and CO, point 1 is 20 to 30 percent of span and point 2 is 50 to 60 percent of span.

Procedure:

1.  Check that each audit cylinder is certified, not expired and above 150 psig, and that its value is within Table 4-2. Use a separate cylinder for each audit point. Do not dilute the gas.

2.  Operate the CEMS in its normal sampling mode with all conditioning equipment in service. Confirm that the DAHS codes the data C.

3.  Introduce the gas at the probe and hold it until the response is stable. Record the reading.

4.  Run each audit point three times, alternating: point 1, point 2, point 1, point 2, point 1, point 2. This is six challenges for each analyzer and range. Do not run the same point twice in succession.

5.  Average the three readings at each point and compare the result with the criterion below and Table 4-3.

6.  Record the results on the form for that boiler in Appendix B. If any point fails, follow Sections 3.4 and 7.

Accuracy is calculated as:

A = (Cm − Ca) ÷ Ca × 100

where Cm is the average CEMS response and Ca is the certified cylinder value. The result is acceptable when:

- NOx and CO: the difference \|Cm − Ca\| is no more than 15 percent of Ca or 5 ppm, whichever is greater. The 5 ppm figure governs when Ca is below 33.3 ppm.

- O2: the difference \|Cm − Ca\| is no more than 15 percent of Ca.

Table 4-3 Allowable difference for the audit cylinders in service on May 12, 2026

| **Boiler** | **Analyzer and range** | **Audit point** | **Cylinder no.** | **Certified value (Ca)** | **Allowable difference** | **Acceptable average (Cm)** |
|------------|------------------------|-----------------|------------------|--------------------------|--------------------------|-----------------------------|
| Boiler 1   | NOx                    | 1               | CSG-44310        | 124 ppm                  | ±18.60 ppm               | 105.40 to 142.60 ppm        |
|            | NOx                    | 2               | CSG-53702        | 276 ppm                  | ±41.40 ppm               | 234.60 to 317.40 ppm        |
|            | CO                     | 1               | CSG-44310        | 126 ppm                  | ±18.90 ppm               | 107.10 to 144.90 ppm        |
|            | CO                     | 2               | CSG-53702        | 274 ppm                  | ±41.10 ppm               | 232.90 to 315.10 ppm        |
|            | O2                     | 1               | CSG-39115        | 5.02% O2                 | ±0.75% O2                | 4.27 to 5.77% O2            |
|            | O2                     | 2               | CSG-39118        | 10.04% O2                | ±1.50% O2                | 8.54 to 11.54% O2           |
| Boiler 2   | NOx low                | 1               | CSG-66040        | 25.2 ppm                 | ±5.00 ppm                | 20.20 to 30.20 ppm          |
|            | NOx low                | 2               | CSG-66041        | 55.3 ppm                 | ±8.29 ppm                | 47.01 to 63.59 ppm          |
|            | NOx high               | 1               | CSG-66045        | 50.4 ppm                 | ±7.56 ppm                | 42.84 to 57.96 ppm          |
|            | NOx high               | 2               | CSG-66046        | 111 ppm                  | ±16.65 ppm               | 94.35 to 127.65 ppm         |
|            | CO                     | 1               | CSG-66045        | 50.1 ppm                 | ±7.51 ppm                | 42.59 to 57.61 ppm          |
|            | CO                     | 2               | CSG-66046        | 109 ppm                  | ±16.35 ppm               | 92.65 to 125.35 ppm         |
|            | O2                     | 1               | CSG-39115        | 5.02% O2                 | ±0.75% O2                | 4.27 to 5.77% O2            |
|            | O2                     | 2               | CSG-39118        | 10.04% O2                | ±1.50% O2                | 8.54 to 11.54% O2           |

The allowable difference is 15 percent of the certified value, except at NOx low range point 1, where 5 ppm is greater. Figures are rounded down at the second decimal place.

In the quarter of the Boiler 2 RATA, only the NOx high range is audited by CGA, with cylinders CSG-66045 and CSG-66046.

##### 4.3 Relative accuracy test audit


… (the rest is in the original file)

## Response\_to\_NHDES\_Comments\_B1-B9.docx

[Open the file](output/Response_to_NHDES_Comments_B1-B9.docx) · Word document, 40 KB

**Response to Department Comments B1 to B9**

CEMS QA/QC Plan, KFES-MU-QAP-001, Revision 5, May 29, 2026

Central Utility Plant, Massabesic University. Boilers 1 and 2 (EU01 and EU02), Title V Operating Permit TV-0147

Reference: letter from the New Hampshire Department of Environmental Services, Air Resources Division, May 8, 2026, Part B

[TABLE]
