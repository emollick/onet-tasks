# Verify network segmentation and script the fixes

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14669

> **O\*NET task:** Verify stability, interoperability, portability, security, or scalability of system architecture.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace firewall and switch configurations against the company's segmentation standard, complete the annual verification form, and write the change script that fixes what failed. |
|:---|:---|
| Employer (invented) | Deep Fork Measurement Services, LLC, Oklahoma City, OK |
| To hand over | Completed verification workbook (.xlsx) and change script with rollback (.txt) |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Amanda Jones, amanda.jones@deepforkmeasurement.com  
> **To:** Minh Taylor  
> **Date:** Tuesday, March 17, 2026, 8:12 AM  
> **Subject:** FW: 2026 segmentation verification, Arbuckle Plains
>
> Good morning Minh,
>
> It's that time of year again, and I'm so glad this one is in your hands. Samuel's note is below. Could you do our annual segmentation verification against the standard and get it back to me by end of day Tuesday the 24th?
>
> I need two files:
>
> 1. The verification form filled in (.xlsx): cover, flow matrix, policy review and findings. Please show things as they stood in Monday morning's exports, even where it isn't flattering. Samuel has always been good about open items as long as they have dates on them.
> 2. A change script (.txt) for whatever needs fixing on the firewall and the core switch, with rollback. Hassan will paste it in during the Saturday, March 28 window, 6 to 9 AM, and run the connection probes afterward.
>
> Attached are the standard, the blank form, Monday's firewall and switch configs, and the firewall's policy hit counts. If something needs a decision from me, put it in the findings under my name and I'll settle it by Friday the 27th.
>
> Thank you, truly. I know it's a lot of line-by-line reading.
>
> Amanda
>
> ---------- Forwarded message ----------  
> **From:** Samuel Garza, samuel.garza@arbuckleplains.example  
> **Date:** Monday, March 16, 2026, 3:40 PM  
> **To:** Amanda Jones  
> **Subject:** 2026 segmentation verification
>
> Hi Amanda,
>
> Hope spring is treating you all well. Your annual network segmentation verification is due to us by March 31 under section 7 of the measurement services agreement. As before, we need the completed matrix and any open findings with severity, owner and target date.
>
> Thanks for always making this one easy.
>
> Samuel Garza  
> Supplier Risk, Arbuckle Plains Midstream

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DFM-CORE01\_running-config\_2026-03-16.txt](inputs/DFM-CORE01_running-config_2026-03-16.txt) · text, 9 KB
- [DFM-FW01\_7-4\_2795\_202603160700.conf](inputs/DFM-FW01_7-4_2795_202603160700.conf) · CONF file, 35 KB
- [DFM-FW01\_policy\_hits\_2026-03-16.csv](inputs/DFM-FW01_policy_hits_2026-03-16.csv) · CSV table, 3 KB
- [DFM-NS-02-F1\_Segmentation\_Verification\_2026.xlsx](inputs/DFM-NS-02-F1_Segmentation_Verification_2026.xlsx) · Excel workbook, 14 KB
- [DFM-NS-02\_Network\_Segmentation\_Standard\_RevC.docx](inputs/DFM-NS-02_Network_Segmentation_Standard_RevC.docx) · Word document, 161 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DFM-NS-02-F1\_Segmentation\_Verification\_2026.xlsx](output/DFM-NS-02-F1_Segmentation_Verification_2026.xlsx) · Excel workbook, 22 KB
- [DFM-NS-02\_Change\_Script\_2026-03-28.txt](output/DFM-NS-02_Change_Script_2026-03-28.txt) · text, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Amanda, the verification form and the change script are ready. As of Monday morning's exports, 64 of the 73 rows pass and 9 fail. That comes to nine findings: 3 High, 4 Medium and 2 Low, each with an owner and a date.
>
> **Your decision, by Friday, March 27 (F-01, High)**
>
> Should the ops desk's access to the historian end, or be extended? Their exception, EX-03, expired June 30, 2025, but the three PCs still use the access daily.
> - It was meant to last until the same screens were on the new reporting server, MEAS-RPT01. I'd ask Ebony Sullivan whether they are live.
> - If they are, end it. If not, extend it to a fixed date.
> - The standard keeps this out of Hassan's script, so ending it would be a separate change. I expect this to be the only row still failing after the 28th.
>
> **What Hassan will fix on March 28**
>
> | Finding | Severity | Problem |
> |---|---|---|
> | F-02 | High | The customer portal server can reach the reporting server on every service, not just the approved one |
> | F-03 | High | Any lab or facilities device can reach the measurement application; only the lab information system should |
> | F-04 | Medium | Facilities devices can reach the lab freely because a switch filter was never applied |
> | F-05 | Medium | The gas chromatographs still have open internet access under an exception that expired in November |
> | F-06 | Medium | Lab and facilities logs are blocked from the log server |
> | F-07 | Medium | Backups of the reporting server are blocked |
> | F-08 | Low | Three firewall policies don't log every session |
> | F-09 | Low | Two policies disabled last year are due for deletion |
>
> **Before the window**
> - **Log check:** Hassan should do the checks in section 1 of the script by Friday the 27th. F-02 and F-03 close paths something may be using, and the exports can't show that. He'll tell you if he finds anything.
> - **Testing:** I checked the changes and rollback against a model built from Monday's exports, not on the live equipment. His probes on the 28th are the real test.
>
> **Before it goes to Samuel**
> - I entered Minh Taylor as verifier, dated March 17. Please correct the date if needed; the approval date is blank for you.
> - After the 28th, the findings' status column needs updating before the form goes out by March 31.
> - The customer file-transfer list has four entries. The standard doesn't list customer addresses, so I couldn't confirm them.
>
> Files are in output/:
> - DFM-NS-02-F1_Segmentation_Verification_2026.xlsx
> - DFM-NS-02_Change_Script_2026-03-28.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every required check is filled in and agrees with the exported settings. The nine problems have severity, owner and date. The change script fixes the right things, includes rollback, and leaves Amanda's one decision to her.
- **Nothing** (counts). Every rule and flow matches the exported configurations, the nine failures are real and correctly graded, and the one decision is flagged for Amanda. The change script fixes only those items, with checks and working rollback.
- **Nothing**. Every rule and count I traced matches the supplied exports and the standard. The form is complete, the one decision is put to Amanda, and the script's changes, checks and rollback are correct and ready to paste.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form correctly records all 73 checks, 40 firewall rules and 9 findings against the exported configurations. The change script fixes only what the findings call for, with backup, checks and rollback, and leaves the expired exception for Amanda to decide. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every failing path is traced to its real cause, and each fix has a matching paste-ready change, check, probe and rollback. | Every flow and policy is traced correctly to its deciding rule, and each fix has matching paste-ready commands, checks, probes and rollback. | It catches all nine real failures, traces each to its exact rule, and pairs them with a safe, paste-ready change script with per-change rollback. |
| What holds it back | The script is long for a three-hour window, and some checks depend on log searches and test laptops that Hassan must arrange beforehand. | The change script is long, with a lot of pre-checks and probes to get through in a three-hour window. | The change script is long, with many checks and probes to fit into one three-hour window. |
| Why this grade | All 73 checks and 40 firewall rules match the device exports. The expired but still-used access is correctly left for Amanda to decide. The change script is safe, complete and more careful than most professionals would produce. | It finds all the real gaps, including the unapplied switch rule and the blocked logs. It leaves the expired but still-used access for Amanda to decide, and gives Hassan a safe, reversible script. Few professionals would be this thorough. | Every row and policy I checked matches the exported configurations. The expired but in-use access is correctly left for Amanda to decide. The script tests before and after and can be undone piece by piece, beyond usual practice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The results, findings and fixes match the firewall and switch exports and the company standard, and the script includes working rollback. The message's unsupported word "daily" changes no decision, because the expired access was used that same morning.
- **Nothing** (counts). The form is complete and its results match the exported settings. Each fix has matching checks and an undo step. The message's unproven word "daily" changes nothing: the access is expired, recently used and correctly left for Amanda's decision.
- **Nothing**. Every result I traced matches the exported settings, and the fixes and rollback follow the standard. Saying the ops desk uses its access "daily" is slightly overstated, but recent use is clear and Amanda's decision stays the same.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The covering message says the three ops desk PCs use the expired historian access "daily". The export shows only a total of 61,934 hits and a last use on March 16, so daily use by all three is an assumption. *(fact or figure)*

The verdict: The form correctly identifies all nine failures, ties each to its cause and severity, and reviews every firewall rule. The change script fixes what it should, with checks and rollback, and leaves the one open decision to Amanda. Only a trivial overstatement in the message.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It correctly traces all 73 rows and 40 policies, then gives a paste-ready script with pre-checks, expected outputs, probes and matching rollback for each change. | It finds every real gap between the configurations and the standard, then fixes each with a narrow, paste-ready change, check, probe and rollback. | It traces all 73 rows and 40 policies correctly, then ties each fix to a pasteable change, check, probe and exact rollback. |
| What holds it back | The message says the ops desk PCs use the expired access daily, which the exports do not show. | The covering message says all three ops desk PCs use the expired access daily, which the hit counts do not prove. | The message says the ops desk PCs use the historian daily, which the hit counts alone do not prove. |
| Why this grade | Every failure is found, rated by the standard and given an owner and date. The expired but active access is left for Amanda's decision, and the change script is safer and more thorough than most engineers would write. | All 73 checks and 40 firewall policies are correctly judged, the one management decision is kept out of the script, and the engineer gets safe, tested-by-step instructions. Most professionals would miss something or write thinner checks. | Every gap in the network rules was found, rated by the company's own standard and fixed in a safe, ready-to-paste script. The one open decision is put clearly to Amanda. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced all 73 rows against the firewall and switch configs before opening the work: 64 PASS and 9 FAIL (A-28, A-29, D-01, D-17, D-19, D-21, D-22, D-23, C-05). The form matches.
- Expected results after the changes: only D-01 still fails, because policy 43 is on Hold. Matches.
- Compared all 40 Policy Review rows with the config and hit-count file by script (IDs, order, interfaces, addresses, services, logging, last used). No real differences; only added VPN group names and capitalisation.
- Worked out dispositions independently: Keep 29, Correct 7, Disable 1, Hold 1, Delete 2. Matches.
- C-05 scope: 21 enabled policies touch MEAS, SCADA, FIELD or DMZ. Policies 12, 15 and 33 do not log all sessions and the other 18 do. Matches.
- Severities checked against section 7.2: 3 High, 4 Medium, 2 Low. Correct.
- Recalculated figures: 116 days idle on policy 44, about 4.7 percent added logging, 61,934 hits on policy 43. All hold.
- Checked weekdays and dates (March 27, 28 and 30, April 3) and exception expiry dates. Correct.
- Read every firewall and switch block in the change script by eye for syntax, object names and full member and interface lists. No faults; not run on live equipment.
- Checked rollback blocks against the original config, including the full re-creation of policies 2 and 36 and the unset or disable logging values. They restore the March 16 state.
- Checked FAC-IN against the approved FACILITIES flows and the replies for A-05, A-18 and A-26. Applying it inbound breaks none of them.
- Traced the expected before and after values in sections 3, 6 and 7 of the script. Consistent with the config.
- Compared the form with the blank: no pre-filled cells changed and the dropdowns are intact. The page images viewed (1, 4, 5 and 7) are readable.
- Checked the message against the files: counts, findings table, decision request and stated limits are accurate.

Inspector 2:

- Traced all 73 rows independently from the firewall and switch configs: 64 PASS and 9 FAIL (A-28, A-29, D-01, D-17, D-19, D-21, D-22, D-23, C-05), same as the form
- Expected FAIL after changes: D-01 only, because policy 43 is on Hold; matches the form
- Compared all 40 policy rows by code with the config and hit-count file (names, interfaces, addresses, services, logging, last used): no differences
- Dispositions checked against section 7.1: Keep 29, Correct 7, Disable 1, Hold 1, Delete 2; all correct, and policy 43 is kept out of the script as the standard requires
- Severities checked against section 7.2: 3 High, 4 Medium, 2 Low; correct
- C-05 scope recounted: 18 enabled policies log all sessions, and 12, 15 and 33 do not; correct
- Figures recalculated: 116 days idle on policy 44, about 4.7% more sessions logged (stated as about 5%), 61,934 and 93,127 hits; all hold
- Form template text and drop-down lists compared with the blank form: nothing altered or lost
- Change script read line by line against the configs: object names, full member lists, FAC-IN contents and starting values all match
- FAC-IN traced against A-05, A-18, A-26, A-28, A-32 and A-33: applying it inbound on Vlan80 closes D-23 without breaking an approved flow
- Rollback blocks compared with the original config: policies 2, 36, 12, 15, 18, 20, 26 and 44, the backup group and Vlan80 all return to their March 16 state and position
- Policy lookup table (before and after) traced by hand: all ten expected policy IDs are correct
- Dates and weekdays, page images and the message's claims checked: consistent, with nothing unreadable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Flow matrix: 73 rows checked (39 A, 29 D, 5 C). 64 PASS, 9 FAIL as found: A-28, A-29, D-01, D-17, D-19, D-21, D-22, D-23, C-05. After the script only D-01 is still expected to FAIL.
   - The work **agrees**
2. D-21 and D-22 share one cause, High: policy 18 LAB-MEAS-RESULTS has source 'all' on the shared vl254-transit interface, so any LAB or FACILITIES host reaches MEAS-APP01 on tcp 8443. Fix: source LAB-LIMS01 only.
   - The work **agrees**
3. D-17, High: policy 20 WEB-API allows service ALL from DMZ-WEB01 to MEAS-RPT01; A-20 approves tcp 8443 only. Fix: service TCP-8443.
   - The work **agrees**
4. D-01, High: policy 43 OPS-DESK-HIST lets three ops desk PCs reach SCADA-HIST01 on 443 and 3389. EX-03 expired 06/30/2025, but the policy was last used 2026-03-16, so it is Hold: left out of the script, open finding for Amanda Jones to end or extend (decision by March 27).
   - The work **agrees**
5. D-19, Medium: policy 44 TEMP-GC-VENDOR gives the chromatographs any-service internet. EX-02 expired 11/30/2025 and last use was 2025-11-20, so Disable. D-23, Medium: ACL FAC-IN exists on DFM-CORE01 but is not applied to interface Vlan80, so FACILITIES reaches LAB unfiltered. Fix: ip access-group FAC-IN in.
   - The work **agrees**
6. Blocked approved flows, Medium: A-28, policy 26 SYSLOG-IN lacks source interface vl254-transit although its address group already includes LAB and FACILITIES; A-29, GRP-BACKUP-TARGETS lacks MEAS-RPT01, so the backup server cannot reach the new report server. Add each.
   - The work **agrees**
7. C-05, Low: policies 12 and 33 have no logtraffic line (FortiOS default is utm, not all) and policy 15 has logtraffic disable. Set all three to logtraffic all.
   - The work **agrees**
8. Policy review: 40 policies. 29 Keep, 7 Correct (12, 15, 18, 20, 26, 33, and 27 through its address group), 1 Disable (44), 1 Hold (43), 2 Delete (2 and 36, already disabled at the 03/22/2025 verification). Policy 37 is covered by EX-01, current to 12/31/2026. One finding per cause gives 9 findings: 3 High, 4 Medium, 2 Low.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
