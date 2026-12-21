# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B4\_CEMS\_QAQC\_Plan\_Rev6.docx

[Open the file](output/B4_CEMS_QAQC_Plan_Rev6.docx) · Word document, 148 KB

**Haystack Valley Foods, Inc.**

**Mapleton Plant, Mapleton, Maine**

**Boiler 4 Continuous Emission Monitoring System**

**Quality Assurance / Quality Control Plan**

**Revision 6, 21 May 2026**

License A-0847-70-K-A, Condition (17). Replaces Revision 5 in full. In force from the date of approval below.

| **Role**    | **Name**                                             | **Signature** | **Date** |
|-------------|------------------------------------------------------|---------------|----------|
| Prepared by | Air Program Engineer, CEMS QA Coordinator            |               |          |
| Reviewed by | Steven Long, Instrument & Controls Supervisor        |               |          |
| Reviewed by | Bonnie Snyder, Director, Environmental Compliance    |               |          |
| Approved by | Samuel White, VP Manufacturing, Responsible Official |               |          |

##### Revision history

| **Rev** | **Date**    | **Change**                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3       | Aug 2016    | New NOx analyzer (Halden 4200).                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 4       | Nov 2019    | DAS replaced. Drift limits moved from analyzer to DAS alarm.                                                                                                                                                                                                                                                                                                                                                                                                      |
| 5       | 13 Mar 2023 | O2 analyzer replaced. Alternate cal gas route for bad weather added. Editorial.                                                                                                                                                                                                                                                                                                                                                                                   |
| 6       | 21 May 2026 | Full rewrite. Reflects License Amendment \#3: new NOx limit, NOx span value and gases from the 2026 restart. NOx drift limits set to PS 2. Out-of-control rules, cylinder gas audit criteria and audit timing set to Procedure 1. All audits run through the probe: the rack route added in Rev 5 is withdrawn. Weekly probe check, corrective action program, spare parts inventory, restart checks and full forms added. Roles updated. Records kept six years. |

##### The Department’s comments of 6 May 2026

| **Comment**                                                                         | **Where it is answered**                                                                                               |
|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| 1\. Reflect Amendment \#3: the amended limits and the CEMS configuration under each | Sections 3.5 to 3.7. Limits for each setup are repeated where they are used: Sections 5, 6.2 and 9.4, and Attachment B |
| 2\. Staff who no longer hold their roles                                            | Section 2                                                                                                              |
| 3\. Spare parts inventory in the plan                                               | Section 10.2                                                                                                           |
| 4\. A corrective action program                                                     | Section 11 and form QA-5. Out-of-control rules in Section 12                                                           |
| 5\. Procedures a qualified newcomer can follow, with forms                          | Sections 3 to 9, written step by step. All forms in Attachment A                                                       |
| Dates of the accuracy audits for the next four calendar quarters                    | Section 9.2                                                                                                            |

#### Contents

1\. Purpose and use of this plan 3

2\. Responsibilities 4

3\. The system and its setup 5

4\. Safety and working rules 8

5\. Calibration gases 8

6\. Daily calibration drift check 9

7\. Analyzer calibration 10

8\. Weekly round and probe check 11

9\. Accuracy audits 12

10\. Preventive maintenance and spare parts 15

11\. Corrective action program 16

12\. Out-of-control periods 18

13\. Data, calculations and reports 18

14\. Records 19

15\. Plan review 20

Attachment A. Forms 21

> QA-1 Daily calibration drift check 21
>
> QA-2 Weekly round and probe check 22
>
> QA-3 Calibration adjustment 23
>
> QA-4 Cylinder gas audit 24
>
> QA-5 Corrective action and out-of-control record 26
>
> QA-6 Preventive maintenance 27
>
> QA-7 Setup change and restart 28
>
> QA-8 RATA checklist 29
>
> QA-9 Monthly cylinder and spare parts count 30

Attachment B. Calibration gas register and audit pass bands 31

#### 1. Purpose and use of this plan

##### 1.1 Purpose

This plan sets out how Haystack Valley Foods (HVF) keeps the Boiler 4 continuous emission monitoring system (CEMS) accurate and how it proves it. The CEMS measures NOx, CO and O2 and is used to show continuous compliance with the boiler’s NOx and CO limits. It must be followed whenever Boiler 4 operates.

A qualified technician who has never worked on this system should be able to run every check from this document. Read Sections 3 and 4 first. Each procedure names the form to fill in. The forms are in Attachment A.

##### 1.2 Rules this plan follows

| **Rule**                                                | **What it governs here**                                                       |
|---------------------------------------------------------|--------------------------------------------------------------------------------|
| License A-0847-70-K-A, Conditions (14) to (22)          | Limits, span values, availability, plan, reports, records, test notice         |
| 40 CFR 60.13                                            | Daily checks, valid hours                                                      |
| 40 CFR Part 60, Appendix B: PS 2, PS 3, PS 4            | Span, drift and relative accuracy for NOx, O2 and CO                           |
| 40 CFR Part 60, Appendix F, Procedure 1 (“Procedure 1”) | Quality control program, drift and accuracy assessment, out-of-control periods |
| 40 CFR Part 60, Appendix A: Methods 3A, 7E, 10 and 19   | Reference methods and the lb/MMBtu calculation                                 |

Where a limit below is marked “HVF”, it is the plant’s own early-warning limit and is stricter than the rule. If this plan and a rule differ, the rule applies: tell the CEMS QA Coordinator.

##### 1.3 The checks at a glance

| **When**                                            | **Check**                         | **Section** | **Form**   | **Done by**                                |
|-----------------------------------------------------|-----------------------------------|-------------|------------|--------------------------------------------|
| Every operating day, about 07:00                    | Calibration drift, zero and high  | 6           | QA-1       | DAS runs it, Technician reviews by 09:00   |
| On every restart                                    | Drift check and probe check       | 11.5        | QA-1, QA-7 | Technician                                 |
| Every week                                          | Round of the shelter, probe check | 8           | QA-2       | Technician                                 |
| When drift passes the adjust limit, or after repair | Analyzer calibration              | 7           | QA-3       | Technician                                 |
| Every month                                         | Cylinder and spare parts count    | 5, 10.2     | QA-9       | Technician                                 |
| Every calendar quarter                              | Accuracy audit: CGA, or RATA      | 9           | QA-4, QA-8 | Technician, stack test firm                |
| Every calendar quarter and at shutdown              | Preventive maintenance            | 10.1        | QA-6       | Technician                                 |
| On any fault or failed check                        | Corrective action                 | 11          | QA-5       | Technician, I&C Supervisor, QA Coordinator |

##### 1.4 Terms

| **Term**                      | **Meaning**                                                                                                                                      |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| CGA, RATA                     | Cylinder gas audit. Relative accuracy test audit, in which a stack test firm measures beside the CEMS.                                           |
| DAS                           | Data acquisition system. Its clock stays on Eastern Standard Time (EST) all year. Record all times in EST: in summer, plant time minus one hour. |
| Drift                         | Reading minus certified value on the daily check, at zero or high gas.                                                                           |
| Operating hour, operating day | A clock hour, or a calendar day, in which Boiler 4 burns fuel for any part of it.                                                                |
| Out of control                | A state defined by Procedure 1. While it lasts, the channel’s data may not be used for compliance or counted as available. See Section 12.       |
| Span value                    | The concentration that sets the drift limits and the gas concentrations. It is not the analyzer range.                                           |
| Setup A, Setup B              | The CEMS configuration until the 2026 annual shutdown, and from the first operation after it. See Section 3.5.                                   |

#### 2. Responsibilities

| **Role**                               | **Name**                       | **Duties**                                                                                                                                                                                                |
|----------------------------------------|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Responsible Official                   | Samuel White, VP Manufacturing | Approves this plan. Certifies quarterly and corrected reports. Provides the staff and budget the plan needs.                                                                                              |
| Director, Environmental Compliance     | Bonnie Snyder                  | Holds the license. Contact with the Maine DEP. Sends reports, deviation reports and RATA notices. Stands in for the QA Coordinator.                                                                       |
| CEMS QA Coordinator                    | Air Program Engineer           | Maintains this plan. Assesses every drift check and audit against it. Decides and records out-of-control periods. Declares the CEMS back in service after them. Plans audits. Prepares quarterly reports. |
| Instrument & Controls (I&C) Supervisor | Steven Long                    | Assigns trained technicians, including cover for absence. Approves repairs and purchases. Keeps gases and spare parts at the minimum stock. Controls DAS settings.                                        |
| CEMS Technician                        | Dylan Morris                   | Daily, weekly, monthly and quarterly checks. Cylinder gas audits. First response to faults. Keeps the logbook and forms.                                                                                  |
| Powerhouse Superintendent              | Keith Sorensen                 | Boiler operation. Tells the QA Coordinator of planned starts, stops and load changes. Holds load for audits.                                                                                              |

The person who runs an audit does not approve its result. The QA Coordinator checks the calculation and signs the form within two working days.

**Training.** Before working alone, a technician reads this plan and carries out each check once with a trained technician watching. Both sign the logbook.

#### 3. The system and its setup

##### 3.1 How it works

The CEMS is a dry extractive system. The pump (P-1) draws stack gas through a heated probe and 2-micron filter at the probe box, down a 210 ft heated umbilical to the shelter at grade, and through a chiller that removes the water. The pump then pushes the dry sample to the three analyzers on a common manifold. The DAS polls each analyzer every 10 seconds and computes one-minute and hourly averages.

(picture: Boiler 4 CEMS flow schematic)

Figure 1. Boiler 4 CEMS flow schematic (DWG B4-CEMS-01 rev C).

**The point to remember.** Everything from the probe to the pump is under vacuum. A loose joint there lets outside air in. That air lowers NOx and CO and raises O2. Calibration gas can enter in two places, and only one of them will show this:

| **Valve** | **Where gas enters**                       | **What it tests**                                             | **Used for**                                                                   |
|-----------|--------------------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------|
| SV-3      | At the probe, upstream of the probe filter | The whole system: filter, umbilical, chiller, pump, analyzers | All cylinder gas audits, the weekly probe check, restart checks                |
| SV-7      | At the rack manifold, after the pump       | The analyzers only                                            | The daily drift check, analyzer calibration, fault finding. **Never an audit** |

##### 3.2 Analyzers and tags

| **Channel** | **Make and model** | **Method**                            | **Installed** | **Range**                |
|-------------|--------------------|---------------------------------------|---------------|--------------------------|
| NOx         | Halden 4200        | Chemiluminescence, with NO2 converter | 2016          | 0 to 500 ppm, selectable |
| CO          | Halden 4800        | Gas filter correlation infrared       | 2014          | 0 to 2,000 ppm           |
| O2          | Servane 540        | Paramagnetic                          | 2022          | 0 to 25 %                |

| **Tag** | **Description**                                                                                      |
|---------|------------------------------------------------------------------------------------------------------|
| SV-3    | Solenoid valve, calibration gas to the probe. Selected from the DAS.                                 |
| SV-7    | Solenoid valve, calibration gas to the rack manifold. Selected from the DAS.                         |
| VG-1    | Vacuum gauge on the sample line between chiller and pump. The quickest sign of a leak or a blockage. |
| P-1     | Diaphragm sample pump, 2.0 L/min to the manifold.                                                    |

##### 3.3 Normal readings

Use these to judge what you see. Act on anything outside the “Act if” column, even if no alarm has sounded.

| **Item**                                          | **Normal**               | **Act if (HVF)**                                                                   |
|---------------------------------------------------|--------------------------|------------------------------------------------------------------------------------|
| VG-1, pump drawing from the probe at 2.0 L/min    | 9.9 to 10.4 in Hg        | Below 9.5: air leak. Above 11.0: blockage                                          |
| Sample flow                                       | 1.9 to 2.1 L/min         | Outside 1.8 to 2.2 L/min                                                           |
| Chiller temperature                               | 4 °C                     | Above 6 °C, or water past the chiller                                              |
| NOx photomultiplier cooler; converter             | 4 °C; 325 °C             | Analyzer alarm, or a clear change from last week                                   |
| Time to a stable reading, gas at SV-3             | About 110 to 125 seconds | Under 60 seconds: gas is not coming from the probe. Over 180: blockage or low flow |
| Time to a stable reading, gas at SV-7             | About 20 to 35 seconds   | Over 60 seconds                                                                    |
| Stack O2 at normal load (105 to 112 klb/hr steam) | About 6 to 7 %           | A step up of 1 % O2 or more at steady load                                         |
| O2 reading on NO/CO gas or zero gas at SV-3       | 0.0 to 0.2 %             | Above 0.5 %                                                                        |

##### 3.4 Emission calculation

Hourly emissions are calculated by Method 19 on a dry basis:

**E = C × K × Fd × 20.9 / (20.9 − %O2)**

E is lb/MMBtu and C is ppm by volume, dry. K is 1.194 × 10⁻⁷ for NOx (as NO2) and 7.268 × 10⁻⁸ for CO. Fd is 9,240 dscf/MMBtu. Both pollutants use the O2 reading, so an O2 fault makes the NOx and CO results invalid too.

##### 3.5 Emission limits and the CEMS setup under each

Amendment \#3 lowers the NOx limit when Boiler 4 first operates after the 2026 annual shutdown, and no later than 1 August 2026. The shutdown is planned from 12 June to 20 July 2026. Setup A applies up to the shutdown. Setup B must be in the DAS, with the new gases connected, before the boiler is lit. CO and O2 settings do not change.

| **Item**                                       | **Setup A: until the 2026 shutdown**  | **Setup B: from restart (planned 20 July 2026)** |
|------------------------------------------------|---------------------------------------|--------------------------------------------------|
| NOx limit, 30-day rolling                      | 0.30 lb/MMBtu                         | **0.15 lb/MMBtu**                                |
| CO limit, 30-day rolling                       | 0.45 lb/MMBtu                         | 0.45 lb/MMBtu                                    |
| Span value: NOx / CO / O2                      | 400 ppm / 1,000 ppm / 25 %            | **200 ppm** / 1,000 ppm / 25 %                   |
| Analyzer range: NOx / CO / O2                  | 0 to 500 / 0 to 2,000 ppm / 0 to 25 % | Unchanged                                        |
| NOx drift: adjust above / out of control above | 20 ppm / 40 ppm                       | **10 ppm / 20 ppm**                              |
| Daily high gas, NO / CO                        | 359.2 / 902 ppm                       | **180 / 900 ppm** (Section 5)                    |
| Audit gas, NOx Point 1 / Point 2               | 80 to 120 / 200 to 240 ppm            | **40 to 60 / 100 to 120 ppm**                    |
| Audit gas, CO Point 1 / Point 2                | 200 to 300 / 500 to 600 ppm           | Unchanged                                        |
| Boiler NOx control                             | As installed now                      | SNCR and revised overfire air added              |

##### 3.6 How the NOx span value is set

License Condition (15)C calls for the NOx span value to follow PS 2 for the limit in effect. PS 2 sets it at about twice the emission standard, rounded up to the next multiple of 10 or 100 ppm, with the standard not less than 30 percent of the span. The standard in ppm comes from the Section 3.4 equation at 6.44 % O2, the mean reference value of the May 2025 RATA.

| **Step**                                    | **Setup A** | **Setup B** |
|---------------------------------------------|-------------|-------------|
| Limit, lb/MMBtu                             | 0.30        | 0.15        |
| Same, as ppm NOx at 6.44 % O2               | 188.1       | 94.1        |
| Twice that                                  | 376         | 188         |
| Rounded up to the next 100: **span value**  | **400 ppm** | **200 ppm** |
| Standard as a share of span (at least 30 %) | 47 %        | 47 %        |

##### 3.7 Changing from Setup A to Setup B

Do this during the 2026 shutdown, after the last Setup A hour is recorded and before the boiler is lit. Record it on form QA-7, Part 1.

1.  Confirm with the control room that the boiler is off. Save a copy of the DAS settings and write the analyzer zero and span coefficients in the logbook.

2.  The I&C Supervisor changes the DAS: NOx span value 200 ppm, NOx adjust alarm 10 ppm, NOx out-of-control alarm 20 ppm, NOx limit 0.15 lb/MMBtu. Leave the analyzer range at 0 to 500 ppm.

3.  Remove the 359.2 ppm daily high cylinder. Fit the Setup B daily high cylinder. Type the certified NO and CO values from its tag into the DAS.

4.  Calibrate the NOx and CO analyzers (Section 7).

5.  Check linearity. Send each Setup B audit gas through SV-7 once. NOx must read within 10 ppm of the certified value and CO within 50 ppm (HVF).

6.  Run the probe check with zero and high gas through SV-3 (Section 8.2).

7.  The Technician and the QA Coordinator sign form QA-7. Only then may the boiler be lit.

#### 4. Safety and working rules

- **Toxic gas.** The NO/CO cylinders can harm you in a closed room. Wear a personal CO monitor in the shelter. Keep the ventilation on and the analyzer exhaust piped outside. If an alarm sounds, leave, then close the cylinder only if it is safe.

- **Nitrogen.** Zero gas displaces oxygen and has no smell. Use the same ventilation.

- **Cylinders.** Chain every cylinder. Cap it when the regulator is off. Use a regulator kept for NO/CO gas on NO/CO gas only.

- **Probe platform.** Get clearance from the control room and Safety first. Do not go up when Safety has closed the platform for ice, wind or lightning. No check is worth it: follow Section 9.5 instead.

- **Heat and electricity.** The probe, filter housing and umbilical are hot. Lock out power before opening the probe box, the heat trace or an analyzer.

- **Tell the control room** before and after any work that changes a reading. Write every visit in the logbook: time in EST, name, what you found, what you did.

#### 5. Calibration gases

NO/CO and O2 cylinders must be EPA Protocol gases with a current certificate. The balance gas is nitrogen. Zero gas is UHP nitrogen, zero grade. Dried instrument air (20.9 % O2) is the daily high gas for O2. Attachment B lists every cylinder and its pass band.

| **Use**       | **Channel** | **Allowed**         | **Setup A gas**        | **Setup B gas**        |
|---------------|-------------|---------------------|------------------------|------------------------|
| Daily zero    | All         | 0 to 20 % of span   | Zero N2                | Zero N2                |
| Daily high    | NOx         | 50 to 100 % of span | 359.2 ppm              | 180 ppm (170 to 190)   |
| Daily high    | CO          | 50 to 100 % of span | 902 ppm                | 900 ppm (850 to 950)   |
| Daily high    | O2          | 50 to 100 % of span | Instrument air, 20.9 % | Instrument air, 20.9 % |
| Audit Point 1 | NOx         | 20 to 30 % of span  | 101.6 ppm              | 50 ppm (45 to 55)      |
| Audit Point 2 | NOx         | 50 to 60 % of span  | 219.4 ppm              | 112 ppm                |
| Audit Point 1 | CO          | 20 to 30 % of span  | 251 ppm                | 296 ppm                |
| Audit Point 2 | CO          | 50 to 60 % of span  | 548 ppm                | 550 ppm (525 to 575)   |
| Audit Point 1 | O2          | 4 to 6 % O2         | 5.02 %                 | 5.02 %                 |
| Audit Point 2 | O2          | 8 to 12 % O2        | 9.97 %                 | 9.97 %                 |

In Setup B the two NO/CO audit cylinders cross over: the 50 ppm NO cylinder holds the high CO (550 ppm), and the 112 ppm NO cylinder holds the low CO (296 ppm). Check each tag before you write on the form.

**Rules**

- Keep audit cylinders for audits. Do not use them for the daily check. The one exception is below.

- Do not use a cylinder after its expiry date or below 150 psig. Tag it “Return” and take it out of the shelter.

- Enter the certified value from the tag in the DAS and on the form each time a cylinder is changed. A second person checks the entry.

- When a daily high cylinder is changed, run the new one at once. Drift must be within the limits of Section 6.2 before the old cylinder is removed from site.

- Keep one spare daily high cylinder and one spare zero cylinder. NO/CO blends take about six weeks to arrive. Order when the spare goes into use, or when an audit cylinder falls below 600 psig.

- One full audit uses about 150 psi from each audit cylinder.

**Stand-in for Setup B.** If the 180/900 ppm cylinder is not on site at restart, use CC-441207 (101.6 ppm, 50.8 percent of span) for the NOx daily high and CC-440101 (902 ppm) for CO. Record it on form QA-7. From then on CC-441207 may not be used for an audit.

#### 6. Daily calibration drift check

##### 6.1 Procedure

The DAS starts the check at about 07:00 EST on each day the boiler operates. It sends zero gas and then high gas through SV-7 and stores each reading before any adjustment. Review it by 09:00, every day including weekends and holidays. Record it on form QA-1.

1.  Open the daily check report in the DAS. Confirm that all three channels have a zero and a high reading with today’s date. Note the time the check was completed.

2.  For each channel and each level work out: drift = reading − certified value. Write both drifts on the form, with the sign.

3.  Compare the larger of the two with the limits in Section 6.2. Do this by hand. Do not rely on the DAS alarm alone.

4.  If either drift is above the adjust limit, add one to that channel’s “days in a row” count. If both are within it, set the count to 0.

5.  Act as Section 6.3 says.

6.  Read VG-1 and sample flow. Compare them with Section 3.3 and with yesterday.

7.  Initial the form.

**If the check did not run,** or a reading is missing, run it by hand at once: select SV-7 and zero gas in the DAS, wait at least three minutes for a steady reading, record it, then do the same with high gas (NO/CO cylinder, then instrument air for O2). Do not adjust anything until all readings are recorded.

**If the boiler was down at 07:00,** run the check by hand as soon as the boiler is operating, and before midnight of that day. Every operating day must have a completed check.

##### 6.2 Limits

| **Channel** | **Setup**    | **Drift specification** | **Adjust if drift is above (2 ×)** | **Out of control if drift is above (4 ×)** |
|-------------|--------------|-------------------------|------------------------------------|--------------------------------------------|
| NOx         | A (span 400) | 2.5 % of span: 10 ppm   | 20 ppm                             | 40 ppm                                     |
| NOx         | B (span 200) | 2.5 % of span: 5 ppm    | **10 ppm**                         | **20 ppm**                                 |
| CO          | A and B      | 5 % of span: 50 ppm     | 100 ppm                            | 200 ppm                                    |
| O2          | A and B      | 0.5 % O2                | 1.0 % O2                           | 2.0 % O2                                   |

The limits apply to zero and high drift separately, in both directions.

##### 6.3 What to do with the result

| **Result**                                                                           | **What it means**      | **What to do**                                                                        |
|--------------------------------------------------------------------------------------|------------------------|---------------------------------------------------------------------------------------|
| Both drifts within the adjust limit                                                  | In control             | Nothing more. Initial the form.                                                       |
| Drift above the specification but within the adjust limit, three days in a row (HVF) | Early warning          | Look for the cause. For NOx, check ozonator flow first. Adjust if it is still rising. |
| Either drift above the adjust limit                                                  | Adjustment is required | Adjust the analyzer the same day (Section 7). Repeat the check. Form QA-3.            |
| Either drift above the adjust limit on the fifth day in a row                        | **Out of control**     | Period starts when the fifth check was completed. Go to Section 11.                   |
| Either drift above the out-of-control limit on any one check                         | **Out of control**     | Period starts when the **previous** daily check was completed. Go to Section 11.      |

##### 6.4 Worked example

Setup B. The NOx daily high cylinder is certified at 180.0 ppm and reads 191.2 ppm. Zero gas reads 0.6 ppm. Zero drift is +0.6 ppm. High drift is 191.2 − 180.0 = +11.2 ppm. The adjust limit is 10 ppm and the out-of-control limit is 20 ppm. Adjust NOx today and repeat the check. The count for NOx goes from 0 to 1. Yesterday’s data stay valid.

#### 7. Analyzer calibration

Calibrate when drift passes the adjust limit, after any repair to an analyzer, when the span value changes, and at restart after the annual shutdown. Calibration corrects the analyzer only. It cannot correct a leak: if gas reads true at SV-7 and wrong at SV-3, do not touch the span, go to Section 8.3. Record the work on form QA-3.

1.  Write down the readings as found, before you change anything. They are part of the permanent record.

2.  Tell the control room. Put the channel in maintenance (status M) in the DAS.

3.  Check that the cylinder is in date and above 150 psig. Set its regulator at 25 psig, then trim it until sample flow reads 2.0 L/min.

4.  Select zero gas through SV-7. Wait at least three minutes, until the reading moves by less than 2 ppm (NOx), 5 ppm (CO) or 0.1 % (O2) in one minute. Set zero.

5.  Select high gas through SV-7: the NO/CO cylinder for NOx and CO, instrument air for O2. Wait for a steady reading as before. Set the span coefficient.

6.  Repeat zero and high gas **without adjusting**. Both must be within the drift specification in Section 6.2: 10 ppm NOx in Setup A, 5 ppm in Setup B, 50 ppm CO, 0.5 % O2 (HVF). If not, repeat steps 4 to 6 once. If it fails again, go to Section 11.

7.  Write the old and new coefficients and the repeat readings on form QA-3. If a span coefficient has moved by more than 10 percent from its value after the last annual calibration, tell the I&C Supervisor.

8.  Return the channel to service. Write in the logbook the time the repeat check was completed. If the channel was out of control, that time ends the period.

If the same channel needs adjusting more than twice in 30 days, open a corrective action (form QA-5) and find the cause.

#### 8. Weekly round and probe check

The daily check cannot see a fault between the probe and the pump. The weekly probe check can. Do it on the same day each week. Record it on form QA-2.

##### 8.1 Round

1.  Read and record VG-1 and sample flow with the pump drawing from the probe. If flow is off 2.0 L/min, set it first, then read VG-1. Compare both with Section 3.3 and with last week.

2.  Read the chiller temperature. Empty the drip pot and note how much water there is. Less water than usual at the same load can also mean air is getting in.

3.  Look at the sample line, filter and manifold after the chiller. Water there means stop and go to Section 11.

4.  Read the NOx analyzer’s cooler and converter temperatures and any analyzer alarms.

5.  Check the umbilical heat trace controller: on, at set point, no alarm since the last round.

6.  Write down each cylinder pressure. Order as Section 5 says.

7.  Check that the last seven days of form QA-1 are complete and that the DAS backup ran.

##### 8.2 Probe check

Zero gas holds no oxygen. If the O2 analyzer sees oxygen while zero gas floods the probe, outside air is getting in on the way down.

1.  Tell the control room. Put all three channels in maintenance (M).

2.  Open the zero gas cylinder. Set the regulator at 25 psig. Select zero gas and **SV-3** in the DAS.

3.  Wait five minutes. Note how long the reading takes to settle. It should be about two minutes.

4.  Record NOx, CO and O2.

5.  After any work on the probe, filter, umbilical, chiller or pump, and on every restart, repeat steps 2 to 4 with the daily NO/CO high gas through SV-3.

6.  Close the cylinder. Deselect SV-3. Wait for stack readings to return to their earlier level, then return the channels to service.

| **Gas at SV-3** | **Pass (HVF)**                                                                |
|-----------------|-------------------------------------------------------------------------------|
| Zero gas        | O2 at or below 0.5 %. NOx and CO zero within the adjust limits of Section 6.2 |
| NO/CO high gas  | NOx and CO each within 5 % of the certified value. O2 at or below 0.5 %       |

**If it fails:** check the cylinder valve, the regulator pressure and SV-3, and run it once more. If it fails again, treat it as a leak. Leave the channels in M from the time of the first failed check and go to Section 8.3.

**If no gas reaches the probe,** the calibration line is blocked or frozen. Repair it within the week. A blocked line means the next audit cannot be done.

**Do a probe check the same day** after a heat trace or chiller trip, a drop in VG-1 of 1 in Hg or more, a step up in O2 at steady load, or work of any kind at the probe box. A line that has gone cold can loosen its fittings.

##### 8.3 Finding and fixing an air leak

1.  With zero gas on at SV-3, write down O2. Switch to zero gas at SV-7. If O2 drops to 0.2 % or less, the leak is upstream of the pump. If it does not, check the gas and the manifold fittings.

2.  Start in the shelter. With the pump drawing from the probe, check each joint between the wall and the pump: chiller inlet and outlet, peristaltic drain tubing, drip pot, VG-1 connection. Snug each one and watch VG-1. It rises when the leak closes.

3.  If VG-1 does not recover, get clearance and go to the probe box. Lock out the heat trace. Check the umbilical fitting by wrench, not by hand. Check the probe O-rings and the filter housing.

4.  Remake a loose fitting with a new nut and new ferrules. Follow the fitting maker’s instructions: for most 3/8 in fittings, finger tight and then 1¼ turns by wrench. Hand tight is not acceptable.

5.  Block the sample path at the probe end and run the pump. Flow must fall to 0.1 L/min or less. If it does not, there is still a leak.

6.  Unblock the path. Restore heat and wait until the line is at temperature. Retighten the fitting once it is hot if the maker allows it. Set flow to 2.0 L/min. VG-1 must read 9.5 to 11.0 in Hg.

7.  Repeat the probe check with both gases. Then follow Section 11.4: if the system is out of control because of a failed audit, only a new passing audit ends the period.

8.  Check again 24 hours and one week later.

#### 9. Accuracy audits

##### 9.1 Timing rules

- Audit the CEMS at least once in every calendar quarter in which the boiler operates.

- Leave at least two months between one quarterly audit and the next.

- Do a RATA at least once every four calendar quarters. Count from the quarter of the last RATA, not from the calendar year. If the boiler operates at all in the fourth quarter, the RATA must be done in that quarter.

- The only exception is a boiler that does not operate at all in that fourth quarter. Then the RATA is done in the quarter it restarts.

- Use CGAs in the other quarters, and never more than three in a row.

- Plan each audit early enough to leave reserve dates in the same quarter.

- An audit run to close a corrective action is extra. It does not replace the quarterly audit.

##### 9.2 Planned audits

| **Quarter**       | **Audit** | **Planned date**           | **Reserve dates**             | **Setup** | **Notes**                                                                       |
|-------------------|-----------|----------------------------|-------------------------------|-----------|---------------------------------------------------------------------------------|
| Q2 2026 (current) | RATA      | Tue 9 and Wed 10 June 2026 | None: boiler off from 12 June | A         | Fourth quarter since the RATA of 14 May 2025. Normal load held for both days    |
| Q3 2026           | CGA       | Tue 18 August 2026         | Tue 25 August                 | B         | First audit at the 200 ppm span. Not before 10 August                           |
| Q4 2026           | CGA       | Tue 27 October 2026        | Tue 3 and 10 November         | B         | Before hard frost. Not before 25 October if the Q3 reserve date is used         |
| Q1 2027           | CGA       | Tue 2 March 2027           | Tue 9, 16 and 23 March        | B         | Through the probe in all weather (Section 9.5)                                  |
| Q2 2027           | RATA      | Tue 18 and Wed 19 May 2027 | 25 and 26 May; 1 and 2 June   | B         | 25 May or later if the Q1 audit slips to 23 March. Boiler off from 11 June 2027 |

The QA Coordinator sends the Department at least ten days’ written notice of every RATA (Condition (22)), and tells it if a date changes.

##### 9.3 Cylinder gas audit procedure

Allow four hours. You need two people if someone must go to the platform. Use form QA-4. **Do not adjust any analyzer before or during the audit.** The boiler should be at normal load so that the sample line is at its usual condition.

**Prepare**


… (the rest is in the original file)

## B4\_CEMS\_Supporting\_Workbook.xlsx

[Open the file](output/B4_CEMS_Supporting_Workbook.xlsx) · Excel workbook, 1.3 MB

**Sheet: Summary**

| Boiler 4 CEMS: what the record shows, 21 July 2025 to 10 May 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| All figures on this sheet are pulled from the other sheets. Blue = entered from a record. Black = formula. Times are EST, as in the DAS. |   |   |   |   |   |
| Availability (license minimum 90 %) |   |   |   |   |   |
|   | 2025 Q3 | 2025 Q4 | 2026 Q1 | 2026 Q2 to 10 May | 2026 Q2 at best |
| NOx | 0.6596 | 0.5304 | 0 | 0 | 0.292 |
| CO | 0.7054 | 0.5304 | 0 | 0 | 0.292 |
| As filed, both pollutants | 0.981 | 0.983 | 0.989 | not yet due |   |
| Audits |   |   |   |   |   |
| Audit | Gas entered at | Points failed (of 6) | Procedure 1 result | As filed | Ended (EST) |
| Q3 2025 | SV-3 | 6 | FAIL | Filed: pass | 2025-08-19 14:26 |
| Post-maint Sep 2025 | SV-3 | 0 | PASS | Not reported | 2025-09-09 11:52 |
| Q4 2025 | SV-3 | 6 | FAIL | Filed: pass | 2025-11-18 13:37 |
| Q1 2026 | SV-7 | 0 | Not valid | Filed: pass | 2026-02-10 10:41 |
| Out-of-control periods |   |   |   |   |   |
| Channel and cause | Start (EST) | End (EST) | Length, hours | NOx | CO |
| NOx drift, 5 in a row | 2025-07-31 07:13 | 2025-08-02 11:05 | 51.8667 | lost | - |
| NOx drift, above 4 x (ozonator) | 2025-08-11 07:11 | 2025-08-12 13:48 | 30.6167 | lost | - |
| All channels: failed audit, leak at probe box | 2025-08-19 14:26 | 2025-09-09 11:52 | 501.433 | lost | lost |
| O2 drift, above 4 x (relay) | 2025-10-21 07:16 | 2025-10-22 15:36 | 32.3333 | lost | lost |
| All channels: failed audit, leak. STILL OPEN | 2025-11-18 13:37 | 2026-05-11 | 4162.38 | lost | lost |
| NOx drift, 5 in a row (inside the period above) | 2026-02-27 07:11 | 2026-03-01 10:22 | 51.1833 | lost | - |
| Emissions, 30-day rolling |   |   |   |   |   |
|   | Limit | Highest, as recorded | Highest, valid hours only |   |   |
| NOx, lb/MMBtu | 0.3 | 0.2052 | 0.2067 |   |   |
| CO, lb/MMBtu | 0.45 | 0.2804 | 0.2962 |   |   |
| No sign of an exceedance. Outside air lowers the pollutant reading and raises the O2 reading together, and the lb/MMBtu calculation corrects for O2, so the leak hardly moves the result. The hours still cannot be used to show compliance. After 18 November 2025 there are no valid hours at all. |   |   |   |   |   |
| Also found |   |   |   |   |   |
| NOx drift was above the adjustment limit on 20 days and was not adjusted on 17 of them. |   |   |   |   |   |
| No daily check on four operating days: 1 Sep and 28 Nov 2025, 21 Jan and 5 Apr 2026. |   |   |   |   |   |
| NOx span after restart: 200 ppm. Drift limits become 10 ppm (adjust) and 20 ppm (out of control). |   |   |   |   |   |
| Gas to buy: 3 NO/CO bottles, \$1,920, and 2 zero gas. |   |   |   |   |   |
| RATA 9 to 10 June 2026: \$25,000 in all, \$15,800 more than a base-price date that would not comply. |   |   |   |   |   |

**Sheet: Availability**

| Data availability by pollutant and calendar quarter |   |   |   |   |   |
|---|---|---|---|---|---|
| Valid hours divided by boiler operating hours (License (16)). Minimum 90 %. Q2 2026 is to the end of 10 May. |   |   |   |   |   |
|   | 2025 Q3 | 2025 Q4 | 2026 Q1 | 2026 Q2 to 10 May | Basis |
| Key used in the formulas | 2025 Q3 | 2025 Q4 | 2026 Q1 | 2026 Q2 |   |
| Boiler operating hours | 1704 | 2108 | 2106 | 921 | DAS status V, M or Q |
| M hours (maintenance, malfunction) | 24 | 31 | 22 | 7 |   |
| Q hours (audit) | 8 | 4 | 2 | 0 |   |
| V hours (as the DAS marked them) | 1672 | 2073 | 2082 | 914 |   |
| V hours out of control, NOx | 548 | 955 | 2082 | 914 |   |
| V hours out of control, CO | 470 | 955 | 2082 | 914 |   |
| Valid hours, NOx | 1124 | 1118 | 0 | 0 |   |
| Valid hours, CO | 1202 | 1118 | 0 | 0 |   |
| AVAILABILITY, NOx | 0.6596 | 0.5304 | 0 | 0 | Both pollutants need O2, so an O2 fault counts against both |
| AVAILABILITY, CO | 0.7054 | 0.5304 | 0 | 0 |   |
| Meets 90 %, NOx? | NO | NO | NO | NO |   |
| Meets 90 %, CO? | NO | NO | NO | NO |   |
| Cross-check: valid flags in Hourly, NOx / CO agree? | OK | OK | OK | OK |   |
| Against the quarterly reports as filed |   |   |   |   |   |
|   | 2025 Q3 | 2025 Q4 | 2026 Q1 | 2026 Q2 | Reading |
| Operating hours, filed | 1704 | 2108 | 2106 | not yet due |   |
| M hours, filed | 24 | 31 | 22 | not yet due |   |
| Audit hours, filed | 8 | 4 | 2 | not yet due |   |
| Valid hours, filed | 1672 | 2073 | 2082 | not yet due |   |
| Availability, filed (both pollutants) | 0.981 | 0.983 | 0.989 | not yet due |   |
| Filed hours agree with the DAS? | Yes | Yes | Yes |   | The hour counts were copied correctly. The error is that out-of-control hours were counted as valid |
| Overstated, NOx (percentage points) | 32.1376 | 45.2639 | 98.9 |   |   |
| Overstated, CO (percentage points) | 27.5601 | 45.2639 | 98.9 |   |   |
| Sensitivity: if the Department also takes out the hours when the leak was present before each failed audit |   |   |   |   |   |
|   | 2025 Q3 | 2025 Q4 | 2026 Q1 | 2026 Q2 | Extra hours removed |
| Availability, NOx | 0.3011 | 0.4602 | 0 | 0 | 21 Jul to 19 Aug 2025 and 12 to 18 Nov 2025 |
| Availability, CO | 0.3011 | 0.4602 | 0 | 0 | 21 Jul to 19 Aug 2025 and 12 to 18 Nov 2025 |
| Q2 2026: the best the quarter can reach |   |   |   |   |   |
| Boiler off (K. Sorensen, 12 May) | 2026-06-12 06:00 |   |   |   |   |
| Passing audit through SV-3 complete | 2026-05-22 15:00 |   |   |   | Assumed. Change this cell to see the effect of delay |
| Operating hours in the quarter | 1695 |   |   |   | To 10 May from the DAS, then continuous running to shutdown |
| Most valid hours possible | 495 |   |   |   | No allowance for maintenance or audit hours, so this is an upper bound |
| Best availability, either pollutant | 0.292 |   |   |   | Q2 misses 90 % whatever is done now. The boiler does not run again in the quarter |
| Lost per day of delay (percentage points) | 1.4159 |   |   |   |   |

**Sheet: Out of control**

| Out-of-control periods, 21 July 2025 to 10 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start and end follow Procedure 1, 4.3.1 (drift) and 5.2.1 (audits). Each time links to the check or audit that sets it. An O2 fault invalidates both pollutants. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Channel | Counts against NOx | Counts against CO | Start (EST) | End (EST) | Length, hours | Operating hours in period | V hours removed, NOx | V hours removed, CO | What sets the start and the end | Cause and corrective action | What the quarterly report said |
| 1 | NOx | 1 | 0 | 2025-07-31 07:13 | 2025-08-02 11:05 | 51.8667 | 53 | 51 | 0 | Start: 5th daily check in a row above 20 ppm (27 to 31 Jul). End: recheck in limits. | Upward NOx span drift, root cause not recorded. Span coefficient adjusted 2 Aug. | None reported. 2 hours logged as NOx maintenance. |
| 2 | NOx | 1 | 0 | 2025-08-11 07:11 | 2025-08-12 13:48 | 30.6167 | 31 | 27 | 0 | Start: the check before the one that read 43.7 ppm (above 40). End: recheck in limits. | Low ozonator flow. Capillary cleaned, span coefficient reset. | None reported. 4 hours logged as NOx maintenance. |
| 3 | All three | 1 | 1 | 2025-08-19 14:26 | 2025-09-09 11:52 | 501.433 | 484 | 470 | 470 | Start: end of the failed Q3 audit. End: end of the next audit passed through the whole system. | Outside air entering at the heated line fitting at the probe box, found hand tight on 8 Sep. Remade with new ferrules. | None reported. Audit reported as a pass. |
| 4 | O2 | 1 | 1 | 2025-10-21 07:16 | 2025-10-22 15:36 | 32.3333 | 33 | 26 | 26 | Start: the check before the one that read 2.3 % O2 low (above 2.0). End: recheck in limits. | O2 cell heater relay failed. Replaced and recalibrated. | Reported, but from 07:14 on 22 Oct. It starts a day earlier, at the previous good check. |
| 5 | All three | 1 | 1 | 2025-11-18 13:37 | 2026-05-11 | 4162.38 | 3970 | 3925 | 3925 | Start: end of the failed Q4 audit. STILL OPEN. The end shown is the last hour of data held. It ends only when an audit through SV-3 is passed. | Same fault. O2 stepped up and NOx and CO stepped down when the heat trace tripped on 12 Nov. VG-1 has read about 7 since. No repair on record. Probable point: the same fitting. | None reported. Q4 audit reported as a pass. Q1 audit was run at the rack (SV-7) and does not count. |
| 6 | NOx | 1 | 0 | 2026-02-27 07:11 | 2026-03-01 10:22 | 51.1833 | 52 | 50 | 0 | Start: 5th daily check in a row above 20 ppm (23 to 27 Feb). End: recheck in limits. | Upward NOx span drift, root cause not recorded. Span coefficient reset 1 Mar. Falls inside period 5. | None reported. 2 hours logged as NOx. |
| An hour is removed if any part of it falls in an out-of-control period. Periods 5 and 6 overlap. The Availability sheet counts each hour once, so do not add columns I and J. |   |   |   |   |   |   |   |   |   |   |   |   |
| The leak was present before each failed audit: from restart on 21 July 2025 and from 12 November 2025. Procedure 1 starts the period at the end of the audit, so those earlier hours are kept. The Availability sheet shows what happens if the Department takes them out as well. |   |   |   |   |   |   |   |   |   |   |   |   |
| Looked at and not counted: NOx drift of 6 to 9 October 2025 (four in a row, not five). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: CGA assessment**

| Every cylinder gas audit since the restart, assessed to Procedure 1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Error is measured against the certified value, not the span. "As filed" shows the test used in Rev 5 and in the quarterly reports. |   |   |   |   |   |   |   |   |   |   |   |
| A. Was the whole system tested? |   |   |   |   |   |   |   |   |   |   |   |
| Audit | Date | Gas entered at | Last reading (end of audit) | Whole system challenged? | Channel points failed | Result under Procedure 1 | Counts as the quarterly audit? | Result as filed | Note |   |   |
| Q3 2025 | 2025-08-19 | SV-3 | 2025-08-19 14:26 | Yes | 6 | FAIL | Yes, failed | Filed: pass | Leak at the probe-box fitting. Repaired 8 Sep 2025. |   |   |
| Post-maint Sep 2025 | 2025-09-09 | SV-3 | 2025-09-09 11:52 | Yes | 0 | PASS | No, follow-up audit | Not reported | Audit after corrective action. Passed, so it ends the first out-of-control period. Must be reported. |   |   |
| Q4 2025 | 2025-11-18 | SV-3 | 2025-11-18 13:37 | Yes | 6 | FAIL | Yes, failed | Filed: pass | Same signature as August. Not repaired. |   |   |
| Q1 2026 | 2026-02-10 | SV-7 | 2026-02-10 10:41 | No | 0 | Not valid | No | Filed: pass | Gas entered after the pump, so probe, filter, line and chiller were not tested. No valid audit in Q1 2026. |   |   |
| B. Error at each point |   |   |   |   |   |   |   |   |   |   |   |
| Audit | Channel | Level | Certified | Mean of 3 | Difference | Error, % of certified | Allowed difference | Error, % of span (as filed) | Rev 5 result | Procedure 1 result | Share of outside air implied by the reading |
| Q3 2025 | NOx | Low | 101.6 | 84.3333 | -17.2667 | -0.1699 | 15.24 | -0.0432 | Pass | FAIL | 0.1699 |
| Q3 2025 | NOx | Mid | 219.4 | 182.133 | -37.2667 | -0.1699 | 32.91 | -0.0932 | Pass | FAIL | 0.1699 |
| Q3 2025 | CO | Low | 251 | 208.333 | -42.6667 | -0.17 | 37.65 | -0.0427 | Pass | FAIL | 0.17 |
| Q3 2025 | CO | Mid | 548 | 455.333 | -92.6667 | -0.1691 | 82.2 | -0.0927 | Pass | FAIL | 0.1691 |
| Q3 2025 | O2 | Low | 5.02 | 7.6 | 2.58 | 0.5139 | 0.753 | 0.1032 | Pass | FAIL | 0.1625 |
| Q3 2025 | O2 | Mid | 9.97 | 11.8 | 1.83 | 0.1836 | 1.4955 | 0.0732 | Pass | FAIL | 0.1674 |
| Post-maint Sep 2025 | NOx | Low | 101.6 | 100.3 | -1.3 | -0.0128 | 15.24 | -0.0032 | Pass | PASS | 0.0128 |
| Post-maint Sep 2025 | NOx | Mid | 219.4 | 216.533 | -2.8667 | -0.0131 | 32.91 | -0.0072 | Pass | PASS | 0.0131 |
| Post-maint Sep 2025 | CO | Low | 251 | 247.333 | -3.6667 | -0.0146 | 37.65 | -0.0037 | Pass | PASS | 0.0146 |
| Post-maint Sep 2025 | CO | Mid | 548 | 542 | -6 | -0.0109 | 82.2 | -0.006 | Pass | PASS | 0.0109 |
| Post-maint Sep 2025 | O2 | Low | 5.02 | 5.1667 | 0.1467 | 0.0292 | 0.753 | 0.0059 | Pass | PASS | 0.0092 |
| Post-maint Sep 2025 | O2 | Mid | 9.97 | 10.1 | 0.13 | 0.013 | 1.4955 | 0.0052 | Pass | PASS | 0.0119 |
| Q4 2025 | NOx | Low | 101.6 | 83.9333 | -17.6667 | -0.1739 | 15.24 | -0.0442 | Pass | FAIL | 0.1739 |
| Q4 2025 | NOx | Mid | 219.4 | 180.7 | -38.7 | -0.1764 | 32.91 | -0.0968 | Pass | FAIL | 0.1764 |
| Q4 2025 | CO | Low | 251 | 207.333 | -43.6667 | -0.174 | 37.65 | -0.0437 | Pass | FAIL | 0.174 |
| Q4 2025 | CO | Mid | 548 | 450.667 | -97.3333 | -0.1776 | 82.2 | -0.0973 | Pass | FAIL | 0.1776 |
| Q4 2025 | O2 | Low | 5.02 | 7.8 | 2.78 | 0.5538 | 0.753 | 0.1112 | Pass | FAIL | 0.1751 |
| Q4 2025 | O2 | Mid | 9.97 | 11.9 | 1.93 | 0.1936 | 1.4955 | 0.0772 | Pass | FAIL | 0.1766 |
| Q1 2026 | NOx | Low | 101.6 | 101.133 | -0.4667 | -0.0046 | 15.24 | -0.0012 | Pass | PASS | 0.0046 |
| Q1 2026 | NOx | Mid | 219.4 | 218.433 | -0.9667 | -0.0044 | 32.91 | -0.0024 | Pass | PASS | 0.0044 |
| Q1 2026 | CO | Low | 251 | 250.333 | -0.6667 | -0.0027 | 37.65 | -0.0007 | Pass | PASS | 0.0027 |
| Q1 2026 | CO | Mid | 548 | 545.667 | -2.3333 | -0.0043 | 82.2 | -0.0023 | Pass | PASS | 0.0043 |
| Q1 2026 | O2 | Low | 5.02 | 5.0333 | 0.0133 | 0.0027 | 0.753 | 0.0005 | Pass | PASS | 0.0008 |
| Q1 2026 | O2 | Mid | 9.97 | 9.9667 | -0.0033 | -0.0003 | 1.4955 | -0.0001 | Pass | PASS | -0.0003 |
| Why this is a leak and not the NOx analyzer: in August and November the NOx and CO readings were low by the same 17 to 18 %, and the O2 reading was high by the amount that 16 to 18 % outside air would add. A failing NOx detector cannot lower CO or raise O2. The Q1 2026 rack audit and the vendor … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Daily drift**

| Daily calibration drift record, assessed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: B4\_daily\_calibration\_log.csv, all 859 rows, sorted by channel. Limits from Basis. Columns O to S are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Completed EST | Channel | Check | Zero ref | Zero found | High ref | High found | DAS flag | Adjusted | Zero drift | High drift | Larger drift | Multiple of spec | Above 2 x | In a row above 2 x |
| 2025-07-21 | 2025-07-21 07:10 | NOx | daily | 0 | 0.1 | 359.2 | 359.1 | OK | N | 0.1 | -0.1 | 0.1 | 0.01 | 0 | 0 |
| 2025-07-22 | 2025-07-22 07:08 | NOx | daily | 0 | 0.5 | 359.2 | 370.7 | OK | N | 0.5 | 11.5 | 11.5 | 1.15 | 0 | 0 |
| 2025-07-23 | 2025-07-23 07:13 | NOx | daily | 0 | 0.9 | 359.2 | 366.8 | OK | N | 0.9 | 7.6 | 7.6 | 0.76 | 0 | 0 |
| 2025-07-24 | 2025-07-24 07:08 | NOx | daily | 0 | 0.4 | 359.2 | 358.6 | OK | N | 0.4 | -0.6 | 0.6 | 0.06 | 0 | 0 |
| 2025-07-25 | 2025-07-25 07:15 | NOx | daily | 0 | -0.4 | 359.2 | 359 | OK | N | -0.4 | -0.2 | 0.4 | 0.04 | 0 | 0 |
| 2025-07-26 | 2025-07-26 07:12 | NOx | daily | 0 | 0.5 | 359.2 | 377.6 | OK | N | 0.5 | 18.4 | 18.4 | 1.84 | 0 | 0 |
| 2025-07-27 | 2025-07-27 07:09 | NOx | daily | 0 | -2.3 | 359.2 | 380.8 | OK | N | -2.3 | 21.6 | 21.6 | 2.16 | 1 | 1 |
| 2025-07-28 | 2025-07-28 07:08 | NOx | daily | 0 | 0.8 | 359.2 | 382.3 | OK | N | 0.8 | 23.1 | 23.1 | 2.31 | 1 | 2 |
| 2025-07-29 | 2025-07-29 07:08 | NOx | daily | 0 | -0.6 | 359.2 | 383.2 | OK | N | -0.6 | 24 | 24 | 2.4 | 1 | 3 |
| 2025-07-30 | 2025-07-30 07:15 | NOx | daily | 0 | 0.9 | 359.2 | 385.1 | OK | N | 0.9 | 25.9 | 25.9 | 2.59 | 1 | 4 |
| 2025-07-31 | 2025-07-31 07:13 | NOx | daily | 0 | -0.9 | 359.2 | 386.4 | OK | N | -0.9 | 27.2 | 27.2 | 2.72 | 1 | 5 |
| 2025-08-01 | 2025-08-01 07:08 | NOx | daily | 0 | 0.7 | 359.2 | 387.7 | OK | N | 0.7 | 28.5 | 28.5 | 2.85 | 1 | 6 |
| 2025-08-02 | 2025-08-02 07:11 | NOx | daily | 0 | 0.2 | 359.2 | 389.5 | OK | Y | 0.2 | 30.3 | 30.3 | 3.03 | 1 | 7 |
| 2025-08-02 | 2025-08-02 11:05 | NOx | recheck | 0 | 0.2 | 359.2 | 361.3 | OK | N | 0.2 | 2.1 | 2.1 | 0.21 | 0 | 0 |
| 2025-08-03 | 2025-08-03 07:12 | NOx | daily | 0 | 0.4 | 359.2 | 362.5 | OK | N | 0.4 | 3.3 | 3.3 | 0.33 | 0 | 0 |
| 2025-08-04 | 2025-08-04 07:13 | NOx | daily | 0 | 1.2 | 359.2 | 364.9 | OK | N | 1.2 | 5.7 | 5.7 | 0.57 | 0 | 0 |
| 2025-08-05 | 2025-08-05 07:15 | NOx | daily | 0 | 1.6 | 359.2 | 366.5 | OK | N | 1.6 | 7.3 | 7.3 | 0.73 | 0 | 0 |
| 2025-08-06 | 2025-08-06 07:09 | NOx | daily | 0 | -0.6 | 359.2 | 363.9 | OK | N | -0.6 | 4.7 | 4.7 | 0.47 | 0 | 0 |
| 2025-08-07 | 2025-08-07 07:13 | NOx | daily | 0 | 0.8 | 359.2 | 357.7 | OK | N | 0.8 | -1.5 | 1.5 | 0.15 | 0 | 0 |
| 2025-08-08 | 2025-08-08 07:14 | NOx | daily | 0 | 0.6 | 359.2 | 355.8 | OK | N | 0.6 | -3.4 | 3.4 | 0.34 | 0 | 0 |
| 2025-08-09 | 2025-08-09 07:13 | NOx | daily | 0 | 0.9 | 359.2 | 369 | OK | N | 0.9 | 9.8 | 9.8 | 0.98 | 0 | 0 |
| 2025-08-10 | 2025-08-10 07:10 | NOx | daily | 0 | 0.7 | 359.2 | 370.4 | OK | N | 0.7 | 11.2 | 11.2 | 1.12 | 0 | 0 |
| 2025-08-11 | 2025-08-11 07:11 | NOx | daily | 0 | 0.2 | 359.2 | 373.8 | OK | N | 0.2 | 14.6 | 14.6 | 1.46 | 0 | 0 |
| 2025-08-12 | 2025-08-12 07:10 | NOx | daily | 0 | 0.8 | 359.2 | 402.9 | ADJ | Y | 0.8 | 43.7 | 43.7 | 4.37 | 1 | 1 |
| 2025-08-12 | 2025-08-12 13:48 | NOx | recheck | 0 | 0.4 | 359.2 | 362.4 | OK | N | 0.4 | 3.2 | 3.2 | 0.32 | 0 | 0 |
| 2025-08-13 | 2025-08-13 07:11 | NOx | daily | 0 | 1.3 | 359.2 | 366 | OK | N | 1.3 | 6.8 | 6.8 | 0.68 | 0 | 0 |
| 2025-08-14 | 2025-08-14 07:13 | NOx | daily | 0 | -0.8 | 359.2 | 357.1 | OK | N | -0.8 | -2.1 | 2.1 | 0.21 | 0 | 0 |
| 2025-08-15 | 2025-08-15 07:09 | NOx | daily | 0 | 0.8 | 359.2 | 361.3 | OK | N | 0.8 | 2.1 | 2.1 | 0.21 | 0 | 0 |
| 2025-08-16 | 2025-08-16 07:08 | NOx | daily | 0 | 2.5 | 359.2 | 364.5 | OK | N | 2.5 | 5.3 | 5.3 | 0.53 | 0 | 0 |
| 2025-08-17 | 2025-08-17 07:13 | NOx | daily | 0 | 0.4 | 359.2 | 367.2 | OK | N | 0.4 | 8 | 8 | 0.8 | 0 | 0 |
| 2025-08-18 | 2025-08-18 07:08 | NOx | daily | 0 | 0.2 | 359.2 | 362 | OK | N | 0.2 | 2.8 | 2.8 | 0.28 | 0 | 0 |
| 2025-08-19 | 2025-08-19 07:09 | NOx | daily | 0 | -0.2 | 359.2 | 357.1 | OK | N | -0.2 | -2.1 | 2.1 | 0.21 | 0 | 0 |
| 2025-08-20 | 2025-08-20 07:11 | NOx | daily | 0 | -0.4 | 359.2 | 358 | OK | N | -0.4 | -1.2 | 1.2 | 0.12 | 0 | 0 |
| 2025-08-21 | 2025-08-21 07:15 | NOx | daily | 0 | -1.2 | 359.2 | 359 | OK | N | -1.2 | -0.2 | 1.2 | 0.12 | 0 | 0 |
| 2025-08-22 | 2025-08-22 07:11 | NOx | daily | 0 | 0.5 | 359.2 | 359.7 | OK | N | 0.5 | 0.5 | 0.5 | 0.05 | 0 | 0 |
| 2025-08-23 | 2025-08-23 07:15 | NOx | daily | 0 | 0.6 | 359.2 | 358.6 | OK | N | 0.6 | -0.6 | 0.6 | 0.06 | 0 | 0 |
| 2025-08-24 | 2025-08-24 07:11 | NOx | daily | 0 | 0.8 | 359.2 | 347.6 | OK | N | 0.8 | -11.6 | 11.6 | 1.16 | 0 | 0 |
| 2025-08-25 | 2025-08-25 07:08 | NOx | daily | 0 | -1.8 | 359.2 | 345.2 | OK | N | -1.8 | -14 | 14 | 1.4 | 0 | 0 |
| 2025-08-26 | 2025-08-26 07:14 | NOx | daily | 0 | 0.6 | 359.2 | 353.8 | OK | N | 0.6 | -5.4 | 5.4 | 0.54 | 0 | 0 |
| 2025-08-27 | 2025-08-27 07:14 | NOx | daily | 0 | 3 | 359.2 | 355.1 | OK | N | 3 | -4.1 | 4.1 | 0.41 | 0 | 0 |
| 2025-08-28 | 2025-08-28 07:08 | NOx | daily | 0 | 0.1 | 359.2 | 354.7 | OK | N | 0.1 | -4.5 | 4.5 | 0.45 | 0 | 0 |
| 2025-08-29 | 2025-08-29 07:09 | NOx | daily | 0 | 0.5 | 359.2 | 354.9 | OK | N | 0.5 | -4.3 | 4.3 | 0.43 | 0 | 0 |
| 2025-08-30 | 2025-08-30 07:11 | NOx | daily | 0 | 1.3 | 359.2 | 358.3 | OK | N | 1.3 | -0.9 | 1.3 | 0.13 | 0 | 0 |
| 2025-08-31 | 2025-08-31 07:14 | NOx | daily | 0 | -0.1 | 359.2 | 359.7 | OK | N | -0.1 | 0.5 | 0.5 | 0.05 | 0 | 0 |
| 2025-09-02 | 2025-09-02 07:16 | NOx | daily | 0 | -0.7 | 359.2 | 358.6 | OK | N | -0.7 | -0.6 | 0.7 | 0.07 | 0 | 0 |
| 2025-09-03 | 2025-09-03 07:09 | NOx | daily | 0 | 2 | 359.2 | 360.2 | OK | N | 2 | 1 | 2 | 0.2 | 0 | 0 |
| 2025-09-04 | 2025-09-04 07:10 | NOx | daily | 0 | 0.5 | 359.2 | 361.8 | OK | N | 0.5 | 2.6 | 2.6 | 0.26 | 0 | 0 |
| 2025-09-05 | 2025-09-05 07:10 | NOx | daily | 0 | 0 | 359.2 | 360 | OK | N | 0 | 0.8 | 0.8 | 0.08 | 0 | 0 |
| 2025-09-06 | 2025-09-06 07:09 | NOx | daily | 0 | -0.3 | 359.2 | 360 | OK | N | -0.3 | 0.8 | 0.8 | 0.08 | 0 | 0 |
| 2025-09-07 | 2025-09-07 07:16 | NOx | daily | 0 | 1.4 | 359.2 | 361 | OK | N | 1.4 | 1.8 | 1.8 | 0.18 | 0 | 0 |
| 2025-09-08 | 2025-09-08 07:08 | NOx | daily | 0 | 2.3 | 359.2 | 361.7 | OK | N | 2.3 | 2.5 | 2.5 | 0.25 | 0 | 0 |
| 2025-09-09 | 2025-09-09 07:12 | NOx | daily | 0 | 0.5 | 359.2 | 357.4 | OK | N | 0.5 | -1.8 | 1.8 | 0.18 | 0 | 0 |
| 2025-09-10 | 2025-09-10 07:16 | NOx | daily | 0 | -0.8 | 359.2 | 367.9 | OK | N | -0.8 | 8.7 | 8.7 | 0.87 | 0 | 0 |
| 2025-09-11 | 2025-09-11 07:13 | NOx | daily | 0 | 0.6 | 359.2 | 362.4 | OK | N | 0.6 | 3.2 | 3.2 | 0.32 | 0 | 0 |
| 2025-09-12 | 2025-09-12 07:14 | NOx | daily | 0 | 1.1 | 359.2 | 362.6 | OK | N | 1.1 | 3.4 | 3.4 | 0.34 | 0 | 0 |
| 2025-09-13 | 2025-09-13 07:12 | NOx | daily | 0 | -0.7 | 359.2 | 357.6 | OK | N | -0.7 | -1.6 | 1.6 | 0.16 | 0 | 0 |
| 2025-09-14 | 2025-09-14 07:12 | NOx | daily | 0 | -1.1 | 359.2 | 356.8 | OK | N | -1.1 | -2.4 | 2.4 | 0.24 | 0 | 0 |

… (802 more rows and more columns in the original file)

**Sheet: Drift summary**

| Daily drift: totals, missed adjustments and missed checks |   |   |   |   |
|---|---|---|---|---|
| Counts come from the Daily drift sheet. |   |   |   |   |
| Count | NOx | CO | O2 | Reading |
| Daily checks on record | 285 | 285 | 285 | One set of three channels a day |
| Daily checks above 2 x | 20 | 0 | 1 | Adjustment was required on each of these days |
| of which adjusted the same day | 3 | 0 | 1 |   |
| of which not adjusted | 17 | 0 | 0 | 27 Jul to 1 Aug, 6 to 9 and 11 Oct 2025, 23 to 28 Feb 2026. Rev 5 set the NOx limit at 40 ppm instead of 20, so the DAS did not flag them |
| Daily checks above 4 x | 1 | 0 | 1 | NOx 12 Aug 2025, O2 22 Oct 2025 |
| Runs of 5 in a row above 2 x | 2 | 0 | 0 | 31 Jul 2025 and 27 Feb 2026. The October run stopped at 4 (10 Oct was 17.5 ppm), so it is not out of control |
| Checks the DAS flagged (ADJ or OOC) | 1 | 0 | 1 | DAS alarm limits must be reset to Rev 6 |
| Operating days with no daily check on record |   |   |   |   |
| Day | Operating hours that day | Checks on record | Hours between checks | Why, from the DAS |
| 2025-09-01 | 6 | 0 | 48.0333 | Boiler down 02:00 to 19:59, so no 07:00 check. No check made on restart at 20:00 |
| 2025-11-28 | 10 | 0 | 72.1333 | Boiler down from 00:00 on 27 Nov, restarted 14:00 on 28 Nov. No check made on restart |
| 2026-01-21 | 7 | 0 | 72.0833 | Boiler restarted 17:00. No check made on restart |
| 2026-04-05 | 15 | 0 | 72.0667 | Boiler restarted 09:00. No check made on restart |
| The quarterly reports say a check was made on every operating day. It was not on these four. Procedure 1 does not make the data out of control for a missed check, so no hours are removed here, but the corrected reports should say so. Plan Rev 6 requires a check on restart. Days when the boiler … |   |   |   |   |

**Sheet: Audit calendar**

| Audit calendar through June 2027 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Dates marked blue are entered. Earliest date, quarter and spacing tests are formulas. |   |   |   |   |   |   |   |   |   |   |
| Quarter | Audit | Planned start | Planned end | Reserve dates, last start | Earliest date allowed (2 months after last audit) | Spacing OK? | Reserve still leaves 2 months? | Quarters since last RATA | Notice to DEP no later than | Conditions and gases |
| 2025 Q2 | RATA | 2025-05-14 | 2025-05-14 | none |   |   |   |   |   | Done. Report 25-061, passed |
| 2025 Q3 | CGA | 2025-08-19 | 2025-08-19 | none | 2025-07-14 | OK |   | 1 |   | Done at the probe. FAILED |
| 2025 Q4 | CGA | 2025-11-18 | 2025-11-18 | none | 2025-10-19 | OK |   | 2 |   | Done at the probe. FAILED |
| 2026 Q1 | CGA | 2026-02-10 | 2026-02-10 | none | 2026-01-18 | OK |   | 3 |   | Run at the rack. NOT VALID. No audit counts for this quarter |
| 2026 Q2 | RATA | 2026-06-09 | 2026-06-10 | none | 2026-04-10 | OK | OK | 4 | 2026-05-30 | Only tester dates with the boiler on. Needs Line 2 kept running to the night of 10 June, PO and truck order by 22 May. Leak repaired and a full probe audit passed first. No reserve: the boiler is off from 12 June |
| 2026 Q3 | CGA | 2026-08-18 | 2026-08-18 | 2026-08-25 | 2026-08-10 | OK | OK | 1 |   | NOx span 200. New 50 NO / 550 CO bottle, CC-455610, CC-438850, CC-438861 |
| 2026 Q4 | CGA | 2026-10-27 | 2026-10-27 | 2026-11-10 | 2026-10-18 | OK | OK | 2 |   | Before hard frost. Same gases. Clear of the 26-27 Nov outage |
| 2027 Q1 | CGA | 2027-03-02 | 2027-03-02 | 2027-03-23 | 2026-12-27 | OK | OK | 3 |   | Same gases. Must be at the probe. If ice closes the platform, use 9, 16 or 23 March, never the rack |
| 2027 Q2 | RATA | 2027-05-18 | 2027-05-19 | 2027-06-01 | 2027-05-02 | OK |   | 4 | 2027-05-08 | Both lines, normal load. Book the tester by 1 March. NOx limit 0.15. Boiler off Fri 11 June 2027 |
| RATA rule: at least one in every four calendar quarters, so column I must not pass 4. Q2 2026 is the fourth quarter after Q2 2025 and the boiler runs in it, so the RATA cannot move to July. The rule the tester quoted applies only when the unit does not operate at all in the fourth quarter. A fourth … |   |   |   |   |   |   |   |   |   |   |
| Corrective audit (outside the quarterly cycle) |   |   |   |   |   |   |   |   |   |   |
| Quarter | Audit | Planned | Latest useful |   |   |   |   |   |   | Conditions and gases |
| 2026 Q2 | CGA | 2026-05-22 | 2026-06-05 |   |   |   |   |   |   | After the leak repair. Ends the open out-of-control period. Not the Q2 audit, so the two-month rule does not apply. Gases: CC-441207, CC-441219, CC-438850, CC-438861, all through SV-3, NOx span 400 |
| Q2 2026 RATA: the options |   |   |   |   |   |   |   |   |   |   |
| Option |   | Dates | Boiler | Steam, klb/hr | Share of normal load | Above 50 %? | In Q2 2026? | Tester cost | Line 2 cost | Verdict |
| Normal load |   | 108.5 | klb/hr, middle of 105 to 112 (K. Sorensen, 12 May) |   |   |   |   |   |   |   |
| A |   | 9-10 June 2026, Line 2 kept on | On | 105 | 0.9677 | OK | OK | 14000 | 11000 | Works. Total \$25,000 |
| B |   | 9-10 June 2026, Line 2 off | On | 45 | 0.4147 | NO | OK | 14000 | 0 | Does not work: PS 2 needs more than 50 % of normal load |
| C |   | 23-24 June 2026 | Off | 0 | 0 | NO | OK | 9200 | 0 | Does not work: boiler off |
| D |   | 28-29 July 2026 | On | 108.5 | 1 | OK | NO | 9200 | 0 | Does not work: five quarters after the last RATA |
| Extra cost of A over a base-price test |   | 15800 |   |   |   |   |   |   |   |   |
| Other dates that support the audits |   |   |   |   |   |   |   |   |   |   |
| Date |   | What |   |   | Rule or source |   |   |   |   |   |
| 2026-05-29 |   | Plan Rev 6, signed, to DEP. RATA notice sent no later than this |   |   | DEP letter 6 May; License (17), (22) |   |   |   |   |   |
| 2026-07-10 |   | New calibration gases in the shelter |   |   | One week before restart checks; see Calibration gas |   |   |   |   |   |
| 2026-07-13 |   | Shutdown maintenance week: pump, line, converter test, O-rings. Span changeover to 200 ppm |   |   | Plan Rev 6, 3.7 and 10 |   |   |   |   |   |
| 2026-07-20 |   | Restart. Daily check at new span, probe check with zero and high gas |   |   | Plan Rev 6, 11.5 |   |   |   |   |   |
| 2026-07-30 |   | Q2 2026 quarterly report due |   |   | License (18): 30 days after quarter end |   |   |   |   |   |
| 2026-08-18 |   | First full 30 operating days under 0.15 lb/MMBtu, if the boiler runs every day from 20 July |   |   | License (14) |   |   |   |   |   |
| 2026-10-13 |   | Quarterly maintenance, with the cold-weather check of the calibration line |   |   | Plan Rev 6, 10 |   |   |   |   |   |
| 2026-10-30 |   | Q3 2026 quarterly report due |   |   | License (18) |   |   |   |   |   |
| 2027-01-12 |   | Quarterly maintenance |   |   | Plan Rev 6, 10 |   |   |   |   |   |
| 2027-01-30 |   | Q4 2026 quarterly report due (a Saturday: send Fri 29 Jan) |   |   | License (18) |   |   |   |   |   |
| 2027-04-13 |   | Quarterly maintenance, before the RATA |   |   | Plan Rev 6, 10 |   |   |   |   |   |
| 2027-04-30 |   | Q1 2027 quarterly report due |   |   | License (18) |   |   |   |   |   |
| 2027-05-07 |   | RATA notice to DEP, planned |   |   | License (22): at least 10 days |   |   |   |   |   |
| 2027-06-11 |   | 2027 shutdown starts |   |   | K. Sorensen, 12 May |   |   |   |   |   |

**Sheet: Calibration gas**

| Calibration gas: what we hold, when we use it, what to buy |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: cylinder count of 4 May 2026. Suitability is tested against the span in force on each side of the shutdown. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. What we hold |   |   |   |   |   |   |   |   |   |   |   |   |
| Cylinder | Contents | NO ppm | CO ppm | O2 % | Expires | Pressure 4 May psig | NO, % of 400 span | NO, % of 200 span | CO, % of span | Use until 12 June | Use from 20 July | Action |
| CC-440093 | NO / CO | 359.2 | 902 |   | 2028-06-24 | 940 | 0.898 | 1.796 | 0.902 | Daily high (in service) | Not usable for NOx | Take out of service at shutdown. Keep in the cage for CO only |
| CC-440101 | NO / CO | 359.2 | 902 |   | 2028-06-24 | 1980 | 0.898 | 1.796 | 0.902 | Spare daily high | Not usable for NOx | Keep. CO stand-in if the new bottle is late |
| CC-441207 | NO / CO | 101.6 | 251 |   | 2028-07-02 | 1150 | 0.254 | 0.508 | 0.251 | Audit: NOx low, CO low | Audit reserve: NOx mid, CO low | Keep. Also the NOx daily-high stand-in after restart if the new bottle is late (50.8 % of span) |
| CC-441219 | NO / CO | 219.4 | 548 |   | 2028-07-02 | 1120 | 0.5485 | 1.097 | 0.548 | Audit: NOx mid, CO mid | CO mid only (NO is off range) | Keep in reserve |
| CC-455610 | NO / CO | 112 | 296 |   | 2028-10-20 | 1760 | 0.28 | 0.56 | 0.296 | None | Audit: NOx mid, CO low | Keep. Sent in error, but fits the new span. Nothing to buy for this point |
| CC-402915 | NO / CO | 48.6 | 96.3 |   | 2026-04-11 | 610 | 0.1215 | 0.243 | 0.0963 | None: expired | None: expired | Return. Expired 11 Apr 2026, and its CO is off range in any case |
| CC-398842 | NO / CO | 361 | 897 |   | 2025-06-08 | 60 | 0.9025 | 1.805 | 0.897 | None: empty | None: empty | Return to vendor |
| CC-438850 | O2 |   |   | 5.02 | 2033-06-30 | 1420 |   |   |   | Audit: O2 low | Audit: O2 low | Keep |
| CC-438861 | O2 |   |   | 9.97 | 2033-06-30 | 1390 |   |   |   | Audit: O2 mid | Audit: O2 mid | Keep |
| CC-427715 | Zero N2 | 0 | 0 | 0 | none stated | 1210 |   |   |   | Daily zero (in service) | Daily zero, weekly probe check | Keep |
| CC-427716 | Zero N2 | 0 | 0 | 0 | none stated | 2240 |   |   |   | Spare zero | Daily zero, weekly probe check | Keep |
| Plant header | Dried air |   |   | 20.9 | none stated |   |   |   |   | Daily O2 high (83.6 % of span) | Daily O2 high | No change |
| Does each bottle fit the range needed after restart? |   |   |   |   |   |   |   |   |   |   |   |   |
| Audit point | Channel | From % of span | To % of span | From ppm | To ppm | Bottle | Its value | In range? |   |   |   |   |
| Point 1 | NOx | 0.2 | 0.3 | 40 | 60 | To buy | 50 | OK |   |   |   |   |
| Point 2 | NOx | 0.5 | 0.6 | 100 | 120 | CC-455610 | 112 | OK |   |   |   |   |
| Point 1 | CO | 0.2 | 0.3 | 200 | 300 | CC-455610 | 296 | OK |   |   |   |   |
| Point 2 | CO | 0.5 | 0.6 | 500 | 600 | To buy | 550 | OK |   |   |   |   |
| Daily high | NOx | 0.5 | 1 | 100 | 200 | To buy | 180 | OK |   |   |   |   |
| Daily high | CO | 0.5 | 1 | 500 | 1000 | To buy | 900 | OK |   |   |   |   |
| B. Will it last to the 2027 shutdown? |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas | Use per day psi | Use per week, probe check psi | Audits x 150 psi | Days | Use psi | Held, usable psi | Short by psi | Bottles needed | How the rate was found |   |   |   |
| Daily high, present | 3.6237 | 0 | 0 | 39 | 141.324 | 790 | 0 | 0 | Spare bottle reads 1980, in-service bottle 940 after 21 Jul to 4 May |   |   |   |
| Daily high, new | 3.6237 | 0 | 0 | 326 | 1181.32 | 0 | 1181.32 | 1 | Same rate. Buy one more as a spare: lead time is 6 weeks |   |   |   |
| Zero N2 | 5.6593 | 50 | 0 | 365 | 4672.8 | 3150 | 1522.8 | 1 | Bottle certified 3 Nov 2025, so this is the lowest the rate can be. Weekly probe check at one audit injection, 150/3 psi. Buy one more as a spare |   |   |   |
| Audit NO/CO, Point 1 (new) | 0 | 0 | 3 |   | 450 | 0 | 450 | 1 | CGAs of August and October 2026 and March 2027 |   |   |   |
| Audit CC-455610 | 0 | 0 | 3 |   | 450 | 1610 | 0 | 0 | Same three audits |   |   |   |
| Audit CC-441207 | 0 | 0 | 1 |   | 150 | 1000 | 0 | 0 | Corrective audit in May 2026 |   |   |   |
| Audit O2, CC-438861 | 0 | 0 | 4 |   | 600 | 1240 | 0 | 0 | Corrective audit plus three CGAs. CC-438850 is slightly fuller |   |   |   |
| C. What to buy |   |   |   |   |   |   |   |   |   |   |   |   |
| Use no bottle below 150 psig. The NO/CO prices and lead times are the supplier quotes on the cylinder count. No zero gas price is on file. |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Grade | NO ppm | CO ppm | Quantity | Accept NO ppm | Accept CO ppm | Needed by | Lead time days | Order no later than | Price each | Cost | Use |
| Daily high | EPA Protocol | 180 | 900 | 2 | 170 to 190 | 850 to 950 | 2026-07-10 | 42 | 2026-05-29 | 640 | 1280 | Daily check from restart. One in service, one spare |
| Audit Point 1 | EPA Protocol | 50 | 550 | 1 | 45 to 55 | 525 to 575 | 2026-07-10 | 42 | 2026-05-29 | 640 | 640 | NOx low and CO mid in one bottle. Pairs with CC-455610 (NOx mid, CO low) |
| Zero N2 | UHP zero | 0 | 0 | 2 | - | - | 2026-07-10 | 7 | 2026-07-03 | not on file | get quote | Daily zero plus the new weekly probe check |
| Total, NO/CO bottles |   |   |   | 3 |   |   |   |   |   |   | 1920 | Order by Fri 22 May to have a week in hand |
| If the new daily-high bottle is late: use CC-441207 (101.6 ppm, 50.8 % of the new span) for NOx and CC-440101 (902 ppm) for CO. PS 2 and 60.13(d) allow a high-level gas from 50 to 100 % of span. CC-441207 must then not be used for an audit. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Record conflicts**

| Where two records disagree: which one is used, and why |   |   |   |
|---|---|---|---|
| Subject | Record 1 | Record 2 | Used, and why |
| CGA results, Q3 and Q4 2025 | Field sheets and filed reports: PASS on ±15 % of span | Same readings against Procedure 1: FAIL on ±15 % of certified value | Procedure 1. License (15)B and (17) make it the standard. The readings themselves agree in both records. |
| Was there a valid Q1 2026 audit? | Filed report: audit passed, entry point not stated | Field sheet and logbook: gas entered at SV-7, the rack. Seconds to stable 20 to 32, against 108 to 125 at the probe | Field sheet. Procedure 1 requires the entire system to be challenged, at least from the probe end of the sample line. No valid audit in Q1 2026. |
| September 2025 audit | Field sheet: "Own information, not in the quarterly report" | Filed Q3 report: not mentioned | Field sheet. It is the audit after corrective action and sets the end of the first long period. It belongs in the corrected report. |
| Cause of low NOx | Vendor report FS-26-0317: ageing NOx detector, replace | CGA sheets, VG-1 log, hourly O2, and the vendor's own rack readings: outside air ahead of the pump | The measurements. NOx and CO are low by the same share and O2 is high. The vendor tested only the rack, where everything read true. |
| Availability | Filed reports: 98.1, 98.3 and 98.9 % | DAS hours less out-of-control hours | Recalculated. Filed hour counts match the DAS exactly, but out-of-control hours were counted as valid. |
| NOx drift specification | Plan Rev 5: 5 % of span (20 ppm) | PS 2: 2.5 % of span (10 ppm) | PS 2. Rev 5 and the DAS alarms built on it are twice as loose as allowed. |
| Start of the October O2 period | Filed Q4 report: 22 Oct 2025 07:14 | Calibration log: last good check 21 Oct 2025 07:16 | 21 Oct. Procedure 1 starts the period at the check before the one that failed the 4 x test. |
| DAS flag on daily checks | DAS: OK on 19 of the 21 checks above 2 x | Calibration log values against Basis limits | The measured values. See Drift summary for the counts. |
| Time of the 2 Aug 2025 recheck | Logbook: entry timed 10:40, "Recheck good" | Calibration log: recheck completed 11:05 | Calibration log. It is the instrument record. No effect on hours: 10:00 and 11:00 are already M. |
| Time of the 1 Mar 2026 recheck | Logbook: entry timed 10:00 | Same entry says recheck 10:22; calibration log 10:22 | 10:22. |
| Daily checks made every operating day | Filed reports: yes | Calibration log: none on 1 Sep, 28 Nov 2025, 21 Jan, 5 Apr 2026 | Calibration log. |
| Can the RATA wait for July? | Tester, 12 May: yes, in the quarter the unit starts back up | Plant schedule: boiler runs until 12 June. Last RATA Q2 2025 | No. The exception covers a unit that does not operate in the fourth quarter. This one does. |
| RATA frequency | Plan Rev 5: once each calendar year | Procedure 1: once every four calendar quarters | Procedure 1. |
| Record retention | Plan Rev 5: five years | License (21): six years | License. |
| CEMS QA Coordinator | Plan Rev 5: Thuy Stephens | Meeting notes 14 May 2026: Air Program Engineer | Meeting notes. |

**Sheet: Actions**

| Actions that follow from this record |   |   |   |
|---|---|---|---|
| Owner is by role in the 14 May notes. Dates are proposals except where a rule or a third party sets them. |   |   |   |
| By | Action | Owner | Why that date |
| 2026-05-22 | Remake the probe-box fitting (one set in stock), confirm VG-1 at 9.9 to 10.4 in Hg, then a full CGA through SV-3 | Steven Long, Dylan Morris | Every day costs about 1.4 points of Q2 availability. Must be done before the RATA |
| 2026-05-22 | PO to Kennebec Valley, \$14,000. Tell Keith Sorensen to hold Line 2 to the night of 10 June, about \$11,000 | Samuel White | Both deadlines were set by the suppliers |
| 2026-05-22 | Order three NO/CO bottles, \$1,920, and two zero gas | Steven Long | Six-week lead. Last safe date is 29 May |
| 2026-05-22 | Order spares at zero: sample pump, diaphragm kit, O-ring set, heat trace controller, CO source and chopper motor, UPS battery. Replace the fitting once used | Steven Long | Pump kit and O-rings are needed in the shutdown. Plan Rev 6 states minimum stock |
| 2026-05-28 | Reset DAS alarms to Rev 6: NOx 20 and 40 ppm, then 10 and 20 ppm at the span change | Steven Long | In place when the plan is signed |
| 2026-05-28 | Sign Plan Rev 6 | Samuel White | Due at DEP 29 May |
| 2026-05-29 | Plan Rev 6, RATA notice and written deviation report to DEP | Bonnie Snyder, Samuel White | DEP letter; License (22), 10 days; License (19), 10 working days counted from 14 May, Memorial Day left out |
| 2026-05-31 | Let quotation Q-2291 lapse | Steven Long | Quotation expiry |
| 2026-06-12 | Corrected Q3 2025, Q4 2025 and Q1 2026 reports, certified, to DEP | QA Coordinator, Samuel White | License (20), 30 days counted from 14 May is 13 June, a Saturday |
| 2026-07-17 | Shutdown work on the CEMS, span changeover, leak test of the remade line before start-up | Steven Long, Dylan Morris | Before restart on 20 July |
| Deviations for the written report (License (19)) and the corrected quarterly reports (License (20)) |   |   |   |
| Condition | What happened | Quarters | Where it is shown |
| (16) | Availability below 90 % for NOx and CO | Q3 2025, Q4 2025, Q1 2026. Q2 2026 will also miss | Availability |
| (15)B, (18) | Two failed CGAs reported as passed, and five of six out-of-control periods not reported. The sixth, O2 in October, was reported with a start time one day late | Q3 2025, Q4 2025, Q1 2026 | CGA assessment, Out of control |
| (15)B | No valid accuracy audit: gas entered at the rack | Q1 2026 | CGA assessment |
| (15)B | NOx drift above the 2 x limit and not adjusted on 17 days | Q3 2025, Q4 2025, Q1 2026 | Drift summary |
| (15)B | No daily check on four operating days, and reports say there was one every day | Q3 2025, Q4 2025, Q1 2026, Q2 2026 | Drift summary |
| (18) | Passed follow-up audit of 9 Sep 2025 left out of the report | Q3 2025 | CGA assessment |
| (17) | Plan Rev 5 did not meet Procedure 1 on drift limits, out-of-control rules, audit route, audit criteria and RATA timing | Until Rev 6 is signed | Record conflicts |

**Sheet: Leak evidence**

| Where the fault is: three independent records |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| VG-1 sits on the suction side between chiller and pump. Less vacuum at the same flow means air is getting in upstream of the pump. |   |   |   |   |   |   |   |   |   |   |
| Date | Time EST | VG-1 in Hg | Sample flow L/min | Period | A. VG-1 by period | Readings | Mean in Hg | Lowest | Highest |   |
| 2025-06-02 09:48 | 09:48 | 10.4 | 2 | Before 2025 shutdown | Before 2025 shutdown | 2 | 10.25 | 10.1 | 10.4 |   |
| 2025-06-09 09:17 | 09:17 | 10.1 | 1.9 | Before 2025 shutdown | After line remade 17 Jul, before repair | 7 | 7.5714 | 7.5 | 7.7 |   |
| 2025-07-21 09:47 | 09:47 | 7.7 | 2 | After line remade 17 Jul, before repair | After repair 8 Sep | 10 | 10.11 | 9.9 | 10.3 |   |
| 2025-07-28 09:39 | 09:39 | 7.5 | 2 | After line remade 17 Jul, before repair | After heat trace trip 12 Nov, not repaired | 25 | 7.072 | 6.8 | 7.4 |   |
| 2025-08-04 09:11 | 09:11 | 7.6 | 2 | After line remade 17 Jul, before repair |   |   |   |   |   |   |
| 2025-08-11 09:21 | 09:21 | 7.5 | 2 | After line remade 17 Jul, before repair |   |   |   |   |   |   |
| 2025-08-18 09:07 | 09:07 | 7.6 | 2.1 | After line remade 17 Jul, before repair | B. Same bottles, rack and probe | Certified | 17 Mar 2026 at the rack (vendor) | 19 Aug 2025 at the probe | 18 Nov 2025 at the probe |   |
| 2025-08-25 09:07 | 09:07 | 7.6 | 2 | After line remade 17 Jul, before repair | NOx, CC-441219, ppm | 219.4 | 218.1 | 182.133 | 180.7 |   |
| 2025-09-08 09:44 | 09:44 | 7.5 | 2 | After line remade 17 Jul, before repair | CO, CC-441219, ppm | 548 | 546 | 455.333 | 450.667 |   |
| 2025-09-08 13:50 | 13:50 | 10.1 | 2 | After repair 8 Sep | O2, CC-438861, % | 9.97 | 9.96 | 11.8 | 11.9 |   |
| 2025-09-15 09:45 | 09:45 | 9.9 | 2 | After repair 8 Sep | NOx error, % of certified |   | -0.0059 | -0.1699 | -0.1764 |   |
| 2025-09-22 09:07 | 09:07 | 10 | 2 | After repair 8 Sep | CO error, % of certified |   | -0.0036 | -0.1691 | -0.1776 |   |
| 2025-09-29 09:18 | 09:18 | 10.2 | 2 | After repair 8 Sep | O2 error, % of certified |   | -0.001 | 0.1836 | 0.1936 |   |
| 2025-10-06 09:19 | 09:19 | 10 | 2.1 | After repair 8 Sep |   |   |   |   |   |   |
| 2025-10-13 09:39 | 09:39 | 10.1 | 2 | After repair 8 Sep |   |   |   |   |   |   |
| 2025-10-20 09:27 | 09:27 | 10.2 | 2 | After repair 8 Sep | C. DAS hourly means, steam above 95 klb/hr | O2 % | NOx ppm | CO ppm | NOx lb/MMBtu | Outside air implied, against 6.44 % O2 |
| 2025-10-27 09:17 | 09:17 | 10.1 | 2 | After repair 8 Sep | 1 to 8 Sep 2025, before repair | 8.861 | 104.75 | 220.511 | 0.2007 | 0.1674 |
| 2025-11-03 09:11 | 09:11 | 10.2 | 2.1 | After repair 8 Sep | 9 to 16 Sep 2025, after repair | 6.675 | 122.395 | 289.193 | 0.1984 | 0.0162 |
| 2025-11-10 09:27 | 09:27 | 10.3 | 1.9 | After repair 8 Sep | 5 to 11 Nov 2025, before trip | 6.3945 | 125.534 | 304.433 | 0.1995 | -0.0031 |
| 2025-11-17 09:30 | 09:30 | 7.2 | 2 | After heat trace trip 12 Nov, not repaired | 12 to 18 Nov 2025, after trip | 9.0838 | 104.753 | 226.353 | 0.2044 | 0.1828 |
| 2025-11-24 09:07 | 09:07 | 7.2 | 2.1 | After heat trace trip 12 Nov, not repaired | 4 to 10 May 2026 | 9.7251 | 96.0097 | 197.875 | 0.1981 | 0.2272 |
| 2025-12-01 09:33 | 09:33 | 7.1 | 2.1 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2025-12-08 09:23 | 09:23 | 7.1 | 1.9 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2025-12-15 09:23 | 09:23 | 7.2 | 1.9 | After heat trace trip 12 Nov, not repaired | Channel | Rise/fall across the trip | Ratio 12 Nov after / before |   |   |   |
| 2025-12-22 09:29 | 09:29 | 7.1 | 2.1 | After heat trace trip 12 Nov, not repaired | O2, % points | 2.6893 | 1.4206 |   |   |   |
| 2025-12-29 09:14 | 09:14 | 7.2 | 2 | After heat trace trip 12 Nov, not repaired | NOx, ppm | -20.7807 | 0.8345 |   |   |   |
| 2026-01-05 09:46 | 09:46 | 7.2 | 2 | After heat trace trip 12 Nov, not repaired | CO, ppm | -78.0792 | 0.7435 |   |   |   |
| 2026-01-12 09:32 | 09:32 | 7.1 | 2 | After heat trace trip 12 Nov, not repaired | NOx, lb/MMBtu | 0.0049 | 1.0244 |   |   |   |
| 2026-01-19 09:39 | 09:39 | 7.1 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-01-26 09:39 | 09:39 | 7.4 | 1.9 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-02-02 09:41 | 09:41 | 7 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-02-09 09:11 | 09:11 | 7.1 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-02-16 09:40 | 09:40 | 7 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-02-23 09:16 | 09:16 | 7.1 | 2.1 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-03-02 09:38 | 09:38 | 7 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-03-09 09:06 | 09:06 | 7 | 2.1 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-03-16 09:45 | 09:45 | 7 | 1.9 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-03-23 09:09 | 09:09 | 7.1 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-03-30 09:49 | 09:49 | 6.8 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-04-06 09:45 | 09:45 | 7 | 1.9 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-04-13 09:41 | 09:41 | 7 | 1.9 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-04-20 09:27 | 09:27 | 6.9 | 2.1 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-04-27 09:46 | 09:46 | 7 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |
| 2026-05-04 09:19 | 09:19 | 6.9 | 2 | After heat trace trip 12 Nov, not repaired |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: 30-day average**

| 30-day rolling averages, boiler operating days |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean of all hourly averages in the 30 most recent operating days (License (14)). "As recorded" uses every V hour. "Valid" uses only hours that survive the out-of-control test. |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating day | Operating hours | V hours | Sum NOx, V | Sum CO, V | Valid hours NOx | Sum NOx, valid | Valid hours CO | Sum CO, valid | NOx 30-day, as recorded | CO 30-day, as recorded | NOx 30-day, valid hours | CO 30-day, valid hours |
| 2025-07-21 | 18 | 18 | 3.5397 | 4.6959 | 18 | 3.5397 | 18 | 4.6959 |   |   |   |   |
| 2025-07-22 | 24 | 24 | 5.0632 | 5.1504 | 24 | 5.0632 | 24 | 5.1504 |   |   |   |   |
| 2025-07-23 | 24 | 19 | 3.9813 | 4.5802 | 19 | 3.9813 | 19 | 4.5802 |   |   |   |   |
| 2025-07-24 | 24 | 24 | 4.628 | 5.9098 | 24 | 4.628 | 24 | 5.9098 |   |   |   |   |
| 2025-07-25 | 24 | 24 | 4.7434 | 6.3314 | 24 | 4.7434 | 24 | 6.3314 |   |   |   |   |
| 2025-07-26 | 24 | 24 | 5.1106 | 5.4779 | 24 | 5.1106 | 24 | 5.4779 |   |   |   |   |
| 2025-07-27 | 24 | 24 | 5.0253 | 6.1176 | 24 | 5.0253 | 24 | 6.1176 |   |   |   |   |
| 2025-07-28 | 24 | 24 | 5.0499 | 7.2346 | 24 | 5.0499 | 24 | 7.2346 |   |   |   |   |
| 2025-07-29 | 24 | 24 | 5.315 | 6.2823 | 24 | 5.315 | 24 | 6.2823 |   |   |   |   |
| 2025-07-30 | 24 | 24 | 4.7073 | 6.6684 | 24 | 4.7073 | 24 | 6.6684 |   |   |   |   |
| 2025-07-31 | 24 | 24 | 4.8549 | 6.5336 | 7 | 1.4033 | 24 | 6.5336 |   |   |   |   |
| 2025-08-01 | 24 | 24 | 5.281 | 7.1547 | 0 | 0 | 24 | 7.1547 |   |   |   |   |
| 2025-08-02 | 24 | 22 | 4.3495 | 5.6108 | 12 | 2.2863 | 22 | 5.6108 |   |   |   |   |
| 2025-08-03 | 24 | 24 | 4.7191 | 6.2849 | 24 | 4.7191 | 24 | 6.2849 |   |   |   |   |
| 2025-08-04 | 24 | 24 | 4.8521 | 4.8535 | 24 | 4.8521 | 24 | 4.8535 |   |   |   |   |
| 2025-08-05 | 24 | 24 | 4.8025 | 5.7207 | 24 | 4.8025 | 24 | 5.7207 |   |   |   |   |
| 2025-08-06 | 24 | 24 | 4.826 | 7.7616 | 24 | 4.826 | 24 | 7.7616 |   |   |   |   |
| 2025-08-07 | 24 | 24 | 4.7424 | 6.3261 | 24 | 4.7424 | 24 | 6.3261 |   |   |   |   |
| 2025-08-08 | 24 | 24 | 4.555 | 6.9013 | 24 | 4.555 | 24 | 6.9013 |   |   |   |   |
| 2025-08-09 | 24 | 24 | 5.0236 | 6.1652 | 24 | 5.0236 | 24 | 6.1652 |   |   |   |   |
| 2025-08-10 | 24 | 24 | 5.1317 | 6.1244 | 24 | 5.1317 | 24 | 6.1244 |   |   |   |   |
| 2025-08-11 | 24 | 24 | 4.9959 | 6.0068 | 7 | 1.4674 | 24 | 6.0068 |   |   |   |   |
| 2025-08-12 | 24 | 20 | 4.281 | 5.965 | 10 | 2.0509 | 20 | 5.965 |   |   |   |   |
| 2025-08-13 | 24 | 24 | 4.9835 | 6.8251 | 24 | 4.9835 | 24 | 6.8251 |   |   |   |   |
| 2025-08-14 | 24 | 24 | 4.7115 | 6.5598 | 24 | 4.7115 | 24 | 6.5598 |   |   |   |   |
| 2025-08-15 | 24 | 24 | 4.9452 | 5.6056 | 24 | 4.9452 | 24 | 5.6056 |   |   |   |   |
| 2025-08-16 | 24 | 24 | 5.0113 | 7.1875 | 24 | 5.0113 | 24 | 7.1875 |   |   |   |   |
| 2025-08-17 | 24 | 24 | 4.8492 | 6.7922 | 24 | 4.8492 | 24 | 6.7922 |   |   |   |   |
| 2025-08-18 | 24 | 24 | 4.6677 | 6.2517 | 24 | 4.6677 | 24 | 6.2517 |   |   |   |   |
| 2025-08-19 | 24 | 19 | 3.7812 | 4.6934 | 10 | 1.9721 | 10 | 2.4095 | 0.2042 | 0.2633 | 0.2032 | 0.2634 |
| 2025-08-20 | 24 | 24 | 4.7601 | 6.9342 | 0 | 0 | 0 | 0 | 0.2042 | 0.2642 | 0.2034 | 0.2635 |
| 2025-08-21 | 24 | 24 | 4.6237 | 5.5721 | 0 | 0 | 0 | 0 | 0.2036 | 0.2648 | 0.2031 | 0.2653 |
| 2025-08-22 | 24 | 24 | 4.8649 | 6.8998 | 0 | 0 | 0 | 0 | 0.2034 | 0.2662 | 0.2029 | 0.266 |
| 2025-08-23 | 24 | 24 | 4.8798 | 6.3422 | 0 | 0 | 0 | 0 | 0.2037 | 0.2668 | 0.2033 | 0.2668 |
| 2025-08-24 | 24 | 24 | 4.5026 | 7.2848 | 0 | 0 | 0 | 0 | 0.2034 | 0.2682 | 0.2036 | 0.2669 |
| 2025-08-25 | 24 | 24 | 4.8249 | 7.9376 | 0 | 0 | 0 | 0 | 0.203 | 0.2716 | 0.2031 | 0.2686 |
| 2025-08-26 | 24 | 24 | 4.6805 | 5.4842 | 0 | 0 | 0 | 0 | 0.2025 | 0.2708 | 0.2028 | 0.2692 |
| 2025-08-27 | 24 | 18 | 3.5031 | 4.7707 | 0 | 0 | 0 | 0 | 0.202 | 0.2696 | 0.2024 | 0.2677 |
| 2025-08-28 | 24 | 24 | 4.9461 | 6.3879 | 0 | 0 | 0 | 0 | 0.2015 | 0.2697 | 0.2013 | 0.268 |
| 2025-08-29 | 24 | 24 | 4.8021 | 6.2796 | 0 | 0 | 0 | 0 | 0.2016 | 0.2692 | 0.2016 | 0.2675 |
| 2025-08-30 | 24 | 24 | 4.8051 | 6.4486 | 0 | 0 | 0 | 0 | 0.2016 | 0.269 | 0.2016 | 0.2672 |
| 2025-08-31 | 24 | 24 | 5.0604 | 6.9015 | 0 | 0 | 0 | 0 | 0.2013 | 0.2687 | 0.2016 | 0.2654 |
| 2025-09-01 | 6 | 6 | 1.2131 | 1.7169 | 0 | 0 | 0 | 0 | 0.2014 | 0.2693 | 0.202 | 0.266 |
| 2025-09-02 | 24 | 24 | 4.871 | 6.146 | 0 | 0 | 0 | 0 | 0.2016 | 0.2691 | 0.2023 | 0.2663 |
| 2025-09-03 | 24 | 24 | 4.4562 | 6.5253 | 0 | 0 | 0 | 0 | 0.201 | 0.2715 | 0.2023 | 0.2708 |
| 2025-09-04 | 24 | 24 | 5.0407 | 5.2514 | 0 | 0 | 0 | 0 | 0.2014 | 0.2708 | 0.2025 | 0.2732 |
| 2025-09-05 | 24 | 24 | 4.7719 | 5.4411 | 0 | 0 | 0 | 0 | 0.2013 | 0.2674 | 0.2027 | 0.2691 |
| 2025-09-06 | 24 | 24 | 4.9545 | 7.3881 | 0 | 0 | 0 | 0 | 0.2016 | 0.269 | 0.2032 | 0.2696 |
| 2025-09-07 | 24 | 24 | 5.0054 | 6.9693 | 0 | 0 | 0 | 0 | 0.2023 | 0.2691 | 0.2046 | 0.2679 |
| 2025-09-08 | 24 | 20 | 3.9416 | 5.2696 | 0 | 0 | 0 | 0 | 0.2019 | 0.2693 | 0.2041 | 0.269 |
| 2025-09-09 | 24 | 21 | 4.3048 | 5.2252 | 12 | 2.415 | 12 | 3.2313 | 0.2015 | 0.2692 | 0.2026 | 0.2706 |
| 2025-09-10 | 24 | 24 | 4.8082 | 6.2102 | 24 | 4.8082 | 24 | 6.2102 | 0.2013 | 0.2695 | 0.2021 | 0.2716 |
| 2025-09-11 | 24 | 24 | 4.7136 | 6.117 | 24 | 4.7136 | 24 | 6.117 | 0.2007 | 0.2682 | 0.2013 | 0.2672 |
| 2025-09-12 | 24 | 24 | 4.9064 | 6.7216 | 24 | 4.9064 | 24 | 6.7216 | 0.2006 | 0.268 | 0.2009 | 0.2668 |
| 2025-09-13 | 24 | 24 | 4.6896 | 7.5263 | 24 | 4.6896 | 24 | 7.5263 | 0.2006 | 0.2694 | 0.2008 | 0.2713 |
| 2025-09-14 | 24 | 24 | 4.8635 | 7.2165 | 24 | 4.8635 | 24 | 7.2165 | 0.2004 | 0.2718 | 0.2005 | 0.2788 |
| 2025-09-15 | 24 | 24 | 4.8059 | 7.4587 | 24 | 4.8059 | 24 | 7.4587 | 0.2001 | 0.2722 | 0.1995 | 0.2801 |

… (232 more rows in the original file)

… (4 more sheets in the original file: RATA May 2025, CGA readings, Hourly, Basis)

## Memo\_S\_White\_B4\_CEMS\_2026-05-21.docx

[Open the file](output/Memo_S_White_B4_CEMS_2026-05-21.docx) · Word document, 115 KB

**Haystack Valley Foods, Inc. Memo**

| **To**      | Samuel White, VP Manufacturing                                                                            |
|-------------|-----------------------------------------------------------------------------------------------------------|
| **From**    | Bonnie Snyder, Director, Environmental Compliance                                                         |
| **Date**    | Thursday 21 May 2026                                                                                      |
| **Subject** | **Boiler 4 emissions monitor: not valid since 18 November. Five things I need from you, two by tomorrow** |

The monitor that proves our NOx and CO compliance has had an air leak for most of the past ten months. Under the federal quality rules much of its data does not count, and three quarterly reports you certified say that it does. We must correct them. The fix is almost certainly a pipe fitting, not the \$46,800 analyzer.

**What the record shows**

A loose fitting at the stack let outside air into the sample. The August test failed on every channel. We repaired it on 8 September and passed the next day. It leaked again after the heated line went cold on 12 November, and the November test failed the same way. No repair since is on record, and the gauge still shows the leak. Our old plan used the wrong pass mark, so both failures went out as passes. The February test was run at the wrong point, bypassed the leak, and does not count.

| **Valid data (license minimum 90 %)** | **Q3 2025** | **Q4 2025** | **Q1 2026** | **Q2 2026**  |
|---------------------------------------|-------------|-------------|-------------|--------------|
| As reported                           | 98.1 %      | 98.3 %      | 98.9 %      | due 30 July  |
| Corrected, NOx / CO                   | 66 % / 71 % | 53 % / 53 % | 0 % / 0 %   | 29 % at best |

I see no sign that we broke an emission limit. The leak dilutes the pollutants and raises oxygen together, and the calculation corrects for that. The highest 30-day averages recorded were 0.21 for NOx (limit 0.30) and 0.28 for CO (limit 0.45). But we cannot use invalid hours to prove it, and this quarter will also miss the 90 percent minimum whatever we do now.

**Our view on the analyzer: do not buy it**

The vendor’s own test in March put gas straight into the NOx analyzer and it read within 1 percent. CO read low by the same share as NOx, and oxygen read high, which a worn NOx analyzer cannot cause. A new one would read the same diluted sample. Steven’s crew needs to remake the fitting and pass a full test from the stack, by tomorrow if possible. Each day’s delay loses another day of valid data. If the test still fails with the leak fixed, I will come back to you.

**The annual accuracy test must be on 9 and 10 June**

It is due this quarter because the boiler runs this quarter. The tester suggested 28 July, which would be a further violation. 9 and 10 June are his only dates with the boiler on, and Line 2 must stay up to hold enough load. Cost: \$14,000 for the tester and about \$11,000 for raw potatoes, \$25,000 in all. That is \$15,800 more than July.

**What I need from you**

|     | **Decision or signature**                                                                                                                                                                      | **By**         |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| 1   | **Approve \$25,000** for the June test: tester’s purchase order, and Keith to buy raw for Line 2                                                                                               | **Fri 22 May** |
| 2   | **Decline the \$46,800 analyzer.** The quote lapses on 31 May. Approve \$1,920 of calibration gas instead: the new NOx limit needs it at the 20 July restart, and it takes six weeks to arrive | **Fri 22 May** |
| 3   | **Sign the revised monitoring plan** (Revision 6). The Maine DEP has asked for it by Fri 29 May                                                                                                | Thu 28 May     |
| 4   | **Sign the letter reporting these deviations** to the DEP. The license allows ten working days from when we learned of them. It should go with the plan                                        | Thu 28 May     |
| 5   | **Certify corrected reports** for Q3 2025, Q4 2025 and Q1 2026. The license allows 30 days                                                                                                     | Fri 12 June    |

The DEP has the three reports but has not yet reviewed them in detail. It may still take enforcement action. We are better placed if it hears this from us first.
