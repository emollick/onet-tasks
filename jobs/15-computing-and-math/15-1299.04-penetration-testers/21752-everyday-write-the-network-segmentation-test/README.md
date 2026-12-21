# Write the network segmentation test procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21752

> **O\*NET task:** Develop security penetration testing processes, such as wireless, data networks, and telecommunication security tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a replacement segmentation test procedure and a test matrix that a first-time tester can run to show a fuel card company's payment systems are walled off. |
|:---|:---|
| Employer (invented) | Almaden Cardlock Services, San Jose, CA |
| To hand over | Word test procedure and Excel test matrix |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **1 hour 40 minutes**, so 93.6% of a person's time is saved (three judges: 88 minutes, 1 hour 40 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order SEC-2346**  
> **Queue:** Security & Compliance  
> **Opened:** Mon 3 Aug 2026, 10:40 by Anita Welch  
> **Assigned to:** Omar Mensah, Penetration Tester  
> **Due:** Thu 6 Aug 2026, 17:00  
> **Subject:** New segmentation test procedure, SEC-TP-07 v2.0
>
> Omar,
>
> Please write the replacement for SEC-TP-07, our segmentation test procedure, ready for the H2 2026 test. John Morris, our QSA, told us v1.2 can't be used again. His comments are attached.
>
> Jin Peterson will run the test from your document. Jin hasn't done one of these before, so the steps and commands need to be complete. For John's point 8: Jin holds GPEN (2025), reports to me, and has no admin rights on the firewalls or switches. John will use the same document as the test plan when he samples our evidence.
>
> Fieldwork runs Wed 12 Aug to Wed 26 Aug. The H1 test finished on 27 Feb, so our six months is up on 27 Aug and fieldwork can't run over. Jin is the only tester. Please don't book a site day straight after an HQ night.
>
> I need two files:
>
> 1. **SEC-TP-07_v2.0.docx**: the full procedure, meeting SEC-STD-014 v3.1. Include the sites you picked and why, and a dated schedule for the fieldwork. Keep our document number and control block. Leave the approval line blank for me.
> 2. **SEC-TP-07_test_matrix_2026H2.xlsx**: one row per test pair, with test ID, source, destination, targets, depth, expected result and flow reference, and the planned window. Add empty columns for Jin to record results and evidence.
>
> The notice to the NOC, Payment Ops and Fuel Ops goes out on Friday 7 Aug. I'll take the dates and addresses from your files.
>
> This covers segmentation only. External, internal and wireless tests have their own procedures.
>
> Attached:
> - SEC-TP-07 v1.2
> - SEC-STD-014 v3.1
> - QSA comments, 19 March
> - Network segment register, with the flow register
> - Network overview ND-001
> - HQ-FW01 export and site policy packages, 3 August
> - Test access and device handling notes, 30 July
>
> Anita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-19\_QSA\_comments\_SEC-TP-07.eml](inputs/2026-03-19_QSA_comments_SEC-TP-07.eml) · email, 2 KB
- [HQ-FW01\_export\_2026-08-03.conf](inputs/HQ-FW01_export_2026-08-03.conf) · CONF file, 30 KB
- [ND-001\_network\_overview.png](inputs/ND-001_network_overview.png) · picture, 172 KB
- [SEC-STD-014\_v3.1\_Penetration\_Testing\_Standard.pdf](inputs/SEC-STD-014_v3.1_Penetration_Testing_Standard.pdf) · PDF, 36 KB
- [SEC-TP-07\_v1.2\_Segmentation\_Test\_Procedure.docx](inputs/SEC-TP-07_v1.2_Segmentation_Test_Procedure.docx) · Word document, 38 KB
- [Test\_Access\_and\_Device\_Handling\_Notes\_2026-07-30.pdf](inputs/Test_Access_and_Device_Handling_Notes_2026-07-30.pdf) · PDF, 32 KB
- [network\_segment\_register.xlsx](inputs/network_segment_register.xlsx) · Excel workbook, 17 KB
- [site\_policy\_packages\_2026-08-03.conf](inputs/site_policy_packages_2026-08-03.conf) · CONF file, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SEC-TP-07\_test\_matrix\_2026H2.xlsx](output/SEC-TP-07_test_matrix_2026H2.xlsx) · Excel workbook, 55 KB
- [SEC-TP-07\_v2.0.docx](output/SEC-TP-07_v2.0.docx) · Word document, 67 KB

SEC-TP-07\_v2.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SEC-TP-07_v2.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SEC-TP-07_v2.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anita, both files are ready for your approval: the procedure (21 pages) and the test matrix, which has 256 test pairs.
>
> **Sites**
>
> | Build | Sites | Why |
> |---|---|---|
> | STD | S16 Los Banos | New site |
> | STD | S14 Livermore, S15 Redwood City | Never tested |
> | LNG | S09 Gilroy | Firewall replaced in May |
> | LNG | S06 Hayward | Oldest test date among eligible sites |
>
> S12 Salinas has the oldest LNG date but is closed for canopy work, so it goes to the next cycle.
>
> **Schedule**
>
> | Dates | Where |
> |---|---|
> | Wed 12, Thu 13, Fri 14 Aug | S16, S09, S14 |
> | Mon 17 to Thu 20 Aug, nights | HQ, with rerun time on Thursday |
> | Mon 24, Tue 25 Aug | S15, S06 |
> | Wed 26 Aug | Site reserve, ends 13:30 |
>
> No site day follows an HQ night. For Friday's notice, use Appendix C or the "Windows" sheet. They list the dates, source addresses and targets.
>
> **For you to do**
> 1. **Fill in the approval.** The approval line is blank. The effective date and the v2.0 date say "On approval".
> 2. **Confirm Jin doesn't administer any CDE system.** The standard requires it, and you only mentioned firewalls and switches. Jin has an admin account on jump01, so John may ask.
> 3. **Be ready for a question on changes since February.** The standard requires a segmentation test after each change to the controls. The files show several changes between April and June and no test after them. This test covers them all, but late.
> 4. **Create the evidence vault folder** by Tue 11 Aug. I didn't have its path.
>
> **Deadlines for Jin**
> - **Port-scan exemption:** the change ticket should go in on Fri 7 Aug, and no later than 09:30 on Mon 10 Aug. It must run until 13:30 on 26 Aug. Without it, the firewall will block Jin's laptop and the results won't count.
> - **CDE listeners:** Infrastructure must have the four test VMs on by noon on Tue 11 Aug, because the first site visit needs them.
>
> **Not yet proven:** I had none of the test tools or your network here. I checked the command file with stand-in tools, and its targets and ports matched all 256 rows. Jin runs a bench test on 10 Aug and a listener check on 11 Aug before any live traffic.
>
> **Assumptions**
> - The two test laptops run Linux.
> - The SIEM accepts Splunk-style searches.
> - Jin can't reach the listeners from a site, so those captures start the afternoon before.
>
> Files are in output/:
> - SEC-TP-07_v2.0.docx
> - SEC-TP-07_test_matrix_2026H2.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 40 minutes | 6 | 1 |
| Without it | 55 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **53 minutes**. The plan, site choice, schedule and 256-row test list are sound and match the source records. But the emergency stop and rescan commands could send traffic when forbidden on live payment systems, so they need short fixes first.
  - Make the emergency stop reliable: have the script check the stop flag again immediately before every scan launches, then try it out. (15 minutes)
  - Rename the stop command everywhere it appears, because typing "halt" in a terminal without the script loaded shuts the machine down. (10 minutes)
  - Make the command that rescans missed ports obey the stop flag and permitted hours, and write out the steps for rejoining the right network and recording evidence. (25 minutes)
  - Correct the numbers the tester must see in the set-up check, so a good copy of the script does not look faulty. (3 minutes)
- **55 minutes** (counts). The plan, sites, dates and test list are sound and the notice can go out. But a first-time tester will run this against live payment systems, and the emergency stop and rescan steps are not yet safe.
  - Make the emergency stop reliable: check the stop flag again just before every scan launches, then try stopping during the short ping step. (15 minutes)
  - Rename the "halt" stop command everywhere it appears, because in an unprepared terminal that word shuts the computer down. (10 minutes)
  - Make the command for rescanning missed ports obey the stop flag and permitted hours, and add steps for rejoining the right network and recording evidence. (25 minutes)
  - Correct the set-up check so the supplied command file gives the result the instructions say it must. (5 minutes)
- **60 minutes**. The plan, sites, schedule and 256-row test list are sound. But a first-time tester will follow the commands literally on live payment systems, and the stop command, rescan step and set-up check need short corrections first.
  - Make the emergency stop reliable: have the command file check the stop flag again immediately before every scan launches, then try it on a test machine. (15 minutes)
  - Rename the "halt" stop command everywhere it appears, because in an unprepared terminal the same word shuts the computer down and interrupts evidence recording. (10 minutes)
  - Make the missed-port rescan command obey the stop flag and permitted hours, and write out the steps for rejoining the right network and recording evidence. (30 minutes)
  - Correct the set-up check so the numbers the tester is told to expect match what the supplied command file really prints. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The emergency stop does not always stop. If it is typed during the short ping step or file-name wait before a scan, the full 65,535-port scan still launches. The stop flag should be checked again just before each scan starts. *(does not work)*
2. The stop rule says to type "halt" in any terminal. In a terminal where the command file is not loaded, that is the Linux command that shuts the machine down, losing the captures. It needs another name or a clear warning. *(reasoning or advice)*
3. The command for rescanning missed ports ignores the stop flag and the permitted hours. The steps also omit rejoining the right network and starting captures, so probes could go out at a forbidden time, from the wrong address, or without evidence. *(does not work)*
4. The set-up check says a correct command file must print "20 34 20 56 30 30 12 20 34". The supplied file prints "20 34 20 54 25 25 10 20 34". A first-time tester would fail the check on all six machines and be held up. *(does not work)*

The verdict: The plan is thorough and accurate: sites, all 256 test pairs, expected results and schedule match the source files and rules. The command file needs fixing before use, because its emergency stop and rescan command are unsafe and its set-up check fails.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | All 256 required test pairs are planned with correct targets, limits, expected results and a workable schedule, and evidence is matched from both ends. | All 256 required test pairs are planned with correct sites, dates, limits and expected results, and evidence is collected from both ends. | It plans all 256 required tests with correct sites, dates, expected results and two-ended evidence, answering every point the assessor raised. |
| What holds it back | The supplied command file has flaws: the emergency stop can miss a scan about to start, and the set-up check prints different numbers than promised. | The emergency stop can fail in the seconds before a scan starts, and its name, "halt", shuts the machine down in an unprepared terminal. | The custom command file has untested safety faults: the emergency stop can miss a scan, and the set-up check gives the wrong expected numbers. |
| Why this grade | It answers every auditor comment, picks the right sites, protects fragile devices and fits the dates. The script faults need a short fix before fieldwork, but most professionals would deliver a less complete and less checkable plan. | It answers every auditor complaint, picks the right sites, fits the dates and protects fragile payment equipment. The stop command, rescan step and set-up check need short fixes before fieldwork, but most professionals would deliver a less complete plan. | The plan, site choice, schedule and test list are right and unusually thorough. The script's stop command, rescan step and set-up check need short fixes before a first-time tester uses it near live payment systems. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **88 minutes**. The plan, site choices, schedule and test list are sound. But a first-time tester will run these commands against live payment systems, and the emergency stop and the rescan step could both send traffic that is not allowed.
  - Make the emergency stop reliable: have the script check the stop flag again immediately before every scan launches, then test it. (15 minutes)
  - Give payment terminals their own gentle gap-filling rescan, and make the missing-ports check compare against the 28-port list wherever only that list was scanned. (25 minutes)
  - Complete the gap-filling rescan instructions: check the test window and stop flag, rejoin the right network, record the traffic, and file that evidence. (20 minutes)
  - Change the headquarters jobs so terminals at the two sites are scanned one after the other, and update the wording that describes this. (15 minutes)
  - Correct the expected numbers in the command file check to 20 34 20 54 25 25 10 20 34. (3 minutes)
  - Correct the log volume given to the log system administrator to about 42 million entries, since most probes are sent twice. (5 minutes)
  - Correct the reply to the assessor: 47 of the 256 test pairs have no listener and rely on firewall logs instead. (5 minutes)
- **1 hour 40 minutes** (counts). Sites, schedule, test list and method are sound and complete. But a first-time tester will run these commands against live payment systems, and the emergency stop and terminal rescan can break safety limits. The fixes are small.
  - Make the emergency stop reliable: check for the stop again just before every scan launches, including rescans, then retest the command file. (20 minutes)
  - Give payment terminals their own gentle rescan for log gaps, limited to the 28 permitted ports, and block the faster scan from ever reaching them. (25 minutes)
  - Rewrite the missing-port rescan steps so the tester rejoins the right network, starts recordings at both ends, and checks the test window and stop flag first. (25 minutes)
  - Make the headquarters jobs scan payment terminals at the two sites one after the other, and adjust the instructions and traffic figures that describe this. (15 minutes)
  - Correct the command-file check so the numbers a perfect copy prints match the numbers the tester is told to expect. (5 minutes)
  - Correct the log volume given to the log system administrator from about 22 million to about 42 million entries. (5 minutes)
  - Correct the reply to the assessor: 47 of the 256 tests have no listening device and rely on firewall logs instead. (5 minutes)
- **1 hour 45 minutes**. The sites, schedule, test list and notice details are sound. But a first-time tester will run these commands against live payment equipment, and the emergency stop and rescan steps can break safety limits or lose evidence.
  - Make the script check the emergency stop again immediately before every scan starts, then try it during the wait and ping steps. (20 minutes)
  - Give payment terminals their own gentle rescan that looks only for gaps in the 28 permitted ports, and block the fast rescan from being used on them. (25 minutes)
  - Rewrite the missing-port rescan steps so the tester rejoins the right network, starts a recording, and checks the time window and stop flag first. (25 minutes)
  - Change the headquarters job so payment terminals at the two sites are scanned one after the other, and correct the wording that describes it. (15 minutes)
  - Correct the expected numbers in the command-file check to 20 34 20 54 25 25 10 20 34, or fix the listing so it gives true counts. (5 minutes)
  - Correct the log volume given to the log system administrator to about 42 million entries, with 26 million across the two busiest nights. (10 minutes)
  - Correct the reply to the assessor: 47 of the 256 tests have no listener and rely on firewall logs instead. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The emergency stop can fail. If the tester types halt during the short wait or ping step before a scan, the next full scan still starts. The script should check for the stop again just before each scan launches. *(does not work)*
2. The step for filling gaps in the logs is unsafe for payment terminals. It lists about 65,500 'missing' ports instead of the few from the 28-port list, then sends a faster, forbidden scan type. Terminals need their own gentle rescan. *(does not work)*
3. The check that the command file was copied correctly gives the wrong expected numbers. A perfect copy prints 20 34 20 54 25 25 10 20 34, so a first-time tester would hunt for an error that does not exist on all six machines. *(does not work)*
4. The rescan command for missing ports leaves out key steps: rejoining the right network, starting a capture, and checking the test window and stop flag. Run as written, it may send from the wrong address and leave no usable evidence. *(missing)*
5. Every headquarters inbound job scans payment terminals at two sites at once, though the procedure says it keeps the 'one terminal at a time' limit. The two terminal scans should run one after the other. *(does not work)*
6. The log system administrator is told to expect about 22 million denied connections. Most probes are sent twice, so the figure is about 42 million entries. The two busiest nights alone come to 26 million. *(fact or figure)*

Slips that would do no harm:

1. The summary of replies to the assessor says every test pair has a listener capture and control packet. 47 of the 256 pairs have no listener and rely on firewall logs, as the procedure and workbook say elsewhere. *(fact or figure)*

The verdict: The site choice, 256-pair test list, expected results and schedule are right and well laid out. The command file needs fixing before use: the emergency stop can miss, the rescan step could flood payment terminals, and the setup check fails on a good copy.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | All 256 test pairs, the site choices and a compliant dated schedule are worked out correctly, with evidence required from both ends of each test. | It covers all 256 required test pairs with justified sites, a workable dated schedule, expected results tied to approved flows, and evidence from both ends. | Covers all 256 required test pairs with justified sites, a compliant dated schedule, flow references and evidence from both ends, answering every assessor comment. |
| What holds it back | The custom script has safety gaps: a stop command can be missed between scans, and the gap-filling step suits payment terminals badly. | The command file has safety gaps: a halt can be missed between steps, and the gap-filling rescan is unsafe for payment terminals. | The command file has safety gaps: a stop can be missed just before a scan, and the gap-filling rescan could flood payment terminals. |
| Why this grade | The plan, site sample, dates and test list are right and answer every assessor comment. Several script faults, including an unreliable emergency stop, need a short correction before live use, but the work is otherwise thorough. | The plan, site choices, schedule and test list are right and answer the assessor's comments more fully than most would. Several script faults need fixing before a first-time tester runs it, but they are short corrections. | Site choice, schedule, coverage and pass/fail rules are right and more thorough than most would manage. The scripts need a few safety fixes and a corrected check figure before a first-time tester runs them on live systems. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Site sample worked out from the register (3 STD, 2 LNG): S16, S14, S15, S09 and S06 are right; passing over S12 is right
- Pair count rebuilt from SEC-STD-014 section 4.1: 256, matches the workbook; all IDs are unique
- HQ source names and addresses, probe counts, expected results, flow references and deny policies checked against the register and firewall files: no errors found
- Schedule checked: dates and weekdays, window hours, settlement break, no site day after an HQ night, end on 26 Aug: all correct
- Appendix B command file extracted and run in bash: syntax is clean and its test IDs and windows match all 256 rows
- Section 9.2 step 3 self-check run: it prints 20 34 20 54 25 25 10 20 34, not the numbers the procedure says it must
- hqin W05 22 run with stand-in tools: terminal scans at S16 and S09 ran at the same time
- missing run on a payment terminal log with one port absent: it listed 65,508 ports
- cutlog and the capture filters tested: they work
- Log volume added up from the workbook: 22.1 million distinct probes, about 41.7 million with the planned resend
- Document rendered: 21 pages, readable, no overlaps

Inspector 2:

- Site sample reworked from SEC-STD-014 4.2: S16, S14, S15 and S09, S06 are right, and S12 is correctly passed over
- Pair count rebuilt by group: 56+28+19+76+19+44+14 = 256. The matrix has 256 unique IDs
- Distinct-probe figures recalculated for all 256 rows: all match
- Expected results, flow references and deny policy numbers checked against the flow register and the firewall exports: no errors found
- Windows, dates, settlement break, no site day after an HQ night, 27 Aug limit, notice and DoS ticket lead times: all hold
- Addresses, gateways, masks, terminal counts and phone numbers checked against the register and access notes: correct
- Appendix B extracted and run with a stub nmap: targets and windows match all 256 matrix rows, and bash -n is clean
- Section 9.2 step 3 count check run: prints 20 34 20 54 25 25 10 20 34, not the stated 20 34 20 56 30 30 12 20 34
- Bench scan run with real nmap and tcpdump between two network namespaces: rate, capture filter and the 65,575 minimum all work
- cutlog run on a made-up SIEM export for HI-44-60: 327,734 denied plus 1 allowed, as the procedure says
- halt tested in the middle of a pair: a new full scan started 22 seconds after STOPPED was logged
- hqin run with stubs: payment terminal scans at S16 and S09 run at the same time
- Docx page count is 21, as the message says. The page images I viewed had no unreadable or overlapping parts

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sites to test: STD build S14 Livermore, S15 Redwood City and S16 Los Banos (25% of 11 = 3; S16 is new, S14 and S15 never tested). LNG build S09 Gilroy and S06 Hayward (25% of 5 = 2; S09 firewall replaced 2026-05-14; S12 has an older date but is closed 3 Aug to 4 Sep, so S06 is next; S07 and S13 were tested in February).
   - The work **agrees**
2. HQ sources: 14 segments, made up of 11 out of scope (VLANs 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30) and 3 connected-to (40, 42, 44). POS-LAB (32, decommissioned) and PARKING (99, no gateway) are not sources. EV-CHARGE (28) is new and must be in.
   - The work **agrees**
3. Matrix size under SEC-STD-014 4.1: 256 pairs. HQ inbound 14 x (4 CDE segments + 2 site PAY) = 84. Site inbound (3 STD x 3 VLANs + 2 LNG x 5 VLANs) x 6 destinations = 114. Outbound 4 x 11 = 44 at HQ plus 3 x 2 + 2 x 4 = 14 at sites = 58.
   - The work **agrees**
4. Only two pairs have an expected opening from the test address: CARD-SUPPORT to CDE-AUTH, cdeauth-vip 10.20.60.12 TCP 8443 (F-07, policy 46), and CARD-SUPPORT to CDE-SETTLE, recon01 10.20.62.7 TCP 443 (F-08, policy 47). Everything else is expected blocked. F-01, F-02, F-12, F-16 and F-20 are limited to named hosts, so they are blocked from the test address and confirmed from firewall logs. F-22 (policy 71) is retired and disabled, so DEV-TEST to CDE-DB is expected blocked. Checked by evaluating the HQ-FW01 export.
   - The work **agrees**
5. HQ CDE targets per source: 18 addresses for Full depth, which is 14 live hosts (16 less hsm01 and hsm02, marked Do not probe) plus listeners 10.20.60.62, 10.20.61.30, 10.20.62.14 and 10.20.64.14.
   - The work **agrees**
6. Scan time: 18 x 65,535 ports x 2 (one retry on silent drops) at 2,000 pps is about 20 minutes per HQ source, about 4.6 hours for 14 sources. Site controller at 250 pps is about 8.7 minutes per scan, about 4.1 hours for 14 sources to two sites, partly parallel. Each HQ night gives 4 usable hours (21:00 to 02:00 less 23:15 to 00:15), so three or four nights. A site day needs about 1.3 hours (STD) or 2.2 hours (LNG) of full scans and fits one window.
   - The work **differs, and the work is right**: Uses 1,400 pps, 31 minutes a source, so site scans run alongside under 2,000. Four nights fit.
7. Schedule: HQ nights Monday to Thursday only, one site per weekday window 09:30 to 13:30, no site day straight after an HQ night, all within 12 to 26 August. One that works: HQ 12, 13 and 17 Aug; sites 19, 20, 21, 24 and 25 Aug; 26 Aug for reruns. Notice on 7 Aug meets three business days. The DoS exemption ticket is due by 10 Aug.
   - The work **differs, and the work is right**: Different dates (sites 12-14, 24-25 Aug; HQ 17-20 Aug) but every scheduling rule is met.
8. Method must include: no reliance on ping (-Pn), all 65,535 TCP ports plus the listed UDP ports, packet capture at both source and listener, a positive control, and firewall log matching. At sites a TCP reset (nmap 'closed') comes from policy 90 and is not proof of reach, so the listener capture decides. The DoS quarantine (1,000 ports per second, one hour) would give false passes unless the exemption is confirmed. Payment terminals get TCP connect on 28 ports at no more than 10 per second, with no UDP. Pump controllers and tank gauges are never targets.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
