# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CorvidRTOS\_7\_known\_issues.pdf

[Open the file](inputs/CorvidRTOS_7_known_issues.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
CE-KI-7 issue 22
Page 1
CorvidRTOS 7.x Known Issues
Corvid Embedded. Document CE-KI-7, issue 22, January 16, 2026. Current release: 7.3.6.
An issue applies when the version is in the range shown and the condition is met. Ranges are inclusive.
Configuration names are as in rtos_cfg.h.
CR-7-003
Ready list corrupted if a task deletes itself inside a critical section
Versions
7.0.0 to 7.0.2
Condition
All
Description
Call to task_delete(NULL) with interrupts masked leaves a stale list entry.
Workaround
None
Fixed in
7.0.3
CR-7-008
Tick count late after long sleep
Versions
7.0.0 to 7.3.6
Condition
CFG_TICKLESS_IDLE = 1
Description
Up to one tick is lost on each wake from deep sleep.
Workaround
Resynchronize from RTC
Fixed in
Open
CR-7-012
Core 1 may run a suspended task
Versions
7.1.0 to 7.3.1
Condition
CFG_SMP = 1
Description
Suspend request is not seen by the second core until its next tick.
Workaround
Pin the task to core 0
Fixed in
7.3.2
CR-7-015
timer_reset from an interrupt returns success when queue is full
Versions
7.0.0 to 7.2.3
Condition
CFG_SOFTWARE_TIMERS = 1
Description
Return code is wrong. The timer is not reset.
Workaround
Check queue space first
Fixed in
7.2.4
CR-7-019
Stream buffer trigger level ignored after reset
Versions
7.2.0 to 7.3.4
Condition
CFG_STREAM_BUFFERS = 1
Description
Reader wakes on first byte.
Workaround
Set the level again after reset
Fixed in
7.3.5

--- page 2 of 3 ---
CE-KI-7 issue 22
Page 2
CR-7-022
Secure context not restored
Versions
7.1.0 to 7.3.4
Condition
Cortex-M33 port with TrustZone
Description
First non-secure call after a context switch can fault.
Workaround
None
Fixed in
7.3.5
CR-7-024
Event group bits cleared twice
Versions
7.0.0 to 7.3.3
Condition
CFG_EVENT_GROUPS = 1
Description
A waiter with clear-on-exit can clear a bit set after it was released.
Workaround
Use one waiter per bit
Fixed in
7.3.4
CR-7-027
Priority not restored after mutex timeout
Versions
7.1.0 to 7.3.3
Condition
All
Description
A task holding a mutex keeps the inherited priority when the waiting task times out.
Workaround
Restore priority in the caller
Fixed in
7.3.4
CR-7-030
heap_merge leaks 8 bytes per free
Versions
7.2.2 to 7.3.4
Condition
CFG_DYNAMIC_ALLOC = 1
Description
Adjacent blocks are joined without recovering the header.
Workaround
Static allocation
Fixed in
7.3.5
CR-7-031
Software timer does not expire if tick counter wraps while it is running
Versions
7.0.0 to 7.3.4
Condition
CFG_SOFTWARE_TIMERS = 1
Description
A timer armed before the tick counter wraps, with its expiry after the wrap, is put on the overflow list. If
the timer task is blocked at the wrap, the lists are not exchanged and the timer does not expire. No
error is returned. Timers armed after the wrap are normal.
Workaround
Restart before the wrap, or poll a hardware timer for critical timeouts
Fixed in
7.3.5

--- page 3 of 3 ---
CE-KI-7 issue 22
Page 3
CR-7-035
Trace macro gives compiler warning
Versions
7.3.3 to 7.3.4
Condition
Trace enabled
Description
Unused variable warning only.
Workaround
None needed
Fixed in
7.3.5
CR-7-039
FPU registers lost on first interrupt
Versions
7.0.0 to 7.3.2
Condition
Cortex-M4F port, CFG_FPU_LAZY_STACKING = 1
Description
S16 to S31 are not saved if the first interrupt arrives before the first task switch.
Workaround
Turn lazy stacking off
Fixed in
7.3.3
CR-7-044
Queue high-water mark shows 65535
Versions
7.2.0 to 7.3.4
Condition
CFG_QUEUE_STATS = 1
Description
Count goes below zero when a queue is read from an interrupt while empty. Reported figure only.
Queue contents and order are not affected.
Workaround
Ignore values above queue length
Fixed in
7.3.5
CR-7-047
Task notify value lost on abort
Versions
7.3.3 to 7.3.5
Condition
All
Description
Introduced in 7.3.3. Value is cleared when a delay is aborted.
Workaround
Read the value before abort
Fixed in
7.3.6
CR-7-051
MPU stack guard misplaced
Versions
7.3.0 to 7.3.4
Condition
CFG_MPU = 1 and a task stack size that is not a power of two
Description
Guard region is rounded down and may sit inside the stack.
Workaround
Use power-of-two stack sizes
Fixed in
7.3.5
```

## QP-714\_known\_defect\_database.docx

[Open the file](inputs/QP-714_known_defect_database.docx) · Word document, 38 KB

#### 1. Purpose

The Known Defect Database (KDB) holds every known defect in Stono products in one place. It replaces looking in Bugzilla, Jira, the V&V lab log and the complaint file separately. Those stay as the original records and are not edited.

#### 2. Who does what

| Role                     | Person              | Part                                                   |
|--------------------------|---------------------|--------------------------------------------------------|
| QA Manager               | Keisha Lockhart     | Owns this procedure and approves each issue of the KDB |
| QA Analyst               | Alan Nichols        | Keeps the KDB                                          |
| Risk Review Board (RRB)  | Ngozi Holmes, chair | Decides whether a defect can stay in a release         |
| Complaints               | Samuel Austin       | Complaint file, reports to FDA, field actions          |
| Firmware                 | Benjamin Fields     | Pump fixes                                             |
| Library Manager and Link | David Moretti       | Library Manager and Link fixes                         |

#### 3. What counts as one record

- One KDB record for each separate defect, meaning each separate cause.

- A source record can point to more than one KDB record, and a KDB record can have many source records.

- Every source record is accounted for, including ones that turn out not to be a product defect.

- Applicable known issues in third-party software are recorded like our own.

#### 4. Fields

| Field              | Content                                                                                   |
|--------------------|-------------------------------------------------------------------------------------------|
| KDB ID             | KDB-0001 onward. Never reused.                                                            |
| Title              | What goes wrong, in plain words                                                           |
| Product, component | Pump, Library Manager or Link, then component                                             |
| Sources            | All source IDs: KST, BZ, LF, CMP, CR                                                      |
| How found          | Test, field complaint, vendor notice or review                                            |
| First seen         | Earliest version known to have it                                                         |
| Cause              | Known cause, or 'not known'                                                               |
| Class              | A to D, section 5                                                                         |
| Status             | Unresolved, Resolved or Not a product defect, for the release named at the top of the KDB |
| Fixed in           | Version and commit, if resolved                                                           |
| Effect             | What the user sees and what could happen to the patient                                   |
| Workaround         | If there is one                                                                           |
| Basis              | Why the status and class are what they are                                                |

#### 5. Class

Class is the worst harm that could reasonably follow.

| Class | Meaning                                            |
|-------|----------------------------------------------------|
| A     | Could contribute to death or serious injury        |
| B     | Could contribute to injury that is not serious     |
| C     | No injury. Delay, extra work or loss of a function |
| D     | Appearance or convenience only                     |

#### 6. Defects left in a release

Class C and D defects may stay in a release with a written reason in the KDB. Class A and B defects may stay only with a recorded RRB decision. The RRB meets on the second and fourth Thursday of the month. Extra meetings can be called by the QA Manager.

#### 7. Source severity scales

Jira: S1 is worst, S4 least. Bugzilla: blocker, critical, major, normal, minor, trivial; enhancement is a request. The lab log has its own key on its first sheet.

## RM-K4-002\_hazard\_analysis\_extract.xlsx

[Open the file](inputs/RM-K4-002_hazard_analysis_extract.xlsx) · Excel workbook, 7 KB

**Sheet: K4 hazards**

| RM-K4-002 Hazard analysis, Kestrel K4, rev 9 (extract: software-related rows) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Owner: Ngozi Holmes. Class as in QP-714 section 5. |   |   |   |   |   |   |
| ID | Hazard | How it arises | Harm | Class | Risk controls | Notes |
| H-01 | Over-delivery | Rate higher than programmed | Overdose | A | RC-01 motor encoder check; RC-02 independent rate monitor | Monitor trips at +10% averaged over 2 min |
| H-02 | Under-delivery | Rate lower than programmed | Loss of therapy | A | RC-01; RC-02 |   |
| H-03 | Wrong dose programmed | User reads or keys the wrong number | Overdose or underdose | A | RC-05 hard limits; RC-06 soft limits with prompt; RC-07 confirm screen | Hard limits can be several times the usual dose for drugs titrated to effect |
| H-04 | Wrong patient data used | Weight, age group or ID from another patient | Overdose or underdose | A | RC-07 confirm screen; RC-08 New Patient clears all patient data | RC-07 shows the weight that was entered |
| H-05 | Bolus on occlusion release | Pressure stored in syringe and line released to patient | Hemodynamic instability, worst in neonates on vasoactive drugs | A | RC-11 occlusion limit; RC-12 motor back-off before restart | RC-12 is the only control on released volume |
| H-06 | Occlusion not detected | Line blocked, no flow | Loss of therapy | A | RC-11; RC-21; RC-22 |   |
| H-07 | Alarm not noticed | End of infusion, occlusion or clamp open and staff not alerted | Loss of critical therapy | A | RC-21 audible alarm at set volume; RC-22 red alarm banner on display | Either RC-21 or RC-22 is taken to be enough to alert staff. K4 has no separate alarm lamp. |
| H-08 | Battery runs out | Pump stops in transport | Loss of therapy | A | RC-25 Low Battery alarm (voltage) 30 min before shutdown; RC-26 runtime estimate | RC-25 does not use the estimate |
| H-09 | Old drug library in use | Limits out of date | Wrong limit applied | B | RC-30 'Library out of date' message; RC-31 library change is all or nothing |   |
| H-10 | Wrong library published | Entry missing or wrong in library | Wrong limit applied | B | RC-32 pharmacist approves on screen; RC-33 file check on export | Printed report is a convenience copy, not the approval record |
| H-11 | Volume infused wrong | Total used in fluid balance charting | Fluid overload or under-replacement in small patients | B | RC-35 total reset on New Patient or therapy change |   |
| H-12 | Unauthorized change | Visitor or patient alters settings | Overdose | A | RC-40 panel lock |   |
| H-13 | Wrong time on records | Event times misread in chart or investigation | None direct; extra work | C | RC-42 elapsed time used for all delivery |   |
| H-14 | Screen or keys unavailable | User cannot reach menus | Delay | C | RC-44 hard keys for Start, Stop, Silence |   |
| H-15 | Pump restarts during use | Delivery stops | Loss of critical therapy | A | RC-46 restart alarm; RC-47 resume prompt |   |

## VV\_lab\_findings\_log.xlsx

[Open the file](inputs/VV_lab_findings_log.xlsx) · Excel workbook, 12 KB

**Sheet: Key**

| V&amp;V lab findings log |   |
|---|---|
| Kept by | Evelyn Freeman |
| Covers | Kestrel K4 pump and Library Manager, January 2024 on |
| Severity | Meaning |
| 5 | Wrong delivery or no alarm |
| 4 | Safety feature not working as specified |
| 3 | Function fails, workaround exists |
| 2 | Wrong information, no action needed |
| 1 | Appearance |
| Ticket | Blank means no ticket was raised |
| Build | What the 'About' screen showed when the test was run |

**Sheet: Findings**

| Finding | Date | Build | Test case | What was seen | Sev | How often | Ticket | Outcome |
|---|---|---|---|---|---|---|---|---|
| LF-0041 | 2024-01-04 | 4.1.0-dev.208 | TC-ALM-010 | Occlusion limit 525 after Standby, was 300 | 5 | always | BZ#1149 | In Bugzilla |
| LF-0045 | 2024-01-22 | 4.1.0-dev.221 | TC-LM-012 | Library export error on name with typographic apostrophe | 3 | always | BZ#1169 | In Bugzilla |
| LF-0050 | 2024-03-18 | 4.1.0-rc2 | TC-UI-022 | 00 key registers a third zero on quick press | 5 | 7 of 50 | BZ#1203 | In Bugzilla |
| LF-0052 | 2025-02-17 | 4.2.0-dev.402 | TC-PMP-044 | Rate 2.0 set during bolus, resumed at 1.2 | 5 | always | KST-119 | Ticket raised |
| LF-0056 | 2025-03-04 | 4.2.0-dev.418 | TC-PMP-003 | Flow error 6.2% at 1 mL/h, limit 3% | 4 | 3 of 3 |   | Balance BAL-04 out of calibration. Repeated on BAL-02: 0.9%. Lab equipment, not pump. |
| LF-0058 | 2025-04-14 | 4.2.0-dev.455 | TC-ALM-018 | Clamp-open alarm 4 to 12 s, limit 3 s | 4 | 9 of 10 | KST-147 | Ticket raised |
| LF-0065 | 2025-05-29 | 4.2.0-dev.503 | TC-LIB-028 | Rev label R14 after loading R15 | 3 | always | KST-160 | Known |
| LF-0070 | 2025-07-21 | 4.2.0-dev.566 | TC-LM-033 | European CSV: 0,5 imported as 5 | 5 | always | KST-180 | Ticket raised |
| LF-0078 | 2025-08-12 | 4.2.0-dev.597 | TC-UI-080 | Lock released with key combination, no code | 4 | always | KST-194 | Ticket raised |
| LF-0084 | 2025-08-20 | 4.2.0-dev.607 | TC-ALM-027 | 1 mL syringe: 5 false plunger alarms in 1 h | 3 | 5 per h | KST-200 | Ticket raised |
| LF-0087 | 2025-08-22 | 4.2.0-dev.611 | TC-PMP-118 | 0.41 mL released on unclamping at 0.3 mL/h. Spec max 0.1. | 5 | 5 of 5 | KST-205 | Ticket raised |
| LF-0093 | 2025-09-15 | 4.2.0-dev.640 | TC-PMP-052 | After 25 h Standby, time remaining 24 h short | 4 | always | KST-211 | Ticket raised |
| LF-0099 | 2025-10-24 | 4.2.0-dev.688 | TC-LIB-014 | Soft limit prompt missing on numeric entry | 4 | always | KST-237 | Ticket raised |
| LF-0103 | 2025-11-04 | 4.2.0-dev.693 | TC-UI-055 | Scanned ID 00418822 stored as 418822 | 4 | always | KST-238 | Ticket raised |
| LF-0108 | 2025-11-18 | 4.2.0-dev.699 | TC-UI-090 | ES locale, alarm settings page: 3 labels truncated. Alarm messages themselves are complete. | 1 | always | KST-252 | Ticket raised |
| LF-0110 | 2025-11-24 | 4.2.0-dev.702 | TC-LIB-030 | Download stuck at 99%, recovered on restart | 3 | 3 of 120 | KST-254 | Ticket raised |
| LF-0113 | 2025-12-08 | 4.2.0-rc1 | TC-UI-030 | Auto script cannot find OK button | 2 | always |   | Script had 4.1 screen coordinates. Corrected in suite 4.2-r2, passes. Test script fault. |
| LF-0117 | 2025-12-09 | 4.2.0-rc1 | TC-ALM-022 | After pack swap, occlusion alarm measured 46 dB(A) at 1 m; setting 7 should be 68 +/- 3. Banner displayed normally. | 3 | 6 of 6 | KST-159 | Known, see ticket. Not blocking per B. Fields. |
| LF-0120 | 2025-12-10 | 4.2.0-rc1 | TC-UI-011 | Brightness 9 and 10 measure the same (410 cd/m2). Steps 1 to 8 fine. | 1 | always |   | Backlight table has the same value twice. No ticket raised. |
| LF-0128 | 2025-12-10 | 4.2.0-rc1 | TC-UI-013 | Key click Off not applied until power cycle | 1 | always |   | Old one, in Bugzilla. No ticket raised. |
| LF-0135 | 2025-12-12 | 4.2.0-rc1 | TC-LM-031 | App closed without message on import of merged-cell sheet. Library file checksum unchanged after. | 3 | always | KST-264 | Ticket raised |
| LF-0140 | 2026-01-19 | 4.2.0-rc1 | TC-LM-055 | 120-entry library, printed report has 119 | 3 | always | KST-270 | Ticket raised |
| LF-0144 | 2026-01-28 | 4.2.0-rc2 | TC-SVC-008 | Service diagnostics page: 'alarm queue peak 65535' on a queue with 16 slots. Looks nonsense. Alarms all delivered. | 2 | 3 of 5 |   | B. Fields: it's the number the RTOS gives us, nothing uses it. No ticket raised. |
| LF-0150 | 2026-01-29 | 4.2.0-rc2 | TC-UI-061 | Formatting: Infusion Summary prints values below 1 with no zero ahead of the point (.08 mcg/kg/min). | 1 | always |   | Cosmetic. No ticket raised. |
| LF-0151 | 2026-01-30 | 4.2.0-rc2 | TC-LIB-017 | Typed entry prompts correctly. Holding arrow key past soft max: no prompt. Hard max respected. | 4 | 8 of 8 | KST-272 | Ticket raised |
| LF-0155 | 2026-02-02 | 4.2.0-rc2 | TC-ALM-035 | Audio pause did not end after 120 s following WLAN reconnect. Stayed silent 9 min until key press. | 5 | 4 of 10 | KST-274 | Ticket raised |
| LF-0156 | 2026-02-03 | 4.2.0-rc2 | TC-UI-040 | Dose rate for second patient looked high vs. hand calculation, weight box empty. Went via Quick Start. | 2 | 1 of 2 |   | Second try used full programming and was correct. Put down to tester entry. No ticket. |
| LF-0162 | 2026-02-03 | 4.2.0-rc2 | TC-PMP-044 | Rate change during bolus lost | 5 | 2 of 2 |   | Pump SN K4-00871 still had 4.1.1 on it. Loaded rc2, 10 of 10 good. Set-up error. |
| LF-0169 | 2026-02-04 | 4.2.0-rc2 | TC-UI-072 | Menu and History soft keys dead after 9.5 h run. Hard keys OK. Pack out and in clears it. | 3 | 2 of 3 | KST-209 | Known |
| LF-0174 | 2026-03-02 | 4.2.0-rc3 | TC-PMP-071 | VI reads 12.6 mL at the start of a new drug (previous therapy's total). Changed therapy from menu. | 3 | 4 of 4 |   | Asked M. Santos, says VI ticket is closed. To discuss. |

**Sheet: 4.2 retest**

| Ticket | Test case | Build | Date | Runs | Fails | Result | Notes |
|---|---|---|---|---|---|---|---|
| KST-237 | TC-LIB-014 | 4.2.0-rc1 | 2025-12-10 | 12 | 0 | Pass | Typed entry |
| KST-129 | TC-NET-004 | 4.2.0-rc1 | 2025-12-11 | 5 | 0 | Pass |   |
| KST-162 | TC-PWR-009 | 4.2.0-rc1 | 2025-12-11 | 5 | 0 | Pass | 5 packs, 8 to 34 months |
| KST-267 | TC-ALM-031 | 4.2.0-rc2 | 2026-01-29 | 10 | 0 | Pass |   |
| KST-119 | TC-PMP-044 | 4.2.0-rc2 | 2026-02-03 | 10 | 0 | Pass | After reload, see findings log |
| KST-270 | TC-LM-055 | 4.3.0-dev+nightly.0211 | 2026-02-11 | 3 | 0 | Pass | 40, 80, 120 entries |
| KST-205 | TC-PMP-118 | 4.3.0-dev+nightly.0211 | 2026-02-11 | 10 | 0 | Pass | Max 0.06 mL at 0.3 mL/h. Lab pump had nightly on it. |
| KST-153 | TC-PMP-070 | 4.2.0-rc2 | 2026-02-20 | 10 | 0 | Pass | Prime case only. Therapy change has no test case yet. |
| KST-147 | TC-ALM-018 | 4.2.0-rc3 | 2026-03-02 | 20 | 0 | Pass |   |
| KST-180 | TC-LM-033 | 4.2.0-rc3 | 2026-03-02 | 6 | 0 | Pass |   |
| KST-106 | TC-LOG-006 | 4.2.0-rc3 | 2026-03-02 | 50 | 0 | Pass |   |
| KST-117 | TC-PWR-012 | 4.2.0-rc3 | 2026-03-02 | 3 | 0 | Pass |   |
| KST-238 | TC-UI-055 | 4.2.0-rc3 | 2026-03-02 | 20 | 0 | Pass |   |
| KST-194 | TC-UI-080 | 4.2.0-rc3 | 2026-03-02 | 10 | 0 | Pass |   |
| KST-274 | TC-ALM-035 | 4.2.0-rc3 | 2026-03-03 | 60 | 0 | Pass | WLAN dropped and restored each run |
| KST-254 | TC-LIB-030 | 4.2.0-rc3 | 2026-03-03 | 20 | 0 | Pass | No hang |
| KST-158 | TC-OS-011 | 4.2.0-rc3 | 2026-03-03 | 200 | 0 | Pass |   |
| KST-200 | TC-ALM-027 | 4.2.0-rc3 | 2026-03-04 | 4 | 0 | Pass | 4 x 1 h, no false alarms |
| KST-160 | TC-LIB-028 | 4.2.0-rc3 | 2026-03-04 | 5 | 0 | Pass |   |
| KST-169 | TC-LM-040 | 4.2.0-rc3 | 2026-03-04 | 10 | 0 | Pass |   |
| KST-107 | TC-PMP-050 | 4.2.0-rc3 | 2026-03-04 | 3 | 0 | Pass |   |
| KST-211 | TC-PMP-052 | 4.2.0-rc3 | 2026-03-04 | 3 | 0 | Pass |   |
| BZ#1274 | TC-PMP-061 | 4.2.0-rc3 | 2026-03-04 | 30 | 0 | Pass | Confirm greyed out until reading settles |
| BZ#1107 | TC-ALM-004 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1149 | TC-ALM-010 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1214 | TC-ALM-014 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1193 | TC-LM-003 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1169 | TC-LM-012 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1171 | TC-LM-014 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1110 | TC-PMP-020 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1256 | TC-PWR-006 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1113 | TC-UI-009 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1121 | TC-UI-018 | 4.2.0-rc3 | 2026-03-05 | 5 | 0 | Pass | Regression suite |
| BZ#1203 | TC-UI-022 | 4.2.0-rc3 | 2026-03-05 | 200 | 0 | Pass | Regression suite |
| KST-245 | TC-LOG-012 |   |   |   |   | Not run | Waiting for a build with it in |

## bugzilla\_archive\_2023-2024.csv

[Open the file](inputs/bugzilla_archive_2023-2024.csv) · CSV table, 6 KB

| bug\_id | opendate | bug\_status | resolution | bug\_severity | component | version | target\_milestone | reporter | short\_desc | comments |
|---|---|---|---|---|---|---|---|---|---|---|
| 1107 | 2023-08-15 | RESOLVED | FIXED | major | Alarms | 4.0.0 | 4.1.0 | evelyn.freeman | Near-end alert accepts 0 minutes | 0 min turns the alert off with no warning.<br>-- Minh Santos 2023-09-12: minimum is now 1. |
| 1110 | 2023-09-13 | RESOLVED | FIXED | normal | Infusion control | 4.0.0 | 4.1.0 | alan.nichols | Dose truncated not rounded | 0.0996 shows as 0.09.<br>-- Minh Santos 2023-10-03: fixed. |
| 1113 | 2023-10-10 | RESOLVED | FIXED | trivial | Display | 4.0.0 | 4.1.0 | alan.nichols | Syringe brand list goes back to A | Open brand list, pick, reopen, back at top.<br>-- Minh Santos 2023-10-24: keeps position. |
| 1121 | 2023-10-31 | RESOLVED | FIXED | critical | Display | 4.0.0 | 4.1.0 | evelyn.freeman | Freeze on long PIN | Nine digits in biomed PIN box locks the pump.<br>-- Minh Santos 2023-11-15: buffer length. Fixed. |
| 1124 | 2023-11-02 | RESOLVED | DUPLICATE | critical | Display | 4.0.0 | --- | samuel.austin | Biomed menu hangs pump | Happened at a customer demo after a long PIN.<br>-- Minh Santos 2023-11-03: duplicate of BZ#1121. |
| 1131 | 2023-11-07 | RESOLVED | WONTFIX | minor | Logging | 4.0.0 | --- | samuel.austin | Clock does not go back for daylight saving | Pump stays on summer time until someone sets it.<br>-- Benjamin Fields 2023-11-09: no time zone data on the pump. In the manual. WONTFIX. |
| 1138 | 2023-12-05 | RESOLVED | WONTFIX | enhancement | Display | 4.0.0 | --- | samuel.austin | Remind user to check pole clamp | A site asked for a pop-up at start.<br>-- Keisha Lockhart 2023-12-07: new feature, sent to product management. |
| 1149 | 2023-12-19 | RESOLVED | FIXED | critical | Alarms | 4.0.0 | 4.1.0 | evelyn.freeman | Occlusion limit back to default after Standby | Set 300 mmHg, Standby, resume, limit is 525.<br>-- Minh Santos 2024-01-18: fixed. |
| 1155 | 2024-01-09 | RESOLVED | DUPLICATE | major | Alarms | 4.0.0 | --- | samuel.austin | Pressure setting not kept | Site says occlusion pressure setting does not stick when they use Standby.<br>-- Benjamin Fields 2024-01-10: duplicate of BZ#1149. |
| 1169 | 2024-01-23 | RESOLVED | FIXED | normal | Library Manager | LM 3.0 | 4.1.0 | david.moretti | Export fails with curly apostrophe | St. John’s-type names break the export.<br>-- David Moretti 2024-02-06: UTF-8 throughout. |
| 1171 | 2024-02-08 | RESOLVED | FIXED | major | Library Manager | LM 3.0 | 4.1.0 | evelyn.freeman | Same drug and concentration can be entered twice | Different limits on each.<br>-- David Moretti 2024-02-27: blocked on save. |
| 1184 | 2024-02-13 | RESOLVED | LATER | trivial | Display | 4.1.0-rc1 | --- | alan.nichols | History scrolls back to top by itself | Scroll down in History. When a new event is logged the list jumps to the newest.<br>-- Minh Santos 2024-02-14: list is rebuilt on every event. LATER. |
| 1193 | 2024-02-29 | RESOLVED | FIXED | minor | Library Manager | LM 3.0 | 4.1.0 | alan.nichols | Locked out after good login | Failed tries add up across days.<br>-- David Moretti 2024-03-12: reset on success. |
| 1203 | 2024-03-19 | RESOLVED | FIXED | critical | Display | 4.1.0-rc2 | 4.1.0 | evelyn.freeman | 00 key gives 000 | Fast press on 00 enters three zeros.<br>-- Minh Santos 2024-04-02: debounce fixed. |
| 1206 | 2024-03-21 | RESOLVED | LATER | minor | Display | 4.1.0-rc2 | --- | evelyn.freeman | No alarm banner in Night display until a key is pressed | With Night display on, trigger any high priority alarm. Event is logged and audio sounds but red banner is not drawn. First key press wakes the screen and the banner appears.<br>-- Minh Santos 2024-03-26: compositor skips the overlay layer when the panel is in low-power refresh. Not trivial.<br>-- … |
| 1214 | 2024-04-04 | RESOLVED | FIXED | critical | Alarms | 4.1.0-rc3 | 4.1.0 | evelyn.freeman | Low Battery silence does not end | Should sound again after 120 s.<br>-- Minh Santos 2024-04-16: fixed. |
| 1217 | 2024-04-09 | RESOLVED | DUPLICATE | major | Alarms | 4.1.0-rc3 | --- | keisha.lockhart | Battery alarm quiet after Silence | Silenced once, never came back until shutdown.<br>-- Minh Santos 2024-04-09: duplicate of BZ#1214. |
| 1227 | 2024-05-14 | RESOLVED | WONTFIX | trivial | Display | 4.1.0 | --- | alan.nichols | Infusion Summary: '.5' instead of '0.5' | Rates under 1 show as .5 mL/h on the Infusion Summary screen. Programming screen is right (0.5).<br>-- Minh Santos 2024-05-15: column is five characters wide, the leading zero was dropped on purpose to fit 4 significant digits.<br>-- Benjamin Fields 2024-05-15: cosmetic. WONTFIX. |
| 1233 | 2024-06-04 | RESOLVED | LATER | enhancement | Library Manager | LM 3.0 | --- | david.moretti | Save library as PDF/A | Pharmacy wants an archive format.<br>-- David Moretti 2024-06-05: request, product list. |
| 1245 | 2024-06-11 | RESOLVED | LATER | trivial | Alarms | 4.1.0 | --- | evelyn.freeman | Key click stays on after switching off | Settings &gt; Key Click &gt; Off. Still clicks until the next restart. Alarm sounds not affected.<br>-- Minh Santos 2024-06-12: flag read at start only. LATER. |
| 1256 | 2024-06-25 | RESOLVED | FIXED | minor | Power | 4.1.0 | 4.1.1 | samuel.austin | Transport mode screen stays bright | Should dim to save battery.<br>-- Minh Santos 2024-07-09: fixed, in 4.1.1. |
| 1263 | 2024-07-16 | RESOLVED | LATER | normal | Motor control | 4.1.0 | --- | alan.nichols | Prime volume shows up in volume infused | Prime 1.5 mL, start infusion. VI starts at 1.5.<br>-- Benjamin Fields 2024-07-18: LATER, needs a separate counter. |
| 1274 | 2024-08-08 | NEW |   | major | Infusion control | 4.1.0 | --- | evelyn.freeman | Syringe Confirm active before plunger sensor settles | Press Confirm within about a second of loading. Pump takes the previous plunger position and the volume is wrong. |
| 1279 | 2024-08-20 | RESOLVED | LATER | normal | Motor control | 4.1.0 | --- | evelyn.freeman | Small bolus when line unclamped at low rate | At 0.3 mL/h, clamp the line, wait for occlusion alarm, unclamp. Catch cup picks up about 0.4 mL at once. At 5 mL/h the plunger backs off first and bolus is under 0.05.<br>-- Benjamin Fields 2024-08-28: need a rig with better resolution. LATER. |
| 1292 | 2024-09-05 | NEW |   | normal | Power | 4.1.0 | --- | samuel.austin | Time remaining too high on old battery packs | Packs over two years old: gauge says 1:10, really about 0:35. Low Battery alarm itself comes at the right voltage, 30 min before shutdown. |
| 1295 | 2024-09-17 | NEW |   | normal | Logging | 4.1.1 | --- | samuel.austin | Alarm log order wrong | Two alarms in one second are listed the wrong way round. |

## complaints\_extract\_2025-2026.xlsx

[Open the file](inputs/complaints_extract_2025-2026.xlsx) · Excel workbook, 9 KB

**Sheet: Complaints**

| Complaint extract, Kestrel K4 and Link, received 01/01/2025 to 02/28/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prepared by Samuel Austin, 03/05/2026. Patient details removed. Times are site local. |   |   |   |   |   |   |
| Complaint | Received | Site | Version | What the site told us | Log download | Outcome |
| CMP-25-001 | 2025-01-06 | Edisto Valley Hospital | 4.1.1 | Pump gave a rate about three times what pharmacy had worked out. Caught at the double check. Previous patient was a bigger child. | uptime 31.8 h; NEW\_PATIENT 09:12; QUICKSTART 09:13; weight\_src=cache 14.2 kg; current patient 4.6 kg | Escalated. KST-108. Letter sent with 4.1.2. |
| CMP-25-003 | 2025-01-13 | Port Royal Sound Hospital | 4.1.1 | Could not get pump out of Standby, had to power off. | uptime 51.5 h; STANDBY set 24:00; START x4 ignored | Known, fixed in 4.1.2. |
| CMP-25-008 | 2025-01-20 | Ashepoo Memorial Hospital | 4.1.1 | Screen flickers when unplugged. | uptime 6.4 h; on battery; backlight 2 | Forwarded to engineering. |
| CMP-25-014 | 2025-03-10 | Ashepoo Memorial Hospital | 4.1.1 | All pumps an hour behind this morning. | uptime 402.2 h; clock 06:10, site time 07:10 | Clock-setting steps sent. |
| CMP-25-017 | 2025-03-31 | Palmetto Ridge Regional | 4.1.2 | Pump still going after Infusion Complete. | uptime 33.0 h; EOI 16:02:10; KVO 0.1 mL/h to 16:40 | Explained KVO. |
| CMP-25-019 | 2025-04-07 | St. Brendan's Women &amp; Infants | 4.1.1 | Night nurse heard the alarm from the station but could not tell which pump of three it was, no red on any of the screens. Touched each one in turn. | uptime 212.4 h; occlusion event logged 02:18:40; audio\_level=8 (set 8); display\_mode=NIGHT | Alarm sounded per spec. Closed, no device fault. |
| CMP-25-025 | 2025-05-12 | Saluda Forks Medical Center | 4.1.2 | Pump froze and the screen went white. | uptime 71.9 h; impact sensor 14 g at 09:55; display link lost 09:55 | Dropped. Display connector cracked. Repaired. |
| CMP-25-029 | 2025-05-27 | Ashepoo Memorial Hospital | 4.1.2 | Pharmacy says half the pumps still have the old library. | uptime 88.6 h; LIB\_ACTIVE=R31; label R30 | Library was current, label wrong. KST-160. |
| CMP-25-033 | 2025-06-02 | Palmetto Ridge Regional | 4.1.2 | Said over an hour left, then Low Battery alarm ten minutes into the CT trip. Plugged in at CT. | uptime 3.1 h on battery; gauge 68 min at 10:20; LOW\_BATT event 10:31; AC on 10:44 | Pack 31 months old. Pack replaced. |
| CMP-25-039 | 2025-06-16 | Cooper Basin Medical Center | 4.1.2 | Stop key sticks. | uptime 160.3 h; STOP held 00:02:11 | Dried sugar solution under keypad. Keypad replaced. |
| CMP-25-043 | 2025-07-01 | Palmetto Ridge Regional | 4.1.2 | Icon says connected when the unit's Wi-Fi was down. | uptime 118.9 h; WLAN\_DOWN 13:40:02; icon change 13:41:29 | Forwarded to engineering. |
| CMP-25-045 | 2025-07-28 | Cooper Basin Medical Center | 4.1.2 | Milrinone syringe found empty at 02:15, no alarm heard or on screen. Screen still said INFUSING. Pump lives on the same bed space and stays plugged in. | power\_on 2025-06-03 07:41:10; infusion start 2025-07-22 18:50; EOI due 2025-07-23 00:52; no EOI event in log; audio\_level=7 (set 7); display\_mode=DAY | Full functional test passed. Unable to duplicate. Returned to service. |
| CMP-25-048 | 2025-07-28 | Palmetto Ridge Regional | Link 2.6 | Infusion records missing in the chart after the EHR was down overnight. | queue\_depth max 5000; dropped 412 | KST-182. Site re-entered by hand. |
| CMP-25-050 | 2025-08-04 | Harbison Children's Hospital | 4.1.2 | Short blood pressure spike when a kinked line was straightened, norepinephrine at 0.4 mL/h. Settled in minutes. | uptime 66.0 h; occlusion event 11:02:15; resumed 11:03:40; rate 0.4 mL/h | Occlusion alarm worked. Possible line bolus, forwarded to engineering. |
| CMP-25-052 | 2025-08-11 | Harbison Children's Hospital | 4.1.2 | No alarm at end of fentanyl infusion, infant became agitated, re-sedated. Biomed pulled the pump and downloaded it next morning. | uptime at download 1201.6 h; infusion started 12.5 h before download; EOI due 8.2 h before download; no EOI event in log; audio\_level=6 (set 6) | Functional test passed, 4 infusions to completion. Unable to duplicate. Returned to service. |
| CMP-25-058 | 2025-08-18 | Harbison Children's Hospital | 4.1.2 | Plunger alarm over and over with 1 mL syringe, nothing wrong with the syringe. | uptime 19.2 h; PLUNGER x7 in 60 min; syringe 1 mL | Forwarded to engineering. |
| CMP-25-063 | 2025-09-01 | Cooper Basin Medical Center | 4.1.2 | Menu button won't work after a long run, has to be restarted. | uptime 26.3 h; touch\_y max reported 431 of 480 | Restart advised, works. |
| CMP-25-068 | 2025-09-08 | St. Brendan's Women &amp; Infants | 4.1.2 | Nuisance plunger alarms in NICU. | uptime 97.5 h; PLUNGER x4 in 60 min; syringe 1 mL | Same as CMP-25-058. |
| CMP-25-071 | 2025-09-15 | Port Royal Sound Hospital | 4.1.2 | Transport team says alarm 'hardly there' after they changed the battery in the elevator lobby. Screen showed the alarm fine, that's how they noticed. | power\_on 2025-09-12 14:07 (pack change); occlusion event 14:31; audio\_level=1 (set 7); display\_mode=DAY | Volume re-set on site, OK since. No patient effect. Trend only. |
| CMP-25-077 | 2025-10-06 | Edisto Valley Hospital | 4.1.2 | Infusion finished 20% early. | uptime 12.7 h; syringe selected brand 3, 20 mL; syringe returned is brand 1, 20 mL | Wrong brand picked by user and confirmed. Pump accurate with right brand. Training. |
| CMP-25-082 | 2025-10-20 | Saluda Forks Medical Center | 4.1.2 | Two pumps out of sixty did not take the new library, stopped at 99%. Restarted, fine. | uptime 340.7 h; LIB\_DL start 08:00:02; 99% 08:01:15; no LIB\_DL end; LIB\_OUTDATED shown | Advised restart and repeat. |
| CMP-25-086 | 2025-11-10 | Edisto Valley Hospital | 4.1.2 | Risk manager says our exported log does not match the chart by five hours. | export header 'Time'; first row 2025-11-04T19:22:07; on-screen history 14:22 | Explained UTC to site. KST-245. |
| CMP-25-091 | 2025-12-02 | St. Brendan's Women &amp; Infants | 4.1.2 | Baby came up from delivery on battery, pack changed on arrival. Dobutamine finished in the night and no one was alerted. Found at 04:20 when the monitor went off. Baby recovered with fluids and restart. | power\_on 2025-11-18 21:40; EOI event logged 2025-11-19 03:05:12; acknowledged 04:20:33; audio\_level=1 (set 7); display\_mode=NIGHT | Alarm present in log so pump alarmed. User education offered. Added to KST-188 with the other missed-alarm reports. |
| CMP-25-095 | 2025-12-15 | Saluda Forks Medical Center | 4.1.2 | Pump will not stop beeping near the end of the syringe once you change the rate. | uptime 14.0 h; NEAR\_END 15:10:00, 15:10:10, 15:10:20 ... | Forwarded to engineering. |
| CMP-26-003 | 2026-01-05 | Cooper Basin Medical Center | 4.1.2 | Second one from this unit. End of infusion came and went with nothing. Dopamine. Pressure dropped before anyone saw it, restarted on a new pump, recovered. | infusion start up=4288310 s; EOI due up=4296950 s; stop key up=4298421 s; no EOI event in log; audio\_level=7 (set 7); display\_mode=DAY | Functional test passed. Unable to duplicate. Added to KST-188. |
| CMP-26-005 | 2026-02-09 | Port Royal Sound Hospital | 4.1.2 | Runs on battery even when plugged in. | uptime 2.2 h; AC\_LOST x14 | Mains lead crushed. Lead replaced. |

## git\_log\_main\_since\_branch.txt

[Open the file](inputs/git_log_main_since_branch.txt) · text, 4 KB

```
$ git log --name-only 754195c661..main

commit 5502135cfca5fab7160e3067481d30d8594e945c
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Mar 3 09:26:42 2026 -0500

    libmgr: role editor tests

libmgr/tests/RoleTests.cs

commit 8a2081e5915f8be4c4336f5a69e589edb252fc42
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Feb 24 17:02:39 2026 -0500

    Unit tests for drive.c with v2 moves

tests/infusion/test_drive.c

commit 96a2795ee131ee5a64e8ad9aed53e628d3fc08c8
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Feb 17 11:45:19 2026 -0500

    KST-274: silence timer independent of WLAN events

fw/alarm/silence.c
fw/comms/wlan_evt.c
tests/alarm/test_silence.c

commit 897acbc695230725350c9f0f1155d05080576440
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Feb 10 17:15:37 2026 -0500

    4.3: relay infusion screens

fw/ui/relay.c

commit 3c0f6330be446afc4fecef2d0453df2d35766ce3
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Feb 3 16:48:46 2026 -0500

    KST-245: label export time as UTC

fw/log/export_csv.c

commit 37ac8bd14ecd89fba4535e0ef19f9da03c681a1d
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Jan 27 14:13:59 2026 -0500

    KST-270: last row on full page

libmgr/report/pager.cs

commit 1eb8b647e27fcc9c852844c1c2d2df6177253f72
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Jan 20 11:25:07 2026 -0500

    libmgr: role editor permissions

libmgr/auth/roles.cs
libmgr/ui/roles.cs

commit 42eea3ab13d18ad05d8aeedac3a718d7c252c903
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jan 13 16:55:38 2026 -0500

    KST-267: keep pre-alert interval after rate change

fw/alarm/near_end.c

commit eb23d056c3c2c60e1828ea9f69c62b991ae231a3
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jan 6 09:43:55 2026 -0500

    4.3: relay infusion state machine

fw/infusion/relay.c
tests/infusion/test_relay.c

commit f33ad7dc6996c9ed7cd220d78d03511051c10754
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Dec 16 16:10:16 2025 -0500

    KST-205: back off motor after occlusion at all rates

    Uses motor_move_signed() from motor_ctl v2.

fw/alarm/occlusion.c
fw/infusion/drive.c

commit 9292c9472a2de52dfd2dc9898f9cda7d8992ee88
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Wed Dec 10 10:04:38 2025 -0500

    CI: nightly build from main

ci/nightly.yml

commit f084932e9e6f83ac443566f4835a6619c652b5d6
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Dec 9 10:42:30 2025 -0500

    KST-254: trace points in library download

    No functional change.

fw/comms/lib_dl.c

commit 844d2703c90bc9bb1cb61831a8a7d1bc907fac56
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Dec 2 16:49:08 2025 -0500

    motor_ctl: v2 API with signed moves

    Needed for back-off at low rate. 4.3 work.

fw/motor/motor_ctl.c
fw/motor/motor_ctl.h
fw/infusion/drive.c
tests/motor/test_motor_ctl.c

commit 21e3d3c5748b562e34fb2bba6cc180d9117b0da7
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Nov 25 16:05:54 2025 -0500

    4.3: new History list, work in progress

fw/ui/history2.c

commit 552ccea3870d0c7a14a97d96e53c7b0519bc89c1
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Nov 18 15:52:04 2025 -0500

    KST-162: estimate runtime from measured capacity

fw/power/gauge.c

commit ea97cc95583168ee64a5a4f2f7f9ff115edded96
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Wed Nov 12 16:10:03 2025 -0500

    libmgr: start on 3.2, role editor

libmgr/auth/roles.cs

commit 2a00d9ac4f8e4fa40f5893af18d97dd70e9cbf2a
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Nov 11 09:05:46 2025 -0500

    KST-238: patient ID is text

fw/ui/scan.c
fw/model/patient.c

commit c151ad11c024d3e5de0519eae18630f80ddd2d49
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Nov 4 11:56:36 2025 -0500

    KST-237: check soft limit after field commit

fw/ui/num_entry.c
tests/ui/test_num_entry.c

commit 8d432bfc9abde0b7bd95fcaf3695a4b8e1362e2c
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Oct 28 15:32:58 2025 -0400

    4.3: relay infusion design stub

fw/infusion/relay.c
```

## git\_log\_release-4.1.txt

[Open the file](inputs/git_log_release-4.1.txt) · text, 2 KB

```
$ git log --name-only 75b6328930..release/4.1

commit d2ff9ca5da78cb3993c114baffbbabe2ea1dd33e (tag: v4.1.2, release/4.1)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Wed Feb 19 17:40:12 2025 -0500

    Version 4.1.2

fw/version.h

commit e40fa3b06659338092d701de90d0496c6c53b9ba
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Mon Feb 17 10:40:16 2025 -0500

    Release notes 4.1.2

docs/relnotes_4.1.2.md

commit 99040372afa7d48b51e450f38c1c06c79a370b8a
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Wed Feb 12 08:00:21 2025 -0500

    KST-117: raise backlight PWM frequency

    (cherry picked from commit d479bcaeb37f89ff00f8eef567783ad3e350ac8f)

fw/ui/backlight.c

commit 5f68bedc6dd09546cccdde5a42f2198310a6cb47
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Wed Jan 22 14:53:17 2025 -0500

    KST-108: clear cached weight on New Patient

    Quick Start read the cached copy.

fw/ui/quick_start.c
tests/ui/test_quick_start.c

commit b4e84318370b685c9e86e360618906aff695e89b
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Nov 26 08:05:40 2024 -0500

    KST-107: accept 24:00 Standby

fw/infusion/standby.c
tests/infusion/test_standby.c

commit c962a540ce462131926c26fbdeec9647b1fcbfbc (tag: v4.1.1)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Wed Sep 11 17:32:12 2024 -0400

    Version 4.1.1

fw/version.h

commit 029d4dc8e7ceb8265691b754c892df1171fb517d
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Aug 27 12:57:58 2024 -0400

    Release notes 4.1.1

docs/relnotes_4.1.1.md

commit 142658032c3097ca2f6f78676051c135ab154b53
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Jul 11 12:32:31 2024 -0400

    BZ#1256: dim display in transport mode

    (cherry picked from commit e5c963bb24ef6540633498d691f100464816cf24)

fw/power/transport.c

commit 49fca3f6f25d104b502d87b8f6b5ff9696bae403 (tag: v4.1.0)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Wed May 22 17:50:12 2024 -0400

    Version 4.1.0

fw/version.h

commit fca24772888489c41e80c8945dc4dd41c9edb557 (tag: v4.1.0-rc4)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Fri May 10 17:40:12 2024 -0400

    Version 4.1.0-rc4

fw/version.h
```

## git\_log\_release-4.2.txt

[Open the file](inputs/git_log_release-4.2.txt) · text, 19 KB

```
$ git log --name-only v4.0.0..release/4.2

commit 5d354a0a21e40b777481a42d0cdf335cd6599a41 (tag: v4.2.0-rc3, release/4.2)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Fri Feb 27 17:33:12 2026 -0500

    Version 4.2.0-rc3

fw/version.h

commit c7feea1dee997105161244ee328da0802fead6e8
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Feb 19 09:56:08 2026 -0500

    KST-274: silence timer independent of WLAN events

    (cherry picked from commit 96a2795ee131ee5a64e8ad9aed53e628d3fc08c8)

fw/alarm/silence.c
fw/comms/wlan_evt.c
tests/alarm/test_silence.c

commit 41823f1bc160a89a32850f29e9ab02ed4bdf117d
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Feb 10 16:19:59 2026 -0500

    User manual links

libmgr/ui/help.cs

commit a6f3fdbd5ec8fc6c582c415a6bbf4eaa2131ace9
Author: Evelyn Freeman <evelyn.freeman@stonoinfusion.com>
Date:   Thu Feb 5 16:00:42 2026 -0500

    KST-205: add TC-PMP-118 to the 4.2 suite

tests/suite/4.2.yml
tests/pump/tc_pmp_118.py

commit 2e93957e93ecb141533f1c54b1e0f46a4166ca0d (tag: v4.2.0-rc2)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Fri Jan 23 17:52:12 2026 -0500

    Version 4.2.0-rc2

fw/version.h

commit 3ca2c86c4660f8094ada763ae5e67f843c549069
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Jan 15 16:45:19 2026 -0500

    KST-267: keep pre-alert interval after rate change

    (cherry picked from commit 42eea3ab13d18ad05d8aeedac3a718d7c252c903)

fw/alarm/near_end.c

commit 1ffa5cd166ee2c72a528cd0b7a9f04256e049f84
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Wed Jan 14 10:28:53 2026 -0500

    Revert "KST-162: estimate runtime from measured capacity"

    This reverts commit 6869d936816539f29d6097fe605892ff0c084971.

    False Low Battery at 60% with the new packs. Gauge goes back to the 4.1 method for this release.

fw/power/gauge.c

commit eb493a80ac05f286811fc0df6e37e57d931be3b1
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Jan 8 11:23:18 2026 -0500

    Reapply "KST-238: patient ID is text"

    This reapplies commit 3048c56f7269724f244b42d7a9a87cb243d98ab9 with the scanner tests corrected.

fw/ui/scan.c
fw/model/patient.c
tests/ui/test_scan.c

commit 2a208f2ad5296900d277969ef5167fcc89fc3cb8
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Dec 11 13:56:04 2025 -0500

    KST-254: trace points in library download

    No functional change.

    (cherry picked from commit f084932e9e6f83ac443566f4835a6619c652b5d6)

fw/comms/lib_dl.c

commit c98d04c5698d6eafc73bc57360087658f69c9634
Author: Evelyn Freeman <evelyn.freeman@stonoinfusion.com>
Date:   Mon Dec 8 16:16:08 2025 -0500

    Test suite 4.2-r2: new screen coordinates

tests/suite/4.2.yml
tests/ui/coords_42.json

commit 1b853280a863825dd6fd66dfaaafdcb26e620980 (tag: v4.2.0-rc1)
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Fri Dec 5 17:15:12 2025 -0500

    Version 4.2.0-rc1

fw/version.h

commit 37d4b0d44c1a75d69761fac66b631e27394a5356
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Wed Dec 3 17:36:06 2025 -0500

    libmgr: installer text for 4.2

libmgr/installer/strings.txt

commit 28dc5c6ce55115d301d46103b27884dbb721eed9
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Nov 25 09:00:29 2025 -0500

    Revert "KST-238: patient ID is text"

    This reverts commit 3048c56f7269724f244b42d7a9a87cb243d98ab9.

    Scanner unit tests fail on the branch. Will come back.

fw/ui/scan.c
fw/model/patient.c

commit 6869d936816539f29d6097fe605892ff0c084971
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Nov 20 12:29:20 2025 -0500

    KST-162: estimate runtime from measured capacity

    (cherry picked from commit 552ccea3870d0c7a14a97d96e53c7b0519bc89c1)

fw/power/gauge.c

commit 57cfb1d2048b00b6e0f0e16e01b3939acff9d589
Author: Evelyn Freeman <evelyn.freeman@stonoinfusion.com>
Date:   Thu Nov 13 14:08:42 2025 -0500

    Test suite 4.2-r1

tests/suite/4.2.yml

commit 3048c56f7269724f244b42d7a9a87cb243d98ab9
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Wed Nov 12 13:15:16 2025 -0500

    KST-238: patient ID is text

    (cherry picked from commit 2a00d9ac4f8e4fa40f5893af18d97dd70e9cbf2a)

fw/ui/scan.c
fw/model/patient.c

commit 354f408d37af69dfe7477ce7b8c177403c406ed6
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Nov 6 11:42:45 2025 -0500

    KST-237: check soft limit after field commit

    (cherry picked from commit c151ad11c024d3e5de0519eae18630f80ddd2d49)

fw/ui/num_entry.c
tests/ui/test_num_entry.c

commit f2302f366cee75f6f6768c19be68b0005d693256
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Mon Oct 20 13:59:16 2025 -0400

    release/4.2: version 4.2.0-rc0

fw/version.h

commit 754195c6611c27ea79b4ee4521ab627ae1101ffc
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Fri Oct 17 17:41:08 2025 -0400

    Branch release/4.2 from here; main is now 4.3

fw/version.h

commit 42e47ef0583a2c6bd8f1daa93590f37f02849403
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Oct 14 08:47:20 2025 -0400

    Freeze strings for 4.2

fw/i18n/en.json
fw/i18n/es.json
fw/i18n/fr.json

commit 7fd0593b498591c3baaa36c7e0f4f572eec0a0e4
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Oct 7 17:47:34 2025 -0400

    libmgr: version 3.1.0

libmgr/libmgr.csproj

commit 988045876ffff6abfdf88b64e656e110fd21da83
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Sep 30 12:13:03 2025 -0400

    Compiler 12.2 to 12.3, rebuild all

ci/build.yml

commit 97d313bf65cf7df881b926aac65d725ddf17e55a
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Sep 23 12:15:03 2025 -0400

    KST-211: include days in Standby time

fw/infusion/standby.c

commit e472bc2efa5cb2d0a7668432da1cc72b9cafd75c
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Sep 16 15:09:12 2025 -0400

    French strings

fw/i18n/fr.json

commit 5b86107322313516b3004418a8f2b5de724dc155
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Sep 9 13:56:53 2025 -0400

    KST-200: scale plunger force limit by syringe size

fw/alarm/plunger.c

commit 8514a3cde7d617e0d1a99c3bf95c7af24c812676
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Aug 26 08:07:59 2025 -0400

    KST-194: remove service key shortcut

fw/ui/lock.c

commit a00ae654dd382013ef86a0c8e1b79ea60414ce81
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Aug 12 16:42:45 2025 -0400

    libmgr: report footer

libmgr/report/footer.cs
libmgr/i18n/en.json

commit 4da51f519d2cfdf8a205695e5cbcd76fe4243a64
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Aug 5 17:20:31 2025 -0400

    KST-180: reject decimal comma on import

libmgr/import/csv.cs
libmgr/tests/CsvTests.cs

commit 05d658e528b9dbc015499888a9d0976ed6e68747
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jul 29 15:18:27 2025 -0400

    Syringe data: brand 3 update from maker drawing

fw/data/syringes.c

commit d951312475c635517d12d68ca8d5fddff9bb5eea
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Jul 15 16:58:00 2025 -0400

    KST-169: record locking

libmgr/model/locks.cs
libmgr/ui/editor.cs

commit 664ab4c10712572e09d40ec57f7d5b3dd1fd85c4
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jul 8 14:16:59 2025 -0400

    History list: filter by type

fw/ui/history.c

commit 0ccdd17a6ce614920c4922348549c1355c596b5f
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Jun 24 10:24:00 2025 -0400

    Remove unused SPI driver

fw/drivers/spi2.c

commit 9264cf41b9e8665e8ffdfbc612ead791df5d41ae
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jun 17 10:34:49 2025 -0400

    KST-160: refresh library revision label on load

fw/ui/lib_label.c

commit 04a53459955b4e95f0770eb760fce8bc32ba6a83
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jun 3 10:23:48 2025 -0400

    KST-153: leave prime volume out of VI

    Prime now has its own counter. VI itself is untouched.

fw/infusion/prime.c
tests/infusion/test_prime.c

commit 022372aa5ca10bb0613e6d2966e700b7ef7a2b6e
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue May 20 16:38:12 2025 -0400

    KST-158: wrap mutex take for CR-7-027

    Restore priority on timeout. All callers use os_mutex_take().

fw/os/os_mutex.c
fw/os/os_mutex.h
tests/os/test_mutex.c

commit e5c1858848ffdd041ea81d9b36908fd00ae35931
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue May 13 15:30:13 2025 -0400

    libmgr: import from Excel

libmgr/import/xlsx.cs

commit fff0d175f0b40fd060720fe492ab59c9a9604a71
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue May 6 12:53:40 2025 -0400

    KST-147: clamp sensor on fast poll

fw/alarm/clamp.c

commit a0488866ae2f0ad80b3837da2e81105837807fb5
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Apr 22 09:55:40 2025 -0400

    BZ#1274: hold Confirm until plunger reading is stable

    Three equal readings 100 ms apart.

fw/infusion/syringe_load.c
fw/ui/load_wizard.c
tests/infusion/test_syringe_load.c

commit 96b72e81c0186e64016e4d919caf74d49a689dec
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Apr 8 10:32:58 2025 -0400

    KST-129: do not trim passphrase

fw/comms/wlan_cfg.c

commit fe61e01e80fae6c94f329287138fb99f129f3d90
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Mar 25 09:59:48 2025 -0400

    Stack sizes to powers of two for MPU

fw/os/tasks.c

commit da6ec42b4efc7a3f0ddac9c5bdcff1fd3337d4cb
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Mar 11 12:32:48 2025 -0400

    KST-119: keep rate set during bolus

fw/infusion/bolus.c
tests/infusion/test_bolus.c

commit 259a06c4b89fd42dce7b744080e0014f07a0a4c7
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Feb 25 16:53:00 2025 -0500

    libmgr: approval page with two signatures

libmgr/report/cover.cs

commit d479bcaeb37f89ff00f8eef567783ad3e350ac8f
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Feb 11 08:46:56 2025 -0500

    KST-117: raise backlight PWM frequency

fw/ui/backlight.c

commit 006cc9acd7a3624e2950ac6972bfb026b11c2c68
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jan 28 16:06:03 2025 -0500

    Tidy titrate.c, no functional change

fw/ui/titrate.c

commit c180203406d3cc3b3b187607aece701df351baf6
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jan 14 09:28:51 2025 -0500

    Barcode: 2D wristbands

fw/ui/scan.c

commit 77b4879d04f9b65b1b9c80cd66a3ddb462c89c01
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Dec 17 12:29:15 2024 -0500

    mbedTLS 3.4.0 to 3.6.2

third_party/mbedtls/

commit 4b6cd844f3bcab41b3560eda001b4c09fb34d22a
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Dec 3 17:36:33 2024 -0500

    KST-107: accept 24:00 Standby

    Forward-port of the release/4.1 fix.

fw/infusion/standby.c
tests/infusion/test_standby.c

commit 96c71e084610998e209451b0df8c40d812ce3882
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Nov 14 14:10:29 2024 -0500

    KST-106: add sequence number to alarm log

fw/log/alarm_log.c
tests/log/test_alarm_log.c

commit 96aef40b48240e476ab5c0fb85207343ef034a91
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Oct 22 10:27:11 2024 -0400

    Titration with arrow keys while infusing

fw/ui/titrate.c
fw/infusion/drive.c

commit a487efdc31f037c8a98819e69e15231edb16fe6c
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Oct 8 11:34:28 2024 -0400

    libmgr: installer signs binaries

libmgr/installer/build.ps1

commit 9af0dad2faab26da14d3293974829cbb9992bcba
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Mon Sep 30 09:15:12 2024 -0400

    Commit messages: use KST ids from 1 October

CONTRIBUTING.md

commit 663109ffdd6f1cce001c0ccfeb0bf2ca4bd8e0b9
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Sep 3 13:51:55 2024 -0400

    Rework brightness table

fw/ui/backlight.c

commit df484226857ac0e64fea31cf1489c3ee585a6078
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Aug 20 09:03:25 2024 -0400

    Spanish strings, first pass

fw/i18n/es.json

commit de9ede5cd3ee139e0716154c823b866c83cf1596
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Aug 6 08:43:41 2024 -0400

    Enable CFG_QUEUE_STATS

fw/os/rtos_cfg.h

commit 7840628a704965ac3918fa2daa3378e9f4abf8a6
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jul 23 15:55:46 2024 -0400

    Service diagnostics: queue and stack figures

fw/ui/service_diag.c

commit e5c963bb24ef6540633498d691f100464816cf24
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jul 9 13:07:18 2024 -0400

    BZ#1256: dim display in transport mode

fw/power/transport.c

commit 26c0113f65a763f692b50f71a9e7a5d763cd5c49
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Jun 18 13:27:26 2024 -0400

    libmgr: library compare view

libmgr/ui/compare.cs

commit 75b63289303be256350db67f747c9e86739d6adb
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Wed May 8 17:41:08 2024 -0400

    Branch release/4.1 from here; main is now 4.2

fw/version.h

commit 40948391822cefff2c142878c10e0c1d7878bf00
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Apr 30 09:42:27 2024 -0400

    Wi-Fi library download

fw/comms/lib_dl.c

commit dc64be4138757af3185fa994b119a81e05d137d1
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Apr 23 11:50:30 2024 -0400

    Watchdog: separate window for display task

fw/os/wdt.c

commit 3dc93c2264d2114d650de9c610b7ff0a4534820a
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Apr 16 16:48:17 2024 -0400

    BZ#1214: low battery silence expires after 120 s

fw/alarm/silence.c

commit 380ccfd3250c0ab596a40174ac4baf6a218954b3
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Apr 2 09:43:56 2024 -0400

    BZ#1203: debounce 00 key

fw/ui/keypad.c
tests/ui/test_keypad.c

commit 46cc4adf61b9b4fb027b11bff0c54f83b9cb74f6
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Mar 19 17:36:30 2024 -0400

    Add 1 mL and 3 mL syringes, brand 4

fw/data/syringes.c

commit c341de7de2b391768ba967e0376b68e2d0803e7e
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Mar 12 16:55:00 2024 -0400

    BZ#1193: reset failed login count on success

libmgr/auth/login.cs

commit c12231a32bf9a2f94a0b25836f32dcb0374f01e2
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Mar 5 11:34:08 2024 -0500

    CorvidRTOS 7.2.6 to 7.3.2

third_party/corvidrtos/
fw/os/rtos_cfg.h

commit db1fb3da27063110447528742d0622a9de94fc3f
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Feb 27 15:33:16 2024 -0500

    BZ#1171: block duplicate drug + concentration

libmgr/model/library.cs
libmgr/tests/LibraryTests.cs

commit fdcf80b51816abc76053da8fca453683ecdd1e87
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Feb 20 14:57:03 2024 -0500

    Log NEW_PATIENT and QUICKSTART events

fw/log/events.c

commit c4f6f27f41fca104e56bb9561f2f201e167bf83d
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Feb 13 12:42:31 2024 -0500

    Update linker map for new flash part

fw/link/k4.ld

commit 171cc345c4400d16c3dc60cebe605fc6736ede10
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Feb 6 14:24:38 2024 -0500

    BZ#1169: UTF-8 in export

libmgr/export/writer.cs

commit bd803970c3eaa7c572cd37f0f41d490d005f11bd
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jan 30 09:32:15 2024 -0500

    Quick Start programming

fw/ui/quick_start.c

commit d2c02a4e1e3d5787a8b4463faff7602fcae0bbc2
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Thu Jan 18 14:38:04 2024 -0500

    BZ#1149: save occlusion limit across Standby

fw/alarm/occlusion.c
fw/infusion/standby.c

commit 338c9ea593b0f3a8a3442b7bc1e65a1765cd2ca2
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jan 16 11:10:26 2024 -0500

    Event log: CSV export over USB

fw/log/export_csv.c

commit f8af9e8e4fbd93f698461a7c9d5a2932c6cbd3f1
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Jan 9 08:55:21 2024 -0500

    libmgr: printed review report

libmgr/report/pager.cs
libmgr/report/cover.cs

commit 59cae41f169a8d4ca949a927e7778a947fe659fc
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Dec 12 08:14:04 2023 -0500

    Static analysis: clear MISRA 10.x findings in fw/infusion

fw/infusion/dose.c
fw/infusion/drive.c

commit 1cdf76e387c4ccefa94115b1b5b6e196bc69c749
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Nov 28 11:00:04 2023 -0500

    Infusion Summary screen

fw/ui/summary.c

commit db0687bfe534a084a088d4c10619b31677076283
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Wed Nov 15 10:50:43 2023 -0500

    BZ#1121: bound PIN buffer

fw/ui/pin_entry.c
tests/ui/test_pin.c

commit 02633f01dcc3fa10409ad1b619b7cda0573dcf49
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Oct 24 09:09:40 2023 -0400

    BZ#1113: brand list keeps position

fw/ui/brand_list.c

commit 764206e9f89f25bfb15c2de90b00c0e2ce648da5
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Oct 17 16:14:37 2023 -0400

    Split alarm audio out of alarm manager

fw/alarm/audio.c
fw/alarm/manager.c

commit 70d3d241060bf93f526078ed112334bf3a9b826e
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Oct 3 09:48:03 2023 -0400

    BZ#1110: round dose for display

fw/infusion/dose.c
tests/infusion/test_dose.c

commit 34f3aa1ce9f948c6378ac3dfaa3bd47cc036e13e
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Sep 26 13:01:37 2023 -0400

    Night display: low-power panel refresh

fw/ui/compositor.c
fw/ui/night.c

commit 4c1175064435b9fa3a0338c41acf1a0bc519c2ce
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Sep 12 10:32:31 2023 -0400

    BZ#1107: near-end alert minimum is 1 min

fw/alarm/near_end.c
tests/alarm/test_near_end.c

commit 3401389d254e31f1285ef520cd249d925bba4a39
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Aug 29 11:14:04 2023 -0400

    Transport mode, first cut

fw/power/transport.c
fw/ui/mode_bar.c

commit 2dde5be6e125167f3538a47d1c3481afad29d87a
Author: David Moretti <david.moretti@stonoinfusion.com>
Date:   Tue Aug 8 16:28:07 2023 -0400

    libmgr: move to .NET 6

libmgr/libmgr.csproj

commit 7019747d88df7e834848557023bbbeb9349fc222
Author: Benjamin Fields <benjamin.fields@stonoinfusion.com>
Date:   Tue Jul 25 13:28:57 2023 -0400

    CI: run unit tests on every push

ci/build.yml

commit acbcbfc1f70d2a7ba9c84e6bb9412bd2f3b77cf8
Author: Minh Santos <minh.santos@stonoinfusion.com>
Date:   Tue Jul 11 14:42:41 2023 -0400

    Start 4.1 development

fw/version.h
```

## jira\_KST\_bugs\_2026-03-09.csv

[Open the file](inputs/jira_KST_bugs_2026-03-09.csv) · CSV table, 15 KB

| Issue key | Summary | Status | Resolution | Severity | Priority | Component/s | Affects Version/s | Fix Version/s | Reporter | Created | Updated | Legacy Bug ID | Description | Comments |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KST-281 | Report footer says Approved with today's date | Open | Unresolved | S4 | P3 | Library Manager | LM 3.1.0 | 4.3.0 | Keisha Lockhart | 09/Feb/26 | 16/Feb/26 |   | Footer reads 'Approved 02/09/2026' but that is the date it was printed. Real approval date and name are on the cover page and are right. | David Moretti 2026-02-16: wrong string key. 4.3. |
| KST-274 | Silence countdown sticks when Wi-Fi reconnects | In Progress | Unresolved | S2 | P1 | Alarms | 4.2.0-rc2 | 4.2.0 | Evelyn Freeman | 02/Feb/26 | 17/Feb/26 |   | Silence an alarm, drop and restore Wi-Fi. Countdown stops at whatever it was and alarm stays silent. | Minh Santos 2026-02-17: fix up for review. |
| KST-272 | Soft max prompt not shown when titrating | Closed | Duplicate | S2 | P2 | Drug library | 4.2.0-rc2 |   | Evelyn Freeman | 30/Jan/26 | 02/Feb/26 |   | While infusing, hold the up arrow. Dose climbs through the soft max without the prompt. Single presses do prompt. Stops at hard max as it should. | Minh Santos 2026-02-02: same as KST-237, closing as duplicate. |
| KST-270 | Printed library report missing last drug | Closed | Fixed | S3 | P2 | Library Manager | LM 3.1.0 | 4.2.0 | David Moretti | 20/Jan/26 | 12/Feb/26 |   | When the library has exactly 40, 80, 120... entries the final row is left off the printed review report. On-screen list and exported library are complete. | David Moretti 2026-01-27: page-break off by one. Fixed.<br>Evelyn Freeman 2026-02-11: pass.<br>David Moretti 2026-02-12: closing. |
| KST-267 | Near-end pre-alert beeps every 10 seconds | Resolved | Fixed | S3 | P2 | Alarms | 4.1.2; 4.2.0-rc1 | 4.3.0 | Samuel Austin | 18/Dec/25 | 29/Jan/26 |   | After a rate change in the near-end period the pre-alert repeats every 10 s, not every 3 min. | Minh Santos 2026-01-13: fixed on main.<br>Evelyn Freeman 2026-01-29: confirmed. |
| KST-264 | Library Manager closes on Excel import | Open | Unresolved | S3 | P3 | Library Manager | LM 3.1.0 | 4.3.0 | David Moretti | 15/Dec/25 | 12/Jan/26 |   | Importing a pharmacy workbook with merged cells closes the program. Nothing is imported, saved library is not touched. | David Moretti 2026-01-12: parser returns null for the covered cells. Unmerge before import. 4.3. |
| KST-260 | Link dashboard time zone | Open | Unresolved | S4 | P4 | Link | Link 2.6 |   | David Moretti | 08/Dec/25 | 06/Jan/26 |   | Shows the site's time zone even for a server elsewhere. |   |
| KST-254 | Library download hangs at 99% | Closed | Fixed | S3 | P2 | Drug library | 4.2.0-dev; 4.1.2 | 4.2.0 | Evelyn Freeman | 25/Nov/25 | 04/Mar/26 |   | Now and then the Wi-Fi library download sits at 99% until the pump is restarted. Old library stays active and the pump shows 'Library out of date'. 3 in 120 downloads. | Minh Santos 2025-12-09: can't see it in the code. Added tracing.<br>Evelyn Freeman 2026-03-03: rc3, 20 downloads, no hang.<br>Benjamin Fields 2026-03-04: gone. Closing as fixed. |
| KST-252 | Spanish: labels cut off in alarm settings | Open | Unresolved | S4 | P4 | UI | 4.2.0-dev | 4.3.0 | Evelyn Freeman | 19/Nov/25 | 12/Jan/26 |   | 'Presión de oclusión' shows as 'Presión de oclus'. Two other labels on the same page. Values and units are complete. | Minh Santos 2026-01-12: needs a shorter string from the translator. |
| KST-245 | Event log export has no time zone | Closed | Fixed | S3 | P3 | Logging | 4.1.2; 4.2.0-dev | 4.2.0 | Samuel Austin | 13/Nov/25 | 04/Feb/26 |   | CSV export writes UTC, screen shows local time. Column heading only says 'Time'. Makes complaint timelines look 4 or 5 hours out. | David Moretti 2026-02-03: heading now 'Time (UTC)' and offset added.<br>David Moretti 2026-02-04: merged, closing. |
| KST-238 | Patient ID loses leading zeros when scanned | Closed | Fixed | S2 | P2 | UI | 4.2.0-dev | 4.2.0 | Evelyn Freeman | 05/Nov/25 | 21/Jan/26 |   | Wristband 00418822 shows as 418822. | Minh Santos 2025-11-11: field treated as number. Fixed.<br>Benjamin Fields 2025-11-25: pulled from the branch, broke the scanner unit tests.<br>Minh Santos 2026-01-08: back in with tests corrected. |
| KST-237 | Soft max prompt not shown when dose is typed | Closed | Fixed | S2 | P1 | Drug library | 4.2.0-dev | 4.2.0 | Evelyn Freeman | 27/Oct/25 | 10/Dec/25 |   | Type a dose between soft max and hard max, press OK. Should ask 'Above usual range, continue?'. Goes straight to Ready. | Minh Santos 2025-11-04: validation ran before the field committed. Fixed.<br>Evelyn Freeman 2025-12-10: pass on rc1. |
| KST-230 | Drug list puts lower case names at the end | Open | Unresolved | S4 | P4 | Library Manager | LM 3.1.0 | 4.3.0 | David Moretti | 21/Oct/25 | 03/Nov/25 |   | 'heparin' sorts after 'Vasopressin'. Search finds it either way. | David Moretti 2025-11-03: 4.3. |
| KST-223 | No e-mail before Link certificate runs out | Open | Unresolved | S3 | P3 | Link | Link 2.6 | Link 2.7 | David Moretti | 15/Oct/25 | 01/Dec/25 |   | Dashboard warns, e-mail does not go. |   |
| KST-220 | Summary screen number format not consistent with programming screen | Closed | Won't Fix | S4 | P4 | UI | 4.2.0-dev |   | Keisha Lockhart | 07/Oct/25 | 09/Oct/25 |   | Summary shows .25 mg/h, programming shows 0.25 mg/h. Summary is the page people read out at shift handover and when moving a patient to another pump. | Minh Santos 2025-10-09: same five-character column as before. Cosmetic, won't fix. |
| KST-215 | Favourites in drug list | Open | Unresolved | S4 | P4 | Library Manager | LM 3.0.2 |   | David Moretti | 29/Sep/25 | 01/Oct/25 |   | Pharmacists would like to pin common drugs. | Keisha Lockhart 2025-10-01: feature request, not a bug. Left open for product management. |
| KST-211 | Time remaining wrong after long Standby | Closed | Fixed | S2 | P2 | Infusion control | 4.1.2 | 4.2.0 | Evelyn Freeman | 16/Sep/25 | 08/Oct/25 |   | Standby over 24 h, time remaining is out by 24 h on resume. | Minh Santos 2025-09-23: day count included. |
| KST-209 | Bottom of touchscreen stops responding | Open | Unresolved | S3 | P2 | UI | 4.1.2; 4.2.0-rc2 | 4.3.0 | Samuel Austin | 02/Sep/25 | 06/Feb/26 |   | After 8 h or more of continuous running the bottom 1 cm of the touchscreen goes dead. That is where Menu and History are. Stop, Start and Silence are hard keys and keep working. | Minh Santos 2025-09-10: touch controller baseline drifts and we only recalibrate at power-up.<br>Benjamin Fields 2026-02-06: workaround for the release: between infusions take the battery pack out with the pump unplugged and refit it. Touch comes back every time. |
| KST-205 | Occlusion release bolus not relieved below 1 mL/h | Closed | Fixed | S1 | P1 | Infusion control | 4.1.2; 4.2.0-dev | 4.2.0 | Evelyn Freeman | 25/Aug/25 | 12/Feb/26 |   | Back-off move after an occlusion alarm is skipped when rate &lt; 1.0 mL/h. Stored volume goes to the patient when the line opens. 0.35 to 0.45 mL measured at 0.3 mL/h with a 50 mL syringe. | Minh Santos 2025-12-16: fixed, needs the new motor\_ctl API. Merged.<br>Evelyn Freeman 2026-02-11: retest pass, 10 of 10.<br>Benjamin Fields 2026-02-12: closing, Fix Version 4.2.0. |
| KST-200 | False plunger alarm, 1 mL syringe | Closed | Fixed | S3 | P2 | Alarms | 4.1.2 | 4.2.0 | Samuel Austin | 19/Aug/25 | 25/Sep/25 |   | Plunger Not Seated several times an hour with 1 mL syringes. | Minh Santos 2025-09-09: force threshold scaled by syringe size. |
| KST-194 | Panel lock can be bypassed | Closed | Fixed | S2 | P1 | UI | 4.1.2 | 4.2.0 | Evelyn Freeman | 13/Aug/25 | 10/Sep/25 |   | Hold Stop and Menu for 5 s, unlocks with no code. | Minh Santos 2025-08-26: service shortcut removed. |
| KST-188 | End-of-infusion alarm not given - four field reports | Closed | Cannot Reproduce | S2 | P3 | Alarms | 4.1.2 |   | Samuel Austin | 12/Aug/25 | 09/Jan/26 |   | Raised from complaints CMP-25-045 and CMP-25-052. Later added CMP-25-091 and CMP-26-003. Same thing each time: syringe empty, staff say the pump never alarmed. | Benjamin Fields 2025-08-20: end-of-infusion is an RTOS software timer armed at infusion start from volume and rate (re-armed on rate change). Read the code twice, nothing wrong with it.<br>Evelyn Freeman 2025-09-11: 72 h soak, three pumps, back-to-back infusions. 61 end-of-infusion alarms due, 61 … |
| KST-182 | Link drops messages when queue is long | Open | Unresolved | S2 | P1 | Link | Link 2.6 | Link 2.7 | Samuel Austin | 29/Jul/25 | 10/Feb/26 |   | More than 5,000 waiting and the oldest go. | David Moretti 2026-02-10: planned for Link 2.7. |
| KST-180 | CSV import misreads 0,5 | Closed | Fixed | S1 | P1 | Library Manager | LM 3.0.2 | 4.2.0 | Evelyn Freeman | 22/Jul/25 | 19/Aug/25 |   | 0,5 comes in as 5. | David Moretti 2025-08-05: import rejects decimal commas with a message. |
| KST-175 | Wi-Fi icon slow to show lost signal | Open | Unresolved | S4 | P4 | Comms | 4.1.2; 4.2.0-dev | 4.3.0 | Evelyn Freeman | 08/Jul/25 | 14/Oct/25 |   | Pull the access point. Icon stays solid for up to 90 s. Pump does not rely on Wi-Fi for infusion or alarms. | Minh Santos 2025-10-14: poll interval is 90 s. Can be shortened, costs battery. 4.3. |
| KST-174 | Pharmacist's edits disappeared | Closed | Duplicate | S2 | P2 | Library Manager | LM 3.0.2 |   | Samuel Austin | 01/Jul/25 | 02/Jul/25 |   | Two people in the library at once. | David Moretti 2025-07-02: duplicate of KST-169. |
| KST-169 | Two editors: last save wins | Closed | Fixed | S2 | P2 | Library Manager | LM 3.0.2 | 4.2.0 | David Moretti | 24/Jun/25 | 31/Jul/25 |   | No warning that another user saved. | David Moretti 2025-07-15: record locking. |
| KST-164 | Dark colour theme please | Closed | Won't Do | S4 | P4 | UI | 4.1.2 |   | Samuel Austin | 12/Jun/25 | 12/Jun/25 |   | Two sites asked for a dark theme as an option for all screens. | Keisha Lockhart 2025-06-12: feature request, passed on to product management. |
| KST-162 | Battery gauge optimistic on aged packs | Closed | Fixed | S3 | P2 | Power | 4.1.2 | 4.2.0 | Samuel Austin | 09/Jun/25 | 11/Dec/25 |   | Runtime estimate does not allow for pack age. Low Battery alarm is voltage-based and not affected. | Minh Santos 2025-11-18: gauge now uses measured capacity.<br>Evelyn Freeman 2025-12-11: pass on rc1, 5 packs. |
| KST-160 | Library revision on screen is old after update | Closed | Fixed | S2 | P2 | Drug library | 4.1.2 | 4.2.0 | Samuel Austin | 27/May/25 | 02/Jul/25 |   | Shows previous revision until restart. Limits in use are the new ones. | Minh Santos 2025-06-17: label refreshed on load. |
| KST-159 | Alarm volume goes to level 1 after battery pack change | Open | Unresolved | S3 | P3 | Alarms | 4.1.2; 4.2.0-rc1 | 4.3.0 | Evelyn Freeman | 19/May/25 | 27/Jan/26 |   | Set alarm volume to 7. Unplug, swap the battery pack (cold start). Normal off and on with the key is fine. After restart Settings still says 7 but alarms come out at level 1. Opening Settings &gt; Alarm Volume and pressing OK puts it right. | Benjamin Fields 2025-05-21: audio codec loses its supply when the pack comes out with no mains, then starts at its own default. We only write the gain when the setting changes. Easy fix but touches boot order.<br>Benjamin Fields 2026-01-27: alarm banner on the screen is unaffected, so the user is … |
| KST-158 | RTOS errata CR-7-027: task priority stays raised after mutex timeout | Closed | Fixed | S2 | P2 | OS | 4.2.0-dev | 4.2.0 | Benjamin Fields | 13/May/25 | 10/Jun/25 |   | From the vendor's known issues list. Display task could starve the logger. | Minh Santos 2025-05-20: os\_mutex\_take wrapper restores priority on timeout. All callers moved over. |
| KST-157 | Link dashboard blank in Firefox ESR | Closed | Fixed | S3 | P3 | Link | Link 2.5 | Link 2.6 | Evelyn Freeman | 06/May/25 | 10/Jul/25 |   | White page. | David Moretti 2025-06-24: fixed in Link 2.6. |
| KST-153 | Volume infused total is wrong | Closed | Fixed | S2 | P2 | Infusion control | 4.1.2; 4.2.0-dev | 4.2.0 | Keisha Lockhart | 29/Apr/25 | 20/Feb/26 |   | Two ways to get a wrong VI total:<br>1) Prime a new line. Prime volume is added to VI.<br>2) Change therapy from the menu without New Patient. VI from the old drug carries on into the new one. | Minh Santos 2025-06-03: prime volume no longer counted. Fixed.<br>Evelyn Freeman 2026-02-20: pass. |
| KST-148 | Events posted twice after Link failover | Closed | Fixed | S2 | P1 | Link | Link 2.5 | Link 2.6 | Samuel Austin | 22/Apr/25 | 10/Jul/25 |   | Same event ID sent by both nodes. | David Moretti 2025-06-30: idempotency key. Out in Link 2.6. |
| KST-147 | Clamp open alarm is late | Closed | Fixed | S2 | P1 | Alarms | 4.1.2 | 4.2.0 | Evelyn Freeman | 15/Apr/25 | 22/May/25 |   | Up to 12 s. Spec 3 s. | Minh Santos 2025-05-06: moved to fast poll. |
| KST-142 | Pump keeps running after infusion complete | Closed | As Designed | S3 | P3 | Infusion control | 4.1.2 |   | Samuel Austin | 01/Apr/25 | 03/Apr/25 |   | Site says pump still delivers 0.1 mL/h after the end. | Benjamin Fields 2025-04-03: SRS-118, 'on completion the pump shall deliver at the KVO rate, default 0.1 mL/h, until stopped or the syringe is empty.' Works to requirement. |
| KST-136 | History list loses position when an event is added | Open | Unresolved | S4 | P4 | UI | 4.1.2; 4.2.0-dev | 4.3.0 | Alan Nichols | 25/Mar/25 | 30/Sep/25 |   | Reading an old event, new one comes in, back to the top. Events themselves are all there. | Minh Santos 2025-09-30: 4.3 with the list rewrite. |
| KST-130 | Pump won't join hospital network | Closed | Duplicate | S3 | P2 | Comms | 4.1.2 |   | Samuel Austin | 20/Mar/25 | 21/Mar/25 |   | Site's password has a trailing blank. | Minh Santos 2025-03-21: duplicate of KST-129. |
| KST-129 | Wi-Fi password ending in a space fails | Closed | Fixed | S4 | P3 | Comms | 4.1.2 | 4.2.0 | Samuel Austin | 18/Mar/25 | 24/Apr/25 |   | Space is trimmed. | Minh Santos 2025-04-08: no longer trimmed. |
| KST-123 | Pump time one hour out after clock change | Closed | Won't Fix | S4 | P4 | Logging | 4.1.2 |   | Samuel Austin | 11/Mar/25 | 18/Mar/25 |   | History entries one hour out until biomed sets the clock by hand. Infusion timing runs off elapsed time and is not affected. | Benjamin Fields 2025-03-18: won't fix, manual covers it. |
| KST-121 | Can confirm syringe too early after loading | Open | Unresolved | S2 | P2 | Infusion control | 4.1.2 |   | Keisha Lockhart | 25/Feb/25 | 04/Mar/25 |   | Confirm can be pressed before the volume reading settles. Wrong remaining volume. | Minh Santos 2025-03-04: on my list. |
| KST-119 | New rate ignored after bolus | Closed | Fixed | S1 | P1 | Infusion control | 4.1.1 | 4.2.0 | Evelyn Freeman | 18/Feb/25 | 27/Mar/25 |   | Change rate while bolus runs. When bolus ends pump goes back to the old rate. | Minh Santos 2025-03-11: fixed. |
| KST-117 | Screen flickers on battery power | Closed | Fixed | S4 | P3 | Power | 4.1.1 | 4.1.2 | Samuel Austin | 21/Jan/25 | 20/Feb/25 |   | Backlight flicker at low brightness on battery. | Minh Santos 2025-02-11: PWM frequency raised. In 4.1.2 as well. |
| KST-114 | Night display: alarm overlay missing | Open | Unresolved | S3 | P4 | UI | 4.1.0; 4.2.0-dev | 4.3.0 | Minh Santos | 14/Jan/25 | 18/Nov/25 |   | Overlay layer is not composited in low-power refresh, so nothing on the glass changes when an alarm is raised at night. Wakes on key press. | Minh Santos 2025-01-14: probably an old one from Bugzilla, couldn't find it.<br>Benjamin Fields 2025-11-18: audio covers it. 4.3. |
| KST-108 | Quick Start uses last patient's weight after New Patient | Closed | Fixed | S1 | P1 | Infusion control | 4.1.0; 4.1.1 | 4.1.2 | Samuel Austin | 07/Jan/25 | 24/Feb/25 |   | New Patient &gt; Quick Start &gt; pick drug. Weight field is blank on screen but the dose is worked out from the previous patient's weight. Full programming path is fine. From complaint CMP-25-001. | Minh Santos 2025-01-22: cached copy in quick\_start.c was not cleared. Hotfix done straight on release/4.1, customers are waiting.<br>Evelyn Freeman 2025-02-13: verified on 4.1.2 candidate, 15 of 15.<br>Keisha Lockhart 2025-02-24: released in 4.1.2, closing. |
| KST-107 | Stuck in Standby when set to 24:00 | Closed | Fixed | S2 | P1 | Infusion control | 4.1.1 | 4.1.2 | Samuel Austin | 12/Nov/24 | 13/Feb/25 |   | Standby 24:00 never ends and Start does nothing. 23:59 is fine. | Minh Santos 2024-11-26: fixed on release/4.1.<br>Minh Santos 2024-12-03: carried to main. |
| KST-106 | Same-second alarms out of order in log | Closed | Fixed | S3 | P3 | Logging | 4.1.1 | 4.2.0 | Samuel Austin | 29/Oct/24 | 05/Dec/24 | 1295 | Order swaps when two alarms share a second. | Minh Santos 2024-11-14: sequence number added. |

## release\_4.2.0-rc3\_manifest.json

[Open the file](inputs/release_4.2.0-rc3_manifest.json) · JSON data, 2 KB

```
{
  "release": "4.2.0",
  "candidate": "4.2.0-rc3",
  "built": "2026-02-27T18:22:40-05:00",
  "branch": "release/4.2",
  "commit": "5d354a0a21e40b777481a42d0cdf335cd6599a41",
  "submission_contents": [
    {
      "item": "Kestrel K4 pump firmware",
      "version": "4.2.0-rc3",
      "path": "fw/"
    },
    {
      "item": "Kestrel Library Manager",
      "version": "3.1.0",
      "path": "libmgr/"
    }
  ],
  "not_in_this_release": [
    {
      "item": "Kestrel Link",
      "version": "2.6",
      "note": "own repository, own release"
    }
  ],
  "previous_release_in_field": {
    "version": "4.1.2",
    "released": "2025-02-19",
    "also_still_in_use": [
      "4.1.0",
      "4.1.1"
    ]
  },
  "third_party": [
    {
      "name": "CorvidRTOS",
      "version": "7.3.2",
      "port": "Cortex-M7",
      "supplier": "Corvid Embedded"
    },
    {
      "name": "mbedTLS",
      "version": "3.6.2"
    },
    {
      "name": "LVGL",
      "version": "8.3.11"
    },
    {
      "name": "FatFs",
      "version": "R0.15"
    }
  ],
  "rtos_cfg": {
    "CFG_TICK_HZ": 1000,
    "CFG_TICK_TYPE_BITS": 32,
    "CFG_TICKLESS_IDLE": 0,
    "CFG_SMP": 0,
    "CFG_MPU": 1,
    "CFG_SOFTWARE_TIMERS": 1,
    "CFG_STREAM_BUFFERS": 0,
    "CFG_EVENT_GROUPS": 0,
    "CFG_QUEUE_STATS": 1,
    "CFG_DYNAMIC_ALLOC": 0,
    "CFG_FPU_LAZY_STACKING": 1
  },
  "task_stacks_bytes": {
    "motor": 2048,
    "alarm": 4096,
    "display": 16384,
    "comms": 8192,
    "logger": 4096,
    "timer_svc": 2048
  },
  "test_suite": "4.2-r2"
}
```
