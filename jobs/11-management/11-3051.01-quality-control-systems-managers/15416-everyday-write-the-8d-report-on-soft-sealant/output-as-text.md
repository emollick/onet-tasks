# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 8D\_NCR-26-014\_Ocotillo\_SCAR-26-031.docx

[Open the file](output/8D_NCR-26-014_Ocotillo_SCAR-26-031.docx) · Word document, 48 KB

#### Tijeras Insulating Glass, Inc.: 8D Corrective Action Report

| **NCR no.**           | NCR-26-014                              | **Customer**            | Ocotillo Curtainwall Systems, Tempe, AZ                                   |
|-----------------------|-----------------------------------------|-------------------------|---------------------------------------------------------------------------|
| **Customer SCAR no.** | SCAR-26-031, issued 02/02/2026          | **Customer PO**         | 26-1187, Rio Salado Commons, Building B                                   |
| **Our sales order**   | SO-48213. Replacements on SO-48213-R    | **Product**             | 1 in. insulating glass units, two-part silicone secondary seal, 128 units |
| **Date opened**       | 02/02/2026 (SCAR issued)                | **Date of this report** | 02/11/2026. Action status as of 02/10/2026                                |
| **Prepared by**       | Gabriel Weaver, Quality Systems Manager | **Report status**       | Open. D8 not signed. Closure review 03/20/2026                            |

##### D1. Team

*Name and role. Mark the team lead and the sponsor.*

| **Name**         | **Role**                               |
|------------------|----------------------------------------|
| Gabriel Weaver   | Quality Systems Manager. **Team lead** |
| Virginia Sanders | Director of Operations. **Sponsor**    |
| Natalie Wang     | IG production supervisor               |
| Melissa Stewart  | QC technician, day shift               |
| Duane Clark      | Maintenance lead                       |
| Carlos Esposito  | Shipping and yard lead                 |
| Dakota Rogers    | Line 2 sealing operator, days          |
| Delia Petrov     | Line 2 sealing operator, swing         |

##### D2. Problem description

*What, where, when, how many, how found. Give measurements against the requirement.*

On 01/30/2026 Ocotillo’s frame line found units with soft, tacky secondary sealant. On some, the inboard lite moved when the unit was set on its blocks. Ocotillo had received 128 units: 90 on 01/22/2026 (BOL 60420) and 38 on 01/28/2026 (BOL 60456). It examined 105 units on seven racks and rejected 19, on racks R-2200 and R-2206. When the SCAR was issued, racks R-2208 and R-2237 had not been examined. All 128 are on hold in Tempe and none has left Ocotillo’s shop.

The sealant on these units was short of catalyst and did not cure fully. All 19 rejects were sealed on our Line 2. This is a structural glazing component, so the units must not be installed.

| **Measurement**                       | **Found**              | **Requirement**                               | **Source**     |
|---------------------------------------|------------------------|-----------------------------------------------|----------------|
| Shore A, 19 rejected units            | 15 to 25               | 35 minimum at full cure (supplier data sheet) | SCAR section 2 |
| Shore A, 5 sound units for comparison | 38 to 41               | 35 minimum                                    | SCAR section 2 |
| Line 2 snap time, 01/16 to 01/20      | Over 60, 68 and 74 min | 25 to 50 min                                  | QC log, Line 2 |
| Line 2 ratio, 01/20 08:25             | 13.8 : 1               | 9.0 to 11.0 : 1 by weight                     | QC log, Line 2 |

The affected units are more than the 19 rejected. **64 of the 128 units delivered must not be installed. They are listed by serial number in Annex A.** Annex B answers SCAR section 3 line by line.

##### D3. Containment

*State how the suspect population was set. Account for every suspect unit.*

**How the suspect population was set.** Suspect means every unit sealed on Line 2 after the last known good check and up to the line stop, taken serial by serial from the unit log. We did not sample or use percentages.

- **Last known good check: Thursday 01/15/2026, 14:35.** Snap time 47 minutes, limit 25 to 50. This was longer than the 35 to 39 minutes seen on Line 2 since 01/05, but in limits, and its retained cup cured to 37 Shore A. The nearest units were completed at 14:17 (good) and 14:51 (suspect).

- **Line stop: Tuesday 01/20/2026, 08:40.** The last unit before the stop was completed at 08:31.

- **First known good check: Tuesday 01/20/2026, 13:05,** after the repair. Snap time 37 minutes, ratio 10.1 : 1. No unit was sealed between the stop and this check. Production restarted at 13:45.

- Line 1 has its own pumps. Every Line 1 check in the period was in limits, so Line 1 units are not suspect.

**289 units were sealed in this window.** The table accounts for all of them.

[TABLE]

The tagged yard racks in Albuquerque also carry 26 units sealed after the repair. They are not suspect and are not counted above.

**Units delivered on PO 26-1187, by rack**

[TABLE]

- All 19 units Ocotillo rejected are in the 64. The other 45 are 31 that passed Ocotillo’s touch check and 14 on R-2208 not yet examined.

- Racks R-2197 and R-2199 had no rejects, but 20 units on them were sealed after our last good check. We have no check that clears them, so they must not be installed. We will not clear any unit in the window by touch or hardness.

- **The other 64 units may be used.** They were sealed on Line 1, or on Line 2 before the window opened or after the repair, with the checks on either side in limits.

**Disposition and replacement.** All 64 units will be scrapped and remade at our cost on SO-48213-R. Line 1 is scheduled to make them on 02/12 and 02/13/2026. **They ship on 02/18/2026.** The same truck brings the 64 suspect units back.

##### D4. Root cause

*Give evidence and its source for each.*

**Timeline**

Times are as logged.

| **Date and time** | **What happened**                                                                                                  | **Source**           |
|-------------------|--------------------------------------------------------------------------------------------------------------------|----------------------|
| 03/20/2025        | Line 2 catalyst check valve rebuilt. Next rebuild due 09/19/2025.                                                  | CMMS WO 31199        |
| 09/17/2025        | Rebuild deferred to 11/14/2025. No line time.                                                                      | CMMS WO 31499        |
| 11/12/2025        | Rebuild deferred again to “Q1 2026”, no date set. Kit in stock.                                                    | CMMS WO 31499        |
| 01/12/2026 06:10  | Last Line 2 ratio check in limits before the failure, 10.2 : 1.                                                    | QC log               |
| 01/15/2026 14:35  | Snap time 47 min. In limits. **Last known good check.**                                                            | QC log               |
| 01/15/2026 16:50  | Catalyst drum change. Butterfly passed. No snap test, none required.                                               | QC log               |
| 01/16/2026 06:10  | **Snap over 60 min. Out of limits.** Butterfly passed. Production told. Line kept running.                         | QC log, team notes   |
| 01/16/2026 14:35  | Snap 68 min. Out of limits. Shift lead told. Line kept running.                                                    | QC log               |
| 01/17/2026        | Saturday overtime, 06:15 to 11:00. No sealant check. 47 units sealed.                                              | QC log, unit log     |
| 01/19/2026        | Plant closed.                                                                                                      | Unit log             |
| 01/20/2026 06:10  | Snap 74 min. Out of limits. Line kept running.                                                                     | QC log               |
| 01/20/2026 08:25  | Weekly ratio check, 13.8 : 1. **Line stopped 08:40.** Logged as a machine breakdown.                               | QC log, WO 31877     |
| 01/20/2026 13:05  | Check valve parts replaced. Ratio 10.1 : 1, snap 37 min. **First known good check.** Running at 13:45.             | QC log, WO 31877     |
| 01/21/2026        | BOL 60420 leaves with 90 units. 35 are suspect.                                                                    | Shipping log         |
| 01/27/2026        | BOL 60456 leaves with 38 units. 29 are suspect.                                                                    | Shipping log         |
| 01/30/2026        | Ocotillo finds soft sealant.                                                                                       | SCAR                 |
| 02/03/2026        | We ask Ocotillo to hold the whole order. Shipping is told and tags our yard racks.                                 | Team notes, rack log |
| 02/04/2026        | Quality Alert QA-26-03 goes into force on both lines. The other customers who received suspect units are notified. | Team notes           |

**Why it occurred**

**Cause A1. The catalyst check valve on the Line 2 metering pump was not sealing.** This valve stops catalyst running back on the pump’s return stroke. When it leaks, each stroke delivers less catalyst and the sealant does not cure fully. Nothing shows on the outside of the pump.

- The valve ball was scored and there was cured catalyst on the seat (WO 31877, old parts kept).

- Only the ball, seat and spring were replaced. No other part or setting was changed and the same drums stayed on. Ratio went from 13.8 to 10.1 : 1 and snap time from 74 to 37 minutes (WO 31877, QC log).

- Bench test 02/05/2026, catalyst at 40 psi back pressure: the old valve leaked back 38 g in 60 seconds. A new valve in the same setup leaked 0 g.

- At the 13.8 : 1 check the pump delivered 29.8 g of catalyst to 411.6 g of base. At 10 : 1 it should have delivered about 41 g. It was about 28% short.

- We did not measure ratio between 01/12 and 01/20, so we cannot say exactly when the leak began. Snap times show it getting worse from 01/15 to 01/20.

**Cause A2. The rebuild that prevents this was four months overdue, and our system allowed it.**

- The 6-month rebuild (PM-204) was due 09/19/2025. It was put off twice for line time with the kit in stock. The valve had run 10 months since its last rebuild (WO 31199, 31499, 31877).

- Maintenance and Production can move a PM between themselves. Quality is not told, and was not told here (team notes).

- Six months left little margin. Valve balls were already lightly scored or worn at 6 months in 2025, on both lines. The Line 1 ball was lightly scored again after less than 5 months on 02/06/2026 (WO 31199, 31498, 31942).

**Why it was not detected**

The check did find it, four days before we stopped the line. We did not act on the result, and after we stopped we did not trace the product or hold it. B1 is what we got wrong before the 01/20 stop. B2 is what we got wrong after it.

**Cause B1. Our check procedure, QP-14 Rev D, let the line run on a failed snap test.**

- For a snap time out of limits, Rev D says record it, tell the shift lead and repeat at the next shift start. Only a failed ratio check stops the line. That is what was done on 01/16 and 01/20.

- We put the 01/16 result down to a cold bay. We did not test that. Line 1 was in the same bay that morning and snapped in 41 minutes.

- 217 of the 289 units were sealed after the first failed snap test was taken at 06:10 on 01/16.

- Rev D does not mention overtime. On Saturday 01/17 we sealed 47 units with no check, after two failed snap tests the day before.

- Rev D asks for ratio only once a week, and asks for only a butterfly test at a drum change. The butterfly test shows mixing. It does not measure ratio, and it passed every time.

- Final inspection passed the units. The rejects it logged are for glass, spacer and debris defects. It has no record of a sealant cure check.

**Cause B2. After the 01/20 stop we handled failed product as a machine breakdown.** Nothing in our system tied a failed QC check to an NCR, a look back at units already made, or a hold in Shipping.

- We did not open an NCR on 01/20, and nobody looked back at the units already sealed.

- Nobody told Shipping. Shipping first heard on 02/03.

- **None of the suspect units had left our plant when we stopped the line. All 208 that shipped, to four customers, left between 01/21 and 01/27.** 64 of them went to Ocotillo: 35 the day after the stop and 29 a week after it.

- We had what we needed to hold both Ocotillo loads and to warn Ocotillo. We did neither. Ocotillo found the problem itself on 01/30.

**Other causes considered**

Ocotillo’s glaziers suspected out-of-date sealant or a bad catalyst lot. The records rule out both.

[TABLE]

##### D5. Corrective actions chosen

*Tie each action to a cause in D4.*

[TABLE]

##### D6. Implementation and verification

*Status of each action, and data since the fix.*

**Status of each action as of 02/10/2026.** Three are in place: actions 1, 2 and 3. The other six are not complete.

| **\#** | **Status**                                                            | **Evidence now, or how we will show it worked**                                                                                                        |
|--------|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1      | **Done** 01/20/2026                                                   | Ratio 10.1 : 1 and snap 37 min at restart. All Line 2 checks since are in limits (below).                                                              |
| 2      | **Done** 02/06/2026                                                   | Ratio 10.0 : 1 after the rebuild. Line 1 checks on 02/09 and 02/10 in limits.                                                                          |
| 3      | **In force** 02/04/2026                                               | Daily ratio recorded on both lines every production day since. Snap test done at the 02/05 Line 2 drum change, 36 min.                                 |
| 4      | In draft                                                              | Rev E released, with the four QA-26-03 rules in it.                                                                                                    |
| 5      | Open                                                                  | PM-204 shows a 3-month interval in CMMS for both pumps. Old valve parts checked for wear at each rebuild.                                              |
| 6      | Open                                                                  | CMMS refuses a trial deferral that has no Quality sign-off.                                                                                            |
| 7      | Open                                                                  | At the 03/20 review, every line stop for a failed check has a same-shift NCR and a Shipping hold. Until this action is in, QA-26-03 requires the hold. |
| 8      | Part done. QA-26-03 briefed 02/04 and 02/05. Rev E briefing to follow | Signed briefing record for both shifts and the weekend crew.                                                                                           |
| 9      | Open. Quote requested                                                 | Alarm and interlock shown to stop the line on a low-catalyst test before it goes into service.                                                         |

**Data since the fix, through 02/10/2026** (QC log)

| **Line and period**              | **Snap time, limit 25 to 50 min** | **Ratio, limit 9.0 to 11.0 : 1** | **Out of limits** |
|----------------------------------|-----------------------------------|----------------------------------|-------------------|
| Line 2, from restart 01/20 13:05 | 33 checks, 35 to 39 min           | 8 checks, 9.9 to 10.3            | 0                 |
| Line 2, from 02/04 (QA-26-03)    | 11 checks, 35 to 39 min           | 5 checks, 9.9 to 10.3            | 0                 |
| Line 1, from 02/04 (QA-26-03)    | 5 checks, 35 to 38 min            | 5 checks, 9.9 to 10.2            | 0                 |

- Four retained Line 2 cups from after the repair, 01/20 and 01/21, read 39 to 42 Shore A. The three taken from 01/16 to the stop read 15 to 21.

- **5 of the 30 production days needed for closure are complete.** This is early data. It is not yet proof.

##### D7. Preventing recurrence

*Systems, procedures and similar equipment.*

These carry the fix past this one valve. Those not yet complete are marked with their due date.

- **Similar equipment.** Line 1 has the same type of pump and valve. It was rebuilt early on 02/06/2026. It made no suspect units. All actions on checks, PM and holds cover both lines. The ratio monitor goes on Line 2 first. Line 1 has no date yet.

- **Maintenance system.** The rebuild interval goes to 3 months (due 02/13/2026). Sealant pump PMs become quality-critical, so Quality must agree to any deferral (due 02/20/2026).

- **Procedure.** QP-14 Rev E replaces the alert and makes a failed snap test a line stop and a product hold, on every shift including overtime (due 02/20/2026).

- **Nonconformance and shipping.** A line stop for a failed QC check becomes an NCR and a Shipping hold the same shift, whatever the machine fault turns out to be (due 02/13/2026).

- **Detection on the line.** The ratio monitor will watch catalyst delivery while the line runs, not once a day (due 03/31/2026).

##### D8. Closure

*Criteria for closure. Sign only when met.*

**Not closed and not signed.** Criterion: 30 production days in a row from 02/04/2026 with every snap and ratio check in limits on both lines. Day 30 is 03/17/2026. Review is 03/20/2026. The 8D will not close before that review. One check out of limits breaks the run.

Action 9 is due 03/31/2026, after the review. It stays open to its own date, and we will report its status at the review.

| **Role**                | **Name**         | **Signature** | **Date** |
|-------------------------|------------------|---------------|----------|
| Quality Systems Manager | Gabriel Weaver   |               |          |
| Director of Operations  | Virginia Sanders |               |          |

##### Annex A. Affected serial numbers

*Units delivered to this customer.*

**64 units. Do not install any of them.** 35 came on BOL 60420 and 29 on BOL 60456. The first digit of the serial is the line. The next four are the last digit of the year and the day of the year: 6015 is 01/15/2026 and 6016 is 01/16/2026. Two serials in the run are missing from the list, 2-6016-037 and 2-6016-095. They were scrapped here and never shipped.

| **Serial** | **Mark** | **Rack** | **BOL** |
|------------|----------|----------|---------|
| 2-6015-076 | A3       | R-2197   | 60420   |
| 2-6015-077 | A3       | R-2197   | 60420   |
| 2-6015-078 | A3       | R-2197   | 60420   |
| 2-6015-079 | A3       | R-2197   | 60420   |
| 2-6015-080 | A3       | R-2197   | 60420   |
| 2-6015-081 | B2       | R-2199   | 60420   |
| 2-6015-082 | B2       | R-2199   | 60420   |
| 2-6015-083 | B2       | R-2199   | 60420   |
| 2-6015-084 | B2       | R-2199   | 60420   |
| 2-6015-085 | B2       | R-2199   | 60420   |
| 2-6015-086 | C1       | R-2199   | 60420   |
| 2-6015-087 | C1       | R-2199   | 60420   |
| 2-6015-088 | C1       | R-2199   | 60420   |
| 2-6015-089 | C1       | R-2199   | 60420   |
| 2-6015-090 | C1       | R-2199   | 60420   |
| 2-6015-091 | D2       | R-2199   | 60420   |
| 2-6015-092 | D2       | R-2199   | 60420   |
| 2-6015-093 | D2       | R-2199   | 60420   |
| 2-6015-094 | D2       | R-2199   | 60420   |
| 2-6015-095 | D2       | R-2199   | 60420   |
| 2-6015-096 | E3       | R-2200   | 60420   |
| 2-6015-097 | E3       | R-2200   | 60420   |
| 2-6015-098 | E3       | R-2200   | 60420   |
| 2-6015-099 | E3       | R-2200   | 60420   |
| 2-6015-100 | E3       | R-2200   | 60420   |
| 2-6015-101 | F2       | R-2200   | 60420   |
| 2-6015-102 | F2       | R-2200   | 60420   |
| 2-6015-103 | F2       | R-2200   | 60420   |
| 2-6015-104 | F2       | R-2200   | 60420   |
| 2-6015-105 | F2       | R-2200   | 60420   |
| 2-6015-106 | G3       | R-2200   | 60420   |
| 2-6016-015 | C1       | R-2200   | 60420   |
| 2-6016-016 | D2       | R-2200   | 60420   |
| 2-6016-017 | D2       | R-2200   | 60420   |
| 2-6016-018 | D2       | R-2200   | 60420   |
| 2-6016-019 | D2       | R-2206   | 60456   |
| 2-6016-020 | D2       | R-2206   | 60456   |
| 2-6016-021 | E3       | R-2206   | 60456   |
| 2-6016-022 | E3       | R-2206   | 60456   |
| 2-6016-023 | E3       | R-2206   | 60456   |
| 2-6016-024 | E3       | R-2206   | 60456   |
| 2-6016-025 | E3       | R-2206   | 60456   |
| 2-6016-026 | F2       | R-2206   | 60456   |
| 2-6016-027 | F2       | R-2206   | 60456   |
| 2-6016-028 | F2       | R-2206   | 60456   |
| 2-6016-029 | F2       | R-2206   | 60456   |
| 2-6016-030 | F2       | R-2206   | 60456   |
| 2-6016-031 | G3       | R-2206   | 60456   |
| 2-6016-032 | G3       | R-2206   | 60456   |
| 2-6016-033 | G3       | R-2206   | 60456   |
| 2-6016-034 | G3       | R-2208   | 60456   |
| 2-6016-035 | G3       | R-2208   | 60456   |
| 2-6016-036 | A3       | R-2208   | 60456   |
| 2-6016-038 | A3       | R-2208   | 60456   |
| 2-6016-092 | D2       | R-2208   | 60456   |
| 2-6016-093 | D2       | R-2208   | 60456   |
| 2-6016-094 | D2       | R-2208   | 60456   |
| 2-6016-096 | E3       | R-2208   | 60456   |
| 2-6016-097 | E3       | R-2208   | 60456   |
| 2-6016-098 | E3       | R-2208   | 60456   |
| 2-6016-099 | E3       | R-2208   | 60456   |
| 2-6016-100 | F2       | R-2208   | 60456   |
| 2-6016-101 | F2       | R-2208   | 60456   |
| 2-6016-102 | F2       | R-2208   | 60456   |

##### Annex B. Answers to SCAR-26-031, section 3

Line numbers are those of the SCAR.

[TABLE]

## NCR-26-014\_Suspect\_Unit\_List\_INTERNAL.xlsx

[Open the file](output/NCR-26-014_Suspect_Unit_List_INTERNAL.xlsx) · Excel workbook, 42 KB

**Sheet: Summary**

| NCR-26-014: suspect unit summary. INTERNAL ONLY, names other customers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts are live from the “Suspect units” and “Yard scrap &amp; release” tabs. Shipping status is from the rack log of 02/11/2026. |   |   |   |   |   |   |   |
| Customer | Shipped | In yard | Scrapped at inspection | Total suspect | BOLs | Ship dates | Where the shipped units stand |
| Ocotillo Curtainwall Systems | 64 | 0 | 2 | 66 | 60420, 60456 | 01/21/2026, 01/27/2026 | On hold in Tempe. Replacements ship and units return 02/18/2026 |
| Cholla Window Systems | 55 | 0 | 0 | 55 | 60423 | 01/22/2026 | Notified 02/04/2026. Hold not confirmed, no return or remake date in our notes |
| Four Corners Architectural Glass | 0 | 47 | 1 | 48 | None shipped | None shipped | None shipped. Remake needed, no date in our notes |
| High Plains Glazing | 53 | 0 | 0 | 53 | 60437 | 01/23/2026 | Notified 02/04/2026. Hold not confirmed, no return or remake date in our notes |
| Manzano Storefront &amp; Glass | 36 | 30 | 1 | 67 | 60440 | 01/23/2026 | Notified 02/04/2026. Hold not confirmed, no return or remake date in our notes |
| Total | 208 | 77 | 4 | 289 |   |   |   |
| Check against the 8D |   |   |   |   |   |   |   |
| Figure in the 8D | 8D | This list | Result |   |   |   |   |
| Sealed in the window | 289 | 289 | Match |   |   |   |   |
| Shipped, all customers | 208 | 208 | Match |   |   |   |   |
| Shipped to Ocotillo (Annex A) | 64 | 64 | Match |   |   |   |   |
| of which on BOL 60420 | 35 | 35 | Match |   |   |   |   |
| of which on BOL 60456 | 29 | 29 | Match |   |   |   |   |
| of which rejected by Ocotillo | 19 | 19 | Match |   |   |   |   |
| Shipped to three other customers | 144 | 144 | Match |   |   |   |   |
| In yard, to scrap | 77 | 77 | Match |   |   |   |   |
| In yard, suspect per unit list | 77 | 77 | Match |   |   |   |   |
| Scrapped at final inspection | 4 | 4 | Match |   |   |   |   |
| In yard on tagged racks, to release (not suspect) | 26 | 26 | Match |   |   |   |   |
| Notes |   |   |   |   |   |   |   |
| The four units scrapped at final inspection were sealed in the window but rejected for other defects. They have no rack and never shipped. |   |   |   |   |   |   |   |
| All 208 shipped suspect units left after the 01/20/2026 line stop, between 01/21 and 01/27/2026. |   |   |   |   |   |   |   |
| R-2270 (Yard B-08, 9 units, not tagged) is also in the yard. It is Line 1 product sealed 01/23/2026 and is not suspect. |   |   |   |   |   |   |   |
| Ocotillo also holds 64 units from the same order that are not suspect and may be used. They are not in this list. |   |   |   |   |   |   |   |

**Sheet: Suspect units**

| NCR-26-014: suspect units, all customers. INTERNAL ONLY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every unit sealed on Line 2 after 01/15/2026 14:35 and up to the line stop 01/20/2026 08:40. One row per serial. Sources: IG unit log; rack and shipping log of 02/11/2026; SCAR-26-031. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Customer | SO | Mark | W (in) | H (in) | Sealed | Shift | Base lot | Catalyst lot | Rack | Status | Where it is now | BOL | Ship date | Yard location |
| 2-6015-076 | Ocotillo Curtainwall Systems | 48213 | A3 | 47.75 | 66.5 | 2026-01-15 14:51 | Swing | B-25117 | C-5098 | R-2197 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-077 | Ocotillo Curtainwall Systems | 48213 | A3 | 47.75 | 66.5 | 2026-01-15 14:56 | Swing | B-25117 | C-5098 | R-2197 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-078 | Ocotillo Curtainwall Systems | 48213 | A3 | 47.75 | 66.5 | 2026-01-15 15:02 | Swing | B-25117 | C-5098 | R-2197 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-079 | Ocotillo Curtainwall Systems | 48213 | A3 | 47.75 | 66.5 | 2026-01-15 15:08 | Swing | B-25117 | C-5098 | R-2197 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-080 | Ocotillo Curtainwall Systems | 48213 | A3 | 47.75 | 66.5 | 2026-01-15 15:13 | Swing | B-25117 | C-5098 | R-2197 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-081 | Ocotillo Curtainwall Systems | 48213 | B2 | 60 | 90 | 2026-01-15 15:19 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-082 | Ocotillo Curtainwall Systems | 48213 | B2 | 60 | 90 | 2026-01-15 15:24 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-083 | Ocotillo Curtainwall Systems | 48213 | B2 | 60 | 90 | 2026-01-15 15:29 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-084 | Ocotillo Curtainwall Systems | 48213 | B2 | 60 | 90 | 2026-01-15 15:34 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-085 | Ocotillo Curtainwall Systems | 48213 | B2 | 60 | 90 | 2026-01-15 15:40 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-086 | Ocotillo Curtainwall Systems | 48213 | C1 | 54 | 96 | 2026-01-15 15:47 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-087 | Ocotillo Curtainwall Systems | 48213 | C1 | 54 | 96 | 2026-01-15 15:53 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-088 | Ocotillo Curtainwall Systems | 48213 | C1 | 54 | 96 | 2026-01-15 15:58 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-089 | Ocotillo Curtainwall Systems | 48213 | C1 | 54 | 96 | 2026-01-15 16:03 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-090 | Ocotillo Curtainwall Systems | 48213 | C1 | 54 | 96 | 2026-01-15 16:07 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-091 | Ocotillo Curtainwall Systems | 48213 | D2 | 47.75 | 96 | 2026-01-15 16:14 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-092 | Ocotillo Curtainwall Systems | 48213 | D2 | 47.75 | 96 | 2026-01-15 16:21 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-093 | Ocotillo Curtainwall Systems | 48213 | D2 | 47.75 | 96 | 2026-01-15 16:28 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-094 | Ocotillo Curtainwall Systems | 48213 | D2 | 47.75 | 96 | 2026-01-15 16:35 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-095 | Ocotillo Curtainwall Systems | 48213 | D2 | 47.75 | 96 | 2026-01-15 16:42 | Swing | B-25117 | C-5098 | R-2199 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-096 | Ocotillo Curtainwall Systems | 48213 | E3 | 60 | 96 | 2026-01-15 16:48 | Swing | B-25117 | C-5098 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-097 | Ocotillo Curtainwall Systems | 48213 | E3 | 60 | 96 | 2026-01-15 16:55 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-098 | Ocotillo Curtainwall Systems | 48213 | E3 | 60 | 96 | 2026-01-15 17:01 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-099 | Ocotillo Curtainwall Systems | 48213 | E3 | 60 | 96 | 2026-01-15 17:07 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-100 | Ocotillo Curtainwall Systems | 48213 | E3 | 60 | 96 | 2026-01-15 17:13 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-101 | Ocotillo Curtainwall Systems | 48213 | F2 | 54 | 84.25 | 2026-01-15 17:19 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-102 | Ocotillo Curtainwall Systems | 48213 | F2 | 54 | 84.25 | 2026-01-15 17:26 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-103 | Ocotillo Curtainwall Systems | 48213 | F2 | 54 | 84.25 | 2026-01-15 17:32 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-104 | Ocotillo Curtainwall Systems | 48213 | F2 | 54 | 84.25 | 2026-01-15 17:38 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-105 | Ocotillo Curtainwall Systems | 48213 | F2 | 54 | 84.25 | 2026-01-15 17:44 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-106 | Ocotillo Curtainwall Systems | 48213 | G3 | 60 | 66.5 | 2026-01-15 17:51 | Swing | B-25117 | C-5127 | R-2200 | Shipped | Ocotillo, Tempe, AZ. On hold | 60420 | 2026-01-21 |   |
| 2-6015-107 | Cholla Window Systems | 48220 | G1 | 60 | 60 | 2026-01-15 17:57 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-108 | Cholla Window Systems | 48220 | G1 | 60 | 60 | 2026-01-15 18:05 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-109 | Cholla Window Systems | 48220 | G1 | 60 | 60 | 2026-01-15 18:11 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-110 | Cholla Window Systems | 48220 | G1 | 60 | 60 | 2026-01-15 18:17 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-111 | Cholla Window Systems | 48220 | A3 | 60 | 72 | 2026-01-15 18:26 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-112 | Cholla Window Systems | 48220 | A3 | 60 | 72 | 2026-01-15 19:02 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-113 | Cholla Window Systems | 48220 | A3 | 60 | 72 | 2026-01-15 19:07 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-114 | Cholla Window Systems | 48220 | A3 | 60 | 72 | 2026-01-15 19:12 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-115 | Cholla Window Systems | 48220 | A3 | 60 | 72 | 2026-01-15 19:17 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-116 | Cholla Window Systems | 48220 | B4 | 36 | 84.25 | 2026-01-15 19:25 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-117 | Cholla Window Systems | 48220 | B4 | 36 | 84.25 | 2026-01-15 19:31 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-118 | Cholla Window Systems | 48220 | B4 | 36 | 84.25 | 2026-01-15 19:37 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-119 | Cholla Window Systems | 48220 | B4 | 36 | 84.25 | 2026-01-15 19:44 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-120 | Cholla Window Systems | 48220 | B4 | 36 | 84.25 | 2026-01-15 19:52 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-121 | Cholla Window Systems | 48220 | C1 | 42.5 | 84.25 | 2026-01-15 19:57 | Swing | B-25117 | C-5127 | R-2201 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-122 | Cholla Window Systems | 48220 | C1 | 42.5 | 84.25 | 2026-01-15 20:03 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-123 | Cholla Window Systems | 48220 | C1 | 42.5 | 84.25 | 2026-01-15 20:09 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-124 | Cholla Window Systems | 48220 | C1 | 42.5 | 84.25 | 2026-01-15 20:16 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-125 | Cholla Window Systems | 48220 | C1 | 42.5 | 84.25 | 2026-01-15 20:22 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-126 | Cholla Window Systems | 48220 | D1 | 60 | 90 | 2026-01-15 20:28 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-127 | Cholla Window Systems | 48220 | D1 | 60 | 90 | 2026-01-15 20:34 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-128 | Cholla Window Systems | 48220 | D1 | 60 | 90 | 2026-01-15 20:40 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-129 | Cholla Window Systems | 48220 | D1 | 60 | 90 | 2026-01-15 20:46 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-130 | Cholla Window Systems | 48220 | D1 | 60 | 90 | 2026-01-15 20:53 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-131 | Cholla Window Systems | 48220 | E3 | 36 | 84.25 | 2026-01-15 20:59 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |
| 2-6015-132 | Cholla Window Systems | 48220 | E3 | 36 | 84.25 | 2026-01-15 21:06 | Swing | B-25117 | C-5127 | R-2202 | Shipped | Cholla Window Systems, Tucson, AZ. Notified 02/04, hold not confirmed | 60423 | 2026-01-22 |   |

… (232 more rows and more columns in the original file)

**Sheet: Yard scrap &amp; release**

| NCR-26-014: yard scrap and release list, seven tagged racks |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SCRAP = sealed on Line 2 in the suspect window. Pull and scrap by 02/20/2026. RELEASE = sealed after the repair on 01/20/2026 (first 13:51). Good to use. |   |   |   |   |   |   |   |   |   |   |   |
| Two racks have units to release. R-2230: all 13. R-2224: pull 2-6020-021 and 2-6020-022 for scrap, release the other 13. The other five racks are all scrap. |   |   |   |   |   |   |   |   |   |   |   |
| Rack | Yard location | Hold tag | Units | SCRAP | RELEASE | What to do |   |   |   |   |   |
| R-2218 | D-01 | HT-0219 | 18 | 18 | 0 | Scrap whole rack |   |   |   |   |   |
| R-2219 | D-02 | HT-0220 | 12 | 12 | 0 | Scrap whole rack |   |   |   |   |   |
| R-2220 | D-03 | HT-0221 | 15 | 15 | 0 | Scrap whole rack |   |   |   |   |   |
| R-2221 | D-04 | HT-0222 | 15 | 15 | 0 | Scrap whole rack |   |   |   |   |   |
| R-2223 | D-05 | HT-0223 | 15 | 15 | 0 | Scrap whole rack |   |   |   |   |   |
| R-2224 | D-06 | HT-0224 | 15 | 2 | 13 | Split: scrap 2, release 13 |   |   |   |   |   |
| R-2230 | D-07 | HT-0225 | 13 | 0 | 13 | Release whole rack |   |   |   |   |   |
| Total |   |   | 103 | 77 | 26 |   |   |   |   |   |   |
| Rack | Yard location | Hold tag | Serial | Action | SO | Customer | Mark | W (in) | H (in) | Sealed | Done: initials, date |
| R-2218 | D-01 | HT-0219 | 2-6016-140 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-16 21:51 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-141 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-16 21:57 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-142 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-16 22:01 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-143 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-16 22:07 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-144 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-16 22:12 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-145 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-16 22:19 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-146 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-16 22:25 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-147 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-16 22:32 |   |
| R-2218 | D-01 | HT-0219 | 2-6016-148 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-16 22:38 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-001 | SCRAP | 48231 | Manzano Storefront &amp; Glass | A4 | 34.75 | 48.5 | 2026-01-17 06:22 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-002 | SCRAP | 48231 | Manzano Storefront &amp; Glass | A4 | 34.75 | 48.5 | 2026-01-17 06:29 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-003 | SCRAP | 48231 | Manzano Storefront &amp; Glass | A4 | 34.75 | 48.5 | 2026-01-17 06:34 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-004 | SCRAP | 48231 | Manzano Storefront &amp; Glass | A4 | 34.75 | 48.5 | 2026-01-17 06:41 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-005 | SCRAP | 48231 | Manzano Storefront &amp; Glass | A4 | 34.75 | 48.5 | 2026-01-17 06:48 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-006 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-17 06:53 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-007 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-17 06:59 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-008 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-17 07:06 |   |
| R-2218 | D-01 | HT-0219 | 2-6017-009 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-17 07:12 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-010 | SCRAP | 48231 | Manzano Storefront &amp; Glass | B4 | 40 | 54 | 2026-01-17 07:17 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-011 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-17 07:22 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-012 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-17 07:28 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-013 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-17 07:33 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-014 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-17 07:40 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-015 | SCRAP | 48231 | Manzano Storefront &amp; Glass | C3 | 24 | 54 | 2026-01-17 07:46 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-016 | SCRAP | 48231 | Manzano Storefront &amp; Glass | D4 | 28.5 | 71.75 | 2026-01-17 07:52 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-017 | SCRAP | 48231 | Manzano Storefront &amp; Glass | D4 | 28.5 | 71.75 | 2026-01-17 07:57 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-018 | SCRAP | 48231 | Manzano Storefront &amp; Glass | D4 | 28.5 | 71.75 | 2026-01-17 08:05 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-019 | SCRAP | 48231 | Manzano Storefront &amp; Glass | D4 | 28.5 | 71.75 | 2026-01-17 08:12 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-020 | SCRAP | 48231 | Manzano Storefront &amp; Glass | D4 | 28.5 | 71.75 | 2026-01-17 08:18 |   |
| R-2219 | D-02 | HT-0220 | 2-6017-021 | SCRAP | 48231 | Manzano Storefront &amp; Glass | A4 | 34.75 | 48.5 | 2026-01-17 08:26 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-022 | SCRAP | 48234 | Four Corners Architectural Glass | E4 | 58.25 | 66.5 | 2026-01-17 08:32 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-023 | SCRAP | 48234 | Four Corners Architectural Glass | E4 | 58.25 | 66.5 | 2026-01-17 08:39 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-024 | SCRAP | 48234 | Four Corners Architectural Glass | E4 | 58.25 | 66.5 | 2026-01-17 08:44 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-025 | SCRAP | 48234 | Four Corners Architectural Glass | E4 | 58.25 | 66.5 | 2026-01-17 08:51 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-027 | SCRAP | 48234 | Four Corners Architectural Glass | F2 | 47.75 | 96 | 2026-01-17 09:02 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-028 | SCRAP | 48234 | Four Corners Architectural Glass | F2 | 47.75 | 96 | 2026-01-17 09:08 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-029 | SCRAP | 48234 | Four Corners Architectural Glass | F2 | 47.75 | 96 | 2026-01-17 09:14 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-030 | SCRAP | 48234 | Four Corners Architectural Glass | F2 | 47.75 | 96 | 2026-01-17 09:21 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-031 | SCRAP | 48234 | Four Corners Architectural Glass | G1 | 60 | 90 | 2026-01-17 09:27 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-032 | SCRAP | 48234 | Four Corners Architectural Glass | G1 | 60 | 90 | 2026-01-17 09:34 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-033 | SCRAP | 48234 | Four Corners Architectural Glass | G1 | 60 | 90 | 2026-01-17 09:39 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-034 | SCRAP | 48234 | Four Corners Architectural Glass | G1 | 60 | 90 | 2026-01-17 09:44 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-035 | SCRAP | 48234 | Four Corners Architectural Glass | G1 | 60 | 90 | 2026-01-17 09:47 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-036 | SCRAP | 48234 | Four Corners Architectural Glass | A4 | 36 | 60 | 2026-01-17 09:52 |   |
| R-2220 | D-03 | HT-0221 | 2-6017-037 | SCRAP | 48234 | Four Corners Architectural Glass | A4 | 36 | 60 | 2026-01-17 09:58 |   |
| R-2221 | D-04 | HT-0222 | 2-6017-038 | SCRAP | 48234 | Four Corners Architectural Glass | A4 | 36 | 60 | 2026-01-17 10:03 |   |
| R-2221 | D-04 | HT-0222 | 2-6017-039 | SCRAP | 48234 | Four Corners Architectural Glass | A4 | 36 | 60 | 2026-01-17 10:08 |   |

… (56 more rows in the original file)
