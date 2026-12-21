# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_T4100-SAS-10\_RevB\_DRAFT.docx

[Open the file](inputs/01_T4100-SAS-10_RevB_DRAFT.docx) · Word document, 42 KB

**Software Accomplishment Summary**

CPC-4100 Cabin Pressure Controller, Operational Flight Program 2.3.1  
Brantwood BA-650, ATA 21-30

| **Document** | **Revision**                  | **Date**     | **Prepared by** | **Quality approval**     |
|--------------|-------------------------------|--------------|-----------------|--------------------------|
| T4100-SAS-10 | B (draft for customer review) | 10 July 2026 | K. Schmidt      | M. Espinoza - not signed |

| **Rev** | **Date**      | **Reason**                                      |
|---------|---------------|-------------------------------------------------|
| A       | 27 March 2026 | First draft against build 2.3.0                 |
| B       | 10 July 2026  | Updated for build 2.3.1 and parameter file -102 |

Statements of compliance are numbered SAS-01 to SAS-44 so that each can be traced to its evidence. Text without a number is for information.

#### 1 System and software overview

The CPC-4100 controls cabin pressure on the BA-650 by positioning one outflow valve. Each of its two channels holds one processor with three time and space partitions. CTL computes the pressure schedule and the valve command. MON watches the channels, selects the active one, and issues warnings. MNT records maintenance data.

**SAS-01** This summary covers Operational Flight Program T4100-SW-231, version 2.3.1, with parameter data item files T4100-PDI-101 and T4100-PDI-102. Both files are part of the configuration offered for approval.

**SAS-02** The released parameter files are T4100-PDI-101 Rev B, CRC-32 07B75118, and T4100-PDI-102 Rev A, CRC-32 4471F756. *\[PDI load images\]*

**SAS-03** Version 2.3.1 differs from version 2.3.0 by change requests CR-118, CR-121 and CR-123 and by the corrections for PR-0394 and PR-0402. *\[CIA-231 section 2\]*

#### 2 Certification considerations

**SAS-04** CTL is software Level A. *\[PSAC Table 2; SSA Table 2\]*

**SAS-05** MON is software Level B. The most severe failure condition to which MON can contribute is Hazardous. *\[PSAC Table 2; SSA Table 2\]*

**SAS-06** MNT is software Level D. The most severe failure condition to which MNT can contribute is Minor. *\[PSAC Table 2; SSA Table 2\]*

**SAS-07** Partitioning integrity between CTL, MON and MNT has been confirmed, with independence. *\[VR-06, objective A-4/13\]*

**SAS-08** CR-118 re-allocated HLR-071 to HLR-076 from CTL to MON. The text of the requirements did not change, and the change has no effect on the software level of any partition. *\[CIA-231 section 4\]*

#### 3 Requirements and traceability

**SAS-09** The requirements baseline holds 95 active high-level requirements: 49 in CTL, 32 in MON and 14 in MNT. Two others, HLR-042 and HLR-089, are withdrawn. *\[TRC-04, sheet HLR\]*

**SAS-10** The design holds 176 low-level requirements: 121 in CTL and 55 in MON. Each traces to a high-level requirement. *\[TRC-04, sheet LLR\]*

**SAS-11** Each active high-level requirement traces to a system function in the SSA or is marked as derived. The three derived requirements have been passed to system safety. *\[TRC-04; SA memo 26-014\]*

**SAS-12** All 354 test cases trace to one or more requirements. *\[TRC-04, sheet Test cases\]*

**SAS-13** Each of the 89 high-level requirements that applies to a certified configuration has at least one test case. HLR-050 to HLR-055 (Option H, high-field landing) do not apply to a certified configuration and have no test cases. *\[TRC-04\]*

**SAS-14** Each of the 160 low-level requirements that applies to a certified configuration has at least one test case. The 10 low-level requirements of hi_field.c (Option H) and the 6 of fact_cal.c (factory use only) do not apply to a certified configuration. *\[TRC-04\]*

#### 4 Verification by test

| **Partition** | **Test cases** | **Pass** | **Fail, open PR** |
|---------------|----------------|----------|-------------------|
| CTL           | 223            | 223      | 0                 |
| MON           | 115            | 112      | 3                 |
| MNT           | 16             | 14       | 2                 |
| Total         | 354            | 349      | 5                 |

**SAS-15** 354 test cases have been run. On the latest run of each, 349 pass and 5 fail. *\[Test results log\]*

**SAS-16** 163 test cases were run on build 2.3.1. The other 191 keep their build 2.3.0 result, because none of them exercises a unit affected by the changes. *\[CIA-231 section 5; test results log\]*

**SAS-17** Each of the 5 failed test cases is covered by an open problem report listed in section 9. *\[Test results log; PR log\]*

**SAS-18** The robustness objectives are satisfied for CTL and MON. For 78 low-level requirements robustness is shown by test. For 26 it is shown by Absolve static analysis, which takes the place of test cases for overflow, divide by zero and array bounds. *\[SVP section 6.4; TRC-04, sheet LLR\]*

**SAS-19** All test cases were run on CPC-4100 target hardware, serial numbers Q03 and Q05, on rigs HIL-1 and HIL-2. *\[Test results log\]*

#### 5 Structural coverage

Coverage was measured with CoverTrace 6.2 on the target while the test cases were run. Run sets A (build 2.3.0) and B (build 2.3.1) were merged.

**SAS-20** For CTL, statement coverage and decision coverage are 100% after the justified exclusions J-01, J-03 and J-04, for both parameter files. *\[SCR-09 sections 3 and 5\]*

**SAS-21** For MON, statement coverage and decision coverage are 100% after the justified exclusion J-02. *\[SCR-09 sections 3 and 5\]*

**SAS-22** For CTL, MC/DC is achieved for 48 of 48 applicable multi-condition decisions. *\[SCR-09 section 4\]*

**SAS-23** Exclusions J-01 and J-02 are default branches of switch statements kept as defensive code. They have been analysed and no input can reach them. *\[SCR-09 section 5\]*

**SAS-24** MC/DC and the additional object code analysis (Table A-7, objectives 5 and 9) are not required for MON. *\[DO-178C Annex A\]*

**SAS-25** Structural coverage is not required for MNT and was not measured. *\[DO-178C Annex A\]*

**SAS-26** Exclusion J-03, hi_field.c, is deactivated code. It is not enabled in any certified configuration. *\[SCR-09 section 5; PDI load images\]*

**SAS-27** Exclusion J-04, fact_cal.c, is deactivated code. It is not enabled in any certified configuration. *\[SCR-09 section 5; PDI load images\]*

**SAS-28** The source to object code analysis for CTL is complete. No untraceable object code was found. *\[VR-06, objective A-7/9\]*

**SAS-29** Data coupling and control coupling have been analysed for CTL and MON on build 2.3.1. *\[VR-06, objective A-7/8\]*

#### 6 Tools

| **Tool**            | **Use**                               | **Criterion** | **Qualification level** |
|---------------------|---------------------------------------|---------------|-------------------------|
| CoverTrace 6.2      | Structural coverage measurement       | 3             | TQL-5                   |
| RigMaster 11        | Test execution and pass/fail decision | 3             | TQL-5                   |
| Absolve 4.1         | Static analysis for run-time errors   | 3             | TQL-5                   |
| ReqLink 8           | Trace reports                         | \-            | Not qualified           |
| Compiler CC-PPC 5.8 | Code generation                       | \-            | Not qualified           |

**SAS-30** CoverTrace and RigMaster are used under DO-330 criterion 3 and are qualified to TQL-5. *\[PSAC Table 4\]*

**SAS-31** Absolve is used under DO-330 criterion 3 and is qualified to TQL-5. The qualification supports every credit taken from the tool. *\[PSAC Table 4; SVP section 6.4\]*

**SAS-32** ReqLink and the compiler are not qualified. The output of each is verified by review or by test. *\[PSAC Table 4\]*

#### 7 Reviews, analyses and independence

**SAS-33** 193 review and analysis records are held under Tables A-3, A-4, A-5 and A-7. No finding is open. *\[VR-06\]*

**SAS-34** For CTL, each objective that Annex A requires to be satisfied with independence at Level A has been reviewed by a person other than the author. *\[VR-06\]*

**SAS-35** For MON, each objective that Annex A requires to be satisfied with independence at the software level of the partition has been reviewed by a person other than the author. *\[VR-06\]*

**SAS-36** Both parameter files have been verified for correctness and completeness, with independence. *\[VR-06, objectives A-5/8 and A-5/9\]*

#### 8 Timing and memory

| **Partition** | **Frame** | **Worst case, 2.3.0** | **Worst case, 2.3.1** | **Limit**           |
|---------------|-----------|-----------------------|-----------------------|---------------------|
| CTL           | 10 ms     | 9.31 ms               | 8.41 ms               | 9.00 ms (HLR-026)   |
| MON           | 20 ms     | 11.24 ms              | 12.16 ms              | 17.00 ms (PSAC 5.3) |
| MNT           | 100 ms    | 31.8 ms               | 31.9 ms               | 85.0 ms (PSAC 5.3)  |

**SAS-37** The worst-case execution time of CTL is 8.41 ms, against a limit of 9.00 ms. *\[CIA-231 section 6\]*

**SAS-38** The worst-case execution time of MON is 12.16 ms, against a limit of 17.00 ms. *\[CIA-231 section 6\]*

#### 9 Open problem reports

| **PR**  | **Title**                                                                     | **Class**       |
|---------|-------------------------------------------------------------------------------|-----------------|
| PR-0398 | Wrong table number in rationale of HLR-016                                    | Life cycle data |
| PR-0412 | Cabin altitude status stays VALID while value is frozen after supply transfer | Functional      |
| PR-0419 | Fault record UTC wrong across midnight                                        | Functional      |
| PR-0421 | Erase accepted after a download that was aborted at the last block            | Functional      |
| PR-0426 | Two review checklists signed after the SDD was placed under control           | Process         |
| PR-0431 | Active channel not alternated after a touch-and-go                            | Functional      |
| PR-0437 | MON uses CTL cabin altitude while its own transducer is in self-test          | Functional      |
| PR-0444 | Fault code 31 reported in place of 30 for valve motor open circuit            | Functional      |
| PR-0448 | Continuous BIT pass takes 10 min 38 s                                         | Functional      |

**SAS-39** 9 problem reports are open against version 2.3.1. All are listed in the table above. *\[PR log\]*

**SAS-40** The correction for PR-0388, CTL frame time, is verified on build 2.3.1. *\[Test results log; CIA-231 section 6\]*

**SAS-41** No open problem report is classed as Significant. The open reports, alone or together, have no effect on safety. *\[PR log, column Safety assessment\]*

**SAS-42** 41 other reports from PR-0345 onwards are closed. *\[PR log\]*

#### 10 Compliance statement

**SAS-43** The software life cycle data for version 2.3.1 satisfies the objectives of RTCA DO-178C for Level A (CTL), Level B (MON) and Level D (MNT), for both parameter files.

**SAS-44** There are no deviations from PSAC T4100-PSAC-01 Rev D.

## 02\_BAC-SSA-2130\_RevC\_supplier\_extract.pdf

[Open the file](inputs/02_BAC-SSA-2130_RevC_supplier_extract.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Brantwood Aircraft Corporation
BAC-SSA-2130 Rev C - supplier extract
Page 1
BA-650 Cabin Pressure Control System
System Safety Assessment - supplier extract
BAC-SSA-2130 Rev C, 12 March 2026. Released to Tillinghast Aerosystems under agreement 650-21-004. This extract
gives the functions, failure conditions and assurance levels that apply to the CPC-4100. How functions are allocated to
equipment partitions is the decision of the supplier and is not recorded here.
1 Aircraft and effectivity
Controller
configuration
Parameter file
Aircraft
First delivery
Remarks
CPC-4100-101
T4100-PDI-101
BA-650, MSN 0007 and
on
Type certificate aircraft;
first delivery October
2026
Landing fields up to 8,000 ft
CPC-4100-102
T4100-PDI-102
BA-650HH, MSN 0031
and on
Second quarter 2027
Hot and high operators.
Landing fields up to 13,600 ft.
Same amended certification
basis; controller data
submitted with -101.
2 Functions and assurance levels
Function
Title
FC
Failure condition
Class
FDAL
Remarks
F-01
Automatic cabin
pressure control
FC-01
Outflow valve driven open in cruise by
erroneous automatic control, with
warning and limit closure available
Hazardous
A
Level A assigned;
see note 1
F-02
Cabin rate limiting
FC-02
Cabin rate above limits; passenger ear
injury
Major
C
F-03
Differential pressure
limiting
FC-03
Positive differential pressure above
structural limit with one relief valve
failed
Hazardous
B
Two pneumatic
relief valves
F-04
Cabin altitude limit
closure
FC-04
Cabin altitude rises above 14,500 ft at
cruise level and the outflow valve is
not closed
Catastrophic
A
Crew and
passenger
incapacitation
F-05
Cabin altitude warning
FC-05
Cabin altitude above 10,000 ft without
warning to the crew
Hazardous
B
Crew oxygen
procedure
depends on
warning
F-06
Ground
depressurisation and
ditching
FC-06
Residual pressure at door opening, or
valve not closed on ditching
Hazardous
B
F-07
Channel monitoring
and changeover
FC-07
Failed channel keeps control, or
transfer to a failed channel
Hazardous
B
F-08
High-field landing
mode
FC-08
High-field mode active at the wrong
time; warning setpoint raised in cruise
Hazardous
B
-102 only
F-09
Crew display data
FC-09
Misleading cabin pressure display
Major
C
Warning is
separate and
hard-wired
F-10
Maintenance
recording
FC-10
Loss or corruption of maintenance
data
Minor
D
F-11
Built-in test
FC-11
Failed or false built-in test
Major
C
Note 1. FC-01 by itself is Hazardous. F-01 is Level A because an erroneous F-01 together with loss of F-04 or F-05
leads to FC-04.
3 Assumptions used in the analysis
SA-01  A cabin altitude above 14,500 ft at FL410 leaves a time of useful consciousness of less than the crew response
time taken in the analysis if no warning is given.

--- page 2 of 2 ---
Brantwood Aircraft Corporation
BAC-SSA-2130 Rev C - supplier extract
Page 2
SA-02  The relief valves are independent of the CPC-4100.
SA-03  F-04 and F-05 use a source of cabin altitude that is independent of the source used by F-01. No failure or event
that corrupts cabin altitude for F-01 corrupts it for F-04 or F-05.
SA-04  Latent failures of controller memory are exposed for no more than one flight hour.
SA-05  The 28 VDC essential bus is transferred after loss of a generator and on each change from APU to engine
supply. The supply to both partitions is interrupted for 60 to 120 ms. The event can occur in any flight phase and is
counted as a normal operating event.
SA-06  Manual control remains available after failure of both automatic channels.
SA-07  Landing field elevations above 8,000 ft are used only by aircraft fitted with CPC-4100-102.
4 Record of revision
Rev
Date
Change
A
3 June 2025
First release
B
20 October 2025
SA-04 exposure time agreed
C
12 March 2026
BA-650HH and F-08 effectivity added. No change of any classification or FDAL.
```

## 03\_T4100\_PSAC\_RevD\_and\_SVP\_RevF\_extract.pdf

[Open the file](inputs/03_T4100_PSAC_RevD_and_SVP_RevF_extract.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tillinghast Aerosystems
T4100-PSAC-01 Rev D / T4100-SVP-03 Rev F - extract
Page 1
CPC-4100 software plans: extract
Sections of the Plan for Software Aspects of Certification (T4100-PSAC-01 Rev D, 2 September 2025, accepted by the
certification authority 9 October 2025) and of the Software Verification Plan (T4100-SVP-03 Rev F, 21 January 2026).
PART 1 - PSAC T4100-PSAC-01 Rev D
2.1 Means of compliance. RTCA DO-178C and DO-330, as recognised by AC 20-115D. Open problem reports are
managed and classified as described in AC 20-189.
2.2 Software levels. Levels follow from the functions allocated to each partition and from the customer safety
assessment. Partitions are protected in time and space.
Table 2. Partitions, functions and levels
Partition
Functions allocated
Level
CTL
F-01, F-02, F-03, F-04, F-06, F-08
A
MON
F-05, F-07, F-09, F-11
B
MNT
F-10
D
3.4 Parameter data items. Each PDI file is released as a configuration item and is verified separately from the
executable code. The configuration offered for approval is the OFP together with each PDI file named in the Software
Accomplishment Summary.
3.5 Deactivated code. The OFP serves more than one configuration. Code for options and for factory use may be
present and not enabled.
4.2 Independence. Objectives are satisfied with independence where DO-178C Annex A calls for it at the level of the
software concerned.
Table 4. Tools
Tool
Use described to the authority
Criterion
TQL
CoverTrace 6.2
Measures structural coverage on target
3
5
RigMaster 11
Runs test procedures and decides pass or fail
3
5
Absolve 4.1
Screens source code for run-time errors before code review. Reports are an
aid to the reviewer.
3
5
ReqLink 8
Produces trace reports. Reports are reviewed in full.
-
-
CC-PPC 5.8
Compiler. Output is verified by test on target and by object code analysis.
-
-
5.3 Timing. Worst-case execution time of MON and MNT shall not exceed 85% of the frame. The limit for CTL is in the
SRD.
6.1 Changes to this plan. A change of functional allocation, software level, means of compliance or tool use is sent to
the customer for agreement with the authority before credit is taken.
PART 2 - SVP T4100-SVP-03 Rev F
5.1 Test levels. High-level tests are run on the integrated OFP on a HIL rig. Low-level tests are run on target with the
unit linked into the OFP and its inputs driven through the units that normally supply them.
5.4 Structural coverage. CoverTrace logs each pass through a decision with the value of each condition. Credit for
MC/DC is taken where, for each condition, a pair of vectors shows that the condition alone decides the result.
Unique-cause pairs and masking pairs are both used.
5.6 Regression. The change impact analysis for the build lists the tests to be repeated.
6.4 Robustness. Abnormal range and timing cases are written for low-level requirements marked Test. For low-level
requirements marked Analysis (Absolve), no test cases are written for arithmetic overflow, divide by zero or array index
out of bounds; a clean Absolve report is accepted in their place. This reduces the robustness test set by about a quarter.
6.6 Deactivated code. Code that is not enabled in a certified configuration is excluded from coverage with a justification
in the Structural Coverage Report. The justification names the mechanism that keeps the code from being run.

--- page 2 of 2 ---
Tillinghast Aerosystems
T4100-PSAC-01 Rev D / T4100-SVP-03 Rev F - extract
Page 2
7.2 Problem reports. Each open report carries a class and a safety assessment by an engineer who knows the unit.
The assessor signs the entry. Reports are assessed as they are opened.
```

## 04\_T4100-TRC-04\_requirements\_and\_trace.xlsx

[Open the file](inputs/04_T4100-TRC-04_requirements_and_trace.xlsx) · Excel workbook, 48 KB

**Sheet: HLR**

| T4100-TRC-04 Rev F - Requirements and test trace, CPC-4100 OFP 2.3.1 (ReqLink export 2026-07-08) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| HLR | Partition | System function | Requirement text | Implemented in | Status | Last change | Option | Derived: passed to safety |
| HLR-001 | CTL | F-01 | CTL shall acquire cabin absolute pressure from its own transducer every 10 ms frame and convert it to cabin altitude in feet (ICAO standard atmosphere). | sens\_valid.c | Active |   |   |   |
| HLR-002 | CTL | F-01 | CTL shall declare cabin altitude INVALID when the transducer reading is outside 2.5 to 16.5 psia for 5 consecutive frames. | sens\_valid.c | Active |   |   |   |
| HLR-003 | CTL | F-01 | CTL shall acquire aircraft pressure altitude from ADC 1 and ADC 2 on ARINC 429 label 203 and use the on-side source when its SSM is Normal Operation. | sens\_valid.c | Active |   |   |   |
| HLR-004 | CTL | F-01 | CTL shall revert to the cross-side ADC within 300 ms of loss of the on-side source. | sens\_valid.c; mode\_logic.c | Active |   |   |   |
| HLR-005 | CTL | F-01 | CTL shall use a landing field elevation of 0 ft when no valid landing elevation has been received since power-up. | sens\_valid.c | Active |   |   |   |
| HLR-006 | CTL | F-01 | CTL shall filter cabin altitude with a first-order lag of 0.4 s ± 0.05 s before use in the pressure schedule. | ca\_filter.c | Active | 2.3.1 CR-121 |   |   |
| HLR-007 | CTL | F-01 | CTL shall resolve filtered cabin altitude to 1 ft. | ca\_filter.c | Active | 2.3.1 CR-121 |   |   |
| HLR-008 | CTL | F-01 | CTL shall derive flight phase as one of GROUND, TAKEOFF, CLIMB, CRUISE, DESCENT, LANDING. | mode\_logic.c | Active |   |   |   |
| HLR-009 | CTL | F-01 | CTL shall enter TAKEOFF when thrust lever angle exceeds the take-off gate on both engines with weight on wheels. | mode\_logic.c | Active |   |   |   |
| HLR-010 | CTL | F-01 | CTL shall not leave CRUISE for a pressure altitude change of less than 500 ft sustained for less than 60 s. | mode\_logic.c | Active |   |   |   |
| HLR-011 | CTL | F-01 | CTL shall enter MANUAL when the mode selector is set to MAN, in any flight phase, within 100 ms. | mode\_logic.c | Active |   |   |   |
| HLR-012 | CTL | F-01 | During CLIMB, CTL shall schedule cabin altitude as a function of aircraft altitude per Table 4-1 of the system requirements, within ± 75 ft. | ca\_filter.c; sched\_climb.c | Active |   |   |   |
| HLR-013 | CTL | F-01 | During CLIMB, CTL shall hold the cabin target when the aircraft levels for more than 10 s below the planned cruise level. | ca\_filter.c; sched\_climb.c | Active |   |   |   |
| HLR-014 | CTL | F-01 | CTL shall pre-pressurise the cabin to 200 ft ± 50 ft below field elevation at TAKEOFF. | ca\_filter.c; sched\_climb.c | Active |   |   |   |
| HLR-015 | CTL | F-01 | If the aircraft descends before reaching 10,000 ft pressure altitude, CTL shall schedule the cabin back to the departure field elevation. | ca\_filter.c; sched\_climb.c; mode\_logic.c | Active |   |   |   |
| HLR-016 | CTL | F-01 | During CRUISE, CTL shall maintain cabin altitude at the scheduled value ± 50 ft, not above 7,800 ft at FL410. | ca\_filter.c; sched\_cruise.c | Active |   |   |   |
| HLR-017 | CTL | F-01 | CTL shall re-schedule cabin altitude after a cruise level change of more than 500 ft. | ca\_filter.c; sched\_cruise.c | Active |   |   |   |
| HLR-018 | CTL | F-01 | During CRUISE, CTL shall give differential pressure limiting priority over the cabin altitude schedule. | ca\_filter.c; sched\_cruise.c; dp\_limit.c | Active |   |   |   |
| HLR-019 | CTL | F-01 | During DESCENT, CTL shall schedule cabin altitude to arrive at landing field elevation minus 200 ft ± 50 ft at touchdown. | ca\_filter.c; sched\_desc.c | Active |   |   |   |
| HLR-020 | CTL | F-01 | CTL shall recompute the descent profile within 1 s of receiving a changed landing field elevation. | sched\_desc.c | Active |   |   |   |
| HLR-021 | CTL | F-01 | During DESCENT, CTL shall not command a cabin descent rate above K\_RATE\_DN\_MAX. | sched\_desc.c; rate\_limit.c | Active | 2.3.1 CR-123 |   |   |
| HLR-022 | CTL | F-01 | CTL shall command outflow valve position with a resolution of 0.1 degree every 10 ms frame. | ofv\_cmd.c | Active |   |   |   |
| HLR-023 | CTL | F-01 | CTL shall hold the last outflow valve command for no more than 200 ms on loss of valve position feedback, then request channel changeover. | ofv\_cmd.c | Active |   |   |   |
| HLR-024 | CTL | F-01 | CTL shall drive the outflow valve motor only while its channel is declared active. | chan\_out.c | Active |   |   |   |
| HLR-025 | CTL | F-01 | CTL shall remove motor drive within 20 ms of receiving a limit closure command from MON. | chan\_out.c | Active |   |   |   |
| HLR-026 | CTL | Derived | The worst-case execution time of the CTL partition shall not exceed 9.00 ms of the 10 ms frame on the target computer. | ofv\_cmd.c | Active |   |   | SA memo 26-014 |
| HLR-027 | CTL | F-02 | CTL shall limit the cabin climb rate to 500 slfpm in normal operation. | ca\_filter.c; rate\_limit.c | Active |   |   |   |
| HLR-028 | CTL | F-02 | CTL shall limit the cabin descent rate to 350 slfpm in normal operation. | ca\_filter.c; rate\_limit.c | Active | 2.3.1 CR-123 |   |   |
| HLR-029 | CTL | F-02 | CTL shall permit a cabin rate of up to 2,500 slfpm when differential pressure limiting is active. | rate\_limit.c | Active |   |   |   |
| HLR-030 | CTL | F-02 | CTL shall ramp between rate limits at no more than 100 slfpm per second. | rate\_limit.c | Active |   |   |   |
| HLR-031 | CTL | F-03 | CTL shall limit positive differential pressure to 8.60 psid ± 0.05 psid. | dp\_limit.c | Active |   |   |   |
| HLR-032 | CTL | F-03 | CTL shall command the outflow valve towards open when differential pressure exceeds 8.65 psid. | dp\_limit.c; ofv\_cmd.c | Active |   |   |   |
| HLR-033 | CTL | F-03 | CTL shall limit negative differential pressure to -0.25 psid by commanding the outflow valve open. | dp\_limit.c | Active |   |   |   |
| HLR-034 | CTL | F-03 | CTL shall compute differential pressure from independent cabin and static pressure sources. | dp\_limit.c; sens\_valid.c | Active |   |   |   |
| HLR-035 | CTL | F-06 | On landing, CTL shall depressurise the cabin at 500 slfpm ± 50 slfpm until residual differential pressure is below 0.10 psid. | gnd\_depress.c; ca\_filter.c | Active |   |   |   |
| HLR-036 | CTL | F-06 | CTL shall drive the outflow valve fully open 60 s after landing, or at once if a door handle is unlocked on the ground. | gnd\_depress.c; ofv\_cmd.c | Active |   |   |   |
| HLR-037 | CTL | F-06 | CTL shall not start ground depressurisation unless weight on wheels has been true for 2 s. | gnd\_depress.c; ca\_filter.c; mode\_logic.c | Active |   |   |   |
| HLR-038 | CTL | F-06 | CTL shall stop ground depressurisation and revert to the take-off schedule when both thrust levers are advanced above the take-off gate. | gnd\_depress.c; ca\_filter.c | Active |   |   |   |
| HLR-039 | CTL | F-06 | CTL shall close the outflow valve within 4 s of DITCHING being selected. | ditch.c; ofv\_cmd.c | Active |   |   |   |
| HLR-040 | CTL | F-06 | CTL shall ignore DITCHING when differential pressure exceeds 1.0 psid and aircraft altitude is above 15,000 ft. | ditch.c | Active |   |   |   |
| HLR-041 | CTL | F-06 | DITCHING shall latch until power is removed or the guarded switch is returned to normal. | ditch.c | Active |   |   |   |
| HLR-042 | CTL | F-06 | CTL shall flash the DITCHING lamp at 1 Hz while the outflow valve is closing. |   | Withdrawn 2.2.0 |   |   |   |
| HLR-050 | CTL | F-08 | When high-field mode is enabled, CTL shall accept a landing field elevation of up to 13,600 ft. | hi\_field.c | Active |   | Option H |   |
| HLR-051 | CTL | F-08 | When high-field mode is enabled and the landing field elevation is above 8,000 ft, CTL shall arm high-field mode on entering DESCENT. | hi\_field.c | Active |   | Option H |   |
| HLR-052 | CTL | F-08 | In high-field mode, CTL shall schedule cabin altitude to landing field elevation no earlier than 20 minutes before planned touchdown. | hi\_field.c; sched\_desc.c | Active |   | Option H |   |
| HLR-053 | CTL | F-08 | In high-field mode, the cabin altitude warning setpoint shall be raised to landing field elevation plus 1,000 ft, not above 14,000 ft. | hi\_field.c; mon\_warn.c | Active |   | Option H |   |
| HLR-054 | CTL | F-08 | CTL shall cancel high-field mode and restore the 10,000 ft warning setpoint when the aircraft climbs through 25,000 ft. | hi\_field.c | Active |   | Option H |   |
| HLR-055 | CTL | F-08 | CTL shall announce HI FIELD on the cabin pressure synoptic while high-field mode is active. | hi\_field.c | Active |   | Option H |   |
| HLR-058 | CTL | Derived | Factory calibration shall be available only when FCAL\_EN is set in the parameter data item and the shop connector is mated. | fact\_cal.c | Active |   |   | SA memo 26-014 |
| HLR-059 | CTL | Derived | CTL shall ignore factory calibration commands whenever weight on wheels is false. | fact\_cal.c; ofv\_cmd.c | Active |   |   | SA memo 26-014 |
| HLR-071 | MON | F-04 | The outflow valve shall be commanded fully closed when cabin altitude exceeds 14,500 ft ± 250 ft, regardless of the automatic or manual command. | mon\_limit.c | Active | 2.3.1 CR-118 |   |   |
| HLR-072 | MON | F-04 | The limit closure command shall be issued within 250 ms of cabin altitude crossing the limit. | mon\_limit.c | Active | 2.3.1 CR-118 |   |   |
| HLR-073 | MON | F-04 | The limit closure function shall use cabin altitude from a transducer other than the one used for automatic control. | mon\_limit.c; mon\_sens.c | Active | 2.3.1 CR-118 |   |   |
| HLR-074 | MON | F-04 | The limit closure command shall be held until cabin altitude falls below 13,500 ft. | mon\_limit.c | Active | 2.3.1 CR-118 |   |   |
| HLR-075 | MON | F-04 | The limit closure command shall remove motor drive from the active and standby channels. | mon\_limit.c; chan\_out.c | Active | 2.3.1 CR-118 |   |   |
| HLR-076 | MON | F-04 | The limit closure function shall be inhibited on the ground. | mon\_limit.c | Active | 2.3.1 CR-118 |   |   |
| HLR-080 | MON | F-05 | MON shall issue CABIN ALTITUDE WARNING when cabin altitude exceeds 10,000 ft ± 200 ft for more than 1 s. | mon\_warn.c | Active |   |   |   |
| HLR-081 | MON | F-05 | MON shall clear CABIN ALTITUDE WARNING when cabin altitude falls below 9,500 ft. | mon\_warn.c | Active |   |   |   |

… (39 more rows in the original file)

**Sheet: LLR**

| LLR | Partition | Unit | Traces to HLR | Low-level requirement | Robustness shown by | Option |
|---|---|---|---|---|---|---|
| LLR-0001 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall set filt\_run TRUE when g\_cab\_alt\_sts == VALID AND NOT filt\_hold, and FALSE otherwise. | n/a |   |
| LLR-0002 | CTL | ca\_filter.c | HLR-007 | ca\_filter.c shall round the filter output to the nearest 1 ft before writing g\_cab\_alt\_filt. | Analysis (Absolve) |   |
| LLR-0003 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall set filt\_hold\_last TRUE when NOT (g\_cab\_alt\_sts == VALID) AND prev\_valid AND NOT hold\_expired, and FALSE otherwise. | Test |   |
| LLR-0004 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall compute filt = filt + (raw - filt) \* DT / (TAU + DT) with TAU = K\_CA\_TAU. | Analysis (Absolve) |   |
| LLR-0005 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall set filt\_reset TRUE when cold\_start OR NOT prev\_valid, and FALSE otherwise. | n/a |   |
| LLR-0006 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall load filt with the first valid raw sample after a cold start. | n/a |   |
| LLR-0007 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall run once per 10 ms frame before any schedule unit. | n/a |   |
| LLR-0008 | CTL | sens\_valid.c | HLR-001 | sens\_valid.c shall convert p\_cab to cabin altitude by linear interpolation in the 64-point ISA table. | Analysis (Absolve) |   |
| LLR-0009 | CTL | sens\_valid.c | HLR-004 | sens\_valid.c shall set use\_xside TRUE when NOT onside\_ok AND xside\_ok, and FALSE otherwise. | n/a |   |
| LLR-0010 | CTL | sens\_valid.c | HLR-034 | sens\_valid.c shall compute g\_dp = (p\_cab - p\_stat) in 0.01 psid. | Analysis (Absolve) |   |
| LLR-0011 | CTL | sens\_valid.c | HLR-003 | sens\_valid.c shall set adc1\_ok TRUE when adc1\_ssm == SSM\_NO AND adc1\_fresh AND NOT adc1\_par\_err, and FALSE otherwise. | Test |   |
| LLR-0012 | CTL | sens\_valid.c | HLR-002 | sens\_valid.c shall set cab\_rng\_fail TRUE when (p\_cab &lt; P\_CAB\_MIN OR p\_cab &gt; P\_CAB\_MAX) AND oor\_cnt &gt;= OOR\_N, and FALSE otherwise. | Test |   |
| LLR-0013 | CTL | sens\_valid.c | HLR-003 | sens\_valid.c shall decode label 203 BNR data with a 1 ft LSB and sign from bit 29. | Test |   |
| LLR-0014 | CTL | sens\_valid.c | HLR-008 | sens\_valid.c shall set wow\_vote TRUE when (wow\_l AND wow\_r) OR (wow\_n AND gnd\_spd &lt; 40), and FALSE otherwise. | Test |   |
| LLR-0015 | CTL | sens\_valid.c | HLR-001 | sens\_valid.c shall write g\_cab\_alt\_raw and g\_cab\_alt\_sts in the same frame. | n/a |   |
| LLR-0016 | CTL | sens\_valid.c | HLR-001 | sens\_valid.c shall index the ISA table with a clamped index of 0 to 62. | Analysis (Absolve) |   |
| LLR-0017 | CTL | sens\_valid.c | HLR-002 | sens\_valid.c shall increment oor\_cnt on each out-of-range frame and clear it on each in-range frame. | Test |   |
| LLR-0018 | CTL | sens\_valid.c | HLR-005 | sens\_valid.c shall write 0 to g\_land\_elev when land\_elev\_ok is FALSE. | n/a |   |
| LLR-0019 | CTL | sens\_valid.c | HLR-005 | sens\_valid.c shall set land\_elev\_ok TRUE when (fms\_elev\_ssm == SSM\_NO AND fms\_elev\_fresh) OR man\_elev\_set, and FALSE otherwise. | Test |   |
| LLR-0020 | CTL | sens\_valid.c | HLR-004 | sens\_valid.c shall start the source-loss timer on the first stale frame and revert after 30 frames. | Test |   |
| LLR-0021 | CTL | sens\_valid.c | HLR-003 | sens\_valid.c shall set adc2\_ok TRUE when adc2\_ssm == SSM\_NO AND adc2\_fresh AND NOT adc2\_par\_err, and FALSE otherwise. | Test |   |
| LLR-0022 | CTL | mode\_logic.c | HLR-010 | mode\_logic.c shall set to\_cruise TRUE when (lvl\_tmr &gt; T\_LVL AND vs\_abs &lt; VS\_LVL) OR (fms\_crz AND g\_ac\_alt &gt; ALT\_CRZ\_MIN), and FALSE otherwise. | Test |   |
| LLR-0023 | CTL | mode\_logic.c | HLR-010 | mode\_logic.c shall restart lvl\_tmr whenever alt\_dev is 500 ft or more. | Test |   |
| LLR-0024 | CTL | mode\_logic.c | HLR-011 | mode\_logic.c shall set man\_req TRUE when sel\_man OR (both\_ch\_fail AND man\_avail), and FALSE otherwise. | Test |   |
| LLR-0025 | CTL | mode\_logic.c | HLR-004 | mode\_logic.c shall hold the current phase for not more than 3 s while both ADC sources are lost. | Test |   |
| LLR-0026 | CTL | mode\_logic.c | HLR-008 | mode\_logic.c shall evaluate phase transitions in the order listed in SDD Table 5-3. | n/a |   |
| LLR-0027 | CTL | mode\_logic.c | HLR-008 | mode\_logic.c shall set to\_landing TRUE when g\_wow AND NOT prev\_wow AND ias &lt; V\_LAND, and FALSE otherwise. | Test |   |
| LLR-0028 | CTL | mode\_logic.c | HLR-004 | mode\_logic.c shall set hold\_phase TRUE when adc\_lost AND NOT g\_wow AND NOT hold\_tmr\_exp, and FALSE otherwise. | Test |   |
| LLR-0029 | CTL | mode\_logic.c | HLR-008 | mode\_logic.c shall set to\_descent TRUE when vs &lt; VS\_DES AND (des\_tmr &gt; T\_DES OR fms\_tod), and FALSE otherwise. | Test |   |
| LLR-0030 | CTL | mode\_logic.c | HLR-008 | mode\_logic.c shall initialise g\_flt\_phase to GROUND on cold start. | n/a |   |
| LLR-0031 | CTL | mode\_logic.c | HLR-008 | mode\_logic.c shall set to\_climb TRUE when NOT g\_wow AND vs &gt; VS\_CLB AND NOT man\_mode, and FALSE otherwise. | Test |   |
| LLR-0032 | CTL | mode\_logic.c | HLR-009 | mode\_logic.c shall compare each thrust lever angle with TLA\_TO = 22.0 degrees. | Test |   |
| LLR-0033 | CTL | mode\_logic.c | HLR-009 | mode\_logic.c shall set to\_takeoff TRUE when g\_wow AND tla\_l &gt; TLA\_TO AND tla\_r &gt; TLA\_TO, and FALSE otherwise. | Test |   |
| LLR-0034 | CTL | mode\_logic.c | HLR-011 | mode\_logic.c shall set g\_auto\_sel FALSE in the same frame in which man\_req becomes TRUE. | n/a |   |
| LLR-0035 | CTL | mode\_logic.c | HLR-011 | mode\_logic.c shall set auto\_ok TRUE when g\_cab\_alt\_sts == VALID AND (adc1\_use OR adc2\_use) AND NOT man\_mode, and FALSE otherwise. | Test |   |
| LLR-0036 | CTL | sched\_climb.c | HLR-012 | sched\_climb.c shall divide remaining cabin climb by remaining aircraft climb time, floor 1 s. | Analysis (Absolve) |   |
| LLR-0037 | CTL | sched\_climb.c | HLR-013 | sched\_climb.c shall set lvl\_hold TRUE when vs\_abs &lt; VS\_LVL AND lvl\_tmr &gt; T\_LVL AND NOT at\_crz\_lvl, and FALSE otherwise. | Test |   |
| LLR-0038 | CTL | sched\_climb.c | HLR-012 | sched\_climb.c shall interpolate the climb schedule table by aircraft altitude. | Analysis (Absolve) |   |
| LLR-0039 | CTL | sched\_climb.c | HLR-014 | sched\_climb.c shall set prepress\_on TRUE when g\_flt\_phase == TAKEOFF AND NOT prepress\_done, and FALSE otherwise. | n/a |   |
| LLR-0040 | CTL | sched\_climb.c | HLR-015 | sched\_climb.c shall set ret\_to\_dep TRUE when vs &lt; 0 AND g\_ac\_alt &lt; 10000 AND g\_flt\_phase == CLIMB, and FALSE otherwise. | Test |   |
| LLR-0041 | CTL | sched\_climb.c | HLR-012 | sched\_climb.c shall set tgt\_clamp TRUE when (g\_cab\_alt\_filt &gt; tgt\_hi AND vs &gt; 0) OR tgt &gt; CA\_CRZ\_MAX, and FALSE otherwise. | Test |   |
| LLR-0042 | CTL | sched\_climb.c | HLR-014 | sched\_climb.c shall compute the pre-pressurisation target as departure elevation minus 200 ft. | Test |   |
| LLR-0043 | CTL | sched\_climb.c | HLR-013 | sched\_climb.c shall freeze g\_tgt\_climb while lvl\_hold is TRUE. | n/a |   |
| LLR-0044 | CTL | sched\_climb.c | HLR-015 | sched\_climb.c shall store departure field elevation at the GROUND to TAKEOFF transition. | n/a |   |
| LLR-0045 | CTL | sched\_cruise.c | HLR-017 | sched\_cruise.c shall set resched TRUE when (crz\_dev &gt; 500 OR fms\_crz\_chg) AND g\_flt\_phase == CRUISE, and FALSE otherwise. | Test |   |
| LLR-0046 | CTL | sched\_cruise.c | HLR-017 | sched\_cruise.c shall apply a new cruise target as a ramp of not more than 300 slfpm. | Test |   |
| LLR-0047 | CTL | sched\_cruise.c | HLR-016 | sched\_cruise.c shall set trim\_up TRUE when g\_cab\_alt\_filt &gt; tgt + 50 AND NOT dp\_pri, and FALSE otherwise. | n/a |   |
| LLR-0048 | CTL | sched\_cruise.c | HLR-016 | sched\_cruise.c shall set trim\_dn TRUE when g\_cab\_alt\_filt &lt; tgt - 50 AND NOT dp\_pri, and FALSE otherwise. | n/a |   |
| LLR-0049 | CTL | sched\_cruise.c | HLR-018 | sched\_cruise.c shall set dp\_pri when g\_dp is within 0.10 psid of DP\_POS\_MAX. | Test |   |
| LLR-0050 | CTL | sched\_cruise.c | HLR-016 | sched\_cruise.c shall compute the cruise target from planned cruise level by table interpolation. | Analysis (Absolve) |   |
| LLR-0051 | CTL | sched\_cruise.c | HLR-016 | sched\_cruise.c shall limit the integrator term to ± 150 ft. | Analysis (Absolve) |   |
| LLR-0052 | CTL | sched\_desc.c | HLR-021 | sched\_desc.c shall set rate\_boost TRUE when late AND NOT rate\_lim\_act AND g\_ac\_alt &lt; 15000, and FALSE otherwise. | Test |   |
| LLR-0053 | CTL | sched\_desc.c | HLR-021 | sched\_desc.c shall clip the requested descent rate at K\_RATE\_DN\_MAX. | Test |   |
| LLR-0054 | CTL | sched\_desc.c | HLR-020 | sched\_desc.c shall set recalc TRUE when (elev\_chg OR fms\_eta\_chg) AND g\_flt\_phase == DESCENT, and FALSE otherwise. | Test |   |
| LLR-0055 | CTL | sched\_desc.c | HLR-019 | sched\_desc.c shall clamp time to go to 0 to 7,200 s. | Analysis (Absolve) |   |
| LLR-0056 | CTL | sched\_desc.c | HLR-019 | sched\_desc.c shall set the touchdown target to g\_land\_elev minus 200 ft. | n/a |   |
| LLR-0057 | CTL | sched\_desc.c | HLR-020 | sched\_desc.c shall recompute the profile in the frame after recalc becomes TRUE. | n/a |   |
| LLR-0058 | CTL | sched\_desc.c | HLR-019 | sched\_desc.c shall set hold\_tgt TRUE when elev\_lost OR (tgt\_rch AND NOT g\_hf\_active), and FALSE otherwise. | Test |   |
| LLR-0059 | CTL | sched\_desc.c | HLR-019 | sched\_desc.c shall compute descent rate as (cabin altitude - target) / time to go, floor 30 s. | Analysis (Absolve) |   |

… (117 more rows in the original file)

**Sheet: Test cases**

| Test case | Level | Verifies | Unit(s) under test | Category | Title | Expected results taken from | Procedure | Author |
|---|---|---|---|---|---|---|---|---|
| TC-0001 | HLR | HLR-001 | sens\_valid.c | Normal | CTL acquire cabin absolute pressure from its own transducer every 10 | SRD Rev J | TP-H010 | J. Hughes |
| TC-0002 | HLR | HLR-002 | sens\_valid.c | Normal | CTL declare cabin altitude INVALID when the transducer reading | SRD Rev J | TP-H010 | D. Carlson |
| TC-0003 | HLR | HLR-002 | sens\_valid.c | Robustness | CTL declare cabin altitude INVALID - abnormal input | SRD Rev J | TP-H010 | D. Carlson |
| TC-0004 | HLR | HLR-003 | sens\_valid.c | Normal | CTL acquire aircraft pressure altitude from ADC 1 and ADC 2 on ARINC | SRD Rev J | TP-H010 | J. West |
| TC-0005 | HLR | HLR-004 | sens\_valid.c; mode\_logic.c | Normal | CTL revert to the cross-side ADC within 300 ms of loss of the on-side | SRD Rev J | TP-H010 | D. Carlson |
| TC-0006 | HLR | HLR-004 | sens\_valid.c; mode\_logic.c | Robustness | CTL revert to the cross-side ADC within 300 ms - abnormal input | SRD Rev J | TP-H010 | D. Carlson |
| TC-0007 | HLR | HLR-005 | sens\_valid.c | Normal | CTL use a landing field elevation of 0 ft when no valid landing | SRD Rev J | TP-H010 | D. Carlson |
| TC-0008 | HLR | HLR-006 | ca\_filter.c | Normal | CTL filter cabin altitude with a first-order lag of 0.4 s ± 0.05 s | SRD Rev J | TP-H010 | J. West |
| TC-0009 | HLR | HLR-007 | ca\_filter.c | Normal | CTL resolve filtered cabin altitude to 1 ft | SRD Rev J | TP-H010 | J. Hughes |
| TC-0010 | HLR | HLR-008 | mode\_logic.c | Normal | CTL derive flight phase as one of GROUND, TAKEOFF, CLIMB, CRUISE | SRD Rev J | TP-H010 | J. Hughes |
| TC-0011 | HLR | HLR-009 | mode\_logic.c | Normal | CTL enter TAKEOFF when thrust lever angle exceeds the take-off gate | SRD Rev J | TP-H010 | J. West |
| TC-0012 | HLR | HLR-010 | mode\_logic.c | Normal | CTL not leave CRUISE for a pressure altitude change of less than 500 | SRD Rev J | TP-H011 | J. West |
| TC-0013 | HLR | HLR-011 | mode\_logic.c | Normal | CTL enter MANUAL when the mode selector is set to MAN, in any flight | SRD Rev J | TP-H011 | J. Hughes |
| TC-0014 | HLR | HLR-012 | ca\_filter.c; sched\_climb.c | Normal | During CLIMB, CTL schedule cabin altitude as a function of aircraft | SRD Rev J | TP-H011 | J. West |
| TC-0015 | HLR | HLR-012 | ca\_filter.c; sched\_climb.c | Robustness | During CLIMB, CTL schedule cabin altitude - abnormal input | SRD Rev J | TP-H011 | J. West |
| TC-0016 | HLR | HLR-013 | ca\_filter.c; sched\_climb.c | Normal | During CLIMB, CTL hold the cabin target when the aircraft levels | SRD Rev J | TP-H011 | D. Carlson |
| TC-0017 | HLR | HLR-013 | ca\_filter.c; sched\_climb.c | Robustness | During CLIMB, CTL hold the cabin target - abnormal input | SRD Rev J | TP-H011 | D. Carlson |
| TC-0018 | HLR | HLR-014 | ca\_filter.c; sched\_climb.c | Normal | CTL pre-pressurise the cabin to 200 ft ± 50 ft below field elevation | SRD Rev J | TP-H011 | D. Carlson |
| TC-0019 | HLR | HLR-015 | ca\_filter.c; sched\_climb.c; mode\_logic.c | Normal | If the aircraft descends before reaching 10,000 ft pressure altitude | SRD Rev J | TP-H011 | J. Hughes |
| TC-0020 | HLR | HLR-016 | ca\_filter.c; sched\_cruise.c | Normal | During CRUISE, CTL maintain cabin altitude at the scheduled value ± 50 | SRD Rev J | TP-H011 | D. Carlson |
| TC-0021 | HLR | HLR-016 | ca\_filter.c; sched\_cruise.c | Robustness | During CRUISE, CTL maintain cabin altitude - abnormal input | SRD Rev J | TP-H011 | D. Carlson |
| TC-0022 | HLR | HLR-017 | ca\_filter.c; sched\_cruise.c | Normal | CTL re-schedule cabin altitude after a cruise level change | SRD Rev J | TP-H011 | D. Carlson |
| TC-0023 | HLR | HLR-018 | ca\_filter.c; sched\_cruise.c; dp\_limit.c | Normal | During CRUISE, CTL give differential pressure limiting priority over | SRD Rev J | TP-H011 | D. Carlson |
| TC-0024 | HLR | HLR-019 | ca\_filter.c; sched\_desc.c | Normal | During DESCENT, CTL schedule cabin altitude to arrive at landing field | SRD Rev J | TP-H012 | D. Carlson |
| TC-0025 | HLR | HLR-020 | sched\_desc.c | Normal | CTL recompute the descent profile within 1 s of receiving a changed | SRD Rev J | TP-H012 | D. Carlson |
| TC-0026 | HLR | HLR-021 | sched\_desc.c; rate\_limit.c | Normal | During DESCENT, CTL not command a cabin descent rate | SRD Rev J | TP-H012 | D. Carlson |
| TC-0027 | HLR | HLR-022 | ofv\_cmd.c | Normal | CTL command outflow valve position with a resolution of 0.1 degree | SRD Rev J | TP-H012 | D. Carlson |
| TC-0028 | HLR | HLR-023 | ofv\_cmd.c | Normal | CTL hold the last outflow valve command for no more than 200 ms | SRD Rev J | TP-H012 | J. West |
| TC-0029 | HLR | HLR-023 | ofv\_cmd.c | Robustness | CTL hold the last outflow valve command - abnormal input | SRD Rev J | TP-H012 | J. West |
| TC-0030 | HLR | HLR-024 | chan\_out.c | Normal | CTL drive the outflow valve motor only while its channel is declared | SRD Rev J | TP-H012 | J. Hughes |
| TC-0031 | HLR | HLR-025 | chan\_out.c | Normal | CTL remove motor drive within 20 ms of receiving a limit closure | SRD Rev J | TP-H012 | J. Hughes |
| TC-0032 | HLR | HLR-026 | ofv\_cmd.c | Normal | CTL frame timing, worst-case path set | SRD Rev J | TP-H012 | J. Hughes |
| TC-0033 | HLR | HLR-027 | ca\_filter.c; rate\_limit.c | Normal | CTL limit the cabin climb rate to 500 slfpm in normal operation | SRD Rev J | TP-H012 | J. Hughes |
| TC-0034 | HLR | HLR-028 | ca\_filter.c; rate\_limit.c | Normal | CTL limit the cabin descent rate to 350 slfpm in normal operation | SRD Rev J | TP-H012 | J. Hughes |
| TC-0035 | HLR | HLR-028 | ca\_filter.c; rate\_limit.c | Robustness | CTL limit the cabin descent rate to 350 slfpm - abnormal input | SRD Rev J | TP-H012 | J. Hughes |
| TC-0036 | HLR | HLR-029 | rate\_limit.c | Normal | CTL permit a cabin rate of up to 2,500 slfpm when differential | SRD Rev J | TP-H013 | D. Carlson |
| TC-0037 | HLR | HLR-030 | rate\_limit.c | Normal | CTL ramp between rate limits at no more than 100 slfpm per second | SRD Rev J | TP-H013 | J. West |
| TC-0038 | HLR | HLR-031 | dp\_limit.c | Normal | CTL limit positive differential pressure to 8.60 psid ± 0.05 psid | SRD Rev J | TP-H013 | J. West |
| TC-0039 | HLR | HLR-031 | dp\_limit.c | Robustness | CTL limit positive differential pressure to 8.60 - abnormal input | SRD Rev J | TP-H013 | J. West |
| TC-0040 | HLR | HLR-032 | dp\_limit.c; ofv\_cmd.c | Normal | CTL command the outflow valve towards open when differential pressure | SRD Rev J | TP-H013 | J. Hughes |
| TC-0041 | HLR | HLR-033 | dp\_limit.c | Normal | CTL limit negative differential pressure to -0.25 psid by commanding | SRD Rev J | TP-H013 | D. Carlson |
| TC-0042 | HLR | HLR-034 | dp\_limit.c; sens\_valid.c | Normal | CTL compute differential pressure from independent cabin and static | SRD Rev J | TP-H013 | D. Carlson |
| TC-0043 | HLR | HLR-035 | gnd\_depress.c; ca\_filter.c | Normal | On landing, CTL depressurise the cabin at 500 slfpm ± 50 slfpm | SRD Rev J | TP-H013 | J. Hughes |
| TC-0044 | HLR | HLR-035 | gnd\_depress.c; ca\_filter.c | Robustness | On landing, CTL depressurise the cabin at 500 - abnormal input | SRD Rev J | TP-H013 | J. Hughes |
| TC-0045 | HLR | HLR-036 | gnd\_depress.c; ofv\_cmd.c | Normal | CTL drive the outflow valve fully open 60 s after landing, or at once | SRD Rev J | TP-H013 | J. West |
| TC-0046 | HLR | HLR-037 | gnd\_depress.c; ca\_filter.c; mode\_logic.c | Normal | CTL not start ground depressurisation unless weight on wheels has been | SRD Rev J | TP-H013 | J. West |
| TC-0047 | HLR | HLR-037 | gnd\_depress.c; ca\_filter.c; mode\_logic.c | Robustness | CTL not start ground depressurisation unless - abnormal input | SRD Rev J | TP-H013 | J. West |
| TC-0048 | HLR | HLR-038 | gnd\_depress.c; ca\_filter.c | Normal | CTL stop ground depressurisation and revert to the take-off schedule | SRD Rev J | TP-H014 | J. Hughes |
| TC-0049 | HLR | HLR-039 | ditch.c; ofv\_cmd.c | Normal | CTL close the outflow valve within 4 s of DITCHING being selected | SRD Rev J | TP-H014 | J. West |
| TC-0050 | HLR | HLR-039 | ditch.c; ofv\_cmd.c | Robustness | CTL close the outflow valve within 4 s - abnormal input | SRD Rev J | TP-H014 | J. West |
| TC-0051 | HLR | HLR-040 | ditch.c | Normal | CTL ignore DITCHING when differential pressure exceeds 1.0 psid | SRD Rev J | TP-H014 | D. Carlson |
| TC-0052 | HLR | HLR-041 | ditch.c | Normal | DITCHING latch until power is removed or the guarded switch | SRD Rev J | TP-H014 | D. Carlson |
| TC-0053 | HLR | HLR-058 | fact\_cal.c | Normal | Factory calibration be available only when FCAL\_EN is set | SRD Rev J | TP-H014 | D. Carlson |
| TC-0054 | HLR | HLR-059 | fact\_cal.c; ofv\_cmd.c | Normal | CTL ignore factory calibration commands whenever weight on wheels | SRD Rev J | TP-H014 | D. Carlson |
| TC-0055 | HLR | HLR-071 | mon\_limit.c | Normal | The outflow valve be commanded fully closed when cabin altitude | SRD Rev J | TP-H014 | J. Hughes |
| TC-0056 | HLR | HLR-071 | mon\_limit.c | Robustness | The outflow valve be commanded fully closed - abnormal input | SRD Rev J | TP-H014 | J. Hughes |
| TC-0057 | HLR | HLR-072 | mon\_limit.c | Normal | The limit closure command be issued within 250 ms of cabin altitude | SRD Rev J | TP-H014 | D. Carlson |
| TC-0058 | HLR | HLR-073 | mon\_limit.c; mon\_sens.c | Normal | The limit closure function use cabin altitude from a transducer other | SRD Rev J | TP-H014 | J. Hughes |
| TC-0059 | HLR | HLR-074 | mon\_limit.c | Normal | The limit closure command be held until cabin altitude falls | SRD Rev J | TP-H014 | J. West |

… (295 more rows in the original file)

**Sheet: Data dictionary**

| Item | Type / units | Written by | Read by | Note |
|---|---|---|---|---|
| g\_cab\_alt\_raw | int32, ft | sens\_valid.c | ca\_filter.c; dp\_limit.c; mon\_sens.c; mnt\_log.c | Unfiltered CTL cabin altitude |
| g\_cab\_alt\_sts | enum | sens\_valid.c | ca\_filter.c; mode\_logic.c; mon\_sens.c; chan\_health.c | VALID / INVALID |
| g\_cab\_alt\_filt | int32, ft | ca\_filter.c | sched\_climb.c; sched\_cruise.c; sched\_desc.c; rate\_limit.c; gnd\_depress.c; hi\_field.c; disp\_out.c | Output of first-order lag |
| g\_cab\_rate | int16, slfpm | rate\_limit.c | ofv\_cmd.c; disp\_out.c | 1 s difference |
| g\_ac\_alt | int32, ft | sens\_valid.c | mode\_logic.c; sched\_climb.c; sched\_desc.c; ditch.c; hi\_field.c | Selected ADC |
| g\_dp | int16, 0.01 psid | sens\_valid.c | dp\_limit.c; sched\_cruise.c; gnd\_depress.c; ditch.c; disp\_out.c |   |
| g\_dp\_sts | enum | sens\_valid.c | dp\_limit.c |   |
| g\_wow | bool | sens\_valid.c | mode\_logic.c; gnd\_depress.c; ditch.c; fact\_cal.c; mon\_warn.c; mon\_limit.c; mon\_bit.c | Voted |
| g\_thr\_adv | bool | mode\_logic.c | gnd\_depress.c; mon\_bit.c | Either lever above take-off gate |
| g\_land\_elev | int16, ft | sens\_valid.c | sched\_desc.c; gnd\_depress.c; hi\_field.c; disp\_out.c | 0 if never valid |
| g\_flt\_phase | enum | mode\_logic.c | sched\_climb.c; sched\_cruise.c; sched\_desc.c; hi\_field.c; mnt\_log.c |   |
| g\_auto\_sel | bool | mode\_logic.c | ofv\_cmd.c |   |
| g\_tgt\_climb | int32, ft | sched\_climb.c | rate\_limit.c |   |
| g\_tgt\_cruise | int32, ft | sched\_cruise.c | rate\_limit.c |   |
| g\_tgt\_desc | int32, ft | sched\_desc.c | rate\_limit.c |   |
| g\_tgt\_lim | int32, ft | rate\_limit.c | ofv\_cmd.c |   |
| g\_dp\_ovr | bool | dp\_limit.c | ofv\_cmd.c |   |
| g\_dep\_cmd | bool | gnd\_depress.c | ofv\_cmd.c |   |
| g\_ditch\_cmd | bool | ditch.c | ofv\_cmd.c; mnt\_log.c |   |
| g\_ofv\_cmd | int16, 0.1 deg | ofv\_cmd.c | chan\_out.c; chan\_health.c |   |
| g\_ofv\_pos | int16, 0.1 deg | sens\_valid.c | ofv\_cmd.c; chan\_health.c | Valve feedback |
| g\_hf\_active | bool | hi\_field.c | sched\_desc.c; mon\_warn.c |   |
| g\_hf\_sp | int16, ft | hi\_field.c | mon\_warn.c |   |
| g\_fcal | bool | fact\_cal.c | ofv\_cmd.c |   |
| g\_mon\_cab\_alt | int32, ft | mon\_sens.c | mon\_warn.c; mon\_limit.c; chan\_health.c | MON transducer, or CTL raw when substituted |
| g\_mon\_cab\_sts | enum | mon\_sens.c | mon\_warn.c; mon\_limit.c; chan\_health.c; disp\_out.c |   |
| g\_ca\_warn | bool | mon\_warn.c | mnt\_log.c | Also hard-wired to EICAS |
| g\_limit\_close | bool | mon\_limit.c | chan\_out.c; chan\_health.c; chan\_sel.c; mnt\_log.c | New in 2.3.1 |
| g\_ch\_fault | bitfield | chan\_health.c | chan\_sel.c; disp\_out.c; mnt\_log.c |   |
| g\_active\_ch | enum | chan\_sel.c | chan\_out.c; mnt\_log.c |   |
| g\_bit\_res | enum | mon\_bit.c | chan\_health.c; mnt\_log.c |   |
| g\_wrm\_start | bool | mon\_bit.c | mon\_sens.c |   |
| K\_CA\_TAU | const, s | cpc\_const.h | ca\_filter.c |   |
| K\_RATE\_UP\_MAX | const, slfpm | cpc\_const.h | rate\_limit.c | 500 |
| K\_RATE\_DN\_MAX | const, slfpm | cpc\_const.h | sched\_desc.c; rate\_limit.c |   |
| DP\_POS\_MAX | const, 0.01 psid | cpc\_const.h | dp\_limit.c; sched\_cruise.c | 860 |
| K\_DP\_P | const, deg/psid | cpc\_const.h | dp\_limit.c | 12 |
| DP\_RES | const, 0.01 psid | cpc\_const.h | gnd\_depress.c | 10 |
| CA\_LIMIT | const, ft | cpc\_const.h | mon\_limit.c | 14500 |
| CA\_LIM\_RST | const, ft | cpc\_const.h | mon\_limit.c | 13500 |
| TLA\_TO | const, 0.1 deg | cpc\_const.h | mode\_logic.c | 220 |

## 05\_T4100\_test\_results\_log.csv

[Open the file](inputs/05_T4100_test_results_log.csv) · CSV table, 43 KB

| run\_no | test\_case | build | rig | target\_sn | start\_local | tester | verdict | problem\_report | log\_file |
|---|---|---|---|---|---|---|---|---|---|
| 30110 | TC-0001 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-02 07:32:06 | J. Hughes | PASS |   | 230\_30110.log |
| 30111 | TC-0002 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-02 08:28:10 | D. Carlson | PASS |   | 230\_30111.log |
| 30112 | TC-0003 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-02 09:11:14 | D. Carlson | PASS |   | 230\_30112.log |
| 30113 | TC-0004 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-02 10:00:09 | J. Hughes | PASS |   | 230\_30113.log |
| 30114 | TC-0005 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-02 10:52:35 | J. Hughes | PASS |   | 230\_30114.log |
| 30115 | TC-0006 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-02 11:44:20 | D. Carlson | PASS |   | 230\_30115.log |
| 30116 | TC-0007 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-02 12:27:41 | D. Carlson | PASS |   | 230\_30116.log |
| 30117 | TC-0008 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-02 13:18:57 | J. Hughes | PASS |   | 230\_30117.log |
| 30118 | TC-0009 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-02 14:07:15 | J. Hughes | FAIL | PR-0382 | 230\_30118.log |
| 30119 | TC-0010 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-02 14:55:13 | D. Carlson | PASS |   | 230\_30119.log |
| 30120 | TC-0011 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-02 15:48:40 | D. Carlson | PASS |   | 230\_30120.log |
| 30121 | TC-0012 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 07:37:20 | D. Carlson | PASS |   | 230\_30121.log |
| 30122 | TC-0013 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-03 08:27:44 | J. Hughes | PASS |   | 230\_30122.log |
| 30123 | TC-0014 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 09:16:32 | J. Hughes | FAIL | PR-0385 | 230\_30123.log |
| 30124 | TC-0015 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 10:08:06 | J. Hughes | PASS |   | 230\_30124.log |
| 30125 | TC-0016 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 10:58:39 | D. Carlson | PASS |   | 230\_30125.log |
| 30126 | TC-0017 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-03 11:48:49 | J. Hughes | PASS |   | 230\_30126.log |
| 30127 | TC-0018 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-03 12:40:11 | D. Carlson | PASS |   | 230\_30127.log |
| 30128 | TC-0019 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 13:24:12 | J. Hughes | PASS |   | 230\_30128.log |
| 30129 | TC-0020 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 14:16:15 | D. Carlson | PASS |   | 230\_30129.log |
| 30130 | TC-0021 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-03 15:05:01 | J. Hughes | PASS |   | 230\_30130.log |
| 30131 | TC-0022 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-03 15:56:51 | D. Carlson | PASS |   | 230\_30131.log |
| 30132 | TC-0023 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 07:47:13 | J. Hughes | PASS |   | 230\_30132.log |
| 30133 | TC-0024 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 08:36:48 | D. Carlson | PASS |   | 230\_30133.log |
| 30134 | TC-0025 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 09:20:53 | J. Hughes | PASS |   | 230\_30134.log |
| 30135 | TC-0026 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 10:09:50 | J. Hughes | PASS |   | 230\_30135.log |
| 30136 | TC-0027 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 11:07:30 | D. Carlson | FAIL | PR-0394 | 230\_30136.log |
| 30137 | TC-0028 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-04 11:49:07 | J. Hughes | PASS |   | 230\_30137.log |
| 30138 | TC-0029 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 12:43:57 | D. Carlson | PASS |   | 230\_30138.log |
| 30139 | TC-0030 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 13:27:38 | J. Hughes | PASS |   | 230\_30139.log |
| 30140 | TC-0032 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 14:20:58 | D. Carlson | FAIL | PR-0388 | 230\_30140.log |
| 30141 | TC-0033 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-04 15:11:52 | D. Carlson | PASS |   | 230\_30141.log |
| 30142 | TC-0034 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-04 16:01:34 | D. Carlson | FAIL | PR-0391 | 230\_30142.log |
| 30143 | TC-0035 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-05 07:49:21 | D. Carlson | PASS |   | 230\_30143.log |
| 30144 | TC-0036 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-05 08:41:14 | D. Carlson | PASS |   | 230\_30144.log |
| 30145 | TC-0037 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-05 09:23:03 | J. Hughes | PASS |   | 230\_30145.log |
| 30146 | TC-0038 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-05 10:19:14 | J. Hughes | PASS |   | 230\_30146.log |
| 30147 | TC-0039 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-05 11:06:45 | J. Hughes | PASS |   | 230\_30147.log |
| 30148 | TC-0040 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-05 12:01:16 | D. Carlson | PASS |   | 230\_30148.log |
| 30149 | TC-0041 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-05 12:51:34 | D. Carlson | PASS |   | 230\_30149.log |
| 30150 | TC-0042 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-05 13:34:45 | J. Hughes | PASS |   | 230\_30150.log |
| 30151 | TC-0043 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-05 14:30:07 | D. Carlson | PASS |   | 230\_30151.log |
| 30152 | TC-0044 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-05 15:13:19 | J. Hughes | PASS |   | 230\_30152.log |
| 30153 | TC-0045 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-05 16:09:44 | J. Hughes | PASS |   | 230\_30153.log |
| 30154 | TC-0046 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-06 07:57:41 | J. Hughes | PASS |   | 230\_30154.log |
| 30155 | TC-0047 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-06 08:42:18 | D. Carlson | PASS |   | 230\_30155.log |
| 30156 | TC-0048 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 09:35:13 | J. Hughes | PASS |   | 230\_30156.log |
| 30157 | TC-0049 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 10:27:52 | J. Hughes | PASS |   | 230\_30157.log |
| 30158 | TC-0050 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 11:11:35 | D. Carlson | PASS |   | 230\_30158.log |
| 30159 | TC-0051 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 11:59:55 | D. Carlson | PASS |   | 230\_30159.log |
| 30160 | TC-0052 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 12:53:31 | D. Carlson | PASS |   | 230\_30160.log |
| 30161 | TC-0053 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 13:42:26 | J. Hughes | PASS |   | 230\_30161.log |
| 30162 | TC-0054 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-06 14:26:06 | J. Hughes | PASS |   | 230\_30162.log |
| 30163 | TC-0058 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-06 15:20:28 | D. Carlson | PASS |   | 230\_30163.log |
| 30164 | TC-0060 | 2.3.0 | HIL-1 | CPC4100-Q03 | 2026-02-06 16:11:44 | J. Hughes | PASS |   | 230\_30164.log |
| 30165 | TC-0062 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-09 07:55:54 | J. Hughes | PASS |   | 230\_30165.log |
| 30166 | TC-0063 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-09 08:46:43 | D. Carlson | PASS |   | 230\_30166.log |
| 30167 | TC-0064 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-09 09:39:02 | D. Carlson | PASS |   | 230\_30167.log |
| 30168 | TC-0065 | 2.3.0 | HIL-2 | CPC4100-Q05 | 2026-02-09 10:26:53 | D. Carlson | PASS |   | 230\_30168.log |

… (431 more rows in the original file)

## 06\_T4100-SCR-09\_structural\_coverage\_report.pdf

[Open the file](inputs/06_T4100-SCR-09_structural_coverage_report.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Tillinghast Aerosystems
T4100-SCR-09 Rev A
Page 1
Structural Coverage Report
CPC-4100 OFP 2.3.1
T4100-SCR-09 Rev A, 7 July 2026. Prepared by D. Carlson.
1 Scope
This report gives the structural coverage of the CTL and MON partitions from campaign 2.3.1-FINAL. The tool export is
filed as T4100_coverage_export_2.3.1-FINAL.xlsx and holds each decision, its conditions and the vectors logged.
2 Method
CoverTrace 6.2 was run on target with all test cases that have a PASS verdict. Run set A was made on build 2.3.0 in
February and March 2026, run set B on build 2.3.1 from 18 May to 12 June 2026. For a test case in both sets, only the
vectors from set B are kept. The last test cases of set B were added on 11 and 12 June to complete the campaign.
Condition vectors are logged for both partitions, since the same instrumented build serves both. The MC/DC analysis
was run for CTL only.
3 Statement and decision coverage
Unit
Partition
Statements
Covered
Justified
Decisions
Covered
Justified
Note
ca_filter.c
CTL
88
88
0
11
11
0
sens_valid.c
CTL
231
231
0
15
15
0
mode_logic.c
CTL
294
291
3
15
15
0
J-01
sched_climb.c
CTL
129
129
0
11
11
0
sched_cruise.c
CTL
97
97
0
10
10
0
sched_desc.c
CTL
151
151
0
9
9
0
rate_limit.c
CTL
118
118
0
12
12
0
dp_limit.c
CTL
106
106
0
15
15
0
ofv_cmd.c
CTL
187
187
0
12
12
0
gnd_depress.c
CTL
124
124
0
10
10
0
ditch.c
CTL
71
71
0
7
7
0
chan_out.c
CTL
83
83
0
5
5
0
hi_field.c
CTL
92
14
78
11
2
9
J-03
fact_cal.c
CTL
64
22
42
5
2
3
J-04
mon_sens.c
MON
136
136
0
15
15
0
mon_warn.c
MON
117
117
0
10
10
0
mon_limit.c
MON
84
84
0
10
10
0
chan_sel.c
MON
160
158
2
14
14
0
J-02
chan_health.c
MON
171
171
0
9
9
0
disp_out.c
MON
149
149
0
11
11
0
mon_bit.c
MON
188
188
0
11
11
0
After justification, both partitions stand at 100% statement coverage and 100% decision coverage.
4 MC/DC, CTL
Unit
Multi-condition
decisions
Conditions
Decisions with
MC/DC
Conditions with
MC/DC
Note
ca_filter.c
3
7
3
7
sens_valid.c
6
18
6
18
mode_logic.c
8
26
8
26

--- page 2 of 2 ---
Tillinghast Aerosystems
T4100-SCR-09 Rev A
Page 2
Unit
Multi-condition
decisions
Conditions
Decisions with
MC/DC
Conditions with
MC/DC
Note
sched_climb.c
4
11
4
11
sched_cruise.c
3
7
3
7
sched_desc.c
4
11
4
11
rate_limit.c
4
11
4
11
dp_limit.c
4
12
4
12
ofv_cmd.c
5
15
5
15
gnd_depress.c
4
13
4
13
ditch.c
3
9
3
9
hi_field.c
3
8
-
-
Excluded,
J-03
fact_cal.c
1
3
-
-
Excluded,
J-04
Result: MC/DC achieved for 48 of 48 applicable decisions. chan_out.c has no multi-condition decision.
5 Justified exclusions
No.
Code
Justification
Entered
J-01
mode_logic.c, 3
statements
Defensive code. Default branch of the flight phase switch. The switch
variable is an enumeration written only inside this unit; review of all
six assignments shows that no other value can occur.
D. Carlson, 24 June 2026
J-02
chan_sel.c, 2 statements
Defensive code. Default branch of the channel switch. Same
reasoning as J-01: two assignments, both with literal values.
D. Carlson, 24 June 2026
J-03
hi_field.c, 78 statements,
all decisions after the
entry check
Deactivated code. The unit supports Option H, high-field landing. It
returns on its first lines unless HFM_EN, bit 4 of parameter word 07,
is set. The bit is not set in the parameter file. Analysis DA-02.
D. Carlson, 18 November
2025. Carried forward, 7
July 2026
J-04
fact_cal.c, 42 statements,
all decisions after the
entry check
Deactivated code. The unit supports transducer calibration in the
factory. It returns on its first lines unless FCAL_EN, bit 9 of parameter
word 03, is set and the shop connector is mated. Analysis DA-01,
with the inadvertent activation case in section 3.
D. Carlson, 18 November
2025. Carried forward, 7
July 2026
6 Conclusion
The coverage objectives are met for CTL at Level A and for MON at Level B.
```

## 07\_T4100\_coverage\_export\_2.3.1-FINAL.xlsx

[Open the file](inputs/07_T4100_coverage_export_2.3.1-FINAL.xlsx) · Excel workbook, 38 KB

**Sheet: Units**

| CoverTrace 6.2 export - project T4100, campaign 2.3.1-FINAL, exported 2026-07-06 16:41 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Instrumented units: CTL and MON partitions. Merged from run sets A (build 2.3.0, Feb-Mar 2026) and B (build 2.3.1, May-Jun 2026). Runs with a FAIL verdict are not merged. |   |   |   |   |   |   |   |   |   |
| Unit | Partition | Source rev | Statements | Covered | Justified | Justification | Decisions (all) | Justified decisions | Multi-condition decisions |
| ca\_filter.c | CTL | r6 | 88 | 88 | 0 |   | 11 | 0 | 3 |
| sens\_valid.c | CTL | r7 | 231 | 231 | 0 |   | 15 | 0 | 6 |
| mode\_logic.c | CTL | r8 | 294 | 291 | 3 | J-01 | 15 | 0 | 8 |
| sched\_climb.c | CTL | r17 | 129 | 129 | 0 |   | 11 | 0 | 4 |
| sched\_cruise.c | CTL | r16 | 97 | 97 | 0 |   | 10 | 0 | 3 |
| sched\_desc.c | CTL | r11 | 151 | 151 | 0 |   | 9 | 0 | 4 |
| rate\_limit.c | CTL | r11 | 118 | 118 | 0 |   | 12 | 0 | 4 |
| dp\_limit.c | CTL | r9 | 106 | 106 | 0 |   | 15 | 0 | 4 |
| ofv\_cmd.c | CTL | r21 | 187 | 187 | 0 |   | 12 | 0 | 5 |
| gnd\_depress.c | CTL | r14 | 124 | 124 | 0 |   | 10 | 0 | 4 |
| ditch.c | CTL | r13 | 71 | 71 | 0 |   | 7 | 0 | 3 |
| chan\_out.c | CTL | r18 | 83 | 83 | 0 |   | 5 | 0 | 0 |
| hi\_field.c | CTL | r13 | 92 | 14 | 78 | J-03 | 11 | 9 | 3 |
| fact\_cal.c | CTL | r18 | 64 | 22 | 42 | J-04 | 5 | 3 | 1 |
| mon\_sens.c | MON | r15 | 136 | 136 | 0 |   | 15 | 0 | 4 |
| mon\_warn.c | MON | r6 | 117 | 117 | 0 |   | 10 | 0 | 4 |
| mon\_limit.c | MON | r14 | 84 | 84 | 0 |   | 10 | 0 | 3 |
| chan\_sel.c | MON | r10 | 160 | 158 | 2 | J-02 | 14 | 0 | 4 |
| chan\_health.c | MON | r21 | 171 | 171 | 0 |   | 9 | 0 | 3 |
| disp\_out.c | MON | r6 | 149 | 149 | 0 |   | 11 | 0 | 2 |
| mon\_bit.c | MON | r14 | 188 | 188 | 0 |   | 11 | 0 | 2 |

**Sheet: Decisions**

| Multi-condition decisions. C1 to C5 are the conditions as logged: the value recorded is the value of the text in the cell, before any ! in the expression is applied. All conditions are evaluated and logged on every pass (short-circuit logging off). |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Decision | Partition | Unit | Line | Result | Expression | C1 | C2 | C3 | C4 | C5 | Campaign status |
| CA\_FILTER-D01 | CTL | ca\_filter.c | 52 | filt\_reset | cold\_start \|\| !prev\_valid | cold\_start | prev\_valid |   |   |   | MC/DC achieved |
| CA\_FILTER-D02 | CTL | ca\_filter.c | 63 | filt\_run | g\_cab\_alt\_sts == VALID &amp;&amp; !filt\_hold | g\_cab\_alt\_sts == VALID | filt\_hold |   |   |   | MC/DC achieved |
| CA\_FILTER-D03 | CTL | ca\_filter.c | 89 | filt\_hold\_last | !(g\_cab\_alt\_sts == VALID) &amp;&amp; prev\_valid &amp;&amp; !hold\_expired | g\_cab\_alt\_sts == VALID | prev\_valid | hold\_expired |   |   | MC/DC achieved |
| SENS\_VALID-D01 | CTL | sens\_valid.c | 57 | cab\_rng\_fail | (p\_cab &lt; P\_CAB\_MIN \|\| p\_cab &gt; P\_CAB\_MAX) &amp;&amp; oor\_cnt &gt;= OOR\_N | p\_cab &lt; P\_CAB\_MIN | p\_cab &gt; P\_CAB\_MAX | oor\_cnt &gt;= OOR\_N |   |   | MC/DC achieved |
| SENS\_VALID-D02 | CTL | sens\_valid.c | 83 | adc1\_ok | adc1\_ssm == SSM\_NO &amp;&amp; adc1\_fresh &amp;&amp; !adc1\_par\_err | adc1\_ssm == SSM\_NO | adc1\_fresh | adc1\_par\_err |   |   | MC/DC achieved |
| SENS\_VALID-D03 | CTL | sens\_valid.c | 107 | adc2\_ok | adc2\_ssm == SSM\_NO &amp;&amp; adc2\_fresh &amp;&amp; !adc2\_par\_err | adc2\_ssm == SSM\_NO | adc2\_fresh | adc2\_par\_err |   |   | MC/DC achieved |
| SENS\_VALID-D04 | CTL | sens\_valid.c | 122 | use\_xside | !onside\_ok &amp;&amp; xside\_ok | onside\_ok | xside\_ok |   |   |   | MC/DC achieved |
| SENS\_VALID-D05 | CTL | sens\_valid.c | 138 | land\_elev\_ok | (fms\_elev\_ssm == SSM\_NO &amp;&amp; fms\_elev\_fresh) \|\| man\_elev\_set | fms\_elev\_ssm == SSM\_NO | fms\_elev\_fresh | man\_elev\_set |   |   | MC/DC achieved |
| SENS\_VALID-D06 | CTL | sens\_valid.c | 153 | wow\_vote | (wow\_l &amp;&amp; wow\_r) \|\| (wow\_n &amp;&amp; gnd\_spd &lt; 40) | wow\_l | wow\_r | wow\_n | gnd\_spd &lt; 40 |   | MC/DC achieved |
| MODE\_LOGIC-D01 | CTL | mode\_logic.c | 51 | to\_takeoff | g\_wow &amp;&amp; tla\_l &gt; TLA\_TO &amp;&amp; tla\_r &gt; TLA\_TO | g\_wow | tla\_l &gt; TLA\_TO | tla\_r &gt; TLA\_TO |   |   | MC/DC achieved |
| MODE\_LOGIC-D02 | CTL | mode\_logic.c | 62 | to\_climb | !g\_wow &amp;&amp; vs &gt; VS\_CLB &amp;&amp; !man\_mode | g\_wow | vs &gt; VS\_CLB | man\_mode |   |   | MC/DC achieved |
| MODE\_LOGIC-D03 | CTL | mode\_logic.c | 77 | to\_cruise | (lvl\_tmr &gt; T\_LVL &amp;&amp; vs\_abs &lt; VS\_LVL) \|\| (fms\_crz &amp;&amp; g\_ac\_alt &gt; ALT\_CRZ\_MIN) | lvl\_tmr &gt; T\_LVL | vs\_abs &lt; VS\_LVL | fms\_crz | g\_ac\_alt &gt; ALT\_CRZ\_MIN |   | MC/DC achieved |
| MODE\_LOGIC-D04 | CTL | mode\_logic.c | 108 | to\_descent | vs &lt; VS\_DES &amp;&amp; (des\_tmr &gt; T\_DES \|\| fms\_tod) | vs &lt; VS\_DES | des\_tmr &gt; T\_DES | fms\_tod |   |   | MC/DC achieved |
| MODE\_LOGIC-D05 | CTL | mode\_logic.c | 134 | to\_landing | g\_wow &amp;&amp; !prev\_wow &amp;&amp; ias &lt; V\_LAND | g\_wow | prev\_wow | ias &lt; V\_LAND |   |   | MC/DC achieved |
| MODE\_LOGIC-D06 | CTL | mode\_logic.c | 157 | man\_req | sel\_man \|\| (both\_ch\_fail &amp;&amp; man\_avail) | sel\_man | both\_ch\_fail | man\_avail |   |   | MC/DC achieved |
| MODE\_LOGIC-D07 | CTL | mode\_logic.c | 185 | auto\_ok | g\_cab\_alt\_sts == VALID &amp;&amp; (adc1\_use \|\| adc2\_use) &amp;&amp; !man\_mode | g\_cab\_alt\_sts == VALID | adc1\_use | adc2\_use | man\_mode |   | MC/DC achieved |
| MODE\_LOGIC-D08 | CTL | mode\_logic.c | 216 | hold\_phase | adc\_lost &amp;&amp; !g\_wow &amp;&amp; !hold\_tmr\_exp | adc\_lost | g\_wow | hold\_tmr\_exp |   |   | MC/DC achieved |
| SCHED\_CLIMB-D01 | CTL | sched\_climb.c | 66 | lvl\_hold | vs\_abs &lt; VS\_LVL &amp;&amp; lvl\_tmr &gt; T\_LVL &amp;&amp; !at\_crz\_lvl | vs\_abs &lt; VS\_LVL | lvl\_tmr &gt; T\_LVL | at\_crz\_lvl |   |   | MC/DC achieved |
| SCHED\_CLIMB-D02 | CTL | sched\_climb.c | 77 | ret\_to\_dep | vs &lt; 0 &amp;&amp; g\_ac\_alt &lt; 10000 &amp;&amp; g\_flt\_phase == CLIMB | vs &lt; 0 | g\_ac\_alt &lt; 10000 | g\_flt\_phase == CLIMB |   |   | MC/DC achieved |
| SCHED\_CLIMB-D03 | CTL | sched\_climb.c | 89 | prepress\_on | g\_flt\_phase == TAKEOFF &amp;&amp; !prepress\_done | g\_flt\_phase == TAKEOFF | prepress\_done |   |   |   | MC/DC achieved |
| SCHED\_CLIMB-D04 | CTL | sched\_climb.c | 120 | tgt\_clamp | (g\_cab\_alt\_filt &gt; tgt\_hi &amp;&amp; vs &gt; 0) \|\| tgt &gt; CA\_CRZ\_MAX | g\_cab\_alt\_filt &gt; tgt\_hi | vs &gt; 0 | tgt &gt; CA\_CRZ\_MAX |   |   | MC/DC achieved |
| SCHED\_CRUISE-D01 | CTL | sched\_cruise.c | 55 | resched | (crz\_dev &gt; 500 \|\| fms\_crz\_chg) &amp;&amp; g\_flt\_phase == CRUISE | crz\_dev &gt; 500 | fms\_crz\_chg | g\_flt\_phase == CRUISE |   |   | MC/DC achieved |
| SCHED\_CRUISE-D02 | CTL | sched\_cruise.c | 74 | trim\_up | g\_cab\_alt\_filt &gt; tgt + 50 &amp;&amp; !dp\_pri | g\_cab\_alt\_filt &gt; tgt + 50 | dp\_pri |   |   |   | MC/DC achieved |
| SCHED\_CRUISE-D03 | CTL | sched\_cruise.c | 85 | trim\_dn | g\_cab\_alt\_filt &lt; tgt - 50 &amp;&amp; !dp\_pri | g\_cab\_alt\_filt &lt; tgt - 50 | dp\_pri |   |   |   | MC/DC achieved |
| SCHED\_DESC-D01 | CTL | sched\_desc.c | 52 | recalc | (elev\_chg \|\| fms\_eta\_chg) &amp;&amp; g\_flt\_phase == DESCENT | elev\_chg | fms\_eta\_chg | g\_flt\_phase == DESCENT |   |   | MC/DC achieved |
| SCHED\_DESC-D02 | CTL | sched\_desc.c | 79 | hold\_tgt | elev\_lost \|\| (tgt\_rch &amp;&amp; !g\_hf\_active) | elev\_lost | tgt\_rch | g\_hf\_active |   |   | MC/DC achieved |
| SCHED\_DESC-D03 | CTL | sched\_desc.c | 102 | late\_desc | tgo &lt; TGO\_MIN &amp;&amp; g\_cab\_alt\_filt &gt; g\_land\_elev | tgo &lt; TGO\_MIN | g\_cab\_alt\_filt &gt; g\_land\_elev |   |   |   | MC/DC achieved |
| SCHED\_DESC-D04 | CTL | sched\_desc.c | 113 | rate\_boost | late &amp;&amp; !rate\_lim\_act &amp;&amp; g\_ac\_alt &lt; 15000 | late | rate\_lim\_act | g\_ac\_alt &lt; 15000 |   |   | MC/DC achieved |
| RATE\_LIMIT-D01 | CTL | rate\_limit.c | 66 | lim\_up | rate\_req &gt; K\_RATE\_UP\_MAX &amp;&amp; !dp\_act | rate\_req &gt; K\_RATE\_UP\_MAX | dp\_act |   |   |   | MC/DC achieved |
| RATE\_LIMIT-D02 | CTL | rate\_limit.c | 78 | lim\_dn | rate\_req &lt; -K\_RATE\_DN\_MAX &amp;&amp; !dp\_act | rate\_req &lt; -K\_RATE\_DN\_MAX | dp\_act |   |   |   | MC/DC achieved |
| RATE\_LIMIT-D03 | CTL | rate\_limit.c | 95 | emer\_rate | (dp\_act &amp;&amp; alt\_ok) \|\| (ditch\_act &amp;&amp; in\_air) | dp\_act | alt\_ok | ditch\_act | in\_air |   | MC/DC achieved |
| RATE\_LIMIT-D04 | CTL | rate\_limit.c | 118 | ramp\_on | lim\_chg &amp;&amp; (rate\_req &gt; lim\_prev \|\| rate\_req &lt; lim\_prev\_n) | lim\_chg | rate\_req &gt; lim\_prev | rate\_req &lt; lim\_prev\_n |   |   | MC/DC achieved |
| DP\_LIMIT-D01 | CTL | dp\_limit.c | 69 | dp\_pos\_act | g\_dp &gt; DP\_POS\_MAX &amp;&amp; g\_dp\_sts == VALID | g\_dp &gt; DP\_POS\_MAX | g\_dp\_sts == VALID |   |   |   | MC/DC achieved |
| DP\_LIMIT-D02 | CTL | dp\_limit.c | 95 | dp\_neg\_act | g\_dp &lt; DP\_NEG\_MAX &amp;&amp; g\_dp\_sts == VALID &amp;&amp; !gnd\_mode | g\_dp &lt; DP\_NEG\_MAX | g\_dp\_sts == VALID | gnd\_mode |   |   | MC/DC achieved |
| DP\_LIMIT-D03 | CTL | dp\_limit.c | 107 | dp\_use\_bkup | !(g\_dp\_sts == VALID) &amp;&amp; (adc\_ps\_ok \|\| bkup\_ps\_ok) | g\_dp\_sts == VALID | adc\_ps\_ok | bkup\_ps\_ok |   |   | MC/DC achieved |
| DP\_LIMIT-D04 | CTL | dp\_limit.c | 127 | dp\_release | (g\_dp &lt; DP\_REL &amp;&amp; dp\_pos\_lat) \|\| (g\_dp &gt; DP\_NEG\_REL &amp;&amp; dp\_neg\_lat) | g\_dp &lt; DP\_REL | dp\_pos\_lat | g\_dp &gt; DP\_NEG\_REL | dp\_neg\_lat |   | MC/DC achieved |
| OFV\_CMD-D01 | CTL | ofv\_cmd.c | 65 | cmd\_auto | g\_auto\_sel &amp;&amp; !g\_ditch\_cmd &amp;&amp; !g\_dep\_cmd | g\_auto\_sel | g\_ditch\_cmd | g\_dep\_cmd |   |   | MC/DC achieved |
| OFV\_CMD-D02 | CTL | ofv\_cmd.c | 75 | cmd\_open | g\_dp\_ovr \|\| g\_dep\_cmd \|\| door\_unlk\_gnd | g\_dp\_ovr | g\_dep\_cmd | door\_unlk\_gnd |   |   | MC/DC achieved |
| OFV\_CMD-D03 | CTL | ofv\_cmd.c | 96 | fb\_lost | (!pos\_valid \|\| pos\_stuck) &amp;&amp; g\_auto\_sel | pos\_valid | pos\_stuck | g\_auto\_sel |   |   | MC/DC achieved |
| OFV\_CMD-D04 | CTL | ofv\_cmd.c | 123 | chg\_req | fb\_lost\_tmr &gt; 200 &amp;&amp; stby\_ok &amp;&amp; !xfer\_inh | fb\_lost\_tmr &gt; 200 | stby\_ok | xfer\_inh |   |   | MC/DC achieved |
| OFV\_CMD-D05 | CTL | ofv\_cmd.c | 151 | slew\_lim | (d\_cmd &gt; SLEW\_P \|\| d\_cmd &lt; SLEW\_N) &amp;&amp; !g\_ditch\_cmd | d\_cmd &gt; SLEW\_P | d\_cmd &lt; SLEW\_N | g\_ditch\_cmd |   |   | MC/DC achieved |
| GND\_DEPRESS-D01 | CTL | gnd\_depress.c | 65 | dep\_start | g\_wow &amp;&amp; wow\_tmr &gt; 2000 &amp;&amp; !g\_thr\_adv | g\_wow | wow\_tmr &gt; 2000 | g\_thr\_adv |   |   | MC/DC achieved |
| GND\_DEPRESS-D02 | CTL | gnd\_depress.c | 81 | dep\_stop | g\_thr\_adv \|\| (g\_dp &lt; DP\_RES &amp;&amp; dep\_tmr &gt; T\_DEP\_MIN) | g\_thr\_adv | g\_dp &lt; DP\_RES | dep\_tmr &gt; T\_DEP\_MIN |   |   | MC/DC achieved |
| GND\_DEPRESS-D03 | CTL | gnd\_depress.c | 97 | full\_open | g\_wow &amp;&amp; (land\_tmr &gt; 60000 \|\| door\_unlk) | g\_wow | land\_tmr &gt; 60000 | door\_unlk |   |   | MC/DC achieved |
| GND\_DEPRESS-D04 | CTL | gnd\_depress.c | 124 | dep\_rate\_hi | (g\_cab\_alt\_filt &lt; g\_land\_elev - 100 &amp;&amp; dep\_act) \|\| (door\_unlk &amp;&amp; g\_dp &gt; DP\_RES) | g\_cab\_alt\_filt &lt; g\_land\_elev - 100 | dep\_act | door\_unlk | g\_dp &gt; DP\_RES |   | MC/DC achieved |
| DITCH-D01 | CTL | ditch.c | 64 | ditch\_set | ditch\_sw &amp;&amp; !(g\_dp &gt; 1.0 &amp;&amp; g\_ac\_alt &gt; 15000) | ditch\_sw | g\_dp &gt; 1.0 | g\_ac\_alt &gt; 15000 |   |   | MC/DC achieved |
| DITCH-D02 | CTL | ditch.c | 85 | ditch\_clr | !ditch\_sw &amp;&amp; ditch\_lat | ditch\_sw | ditch\_lat |   |   |   | MC/DC achieved |
| DITCH-D03 | CTL | ditch.c | 98 | ditch\_vote | (sw\_a &amp;&amp; sw\_a\_ok) \|\| (sw\_b &amp;&amp; sw\_b\_ok) | sw\_a | sw\_a\_ok | sw\_b | sw\_b\_ok |   | MC/DC achieved |
| HI\_FIELD-D01 | CTL | hi\_field.c | 61 | hf\_arm | hfm\_en &amp;&amp; g\_land\_elev &gt; 8000 &amp;&amp; g\_flt\_phase == DESCENT | hfm\_en | g\_land\_elev &gt; 8000 | g\_flt\_phase == DESCENT |   |   | Excluded J-03 |
| HI\_FIELD-D02 | CTL | hi\_field.c | 70 | hf\_cancel | g\_hf\_active &amp;&amp; (g\_ac\_alt &gt; 25000 \|\| hfm\_drop) | g\_hf\_active | g\_ac\_alt &gt; 25000 | hfm\_drop |   |   | Excluded J-03 |
| HI\_FIELD-D03 | CTL | hi\_field.c | 80 | hf\_sched\_on | g\_hf\_active &amp;&amp; tgo &lt; HF\_TGO | g\_hf\_active | tgo &lt; HF\_TGO |   |   |   | Excluded J-03 |
| FACT\_CAL-D01 | CTL | fact\_cal.c | 50 | fcal\_go | fcal\_en &amp;&amp; shop\_conn &amp;&amp; g\_wow | fcal\_en | shop\_conn | g\_wow |   |   | Excluded J-04 |
| MON\_SENS-D01 | MON | mon\_sens.c | 64 | src\_own | own\_valid &amp;&amp; !self\_test | own\_valid | self\_test |   |   |   | Decision covered; MC/DC analysis not run |
| MON\_SENS-D02 | MON | mon\_sens.c | 93 | src\_ctl | (!own\_valid \|\| self\_test) &amp;&amp; g\_cab\_alt\_sts == VALID | own\_valid | self\_test | g\_cab\_alt\_sts == VALID |   |   | Decision covered; MC/DC analysis not run |
| MON\_SENS-D03 | MON | mon\_sens.c | 103 | mon\_caut | no\_src &amp;&amp; no\_src\_tmr &gt; 2000 &amp;&amp; !cold\_start | no\_src | no\_src\_tmr &gt; 2000 | cold\_start |   |   | Decision covered; MC/DC analysis not run |
| MON\_SENS-D04 | MON | mon\_sens.c | 123 | own\_fail | st\_cnt &gt;= 3 \|\| (own\_oor &amp;&amp; oor\_tmr &gt; 100) | st\_cnt &gt;= 3 | own\_oor | oor\_tmr &gt; 100 |   |   | Decision covered; MC/DC analysis not run |
| MON\_WARN-D01 | MON | mon\_warn.c | 62 | warn\_set | g\_mon\_cab\_alt &gt; warn\_sp &amp;&amp; warn\_tmr &gt; 1000 &amp;&amp; !gnd\_inh | g\_mon\_cab\_alt &gt; warn\_sp | warn\_tmr &gt; 1000 | gnd\_inh |   |   | Decision covered; MC/DC analysis not run |
| MON\_WARN-D02 | MON | mon\_warn.c | 74 | warn\_clr | g\_mon\_cab\_alt &lt; 9500 \|\| gnd\_inh | g\_mon\_cab\_alt &lt; 9500 | gnd\_inh |   |   |   | Decision covered; MC/DC analysis not run |

… (16 more rows in the original file)

**Sheet: Vectors**

| Decision | Run set | Build | Test case | C1 | C2 | C3 | C4 | C5 | Outcome | Hits |
|---|---|---|---|---|---|---|---|---|---|---|
| SENS\_VALID-D05 | A | 2.3.0 | TC-0002 | T | T | F |   |   | T | 1 |
| SENS\_VALID-D03 | A | 2.3.0 | TC-0003 | T | T | T |   |   | F | 2 |
| SENS\_VALID-D06 | A | 2.3.0 | TC-0005 | T | T | T | T |   | T | 2 |
| SENS\_VALID-D01 | A | 2.3.0 | TC-0005 | T | F | F |   |   | F | 12 |
| SENS\_VALID-D05 | A | 2.3.0 | TC-0005 | F | F | T |   |   | T | 3 |
| SENS\_VALID-D03 | A | 2.3.0 | TC-0006 | T | F | F |   |   | F | 12 |
| MODE\_LOGIC-D07 | A | 2.3.0 | TC-0010 | T | T | T | F |   | T | 1 |
| MODE\_LOGIC-D07 | A | 2.3.0 | TC-0011 | T | T | T | F |   | T | 1 |
| MODE\_LOGIC-D05 | A | 2.3.0 | TC-0011 | F | F | T |   |   | F | 3 |
| MODE\_LOGIC-D05 | A | 2.3.0 | TC-0012 | F | F | T |   |   | F | 1 |
| MODE\_LOGIC-D01 | A | 2.3.0 | TC-0013 | T | T | T |   |   | T | 12 |
| MODE\_LOGIC-D08 | A | 2.3.0 | TC-0013 | F | F | F |   |   | F | 40 |
| DP\_LIMIT-D01 | A | 2.3.0 | TC-0038 | T | F |   |   |   | F | 12 |
| DP\_LIMIT-D03 | A | 2.3.0 | TC-0039 | T | F | T |   |   | F | 1 |
| DP\_LIMIT-D03 | A | 2.3.0 | TC-0041 | F | F | T |   |   | T | 2 |
| SENS\_VALID-D02 | A | 2.3.0 | TC-0042 | T | F | T |   |   | F | 2 |
| DITCH-D01 | A | 2.3.0 | TC-0052 | T | F | F |   |   | T | 118 |
| DITCH-D03 | A | 2.3.0 | TC-0052 | F | T | F | T |   | F | 3 |
| MON\_WARN-D01 | A | 2.3.0 | TC-0062 | F | F | T |   |   | F | 1 |
| MON\_WARN-D01 | A | 2.3.0 | TC-0062 | T | T | T |   |   | F | 3 |
| MON\_WARN-D01 | A | 2.3.0 | TC-0062 | T | T | F |   |   | T | 2 |
| MON\_WARN-D03 | A | 2.3.0 | TC-0062 | T | F | F | T |   | F | 12 |
| MON\_WARN-D01 | A | 2.3.0 | TC-0062 | T | F | T |   |   | F | 1 |
| MON\_SENS-D02 | A | 2.3.0 | TC-0066 | F | T | F |   |   | F | 1 |
| MON\_SENS-D03 | A | 2.3.0 | TC-0068 | F | T | F |   |   | F | 3 |
| MON\_SENS-D03 | A | 2.3.0 | TC-0069 | F | T | T |   |   | F | 2 |
| MON\_WARN-D03 | A | 2.3.0 | TC-0070 | F | T | F | T |   | F | 40 |
| MON\_WARN-D02 | A | 2.3.0 | TC-0070 | T | T |   |   |   | T | 3 |
| MON\_SENS-D03 | A | 2.3.0 | TC-0070 | F | F | T |   |   | F | 1 |
| MON\_WARN-D03 | A | 2.3.0 | TC-0070 | T | F | F | T |   | F | 3 |
| MON\_SENS-D01 | A | 2.3.0 | TC-0071 | T | F |   |   |   | T | 3 |
| MON\_SENS-D04 | A | 2.3.0 | TC-0071 | T | F | T |   |   | T | 12 |
| MON\_WARN-D02 | A | 2.3.0 | TC-0072 | T | F |   |   |   | T | 3 |
| DISP\_OUT-D01 | A | 2.3.0 | TC-0083 | T | T | T |   |   | T | 12 |
| DISP\_OUT-D02 | A | 2.3.0 | TC-0083 | T | T |   |   |   | F | 12 |
| DISP\_OUT-D02 | A | 2.3.0 | TC-0084 | T | F |   |   |   | T | 12 |
| DISP\_OUT-D01 | A | 2.3.0 | TC-0084 | T | F | T |   |   | F | 2 |
| DISP\_OUT-D02 | A | 2.3.0 | TC-0086 | T | F |   |   |   | T | 1 |
| DISP\_OUT-D01 | A | 2.3.0 | TC-0087 | T | T | F |   |   | F | 40 |
| MON\_BIT-D01 | A | 2.3.0 | TC-0088 | F | F | T |   |   | F | 12 |
| MON\_BIT-D01 | A | 2.3.0 | TC-0089 | T | T | T |   |   | F | 40 |
| SENS\_VALID-D06 | A | 2.3.0 | TC-0209 | F | T | F | T |   | F | 118 |
| SENS\_VALID-D02 | A | 2.3.0 | TC-0210 | T | F | F |   |   | F | 12 |
| SENS\_VALID-D06 | A | 2.3.0 | TC-0210 | F | T | T | F |   | F | 3 |
| SENS\_VALID-D01 | A | 2.3.0 | TC-0210 | F | F | T |   |   | F | 3 |
| SENS\_VALID-D02 | A | 2.3.0 | TC-0211 | T | T | F |   |   | T | 12 |
| SENS\_VALID-D04 | A | 2.3.0 | TC-0212 | T | F |   |   |   | F | 118 |
| SENS\_VALID-D03 | A | 2.3.0 | TC-0212 | F | F | F |   |   | F | 40 |
| SENS\_VALID-D02 | A | 2.3.0 | TC-0213 | F | T | T |   |   | F | 3 |
| SENS\_VALID-D01 | A | 2.3.0 | TC-0213 | T | F | T |   |   | T | 2 |
| SENS\_VALID-D02 | A | 2.3.0 | TC-0213 | F | T | F |   |   | F | 2 |
| SENS\_VALID-D02 | A | 2.3.0 | TC-0213 | T | T | T |   |   | F | 1 |
| SENS\_VALID-D01 | A | 2.3.0 | TC-0213 | T | F | F |   |   | F | 118 |
| SENS\_VALID-D01 | A | 2.3.0 | TC-0214 | F | T | T |   |   | T | 1 |
| SENS\_VALID-D06 | A | 2.3.0 | TC-0215 | T | T | F | T |   | T | 3 |
| SENS\_VALID-D06 | A | 2.3.0 | TC-0215 | T | T | F | F |   | T | 118 |
| SENS\_VALID-D06 | A | 2.3.0 | TC-0216 | T | F | F | T |   | F | 12 |
| SENS\_VALID-D04 | A | 2.3.0 | TC-0216 | F | T |   |   |   | T | 118 |
| SENS\_VALID-D03 | A | 2.3.0 | TC-0216 | T | T | F |   |   | T | 40 |

… (507 more rows in the original file)

## 08\_T4100\_PDI\_load\_images.txt

[Open the file](inputs/08_T4100_PDI_load_images.txt) · text, 3 KB

```
TILLINGHAST AEROSYSTEMS                                   CM RELEASE LISTING
CPC-4100 PARAMETER DATA ITEM (PDI) FILES - FOR USE WITH OFP T4100-SW-231
Printed 2026-07-09 14:02 by CM desk (J. Hayes)

FORMAT (from T4100-ICD-07 Rev C)
  Offset 0000-000F  header: 8 ASCII family, 4 ASCII dash number, 2 file rev (ASCII),
                    2 length of data in bytes
  Offset 0010-004F  32 words of 16 bits, word 00 first, most significant byte first.
                    Within a word, bit 0 is the least significant bit.
  CRC-32 (IEEE 802.3) is computed over the whole file, offset 0000 to 004F.

WORD MAP (decimal word numbers)
00 unit family code            01 file format revision         02 aircraft type code
03 factory word                04 power-up delay, ms           05 cold-start BIT window, 0.1 s
06 maximum transfers/flight    07 option word B                08 DP_POS_MAX, 0.01 psid
09 DP warning, 0.001 bar x10   10 |DP_NEG_MAX|, 0.01 psid      11 rate limit up, slfpm
12 rate limit down, slfpm      13 warning setpoint, ft         14 warning clear, ft
15 limit closure, ft           16 limit reset, ft              17 cruise cabin altitude max, ft
18 take-off gate, 0.1 deg      19 full-open delay, s           20 landing elevation max, ft
21 HF warning setpoint max, ft 22 HF climb lead time, min      23 excessive rate, slfpm
24 position miscompare, ms     25 cabin alt miscompare, ft     26 cabin alt miscompare, ms
27 self-test fail count        28 frame stall, ms              29 spare
30 spare                       31 end marker

WORD 03, FACTORY WORD              WORD 07, OPTION WORD B
  bit 0-5   shop test group          bit 0     DUAL_ADC
  bit 6-8   spare                    bit 1     CARGO_HEAT_INTLK
  bit 9     FCAL_EN                  bit 2     SINGLE_PACK_SCHED
  bit 10-15 spare                    bit 3     METRIC_DISPLAY
                                     bit 4     HFM_EN
                                     bit 5     spare
                                     bit 6     DITCH_EN
                                     bit 7     FMS_ELEV_EN
                                     bit 8-15  spare

----------------------------------------------------------------------------
FILE  T4100-PDI-101   Rev B   released 2025-12-04   size 80   CRC-32 07B75118
----------------------------------------------------------------------------
0000  54 34 31 30 30 50 44 49 2D 31 30 31 00 42 00 40
0010  41 00 01 02 00 17 00 24 0B B8 01 68 00 03 00 C1
0020  03 5C 08 65 00 19 01 F4 01 5E 27 10 25 1C 38 A4
0030  34 BC 1E 78 00 DC 00 3C 1F 40 00 00 00 00 07 D0
0040  01 F4 02 58 0B B8 00 03 00 28 00 00 00 00 A5 5A

----------------------------------------------------------------------------
FILE  T4100-PDI-102   Rev A   released 2026-04-22   size 80   CRC-32 4471F756
----------------------------------------------------------------------------
0000  54 34 31 30 30 50 44 49 2D 31 30 32 00 41 00 40
0010  41 00 01 01 00 17 00 24 0B B8 01 68 00 03 00 D1
0020  03 5C 08 65 00 19 01 F4 01 5E 27 10 25 1C 38 A4
0030  34 BC 1E 78 00 DC 00 3C 35 20 36 B0 00 14 07 D0
0040  01 F4 02 58 0B B8 00 03 00 28 00 00 00 00 A5 5A

END OF LISTING
```

## 09\_T4100\_problem\_report\_log.xlsx

[Open the file](inputs/09_T4100_problem_report_log.xlsx) · Excel workbook, 11 KB

**Sheet: PR log**

| T4100 problem report log - status at 2026-07-08. Open reports, and reports from PR-0345 on that are closed. Numbers not shown belong to the ground support software. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PR | Title | Opened | Found in | Item | Description | Class | Safety assessment | Assessed by | Status | Closed in / action |
| PR-0345 | Descent profile steps when ETA changes by one minute | 2025-11-03 | 2.2.4 | sched\_desc.c | Descent profile steps when ETA changes by one minute. | Functional | Corrected before release. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0346 | Pre-pressurisation starts 2 s late on rolling take-off | 2025-11-05 | 2.2.4 | sched\_climb.c | Pre-pressurisation starts 2 s late on rolling take-off. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0347 | ADC 2 parity error counted twice | 2025-11-07 | 2.2.4 | sens\_valid.c | ADC 2 parity error counted twice. | Functional | Not assessed; corrected. | J. Hughes | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0348 | Valve position feedback offset of 0.4 degree at cold soak | 2025-11-10 | 2.2.4 | ofv\_cmd.c | Valve position feedback offset of 0.4 degree at cold soak. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0349 | Cruise target rings by 20 ft after a 2,000 ft step climb | 2025-11-12 | 2.2.4 | sched\_cruise.c | Cruise target rings by 20 ft after a 2,000 ft step climb. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0350 | Label 216 sent at 8 Hz under full bus load | 2025-11-14 | 2.2.4 | disp\_out.c | Label 216 sent at 8 Hz under full bus load. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0351 | Transfer counter not cleared after a diversion landing | 2025-11-17 | 2.2.4 | chan\_sel.c | Transfer counter not cleared after a diversion landing. | Functional | Corrected before release. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0352 | Ditching latch survives a guarded switch reset | 2025-11-19 | 2.2.4 | ditch.c | Ditching latch survives a guarded switch reset. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0353 | Residual differential pressure 0.14 psid at door opening | 2025-11-21 | 2.2.4 | gnd\_depress.c | Residual differential pressure 0.14 psid at door opening. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0354 | Manual selection takes 120 ms in CRUISE | 2025-11-24 | 2.2.4 | mode\_logic.c | Manual selection takes 120 ms in CRUISE. | Functional | Corrected before release. | J. Hughes | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0355 | Warning setpoint constant held in two files | 2025-11-26 | 2.2.4 | mon\_warn.c | Warning setpoint constant held in two files. | Functional | Corrected before release. | J. Hughes | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0356 | Leg counter off by one after aborted take-off | 2025-11-28 | 2.2.4 | mnt\_log.c | Leg counter off by one after aborted take-off. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0357 | Frame counter wraps at 32767 | 2025-12-01 | 2.2.4 | chan\_health.c | Frame counter wraps at 32767. | Functional | Corrected before release. | J. Hughes | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0358 | Lint finding: unused parameter in DpRelease() | 2025-12-04 | 2.2.4 | dp\_limit.c | Lint finding: unused parameter in DpRelease(). | Functional | Corrected before release. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0359 | Comment block refers to removed pressure switch | 2025-12-05 | 2.2.4 | dp\_limit.c | Comment block refers to removed pressure switch. | Functional | Not assessed; corrected. | J. Hughes | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0360 | Landing elevation from FMS ignored for first 10 s | 2025-12-09 | 2.2.4 | sens\_valid.c | Landing elevation from FMS ignored for first 10 s. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0361 | Take-off gate compared with right lever only | 2025-12-11 | 2.2.4 | mode\_logic.c | Take-off gate compared with right lever only. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0362 | Rate display sign inverted below 50 slfpm | 2025-12-12 | 2.2.4 | disp\_out.c | Rate display sign inverted below 50 slfpm. | Functional | Not assessed; corrected. | J. Hughes | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0363 | Self-test count not cleared after a pass | 2025-12-16 | 2.2.4 | mon\_sens.c | Self-test count not cleared after a pass. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0364 | Filter starts from zero after cold start | 2025-12-18 | 2.2.4 | ca\_filter.c | Filter starts from zero after cold start. | Functional | Not assessed; corrected. | J. Hughes | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0365 | SDD figure 5-2 shows five phases, not six | 2025-12-19 | 2.2.4 | SDD | SDD figure 5-2 shows five phases, not six. | Life cycle data | Corrected before release. | B. Olson | Closed | document - Document corrected at next revision. |
| PR-0366 | HLR-042 lamp flash not wanted by customer | 2025-12-23 | 2.2.4 | SRD | HLR-042 lamp flash not wanted by customer. | Life cycle data | Corrected before release. | B. Olson | Closed | document - Document corrected at next revision. |
| PR-0367 | HLR-089 repeat warning duplicated by EICAS | 2025-12-24 | 2.2.4 | SRD | HLR-089 repeat warning duplicated by EICAS. | Life cycle data | Corrected before release. | W. Knight | Closed | document - Document corrected at next revision. |
| PR-0368 | Phase toggles between CLIMB and CRUISE in turbulence | 2025-12-26 | 2.2.4 | mode\_logic.c | Phase toggles between CLIMB and CRUISE in turbulence. | Functional | Corrected before release. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0369 | Record CRC computed over 30 of 32 bytes | 2025-12-30 | 2.2.4 | mnt\_log.c | Record CRC computed over 30 of 32 bytes. | Functional | Corrected before release. | B. Olson | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0370 | Download header shows PDI revision as blank | 2026-01-02 | 2.2.4 | mnt\_dl.c | Download header shows PDI revision as blank. | Functional | Corrected before release. | B. Olson | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0371 | Motor drive enabled 1 frame before channel becomes active | 2026-01-02 | 2.2.4 | chan\_out.c | Motor drive enabled 1 frame before channel becomes active. | Functional | Corrected before release. | J. Hughes | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0372 | Test procedure TP-L024 step 9 uses wrong label | 2026-01-06 | 2.2.4 | Test | Test procedure TP-L024 step 9 uses wrong label. | Life cycle data | Corrected before release. | B. Olson | Closed | document - Document corrected at next revision. |
| PR-0373 | Trace link missing from LLR to HLR-037 | 2026-01-09 | 2.2.4 | SDD | Trace link missing from LLR to HLR-037. | Life cycle data | Corrected before release. | J. Hughes | Closed | document - Document corrected at next revision. |
| PR-0374 | BIT abort leaves actuator test flag set | 2026-01-09 | 2.2.4 | mon\_bit.c | BIT abort leaves actuator test flag set. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0375 | Rate limit ramp twice the specified slope | 2026-01-14 | 2.2.4 | rate\_limit.c | Rate limit ramp twice the specified slope. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0376 | Negative differential relief opens 10 degrees, not 15 | 2026-01-16 | 2.2.4 | dp\_limit.c | Negative differential relief opens 10 degrees, not 15. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0377 | Late descent flag not cleared in hold | 2026-01-16 | 2.2.4 | sched\_desc.c | Late descent flag not cleared in hold. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0378 | Rate limit not applied in first second after TAKEOFF | 2026-01-21 | 2.2.4 | rate\_limit.c | Rate limit not applied in first second after TAKEOFF. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.0 - Corrected; review held and test repeated. |
| PR-0379 | Descent target offset sign wrong for field below sea level | 2026-01-23 | 2.2.4 | sched\_desc.c | Descent target offset sign wrong for field below sea level. | Functional | Not assessed; corrected. | W. Knight | Closed | 2.3.0 - Code corrected and unit test repeated. |
| PR-0382 | Filter resolution 10 ft causes 50 slfpm display jitter | 2026-02-04 | 2.3.0 | ca\_filter.c | Filter resolution 10 ft causes 50 slfpm display jitter. | Functional | Not assessed; corrected. | J. Hughes | Closed | 2.3.1 - CR-121: filter output now resolved to 1 ft. |
| PR-0385 | Schedule overshoot of 90 ft on fast climb | 2026-02-04 | 2.3.0 | ca\_filter.c | Schedule overshoot of 90 ft on fast climb. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.1 - CR-121: filter time constant reduced to 0.4 s. |
| PR-0388 | CTL worst-case frame time 9.31 ms against 9.00 ms (HLR-026) | 2026-02-05 | 2.3.0 | ofv\_cmd.c | CTL worst-case frame time 9.31 ms against 9.00 ms (HLR-026). | Functional | Not assessed; corrected. | J. Hughes | Closed | 2.3.1 - CR-118: limit closure function moved to MON. |
| PR-0391 | Cabin descent rate 450 slfpm above customer limit | 2026-02-05 | 2.3.0 | rate\_limit.c | Cabin descent rate 450 slfpm above customer limit. | Functional | Corrected before release. | W. Knight | Closed | 2.3.1 - CR-123: K\_RATE\_DN\_MAX reduced to 350 slfpm. |
| PR-0394 | Valve command resolution 0.2 degree near closed stop | 2026-02-06 | 2.3.0 | ofv\_cmd.c | Valve command resolution 0.2 degree near closed stop. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.1 - Corrected; review held and test repeated. |
| PR-0398 | Wrong table number in rationale of HLR-016 | 2026-03-05 | 2.3.0 | SRD | The rationale text of HLR-016 cites Table 4-2. The schedule is in Table 4-1. Requirement text is correct. | Life cycle data | None. No effect on code or tests. | W. Knight | Open |   |
| PR-0402 | Drive status read-back one frame late | 2026-03-06 | 2.3.0 | chan\_out.c | Drive status read-back one frame late. | Functional | Not assessed; corrected. | B. Olson | Closed | 2.3.1 - Corrected; review held and test repeated. |
| PR-0412 | Cabin altitude status stays VALID while value is frozen after supply transfer | 2026-03-11 | 2.3.0 | sens\_valid.c | Seen on HIL-2 endurance run 30466. When the 28 VDC essential bus is transferred (seen at 60 to 120 ms), the CTL transducer re-initialises. Until it does, sens\_valid.c repeats the last cabin altitude in g\_cab\_alt\_raw and leaves g\_cab\_alt\_sts at VALID. Longest time seen 90 s. Control recovers without … | Functional | No safety effect. Cabin altitude warning and limiting do not depend on this value: MON has its own transducer and will warn the crew. Schedule error during the freeze is bounded by the rate limit. Defer to 2.4.0. | W. Knight | Open |   |
| PR-0419 | Fault record UTC wrong across midnight | 2026-03-12 | 2.3.0 | mnt\_log.c | A fault that opens before 24:00 UTC and closes after it is stored with the opening date on both stamps. See TC-0092. | Functional | None. Maintenance data only; ground crew can read the correct order from the record index. Defer to 2.4.0. | J. Hughes | Open |   |
| PR-0421 | Erase accepted after a download that was aborted at the last block | 2026-03-12 | 2.3.0 | mnt\_dl.c | If the download is stopped during the final block the log is marked as downloaded and can be erased. See TC-0102. | Functional | None in flight. Loss of maintenance history is possible. Download procedure in the CMM asks for a file check before erase. Defer to 2.4.0. | J. Hughes | Open |   |
| PR-0426 | Two review checklists signed after the SDD was placed under control | 2026-03-12 | 2.3.0 | SDD | Checklists for SDD Rev G sections 5 and 6 were signed three days after the baseline date. Reviews had been held; only the signatures were late. Both sections were reviewed again at Rev H. | Process | None. No content finding was open at signature. | M. Espinoza | Open |   |
| PR-0431 | Active channel not alternated after a touch-and-go | 2026-03-13 | 2.3.0 | chan\_sel.c | Weight on wheels for less than 4 s is not counted as a landing, so the same channel stays active for the next leg. See TC-0079. | Functional | No safety effect. Alternation only evens out wear; both channels are tested at power-up. Defer to 2.4.0. | B. Olson | Open |   |
| PR-0437 | MON uses CTL cabin altitude while its own transducer is in self-test | 2026-03-18 | 2.3.0 | mon\_sens.c | Found by code reading. On a MON warm restart the MON transducer runs a self-test that takes 75 s. During that time mon\_sens.c (decision src\_ctl) loads g\_mon\_cab\_alt from g\_cab\_alt\_raw if g\_cab\_alt\_sts is VALID. No caution is posted because a source is available. | Functional | No safety effect. The substituted value is used only when CTL declares it VALID. If it were wrong CTL would declare it INVALID and CAB PRESS MON would be posted within 2 s. Defer to 2.4.0. | B. Olson | Open |   |
| PR-0444 | Fault code 31 reported in place of 30 for valve motor open circuit | 2026-03-19 | 2.3.0 | mon\_bit.c | Codes 30 (open circuit) and 31 (short circuit) are exchanged in the BIT map. See TC-0090. | Functional | None in flight. Both codes lead to the same CMM task and the same unit removal. Defer to 2.4.0. | B. Olson | Open |   |
| PR-0448 | Continuous BIT pass takes 10 min 38 s | 2026-03-19 | 2.3.0 | mon\_bit.c | HLR-109 asks for a complete pass at least every 10 minutes. Measured 10 min 38 s at worst load. See TC-0091. | Functional | No safety effect. Latent memory fault exposure in the SSA is taken as one flight hour, so the measured time is well inside it. Defer to 2.4.0. | B. Olson | Open |   |

## 10\_T4100-CIA-231\_RevB\_change\_impact\_analysis.docx

[Open the file](inputs/10_T4100-CIA-231_RevB_change_impact_analysis.docx) · Word document, 39 KB

**Change Impact Analysis: build 2.3.0 to build 2.3.1**

| **Document**  | **Rev** | **Date**     | **Prepared by** | **Checked by** |
|---------------|---------|--------------|-----------------|----------------|
| T4100-CIA-231 | B       | 30 June 2026 | W. Knight       | D. Carlson     |

#### 1 Purpose

This analysis lists the changes between builds 2.3.0 and 2.3.1, states what they affect, and sets the tests to be repeated. Rev A was issued on 14 April 2026 to plan the work. Rev B adds the measured timing and the test counts.

#### 2 Changes

| **Change** | **Approved**  | **Description**                                                                                                                                                                                                                                                                                | **Reason**                                                                   |
|------------|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| CR-118     | 7 April 2026  | Cabin altitude limit closure (HLR-071 to HLR-076) moved from ofv_cmd.c in CTL to a new unit, mon_limit.c, in MON. mon_limit.c writes g_limit_close. chan_out.c removes motor drive on it. chan_health.c and chan_sel.c hold off miscompare and transfer while it is set. mnt_log.c records it. | CTL frame time (PR-0388). The function takes 0.90 ms in the worst-case path. |
| CR-121     | 7 April 2026  | ca_filter.c: time constant of the cabin altitude filter reduced from 1.0 s to 0.4 s; output resolved to 1 ft (was 10 ft).                                                                                                                                                                      | PR-0382, PR-0385                                                             |
| CR-123     | 14 April 2026 | cpc_const.h: K_RATE_DN_MAX reduced from 450 to 350 slfpm.                                                                                                                                                                                                                                      | Brantwood request BAC-2217; PR-0391                                          |

PR-0394 (ofv_cmd.c) and PR-0402 (chan_out.c) were corrected while those units were open.

#### 3 Units

| **Unit**      | **Partition** | **Source changed** | **Rebuilt with changed constant** |
|---------------|---------------|--------------------|-----------------------------------|
| ca_filter.c   | CTL           | Yes                | No                                |
| sched_desc.c  | CTL           | No                 | Yes                               |
| rate_limit.c  | CTL           | No                 | Yes                               |
| ofv_cmd.c     | CTL           | Yes                | No                                |
| chan_out.c    | CTL           | Yes                | No                                |
| mon_limit.c   | MON           | New                | No                                |
| chan_sel.c    | MON           | Yes                | No                                |
| chan_health.c | MON           | Yes                | No                                |
| mnt_log.c     | MNT           | Yes                | No                                |

The source of all other units is unchanged.

#### 4 Effect on plans, requirements and level

HLR-006 and HLR-007 (CR-121) and HLR-021 and HLR-028 (CR-123) were revised. HLR-071 to HLR-076 keep their text; only the Partition attribute has changed. The PSAC software levels stay as they are: CTL Level A, MON Level B, MNT Level D. No plan needs revision.

mon_limit.c was coded and reviewed to the MON process. Its low-level tests are new.

#### 5 Effect on test evidence

The name, type, units and update rate of each global item are unchanged, apart from the new item g_limit_close. Units that read those items are therefore not affected. The rule used to select tests is:

- a test case is repeated on 2.3.1 if one or more of its units under test appears in section 3;

- every other test case keeps its 2.3.0 result.

|                                               | **Test cases** |
|-----------------------------------------------|----------------|
| Repeated, or run for the first time, on 2.3.1 | 163            |
| 2.3.0 result kept                             | 191            |
| Total                                         | 354            |

The 163 include 9 test cases, TC-0439 to TC-0447, added on 11 and 12 June to complete the coverage campaign.

#### 6 Timing

| **Partition** | **Frame** | **2.3.0** | **2.3.1** | **Limit** |
|---------------|-----------|-----------|-----------|-----------|
| CTL           | 10 ms     | 9.31 ms   | 8.41 ms   | 9.00 ms   |
| MON           | 20 ms     | 11.24 ms  | 12.16 ms  | 17.00 ms  |
| MNT           | 100 ms    | 31.8 ms   | 31.9 ms   | 85.0 ms   |

Measured on target Q03 on 10 June 2026 over the worst-case path set, caches on, interrupts at maximum rate.

## 11\_T4100-VR-06\_review\_record\_index.xlsx

[Open the file](inputs/11_T4100-VR-06_review_record_index.xlsx) · Excel workbook, 17 KB

**Sheet: Review records**

| T4100-VR-06 - Index of review and analysis records, OFP 2.3.1 (extract: DO-178C Annex A Tables A-3, A-4, A-5, A-7) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Record | Date held | Item | Item rev | Partition | Objective | Subject | Author of item | Reviewer / analyst | Findings raised | Findings open | Result |
| RR-1180 | 2025-10-06 | disp\_out.c | r6 | MON | A-5/4 | Code conforms to standards | B. Olson | W. Knight | 3 | 0 | Accepted |
| RR-1181 | 2025-10-06 | mon\_bit.c | r14 | MON | A-5/4 | Code conforms to standards | B. Olson | J. Hughes | 0 | 0 | Accepted |
| RR-1182 | 2025-10-08 | mode\_logic.c | r8 | CTL | A-5/2 | Code complies with architecture | J. Hughes | B. Olson | 0 | 0 | Accepted |
| RR-1183 | 2025-10-08 | fact\_cal.c | r18 | CTL | A-5/1 | Code complies with LLR | J. Hughes | D. Carlson | 1 | 0 | Accepted |
| RR-1184 | 2025-10-09 | disp\_out.c | r6 | MON | A-5/1 | Code complies with LLR | B. Olson | W. Knight | 1 | 0 | Accepted |
| RR-1185 | 2025-10-14 | sched\_cruise.c | r16 | CTL | A-5/6 | Code accurate and consistent | W. Knight | J. West | 0 | 0 | Accepted |
| RR-1186 | 2025-10-14 | ditch.c | r13 | CTL | A-5/2 | Code complies with architecture | W. Knight | B. Olson | 0 | 0 | Accepted |
| RR-1187 | 2025-10-15 | sched\_cruise.c | r16 | CTL | A-5/2 | Code complies with architecture | W. Knight | J. West | 0 | 0 | Accepted |
| RR-1188 | 2025-10-15 | mon\_sens.c | r15 | MON | A-5/3 | Code verifiable | B. Olson | J. West | 0 | 0 | Accepted |
| RR-1189 | 2025-10-16 | gnd\_depress.c | r14 | CTL | A-5/1 | Code complies with LLR | J. Hughes | J. West | 3 | 0 | Accepted |
| RR-1190 | 2025-10-17 | SRD T4100-SRD-01 | J | CTL | A-3/3 | HLR compatible with target computer | J. West | J. Hughes | 0 | 0 | Accepted |
| RR-1191 | 2025-10-17 | SDD T4100-SDD-02 | H | CTL | A-4/11 | Architecture verifiable | W. Knight | W. Knight | 0 | 0 | Accepted |
| RR-1192 | 2025-10-17 | fact\_cal.c | r18 | CTL | A-5/4 | Code conforms to standards | J. Hughes | B. Olson | 5 | 0 | Accepted |
| RR-1193 | 2025-10-20 | SDD T4100-SDD-02 | H | CTL | A-4/12 | Architecture conforms to standards | W. Knight | J. Hughes | 1 | 0 | Accepted |
| RR-1194 | 2025-10-20 | mon\_sens.c | r15 | MON | A-5/1 | Code complies with LLR | B. Olson | J. Hughes | 2 | 0 | Accepted |
| RR-1195 | 2025-10-20 | SRD T4100-SRD-01 | J | MNT | A-3/2 | HLR accurate and consistent | J. Hughes | J. Hughes | 2 | 0 | Accepted |
| RR-1196 | 2025-10-21 | SDD T4100-SDD-02 | H | CTL | A-4/1 | LLR comply with HLR | W. Knight | J. West | 5 | 0 | Accepted |
| RR-1197 | 2025-10-21 | ditch.c | r13 | CTL | A-5/3 | Code verifiable | W. Knight | D. Carlson | 1 | 0 | Accepted |
| RR-1198 | 2025-10-22 | mon\_sens.c | r15 | MON | A-5/4 | Code conforms to standards | B. Olson | D. Carlson | 1 | 0 | Accepted |
| RR-1199 | 2025-10-22 | mon\_bit.c | r14 | MON | A-5/3 | Code verifiable | B. Olson | W. Knight | 5 | 0 | Accepted |
| RR-1200 | 2025-10-23 | disp\_out.c | r6 | MON | A-5/3 | Code verifiable | B. Olson | B. Olson | 3 | 0 | Accepted |
| RR-1201 | 2025-10-23 | mon\_bit.c | r14 | MON | A-5/6 | Code accurate and consistent | B. Olson | B. Olson | 3 | 0 | Accepted |
| RR-1202 | 2025-10-29 | fact\_cal.c | r18 | CTL | A-5/3 | Code verifiable | J. Hughes | J. Hughes | 1 | 0 | Accepted |
| RR-1203 | 2025-10-29 | SRD T4100-SRD-01 | J | MON | A-3/1 | HLR comply with system requirements | B. Olson | J. West | 3 | 0 | Accepted |
| RR-1204 | 2025-10-30 | hi\_field.c | r13 | CTL | A-5/6 | Code accurate and consistent | W. Knight | J. Hughes | 0 | 0 | Accepted |
| RR-1205 | 2025-10-31 | dp\_limit.c | r9 | CTL | A-5/6 | Code accurate and consistent | W. Knight | J. Hughes | 1 | 0 | Accepted |
| RR-1206 | 2025-11-03 | sched\_climb.c | r17 | CTL | A-5/5 | Code traceable to LLR | W. Knight | J. West | 1 | 0 | Accepted |
| RR-1207 | 2025-11-03 | gnd\_depress.c | r14 | CTL | A-5/4 | Code conforms to standards | J. Hughes | B. Olson | 2 | 0 | Accepted |
| RR-1208 | 2025-11-04 | SDD T4100-SDD-02 | H | CTL | A-4/8 | Architecture compatible with HLR | W. Knight | D. Carlson | 2 | 0 | Accepted |
| RR-1209 | 2025-11-04 | mon\_bit.c | r14 | MON | A-5/2 | Code complies with architecture | B. Olson | B. Olson | 3 | 0 | Accepted |
| RR-1210 | 2025-11-05 | disp\_out.c | r6 | MON | A-5/6 | Code accurate and consistent | B. Olson | B. Olson | 1 | 0 | Accepted |
| RR-1211 | 2025-11-06 | SRD T4100-SRD-01 | J | MON | A-3/6 | HLR traceable to system requirements | B. Olson | B. Olson | 2 | 0 | Accepted |
| RR-1212 | 2025-11-07 | SDD T4100-SDD-02 | H | CTL | A-4/5 | LLR conform to standards | W. Knight | D. Carlson | 1 | 0 | Accepted |
| RR-1213 | 2025-11-11 | gnd\_depress.c | r14 | CTL | A-5/2 | Code complies with architecture | J. Hughes | B. Olson | 1 | 0 | Accepted |
| RR-1214 | 2025-11-12 | SRD T4100-SRD-01 | J | MNT | A-3/6 | HLR traceable to system requirements | J. Hughes | J. Hughes | 2 | 0 | Accepted |
| RR-1215 | 2025-11-13 | SRD T4100-SRD-01 | J | CTL | A-3/1 | HLR comply with system requirements | J. West | B. Olson | 1 | 0 | Accepted |
| RR-1216 | 2025-11-14 | SRD T4100-SRD-01 | J | CTL | A-3/5 | HLR conform to standards | J. West | B. Olson | 0 | 0 | Accepted |
| RR-1217 | 2025-11-17 | SRD T4100-SRD-01 | J | CTL | A-3/6 | HLR traceable to system requirements | J. West | W. Knight | 2 | 0 | Accepted |
| RR-1218 | 2025-11-17 | PDI T4100-PDI-101 | B | PDI | A-5/9 | PDI file verified | B. Olson | W. Knight | 0 | 0 | Accepted |
| RR-1219 | 2025-11-18 | mode\_logic.c | r8 | CTL | A-5/3 | Code verifiable | J. Hughes | B. Olson | 1 | 0 | Accepted |
| RR-1220 | 2025-11-18 | mode\_logic.c | r8 | CTL | A-5/5 | Code traceable to LLR | J. Hughes | J. West | 5 | 0 | Accepted |
| RR-1221 | 2025-11-19 | ditch.c | r13 | CTL | A-5/4 | Code conforms to standards | W. Knight | W. Knight | 1 | 0 | Accepted |
| RR-1222 | 2025-11-19 | hi\_field.c | r13 | CTL | A-5/3 | Code verifiable | W. Knight | W. Knight | 1 | 0 | Accepted |
| RR-1223 | 2025-11-19 | SRD T4100-SRD-01 | J | MON | A-3/3 | HLR compatible with target computer | B. Olson | W. Knight | 5 | 0 | Accepted |
| RR-1224 | 2025-11-20 | SDD T4100-SDD-02 | H | CTL | A-4/3 | LLR compatible with target computer | W. Knight | W. Knight | 1 | 0 | Accepted |
| RR-1225 | 2025-11-21 | SDD T4100-SDD-02 | H | CTL | A-4/10 | Architecture compatible with target computer | W. Knight | W. Knight | 0 | 0 | Accepted |
| RR-1226 | 2025-11-21 | sched\_climb.c | r17 | CTL | A-5/2 | Code complies with architecture | W. Knight | J. Hughes | 5 | 0 | Accepted |
| RR-1227 | 2025-11-21 | PDI T4100-PDI-101 | B | PDI | A-5/8 | PDI file correct and complete | B. Olson | J. West | 0 | 0 | Accepted |
| RR-1228 | 2025-11-24 | ditch.c | r13 | CTL | A-5/5 | Code traceable to LLR | W. Knight | B. Olson | 1 | 0 | Accepted |
| RR-1229 | 2025-11-25 | sens\_valid.c | r7 | CTL | A-5/6 | Code accurate and consistent | W. Knight | J. Hughes | 1 | 0 | Accepted |
| RR-1230 | 2025-11-25 | sched\_cruise.c | r16 | CTL | A-5/4 | Code conforms to standards | W. Knight | B. Olson | 0 | 0 | Accepted |
| RR-1231 | 2025-11-25 | mon\_warn.c | r6 | MON | A-5/4 | Code conforms to standards | D. Carlson | J. West | 0 | 0 | Accepted |
| RR-1232 | 2025-11-26 | SDD T4100-SDD-02 | H | CTL | A-4/9 | Architecture consistent | W. Knight | J. West | 1 | 0 | Accepted |
| RR-1233 | 2025-11-26 | mon\_bit.c | r14 | MON | A-5/5 | Code traceable to LLR | B. Olson | B. Olson | 3 | 0 | Accepted |
| RR-1234 | 2025-11-28 | hi\_field.c | r13 | CTL | A-5/2 | Code complies with architecture | W. Knight | J. Hughes | 3 | 0 | Accepted |
| RR-1235 | 2025-12-02 | SDD T4100-SDD-02 | H | CTL | A-4/6 | LLR traceable to HLR | W. Knight | W. Knight | 3 | 0 | Accepted |
| RR-1236 | 2025-12-03 | mon\_warn.c | r6 | MON | A-5/3 | Code verifiable | D. Carlson | J. West | 3 | 0 | Accepted |
| RR-1237 | 2025-12-04 | dp\_limit.c | r9 | CTL | A-5/4 | Code conforms to standards | W. Knight | W. Knight | 0 | 0 | Accepted |

… (135 more rows in the original file)

## 12\_T4100\_estimating\_rates\_and\_capacity.xlsx

[Open the file](inputs/12_T4100_estimating_rates_and_capacity.xlsx) · Excel workbook, 8 KB

**Sheet: Rates**

| Verification estimating rates, Flight Controls and Environmental business unit, FY26 issue 3 |   |   |   |
|---|---|---|---|
| Staff hours are for independent verification staff. Rig hours are for either HIL rig. Rates include writing, review and rework. |   |   |   |
| Activity | Per | Staff h | Rig h |
| Re-run an existing automated test case and review the result | test case | 0.6 | 0.5 |
| Write and run a new HLR test case | HLR | 14 | 2 |
| Write and run a new LLR test case, normal range | LLR | 8 | 1 |
| Write and run a new LLR robustness test case | LLR | 5 | 0.75 |
| Write and run requirements-based tests to close one MC/DC residual | decision | 9 | 1 |
| Review or re-review of one item against one objective, with record | record | 5 | 0 |
| Source to object code analysis | unit | 16 | 0 |
| Data and control coupling analysis | partition | 30 | 0 |
| Worst-case execution time measurement and analysis | partition | 24 | 6 |
| Deactivated code analysis, with inadvertent activation case | unit | 20 | 1 |
| Tool operational requirements update and TQL-5 re-qualification | tool | 60 | 0 |
| PSAC revision, internal preparation and review | revision | 24 | 0 |
| Change impact analysis, configuration index and SAS update for one release | release | 30 | 0 |
| Stack usage analysis | partition | 8 | 1 |

**Sheet: Capacity**

| Hours open for T4100 after other commitments, as agreed at the resource meeting of 2026-07-09. Work can start Monday 2026-07-20. |   |   |   |
|---|---|---|---|
| Week commencing | Staff h | Rig h | Note |
| 2026-07-20 | 150 | 24 |   |
| 2026-07-27 | 180 | 32 |   |
| 2026-08-03 | 180 | 32 |   |
| 2026-08-10 | 180 | 16 | HIL-2 away for calibration 12 to 14 Aug |
| 2026-08-17 | 180 | 32 |   |
| 2026-08-24 | 180 | 32 |   |
| 2026-08-31 | 180 | 32 |   |
| 2026-09-07 | 144 | 24 | Labor Day |

**Sheet: Elapsed times**

| Item | Working days | Note |
|---|---|---|
| Software change confined to one unit, up to code review complete | 4 | Development staff; not drawn from the hours on the Capacity sheet |
| Software change that moves a function between partitions, up to code review complete | 15 | Development staff |
| Build, load and configuration index release | 2 | After code review complete |
| Absolve tool qualification kit at TQL-4 from the tool vendor | 70 | Vendor quotation VQ-2207, from date of order |
| Software conformity review and SAS signature | 3 | Starts when all verification is complete |
