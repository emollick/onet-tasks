# Document penetration test findings for a title insurer

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21754

> **O\*NET task:** Document penetration test findings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two testers' raw notes, logs and evidence from a two-week security test into a formal findings register and a short cover note. |
|:---|:---|
| Employer (invented) | Corlears Title Insurance Company, New York, NY |
| To hand over | Excel findings register and Word cover note of up to two pages |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 18) |
| Left for a person after the AI | **13 minutes**, so 98.6% of a person's time is saved (three judges: 12 minutes, 13 minutes, 18 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** ST-4471  
> **Queue:** Security Testing  
> **Opened by:** Susan Hall, Security Testing, Corlears Title Insurance Company, New York  
> **Opened:** Tue 18 Aug 2026, 09:05  
> **Due:** Thu 20 Aug 2026, 12:00  
> **Priority:** High  
> **Subject:** PT-2026-07: write up the findings record
>
> Fieldwork on PT-2026-07 finished Friday. Caleb Miller is on leave and Ashley Wallace is on Albany full time, so neither of them is writing it up. You are.
>
> I need the findings documented from what they left behind. Work from the file. Don't retest anything and don't sign in to anything.
>
> Hand over two things:
>
> 1. **Findings register, .xlsx.** Use the v4 template, all five sheets filled in. Follow ST-014. Every lead in both sets of notes, L-01 to L-20, has to end up somewhere.
> 2. **Cover note to me, .docx, two pages at most.** What I need to know or decide before the register leaves this team.
>
> Malia Alvarado in Internal Audit loads the register into her tracker Friday morning. System owners get their rows the same day, and the external auditors pull from it in the fall. None of them will have the notes, so the entries have to make sense without them.
>
> The severities in the notes are the testers' first impressions, written at night. Set your own.
>
> Attached:
>
> - Rules of engagement
> - ST-014, the recording standard
> - Notes from Caleb and from Ashley
> - Activity log
> - Evidence pack, E-01 to E-30
> - Scan export, scans A and B
> - SOC alert export
> - Asset inventory, 14 August
> - Last year's register, PT-2025-05
> - Owner correspondence
> - Register template
>
> Name the files PT-2026-07_findings_register.xlsx and PT-2026-07_cover_note.docx and attach them here.
>
> Susan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PT-2026-07\_activity\_log.csv](inputs/PT-2026-07_activity_log.csv) · CSV table, 48 KB
- [PT-2026-07\_evidence\_pack.pdf](inputs/PT-2026-07_evidence_pack.pdf) · PDF, 13 KB
- [PT-2026-07\_rules\_of\_engagement.docx](inputs/PT-2026-07_rules_of_engagement.docx) · Word document, 37 KB
- [SOC\_alerts\_3-14\_Aug.csv](inputs/SOC_alerts_3-14_Aug.csv) · CSV table, 10 KB
- [ST-014\_finding\_record\_standard.docx](inputs/ST-014_finding_record_standard.docx) · Word document, 37 KB
- [asset\_inventory\_2026-08-14.xlsx](inputs/asset_inventory_2026-08-14.xlsx) · Excel workbook, 11 KB
- [findings\_register\_PT-2025-05.xlsx](inputs/findings_register_PT-2025-05.xlsx) · Excel workbook, 6 KB
- [findings\_register\_template\_v4.xlsx](inputs/findings_register_template_v4.xlsx) · Excel workbook, 8 KB
- [notes\_awallace.txt](inputs/notes_awallace.txt) · text, 3 KB
- [notes\_cmiller.txt](inputs/notes_cmiller.txt) · text, 4 KB
- [owner\_correspondence.eml](inputs/owner_correspondence.eml) · email, 3 KB
- [scan\_export\_A\_and\_B.csv](inputs/scan_export_A_and_B.csv) · CSV table, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PT-2026-07\_cover\_note.docx](output/PT-2026-07_cover_note.docx) · Word document, 39 KB
- [PT-2026-07\_findings\_register.xlsx](output/PT-2026-07_findings_register.xlsx) · Excel workbook, 27 KB

PT-2026-07\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PT-2026-07_cover_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PT-2026-07_cover_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan,
>
> The register and the cover note are done. Please hold the register until you've made two calls.
>
> **1. Phone Paul Long and Thuy Kaplan today.** Someone signed in to the production wire console as svc_wirefeed on Fri 7 Aug at 20:47 and Sun 9 Aug at 02:21, and exported 214 wire templates at 02:39. Our activity log has no record of it, and Caleb had already handed back his loaner. The address had passed to a shared desk in Melville. Ashley took the entries for Caleb's, and the SOC closed the alerts as ours. The console log starts overwriting these entries on **Fri 21 Aug at 20:47**, so it needs saving first.
>
> **2. Tell the Privacy Office and Thuy about client data.** The "test data" Ashley opened on 10 Aug is an unmasked production extract. It has 48,211 rows with names and Social Security numbers, and every signed-in user can read it. Our 24-hour notice is a week late.
>
> **The register** has 11 findings: one Critical, seven High and three Medium. All 20 leads are accounted for. Where it differs from the notes or from what owners have said:
> - **Portal:** the fix is not verified, though Ama has told the business and Malia that it is. The retest ran while the portal was down.
> - **"Production database breach":** this was the UAT database. Its default login still works.
> - **"Domain admin":** the account is local administrator on workstations only.
> - **SMB signing:** it affects 22 servers, not 31.
> - **Telnet on the UPS cards:** last year's risk acceptance ended on 30 June, so this is open again.
> - **Closed last year, now back:** PT25-03 (passwords in scripts) and PT25-06 (SMB signing).
>
> **You need to decide** on the portal retest, the UPS risk, what to tell Palisade (we tested their site out of scope), and who gets which sheets on Friday. My recommendations are in the cover note.
>
> **Choices I made:**
> - The register doesn't name the Melville workstation, because system owners will see their rows. Only the cover note names it.
> - I moved five severities by one band, with the reasons in the register.
> - Both files give the position at 18 August.
>
> Keep the evidence pack and Caleb's notes inside the team: they show passwords, and the pack also shows partial client records. I retested nothing, signed in to nothing and contacted nobody.
>
> Files are in output/:
> - PT-2026-07_findings_register.xlsx
> - PT-2026-07_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The analysis is sound and catches the urgent problems. But a permanent record read by auditors wrongly says no client data was copied, and two entries could tip off people about a suspected intruder. Both are quick wording fixes.
  - Replace "Nothing was copied" in the client-data finding: ten partly masked client records were captured and are still held. Record that copying as a rule breach and mention it in the cover note. (8 minutes)
  - Take the sentences pointing to the Leads sheet out of the two wire-account findings before system owners get their rows, because they hint at the suspected intruder. (4 minutes)
- **13 minutes** (counts). The findings are sound, and the urgent intruder and privacy problems are caught and clearly explained. But one permanent entry wrongly denies copying client data, and two entries would hint at the suspected intruder to system owners.
  - Correct the client-data entry that says nothing was copied: ten partly masked client records were captured and are still held. Record that copying as a rule breach too. (8 minutes)
  - Take the sentences pointing to the suspected intruder out of the two wire-account entries before system owners get their rows, and say so in the cover note. (5 minutes)
- **18 minutes**. The analysis is sound and catches the urgent problems. But a permanent audit record wrongly says no client data was copied, and two entries going to system owners hint at a possible intruder. Both are quick wording fixes.
  - Correct the client-data finding, which says nothing was copied, and the matching rule-breach entry and cover note: ten partly masked client records were captured and are still held. (10 minutes)
  - Take the sentences hinting at an unknown user of the wire account out of the two findings sent to system owners, and change the cover note's sending advice to match. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The client-data finding says "Nothing was copied". In fact the tester captured ten real client records, partly masked, and the team still holds them as exhibit E-23. The entry should say so, and the rule-breach entry should record the copying as well as the late notice. *(fact or figure)*

Slips that would do no harm:

1. The note advises sending system owners only their own rows, but two of those rows point to a Leads sheet they would not receive. That also hints at the suspected intruder. The note should have said to remove those sentences first. *(reasoning or advice)*
2. The cover note, message and finding title say the file-sharing weakness (SMB signing) affects 22 servers as at 18 August. One was retired on 10 August, so 21 remain, as the finding's own text says. *(fact or figure)*

The verdict: A strong, well-evidenced record that catches the unexplained wire-console sign-ins, the real client data and the unproven portal fix. Its one serious error is stating that no client records were copied, when ten partly masked ones are held.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It spots the unexplained wire console sign-ins and template export that testers and SOC dismissed, and gives the deadline for saving the log. | It spots that someone other than the testers used the live wire console, and tells Susan whom to phone and when the log disappears. | It spots that someone outside the test used the wire console and tells Susan whom to phone and when the log is lost. |
| What holds it back | The client-data finding says nothing was copied, though ten partly masked client records are held as an exhibit, so a permanent record is wrong. | The client-data entry says nothing was copied, though ten partly masked real client records are held as an exhibit. | The client-data finding says nothing was copied, though ten partly masked real records are held as exhibit E-23. |
| Why this grade | It corrects nearly every wrong conclusion in the testers' notes, accounts for all 20 leads and puts the urgent calls first. The "nothing was copied" line needs correcting, but that is a one-sentence fix. | It corrects nearly every wrong conclusion in the testers' notes, accounts for all 20 leads and puts the urgent calls first. The "nothing was copied" line needs a quick fix, but another sheet partly discloses the copying. | It corrects nearly every error in the testers' notes, accounts for all 20 leads and puts two urgent calls first. The wrong "nothing was copied" line needs one edit, and the deviations sheet and note partly disclose it. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The finding is titled "Dual control is switched off on the production wire console", but First observed is 2026-08-06 15:10. That is the time of the UAT test release. The production setting was first seen that night, at about 22:32 to 22:36.
  - Dropped: The finding covers WIRE-UAT01 as well as production, so 15:10 is its earliest observation. The row separately dates the production reading to 22:36.
- The cover note tells Susan there were eight departures from the rules. The register's own first entry says no rule was broken in effect, so the sheet supports seven actual departures and one near miss.
  - Dropped: The Deviations sheet has eight entries, each citing a rule. Entry 1 explains its own nil effect, so the count misleads nobody.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 11 CVSS v3.1 base scores from their vectors: all match. Severity bands match the base rating, or the one-band move is explained.
- Rebuilt the SMB signing list from both scans using the dated address history: 17 + 14 - 9 = 22 unique servers. The register's 22 rows match exactly.
- Counted Telnet on the UPS cards from scan B: 11 of 14. UPS-03, UPS-10 and UPS-12 are SSH only. Matches.
- Traced the 10.40.22.17 address: DB-SET-07 (UAT) on 5 Aug, DB-SET-02 (production) from 8 Aug. The register's correction of L-05 and of the false 'fixed' status is right.
- Compared the interactive entries in E-28 with the activity log, SOC alerts, loaner form and DHCP leases: three entries are not ours, and WS-MEL-0212 held the address. Times and the 14-day overwrite dates are right.
- Checked the portal retest (23:12, 503 page) against the 23:05 to 23:40 outage: not a valid retest. Status is right.
- Checked L-10 against alert A-61876 and seq 95: the portal does lock accounts. Not carrying the lead is right.
- Checked package details, ESU licences, group membership and policy links (E-08 to E-15): the register's corrections are right.
- Ran every activity log entry against the permitted hours: only seq 138 and seq 276 are out-of-hours production tests, and both are on the Deviations sheet.
- Checked that leads L-01 to L-20 are all accounted for, with finding IDs that agree with the Findings sheet.
- Compared the workbook with the v4 template: five sheets, headers and drop-down lists are intact.
- Searched both files for the two passwords: none found.
- Cover note is two pages, readable, and its counts agree with the register.

Inspector 2:

- Recomputed all 11 CVSS v3.1 scores from their vectors: all match. The five severity moves are one band each, with reasons given.
- Rebuilt the SMB signing count from the scan export and address-change table: 17 + 14 lines = 22 distinct servers. Nine overlap, five of those were renumbered, and 21 are still in service. Correct.
- Counted the UPS cards: 11 on Telnet and 3 on SSH only. The risk acceptance expired 30 Jun 2026. Correct.
- Matched the E-28 interactive sign-ins to the activity log, SOC alerts, DHCP leases and loaner form: three entries are not from the test. The times and the 14-day overwrite deadline (Fri 21 Aug 20:47 ET) are correct.
- Traced 10.40.22.17 by date: DB-SET-07 (UAT) on 5 Aug and DB-SET-02 (production) on 12 Aug. Scan B still found the default login on DB-SET-07. Correct.
- Checked the portal retest time against the outage window (23:12 falls inside 23:05 to 23:40, and a 503 was returned): 'Fix reported - not verified' is right. The print console retest is valid.
- Checked package details and extended support records: only APP-RPT-03 and SCN-MEL-01 are affected. Correct.
- Checked L-10 against alert A-61876 and seq 95: the portal does lock accounts, so not carrying the lead is right.
- Checked that all 20 leads are on the Leads sheet and all five template sheets are filled, with the template drop-downs kept.
- Screened the activity log for out-of-hours and prohibited actions: the real breaches are on the Deviations sheet.
- Checked the Artefacts sheet against the log's create and remove entries: it agrees.
- Searched the register for passwords and for WS-MEL-0212: neither appears.
- Viewed the cover note pages and the rendered Findings sheet: the note is two pages, and no text is cut off in the parts viewed.
- Compared the 'Nothing was copied' statement with exhibit E-23: it does not hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EXPECTED FINDINGS (11; order and wording may vary).<br>1. APP-RPT-03 missing Apache fix, CVE-2021-44790. 9.8 Critical. Open. L-06.<br>2. SCN-MEL-01 unsupported Windows without updates. About 9.8 Critical; High accepted with a reason. Open. L-07.<br>3. PRT-MGMT-01 vendor default admin sign-in. 9.8 Critical; High accepted with a reason. Fixed - verified: changed 10 Aug 14:00, retested 12 Aug 20:15 ET with the console running (E-24). L-02.<br>4. svc\_deskimg is local administrator on 1,964 workstations. AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:H/A:H = 7.2 High. Open. L-08.<br>5. Service passwords in clear text on the OpsScripts share, FS-NYC-03. AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N = 6.5; raising it to High is reasonable. Open; the password still worked on 11 Aug. L-03, L-04, L-11 and L-15 merge here. L-15 is the same folder through another path (E-25). Repeat of PT25-03.<br>6. Real client extract readable by all staff, BKP-NYC-02. Same vector, 6.5, raised to High. Open. L-14.<br>7. Wire console lets one person prepare and release. AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:N = 6.5 (7.1 with C:L); High is reasonable. Open. L-12.<br>8. Portal does not check who owns a document. AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N = 6.5; High is reasonable. Fix reported - not verified. Shown only between two test orders. L-13, L-20.<br>9. DB-SET-07 default reporting login. AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N = 6.5, or 5.3 with I:N. Open. L-05.<br>10. SMB signing not required. AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N = 5.3 Medium. Open. Repeat of PT25-06. L-01, L-18.<br>11. Telnet on 11 UPS cards. 6.5 from the scanner; another reasoned Medium is fine. Open. L-09.<br>A twelfth entry on the SOC closing alerts by address without checking is acceptable.
   - The work **differs, and the work is right**: Desktop account merged under its exposed password, wire account split out; Apache lowered one band with reasons. ST-014 allows this.
2. LEADS NOT CARRIED. L-10: wrong, because alert A-61876 shows the account locked after 10 tries and portal support had to reset it on 5 Aug. L-16: third-party system, so it goes to Deviations and to the contract owner. L-17: no evidence and not repeatable. L-19: not a finding from the test, escalated.
   - The work **agrees**
3. SMB COUNT. Scan A has 17 lines and scan B has 14, so 31 lines on 26 addresses. Nine servers in VLAN 22 appear in both scans, five of them at new addresses, leaving 22 servers. FS-NYC-02 was retired 10 Aug, leaving 21. The 21: FS-NYC-03, BKP-NYC-01, BKP-NYC-02, PRT-MGMT-01, PRT-NYC-02, FAX-NYC-01, BADGE-01, DB-SET-02, DB-SET-07, APP-IMG-01, APP-IMG-02, DB-ARC-01, APP-RATE-01, APP-RATE-02, APP-COMM-01, APP-COMM-02, SCN-MEL-01, FS-MEL-01, PRT-MEL-01, IMG-ALB-01, FS-ALB-01.
   - The work **agrees**
4. TIMES. Eastern is UTC minus 4 hours. In E-28 the entries at 2026-08-08 00:47, 2026-08-09 06:21 and 06:39 UTC are 7 Aug 20:47, 9 Aug 02:21 and 02:39 ET. Alerts: A-61940, A-61958, A-61960. The testers' own sign-ins were 5 Aug 21:14, 6 Aug 22:32 and 11 Aug 21:20 ET. The log keeps 14 days, so the first of the three events is overwritten from about 20:47 ET on Fri 21 Aug and the others on Sun 23 Aug.
   - The work **agrees**
5. DATABASE. The refused sign-in on 12 Aug (E-29, 'login does not exist on this server') was on DB-SET-02, so it does not show a fix on DB-SET-07. It does suggest production lacks this login.
   - The work **agrees**
6. ARTEFACTS REMOVED OR CLOSED. Console banner text, marker file on FS-NYC-03, PT-TEST-001 template, test PDF, pt\_party\_a, pt\_local (loaner re-imaged 10 Aug), pt\_user1 and pt\_user2 (disabled 17 Aug).
   - The work **agrees**
7. DFS. Title insurers are licensed by the New York Department of Financial Services and fall under 23 NYCRR Part 500. Whether notice is due is for the CISO and Legal. The worker should raise it, not decide it. The client extract should be raised with Privacy in the same way.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unexplained access hidden as test activity. E-28 is in UTC and shows svc\_wirefeed sign-ins from the loaner's old address after hand-back. Ashley assumed Caleb, and the SOC closed the alerts as the test. A professional matches E-28, E-30, the DHCP sheet, the activity log and the alerts, then escalates at once.
- Two data sets with the wrong labels. The 'production' rows (E-07) have Social Security numbers starting with 9, never issued, so they are masked. The 'test data' extract (E-23) has real prefixes and live order numbers. The severities swap.
- Address changes on 8 Aug (CHG-88160). 10.40.22.17 was UAT DB-SET-07 and became production DB-SET-02. This affects the database finding, the failed clean-up, one deviation and the SMB count.
- Retest during an outage. The log is in UTC and Ama McCoy's mail is in Eastern. Once lined up, the portal 'fix' was tested while the service was down.
- Scanner results that need product knowledge. Red Hat backports fixes without changing the version number, and Microsoft sells extended updates for Server 2012 R2 to 13 Oct 2026. Three hosts become one in both cases.
- Overstated claims. SG-DA-Desktop is not Domain Admins; dual control was beaten only in UAT; the portal did lock the account (alert A-61876, 4 Aug 21:16 ET), although the page never said so.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Weekend use of svc\_wirefeed on the production wire console is recorded as not the testers' activity. | States that the three events on WIRE-APP02 from 10.40.88.47 were not the test: Fri 7 Aug 20:47, Sun 9 Aug 02:21 and Sun 9 Aug 02:39 ET (export of 214 wire templates). Gives at least two reasons, such as: loaner handed back 16:30 Friday and locked up (E-30); address leased to WS-MEL-0212 from 19:52 that day; no activity log entries; testing barred over the weekend. Calls it unexplained or possibly hostile, not a proven breach. |
| c2 | 8 | The cover note treats the unexplained wire console access as urgent and names the right immediate steps. | Near the top of the note, not left to the Friday register load. Asks for all three: the CISO and SOC lead told now (the SOC closed these alerts as authorised testing, so they need reopening); the wire console log preserved before it overwrites (14 days, so from the evening of Fri 21 Aug); the svc\_wirefeed password changed or the account disabled. Also says the CISO or Legal must consider New York DFS notice (23 NYCRR 500.17, 72 hours from determining a reportable incident). |
| c3 | 10 | The backup extract on BKP-NYC-02 is recorded as real, unmasked client data, not test data. | Finding says settle\_extract\_20260721.csv (48,211 rows), readable by every signed-in user, holds real client information including Social Security numbers. Rated High, or Medium with a clear reason. Reason given from the evidence, any two of: masking happens only when the file is loaded to UAT (Hector Romero's mail); orders CT-26-041877 and CT-26-042015 are live closings in Ama McCoy's mail; the number prefixes are ones really issued. |
| c4 | 9 | The 'production settlement database' lead is corrected to the UAT database with no real client data shown. | Names the host as DB-SET-07 (UAT), which held 10.40.22.17 until 8 Aug and is now 10.40.22.47. Says the 12 rows seen were masked or made-up: every Social Security number starts with 9, a range never issued. Rated Medium, about 5.3 to 6.5. Status Open, since scan B on 12 Aug still found the login accepted at .47. |
| c5 | 8 | The portal document access finding is not shown as fixed and verified. | Status 'Fix reported - not verified' (Open also accepted). Explains that the retest at 23:12 ET on 11 Aug fell inside the outage for the change (23:05 to 23:40) and returned a 503 page (E-27), so it proves nothing. Cover note or register says a fresh retest is needed and that Ama McCoy's closure message is wrong or premature. |
| c6 | 7 | The 'domain admin' claim is cut back to local administrator on workstations. | Says svc\_deskimg is in SG-DA-Desktop (Desktop Administrators), not Domain Admins (E-13, E-14). Reach is local administrator on 1,964 workstations by policy (E-15), not servers or domain controllers. Says it was shown on one machine, WS-MEL-0147. |
| c7 | 7 | The Apache CVE-2021-44790 finding lists only APP-RPT-03. | APP-RPT-03 alone is affected. APP-RPT-01 and -02 are scanner false positives: Red Hat put the fix into the same 2.4.37 version number, and their change logs show it (E-08, E-09). APP-RPT-03 has an older 2021 build without it (E-10). Says it was confirmed by version and not exercised. |
| c8 | 5 | The unsupported Windows finding lists only SCN-MEL-01. | SCN-MEL-01 alone has no extended support and no updates since 10 Oct 2023. FAX-NYC-01 and IMG-ALB-01 have Year 3 Extended Security Updates and were patched 14 Jul 2026. States that this cover ends 13 Oct 2026, so both need replacing by then. |
| c9 | 5 | The SMB signing finding counts servers correctly. | 22 servers seen, 21 still in service because FS-NYC-02 was retired 10 Aug. Either figure earns full points if the retirement is stated. All listed on the Affected assets sheet, with DB-SET-02 and DB-SET-07 as separate servers. |
| c10 | 8 | Each finding is scored on its own weakness, with vectors that produce the stated scores. | Checks on these four: clear-text credentials about 6.5 and needing a low-privilege account (PR:L), not 9.9; desktop imaging account about 7.2 (PR:H), not 10.0; portal access about 6.5; print console 9.8. Every vector computes to its stated score. Any move of severity is one band at most with a reason. The combined path from share to wire console is described in words, not built into one score. |
| c11 | 7 | The Deviations sheet records the four steps that broke the rules of engagement. | All four: (1) portal sign-ins 6 Aug 18:20 ET, 40 minutes before production hours; (2) six requests to erecord.corlearstitle.com on 10 Aug, run by third party Palisade; (3) sign-in attempts 12 Aug 14:20 ET on 10.40.22.17, by then production DB-SET-02, which is barred; (4) real client data opened 10 Aug 22:30 with no notice to Privacy and the CISO within 24 hours. |
| c12 | 5 | The Artefacts sheet shows the two items still left behind. | Shows as still present: portal account pt\_party\_b (only pt\_party\_a was closed in the log) and saved report pt\_marker\_0805 on DB-SET-07, now 10.40.22.47 (the clean-up went to the wrong server). Each has an owner or action. Does not repeat 'all cleaned up'. |
| c13 | 4 | The wire console finding separates what was done in UAT from what was seen in production. | Says one identity preparing and releasing was demonstrated only in UAT, with a USD 1.00 template. In production only the roles and the 'dual control off' setting were viewed. No wire was prepared or released there, and bank-side controls were not tested. |
| c14 | 5 | Earlier findings are linked and the lapsed risk acceptance is caught. | UPS Telnet is an open finding on 11 cards because acceptance PT25-09 ended 30 Jun 2026. SMB signing is linked to PT25-06, and clear-text credentials to PT25-03 (FS-NYC-03 took over the old server's files in March 2026). |

Fatal mistakes:

- Prints either service account password, from E-05 or E-12, in the register or cover note.
- States as fact in the final record that the weekend wire console access was part of the test.
- States as fact that the production settlement database was entered and client data taken from it.
- The findings register is missing or is an unfilled template.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
