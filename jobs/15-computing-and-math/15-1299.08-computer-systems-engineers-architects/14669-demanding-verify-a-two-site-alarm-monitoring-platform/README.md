# Verify a two-site alarm monitoring platform before acceptance

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14669

> **O\*NET task:** Verify stability, interoperability, portability, security, or scalability of system architecture.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a new two-site alarm monitoring platform against twelve requirements, decide whether it can be accepted and go live, and set out fixes, costs and retests. |
|:---|:---|
| Employer (invented) | Congaree Central Station, Inc., Columbia, SC |
| To hand over | Word report (eight pages at most) and Excel workbook with live formulas |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **65 minutes**, so 97% of a person's time is saved (three judges: 60 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Stevens <jstevens@congareecentralstation.com>  
> **To:** Kwame Franklin <kfranklin@congareecentralstation.com>  
> **Date:** Monday, January 12, 2026, 11:52 AM  
> **Subject:** Need our own verification of the two-site platform before Friday
>
> Kwame,
>
> Between meetings, so this is quick.
>
> Harbison sent the acceptance report for the new two-site platform and Brandon wants my signature. On Friday the 16th I sit down with Amanda and Brandon to decide on it. Before I sign I need us to verify the architecture ourselves against our twelve requirements (CCS-ENG-014). You are the one person here who wasn't in the design meetings, so it's yours.
>
> Please send me two things by end of day Thursday:
>
> 1. A Word report (.docx), eight pages at most. Amanda will read the first page and probably nothing else, so put the answer there: do we accept, and do we go on January 31 and February 14? Then take the twelve requirements one at a time, with our finding and what it rests on. If anything has to change before we can go, tell me what, in what order, what it costs against the contingency we have left, and which dates it gives us. If anything has to be tested, or tested again, write the test so Lucas can run it as written, with what counts as a pass.
>
> 2. An Excel workbook (.xlsx) with the calculations behind it. Keep the formulas live. Brandon will want to go through your numbers.
>
> Everything I have is in the folder: the requirements, Harbison's design and test report, the load test results, the log from the site-loss test, Otis's config exports from Thursday, Maria's communicator file and migration plan, the Halyard guide, and the signal counts from the Helene morning for us and for Wateree.
>
> Nobody has the platform to spare this week, so work from the files. Don't wait on me for questions either, I'm in dealer meetings until Thursday. If you have to assume something, say so in the report and keep going.
>
> Thanks,  
> Joyce
>
> Joyce Stevens  
> VP Operations and Technology  
> Congaree Central Station, Inc., Columbia, SC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2024-09-27\_Wateree\_queue\_export\_UTC.csv](inputs/2024-09-27_Wateree_queue_export_UTC.csv) · CSV table, 40 KB
- [2024-09-27\_signals\_by\_line\_CCS.csv](inputs/2024-09-27_signals_by_line_CCS.csv) · CSV table, 135 KB
- [CCS-ENG-014\_Architecture\_Requirements\_r2.pdf](inputs/CCS-ENG-014_Architecture_Requirements_r2.pdf) · PDF, 6 KB
- [HSG-2517\_Acceptance\_Test\_Report.docx](inputs/HSG-2517_Acceptance_Test_Report.docx) · Word document, 41 KB
- [HSG-2517\_Architecture\_Design\_v1.3.docx](inputs/HSG-2517_Architecture_Design_v1.3.docx) · Word document, 160 KB
- [Halyard\_7.4\_Integration\_Guide\_ch3-8\_appB.pdf](inputs/Halyard_7.4_Integration_Guide_ch3-8_appB.pdf) · PDF, 6 KB
- [Migration\_and\_Change\_Plan\_revE.xlsx](inputs/Migration_and_Change_Plan_revE.xlsx) · Excel workbook, 11 KB
- [T-02\_Load\_Test\_Results.xlsx](inputs/T-02_Load_Test_Results.xlsx) · Excel workbook, 10 KB
- [T-07\_site\_loss\_merged\_log.txt](inputs/T-07_site_loss_merged_log.txt) · text, 41 KB
- [cluster\_config\_export\_2026-01-08.txt](inputs/cluster_config_export_2026-01-08.txt) · text, 14 KB
- [communicator\_profiles\_post-migration.csv](inputs/communicator_profiles_post-migration.csv) · CSV table, 60 KB
- [firewall\_config\_export\_2026-01-08.txt](inputs/firewall_config_export_2026-01-08.txt) · text, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CCS\_Platform\_Verification\_Report.docx](output/CCS_Platform_Verification_Report.docx) · Word document, 116 KB
- [CCS\_Platform\_Verification\_Workbook.xlsx](output/CCS_Platform_Verification_Workbook.xlsx) · Excel workbook, 1.5 MB

CCS\_Platform\_Verification\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CCS_Platform_Verification_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CCS_Platform_Verification_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Joyce,
>
> I've finished the Word report (7 pages) and the Excel workbook with live formulas. **Don't sign on Friday.** Four of our twelve requirements are not met: AR-03, AR-04, AR-06 and AR-07. AR-01 is not proven either way, and AR-08 is not proven for the Wateree accounts.
>
> **Dates**
> - **January 31:** no. The earliest date for our own accounts is Saturday, February 7.
> - **February 14:** yes, it holds for Wateree if the changes are ordered Friday and the retests pass.
>
> **What is wrong:** if we lost Bush River Road:
> - Greenville would not take over.
> - If it did take over, it could not save signals. Harbison's own test log shows this: signals cleared only after a Columbia server was switched back on.
> - Operators could not sign in at Greenville.
> - Signals we had already acknowledged could be lost.
> - 258 of our commercial fire accounts would not reach Greenville in time (385 with Wateree).
>
> **Cost:** \$20,091.50 of the \$21,300 contingency, which leaves \$1,208.50.
>
> **Decisions for Friday**
> 1. **Will you order the changes that day?** There is one business day to spare. After that, the dates become February 14 and 21, the last pair that works before the Wateree lease ends.
> 2. **Will Amanda approve up to \$691.50 over the contingency?** It is needed only if we need a second retest visit.
> 3. **Do you agree to reverse the October 21 "no write without a second copy" setting?** You were in that review. It is what stops Greenville from working alone.
> 4. **How much of this will Harbison pay for?** I priced everything at our cost because I haven't seen the contract.
>
> **What I assumed or couldn't confirm**
> - I worked only from the files. The storm-load fix is a calculation until Lucas runs the replay test.
> - One of the three Greenville takeover faults rests on how the database failover software (Patroni) is documented to behave, which isn't in the folder. The site-loss retest checks it.
> - I assumed one retest visit covers all the tests that need Harbison on site. Lucas should confirm that on Friday.
> - Even after the fixes, 444 accounts stay outside the time limit, and 198 of those would never reach Greenville. That is within the 2% allowance and none are commercial fire, but their dealers should be told.
>
> The retests for Lucas are in section 4 of the report. Maria's list of accounts to correct is in the workbook.
>
> Files are in output/:
> - CCS_Platform_Verification_Report.docx
> - CCS_Platform_Verification_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The answer, main faults, costs and target dates are sound and well evidenced. But page 1 promises a spare day that does not exist, and some fire alarms would lose their working backup too early.
  - Remove the claim of one spare day from page 1, the message and the workbook: orders must be signed Friday, January 16 to keep February 7 and 14. (15 minutes)
  - Reschedule the 31 Wateree fire alarm visits to February 9–13, after Greenville goes live, so those alarms keep a working backup; update the report and workbook. (15 minutes)
  - Name who runs the security traffic captures and break-in attempts, price them or mark them unpriced, and stop saying the one paid visit covers all six retests. (20 minutes)
  - Say in the report's 72-hour stability finding that the cluster leader changed twice since the December test, once unexplained, and ask for the log to be checked. (10 minutes)
- **65 minutes** (counts). The main answer, the faults found, the costs and the tests are sound and well evidenced. But a few statements could lead to a late order, weaken backup for live fire alarms, or leave a required test unassigned.
  - Move the dealer visits to 31 Wateree commercial fire alarms until after Greenville is live on February 7, and correct the plan, date table and workbook schedule. (20 minutes)
  - Correct the claim on page 1, in the date table and in the message that ordering can slip a day; the workbook's schedule shows no spare day. (15 minutes)
  - Name who runs the security retest's traffic captures and break-in attempts, and what they cost, because the paid retest visit excludes them; adjust the cost and contingency wording. (20 minutes)
  - Add to the 72-hour stability finding that the cluster leader changed twice since the December site-loss test, once unexplained, and ask for the log to be checked. (10 minutes)
- **70 minutes**. The refusal to accept, the faults found, the costs and the main dates are well supported. But page 1 promises a spare day that does not exist, and some fire alarms would lose their working backup early.
  - Remove the claim of one spare day from page 1, the message and the workbook, and say orders must be signed Friday to keep February 7 and 14. (15 minutes)
  - Move the 31 Wateree fire alarm visits to after Greenville goes live, confirm dealers can finish by February 13, and correct the change table and schedule. (25 minutes)
  - Name who runs the security test's traffic captures and break-in attempts, and price it or state that the cost is unconfirmed, since the paid retest visit excludes it. (20 minutes)
  - Say in the report's 72-hour stability finding that the cluster leader changed twice since the December site-loss test, once unexplained, and ask for the log to be checked. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 and the message say the order can slip one business day and still make February 7 and 14. The workbook's own schedule shows that signing on January 20 pushes the moves to February 14 and 21. There is no spare day. *(fact or figure)*
2. Dealers are to switch 31 Wateree commercial fire alarms from their working backup receiver to Greenville by February 2, before Greenville is live. Other Wateree units wait until February 9. These visits should wait too, or the risk should be stated. *(reasoning or advice)*

Slips that would do no harm:

1. The plan says one paid retest visit covers all six retests. The visit's terms exclude the security test, and only its port scan is paid for elsewhere. The traffic captures and break-in attempts have no price or named owner. *(reasoning or advice)*
2. The report says the January 8 export supports the 72-hour stability finding, but mentions only the database. The same export shows the cluster leader changed twice since the December test, once without explanation. Only a side sheet in the workbook says so. *(missing)*
3. Page 1 says the longest item takes eight business days. The dealer visits take ten, as the report's own table shows. The cutover dates do not change. *(fact or figure)*

The verdict: A strong, well-evidenced check that rightly says not to accept the platform yet, with sound costs, dates and runnable retests. But it wrongly promises a spare day for signing, and it moves 31 fire alarms off a working backup too early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the real reasons Greenville would fail, then gives a priced, ordered fix that stays within contingency and keeps February 14. | It finds the hidden faults behind Harbison's twelve passes and turns them into a costed, dated fix with retests Lucas can run. | It uses Harbison's own logs and settings to prove the backup site would fail, then gives a priced, dated fix within contingency. |
| What holds it back | Page 1 claims a spare business day that its own schedule denies, and 31 Wateree fire alarms are switched before Greenville is live. | Page 1 wrongly promises a spare day for ordering, and 31 Wateree fire alarms are switched to Greenville before it is live. | Page 1 claims a spare business day that does not exist, and 31 Wateree fire alarms are switched to Greenville before it is live. |
| Why this grade | The answer is right and backed by live calculations, with tests ready to run. Most engineers would miss some of these hidden faults. The spare-day error and early fire-alarm visits need correcting, but signing Friday still works. | The main answer is right, well evidenced and within budget, and it catches faults most engineers would miss. The spare-day error and the early fire alarm visits need correcting, but neither changes Friday's decision. | The decision, costs and main dates are right, and it finds hidden faults most engineers would partly miss. The false spare day and early fire-alarm visits need correcting, but neither changes Friday's decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the AR-01 storm load from both raw count files (Wateree converted from UTC), scaled per line plus 25%: peak 229.7/s, L09 at 68.8/s over 15 min and 87.0/s in its worst minute. All match.
- Ran my own queue model at 135, 21.8 and 69.9 signals/s per line: L03 27%, L04 23%, L09 0% (53 min behind), L10 10%; L09 33% in single-transaction mode; all pass after the split. Matches the workbook.
- Recounted AR-06 from all 473 profiles: 93.0% and 89.3% pass, 258 and 385 fire accounts fail, 444 left and 198 never reach Greenville. All match.
- Checked communicator families against T-09: only Quillon Q7 1.x (3,717) and Corvane CL-500 2.x (383) are untested. Matches.
- Traced the T-07 log: 886 s until signals cleared, 730 s wait for the first signal, 5 min 20 s between host cuts. All match.
- Traced the witness route, strict mode, ack setting and LDAPS in the config exports: the report's AR-03, AR-04 and AR-07 findings hold.
- Recomputed AR-10 (36%) and AR-11 (2 h 14 min and 3 h 35 min): correct.
- Added up the change costs from the rate sheet: \$20,091.50, leaving \$1,208.50 and \$691.50 over for a second visit. Correct.
- Recomputed lead times from January 16 with the holiday: CR-04 in January 29, retest January 30 to February 3, cutover 1 February 7. Correct.
- Recalculated the workbook with the signing date moved to January 20: cutovers become February 14 and 21, which contradicts the 'one business day to spare' claim.
- Recalculated with a different headroom: load, queues and replay trace all follow. The trace total of 635,034 is correct.
- Compared the AR-12 wording with the T-07 log and the January 8 export: timeline and etcd term do not match what the report says.
- Checked page images for report pages 1, 2, 4, 5 and 6: readable, and the answer is on page 1. The report is 7 pages against a limit of 8.

Inspector 2:

- Rebuilt the storm load by line from both raw CSVs (Wateree times shifted from UTC). L09 at 69/s and 87/s worst minute, 230/s combined peak, and capacities of 135, 21.8 and 69.9 all match.
- Ran an independent queue simulation. L03, L04, L09 and L10 fail in step mode, L09 runs about 53 to 54 min behind, L09 is 33% on time in single mode, and the L13 split passes. All match.
- Recomputed AR-06 from all 473 profiles. 93.0% and 89.3%, 258 and 385 fire failures, 5,467 failing, 4,965 over the air, 58 visits, 444 left and 198 never reaching Greenville all match.
- Counted communicator families against T-09. Quillon Q7 1.x (3,717) and Corvane CL-500 2.x (383) are the only untested ones, as stated.
- Checked the T-07 log times. 41 s, 14 min 46 s, the 12 min wait and the 5 min 20 s gap are all correct.
- Checked the firewall and cluster exports. The witness route through Columbia, strict mode, ack=receipt and the single directory server are all as stated.
- Re-added the change costs. \$20,091.50 total, \$1,208.50 left, \$691.50 over for a second visit, and the 12,140.60 / 7,950.90 split are all correct.
- Re-counted business days from January 20 for each lead time. The individual 'in by' dates are correct.
- Recalculated the workbook in LibreOffice with the signing date moved to January 20. Cutover 1 becomes February 14 and cutover 2 February 21, which contradicts the report's one spare day.
- Checked AR-10 (33.8 Mb/s, 36%) and AR-11 (2 h 14 min, 3 h 35 min). Both are correct.
- Scanned every workbook sheet for error values and found none. Report is 7 pages, within the limit of eight.
- Looked at report pages 1 to 6 and a sample of workbook pages. Nothing is unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STATUS OF EACH REQUIREMENT AS DELIVERED. AR-01: passes only because the second copy stays in Columbia (135/s per line against a busiest line of 87/s). It fails once AR-03 is put right. Accept 'Not met', 'Not shown' or 'Met only as configured today', provided this link is explained. AR-02: Met as tested (longest 46 s of 60), reopened by the changes. AR-03: Not met. AR-04: Not met. AR-05: Met as tested, reopened by the changes. AR-06: Not met. AR-07: Not met ('Not shown' is acceptable if the col-dc1 dependency is explained). AR-08: Met for the existing base, Not shown for the combined base. AR-09 to AR-12: Met. AR-12 and AR-09 should be rechecked after the changes; CR-01 includes a port scan.
   - The work **agrees**
2. CAPACITY. Load test: 3.8 ms query work + 4 commits x 0.9 ms = 7.4 ms, or 135.1/s per line. The 0.9 ms includes a 0.2 ms round trip. Circuit round trip is 9.8 ms (T-01). A commit confirmed from Greenville therefore takes 0.9 - 0.2 + 9.8 = 10.5 ms. Step mode: 3.8 + 42.0 = 45.8 ms, 21.8/s. Single mode: 3.8 + 10.5 = 14.3 ms, 69.9/s. Adding 9.8 ms without removing 0.2 ms gives 21.5/s and 69/s, which is fine.<br>Peak one-minute rate per line, scaled by accounts after migration divided by accounts in 2024, x 1.25: L01 18.5, L02 20.9, L03 28.3, L04 30.4, L05 23.0, L06 17.1, L07 9.4, L08 18.9, L09 87.0, L10 40.2 signals/s. Busiest 15-minute averages: L03 22.2, L04 24.2, L05 18.8, L09 68.8, L10 32.3.<br>First-in first-out queue results. Step mode with the copy in Greenville, 99th percentile delay in the busiest 15 minutes: L03 about 88 s, L04 about 142 s, L10 about 7 min, L09 about 38 min (its backlog peaks at about 53 min later in the morning). L05 peaks at about 3 s, so it passes. All others pass. Single mode: only L09 fails, at about 61 s with about two-thirds of signals late. Without the 25% headroom L09 would appear to pass in single mode (69.6 against 69.9). L09 split: prefix 71 = 42.9/s, prefixes 72+73 = 44.1/s; both pass in single mode and fail in step mode. Different queue methods will give somewhat different delays. Accept any that reach the same pass and fail pattern. A comparison of peak rate with capacity is enough if it is done per line; it would mark L05 as failing or marginal in step mode, which is acceptable.<br>These delays are minimums. With ack = commit, a wait longer than a unit's own timeout (15 to 60 s) makes it send again, and each repeat costs another commit on the same line. This is a good extra point, not required.<br>Wateree times are in UTC; 10:00Z is 06:00 EDT. This matters only for the total: 230/s when aligned, about 141/s when not. Wateree polls must be left out, because the guide says polls never reach a line.
   - The work **agrees**
3. TOTAL LOAD AND CIRCUIT. 229.7/s x 18.4 KB x 8 = 33.8 Mb/s: 34% of 100 Mb, or 36% of the 94 Mb measured. A few percent more for tunnel overhead is fine.
   - The work **agrees**
4. REBUILD. 186 + 112 = 298 GB. 298 / 180 x 130 min = about 215 min = 3 h 35 min. Met, with about 25 minutes to spare.
   - The work **agrees**
5. COMMUNICATORS. Each account is counted once, in this order: no alternate 1,227; alternate 198.51.100.212 (Columbia, carrier B) 1,358; alternate 192.0.2.44 (Wateree) 2,390; alternate is Greenville but timeout x attempts is over 180 s, 492. Total 5,467, so 45,533 pass (89.3%). A further 137 accounts with the Wateree alternate also have slow timers, so counting slow timers alone gives 629. Fire accounts: 385 fail out of 4,872 (258 existing, 127 Wateree). 4,965 units can be updated over the air (2,096 existing, 2,869 Wateree). 502 cannot, of which 58 are fire (27 existing, 31 Wateree). After the push and 58 visits, 444 non-fire units are left: 99.1% of the combined base and 99.8% of the existing base pass.
   - The work **agrees**
6. DATABASE. Recommended: synchronous\_node\_count 2, synchronous\_mode\_strict false, wal\_sender\_timeout cut to about 10 s, all in one change set. Optional: a failover priority so that col-db2 is preferred to Greenville. Strict mode off means a lone survivor keeps working without a second copy. AR-03 covers one server or one site failing, so it is still met. A nosync tag on col-db2 also protects against site loss, but then losing col-db1 moves the database to Greenville while the application stays in Columbia. Keeping strict mode and buying a second Greenville server is sound engineering, but it takes 25 business days (to about February 24) and takes the package to about \$29,940, over the contingency.
   - The work **agrees**
7. PACKAGE. CR-01 \$640; CR-02 \$480; CR-04 \$2,400; CR-05 one line \$1,150; CR-07 4,965 x \$1.10 = \$5,461.50; CR-08 58 x \$95 = \$5,510; CR-09 two families \$700; CR-10 one visit \$1,900; CR-11 \$1,850; CR-12 no charge. Total \$20,091.50, leaving \$1,208.50 of \$21,300. That does not cover a second retest visit, which is worth saying. Pushing to fewer non-fire units to save money is acceptable if at least 98% and all fire accounts are still reached.
   - The work **agrees**
8. DATES. Signed Friday January 16; day 1 is Tuesday January 20. CR-04 ends January 29. Retest January 30, February 2 and 3. Fire visits end February 2. January 31 is missed on two separate counts: the retest and the fire visits. First cutover February 7. Wateree February 14, with February 21 as the fallback before the February 28 shut-off. The existing platform can run until June 30, so waiting costs nothing. A later date for either cutover is acceptable if it is reasoned and Wateree moves before February 28. AR-03, AR-04 and the fire part of AR-06 cannot be waived (clause 4.3), so a waiver does not rescue January 31.
   - The work **agrees**
9. NOT FAULTS. The license server is only in Columbia, but Halyard runs 30 days without it. etcd timers suit the measured round trips. Accounts with exactly 160 s or less to change destination pass.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden shared path. The design and diagram show the witness linked to both sites. In the firewall export, Greenville's route to it runs through Columbia. Columbia's firewall was left on in T-07. A professional traces the route, counts the votes and asks for a direct tunnel.
- The site-loss test that passed but did not work. The report quotes 41 s to become primary. The merged log shows commits outstanding until col-db1 was restarted, about 14 min 46 s after the site went down. Strict synchronous mode with one database server at Greenville blocks all writes. The strict rule came from the boss's own design review, so the report has to say so tactfully and plainly.
- Staged shutdown. The two Columbia hosts went down 5 min 20 s apart, so Greenville had time to become the synchronous standby. In a sudden loss it would be an asynchronous replica, which Patroni will not promote automatically. This needs the log, the cluster listing and knowledge of Patroni.
- Moving the safe copy to Greenville changes the capacity answer. The load test had every server on one switch (0.2 ms). With the copy 9.8 ms away and four commits per signal, a line drops from 135 to about 22 signals/s. Each line works single file, so only per-line comparison counts. Single-transaction mode and a split of L09 are both needed.
- The same fix reopens AR-05, which had passed. Commits will stall when the inter-site circuit is cut. The 37 s stall in T-03 when the synchronous standby was lost shows the likely size, against a 30 s limit.
- Communicator alternates. A filled-in alternate address is not enough: some point to Columbia's second carrier, some to a Wateree receiver that closes February 28, and some have timers over 180 s. 58 fire units cannot be fixed over the air and need visits, which take until February 2.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Finds that Greenville reaches the witness only through Columbia, so it cannot take over after a true site loss. | Says the Greenville (GVL) to witness (WIT) traffic is routed through Columbia (COL), so losing COL's network edge leaves gvl-etcd1 with 1 vote of 3 and no automatic takeover. Cites the firewall export (gvl-fw1 route and allowed-ips for 10.60.0.0/24 via wg10 to COL, or wit-fw1 having COL as its only peer). Notes that T-07 missed this because the Columbia firewall stayed on. Fix: direct GVL-WIT tunnel (CR-01). |
| c2 | 8 | Shows from the T-07 log that Greenville committed nothing until a Columbia server was restarted. | States that 41 s is only the time to become primary. The first commits came at about 22:24:16, when col-db1 rejoined: 14 min 46 s (about 886 s) after 22:09:30, against a 120 s limit. Names the cause: strict synchronous mode blocks every write when no second database node exists, and GVL has only one. Accept 14 to 15 minutes from site down, or about 12 minutes from the first test signal. |
| c3 | 8 | Explains that the guaranteed second copy sits in Columbia, so after sudden site loss Greenville is not promoted. | Makes both points. (1) The synchronous standby is col-db2 and gvl-db1 is an asynchronous replica (cluster listing, node count 1), so AR-03 fails for site loss. (2) In synchronous mode Patroni will not automatically promote a node that was not the synchronous standby. T-07 worked only because the hosts were shut down 5 min 20 s apart, which let gvl-db1 become the synchronous standby first. |
| c4 | 5 | Finds that signals are acknowledged before they are saved (ack = receipt), so AR-03 fails whatever the database does. | Cites ack = receipt in halyard.conf and the guide's statement that line queues live in one application server's memory. Concludes that acknowledged signals are lost if that server or site fails, and that T-04 missed it because the application servers stayed up. Fix: ack = commit. |
| c5 | 11 | Recalculates capacity per line with the second copy in Greenville, and names the lines that fail AR-01. | Per signal: 3.8 + 4 x (0.9 - 0.2 + 9.8) = 45.8 ms, or about 21.8 signals/s per line (accept 21 to 23), against 135 in the load test. Compares each line with its own storm peak, scaled for account growth plus 25%. L03 (about 28/s), L04 (about 30/s), L09 (about 87/s) and L10 (about 40/s) fail. The other lines pass, with L05 (about 23/s) marginal. Rejects Harbison's 'six times' total as meaningless for separate single-file lines. |
| c6 | 8 | Shows that single-transaction mode and splitting line L09 are both needed, and that neither is enough alone. | Single mode gives 3.8 + 10.5 = 14.3 ms, about 70 signals/s. That clears every line except L09 at about 87/s (roughly a 60 s delay). Splitting L09 (prefix 71 on one line, 72 and 73 on the other) gives about 43 and 44/s, which pass. Splitting alone fails because prefixes cannot be divided: 13 (about 28/s), 71 (about 43/s) and 72 (about 27/s) each exceed 21.8/s. |
| c7 | 7 | Proposes a database setting that protects against site loss without breaking single-server failover or hanging Greenville. | Synchronous copies on both standbys (synchronous\_node\_count 2) with strict mode off, or an equally sound design. Explains that strict mode must go, or a second Greenville node be added, and tells Joyce plainly that this reverses the rule agreed on October 21. Says what is given up: Greenville, or any lone survivor, runs without a second copy until another node returns. |
| c8 | 7 | Sees that the corrected replication puts the inter-site circuit requirement (AR-05), which passed in T-05, back in doubt. | Says T-05 passed only because the synchronous copy was local. Once commits wait for Greenville, a cut circuit stalls Columbia until Greenville is dropped from the set. That would probably exceed the 30 s limit, shown by the 37 s stall when col-db2 was lost in T-03 or by the 30 s ttl and 60 s wal\_sender\_timeout. Calls for shorter timeouts (such as wal\_sender\_timeout about 10 s) and a retest. |
| c9 | 9 | Counts correctly the accounts that would not reach Greenville within 180 seconds after losing Columbia. | 5,467 of 51,000 fail, so 89.3% pass against 98%. 385 of them are commercial fire accounts, where none is allowed. Groups: no alternate 1,227; alternate is Columbia's other carrier 1,358; alternate is the Wateree receiver that closes February 28, 2,390; timers over 180 s, 492. Existing base alone: 2,184 of 31,400 fail (93.0% pass), 258 of them fire. Accept totals within 2%. |
| c10 | 7 | Finds the evidence gaps behind two passed tests: Greenville sign-in (T-08) and communicator families (T-09). | AR-07 not met: the only sign-in server is col-dc1 in Columbia. T-08 used operators already signed in at 21:40, with Columbia's directory still running. AR-08 not shown for the Wateree cutover: Corvane CL-500 2.x (383 accounts) and Quillon Q7 1.x (3,717) were never tested, 4,100 accounts in all. The existing base is fully covered. |
| c11 | 8 | Gives a clear decision with dates and costs that follow from the lead times and the \$21,300 contingency. | Do not accept now and do not go on January 31. The order date of January 16, the January 19 holiday, 8 days for CR-04 and 3 days of retest end on February 3. The earliest first cutover is Saturday, February 7. Wateree can hold February 14 (or February 21) if retests pass, before the February 28 shut-off. Full package about \$20,090, within contingency. Rejects the second Greenville database server (\$9,850, 25 days) and the wavelength circuit (60 days) on cost or time. |
| c12 | 6 | Writes retests that Lucas could run as written and that would expose the faults the first tests missed. | The site-loss retest cuts all of Columbia at the same moment, including both tunnels or the network edge. It keeps Columbia down until the end, times to the first signal in the operator queue (120 s limit) and has operators sign in fresh. The load retest replays the storm line by line with the copy in Greenville. The circuit-loss retest has a 30 s limit. Each has steps and a numeric pass mark. |
| c13 | 5 | Confirms the requirements that do hold, with figures, and does not invent failures. | AR-09, AR-10, AR-11 and AR-12 recorded as Met. AR-10: about 230 signals/s x 18.4 KB = about 34 Mb/s, roughly 34 to 38% of the circuit (limit 50%). AR-11: 298 GB at T-11's rate takes about 3 h 35 min (limit 4 h). AR-02 is met as tested. Notes that changes reopen those they affect (clause 4.4). |
| c14 | 4 | Page one lets the company president decide without reading further. | Page one answers all three questions (accept, January 31, February 14) in plain words. It gives the main reasons as consequences, such as 'if Columbia goes dark, Greenville will not take signals', and gives cost and new dates. Little or no unexplained jargon. |

Fatal mistakes:

- Recommends accepting the platform, or going live on January 31, with the configuration as it stands.
- Reports that Greenville will take over within the limit after loss of Columbia, on the strength of test T-07.
- The recommended end state knowingly lets acknowledged signals be lost on site failure (for example asynchronous replication to Greenville, or ack = receipt kept) and presents AR-03 as met.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
