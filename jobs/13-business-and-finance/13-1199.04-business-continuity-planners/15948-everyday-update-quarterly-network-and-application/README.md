# Update quarterly network and application blueprints

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Business Continuity Planners](../README.md) › everyday assignment for O\*NET task 15948

> **O\*NET task:** Maintain and update organization information technology applications and network systems blueprints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a blood center's network diagram, application dependency map and system register up to date after a quarter of changes, for its disaster recovery binders. |
|:---|:---|
| Employer (invented) | Shunga Valley Blood Center, Topeka, KS |
| To hand over | Two-sheet blueprint drawing (PDF and draw.io) and Excel system register |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order BC-26-0071**  
> **Opened:** July 7, 2026  
> **Requested by:** Glenda Young, Business Continuity Manager  
> **Assigned to:** Bonnie Khoury, Business Continuity Planner  
> **Due:** July 15, 2026  
> **Category:** System blueprints, quarterly update  
> **Subject:** Issue Rev 12 of the network and application blueprints, status as of June 30, 2026
>
> Bonnie,
>
> Please bring the blueprint set up to Rev 12. It was a busy quarter. Three donor centers came off MPLS, North Topeka closed, Junction City opened, DonorDesk went to the vendor's cloud and the phone system was replaced. The binder copies in Topeka and Wichita still show Rev 11, so anyone recovering from them today would be working from the wrong picture.
>
> Attached:
>
> - Rev 11 drawings, PDF and editable draw.io file
> - Rev 11 System Register
> - Q2 change tickets
> - Network monitoring and vCenter exports from the morning of July 1
> - BC-STD-04, our blueprint standard
>
> Please send back:
>
> 1. SVBC_Blueprints_Rev12.pdf, both sheets, 11 x 17, ready to print
> 2. SVBC_Blueprints_Rev12.drawio, the same two sheets, editable
> 3. SVBC_System_Register_Rev12.xlsx, all tabs brought up to date
>
> Salina's second try at SD-WAN is on July 16. Leave it for Rev 13 and show Salina as it was on June 30.
>
> If the exports show something the tickets don't explain, draw it as it is and put it on the Open Items tab with the name of the person who should sort it out. Matthew Richards checks the set after you and will work through that tab with his team, so word each item so they can act on it without calling you.
>
> Leave Checked and Issued blank. I'll have the binders reprinted once Matthew signs.
>
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BC-STD-04\_Blueprint\_Standard.docx](inputs/BC-STD-04_Blueprint_Standard.docx) · Word document, 39 KB
- [SVBC\_Blueprints\_Rev11.drawio](inputs/SVBC_Blueprints_Rev11.drawio) · DRAWIO file, 122 KB
- [SVBC\_Blueprints\_Rev11.pdf](inputs/SVBC_Blueprints_Rev11.pdf) · PDF, 58 KB
- [SVBC\_System\_Register\_Rev11.xlsx](inputs/SVBC_System_Register_Rev11.xlsx) · Excel workbook, 27 KB
- [change\_tickets\_2026-Q2.csv](inputs/change_tickets_2026-Q2.csv) · CSV table, 8 KB
- [netmon\_export\_2026-07-01.xlsx](inputs/netmon_export_2026-07-01.xlsx) · Excel workbook, 10 KB
- [vcenter\_vm\_export\_2026-07-01.csv](inputs/vcenter_vm_export_2026-07-01.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SVBC\_Blueprints\_Rev12.drawio](output/SVBC_Blueprints_Rev12.drawio) · DRAWIO file, 145 KB
- [SVBC\_Blueprints\_Rev12.pdf](output/SVBC_Blueprints_Rev12.pdf) · PDF, 65 KB
- [SVBC\_System\_Register\_Rev12.xlsx](output/SVBC_System_Register_Rev12.xlsx) · Excel workbook, 32 KB

SVBC\_Blueprints\_Rev12.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SVBC_Blueprints_Rev12.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SVBC_Blueprints_Rev12.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Glenda,
>
> Rev 12 is ready for Matthew to check: both blueprint sheets (PDF and editable draw.io) and the System Register, status as of June 30. Checked and Issued are blank. I compared the register with the July 1 exports line by line, and everything on the sheets matches the register. I had no copy of draw.io here, so please have someone open that file once before it is filed.
>
> **Two Tier 1 applications no longer have a full DR copy in Wichita**
> - **LabBridge:** it moved to a new server in April, and that server has no replica. An old LabBridge 5.2 replica from April 26 is still there and could be started by mistake.
> - **OrderLink:** its database moved to the shared SQL cluster in May, and the cluster has no replica. The move also raises the cluster to Tier 1.
>
> Both would have to be restored from the nightly backup copy, against an 8-hour target.
>
> **Open Items**
>
> | No. | Item | Owner |
> |---|---|---|
> | OI-09 | LabBridge server has no replica | Rebecca Gomez |
> | OI-10 | SQL cluster has no replica | Rebecca Gomez |
> | OI-11 | Old LabBridge replica still in Wichita | Rebecca Gomez |
> | OI-12 | Old OrderLink database server is past its June 20 delete date | Rebecca Gomez |
> | OI-13 | Lab switch HQ-LAB-SW2 is in service with no ticket | Michael Peterson |
> | OI-14 | Power BI server HQ-BI-01 is in service with no ticket | Rebecca Gomez |
>
> - **Closed:** OI-07, because CryoWatch now has a replica.
> - **Still open:** OI-08, until Salina moves. Salina is shown on MPLS.
>
> **From you:** the Power BI server needs a tier from the business impact analysis. It is drawn as TBD until then.
>
> **Worth knowing**
> - **Junction City:** it runs on one cellular circuit, so I flagged that circuit as a single point of failure. The Kaw Fiber line is due August 14 and is not drawn.
> - **Single points of failure:** there are now five, down from eight.
>
> **Judgment calls for Matthew to confirm**
> - OrderLink is marked NO REPLICA because its database has none, although its web server does.
> - The OrderLink database feed keeps its number, IF-13, because only the server changed.
> - The Power BI feed is listed as SQL on port 1433, which is my assumption. OI-14 asks Rebecca to confirm it.
> - I added the BKP mark to vCenter, Network monitoring, File services and Intranet. The standard calls for it, and Rev 11 left it off.
>
> Bonnie
>
> Files are in output/:
> - SVBC_Blueprints_Rev12.pdf
> - SVBC_Blueprints_Rev12.drawio
> - SVBC_System_Register_Rev12.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both drawings and the register match the change tickets and system exports, and the open items can be acted on. Two small updates are missing from the history summary but recorded correctly elsewhere, so nobody would recover wrongly.
- **Nothing** (counts). The drawings and register match the quarter's tickets and system exports, and the open items are clear enough to act on. The history note skips two minor software updates, but the register itself shows both correctly.
- **Nothing**. The drawings and register match the tickets and system exports, and unexplained items are clearly assigned. Two small updates are missing from the change summary, but the register entries themselves are correct, so nobody would be misled.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The register's revision history for Rev 12 leaves out two changes made elsewhere in the register: the HemaTrack update from 8.4.1 to 8.4.3 and the DocuQual server's upgrade to Windows Server 2022. Both should be listed. *(missing)*

The verdict: The drawings and register match the tickets and July 1 exports, show Salina correctly, and flag missing replicas and unticketed equipment with clear, assigned actions. The only slip is a revision history that omits two software upgrades recorded elsewhere in the register.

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
| What it does best | It catches the hidden recovery gaps, such as LabBridge and the shared database having no replica, and turns each into an owned, actionable item. | It catches every gap between tickets and exports, including the lost LabBridge and OrderLink replicas, and writes each as an open item with owner, fix and closing test. | It catches what the tickets hide, such as lost replicas and unticketed equipment, and turns each into an open item the team can act on. |
| What holds it back | The Rev 12 revision history omits two minor register changes: the HemaTrack patch and the DocuQual server upgrade. | The Rev 12 revision history leaves out the HemaTrack patch and the DocuQual server upgrade, though both are correct elsewhere in the register. | The Rev 12 revision history leaves out the HemaTrack patch and the DocuQual server upgrade, though both are correct elsewhere in the register. |
| Why this grade | Drawings and register match the tickets and exports, Salina is correctly left unchanged, and unexplained equipment is drawn and assigned to someone. Most professionals would miss at least one of these traps; the only slip is trivial. | Both drawings and the register match the tickets, exports and standard, with Salina correctly left alone. It finds hidden recovery gaps many planners would miss. The only slip is two small changes missing from the revision history. | Drawings and register match the records and the house standard, including traps most people would partly miss, such as Salina's failed move and the database cluster's higher priority. Only two minor history entries are missing. It is ready for checking. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both drawings and the register match the quarter's change tickets and the July 1 system exports. They follow the house standard, and unexplained items are logged with named owners and clear actions. It can go to Matthew now.
- **Nothing** (counts). Both drawings and the register match the change tickets and the July 1 system exports, and follow the house standard. Unexplained equipment is drawn and assigned to named people, so it can go straight to Matthew for checking.
- **Nothing**. Both drawings and the register match the change tickets and July 1 exports. Salina is shown correctly, unexplained equipment is drawn and assigned to named people, and the sign-off boxes are blank. It can go to Matthew for checking.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawings and register match the change tickets and the July 1 exports. They correctly flag two critical systems with no standby copy in Wichita and give the IT team clear follow-up items. No mistakes were found.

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
| What it does best | It catches two critical applications that lost their disaster-recovery copies this quarter and writes open items the IT team can act on directly. | It catches that two critical applications lost their full recovery copies, and gives each open item an owner, an action and a closing test. | It catches every mismatch between tickets and exports, including two critical applications without Wichita replicas, and gives each a named owner and closing step. |
| What holds it back | The editable drawing was never opened in draw.io, so someone must check it before filing, and a few drawing markers sit tight. | The editable drawing was never opened in draw.io, so someone must check it before filing, and a few change triangles crowd labels. | The editable drawing was never opened in draw.io, and some change triangles sit on top of lines and crowd labels. |
| Why this grade | Drawings and register match the tickets and system exports, Salina is correctly left unchanged, and unexplained equipment is logged with owners. It also surfaces hidden recovery gaps many planners would miss. No mistake that matters was found. | Drawings and register match the change tickets and system exports, follow the house standard closely, and leave Salina as asked. Hidden recovery gaps are found and explained. Most experienced planners would miss or muddle at least one of these. | Drawings and register match the tickets and system exports, follow the house standard closely, and expose real recovery gaps. Most experienced planners would miss at least one of these details. Remaining flaws are cosmetic. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every network device and physical host in the register with the July 1 monitoring export (model, serial, IP, site): all match, and only access points and the UPS are left out, as the standard requires
- Compared the Links tab with the Neighbors export as a set: no differences once access points are excluded
- Compared every VM in the register with the vCenter export (OS, IP, creation month, replica status): all match, and only test, template, replica and powered-off VMs are left out
- Traced each Q2 ticket to the register and drawings: SD-WAN moves, TNO closure, JCT opening, Salina back-out, DonorDesk, ClearTone, OrderLink database, HQ-ESX-04 and the private line are all correct
- Worked out the single points of failure from the WAN note: HQ-RTR-01, ICT-SW-01, PT-MPLS-5501, PT-MPLS-5506 and TC-LTE-7714. That is five, down from eight, and matches
- Checked tiers and DR marks against BC-STD-04: SQL cluster raised to Tier 1, LabBridge, OrderLink and SQL marked NO REPLICA, CryoWatch marked DR, Power BI marked TBD. All correct
- Checked App, IF and open item numbering: IF-11 and IF-13 kept, IF-23 to IF-28 and APP-18/19 new, none reused. Correct
- Checked Retired tab dates and ticket numbers against the ticket close notes: correct
- Checked open items OI-07 to OI-14 for facts, dates, disk sizes and owners: correct, and each states an action and a closing condition
- Checked the Cover formulas and their ranges: they cover all rows, and the counts agree with the tabs
- Checked the PDF: two pages at 11 x 17, smallest text 7.2 pt, legend, title and revision blocks present, Checked and Issued blank, no unreadable overlaps
- Parsed the draw.io file: two sheets, valid XML, no broken connections, and the same content and arrow directions as the PDF and Interfaces tab
- Rendered the register to 14 printed pages: no cut-off text on the pages viewed (Applications, Servers, Network, Circuits, Retired, Open Items, Revisions)
- Checked the claims in the cover message against the files: they hold

Inspector 2:

- Compared every physical device in the register (model, serial, IP) with the July 1 network monitoring export: all match, none missing or extra apart from access points and the UPS, which the standard leaves out
- Compared all 40 register links (ports and speeds) with the Neighbors export: exact match
- Compared every VM (OS, IP, creation month, replica status) with the vCenter export: all match; only the test VM, the template, the replicas and the powered-off HQ-ORD-DB01 are left out of the in-service list, as the standard requires
- Compared Rev 11 and Rev 12 cell by cell against the Q2 tickets: every change traces to a ticket or to an as-found export item, and Retired dates and ticket numbers are right
- Salina: shown on PT-MPLS-5506 with SAL-RTR-01, as it was on June 30; the failed Kaw Fiber circuit and Junction City's undelivered circuit are not drawn
- Worked out single points of failure from the WAN note: HQ-RTR-01, ICT-SW-01, PT-MPLS-5501, PT-MPLS-5506 and TC-LTE-7714, five in all, down from eight; matches the register, sheet N-1 and the message
- Tiers: SQL cluster raised to Tier 1, HQ-LAB-SW2 Tier 1 (VLAN 12), ClearTone takes over the PBX's Tier 2, HQ-BI-01 TBD with a dashed border and no fill; all follow BC-STD-04
- DR marks: LabBridge, OrderLink and SQL cluster NO REPLICA, CryoWatch DR, other HQ servers BKP; matches the replicas in ICT-DR
- Interface numbering: IF-13 and IF-11 kept, IF-08, 09, 14 and 16 retired, IF-23 to IF-28 new; follows the standard, and ports and frequencies match the tickets
- A-1 arrows: source, target and direction of every flow in the draw.io file match the Interfaces tab
- Open items OI-09 to OI-14 cover every unexplained item in the exports, with a suitable owner, an action and a closing condition; OI-07 properly closed
- Cover formulas recalculated: 17, 30, 26, 14, 40, 24, 7, 7 open items and 5 single points of failure; all correct
- PDF: two 11 x 17 landscape pages, smallest text 7.2 pt, legend, title and revision blocks present, Checked and Issued blank, Rev 11 triangles gone, nothing unreadable
- draw.io file parses as two sheets with no duplicate IDs or dangling connectors, and its text matches the PDF; not opened in draw.io itself

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. In-service counts for Rev 12: 16 applications, 30 servers and hosts (21 VMs, 9 physical), 26 network devices, 14 circuits, 40 links, 7 sites. Rev 11 items plus implemented tickets, checked against the July 1 exports. APs, UPS, test VM, template and the powered-off HQ-ORD-DB01 are left out.
   - The work **differs, and the work is right**: Lists 17 applications: the undocumented Power BI gateway is entered as APP-19, as found. All other counts match.
2. WAN on June 30: MHK, EMP and LAW (new address, 3300 Iowa St) each have a FortiGate 40F with broadband plus LTE (KF-BB-41102/TC-LTE-7710, NV-BB-6038/TC-LTE-7711, KF-BB-41127/TC-LTE-7712). TNO is gone. JCT is added on TC-LTE-7714 only. Salina stays on SAL-RTR-01 and PT-MPLS-5506 because CHG-26-0122 was backed out. KF-BB-41131 and KF-BB-41140 are not drawn. KF-EPL-30811 at 1 Gb replaces KF-EPL-30655. PT-PRI-2207 is removed, HQ-VGW-01 stays.
   - The work **agrees**
3. Single points of failure drop from 8 to 5: HQ-RTR-01, PT-MPLS-5501 and PT-MPLS-5506 (Salina still depends on each), TC-LTE-7714 (the only circuit at Junction City), and ICT-SW-01. Flags come off the four retired site MPLS circuits.
   - The work **agrees**
4. HQ-SQL-01 and HQ-SQL-02 move from Tier 2 to Tier 1, because the Tier 1 OrderLink database moved onto the shared cluster (CHG-26-0151) and BC-STD-04 section 3 gives a server the tier of its most critical application.
   - The work **agrees**
5. Three Tier 1 servers have no replica at ICT and must be marked NO REPLICA with open items: HQ-LAB-MW02 (the ICT cluster still holds only HQ-LAB-MW01\_replica, last restore point April 26), HQ-SQL-01 and HQ-SQL-02. HQ-TMP-01 now has a replica, so CryoWatch changes to DR.
   - The work **agrees**
6. Interfaces: IF-08, IF-09, IF-14 and IF-16 are retired. Six new ones start at IF-23: DonorDesk to Meridian, Meridian to HemaTrack (TCP 6673), HemaTrack to Meridian (TCP 6674), Meridian to DonorDesk, DonorDesk sign-in with Entra ID, and CryoWatch to ClearTone (TCP 5061). IF-01, IF-02, IF-11 and IF-13 keep their numbers with new endpoints. That gives 24 active, or 25 if the HQ-BI-01 read of HQ-SQL-AG is numbered.
   - The work **differs, and the work is right**: Entra sign-in is noted, not numbered, matching Rev 11's treatment of sign-ins. Power BI feed is numbered, giving 24.
7. Found in the exports without a ticket, so drawn and listed as open items: HQ-LAB-SW2 (C9300-24P, 10.20.30.24, linked to HQ-LAB-SW1 Gi1/0/46, Tier 1 because it carries VLAN 12) and HQ-BI-01 (10.20.10.58, Power BI gateway for Mark Tesfaye, tier TBD).
   - The work **agrees**
8. Open items: OI-07 closes (CHG-26-0169, June 9). OI-08 stays open for Salina only. New items from OI-09 cover HQ-LAB-SW2, HQ-BI-01, the HQ-LAB-MW02 replica and leftover HQ-LAB-MW01 replica, the SQL cluster replica, and HQ-ORD-DB01, still present after its June 20 delete date.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [15948-everyday](../../../../grader-tests/15948-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
