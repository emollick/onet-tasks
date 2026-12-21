# Audit York plant network devices against baseline

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21746

> **O\*NET task:** Conduct network and security system audits, using established criteria.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check five plant routers and switches against the company's 41-control security baseline and complete the audit workbook with evidence, findings, fixes and scores. |
|:---|:---|
| Employer (invented) | Sandhills Provision Company (beef and prepared foods, 11,000+ employees), Omaha, NE |
| To hand over | Excel audit workbook (checklist, findings, scorecard) |
| Time a person needs from scratch | **22 hours** (three estimates: 18, 22, 22) |
| Left for a person after the AI | **13 minutes**, so 99% of a person's time is saved (three judges: 12 minutes, 13 minutes, 14 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Security Assurance weekly, Tue Aug 11, 2026, Omaha**  
> In the room: Janet Washington, Arjun Brown, Stephanie Munoz (Network Engineering), Dana Morris (IT Compliance). Tyrone Wong dialed in from York.
>
> - Fremont retest done. Nothing open for us.
> - August site is Plant 07, York. Collector ran Monday morning, all five sampled devices, no errors.
> - Dana needs the York workpaper on file for the quarter. She will trace results back to the config, so evidence has to be quoted, not described.
> - Tyrone has a sanitation window Sat Aug 22, 10 pm to Sun 6 am. Plant network can go down then. Outside it, nothing that drops a line.
>
> **ACTION, Arjun: York network device audit. Due Fri Aug 14.**
>
> Audit the five sampled devices against NET-STD-014 Rev 4.1 and complete the workpaper. One Excel workbook, laid out the way section 7 says: checklist, findings, scorecard. Date it August 14.
>
> Stephanie's team will paste your corrective config straight from the findings sheet. Make it right for the box it goes on. For each fix, mark whether it can go in during production or has to wait for the window, and why.
>
> Work from the captures. No logging in to York gear this week, they're at full kill.
>
> No memo. The workbook is all I want. Name it `P07-York_NET-STD-014_workpaper_2026-08.xlsx`.
>
> Files:
> - NET-STD-014 Rev 4.1 (PDF)
> - York network inventory, with the VLAN plan and IT-OT conduit register
> - Exceptions and last audit's findings
> - Five device captures from Aug 10 (YRK-WAN-RTR01, YRK-CORE-SW01, YRK-IDF1-SW01, YRK-IDF3-SW01, YRK-OT-SW01)
>
> Janet  
> jwashington@sandhillsprovision.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-STD-014\_Rev4.1\_Network\_Device\_Security\_Baseline.pdf](inputs/NET-STD-014_Rev4.1_Network_Device_Security_Baseline.pdf) · PDF, 15 KB
- [NET-STD-014\_exceptions\_and\_findings\_register.xlsx](inputs/NET-STD-014_exceptions_and_findings_register.xlsx) · Excel workbook, 8 KB
- [P07\_York\_network\_inventory.xlsx](inputs/P07_York_network_inventory.xlsx) · Excel workbook, 9 KB
- [YRK-CORE-SW01.txt](inputs/YRK-CORE-SW01.txt) · text, 37 KB
- [YRK-IDF1-SW01.txt](inputs/YRK-IDF1-SW01.txt) · text, 39 KB
- [YRK-IDF3-SW01.txt](inputs/YRK-IDF3-SW01.txt) · text, 32 KB
- [YRK-OT-SW01.txt](inputs/YRK-OT-SW01.txt) · text, 21 KB
- [YRK-WAN-RTR01.txt](inputs/YRK-WAN-RTR01.txt) · text, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P07-York\_NET-STD-014\_workpaper\_2026-08.xlsx](output/P07-York_NET-STD-014_workpaper_2026-08.xlsx) · Excel workbook, 36 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Janet,
>
> The York workpaper is finished: checklist, findings and scorecard, dated August 14. York rates **Non-conforming at 80.6%**, with 31 findings: 2 Critical, 9 High, 15 Medium and 5 Low. Five are repeats.
>
> | Device | Conformance | Findings | Rating |
> |---|---|---|---|
> | YRK-WAN-RTR01 | 80.6% | 6 | Non-conforming |
> | YRK-CORE-SW01 | 78.1% | 7 | Non-conforming |
> | YRK-IDF1-SW01 | 90.9% | 3 | Conforming with findings |
> | YRK-IDF3-SW01 | 84.8% | 5 | Non-conforming |
> | YRK-OT-SW01 | 67.7% | 10 | Non-conforming |
>
> **Most urgent**
> - **`yrkadmin` is back on the core (Critical, due Aug 28).** Last year's finding on it was closed as removed. It also made the last change on that switch, on March 16.
> - **Office PCs can open RDP to the refrigeration HMI (High, due Sep 13).** The rule has no registered conduit. Its remark reads "temp Elkhorn Refrig commissioning 3/16 TW", the same date as that last change, so ask Tyrone.
> - **The v2c community on IDF3 is still there (Critical, due Aug 28).** It is open from the last audit.
>
> **Window, Aug 22:** three fixes wait for it; the other 28 can go in during production.
> - The IDF3 software upgrade reloads the switch. This is the only window set before its September 13 due date.
> - The other two are trunk changes on the links to OT-SW01 and OT-SW03.
>
> **For Stephanie's team**
> - I wrote the config from the captures and have not tested it on a device. Some blocks start with a "CHECK FIRST" note.
> - **BGP limit on the router:** 1000 routes is my assumption, because the capture doesn't show the route count.
> - **VLAN list for the OT-SW03 trunk:** 30, 31 and 90 are copied from the other two OT trunks. OT-SW03 wasn't sampled, so confirm them first.
>
> **For Dana**
> - Evidence is quoted with capture line numbers. I masked stored passwords, keys and hashes because some can be reversed.
>
> **For you to decide**
> - EX-2026-009 covers the old software on OT-SW01, so I marked it Excepted. Its compensating measure says "jump hosts only, no user ports", but the switch also admits the management server network and has a laptop dock port. Do you want to take that up with Kelly Riley?
>
> The file is `output/P07-York_NET-STD-014_workpaper_2026-08.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 13 minutes | 2 | 0 |
| Without it | 3 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The audit results, fixes and scores I checked hold up. One exception number points to another plant's waiver, and the compliance reader will trace it, so it must be corrected before filing. The result itself stays the same.
  - On the checklist's ARP inspection row for switch YRK-IDF3-SW01, change exception number EX-2026-012 to EX-2026-004 in both the evidence text and the exception column. (3 minutes)
- **3 minutes** (counts). The audit results, fixes, dates and scores hold up against the device files. One waiver number points to another plant's waiver, and the compliance reviewer will trace it, so it must be corrected before filing.
  - On the checklist's ARP inspection row for switch YRK-IDF3-SW01, change the exception number from EX-2026-012 to EX-2026-004 in both places it appears. (3 minutes)
- **3 minutes**. The audit is thorough, and its results and fixes can be used. One excused gap cites another plant's exception. Compliance will trace results for a filed record, so that number must be corrected; the result and scores stay the same.
  - In the checklist row on ARP inspection for switch YRK-IDF3-SW01, change the exception number from EX-2026-012 to EX-2026-004 in both cells where it appears. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The checklist excuses the ARP inspection gap on switch YRK-IDF3-SW01 under exception EX-2026-012, which is another plant's logging exception. The right number is EX-2026-004. Anyone tracing it would find the result unsupported. *(fact or figure)*

The verdict: A thorough audit workbook: results, scores, severities and due dates are right, evidence is quoted accurately by line, and the fixes suit each device. One approved exception is cited under the wrong number, pointing to another plant, and needs correcting before filing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every one of 205 control checks quotes numbered config lines, and all 31 fixes are device-specific, paste-ready commands with pre-checks and sensible timing. | All 205 checks quote numbered capture lines, and the 31 findings carry device-specific commands with pre-checks and reasoned production-or-window timing. | All 205 checks quote numbered configuration lines, and each of the 31 failures has device-specific commands with sensible timing and pre-checks. |
| What holds it back | The ARP inspection exception on YRK-IDF3-SW01 cites EX-2026-012, another plant's logging exception, instead of EX-2026-004, so that result will not trace. | The ARP inspection exception on YRK-IDF3-SW01 cites EX-2026-012, another plant's logging exception, instead of EX-2026-004, so the compliance trace breaks there. | The ARP inspection result on YRK-IDF3-SW01 cites another plant's exception, EX-2026-012 instead of EX-2026-004, so that result cannot be traced. |
| Why this grade | It catches the expired exception, repeat findings and hidden defaults, with careful fixes ready to paste. One exception number is wrong, but the result and scores still hold and it is a quick correction. | It catches the subtle faults, scores repeats and due dates correctly, and gives fixes engineers can paste. One wrong exception number needs correcting, but the result itself stands; most professionals would leave more errors than that. | The audit is complete, its results and scores hold up, and the fixes are usable and carefully timed. One wrong exception number breaks a compliance trail, but the result itself is right and correcting it takes a minute. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The audit results, scores and nearly all fixes hold up and are well evidenced. But one approval reference points to another plant's exception, and one pre-change check could wrongly tell engineers nobody is using a refrigeration screen.
  - Correct the exception number for switch YRK-IDF3-SW01's missing ARP inspection from EX-2026-012 to EX-2026-004, in both the evidence and the reference column. (4 minutes)
  - Replace the unreliable counter check before the office remote-desktop path is closed: have engineers confirm with Tyrone and the refrigeration team that nobody is connected, then agree a time. (8 minutes)
- **13 minutes** (counts). The results, scores and fixes are sound and well evidenced. But one excused result cites another plant's exception, which Dana would trace, and one safety check could wrongly tell engineers nobody is using the refrigeration screen.
  - Change the exception number for the missing ARP inspection on switch YRK-IDF3-SW01 to EX-2026-004, in both the evidence and the reference column. (3 minutes)
  - Replace the match-counter check before closing office remote access to the refrigeration screen with a reliable one, such as asking Tyrone and checking the screen's own sessions. (10 minutes)
- **14 minutes**. The audit results, scores and fixes hold up. But compliance will trace one excused result to another plant's exception, and one safety check could wrongly tell engineers nobody is using the refrigeration screen. Both are quick corrections.
  - In the checklist row on ARP inspection for switch YRK-IDF3-SW01, replace exception number EX-2026-012 with EX-2026-004 in both the evidence and reference cells. (4 minutes)
  - Rewrite the check before closing the office remote-desktop path: look for live sessions on the refrigeration screen itself and agree a time with Tyrone regardless, not rely on the counter. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The checklist excuses the missing ARP inspection on switch YRK-IDF3-SW01 under exception EX-2026-012, which is another plant's logging exception. The right number is EX-2026-004. The Excepted result is correct, but anyone tracing it finds no support. *(fact or figure)*
2. Before closing the office remote-desktop path to the refrigeration screen, engineers are told to watch a rule's match counter. On this switch model that counter omits traffic filtered in hardware, so it can stay flat during a live session and wrongly suggest nobody is connected. *(does not work)*

The verdict: A thorough, well-evidenced audit: results, scores, severities, due dates and quoted evidence match the source files, and the fixes suit each device. One excused result cites another plant's exception, and one pre-change safety check can miss a live session.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Judges all 205 control checks with quoted, line-numbered evidence, and gives device-specific fix commands with sound timing and service-effect notes. | Judges all 205 device-control pairs with quoted, line-numbered evidence, and gives device-specific fixes with sound timing and impact notes. | Judges all 205 device-control checks with quoted, line-numbered evidence and gives device-specific fixes with sensible production-or-window calls. |
| What holds it back | One excepted result cites another plant's exception number, and the pre-check before closing the refrigeration remote-desktop path can falsely show nobody connected. | One excepted result cites another plant's exception number, and the pre-check for live remote-desktop sessions can falsely show nobody connected. | One excepted result cites another plant's exception number, so the compliance reviewer tracing it finds no support. |
| Why this grade | I found no missed failures; the repeats, due dates and scores I checked hold up, and the fixes are nearly ready to paste. The wrong exception number and weak pre-check are quick corrections that change no result. | I found no wrong result, severity, repeat or due date, and the fixes suit each device. The wrong exception number is a one-cell correction, and the weak check is softened by telling engineers to warn the plant first. | It catches the expired exception, the returned account and the unregistered refrigeration path, with correct severities and usable fixes. The wrong exception number and unreliable counter check are quick corrections that change no result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Judged all 41 controls on all 5 devices from the captures before reading the workpaper: every Pass/Fail/Excepted/N/A result matches (31 fails, 3 excepted, 45 N/A)
- Recalculated conformance: 80.6, 78.1, 90.9, 84.8, 67.7 and site 80.6%. All correct, and the scorecard formulas count the right ranges
- Checked severities, the five repeat upgrades and the 14/30/90/180-day due dates: all correct
- Compared 754 bracketed line citations with the capture files by script: every quoted line matches its line number
- Traced every exception number to the register: EX-2025-022, EX-2025-032, EX-2024-027 and EX-2026-009 are right; the one on YRK-IDF3-SW01 L2-05 is wrong
- Read all 31 corrective blocks for syntax, platform fit, order and effect on service: the commands are sound, but one pre-check on the core does not work as described
- Checked layout, row heights and sample page images: nothing cut off or missing; checklist, findings and scorecard are all present
- Checked message.md counts, dates and device table against the workbook: they agree

Inspector 2:

- Judged all 41 controls on the five devices from the captures: 31 fails, 3 excepted. Every result matches the workpaper.
- Checked all 682 bracketed line-number quotes in the checklist against the capture files by script: every one matches its source line.
- Compared requirement wording with section 4 of the standard: all 41 match.
- Checked the repeat flags, severity uplifts and due dates (Aug 28, Sep 13, Nov 12, Feb 10 2027): all correct, five repeats.
- Recalculated the scorecard and traced its formulas: 80.6 / 78.1 / 90.9 / 84.8 / 67.7 percent and 80.6 percent for the site, all correct. The message figures agree.
- Read every corrective config block for syntax, platform fit and order of commands, and checked the production or window marking: no error I could show.
- Checked every exception number cited against the exceptions register: one is wrong (IDF3 L2-05). The others are right.
- Viewed three of the page images and checked the row heights: no clipped evidence seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Checklist is 205 rows (41 controls x 5 devices): 126 Pass, 31 Fail, 3 Excepted, 45 N/A. Site conformance (126+3)/160 = 80.6%; site rating Non-conforming.
   - The work **agrees**
2. By device (Pass/Excepted/Fail/N/A): RTR01 24/1/6/10 = 80.6%, Non-conforming; CORE 25/0/7/9 = 78.1%, Non-conforming; IDF1 30/0/3/8 = 90.9%, Conforming with findings; IDF3 27/1/5/8 = 84.8%, Non-conforming; OT-SW01 20/1/10/10 = 67.7%, Non-conforming. L2-04 and L2-05 are N/A on OT-SW01 because VLANs 30, 31 and 90 are not DHCP-served.
   - The work **agrees**
3. RTR01 fails: AC-07 (block-for 60), MP-04 (AUX at defaults), SV-03 (Gi0/0/2 lacks no ip proxy-arp), SV-04 (CDP running on Internet interface Gi0/0/1), RT-02 (no maximum-prefix), RT-03 (INET-IN line 96 permits SSH from any). CORE fails: AC-04 (yrkadmin), MP-01 and MP-02 (VTY 16-31 allow telnet, no access-class), MP-06 (HTTPS on; EX-2025-022 expired 2026-06-30), LG-01 (sends to retired 10.2.10.15, lacks 10.2.10.52), L2-03 (Po13, Gi1/0/11, Gi2/0/11 to OT-SW03 have no allowed-VLAN list), RT-05 (OT-OUT line 81 RDP from OFFICE to 10.47.31.25 and OT-IN line 81 return, not in conduit register).
   - The work **agrees**
4. IDF1 fails: LG-02 (buffer 16384), L2-01 (Gi1/0/41-43 SPARE, enabled in VLAN 10), L2-06 (Gi1/0/37 has no 802.1X/MAB). IDF3 fails: MP-07 (v2c community yrkplant-ro), MP-08 (ACL 98 permits 10.47.40.60), LG-04 (NTP not authenticated), L2-04 (DHCP snooping trust on access port Gi1/0/16), SW-01 (17.09.04a, minimum 17.12.04).
   - The work **agrees**
5. OT-SW01 fails: AC-02 (no level 15 command authorization or accounting), AC-04 and AC-05 (type 5 secrets), AC-08 (old Midplains Packing banner), MP-05 (1024-bit RSA), LG-03 (uptime timestamps), LG-05 (no archive log config), SV-01 (Smart Install client on), L2-02 (Po1, Gi1/0/25-26 lack nonegotiate), L2-08 (VTP server).
   - The work **agrees**
6. Excepted: RTR01 RT-04 under EX-2025-032 (DH group 14, to 2026-12-31); IDF3 L2-05 under EX-2026-004 (VLAN 40 only, to 2027-02-28); OT-SW01 SW-01 under EX-2026-009 (15.2(7)E7, to 2027-03-31).
   - The work **differs, and the work is wrong**: IDF3 L2-05 is cited under EX-2026-012; the register shows EX-2026-004. The other two exceptions match.
7. Five repeats go up one level: RTR01 MP-04 Low to Medium, CORE AC-04 High to Critical, IDF3 MP-07 High to Critical, OT-SW01 SV-01 Medium to High, OT-SW01 LG-05 Low to Medium. Final severities: 2 Critical, 9 High, 15 Medium, 5 Low.
   - The work **agrees**
8. Due dates counted from 2026-08-14: Critical 2026-08-28, High 2026-09-13, Medium 2026-11-12, Low 2027-02-10. The IDF3 software upgrade needs a reload and so must wait for the Aug 22-23 window; changes to the OT-SW01 uplink, core Po13 trunk and IDF1 Gi1/0/37 can also interrupt traffic.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
