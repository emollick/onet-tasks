# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Building\_4\_Risk\_Analysis\_Report.docx

[Open the file](output/Building_4_Risk_Analysis_Report.docx) · Word document, 515 KB

For Larkmoor Hospital Products. Anna Burns, Corporate Security, Manzano Sterile Manufacturing. October 2026. Draft for review: release outside the company needs the approval of the Director, Corporate Security.

**All four scenarios are outside Manzano's tolerance limits. Start with employee diversion (S2).** It is furthest over its limit, and the controls in place caught none of the warning signs in last quarter's records. Much of what it needs is checking of records we already keep, so work can begin before November 4. Vault burglary (S1) is second and should lead the design session.

Table 1. The four scenarios in priority order

| **Scenario**                                | **How often tried**                 | **Stopped today**       | **Against the limit** | **To come within the limit**                                                             |
|---------------------------------------------|-------------------------------------|-------------------------|-----------------------|------------------------------------------------------------------------------------------|
| **1. S2 Repeated diversion by an employee** | About once a year, on site evidence | None seen to be stopped | **50 times**          | Stop 98% of cases                                                                        |
| **2. S1 Vault burglary**                    | Once in 83 years                    | 7% at a weekend         | **11 times**          | Police response alone cannot do it. Also needs fewer attempts or a smaller possible loss |
| **3. S3 Loaded trailer theft**              | Once in 14 years                    | Under 0.1%              | **3.6 times**         | Stop 72%, or cut trailer standing time by 72%                                            |
| **4. S4 Tampering that reaches patients**   | Once in 3,000 years; none on record | 53% at a weekend        | **1.6 times**         | Confirm 70% of entries before release. Repairing the alarm on door D-21 should do it     |

"Against the limit" divides the successful events we expect each year by the number the company tolerates. One is at the limit.

##### How this compares with the 2024 review

The 2024 review rated the vault, diversion and the truck yard Low and the cold room Medium. It put the chance of interrupting a vault burglary at 0.95. We put the same measure at 0.07. **Most of that fall was already there in 2024:**

- The review timed contract officers, who do not stop intruders. Police do, and they take 679 seconds at a weekend, not 205.

- It read the vault door's rating of 10 man-minutes as 10 minutes. Three people use that up in 200 seconds.

- It took the vault to be concrete all round. The 2019 extension has a hollow block back wall with no sensor on it.

One thing is new. The alarm on door D-12, next to that wall, has been switched off every weekend since August 7.

##### How sure we are

All four being over the limit is well supported for S1, S2 and S3, and less so for S4. First place for S2 rests on an unexplained pattern in last quarter's vault counts, which is still to be investigated. If it proves innocent, S2 falls to about 3 times its limit and vault burglary becomes first.

#### 1. What was measured and how

The analysis covers the four scenarios in the Threat Statement of September 14, 2026 and follows Manzano's standard SEC-STD-04, revision 3. Each scenario has three numbers:

- **Attack frequency (F):** attacks expected in a year, whether or not they succeed. For S1, S3 and S4 it comes from five years of reports to the Pharma Loss Data Exchange (PLDX), divided by a matching measure of exposure. For S2 the site's own records are the better guide.

- **Effectiveness (PE):** the chance an attack is stopped. For S1 and S3 it is the chance that police arrive before the loss is complete (PI) times the standard's 0.90 chance that they then defeat the crew (PN). We used EASI, a path method that sets the adversary's remaining working time against the response time.

- **Ratio to limit:** F × (1 − PE), divided by the yearly limit for the loss class. The classes were set by the Enterprise Risk Committee on June 18, 2026.

Path analysis does not fit S2, where the person is allowed in, or S4, where the harm comes weeks after the entry. Sections 2 and 5 state the measure used instead. We took weekends as the base case because the crews favor them: 11 of 18 vault attacks and 30 of 35 yard thefts in the exchange data happened at a weekend.

Table 2. Results

|                          | **F per year** | **PE**         | **Successes per year** | **Class and limit** | **Ratio** | **Expected loss per year** |
|--------------------------|----------------|----------------|------------------------|---------------------|-----------|----------------------------|
| **S2**                   | 1.0            | 0              | 1.0                    | C, 0.02             | 50        | \$1,600,000                |
| **S1**                   | 0.0120         | 0.065          | 0.0112                 | B, 0.001            | 11.2      | \$132,000                  |
| **S3**                   | 0.071          | 0.0001         | 0.071                  | C, 0.02             | 3.6       | \$171,000                  |
| **S4, reaches patients** | 0.00033        | 0.53           | 0.00016                | A, 0.0001           | 1.6       | Not estimated              |
| **S4, lots destroyed**   | 0.00033        | Not applicable | 0.00018                | B, 0.001            | 0.2       | \$2,000                    |

Figure 1. Where each scenario stands. Dots are our estimates; bars show the range the frequency data allow

(picture: Dot plot on a log scale. S2 at 50 times its limit, S1 at 11, S3 at 3.6, S4 at 1.6. Ranges: S2 3.2 to 50, S1 6.6 to 18, S3 2.5 to 4.9, S4 near zero to 9.4.)

#### 2. S2: Repeated diversion by an employee

**50 times the limit. Tried about once a year, with nothing in the records to show it would be stopped.**

**How often.** Across manufacturers and distributors, PLDX members found 96 cases in 1,500 facility-years, or one in 16 years for each site. Building 4's own records point higher. In 11 of the 13 weekly vault counts last quarter, a small number of units of one product was written off as breakage with no witness and no destruction record. The procedure requires both, and the quarter's other four breakage write-offs have both. The 11 total 82 units.

This is a finding about records. **It does not establish that anything was stolen or by whom,** and the Director, Corporate Security has the details. Until it is explained we count it as one series a year.

**How likely we are to stop it.** We measured whether the existing controls caught the pattern. They did not:

- **The count.** Differences are investigated from 10 units a line. The largest of these write-offs was 9. Nobody adds small write-offs together from week to week.

- **The two-person rule.** 38 of 888 vault entries were on one badge alone. The reader records this, and under the Post Orders the Security Operations Center (SOC) does not monitor it.

- **The write-off.** The system accepted the adjustment without the two records the procedure requires.

**To come within the limit,** 98% of series would have to be stopped before they become a reportable loss. At the industry rate the figure would be 69%. Any reportable loss of a controlled substance is class C, so the control has to act on the first or second write-off. A quarterly review would be too late.

#### 3. S1: Burglary of the vault

**11 times the limit. Tried once in 83 years, with a 7% chance of being stopped at a weekend.**

**How often.** PLDX holds 18 separate attacks on controlled-substance vaults in 1,500 facility-years, a rate of 0.012 a year. Manufacturers and distributors are hit at almost the same rate. We left out second reports of the same event, retail pharmacies, and burglars who came for copper or office equipment.

Figure 2. The routes analyzed, on drawing B4-SEC-101 (rev E)

(picture: Building plan. S1 crosses the north fence, door D-12 and the mechanical room to the vault extension block wall. S3 enters by gate G-2 to the trailer row. S4 crosses the west fence, door D-21 and the dock to the cold room.)

**The weak route.** The crew crosses the north fence, forces door D-12 into the mechanical room, and breaks through the back wall of vault extension 4-118A. The wall is hollow block left from the old parts store and takes about 150 seconds. Neither the wall nor the room in front of it has a sensor, because the vault's seismic sensors cover only the 2011 concrete. The whole job takes about 595 seconds.

**What the chance of stopping them depends on:**

- **Who looks at the fence alarm.** The fence sensors work: they passed 37 of 40 tests. But at weekends only 18% of alarms on the north fence are viewed. The rest are acknowledged in bulk. Weekend staffing is one officer, who also patrols, admits visitors and carries the alarm handset.

- **Door D-12.** Its contact has been bypassed from Friday 18:00 to Monday 06:00 since August 7 because of nuisance alarms. The door schedule still shows it in service, and all 15 tests of it were on weekday daytimes, so testing did not reveal it.

- **The vault's own motion sensor.** It is reliable, and every alarm is viewed. But it first trips once the wall is open, with only 390 seconds of work left.

- **Police response.** At a weekend it averages 679 seconds from alarm to building: 149 to view and record the alarm, 35 to reach dispatch, 410 for police to reach Gate 1 and 85 to be led to Building 4. On weeknights, with two operators, the first step takes 44 seconds.

Figure 3. The crew leaves before police arrive, whichever alarm is seen

(picture: Timeline. The S1 crew is gone at 595 seconds; police arrive at 679 seconds if the fence alarm is viewed or 884 if the vault alarm is first. The S3 crew is gone at 215 seconds; police arrive at 694.)

**Other cases.** On a weeknight the chance of stopping this crew is 36%, and the ratio is 7.7. The other weekend routes we tested, through D-07, the dock and the precast wall, give 16% to 30%. Re-arming D-12 alone raises the weekend figure from 7% to only 13%, since the alarm leaves 545 seconds against a 679-second response. It should still be done now.

**To come within the limit,** the crew would have to be defeated 92% of the time. The standard's value for police defeating a crew they have reached is 90%. So even if police arrived in time on every occasion, S1 would stay at 1.2 times its limit. Section 7 sets out what else has to move.

#### 4. S3: Theft of a loaded trailer

**3.6 times the limit. Tried once in 14 years, with almost no chance of being stopped.**

**How often.** PLDX holds 35 separate thefts or attempts from member yards in 6.2 million hours of loaded trailers standing uncoupled. Building 4's yard ran at 12,600 trailer-hours a year in Q3, giving 0.071 a year. We left out truck stops, drop lots and carrier terminals.

**How likely we are to stop it.** The gate alarm works and is viewed, so detection is not the problem. After it sounds the crew needs about 200 seconds to couple a trailer and leave. Police need 679. A contract officer can reach the yard in about 205 seconds but is told not to approach, block or pursue. At weekends the only officer is also the one at the console.

**What it depends on most is how long trailers stand.** Of 130 loads in Q3, 39 stood over a weekend or holiday, and they made up 83% of all trailer-hours.

**To come within the limit,** either 72% of attempts must be stopped, or standing time must fall to about 3,500 trailer-hours a year. If no trailer had stood more than 24 hours, the ratio would be about 0.6 with the protection unchanged. That would be an operating decision for our two companies, and it is worth discussing on November 4 before anyone designs a stronger yard.

#### 5. S4: Tampering with the oncology biologic

**1.6 times the limit for harm to patients, on thin evidence. Tried perhaps once in 3,000 years.**

**How often.** No intruder tampering at a manufacturer or distributor has been reported in 1,500 facility-years. The three tampering cases in PLDX were pharmacy employees. None recorded is not the same as no risk, so we used the usual statistical allowance of half an event. The data would also fit a rate six times higher.

**How likely we are to stop it.** Police would not arrive before the intruder finished. But the biologic is held at least 14 days after it enters the cold room, and a confirmed entry puts every lot in the room on hold. What protects patients is therefore knowing that somebody was inside. We measured the chance of that, and it is 53% at a weekend. It depends on:

- **Door D-21,** whose alarm contact has been out of service since July 2025 (work order 25-1187).

- **The dock motion sensor.** It detects well, but half its alarms are acknowledged in bulk because the curtains set it off.

- **Cold-room door D-31.** Its switch reports only to building automation, for temperature. Nobody in security sees it.

- **Gate G-2,** which the fence sensors do not cover. If the intruder climbs it unseen, the figure falls to 43% and the ratio rises to 1.9.

**To come within the limit,** 70% of entries would have to be confirmed before release. Because the frequency is so uncertain, we suggest designing for 95%. The time allowed is days, not minutes, so records reviewed the next working day would count.

**Repairing the D-21 alarm should be enough on its own.** If it then worked and was watched as well as the one on D-07, the chance of confirming an entry by this route would rise to 98% and the ratio would fall below 0.1. It would stay within the limit even at the top of the frequency range. The aim of 95% should then be held for every other way in as well.

**The other S4 loss,** destroying held lots (\$10.4 million, class B), is within its limit at 0.2 and would stay there if every entry were detected. There is a catch. The hold follows any confirmed entry to Building 4, including a vault burglary. If QA had to destroy the lots each time, burglary alone would put this loss at about 11.5 times the class B limit. Being able to show that nobody entered the cold room would matter a great deal.

#### 6. Order, and where to start

We keep the order the standard gives: S2, S1, S3, S4. **Start with S2,** for three reasons:

- It is furthest over its limit. It stays first as long as a series starts more often than once in four and a half years.

- If the pattern is a real diversion, it may still be going on. The other three scenarios are possibilities.

- The gap is in checking, not in hardware. It need not wait for the design consultant or compete with S1 for design effort.

In the November session itself, take S1 first. It has the larger gap, it is the harder design problem, and better alarm handling at weekends would also help S4. S3 may be largely settled by the decision on standing time.

##### Faults to put right now

These restore what should already be working. They are not new countermeasures. The D-21 repair should bring S4 within its limit. The others help but do not bring S1 or S2 inside on their own.

| **Fault**                                                               | **Who**                     | **Effect of the fault**                                                                    |
|-------------------------------------------------------------------------|-----------------------------|--------------------------------------------------------------------------------------------|
| D-12 contact bypassed every weekend since August 7                      | Facilities and SOC          | Vault burglary: the first dependable alarm comes after the wall is open                    |
| D-21 contact out of service since July 2025                             | Facilities                  | Tampering: the dock door can be opened with no alarm                                       |
| Dock and fence alarms acknowledged in bulk while the building is closed | SOC                         | Burglary and tampering: four in five fence alarms and half of dock alarms are never viewed |
| Single-badge vault entries and write-offs without records go unreviewed | Corporate Security, for now | Diversion: nothing flags it                                                                |

#### 7. What the designers should aim for

These are performance levels. How to reach them is for the November session.

Table 3. Performance needed

| **Scenario** | **Measure**                             | **Today**           | **Needed**                           | **What that means in practice**                                                                                                                |
|--------------|-----------------------------------------|---------------------|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **S2**       | Series stopped before a reportable loss | 0                   | 0.98                                 | Every single-badge entry and every unsupported write-off is resolved the same day. Small differences are added up by product and over time     |
| **S1**       | Interruption, PI                        | 0.07                | 0.90 or better                       | About 1,200 s of work left after an alarm that is certain to be viewed. Today it is 390 s. At weeknight alarm-handling speed, 1,000 s would do |
| **S1**       | And one of these                        | F 0.012; class B    | F 0.0053 or lower, or a class C loss | Attempts cut by 56%, or one crew unable to remove more than 100,000 units or \$10 million                                                      |
| **S3**       | Effectiveness, PE                       | 0.0001              | 0.72                                 | PI of 0.80. About 1,150 s of work left after the gate alarm. Today it is 200 s                                                                 |
| **S3**       | Or standing time                        | 12,600 hours a year | 3,500 hours a year                   | Few or no loaded trailers left over weekends                                                                                                   |
| **S4**       | Entries confirmed before release        | 0.53                | 0.70; aim for 0.95                   | Each entry to the dock or cold room is viewed, or found in a next-day check. With D-21 repaired, about 0.98 by the dock route                  |

Figure 4. How much work must be left after the alarm for police to arrive in time

(picture: Curve of chance police arrive in time against seconds of adversary work left after a viewed alarm. About 1,180 seconds needed at weekend response; S1 has 390 and S3 has 200 today.)

**Why S1 needs two things at once.** At a PI of 0.90, effectiveness is 0.81 and S1 is still at 2.3 times its limit. Delay and detection have to be joined by deterrence that cuts attempts, or by a limit on what one crew can reach. The second could count for most. If a crew could not take more than 100,000 units or \$10 million, the loss would fall in class C, and S1 would be within the limit at about 0.6 even with today's protection. The vault now holds about 212,000 units. Only the Enterprise Risk Committee can change the class.

#### 8. Comparison with the 2024 review

Table 4. The two sets of findings

|                  | **2024**     | **2026**                    | **What accounts for the difference**                                                                                                                                       |
|------------------|--------------|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **S1 vault**     | Low. PI 0.95 | 11 times the limit. PI 0.07 | See Figure 5. The 2024 figure also stopped at interruption and did not estimate how often attacks occur                                                                    |
| **S2 diversion** | Low          | 50 times the limit          | The two-person rule and the counts were taken as working. The review says they were "not tested"                                                                           |
| **S3 trailer**   | Low          | 3.6 times the limit         | Credit was given for officers arriving in under four minutes. They do, but they do not stop a theft, and the crew has gone in about the same time                          |
| **S4 tampering** | Medium       | 1.6 times the limit         | Dock detection was credited. Since then D-21 has failed, and records now show half of dock motion alarms go unviewed. It ranks lowest now because such attacks are so rare |

Figure 5. From 0.95 to 0.07: the vault result changed one step at a time

(picture: Waterfall from 0.95. Police not guards minus 0.05; door 200 seconds not 600 minus 0.46; alarms as handled minus 0.10; weak wall route minus 0.20; D-12 bypass minus 0.07; neutralization minus 0.01; today PE 0.07.)

Using the 2024 review's inputs, our method gives the same 0.95, so method is not the cause. Of the 0.88 fall in PI, 0.71 comes from facts that were true in 2024 and were missed, 0.10 from alarm records the review did not request, and 0.07 from the D-12 bypass. The size of each step depends on the order in which they are taken. The total does not.

The sensors themselves have not slipped. This year's test results are close to the 2023 ones. Two things also changed in the rules: yearly limits and loss classes date from 2026, so 2024 had nothing to measure against.

#### 9. How sure we are, and what could change the answer

Table 5. The inputs that matter most

|        | **Most sensitive input**                       | **Range tried**             | **Ratio**  | **Confidence**                                                                                                                      |
|--------|------------------------------------------------|-----------------------------|------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **S2** | Whether last quarter's pattern is a diversion  | Industry rate to one a year | 3.2 to 50  | High that it is over the limit. Moderate that it is first                                                                           |
| **S1** | Attack frequency (18 events)                   | 0.007 to 0.019 a year       | 6.6 to 18  | High. Faster or slower response (20%) and delays (30%) move the ratio only between 9.5 and 11.9, because so little is stopped today |
| **S3** | Attack frequency (35 events) and standing time | 0.050 to 0.099 a year       | 2.5 to 4.9 | High. Assumes Q3 is a typical quarter                                                                                               |
| **S4** | Attack frequency (no events)                   | Near zero to 0.002 a year   | 0 to 9.4   | Low. Could be within the limit, or rank above S3                                                                                    |

**Limits of the data.** PLDX counts only what members discover and report, so true rates may be higher. New Mexico and its neighbors appear often in the vault cases, but the exchange gives no exposure by state, so we made no local adjustment. The wall and vault door times have not been tested here: the wall figure is from a panel trial, and the door figure is a 2011 label divided by three people. Police times are for the campus as a whole.

##### Questions to settle before November 4

| **Question**                                                                          | **Who decides**                | **Why it matters**                                                                                                                           |
|---------------------------------------------------------------------------------------|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| What explains the 11 write-offs?                                                      | Director, Corporate Security   | Sets the order of S2 and S1                                                                                                                  |
| How much could three people carry out of the vault? Is class B right for that amount? | Enterprise Risk Committee      | Class B assumes the whole holding. The largest of the seven vault losses in PLDX was \$4.1 million. At class C, S1 would be within its limit |
| Must lots be destroyed after a confirmed entry that did not reach the cold room?      | Quality Assurance              | Could add \$10.4 million to any burglary                                                                                                     |
| Can loads be timed so that trailers do not stand over weekends?                       | Larkmoor and Manzano logistics | Could settle S3 without new protection                                                                                                       |

#### Appendix. Main inputs and sources

The workbook lists every input with its source and reasoning. File numbers are those in the project folder.

| **Input**                                               | **Value**                                       | **Source**                                                                            |
|---------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------------------------------------|
| Communication PC; neutralization PN                     | 0.95; 0.90                                      | Standard, 3.4 (01)                                                                    |
| Attacks: vault; yard; diversion; intruder tampering     | 18; 35; 96; 0                                   | PLDX 2021 to 2025, less 5 second reports (10)                                         |
| Exposure                                                | 1,500 facility-years; 6.2 million trailer-hours | PLDX Exposure sheet (10)                                                              |
| Trailer standing time                                   | 3,176 hours in 92 days                          | Yard log (11)                                                                         |
| Sensor test results: FZ-1; FZ-4; PM-1; VM-2; GC-2       | 13/14; 8/9; 22/25; 19/20; 14/15                 | Q3 2026 tests (04)                                                                    |
| Alarms viewed at weekends: FZ-1; FZ-4; PM-1; VM-2; GC-2 | 18%; 20%; 49%; 100%; 96%                        | SOC alarm export (05)                                                                 |
| Response, weekend; weeknight                            | 679 s (SD 124); 574 s (SD 108)                  | Tests, alarm export, notification tests, police records, joint exercises (04, 05, 06) |
| Fence; D-12; block wall; load; leave                    | 10; 30; 150; 300; 90 s                          | Delay library (04). SD 30% of each mean                                               |
| Vault door D-18                                         | 600 man-seconds ÷ 3 people = 200 s              | Maker's label and 2011 letter (04)                                                    |
| Gate G-2; drive in; couple; drive out                   | 15; 20; 150; 30 s                               | Delay library (04)                                                                    |
| Loss: S1; S2; S3; S4 lots                               | \$11.8M; \$1.6M; \$2.4M; \$10.4M                | Asset register (11)                                                                   |

**Assumptions we made.** July 3 and September 7 count as holidays, since no loads left and nobody entered the vault. An alarm counts as detected only if the sensor works and somebody views the video. The weekend response time uses all verified police calls; weekend calls alone run about 20 seconds longer. Moves with no dimension on the drawing (the mechanical room, the corridor, the dock) are 5 to 17 seconds and do not affect the results. Where the door schedule and the alarm record disagree about D-12, we used the alarm record. The D-12 bypass is taken as still in place after September 30, when our records end.

## Building\_4\_Risk\_Analysis\_Workbook.xlsx

[Open the file](output/Building_4_Risk_Analysis_Workbook.xlsx) · Excel workbook, 304 KB

**Sheet: Read me**

| Building 4 security risk analysis: calculation workbook |   |
|---|---|
| Supports the written report. SEC-STD-04 revision 3. Draft for review by the Director, Corporate Security. |   |
| What this is | The numbers behind the Building 4 security risk analysis: attack frequency, effectiveness, ratio to limit, targets, and the comparison with the 2024 review. |
| To change an input | Go to Inputs and type in the yellow "Your change" column. Summary, Paths, Targets and the comparison all follow. Clear the cell to return to the source value. |
| Colors | Blue text is a typed number from a source file. Black is a formula. Yellow is for your changes. Green marks results. |
| Summary | Results, order, and the range on each ratio. |
| Inputs | Every input with its source and the reasoning. |
| Paths today | Step-by-step path analysis for S1, S3 and the S4 physical check, including the other S1 routes tested. |
| S2 diversion, S4 tampering | Measures used where path analysis does not fit, as the standard allows (3.3). |
| Targets | What protection would have to achieve. |
| 2024 comparison | The 2024 vault figure rebuilt, then changed one step at a time. |
| Sensitivity | Cases run to see what moves the answer. |
| Data\_ sheets | Source records. Frequencies, sensor rates, response times and trailer hours are calculated from them. |
| Method | EASI (Estimate of Adversary Sequence Interruption). PI adds, over each sensor, the chance it is the first to raise an assessed alarm, times PC, times the chance that police arrive before the loss is complete. Times are treated as normally distributed. |
| "Looked at" | A sensor alarm that nobody views leads to no call. Detection here is therefore the sensor test rate times the share of that point's alarms where video was viewed. |
| Held back | Line-level cycle counts and the vault access log are not reproduced. Their totals are on Inputs. The Director, Corporate Security holds the detail. |
| Release | Security Sensitive. Release outside the company needs the approval of the Director, Corporate Security (SEC-STD-04, section 6). |

**Sheet: Summary**

| Results by scenario |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything on this sheet is calculated. Change inputs on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | Loss event | Attacks per year, F | Chance stopped today, PE | Successes per year | Class | Limit per year | Required PE | Could PE alone do it? | Ratio to limit | Expected loss (\$/year) | Measure of PE |
| S1 | Vault burglary, weekend | 0.012 | 0.0651 | 0.0112 | B | 0.001 | 0.9167 | No, police cap is 0.90 | 11.2185 | 132378 | Path analysis, police interrupt and neutralize |
| S2 | Repeated diversion by an employee | 1 | 0 | 1 | C | 0.02 | 0.98 | Yes | 50 | 1600000 | Observed control performance |
| S3 | Loaded trailer stolen, weekend | 0.0711 | 0.0001 | 0.0711 | C | 0.02 | 0.7189 | Yes | 3.5567 | 170721 | Path analysis, police interrupt and neutralize |
| S4 | Tampered product reaches patients | 0.0003 | 0.5293 | 0.0002 | A | 0.0001 | 0.7 | Yes | 1.5689 | Not estimated | Chance the entry is confirmed before release |
| S4 | Lots held and destroyed after a confirmed entry | 0.0003 | n/a | 0.0002 | B | 0.001 | None | Within limit | 0.1764 | 1834.97 | Side effect of detecting S4 |
| Order by ratio (standard, section 5) |   |   |   |   |   |   |   |   |   |   |   |
| Place | Scenario | Ratio |   |   |   |   |   |   |   |   |   |
| 1 | S2  Repeated diversion by an employee | 50 |   |   |   |   |   |   |   |   |   |
| 2 | S1  Vault burglary, weekend | 11.2185 |   |   |   |   |   |   |   |   |   |
| 3 | S3  Loaded trailer stolen, weekend | 3.5567 |   |   |   |   |   |   |   |   |   |
| 4 | S4  Tampered product reaches patients | 1.5689 |   |   |   |   |   |   |   |   |   |
| How sure are the frequencies? 95% range on each ratio from the event counts alone, PE held at today's value |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | Basis | Low F | High F | Low ratio | High ratio |   |   |   |   |   |   |
| S1 | 18 attacks in 1,500 facility-years | 0.0071 | 0.019 | 6.6488 | 17.73 |   |   |   |   |   |   |
| S2 | Low: industry rate. High: value used | 0.064 | 1 | 3.2 | 50 |   |   |   |   |   |   |
| S3 | 35 attacks in 6.2 million trailer-hours | 0.0496 | 0.0989 | 2.4774 | 4.9465 |   |   |   |   |   |   |
| S4 | Low: near zero. High: 95% upper bound on a zero count | 0 | 0.002 | 0 | 9.4002 |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| To test a change, type a number in the yellow column. Clear it to go back. Every other sheet uses the "Value used" column. |   |   |   |   |   |   |   |
| Ref | Input | From source | Your change | Value used | Unit | Source | Reasoning |
| Values fixed by the standard |   |   |   |   |   |   |   |
| PC | Probability of communication, each alarm | 0.95 |   | 0.95 | prob. | 01 SEC-STD-04, section 3.4 | Adopted value |
| PN | Probability of neutralization, police | 0.9 |   | 0.9 | prob. | 01 SEC-STD-04, section 3.4 | Adopted value. None is adopted for contract officers, who do not engage (07 Post Orders, section 2) |
| LA | Limit, class A | 0.0001 |   | 0.0001 | per year | 01 SEC-STD-04, section 4 |   |
| LB | Limit, class B | 0.001 |   | 0.001 | per year | 01 SEC-STD-04, section 4 |   |
| LC | Limit, class C | 0.02 |   | 0.02 | per year | 01 SEC-STD-04, section 4 |   |
| CV | Spread of delay times, standard deviation as a share of the mean | 0.3 |   | 0.3 | ratio | 04 Delay Library note | Response times use their own measured spread |
| SW | Treat each alarm's communication as an independent chance? 0 = no (textbook EASI), 1 = yes | 0 |   | 0 | switch | Analyst choice | Setting 1 raises S1 effectiveness slightly. No ranking changes |
| Attack frequency |   |   |   |   |   |   |   |
| FY | Facility-years, manufacturers and distributors with a CII vault | 1500 |   | 1500 | fac.-years | 10 Exposure sheet: 690 + 810 | Both types pooled for S1: 8 events in 690 and 10 in 810 give nearly the same rate |
| N1 | S1: distinct attacks on a CII vault or cage | 18 |   | 18 | events | 10 Incidents, via Data\_PLDX | 20 reports less 2 second reports. Attempts count, since F is attacks whether or not they succeed. Office, copper and general-stock burglaries and retail pharmacies are left out |
| N2 | S2: distinct employee diversions, manufacturers and distributors | 96 |   | 96 | events | 10 Incidents, via Data\_PLDX | Used for the industry rate. Likely an undercount, since only discovered cases are filed |
| F2 | S2: diversion series expected per year at Building 4 | 1 |   | 1 | per year | 09 Cycle counts, 08 Vault access log. Analyst judgment | One unexplained series ran through Q3 2026, so the site record is the better guide (standard, 3.2). If the series proves innocent, enter 0.064 (the industry rate, row N2 / row FY) |
| N3 | S3: distinct thefts or attempts, uncoupled trailer in a member yard | 35 |   | 35 | events | 10 Incidents, via Data\_PLDX | 38 reports less 3 second reports. Truck stops, drop lots and carrier terminals are left out (outside the Threat Statement) |
| TH | S3: uncoupled loaded trailer-hours, member yards, 2021 to 2025 | 6200000 |   | 6200000 | trailer-hours | 10 Exposure sheet | Standing time is the exposure that matches how the theft happens |
| HQ | S3: B4 trailer-hours standing, Q3 2026 | 3176.45 |   | 3176.45 | trailer-hours | 11 Trailer Log, via Data\_Trailers | All standing time, to match the exchange measure |
| DY | Days in the Q3 trailer log | 92 |   | 92 | days | 11 Trailer Log | Scaled to 365 days. Assumes Q3 is typical |
| N4 | S4: tampering by an intruder, manufacturers and distributors | 0 |   | 0 | events | 10 Incidents; 02 Threat Statement | The three tampering reports are employee substitution at pharmacies |
| ZP | S4: allowance for a zero count | 0.5 |   | 0.5 | events | Statistical convention (Jeffreys) | Zero events is not zero risk. Half an event is the usual central allowance; the upper 95% bound is 3.0 events |
| Chance a sensor works (2026 Q3 tests, passes over tests) |   |   |   |   |   |   |   |
| sFZ1 | FZ-1 senses the event | 0.9286 |   | 0.9286 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sFZ2 | FZ-2 senses the event | 0.8889 |   | 0.8889 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sFZ4 | FZ-4 senses the event | 0.8889 |   | 0.8889 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sDC07 | DC-07 senses the event | 0.96 |   | 0.96 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sDC12 | DC-12 senses the event | 1 |   | 1 | prob. | 04 Perf Tests, via Data\_Tests | All 15 tests fell in weekday production hours, when the point is armed |
| sPM1 | PM-1 senses the event | 0.88 |   | 0.88 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sPM2 | PM-2 senses the event | 0.92 |   | 0.92 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sSV1 | SV-1 senses the event | 0.9 |   | 0.9 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sVM2 | VM-2 senses the event | 0.95 |   | 0.95 | prob. | 04 Perf Tests, via Data\_Tests |   |
| sGC2 | GC-2 senses the event | 0.9333 |   | 0.9333 | prob. | 04 Perf Tests, via Data\_Tests |   |
| Chance somebody looks at the alarm (alarms with video viewed over all alarms at that point) |   |   |   |   |   |   |   |
| aFZ1 | FZ-1 alarm is looked at, weekend | 0.1843 |   | 0.1843 | prob. | 05 Alarm export, via Data\_Alarms | Bulk acknowledgment closes the rest unseen |
| aFZ1n | FZ-1 alarm is looked at, weeknight | 0.2009 |   | 0.2009 | prob. | 05 Alarm export, via Data\_Alarms | Bulk acknowledgment closes the rest unseen |
| aFZ2 | FZ-2 alarm is looked at, weekend | 0.1927 |   | 0.1927 | prob. | 05 Alarm export, via Data\_Alarms | Bulk acknowledgment closes the rest unseen |
| aFZ4 | FZ-4 alarm is looked at, weekend | 0.1969 |   | 0.1969 | prob. | 05 Alarm export, via Data\_Alarms | Bulk acknowledgment closes the rest unseen |
| aDC07 | DC-07 alarm is looked at, weekend | 1 |   | 1 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aDC12 | DC-12 alarm is looked at, weekend | 0.5 |   | 0.5 | prob. | 05 Alarm export, via Data\_Alarms | Before the bypass began on August 7 |
| aDC12n | DC-12 alarm is looked at, weeknight | 0.8947 |   | 0.8947 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aPM1 | PM-1 alarm is looked at, weekend | 0.488 |   | 0.488 | prob. | 05 Alarm export, via Data\_Alarms | Bulk acknowledgment closes the rest unseen |
| aPM2 | PM-2 alarm is looked at, weekend | 0.9706 |   | 0.9706 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aSV1 | SV-1 alarm is looked at, weekend | 1 |   | 1 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aVM2 | VM-2 alarm is looked at, weekend | 1 |   | 1 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aVM2n | VM-2 alarm is looked at, weeknight | 1 |   | 1 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aGC2 | GC-2 alarm is looked at, weekend | 0.9592 |   | 0.9592 | prob. | 05 Alarm export, via Data\_Alarms |   |
| aGC2n | GC-2 alarm is looked at, weeknight | 0.9474 |   | 0.9474 | prob. | 05 Alarm export, via Data\_Alarms |   |
| ARM12 | Is D-12 contact armed at weekends? 1 = yes, 0 = no | 0 |   | 0 | switch | 05 Alarm export: bypassed Friday 18:00 to Monday 06:00 every weekend since August 7 | The openings schedule (Rev 11) still lists it in service |
| ARM21 | Is D-21 contact in service? 1 = yes, 0 = no | 0 |   | 0 | switch | 04 Openings and Sensors; drawing rev E. WO 25-1187 open since 07/2025 |   |
| Response by police, seconds |   |   |   |   |   |   |   |
| RA | Weekend: alarm to recorded disposition, mean | 149.087 |   | 149.087 | s | 04 tests joined to 05 export | Alarms where a person was seen. One officer holds the console and the patrol |
| RAs | Weekend: alarm to recorded disposition, standard deviation | 62.8283 |   | 62.8283 | s | 04 tests joined to 05 export |   |
| RAn | Weeknight: alarm to recorded disposition, mean | 44.3023 |   | 44.3023 | s | 04 tests joined to 05 export | Two console operators |
| RAns | Weeknight: alarm to recorded disposition, standard deviation | 17.3089 |   | 17.3089 | s | 04 tests joined to 05 export |   |
| RN | Disposition to police dispatch answering, mean | 35.0833 |   | 35.0833 | s | 06 Notification Tests |   |
| RNs | Disposition to police dispatch answering, standard deviation | 8.1626 |   | 8.1626 | s | 06 Notification Tests |   |
| RP | Call received to first unit at Gate 1, video-verified, mean | 410 |   | 410 | s | 06 APD Calls | Unverified alarms take 41 minutes on average |
| RPs | Call received to first unit at Gate 1, video-verified, standard deviation | 104.938 |   | 104.938 | s | 06 APD Calls |   |
| RG | Gate 1 to B4 entry, with escort, mean | 85 |   | 85 | s | 06 Joint Exercises |   |

… (37 more rows in the original file)

**Sheet: Paths today**

| Timely-detection path analysis (EASI): how the building operates today |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Time left counts from the point of detection. B = sensed at the start of the step, E = at the end. Door and gate contacts alarm only when the leaf moves, so they sit at E. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S1 vault burglary, weekend, weakest route: D-12 and the block wall   &lt;&lt; used in the results |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut north fence from the service road | 10 | 3 | FZ-1 | 0.9286 | 0.1843 | 0.1711 | B | 595 | 10955.2 | 0.3016 | 1 | 0.049 |
| 2 | Cross 80 ft of open ground | 10 | 3 | none | 0 | 0 | 0 | - | 575 | 10937.2 | 0.2599 | 0.8289 | 0 |
| 3 | Force D-12 into mechanical room 4-117 | 30 | 9 | DC-12 | 0 | 0.5 | 0 | E | 545 | 10856.2 | 0.2032 | 0.8289 | 0 |
| 4 | Cross 4-117 (no sensor in the room) | 5 | 1.5 | none | 0 | 0 | 0 | - | 540 | 10854 | 0.1945 | 0.8289 | 0 |
| 5 | Break through block wall into 4-118A (wall has no sensor) | 150 | 45 | none | 0 | 0 | 0 | - | 390 | 8829 | 0.0312 | 0.8289 | 0 |
| 6 | Open cages and load | 300 | 90 | VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0312 | 0.8289 | 0.0233 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0.0414 | 0 |
|   | Time from fence or gate to loss complete (s) | 595 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.0724 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.0651 |   |   |   |   |   |   |   |   |   |   |   |
| S1, same route, weeknight |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D-12 contact is armed on weeknights and two operators are on the console. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 574.386 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 107.719 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut north fence from the service road | 10 | 3 | FZ-1 | 0.9286 | 0.2009 | 0.1865 | B | 595 | 10955.2 | 0.5546 | 1 | 0.0983 |
| 2 | Cross 80 ft of open ground | 10 | 3 | none | 0 | 0 | 0 | - | 575 | 10937.2 | 0.5016 | 0.8135 | 0 |
| 3 | Force D-12 into mechanical room 4-117 | 30 | 9 | DC-12 | 1 | 0.8947 | 0.8947 | E | 545 | 10856.2 | 0.4223 | 0.8135 | 0.292 |
| 4 | Cross 4-117 (no sensor in the room) | 5 | 1.5 | none | 0 | 0 | 0 | - | 540 | 10854 | 0.4093 | 0.0856 | 0 |
| 5 | Break through block wall into 4-118A (wall has no sensor) | 150 | 45 | none | 0 | 0 | 0 | - | 390 | 8829 | 0.0985 | 0.0856 | 0 |
| 6 | Open cages and load | 300 | 90 | VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0985 | 0.0856 | 0.0076 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0.0043 | 0 |
|   | Time from fence or gate to loss complete (s) | 595 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.3979 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.3581 |   |   |   |   |   |   |   |   |   |   |   |
| S1, weekend, route the 2024 review used: D-07, corridor, vault door D-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut east fence | 10 | 3 | FZ-2 | 0.8889 | 0.1927 | 0.1713 | B | 668.25 | 12619.4 | 0.4739 | 1 | 0.0771 |
| 2 | Cross 90 ft | 11.25 | 3.375 | none | 0 | 0 | 0 | - | 647 | 12599 | 0.4236 | 0.8287 | 0 |
| 3 | Force D-07 | 40 | 12 | DC-07 | 0.96 | 1 | 0.96 | E | 607 | 12455 | 0.3323 | 0.8287 | 0.2511 |
| 4 | Walk corridor C1 | 17 | 5.1 | PM-2 | 0.92 | 0.9706 | 0.8929 | B | 607 | 12455 | 0.3323 | 0.0331 | 0.0093 |
| 5 | Force vault door D-18 | 200 | 60 | SV-1 | 0.9 | 1 | 0.9 | B | 590 | 12429 | 0.296 | 0.0035 | 0.0009 |
| 6 | Open cages and load | 300 | 90 | VM-1/VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0312 | 0.0004 | 0 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0 |
|   | Time from fence or gate to loss complete (s) | 668.25 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.3385 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.3047 |   |   |   |   |   |   |   |   |   |   |   |
| S1, weekend, through the precast wall instead of D-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut north fence | 10 | 3 | FZ-1 | 0.9286 | 0.1843 | 0.1711 | B | 985 | 26750.2 | 0.9322 | 1 | 0.1516 |
| 2 | Cross 80 ft | 10 | 3 | none | 0 | 0 | 0 | - | 965 | 26732.2 | 0.9185 | 0.8289 | 0 |
| 3 | Open precast panel into 4-117 | 420 | 126 | none | 0 | 0 | 0 | - | 545 | 10856.2 | 0.2032 | 0.8289 | 0 |
| 4 | Cross 4-117 | 5 | 1.5 | none | 0 | 0 | 0 | - | 540 | 10854 | 0.1945 | 0.8289 | 0 |
| 5 | Break through block wall into 4-118A | 150 | 45 | none | 0 | 0 | 0 | - | 390 | 8829 | 0.0312 | 0.8289 | 0 |
| 6 | Open cages and load | 300 | 90 | VM-1/VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0312 | 0.8289 | 0.0233 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0.0414 | 0 |
|   | Time from fence or gate to loss complete (s) | 985 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.1749 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.1574 |   |   |   |   |   |   |   |   |   |   |   |
| S1, weekend, through the dock and corridor to D-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (50 more rows in the original file)

**Sheet: S2 diversion**

| S2 repeated diversion by an authorized employee |   |   |
|---|---|---|
| Path analysis does not fit: the person is allowed in. Measure used instead: the chance that existing controls find and stop a series of removals before it becomes a reportable loss. |   |   |
| Item | Value | How it is used |
| Weekly counts in Q3 2026 | 13 |   |
| Counts with a breakage write-off lacking both witness and destruction record | 11 | CS-022 requires both |
| Share of weekly counts affected | 0.8462 |   |
| Units written off this way | 82 | Each write-off was under the 10-unit investigation trigger |
| Of those write-offs, number investigated | 0 |   |
| Effectiveness today, PE | 0 | Observed share caught. The trigger is set at 10 units, above every write-off in the series |
| Upper 95% bound on the chance that one write-off is caught | 0.2384 | What 0 in 11 can rule out, if each is an independent chance |
| Vault entries on one badge only | 0.0428 | The two-person rule is recorded by reader R-18 and nobody reviews it |
| Industry rate, per facility-year | 0.064 | PLDX, discovered cases only |
| Frequency used, F | 1 | Site evidence. See Inputs |
| Success frequency | 1 |   |
| Ratio to class C limit | 50 |   |
| Ratio if the series proves innocent and the industry rate applies | 3.2 | Still over the limit |
| Frequency at which S2 would tie with S1 | 0.2244 | S2 ranks first as long as its true frequency is above this |

**Sheet: S4 tampering**

| S4 covert tampering with the oncology biologic |   |   |
|---|---|---|
| The harm is complete when product reaches patients, 14 days or more after the entry. What protects patients is knowing that someone was in the building, not arriving in minutes. Measure: chance the entry is confirmed before release. |   |   |
| Item | Value | How it is used |
| Attack frequency, F | 0.0003 | No events in 1,500 facility-years |
| Upper 95% bound on F | 0.002 |   |
| Detected and looked at: west fence FZ-4 | 0.1751 |   |
| Detected and looked at: door D-21 | 0 | Zero while the contact is out of service. If set to 1 it is given the D-07 values |
| Detected and looked at: dock motion PM-1 | 0.4294 | About half of PM-1 alarms are closed in bulk |
| Detected: cold-room door D-31 | 0 | TC-31 records the door but reports only to building automation |
| Chance the entry is confirmed, used as PE for patient harm | 0.5293 | Assumes a confirmed entry always leads to a hold (QA-SOP-118) |
| Same, if the intruder climbs gate G-2, which FZ-3 does not cover | 0.4294 | No climb test or climb time exists for the gate |
| Harm to patients (class A): success frequency | 0.0002 |   |
| Harm to patients: ratio to limit | 1.5689 |   |
| Lots held and destroyed (class B): frequency | 0.0002 | Better detection moves the loss from class A to class B |
| Lots held and destroyed: ratio to limit | 0.1764 | Stays inside the limit even at 100% detection |
| Patient-harm ratio, gate route | 1.9019 |   |
| Patient-harm ratio at the upper bound on F | 9.4002 | Shows how little is known |
| Knock-on from S1: B4 entries confirmed per year | 0.0115 | Any confirmed entry puts all 4-131 lots on hold |
| Knock-on from S1: ratio to class B if every hold ended in destruction | 11.5027 | A question for Quality Assurance. Not included in the S4 result |
| If the D-21 contact were repaired and handled like D-07: chance the entry is confirmed | 0.9812 | Restores existing equipment (WO 25-1187) |
| Same: patient-harm ratio to limit | 0.0628 | Within the limit |
| Same, at the upper bound on F | 0.376 | Still within the limit |

**Sheet: Targets**

| How well protection would have to perform |   |   |   |   |   |
|---|---|---|---|---|---|
| For the November 4 session. These are performance levels, not equipment choices. |   |   |   |   |   |
| S1: interruption alone cannot reach the limit while F and the class stay as they are |   |   |   |   |   |
| If interruption PI reaches | PE | Ratio to limit | F that would then meet the limit | F cut needed | Reading |
| 0.8 | 0.72 | 3.36 | 0.0036 | 0.7024 |   |
| 0.9 | 0.81 | 2.28 | 0.0053 | 0.5614 | Design aim for S1 |
| 0.95 | 0.855 | 1.74 | 0.0069 | 0.4253 | Most that one alarm chain can give at PC 0.95 |
| 1 | 0.9 | 1.2 | 0.01 | 0.1667 | Perfect interruption still misses |
| PE required at today's F | 0.9167 |   |   |   | Above the 0.90 neutralization value, so out of reach for police response alone |
| Ratio if one crew could not remove more than 100,000 units or \$10 million (class C limit), at today's PE |   | 0.5609 |   |   | Needs the Enterprise Risk Committee to reassign the class |
| Delay needed after an assessed alarm, so that police arrive in time |   |   |   |   |   |
| Case | Response mean (s) | Response SD (s) | Chance of arriving in time | Delay needed after the alarm (s) | Today |
| S1, weekend response as today | 679.17 | 123.496 | 0.9474 | 1181.97 | Today: 390 s left after the vault alarm |
| S1, if weekend alarms were handled as fast as weeknight alarms | 574.386 | 107.719 | 0.9474 | 1002.93 | Same |
| S3, weekend response as today | 679.17 | 123.496 | 0.9392 | 1148.05 | Today: 200 s left after the gate alarm |
| Spread of total delay used here (SD over mean; several tasks in series) | 0.2409 |   |   |   | Taken from the S1 tasks after the vault alarm |
| S3: protection and exposure trade against each other |   |   |   |   |   |
| Measure | Needed | Today |   |   | Reading |
| PE needed at today's standing time | 0.7189 | 0.0001 |   |   |   |
| PI needed at today's standing time | 0.7987 | 0.0001 |   |   |   |
| Trailer-hours per year allowed at today's protection | 3543.24 | 12602.2 |   |   | Either route meets the limit |
| Share of standing time from trailers that stood more than 24 hours |   | 0.8269 |   |   | Weekend and holiday holds |
| Trailers that stood more than 24 hours (of 130) |   | 39 |   |   |   |
| Ratio if no trailer stood more than 24 hours, protection unchanged | 0.6157 | 3.5567 |   |   | Assumes the same theft rate per hour |
| S2 and S4 |   |   |   |   |   |
| Measure | Needed | Today |   |   | Reading |
| S2: chance a series is stopped before a reportable loss | 0.98 | 0 |   |   | At one series a year |
| S2: same, at the industry rate | 0.6875 | 0 |   |   | Least that would do, once today's series is closed |
| S4: chance an entry is confirmed before release | 0.7 | 0.5293 |   |   | At the central estimate of F |
| S4: same, at the upper bound of F | 0.9499 | 0.5293 |   |   | Sensible aim, since F is so uncertain |

**Sheet: 2024 comparison**

| From the 2024 vault result to today's |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step changes one thing and keeps the earlier changes. The first block repeats the 2024 inputs and reproduces its 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Step | PI | Change | Kind |   |   |   |   |   |   |   |   |   |
|   | 0. 2024 review as published | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
|   | 1. Response by the people who can interrupt: police, not guards | 0.8989 | -0.051 | Missed in 2024 |   |   |   |   |   |   |   |   |   |
|   | 2. Vault door: 10 man-minutes for a crew of three is 200 s, not 600 s | 0.4394 | -0.4595 | Missed in 2024 |   |   |   |   |   |   |   |   |   |
|   | 3. Alarms as they are handled: current tests, share actually looked at | 0.3385 | -0.1009 | Alarm records not requested in 2024 |   |   |   |   |   |   |   |   |   |
|   | 4. Weakest route: D-12 and the block wall, D-12 contact armed | 0.1407 | -0.1978 | Missed in 2024 (wall built 2019) |   |   |   |   |   |   |   |   |   |
|   | 5. D-12 contact bypassed at weekends | 0.0724 | -0.0683 | New since August 7, 2026 |   |   |   |   |   |   |   |   |   |
|   | Effectiveness today, PI x PN | 0.0651 | -0.0072 | The 2024 review stopped at PI |   |   |   |   |   |   |   |   |   |
| 0. 2024 review as published |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Guard response of 205 s; fence, door and corridor times added from the delay library (the review did not list them, and they do not change its result) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 205 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 61.5 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut east fence | 10 | 3 | Fence | 0.92 | 1 | 0.92 | B | 1068.25 | 41419.4 | 1 | 1 | 0.874 |
| 2 | Cross 90 ft | 11.25 | 3.375 | none | 0 | 0 | 0 | - | 1047 | 41399 | 1 | 0.08 | 0 |
| 3 | Force D-07 | 40 | 12 | D-07 | 0.95 | 1 | 0.95 | E | 1007 | 41255 | 0.9999 | 0.08 | 0.0722 |
| 4 | Walk corridor C1 | 17 | 5.1 | Corridor | 0.92 | 1 | 0.92 | B | 1007 | 41255 | 0.9999 | 0.004 | 0.0035 |
| 5 | Force vault door D-18 | 600 | 180 | Vault door | 0.9 | 1 | 0.9 | B | 990 | 41229 | 0.9999 | 0.0003 | 0.0003 |
| 6 | Open cages and load | 300 | 90 | Interior | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.9503 | 0 | 0 |
| 7 | Withdraw | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0.0004 | 0 | 0 |
|   | Time from fence or gate to loss complete (s) | 1068.25 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.95 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.855 |   |   |   |   |   |   |   |   |   |   |   |
| 1. Response by the people who can interrupt: police, not guards |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut east fence | 10 | 3 | Fence | 0.92 | 1 | 0.92 | B | 1068.25 | 41419.4 | 0.9489 | 1 | 0.8294 |
| 2 | Cross 90 ft | 11.25 | 3.375 | none | 0 | 0 | 0 | - | 1047 | 41399 | 0.9389 | 0.08 | 0 |
| 3 | Force D-07 | 40 | 12 | D-07 | 0.95 | 1 | 0.95 | E | 1007 | 41255 | 0.9161 | 0.08 | 0.0661 |
| 4 | Walk corridor C1 | 17 | 5.1 | Corridor | 0.92 | 1 | 0.92 | B | 1007 | 41255 | 0.9161 | 0.004 | 0.0032 |
| 5 | Force vault door D-18 | 600 | 180 | Vault door | 0.9 | 1 | 0.9 | B | 990 | 41229 | 0.9045 | 0.0003 | 0.0002 |
| 6 | Open cages and load | 300 | 90 | Interior | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0312 | 0 | 0 |
| 7 | Withdraw | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0 |
|   | Time from fence or gate to loss complete (s) | 1068.25 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.8989 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.809 |   |   |   |   |   |   |   |   |   |   |   |
| 2. Vault door: 10 man-minutes for a crew of three is 200 s, not 600 s |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut east fence | 10 | 3 | Fence | 0.92 | 1 | 0.92 | B | 668.25 | 12619.4 | 0.4739 | 1 | 0.4142 |
| 2 | Cross 90 ft | 11.25 | 3.375 | none | 0 | 0 | 0 | - | 647 | 12599 | 0.4236 | 0.08 | 0 |
| 3 | Force D-07 | 40 | 12 | D-07 | 0.95 | 1 | 0.95 | E | 607 | 12455 | 0.3323 | 0.08 | 0.024 |
| 4 | Walk corridor C1 | 17 | 5.1 | Corridor | 0.92 | 1 | 0.92 | B | 607 | 12455 | 0.3323 | 0.004 | 0.0012 |
| 5 | Force vault door D-18 | 200 | 60 | Vault door | 0.9 | 1 | 0.9 | B | 590 | 12429 | 0.296 | 0.0003 | 0.0001 |
| 6 | Open cages and load | 300 | 90 | Interior | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0312 | 0 | 0 |
| 7 | Withdraw | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0 |
|   | Time from fence or gate to loss complete (s) | 668.25 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.4394 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.3955 |   |   |   |   |   |   |   |   |   |   |   |
| 3. Alarms as they are handled: current tests, share actually looked at |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut east fence | 10 | 3 | Fence | 0.8889 | 0.1927 | 0.1713 | B | 668.25 | 12619.4 | 0.4739 | 1 | 0.0771 |
| 2 | Cross 90 ft | 11.25 | 3.375 | none | 0 | 0 | 0 | - | 647 | 12599 | 0.4236 | 0.8287 | 0 |
| 3 | Force D-07 | 40 | 12 | D-07 | 0.96 | 1 | 0.96 | E | 607 | 12455 | 0.3323 | 0.8287 | 0.2511 |

… (35 more rows in the original file)

**Sheet: Sensitivity**

| What moves the answer |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 cases are full path runs, shown below the table. All follow the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | What is changed | Scenario | Result PE | Ratio |   |   |   |   |   |   |   |   |   |
| 1 | Today, for reference | S1 | 0.0651 | 11.2185 |   |   |   |   |   |   |   |   |   |
| 2 | Police and SOC response 20% faster | S1 | 0.1814 | 9.8226 |   |   |   |   |   |   |   |   |   |
| 3 | Police and SOC response 20% slower | S1 | 0.0217 | 11.7399 |   |   |   |   |   |   |   |   |   |
| 4 | All delays 30% longer | S1 | 0.2101 | 9.4786 |   |   |   |   |   |   |   |   |   |
| 5 | All delays 30% shorter | S1 | 0.0062 | 11.9259 |   |   |   |   |   |   |   |   |   |
| 6 | D-12 contact re-armed, handled as in July | S1 | 0.1266 | 10.4806 |   |   |   |   |   |   |   |   |   |
| 7 | D-12 re-armed and every fence and D-12 alarm looked at | S1 | 0.2518 | 8.9782 |   |   |   |   |   |   |   |   |   |
| 8 | As above, and weekend alarms handled at weeknight speed | S1 | 0.4661 | 6.4069 |   |   |   |   |   |   |   |   |   |
| 9 | Weeknight attack | S1 | 0.3581 | 7.703 |   |   |   |   |   |   |   |   |   |
| 10 | Split by when vault attacks happen (11 of 18 at weekends) | S1 | 0.1791 | 9.8514 |   |   |   |   |   |   |   |   |   |
| 11 | Series proves innocent; industry rate applies | S2 | 0 | 3.2 |   |   |   |   |   |   |   |   |   |
| 12 | Weeknight attack | S3 | 0.0005 | 3.5552 |   |   |   |   |   |   |   |   |   |
| 13 | D-21 contact repaired and handled like D-07 | S4 | 0.9812 | 0.0628 |   |   |   |   |   |   |   |   |   |
| 14 | Intruder climbs gate G-2 | S4 | 0.4294 | 1.9019 |   |   |   |   |   |   |   |   |   |
| 15 | Frequency at its upper bound | S4 | 0.5293 | 9.4002 |   |   |   |   |   |   |   |   |   |
|   | Reading: S1 stays between about 6 and 12 times its limit in every case run here, because little is stopped today. Its ratio is driven by the frequency. S2 depends on whether the Q3 series is real. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 1. S1: Today, for reference |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 679.17 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 123.496 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut north fence from the service road | 10 | 3 | FZ-1 | 0.9286 | 0.1843 | 0.1711 | B | 595 | 10955.2 | 0.3016 | 1 | 0.049 |
| 2 | Cross 80 ft of open ground | 10 | 3 | none | 0 | 0 | 0 | - | 575 | 10937.2 | 0.2599 | 0.8289 | 0 |
| 3 | Force D-12 into mechanical room 4-117 | 30 | 9 | DC-12 | 0 | 0.5 | 0 | E | 545 | 10856.2 | 0.2032 | 0.8289 | 0 |
| 4 | Cross 4-117 (no sensor in the room) | 5 | 1.5 | none | 0 | 0 | 0 | - | 540 | 10854 | 0.1945 | 0.8289 | 0 |
| 5 | Break through block wall into 4-118A (wall has no sensor) | 150 | 45 | none | 0 | 0 | 0 | - | 390 | 8829 | 0.0312 | 0.8289 | 0 |
| 6 | Open cages and load | 300 | 90 | VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0312 | 0.8289 | 0.0233 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0.0414 | 0 |
|   | Time from fence or gate to loss complete (s) | 595 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.0724 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.0651 |   |   |   |   |   |   |   |   |   |   |   |
| Case 2. S1: Police and SOC response 20% faster |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 543.336 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 98.7964 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut north fence from the service road | 10 | 3 | FZ-1 | 0.9286 | 0.1843 | 0.1711 | B | 595 | 10955.2 | 0.6402 | 1 | 0.1041 |
| 2 | Cross 80 ft of open ground | 10 | 3 | none | 0 | 0 | 0 | - | 575 | 10937.2 | 0.5871 | 0.8289 | 0 |
| 3 | Force D-12 into mechanical room 4-117 | 30 | 9 | DC-12 | 0 | 0.5 | 0 | E | 545 | 10856.2 | 0.5046 | 0.8289 | 0 |
| 4 | Cross 4-117 (no sensor in the room) | 5 | 1.5 | none | 0 | 0 | 0 | - | 540 | 10854 | 0.4907 | 0.8289 | 0 |
| 5 | Break through block wall into 4-118A (wall has no sensor) | 150 | 45 | none | 0 | 0 | 0 | - | 390 | 8829 | 0.1304 | 0.8289 | 0 |
| 6 | Open cages and load | 300 | 90 | VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.1304 | 0.8289 | 0.0975 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0.0414 | 0 |
|   | Time from fence or gate to loss complete (s) | 595 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.2016 |   |   |   |   |   |   |   |   |   |   |   |
|   | Effectiveness, PE = PI x PN | 0.1814 |   |   |   |   |   |   |   |   |   |   |   |
| Case 3. S1: Police and SOC response 20% slower |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, mean (s) | 815.004 |   |   |   |   |   |   |   |   |   |   |   |
|   | Response time, standard deviation (s) | 148.195 |   |   |   |   |   |   |   |   |   |   |   |
| Step | What the adversary does | Delay mean (s) | Delay SD (s) | Sensor | Senses | Looked at | Detected | Where in step | Time left (s) | Variance | Arrives in time | Missed so far | Adds to PI |
| 1 | Cut north fence from the service road | 10 | 3 | FZ-1 | 0.9286 | 0.1843 | 0.1711 | B | 595 | 10955.2 | 0.1126 | 1 | 0.0183 |
| 2 | Cross 80 ft of open ground | 10 | 3 | none | 0 | 0 | 0 | - | 575 | 10937.2 | 0.0929 | 0.8289 | 0 |
| 3 | Force D-12 into mechanical room 4-117 | 30 | 9 | DC-12 | 0 | 0.5 | 0 | E | 545 | 10856.2 | 0.0681 | 0.8289 | 0 |
| 4 | Cross 4-117 (no sensor in the room) | 5 | 1.5 | none | 0 | 0 | 0 | - | 540 | 10854 | 0.0645 | 0.8289 | 0 |
| 5 | Break through block wall into 4-118A (wall has no sensor) | 150 | 45 | none | 0 | 0 | 0 | - | 390 | 8829 | 0.0077 | 0.8289 | 0 |
| 6 | Open cages and load | 300 | 90 | VM-2 | 0.95 | 1 | 0.95 | B | 390 | 8829 | 0.0077 | 0.8289 | 0.0058 |
| 7 | Withdraw to van and off the property | 90 | 27 | none | 0 | 0 | 0 | - | 0 | 0 | 0 | 0.0414 | 0 |
|   | Time from fence or gate to loss complete (s) | 595 |   |   |   |   |   |   |   |   |   |   |   |
|   | Interruption, PI | 0.0241 |   |   |   |   |   |   |   |   |   |   |   |

… (72 more rows in the original file)

**Sheet: Data\_PLDX**

| Loss exchange records used (PLDX, 2021 to 2025) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: file 10. Rows relevant to S1 to S4 only. Second reports of the same event are kept in view and not counted. |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | Report no. | Occurred | Category | Facility type | Target | Where | State | Outcome | Value (\$) | Method or discovery | Linked report | Count it? |
| S1 | PLDX-21-1343 | 2021-09-29 14:35 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | NM | Loss | 1046000 | Door forced |   | 1 |
| S1 | PLDX-21-1448 | 2021-12-25 06:50 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | OK | Attempt, no loss | 0 | Wall breach from adjoining room |   | 1 |
| S1 | PLDX-22-1588 | 2022-02-28 12:05 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | NM | Attempt, no loss | 0 | Wall breach from adjoining room |   | 1 |
| S1 | PLDX-22-1623 | 2022-03-15 16:25 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | NC | Attempt, no loss | 0 | Alarm defeated, door forced |   | 1 |
| S1 | PLDX-22-1637 | 2022-04-02 15:00 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | GA | Attempt, no loss | 0 | Alarm defeated, door forced |   | 1 |
| S1 | PLDX-22-1644 | 2022-04-02 15:30 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | GA | Attempt, no loss | 0 | Alarm defeated, door forced | Same event as PLDX-22-1637 | 0 |
| S1 | PLDX-22-1784 | 2022-08-06 21:50 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | UT | Loss | 4092000 | Door forced |   | 1 |
| S1 | PLDX-22-1840 | 2022-09-17 05:05 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | KY | Attempt, no loss | 0 | Alarm defeated, door forced |   | 1 |
| S1 | PLDX-23-2225 | 2023-06-07 07:15 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | NV | Attempt, no loss | 0 | Wall breach from adjoining room |   | 1 |
| S1 | PLDX-23-2435 | 2023-12-09 13:00 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | GA | Attempt, no loss | 0 | Wall breach from adjoining room |   | 1 |
| S1 | PLDX-23-2449 | 2023-12-12 01:35 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | PA | Loss | 3087000 | Alarm defeated, door forced |   | 1 |
| S1 | PLDX-24-2645 | 2024-05-11 09:10 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | AZ | Loss | 2939000 | Wall breach from adjoining room |   | 1 |
| S1 | PLDX-24-2652 | 2024-05-11 17:35 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | OH | Attempt, no loss | 0 | Door forced |   | 1 |
| S1 | PLDX-24-2659 | 2024-05-11 19:10 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | OH | Attempt, no loss | 0 | Door forced | Same event as PLDX-24-2652 | 0 |
| S1 | PLDX-24-2799 | 2024-08-05 14:45 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | NV | Loss | 1984000 | Roof or wall breach |   | 1 |
| S1 | PLDX-24-2827 | 2024-09-15 17:00 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | NV | Loss | 3047000 | Wall breach from adjoining room |   | 1 |
| S1 | PLDX-24-2890 | 2024-10-26 19:55 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | PA | Loss | 1281000 | Roof or wall breach |   | 1 |
| S1 | PLDX-24-2925 | 2024-11-23 10:35 | Facility burglary | Manufacturer / CDMO, CII vault | CII vault or cage | On premises | IN | Attempt, no loss | 0 | Door forced |   | 1 |
| S1 | PLDX-25-3002 | 2025-02-27 08:00 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | IN | Attempt, no loss | 0 | Roof or wall breach |   | 1 |
| S1 | PLDX-25-3163 | 2025-07-12 00:45 | Facility burglary | Wholesale distributor, CII vault | CII vault or cage | On premises | NV | Attempt, no loss | 0 | Door forced |   | 1 |
| S2 | PLDX-21-1014 | 2021-01-20 13:35 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | UT | Loss | 218000 | Count variance |   | 1 |
| S2 | PLDX-21-1049 | 2021-02-19 13:15 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | OH | Loss | 224000 | Count variance |   | 1 |
| S2 | PLDX-21-1091 | 2021-03-20 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NC | Loss | 40000 | Found at audit |   | 1 |
| S2 | PLDX-21-1112 | 2021-04-05 02:40 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | AZ | Loss | 194000 | Count variance |   | 1 |
| S2 | PLDX-21-1119 | 2021-04-08 10:50 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NV | Loss | 50000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1126 | 2021-04-11 10:00 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NJ | Loss | 202000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1133 | 2021-04-16 09:10 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NM | Loss | 82000 | Coworker report |   | 1 |
| S2 | PLDX-21-1140 | 2021-04-30 18:05 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OK | Loss | 153000 | Coworker report |   | 1 |
| S2 | PLDX-21-1147 | 2021-05-06 10:00 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OH | Loss | 195000 | Found at audit |   | 1 |
| S2 | PLDX-21-1154 | 2021-05-07 21:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | TX | Loss | 128000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1168 | 2021-05-16 18:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | CA | Loss | 57000 | Coworker report |   | 1 |
| S2 | PLDX-21-1175 | 2021-05-17 19:40 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | NJ | Loss | 234000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1196 | 2021-05-24 15:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OK | Loss | 66000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1203 | 2021-05-25 17:00 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | CO | Loss | 206000 | Coworker report |   | 1 |
| S2 | PLDX-21-1224 | 2021-06-05 16:35 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | IL | Loss | 30000 | Coworker report |   | 1 |
| S2 | PLDX-21-1231 | 2021-06-09 18:05 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | UT | Loss | 173000 | Coworker report |   | 1 |
| S2 | PLDX-21-1329 | 2021-09-16 11:10 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | KY | Loss | 103000 | Coworker report |   | 1 |
| S2 | PLDX-21-1350 | 2021-10-01 14:15 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | IN | Loss | 158000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1364 | 2021-10-14 09:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | NV | Loss | 120000 | Coworker report |   | 1 |
| S2 | PLDX-21-1413 | 2021-11-19 03:55 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | FL | Loss | 10000 | Law enforcement tip |   | 1 |
| S2 | PLDX-21-1420 | 2021-12-03 20:05 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | KY | Loss | 243000 | Coworker report |   | 1 |
| S2 | PLDX-21-1455 | 2021-12-29 02:50 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | UT | Loss | 237000 | Count variance |   | 1 |
| S2 | PLDX-22-1483 | 2022-01-23 05:10 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | KY | Loss | 241000 | Count variance |   | 1 |
| S2 | PLDX-22-1504 | 2022-01-26 16:00 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | KY | Loss | 184000 | Count variance |   | 1 |
| S2 | PLDX-22-1525 | 2022-02-02 21:00 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | FL | Loss | 196000 | Found at audit |   | 1 |
| S2 | PLDX-22-1532 | 2022-02-04 01:50 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | TX | Loss | 243000 | Found at audit |   | 1 |
| S2 | PLDX-22-1539 | 2022-02-07 10:05 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | PA | Loss | 149000 | Count variance |   | 1 |
| S2 | PLDX-22-1567 | 2022-02-21 04:35 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | IL | Loss | 228000 | Count variance |   | 1 |
| S2 | PLDX-22-1581 | 2022-02-25 12:10 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | UT | Loss | 63000 | Found at audit |   | 1 |
| S2 | PLDX-22-1595 | 2022-03-05 14:10 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NM | Loss | 251000 | Coworker report |   | 1 |
| S2 | PLDX-22-1616 | 2022-03-15 01:30 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | IL | Loss | 175000 | Law enforcement tip |   | 1 |
| S2 | PLDX-22-1630 | 2022-03-17 12:40 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | NC | Loss | 72000 | Found at audit |   | 1 |
| S2 | PLDX-22-1658 | 2022-04-13 14:45 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | OK | Loss | 177000 | Found at audit |   | 1 |
| S2 | PLDX-22-1665 | 2022-04-26 01:15 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | AZ | Loss | 113000 | Count variance |   | 1 |
| S2 | PLDX-22-1693 | 2022-06-20 19:40 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | KY | Loss | 145000 | Found at audit |   | 1 |
| S2 | PLDX-22-1728 | 2022-07-10 19:35 | Employee diversion | Wholesale distributor, CII vault | CII stock | On premises | IN | Loss | 159000 | Found at audit |   | 1 |
| S2 | PLDX-22-1742 | 2022-07-14 07:10 | Employee diversion | Manufacturer / CDMO, CII vault | CII stock | On premises | KY | Loss | 166000 | Found at audit |   | 1 |

… (100 more rows in the original file)

**Sheet: Data\_Tests**

| Sensor performance tests matched to the SOC alarm record |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: file 04 (205 tests), joined to file 05 on point and time. SOC seconds run from alarm to recorded disposition. |   |   |   |   |   |   |   |   |   |
| Test no. | Start | Point | Method | Result | Period | SOC disposition | SOC seconds | Weekend, person seen (s) | Weeknight, person seen (s) |
| PT-26-301 | 2026-07-01 09:11 | DC-12 | Door opening, unannounced | PASS | Production | Person seen - escalated | 41 |   |   |
| PT-26-302 | 2026-07-01 10:49 | DC-12 | Door opening, unannounced | PASS | Production | Person seen - escalated | 76 |   |   |
| PT-26-303 | 2026-07-01 13:05 | DC-12 | Door opening, unannounced | PASS | Production | Person seen - escalated | 29 |   |   |
| PT-26-304 | 2026-07-02 01:15 | VM-1 | Remote heat target in room, no entry | FAIL | Weeknight | No alarm received |   |   |   |
| PT-26-305 | 2026-07-04 03:01 | GC-2 | Gate opening, unannounced | PASS | Weekend | Person seen - escalated | 105 | 105 |   |
| PT-26-306 | 2026-07-04 08:48 | DC-07 | Door opening, unannounced | PASS | Weekend | Person seen - escalated | 172 | 172 |   |
| PT-26-307 | 2026-07-04 13:16 | PM-1 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 151 | 151 |   |
| PT-26-308 | 2026-07-04 15:48 | GC-2 | Gate opening, unannounced | PASS | Weekend | Person seen - escalated | 266 | 266 |   |
| PT-26-309 | 2026-07-04 19:43 | PM-1 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 108 | 108 |   |
| PT-26-310 | 2026-07-05 01:46 | VM-1 | Remote heat target in room, no entry | PASS | Weekend | Person seen - escalated | 192 | 192 |   |
| PT-26-311 | 2026-07-05 03:21 | FZ-1 | Climb / cut simulation, unannounced | PASS | Weekend | BULK ACK | 5 |   |   |
| PT-26-312 | 2026-07-05 04:47 | VM-1 | Remote heat target in room, no entry | PASS | Weekend | Person seen - escalated | 45 | 45 |   |
| PT-26-313 | 2026-07-05 05:50 | GC-2 | Gate opening, unannounced | PASS | Weekend | Person seen - escalated | 95 | 95 |   |
| PT-26-314 | 2026-07-05 09:34 | FZ-3 | Climb / cut simulation, unannounced | PASS | Weekend | BULK ACK | 5 |   |   |
| PT-26-315 | 2026-07-05 12:36 | FZ-3 | Climb / cut simulation, unannounced | PASS | Weekend | BULK ACK | 6 |   |   |
| PT-26-316 | 2026-07-05 15:39 | PM-1 | Walk test, unannounced | PASS | Weekend | BULK ACK | 6 |   |   |
| PT-26-317 | 2026-07-05 20:16 | DC-07 | Door opening, unannounced | PASS | Weekend | Person seen - escalated | 106 | 106 |   |
| PT-26-318 | 2026-07-05 22:04 | VM-1 | Remote heat target in room, no entry | PASS | Weekend | Person seen - escalated | 120 | 120 |   |
| PT-26-319 | 2026-07-07 04:40 | VM-2 | Remote heat target in room, no entry | PASS | Weeknight | Person seen - escalated | 65 |   | 65 |
| PT-26-320 | 2026-07-08 02:26 | PM-1 | Walk test, unannounced | FAIL | Weeknight | No alarm received |   |   |   |
| PT-26-321 | 2026-07-08 04:30 | VM-1 | Remote heat target in room, no entry | PASS | Weeknight | Person seen - escalated | 30 |   | 30 |
| PT-26-322 | 2026-07-08 04:53 | FZ-4 | Climb / cut simulation, unannounced | PASS | Weeknight | BULK ACK | 5 |   |   |
| PT-26-323 | 2026-07-09 00:25 | PM-1 | Walk test, unannounced | PASS | Weeknight | Person seen - escalated | 27 |   | 27 |
| PT-26-324 | 2026-07-09 01:31 | SV-1 | Impact tool on outer door face | PASS | Weeknight | Person seen - escalated | 44 |   | 44 |
| PT-26-325 | 2026-07-09 03:09 | FZ-2 | Climb / cut simulation, unannounced | PASS | Weeknight | BULK ACK | 6 |   |   |
| PT-26-326 | 2026-07-10 23:38 | PM-2 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 115 | 115 |   |
| PT-26-327 | 2026-07-11 00:02 | FZ-2 | Climb / cut simulation, unannounced | PASS | Weekend | BULK ACK | 6 |   |   |
| PT-26-328 | 2026-07-11 04:48 | VM-1 | Remote heat target in room, no entry | PASS | Weekend | Person seen - escalated | 110 | 110 |   |
| PT-26-329 | 2026-07-11 10:37 | DC-07 | Door opening, unannounced | PASS | Weekend | Person seen - escalated | 136 | 136 |   |
| PT-26-330 | 2026-07-11 17:50 | GC-2 | Gate opening, unannounced | PASS | Weekend | Person seen - escalated | 246 | 246 |   |
| PT-26-331 | 2026-07-11 17:50 | VM-2 | Remote heat target in room, no entry | FAIL | Weekend | No alarm received |   |   |   |
| PT-26-332 | 2026-07-11 23:54 | FZ-1 | Climb / cut simulation, unannounced | PASS | Weekend | BULK ACK | 3 |   |   |
| PT-26-333 | 2026-07-12 02:14 | GC-2 | Gate opening, unannounced | PASS | Weekend | Person seen - escalated | 164 | 164 |   |
| PT-26-334 | 2026-07-12 04:10 | PM-1 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 99 | 99 |   |
| PT-26-335 | 2026-07-13 01:17 | SV-1 | Impact tool on outer door face | PASS | Weekend | Person seen - escalated | 179 | 179 |   |
| PT-26-336 | 2026-07-13 01:29 | VM-2 | Remote heat target in room, no entry | PASS | Weekend | Person seen - escalated | 113 | 113 |   |
| PT-26-337 | 2026-07-13 03:42 | PM-2 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 258 | 258 |   |
| PT-26-338 | 2026-07-14 00:46 | DC-07 | Door opening, unannounced | PASS | Weeknight | Person seen - escalated | 55 |   | 55 |
| PT-26-339 | 2026-07-14 23:03 | PM-2 | Walk test, unannounced | PASS | Weeknight | Person seen - escalated | 17 |   | 17 |
| PT-26-340 | 2026-07-15 03:04 | PM-1 | Walk test, unannounced | PASS | Weeknight | Person seen - escalated | 30 |   | 30 |
| PT-26-341 | 2026-07-15 12:31 | DC-12 | Door opening, unannounced | PASS | Production | Person seen - escalated | 23 |   |   |
| PT-26-342 | 2026-07-15 13:10 | DC-12 | Door opening, unannounced | PASS | Production | Person seen - escalated | 19 |   |   |
| PT-26-343 | 2026-07-16 04:40 | VM-2 | Remote heat target in room, no entry | PASS | Weeknight | Person seen - escalated | 43 |   | 43 |
| PT-26-344 | 2026-07-16 23:01 | VM-1 | Remote heat target in room, no entry | PASS | Weeknight | Person seen - escalated | 52 |   | 52 |
| PT-26-345 | 2026-07-18 07:36 | DC-07 | Door opening, unannounced | FAIL | Weekend | No alarm received |   |   |   |
| PT-26-346 | 2026-07-18 07:51 | PM-2 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 217 | 217 |   |
| PT-26-347 | 2026-07-18 10:08 | PM-2 | Walk test, unannounced | FAIL | Weekend | No alarm received |   |   |   |
| PT-26-348 | 2026-07-18 12:45 | SV-1 | Impact tool on outer door face | PASS | Weekend | Person seen - escalated | 85 | 85 |   |
| PT-26-349 | 2026-07-18 13:45 | GC-2 | Gate opening, unannounced | FAIL | Weekend | No alarm received |   |   |   |
| PT-26-350 | 2026-07-18 19:56 | PM-2 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 101 | 101 |   |
| PT-26-351 | 2026-07-19 00:15 | FZ-3 | Climb / cut simulation, unannounced | PASS | Weekend | BULK ACK | 5 |   |   |
| PT-26-352 | 2026-07-19 05:41 | SV-1 | Impact tool on outer door face | PASS | Weekend | Person seen - escalated | 81 | 81 |   |
| PT-26-353 | 2026-07-19 20:38 | SV-1 | Impact tool on outer door face | PASS | Weekend | Person seen - escalated | 165 | 165 |   |
| PT-26-354 | 2026-07-22 23:31 | PM-1 | Walk test, unannounced | PASS | Weeknight | BULK ACK | 6 |   |   |
| PT-26-355 | 2026-07-23 01:21 | FZ-2 | Climb / cut simulation, unannounced | FAIL | Weeknight | No alarm received |   |   |   |
| PT-26-356 | 2026-07-23 23:50 | PM-1 | Walk test, unannounced | FAIL | Weeknight | No alarm received |   |   |   |
| PT-26-357 | 2026-07-25 02:12 | PM-2 | Walk test, unannounced | PASS | Weekend | Person seen - escalated | 183 | 183 |   |

… (148 more rows in the original file)

**Sheet: Data\_Alarms**

| Building 4 alarms, July 1 to September 30, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: file 05, all 5,226 alarm events. Period follows the Post Orders. July 3 and September 7 are treated as holidays (no loads, no vault entries). |   |   |   |   |   |   |
| Event ID | Time | Point | Period | Video viewed | Disposition | Seconds to disposition |
| 8841207 | 2026-07-01 00:30 | FZ-4 | Weeknight | Y | Fabric rattle | 60 |
| 8841210 | 2026-07-01 01:30 | FZ-1 | Weeknight | N | BULK ACK | 4 |
| 8841213 | 2026-07-01 01:47 | FZ-1 | Weeknight | Y | Wind/debris | 38 |
| 8841216 | 2026-07-01 04:36 | FZ-2 | Weeknight | N | BULK ACK | 6 |
| 8841219 | 2026-07-01 05:57 | DC-12 | Production | Y | No cause seen | 32 |
| 8841222 | 2026-07-01 06:28 | FZ-1 | Production | N | BULK ACK | 6 |
| 8841225 | 2026-07-01 06:37 | FZ-2 | Production | N | BULK ACK | 3 |
| 8841228 | 2026-07-01 07:02 | FZ-3 | Production | N | BULK ACK | 4 |
| 8841231 | 2026-07-01 07:24 | FZ-2 | Production | Y | No cause seen | 45 |
| 8841234 | 2026-07-01 07:27 | DC-12 | Production | Y | No cause seen | 73 |
| 8841237 | 2026-07-01 08:35 | FZ-4 | Production | Y | Wind/debris | 52 |
| 8841240 | 2026-07-01 08:56 | FZ-2 | Production | Y | Fabric rattle | 29 |
| 8841243 | 2026-07-01 09:11 | DC-12 | Production | Y | Person seen - escalated | 41 |
| 8841246 | 2026-07-01 09:26 | FZ-1 | Production | Y | Animal | 33 |
| 8841249 | 2026-07-01 10:23 | FZ-2 | Production | N | BULK ACK | 2 |
| 8841252 | 2026-07-01 10:25 | FZ-1 | Production | N | BULK ACK | 4 |
| 8841255 | 2026-07-01 10:27 | FZ-2 | Production | Y | Animal | 47 |
| 8841258 | 2026-07-01 10:49 | DC-12 | Production | Y | Person seen - escalated | 76 |
| 8841261 | 2026-07-01 11:13 | FZ-1 | Production | N | BULK ACK | 6 |
| 8841264 | 2026-07-01 11:50 | FZ-2 | Production | N | BULK ACK | 5 |
| 8841267 | 2026-07-01 13:05 | DC-12 | Production | Y | Person seen - escalated | 29 |
| 8841270 | 2026-07-01 13:35 | FZ-1 | Production | N | BULK ACK | 5 |
| 8841273 | 2026-07-01 13:57 | FZ-2 | Production | N | BULK ACK | 5 |
| 8841276 | 2026-07-01 14:02 | FZ-2 | Production | N | BULK ACK | 3 |
| 8841279 | 2026-07-01 14:22 | GC-2 | Production | Y | Door not latched | 36 |
| 8841282 | 2026-07-01 15:15 | FZ-4 | Production | Y | No cause seen | 40 |
| 8841285 | 2026-07-01 15:28 | DC-01 | Production | Y | Cleaning crew | 38 |
| 8841288 | 2026-07-01 15:48 | FZ-3 | Production | N | BULK ACK | 6 |
| 8841291 | 2026-07-01 16:09 | FZ-2 | Production | Y | No cause seen | 10 |
| 8841294 | 2026-07-01 16:24 | FZ-1 | Production | Y | No cause seen | 42 |
| 8841297 | 2026-07-01 17:23 | FZ-1 | Production | N | BULK ACK | 3 |
| 8841300 | 2026-07-01 17:26 | FZ-3 | Production | Y | Animal | 32 |
| 8841303 | 2026-07-01 18:12 | FZ-4 | Production | N | BULK ACK | 2 |
| 8841306 | 2026-07-01 18:48 | FZ-1 | Production | Y | Animal | 56 |
| 8841309 | 2026-07-01 18:56 | FZ-2 | Production | N | BULK ACK | 6 |
| 8841312 | 2026-07-01 20:01 | FZ-3 | Production | N | BULK ACK | 5 |
| 8841315 | 2026-07-01 20:01 | FZ-3 | Production | N | BULK ACK | 6 |
| 8841318 | 2026-07-01 20:22 | DC-12 | Production | Y | Door not latched | 52 |
| 8841321 | 2026-07-01 20:55 | FZ-1 | Production | N | BULK ACK | 5 |
| 8841324 | 2026-07-01 20:56 | FZ-1 | Production | N | BULK ACK | 6 |
| 8841327 | 2026-07-01 21:13 | FZ-3 | Production | Y | Wind/debris | 55 |
| 8841330 | 2026-07-01 21:53 | FZ-4 | Production | Y | Fabric rattle | 49 |
| 8841333 | 2026-07-01 21:59 | FZ-3 | Production | Y | Wind/debris | 41 |
| 8841336 | 2026-07-01 22:07 | FZ-1 | Weeknight | N | BULK ACK | 5 |
| 8841339 | 2026-07-01 22:43 | FZ-1 | Weeknight | Y | Wind/debris | 31 |
| 8841342 | 2026-07-01 22:44 | FZ-2 | Weeknight | Y | Animal | 61 |
| 8841345 | 2026-07-02 00:11 | PM-2 | Weeknight | Y | No cause seen | 48 |
| 8841348 | 2026-07-02 01:37 | FZ-3 | Weeknight | N | BULK ACK | 6 |
| 8841351 | 2026-07-02 02:16 | FZ-3 | Weeknight | N | BULK ACK | 6 |
| 8841354 | 2026-07-02 03:34 | DC-12 | Weeknight | N | Ack - no action | 6 |
| 8841357 | 2026-07-02 05:01 | FZ-2 | Production | N | BULK ACK | 4 |
| 8841360 | 2026-07-02 05:14 | FZ-1 | Production | Y | Fabric rattle | 39 |
| 8841363 | 2026-07-02 06:04 | FZ-1 | Production | Y | No cause seen | 39 |
| 8841369 | 2026-07-02 07:11 | FZ-1 | Production | Y | Animal | 34 |
| 8841372 | 2026-07-02 08:28 | FZ-1 | Production | N | BULK ACK | 2 |
| 8841375 | 2026-07-02 08:44 | FZ-2 | Production | N | BULK ACK | 6 |
| 8841378 | 2026-07-02 08:54 | FZ-1 | Production | Y | Animal | 40 |

… (5,169 more rows in the original file)

… (2 more sheets in the original file: Data\_Response, Data\_Trailers)

## CONFIDENTIAL\_Vikram\_Ramirez\_only\_Vault\_Records.docx

[Open the file](output/CONFIDENTIAL_Vikram_Ramirez_only_Vault_Records.docx) · Word document, 40 KB

To: Vikram Ramirez, Director, Corporate Security. From: Anna Burns, Corporate Security. October 2026.

**The Q3 vault records show a pattern consistent with diversion of hydromorphone 10 mg/mL, 1 mL vials, and it was still running at the last count on September 25. Please open a confidential inquiry today, with counsel, before the report goes to Larkmoor.** The records do not prove a theft, and there may be an innocent explanation.

##### What the records show

- **Write-offs.** Eleven of 13 weekly counts wrote off 5 to 9 HYD-10-1 vials as breakage, 82 in total. All 11 were posted under badge 40718 (Inventory Control Lead, second shift). None has a witness or a destruction record. The quarter's other four breakage write-offs have both, including two posted by the same badge.

- **Size.** Every one is below 10, the point at which CS-022 calls for an investigation.

- **Solo entries.** 38 of 888 vault entries were on one badge. Badge 40718 accounts for 29 of them, all Monday to Thursday between 21:34 and 21:58, just before the vault closes. No other badge has more than one.

- **Leave.** The badge holder was on leave August 3 to 14. The counts of August 7 and 14 had no HYD-10-1 variance and there were no solo entries. Both resumed the following week.

HYD-10-1 by week, with solo entries on badge 40718 since the previous count

| **Count** | **Book** | **Counted** | **Written off** | **Witness, record** | **Solo entries since last count** |
|-----------|----------|-------------|-----------------|---------------------|-----------------------------------|
| **07/02** | 23,949   | 23,943      | 6               | None                | 1 (07/01)                         |
| **07/10** | 23,538   | 23,530      | 8               | None                | 3 (07/06, 07/07, 07/09)           |
| **07/17** | 26,186   | 26,179      | 7               | None                | 2 (07/13, 07/15)                  |
| **07/24** | 25,485   | 25,476      | 9               | None                | 3 (07/21, 07/22, 07/23)           |
| **07/31** | 22,873   | 22,868      | 5               | None                | 3 (07/27, 07/29, 07/30)           |
| **08/07** | 23,854   | 23,854      | 0               | \-                  | 0 on leave                        |
| **08/14** | 25,589   | 25,589      | 0               | \-                  | 0 on leave                        |
| **08/21** | 25,192   | 25,184      | 8               | None                | 3 (08/17, 08/19, 08/20)           |
| **08/28** | 24,066   | 24,057      | 9               | None                | 3 (08/25, 08/26, 08/27)           |
| **09/04** | 24,333   | 24,326      | 7               | None                | 2 (08/31, 09/02)                  |
| **09/11** | 25,589   | 25,583      | 6               | None                | 3 (09/08, 09/09, 09/10)           |
| **09/18** | 26,355   | 26,346      | 9               | None                | 3 (09/14, 09/15, 09/16)           |
| **09/25** | 26,171   | 26,163      | 8               | None                | 3 (09/22, 09/23, 09/24)           |

##### What could explain it innocently

Real breakage with paperwork kept elsewhere or never filed. A closing check that this person is expected to do alone. Someone else using the badge or the login. The inquiry should test each one.

##### What I suggest, in this order

1.  **Keep it small.** You, counsel and HR. The Controlled Substances Manager also posts and approves adjustments, so please decide with counsel when that office is told. Nobody should approach the employee or change the routine in a visible way until you have a plan. Hold the record checks the report recommends for S2 until then, because they would signal that someone is looking.

2.  **Ask counsel and Regulatory Affairs about DEA reporting today.** 21 CFR 1301.76(b) requires written notice of a theft or significant loss within one business day of discovery, followed by Form 106. They need to decide whether the clock has started, and whether the state Board of Pharmacy must also be told. I worked from memory on the rule, so please have them confirm it.

3.  **Preserve evidence.** Video from C-18, C-19 and C-20 for the entries above (I do not know how long it is kept), the R-18 log, inventory system audit trail and logins, count sheets, and destruction records.

4.  **Count and look back.** An independent blind count of HYD-10-1, a search for destruction records for the 11 dates, and the same two checks on earlier quarters.

##### What the report to Larkmoor says

Sections 2 and 9 say that 11 write-offs of one product lack the required records, that 38 entries were on one badge, and that nothing is established. They give no product, badge, shift, date or job title. The workbook gives totals only. **Please decide with counsel whether even that should go out now.** If not, take the pattern out of the report and enter 0.064 for "F2" on the Inputs sheet. S2 then stands at 3.2 times its limit, S1 ranks first, and the report's first page and Section 6 would need to change to match.
