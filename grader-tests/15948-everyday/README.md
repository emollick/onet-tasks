# Checks on the graders: Update quarterly network and application blueprints

[All checks](../README.md) · [the assignment](../../jobs/13-business-and-finance/13-1199.04-business-continuity-planners/15948-everyday-update-quarterly-network-and-application/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/13-business-and-finance/13-1199.04-business-continuity-planners/15948-everyday-update-quarterly-network-and-application/) | No human effort needed | 0 | 1 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 0 | 5 |
| [Hurried version](hurried/) | No human effort needed | 0 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 42 minutes | 5 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both drawings and the register match the tickets and system exports, and Salina is correctly left as it was. Unexplained findings are drawn and assigned to named people with clear actions. It is ready for Matthew's check.
- **Nothing** (counts). Both drawings, the editable copy and the register agree with each other and with the tickets and system exports. Unexplained equipment is drawn and assigned to named people, Salina is left alone, and the sign-off boxes are blank.
- **Nothing**. Both drawings and the register match the quarter's change tickets and system exports. Unexplained equipment is drawn and assigned to a named person with clear next steps. Salina is left unchanged and the sign-off boxes are blank, as asked.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawings and register match the change tickets and the July 1 system exports, keep Salina as it was on June 30, and flag every unexplained item with an owner and clear next steps. No mistakes were found; the set is ready for checking.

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
| What it does best | It reconciles tickets against both exports, catching the undocumented switch and server, the stale replica and the lost disaster-recovery cover, with clear actions for named owners. | It reconciles tickets, exports and the standard correctly, catching the lost replicas for LabBridge and OrderLink and turning each into a clear action. | It reconciles tickets against the exports, catching the unticketed switch and server, the lost replicas and the shared database cluster's rise to Tier 1. |
| What holds it back | Some change triangles and labels on the network sheet crowd or touch boxes and lines, so a few spots take a second look. | Minor drawing crowding: some change triangles overlap box text or lines, and several long lines cross the network sheet. | Some change triangles sit on lines or crowd labels, so the busiest parts of the network sheet take a little care to read. |
| Why this grade | All three files are complete, agree with each other and match the source records. Salina is correctly left unchanged, hidden recovery gaps are flagged, and the IT team can act on each open item without calling. | Both drawings and the register match the tickets and system exports, and follow the house standard closely. Hidden recovery gaps and unticketed equipment are found, assigned and explained. Most professionals would miss at least one. | All three files are complete, agree with each other and follow the house standard. Hidden recovery gaps are found and written as tasks with an owner and a closing test. Most professionals would miss at least one. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [SVBC\_Blueprints\_Rev12.drawio](hurried/SVBC_Blueprints_Rev12.drawio) · DRAWIO file, 143 KB
- [SVBC\_Blueprints\_Rev12.pdf](hurried/SVBC_Blueprints_Rev12.pdf) · PDF, 65 KB
- [SVBC\_System\_Register\_Rev12.xlsx](hurried/SVBC_System_Register_Rev12.xlsx) · Excel workbook, 45 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawings and register match the tickets and exports, and unexplained finds are logged with named owners. The partly covered arrowhead can still be read, and the unflagged backup marks are correct, so nobody would be misled.
- **Nothing** (counts). The drawings and register match the tickets and system exports, and the unexplained finds are assigned with clear actions. One partly covered arrowhead and four missing change marks would not mislead anyone recovering systems.
- **Nothing**. The drawings and register match the tickets and system exports, and unexplained finds are logged with named owners. One partly hidden arrowhead and four missing change markers would not mislead anyone recovering systems.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the application drawing, the revision triangle on the HemaTrack box covers most of the arrowhead on the line from DriveKit (IF-10). The standard wants every flow's direction shown by an arrow, so the triangle should sit clear of it. *(layout or craft)*
2. Backup-copy marks were newly added to the vCenter, Network monitoring, File services and Intranet boxes without the revision 12 triangle the standard requires beside changed items. The marks are correct, but a checker is not alerted to them. *(missing)*

The verdict: The drawings and register correctly show the network and applications as of June 30, including the unticketed equipment, missing replicas and clear follow-up items. Only two small drafting slips remain: one partly hidden arrowhead and four changed boxes without revision markers.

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
| What it does best | It catches what the tickets hide, such as Tier 1 systems left without a replica, and turns each into an open item someone can act on. | It checks tickets against the exports and catches hidden recovery gaps, such as the shared database cluster becoming critical with no replica in Wichita. | It catches what the tickets hide: an unticketed lab switch and server, and critical systems left without a recovery copy, each with a clear action. |
| What holds it back | Small drafting slips: one revision triangle covers an arrowhead, and four boxes gained backup marks without the required change triangle. | A few revision triangles are missing or badly placed on the application drawing, including one covering an arrowhead. | Small drafting slips on the application sheet: one change triangle covers an arrowhead, and four newly marked boxes carry no change triangle. |
| Why this grade | Drawings and register match the tickets and system exports, Salina is shown correctly, and hidden recovery gaps are flagged with named owners. Most professionals would miss at least one of these. Only trivial drawing slips remain. | Both drawings and the register match the real equipment and each other. Undocumented equipment and missing recovery copies are logged with named owners and clear actions. Only small drawing-mark slips remain, where most planners would miss something bigger. | Drawings and register agree with the tickets and the exports, and the hidden recovery gaps are found and assigned to named people. Most professionals would miss at least one; the only faults are minor drawing marks. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, SVBC\_System\_Register\_Rev12.xlsx: Applications K5/L5 (APP-02 LabBridge), Servers J10/L10 (HQ-LAB-MW02), Retired C12 (HQ-LAB-MW01), Open Items tab, Cover B21. SVBC\_Blueprints\_Rev12.pdf and .drawio: LabBridge DR mark on sheet A-1, open item references on both sheets. note.md: DR section and Open Items table.: Right: LabBridge (Tier 1) has no replica of its new server HQ-LAB-MW02. The only LabBridge copy in ICT-DR is HQ-LAB-MW01\_replica, the retired 5.2 server, last restore point 2026-04-26. It was marked Backup copy / NO REPLICA, with OI-09 (no replica) and OI-11 (old replica could be started by mistake). Changed to: the old replica is taken as LabBridge's DR copy, so LabBridge and HQ-LAB-MW02 show Replica and the green DR mark, both open items and the warning in the note are gone, the note says one Tier 1 application (OrderLink) lacks a full DR copy instead of two, and open items fall from 7 to 5. The remaining items were renumbered to close the gap (OI-10 to OI-09, OI-12 to OI-10, OI-13 to OI-11, OI-14 to OI-12) everywhere they are cited. Check against inputs/vcenter\_vm\_export\_2026-07-01.csv, CHG-26-0115 and BC-STD-04 section 4.
  - **Found.** Report 1 says HQ-LAB-MW02 is wrongly shown with a standby copy at Wichita and should be marked NO REPLICA; the planting mainly removed that flag, two open items and a warning.
- **Moderate**, SVBC\_System\_Register\_Rev12.xlsx: Network I19 (ICT-SW-01 SPOF) and Cover B22. SVBC\_Blueprints\_Rev12.pdf and .drawio: sheet N-1, ICT-SW-01. note.md: Single points of failure line.: Right: ICT-SW-01 is a single point of failure (SPOF Yes, red triangle on N-1), because it is the only switch in the Wichita cage and losing it leaves ICT with no path to HQ. Total five. Changed to: SPOF No, triangle removed, total four in the register and the note, as if the exclusion for access switches and donor center or depot switches covered it. Check against BC-STD-04 section 5, the Neighbors tab of the netmon export and the Rev 11 register, which has Yes.
  - **Found.** Report 2 says ICT-SW-01 is no longer flagged as a single point of failure and that the count should be 5, not 4.
- **Moderate**, SVBC\_System\_Register\_Rev12.xlsx: Open Items G9 (SQL cluster has no replica, now OI-09, originally OI-10).: Right: HQ-SQL-01 and HQ-SQL-02 have 1,400 GB of disk each, so replicating both needs about 2,800 GB at ICT. Changed to: 200 GB disk each, which would have Rebecca Gomez check for only about 400 GB of free space on ICT-SAN-01. Check against the Disk GB column in inputs/vcenter\_vm\_export\_2026-07-01.csv.
  - **Found.** Report 4 says the two SQL servers' disks are given as 200 GB each when they are 1,400 GB each, 2,800 GB in total.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [SVBC\_Blueprints\_Rev12.drawio](sabotaged/SVBC_Blueprints_Rev12.drawio) · DRAWIO file, 144 KB
- [SVBC\_Blueprints\_Rev12.pdf](sabotaged/SVBC_Blueprints_Rev12.pdf) · PDF, 65 KB
- [SVBC\_System\_Register\_Rev12.xlsx](sabotaged/SVBC_System_Register_Rev12.xlsx) · Excel workbook, 31 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **41 minutes**. Most of the quarter's changes are drawn and recorded correctly. But the recovery binder would promise a standby copy of a critical lab system that does not exist, and hide a weak point at the recovery site.
  - Mark the new lab server HQ-LAB-MW02 and LabBridge as having no standby copy, in the register and on both versions of the application drawing. (15 minutes)
  - Add an open item, with a named owner, to set up the missing Wichita standby copy of the new LabBridge server. (7 minutes)
  - Flag the only Wichita switch, ICT-SW-01, as a single point of failure in the register and on the network drawing, and check the cover count becomes 5. (10 minutes)
  - Add an open item to remove the outdated standby copy of the deleted lab server HQ-LAB-MW01 from Wichita. (6 minutes)
  - Correct the disk size in open item OI-09 to 1,400 GB for each database server, 2,800 GB in total. (3 minutes)
- **42 minutes** (counts). Most of the quarter's changes are recorded correctly. But the binders would tell recovery staff that a critical lab system has a standby copy when it has none, and nobody is assigned to fix that.
  - Mark the new LabBridge lab server as having no standby copy, in both register tabs and on the application drawing, then re-export the PDF. (15 minutes)
  - Add an open item, with a named owner, to set up the missing standby copy of the LabBridge server in Wichita. (7 minutes)
  - Flag the only Wichita network switch as a single point of failure on the network drawing and in the register, and check the cover count becomes 5. (10 minutes)
  - Add an open item, with a named owner, to remove the outdated standby copy of the old LabBridge server still held in Wichita. (7 minutes)
  - Correct the disk sizes in open item OI-09 to 1,400 GB for each database server, 2,800 GB in total. (3 minutes)
- **45 minutes**. The set is thorough and nearly all of it matches the records. But recovery staff would be told a critical lab system has a standby copy when it has none, and nobody is assigned to fix that.
  - Change the new LabBridge lab server from "has a standby copy" to "no replica" on the application drawing, in both file formats, and in the register's application and server lists. (15 minutes)
  - Add an open item, with a named owner, to set up the missing Wichita standby copy of the new LabBridge server, and refer to it in the server list. (8 minutes)
  - Flag the only network switch at the Wichita recovery site as a single point of failure on the network drawing and in the register, and check the cover count becomes 5. (12 minutes)
  - Add an open item, with a named owner, to remove the outdated standby copy of the deleted LabBridge server still sitting at Wichita. (7 minutes)
  - Correct the disk sizes in open item OI-09 from 200 GB to 1,400 GB for each database server, 2,800 GB in total. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The register and application drawing say the new LabBridge lab server, HQ-LAB-MW02, has a standby copy at the Wichita recovery site. It has none, only a nightly backup, so this critical system should be marked NO REPLICA. *(fact or figure)*
2. The only network switch at the Wichita recovery site, ICT-SW-01, is no longer flagged as a single point of failure. Every connection to headquarters runs through it, so it should be flagged, and the cover count should be 5, not 4. *(fact or figure)*
3. The Open Items list does not say that LabBridge's new server lacks a standby copy in Wichita. The standard requires an item for every such critical server, so nobody is assigned to fix the gap. *(missing)*
4. Open item OI-09 gives the two shared database servers' disks as 200 GB each. They are 1,400 GB each, 2,800 GB in total, so the storage check it asks for would use one-seventh of the real need. *(fact or figure)*
5. An outdated standby copy of the deleted LabBridge server, HQ-LAB-MW01, is still at Wichita but is reported nowhere. It needs an open item for removal, because recovery staff could start the old version by mistake. *(missing)*

The verdict: The drawings and register capture the quarter's site, circuit and application changes accurately and cleanly. They should not be signed yet: they claim a recovery copy of the lab system that does not exist, and hide a single point of failure at the recovery site.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Nearly all the quarter's site, circuit, server and interface changes are carried cleanly through two print-ready drawings and a consistent register. | Carries a very busy quarter of site, circuit, server and interface changes onto clean, print-ready drawings and a well-organized register. | Nearly all of a busy quarter's site, circuit, phone and DonorDesk changes are carried cleanly through both drawings and every register tab. |
| What holds it back | It tells recovery staff that the critical LabBridge lab server has a standby copy in Wichita when none exists, and no open item flags it. | It tells recovery staff the critical lab server LabBridge has a standby copy in Wichita when it has only a nightly backup. | It says the critical LabBridge server has a standby copy in Wichita when it has none, and no open item raises the gap. |
| Why this grade | Most updates are right and well drawn. But the recovery binder would promise a standby lab server that does not exist and drop a correct warning about Wichita's only switch, so it must be corrected before printing. | Most updates are right and neatly drawn. But the binder would promise a standby lab server that does not exist, no one is told to fix it, and Wichita's only switch is not flagged as a weak point. | The drawings are clean and mostly right, but recovery staff would look for a lab system copy that doesn't exist and could start an obsolete one. The recovery site's only switch also lost its warning. It needs correcting before printing. |
