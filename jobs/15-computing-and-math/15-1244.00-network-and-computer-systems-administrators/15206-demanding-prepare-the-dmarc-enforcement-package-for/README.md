# Prepare the DMARC enforcement package for three domains

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › demanding assignment for O\*NET task 15206

> **O\*NET task:** Configure, monitor, and maintain email applications or virus protection software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out everything that sends email as the company's three domains, then produce corrected DNS zone files, a sender workbook and a dated change plan. |
|:---|:---|
| Employer (invented) | Sugarite Travel Centers, Inc. (118 travel centers, about 7,900 employees), Raton, NM |
| To hand over | Three DNS zone files, one Excel sender workbook, and a Word change plan of up to four pages |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **26 minutes**, so 98% of a person's time is saved (three judges: 25 minutes, 26 minutes, 28 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#mail-auth, Monday 19 October 2026**
>
> **Delia Begay, Infrastructure Manager, 8:12 AM**  
> Morning. I need the DMARC enforcement package for Sugarite. The insurer has made it a condition on the cyber policy and we have until 30 November. Their letter is in the folder. It covers sugaritetc.com, highmesafuel.com and sugariterewards.com.
>
> **Delia Begay, 8:14 AM**  
> In the folder:
> - our three zone files as they are today
> - 30 days of DMARC aggregate reports from the dmarc-rua mailbox
> - 30 days of Harborgate inbound mail where the From is one of our domains
> - external DNS lookups and an IP lookup, both from Friday
> - the sender register, the infrastructure register and the vendor setup notes
> - Julie's change windows
>
> **Bruce Gardner, CIO, 8:20 AM**  
> I told the broker we would be at reject on all three domains by the 30th. I sign the attestation. If that is not what we should do, I need to hear it now, with the reason.
>
> **Julie Jenkins, Change Manager, 8:26 AM**  
> Paper is due by noon Wednesday for Thursday's CAB. Keep it to four pages. I want dates, who does each step, how we check it worked and how we back it out.
>
> **Delia Begay, 8:31 AM**  
> So please send me:
>
> 1. Three zone files, same file names, as they should stand on 30 November. Tuan will load them as they are, so finished records only, no placeholders.
> 2. One Excel workbook (.xlsx) listing everything that sends as our domains. One row per sender, not per IP. Who it is, whether it is ours, how many messages, whether it passes today and why, what we do about it, and whether it will pass after the change.
> 3. The change plan for CAB and Bruce, Word (.docx), four pages at most. Include what policy each domain ends up on and any mail that will still have trouble.
>
> **Delia Begay, 8:33 AM**  
> People you can assign work to: Tuan Austin for DNS, relay and network. Latoya Ellis for payroll, benefits and hiring. Ebony Pena for marketing. Amanda Stewart for finance systems. Sean Nichols for fuel systems. Sophia Vargas deals with the insurer. You have the Harborgate and Microsoft 365 consoles.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [change\_windows\_Q4\_2026.docx](inputs/change_windows_Q4_2026.docx) · Word document, 37 KB
- [dmarc-rua\_2026-09-14\_2026-10-13.zip](inputs/dmarc-rua_2026-09-14_2026-10-13.zip) · ZIP archive, 526 KB
- [dns\_lookups\_external\_2026-10-16.txt](inputs/dns_lookups_external_2026-10-16.txt) · text, 10 KB
- [email\_sender\_register.xlsx](inputs/email_sender_register.xlsx) · Excel workbook, 9 KB
- [harborgate\_inbound\_own-domain\_2026-09-14\_2026-10-13.csv](inputs/harborgate_inbound_own-domain_2026-09-14_2026-10-13.csv) · CSV table, 2.4 MB
- [highmesafuel.com.zone](inputs/highmesafuel.com.zone) · ZONE file, 1 KB
- [infrastructure\_register.xlsx](inputs/infrastructure_register.xlsx) · Excel workbook, 17 KB
- [insurer\_letter\_subjectivity4.pdf](inputs/insurer_letter_subjectivity4.pdf) · PDF, 4 KB
- [mail\_vendor\_setup\_notes.docx](inputs/mail_vendor_setup_notes.docx) · Word document, 39 KB
- [source\_ip\_lookup\_2026-10-16.csv](inputs/source_ip_lookup_2026-10-16.csv) · CSV table, 45 KB
- [sugariterewards.com.zone](inputs/sugariterewards.com.zone) · ZONE file, 1 KB
- [sugaritetc.com.zone](inputs/sugaritetc.com.zone) · ZONE file, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dmarc\_change\_plan.docx](output/dmarc_change_plan.docx) · Word document, 42 KB
- [highmesafuel.com.zone](output/highmesafuel.com.zone) · ZONE file, 1 KB
- [sender\_inventory.xlsx](output/sender_inventory.xlsx) · Excel workbook, 35 KB
- [sugariterewards.com.zone](output/sugariterewards.com.zone) · ZONE file, 1 KB
- [sugaritetc.com.zone](output/sugaritetc.com.zone) · ZONE file, 8 KB

dmarc\_change\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="dmarc_change_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="dmarc_change_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia, the package is ready: three zone files, the sender workbook and a four-page change plan. I haven't changed anything live. Two repairs need your approval today, and Bruce needs to change what he told the broker.
>
> **Bruce: we should not be at reject on all three domains by the 30th.**
> - **Policies:** sugaritetc.com and highmesafuel.com should go to quarantine, and sugariterewards.com to reject. The insurer's letter accepts either policy, so the \$2.5M limit is safe.
> - **Tank gauges:** 27 gauge sites can't pass until SD-WAN reaches them, January to March. Under reject, our leak-detection contractor's mail server could refuse an alarm.
> - **Lost mail:** about 38,000 loyalty emails a day have failed since 1 October because of one bad DNS record. Under reject, all of them would have been refused.
> - **Dates:** everything has to be done before the freeze at 18:00 on 13 November. The last switch is 10 November.
>
> **Approve today (both are repairs):**
> 1. **Stop the bank-detail fraud that passes as us.** We gave up the Pueblo addresses in 2025 but left them in our SPF record. Someone there sent 2,328 messages in 30 days, 14 of them to our own staff. Amanda should check recent bank-detail changes.
> 2. **Fix the Brightlane key record.** This is the bad record behind the loyalty email failures.
>
> **Before anyone acts**
> - **Tuan must not load the finished zone files early, because they switch enforcement on.** The workbook's DNS loads tab gives the records and serials for each earlier date.
> - Latoya needs to send Stipendia its form by tomorrow. Pay notices will then come from payroll@payroll.sugaritetc.com.
> - Marketing's survey tool, Guestpulse, sends as us but isn't on the register. Ebony has until 30 October to change its From address, or surveys go to spam.
>
> **Still to confirm**
> - Pinon, the leak-detection contractor, has to confirm it receives forwarded alarms from those 27 sites.
> - Sophia should ask the insurer whether our gateway exceptions for those sites are acceptable. Any extension request must reach them by 17:00 on 13 November.
> - I assumed Harborgate can block by source address and signs after it adds the footer. The footer part gets tested on 27 October.
> - I checked the finished records offline against every sending address in the data, not with BIND. Tuan should run `named-checkzone` before each load.
>
> "Mail admin" in the plan means me. Section 5 of the plan lists the mail that will still have trouble.
>
> Files are in /work/output:
> - sugaritetc.com.zone
> - highmesafuel.com.zone
> - sugariterewards.com.zone
> - sender_inventory.xlsx
> - dmarc_change_plan.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 26 minutes | 5 | 2 |
| Without it | 38 minutes | 7 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The policy choices, DNS files and sender list are sound and usable. A few lines in the plan and workbook need correcting first, because they affect leak alarms, the fraud check, board approval and reversing a change.
  - State how leak-alarm copies must be forwarded to the tank contractor so they come from an approved company address, and make the test check they pass, not just arrive. (15 minutes)
  - Tell finance to check bank-detail changes back to February 2025, when the old addresses were given up, instead of only since mid-September. (3 minutes)
  - Move the payroll-address mail gateway setting to the 27 October window for board approval, and add the look-alike domain block to the board paper. (10 minutes)
  - Correct the workbook's back-out numbering so an early reversal uses the spare numbers and does not stop the final sugaritetc.com file from taking effect. (4 minutes)
- **38 minutes** (counts). The policy advice, sender list and DNS records are sound. A few instructions would misfire, though: one step breaks the change rules, the fraud check starts too late, and leak-alarm copies could land in spam.
  - State how leak alarms are forwarded to the tank contractor, re-sent from the company's own mailbox address, and make the test check they pass, not just arrive. (12 minutes)
  - Fix the version numbering for undoing changes, so an early undo cannot make the public servers ignore the final sugaritetc.com file. (6 minutes)
  - Move the mail gateway setting for the new payroll address from 20 October to the 27 October window, as a change needing board approval, and match the workbook. (8 minutes)
  - Tell finance to check bank-detail changes back to February 2025, when the old addresses were given up, not just since mid-September. (4 minutes)
  - Add the block on the look-alike domain sugarite-tc.com, and the takedown decision, to the board paper so it is approved and the CIO knows. (8 minutes)
- **56 minutes**. The policy choice, sender list and DNS records are sound and can be kept. But the board paper breaks one change rule, omits a threat, and leaves leak-alarm forwarding and the fraud check too loose to act on safely.
  - Say exactly how leak-alarm emails from the 23 High Mesa sites are forwarded, using a sugaritetc.com sender address, and check they pass, not just arrive. (15 minutes)
  - Move the mail gateway change for the new payroll address from 20 October to the 27 October window, labelled as needing board approval. (8 minutes)
  - Add the look-alike domain sugarite-tc.com to the board paper: the threat, the gateway block needing approval, and who decides on a takedown. (10 minutes)
  - Tell finance to check bank-detail changes back to February 2025, when the old addresses were given up, not just from mid-September. (4 minutes)
  - Fix the numbering rule for undoing sugaritetc.com changes, so an earlier back-out cannot make the name servers ignore the final file. (6 minutes)
  - Replace "Mail admin" with the name of the person who holds the two mail consoles, in the plan and the workbook. (5 minutes)
  - Correct the 27 October check to leave out senders not yet fixed, and state that some changes and back-outs can take a day to show. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan says leak-alarm copies forwarded to the tank contractor will pass the checks, but never says how to forward them. If the 23 High Mesa sites' original sender address is kept, they fail and may land in spam. The planned check only tests arrival. *(reasoning or advice)*
2. The workbook tells staff to number any DNS back-out from 2026120111, but the final sugaritetc.com file is numbered 2026120110. After an earlier back-out, the public name servers would ignore the final file and the required policy would not be published. *(does not work)*
3. Setting the mail gateway to accept mail for the new payroll address is labelled a Standard change for 20 October. Company rules make gateway settings a Normal change, needing board approval on 22 October and then a window from 27 October. *(reasoning or advice)*
4. Finance is told to check bank-detail changes only since mid-September. That is merely where the data starts; the fraud was already at full rate that day. The check should go back to February 2025, when the old addresses were given up. *(reasoning or advice)*
5. The workbook schedules a gateway block of the look-alike domain sugarite-tc.com, plus a takedown decision, for 27 October. The board paper never mentions either, so the board is not asked to approve the block and the CIO is not told of the threat. *(missing)*
6. Many steps, including the fraud block and daily quarantine checks, go to a "Mail admin", described only as whoever holds the consoles. The request said the plan's author holds them and asked for who does each step. *(missing)*
7. The 27 October check expects a test message from every sender to pass. The payroll vendor, survey vendor and tank gauges are not fixed until later dates in the same plan, so their failures could be mistaken for a failed change. *(reasoning or advice)*

Slips that would do no harm:

1. The plan says backing out signing-key records takes up to about an hour to be seen. Most of those records keep a 24-hour life, so it can take a day. Some 27 October changes may also not show that night. *(fact or figure)*

The verdict: The sender list, message counts and finished DNS records are accurate, and the advice against full reject is sound. The rollout instructions need fixing first: back-out numbering, alarm forwarding, one step scheduled before approval, and too short a fraud check.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every sender, uncovers live fraud passing as the company, and gives loadable files plus a reasoned case against full reject. | It traces every real and hostile sender, finds the fraud passing as company mail, and delivers finished zone files with a dated, staged route to compliance. | It traces every sender, catches the fraud passing through abandoned addresses, and gives the CIO a reasoned no to reject on all three domains. |
| What holds it back | Forwarding leak alarms to the tank contractor is promised to pass without saying how, and gateway steps have no named owner. | The forwarding of leak alarms to the tank contractor is promised to pass but never specified, and several console steps have no named owner. | Some operating details are loose: back-out serial numbers could block the final load, and the tank-alarm forwarding method is never specified. |
| Why this grade | The files, sender list and plan meet the insurer's terms before the freeze and catch traps most would miss. The serial number, forwarding and change-type errors are real but quickly corrected before the affected steps. | The DNS files are sound, the CIO gets a clear reasoned "no" to reject everywhere, and hidden problems most administrators would miss are caught. The errors are real but fixable with short corrections before the meeting. | The domain files are finished, the sender list is complete and reconciled, and the plan meets the insurer's terms before the freeze. Its slips need a few corrections, but most professionals would miss more of the hidden traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The finished records, sender list and policy advice are sound. A few lines in the plan would send people wrong: an unapproved gateway change, a fraud check that starts too late, and leak alarms that could land in spam.
  - State that leak alarms passed on to the contractor must be re-sent from a sugaritetc.com address, and add a check that they pass the sender test, not just arrive. (10 minutes)
  - Move the mail gateway change for the new payroll address from 20 October to the 27 October window as a board-approved change, and add the missing look-alike domain block there. (10 minutes)
  - Extend the finance check of bank-detail changes back to February 2025, when the old addresses were given up, instead of mid-September. (5 minutes)
- **26 minutes** (counts). The policy advice, DNS files and sender list are sound and usable. The board plan needs a few short corrections first, because following it literally could lose leak alarms, miss earlier fraud or break the company's change rules.
  - State that leak alarms forwarded to the contractor must go out under a sugaritetc.com sender address, and make the test confirm they pass the checks, not just arrive. (10 minutes)
  - Move the mail gateway change for the new payroll address from 20 October to the 27 October window as a board-approved change, and add the look-alike domain block there. (8 minutes)
  - Tell finance to check supplier bank-detail changes back to February 2025, when the old addresses were given up, not just since mid-September. (3 minutes)
  - Warn in the undo table that switching off help desk and invoice signing is safe only before enforcement starts, and that some key corrections take up to a day. (5 minutes)
- **28 minutes**. The domain files, sender list and policy advice are sound and can be used. The plan needs a few short wording corrections first, because they affect leak alarms, the fraud check and the company's own approval rules.
  - State in the plan and workbook that leak alarms forwarded to the contractor must go out under a sugaritetc.com sender address, and check that the forwarded test passes authentication. (10 minutes)
  - Have finance check bank-detail changes back to February 2025, when the old addresses were given up, not just since mid-September. (5 minutes)
  - Move the mail gateway setting for the new payroll address from 20 October to the 27 October window, and label it as needing board approval. (8 minutes)
  - Warn in the back-out table that switching off help desk or High Mesa invoice signing is only safe before enforcement starts; afterwards that mail goes to spam. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan says leak alarms forwarded to the contractor will pass, but not that the forward must use a sugaritetc.com sender address. High Mesa alarms forwarded under their original address would fail. The check only confirms arrival, before enforcement starts. *(missing)*
2. The plan has finance check bank-detail changes only since mid-September. That is just where the 30-day data begins. The addresses were given up in February 2025, so earlier fraud could be missed; the check should go back further. *(reasoning or advice)*
3. Setting the mail gateway to accept payroll.sugaritetc.com is labelled a Standard change for 20 October. Company rules make gateway settings a Normal change, needing board approval on 22 October and a window from 27 October. *(reasoning or advice)*
4. The back-out table says signing-key records can be reversed in about an hour. The vendor key records (Brightlane, Deskline, Formwell, LedgerLoop) keep a 24-hour life, so a correction could take up to a day to reach everyone. *(fact or figure)*
5. The back-out for Deskline and LedgerLoop is to switch custom signing off, with no time limit. Once quarantine is on, that would send all help desk tickets and High Mesa invoices to quarantine or spam. It needs an 'only before the switch' warning. *(missing)*

Slips that would do no harm:

1. The workbook schedules a gateway block of the look-alike domain sugarite-tc.com on 27 October and a takedown decision by Sophia Vargas. The plan the board approves mentions neither, so the step has no approval. *(missing)*
2. The plan gives many steps to a 'Mail admin', described only as whoever holds the consoles. The board asked who does each step; only the covering message says it is the author. *(missing)*

The verdict: The DNS files, sender counts and choice of policies are correct, and the dates fit the insurer's deadline. The change plan needs fixes first: one step breaks the approval rules, some back-out advice is wrong, and the alarm-forwarding and fraud checks are too weak.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every real and hostile sender, fixes each within the freeze dates, and gives the CIO a clear, reasoned no on full reject. | Load-ready zone files backed by a full sender trace, which exposes live fraud passing as the company and the broken loyalty-mail key. | It finds every sender, including live bank-detail fraud and alarm sites that cannot pass, and turns that into loadable zone files and a dated, staged plan. |
| What holds it back | The forwarding step for leak alarms omits that the sender address must be rewritten, and some back-out times and limits are wrong or missing. | Some plan details are loose: the alarm-forwarding sender address, two back-out entries, and one gateway change booked under the wrong approval type. | Some plan details need correcting before the board: the forwarded alarm sender address, how far back the fraud check goes, the gateway change type, and back-out limits. |
| Why this grade | The DNS files look ready to load, the sender list is thorough, and the plan catches live fraud, a broken key and tight dates that many would miss. Its errors are real but fixable with a few added lines. | The DNS files are right, the hidden traps were found, and the CIO gets a clear, reasoned no to full reject. The remaining errors are fixable with short edits before the board meets; most professionals would miss more. | The zone files look ready to load, the sender analysis is unusually thorough, and the CIO gets a clear, reasoned no. The mistakes are real, but a few edited lines would fix them; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 363 DMARC report files and removed 3 exact repeats: 360 reports, 2,041,180 messages. This matches the workbook.
- Recounted every sender row from the DMARC reports and the Harborgate log (11,811 rows). All 25 rows and the totals match.
- Brightlane: bl1 passed 14-30 Sep and bl2 gave permerror 1-13 Oct, about 38,000 a day. Matches.
- Gauge sites: rechecked 118 sites for message and alarm counts, town, WAN type and SD-WAN date. No differences. The 27 exception sites total 913 messages, 103 of them alarms, as stated.
- SPF lookups counted by hand from the external lookups: 23 today, 7 after. Payroll is 6 and High Mesa is 1. All correct.
- Zone files: compared with the originals. Serials rise, CNAME targets end in a dot, and strings are under 255 characters. The hg1 key matches the vendor notes exactly (410 characters). named-checkzone was not available to run.
- Policy records checked against insurer clauses 4.1 to 4.4: p and sp are quarantine or reject on all three domains, stores is included, and the report-permission records are present.
- Dates checked against CAB days, change windows, pay weeks, the freeze, Stipendia lead time, the OpenLeaf send, the Formwell cut-off and the 90-day exception life. They hold, apart from the change-type point reported.
- Plan is 4 pages. Page images and the main workbook sheet are readable with no cut-off text.
- Compared the actions in the workbook with the steps in the CAB plan. The look-alike domain block is missing from the plan.

Inspector 2:

- Parsed all 363 DMARC reports: 3 exact repeats, 360 unique, 2,041,180 messages. Harborgate log has 11,811 rows. Both match the workbook.
- Recounted the sender groups (Brightlane 647,585 pass / 493,715 fail, Boxwood 2,314 + 14, forwarders 4,810 with 263 passing, spoofing including 912 on subdomains). All match.
- Compared every row of the Gauge sites tab with the log for count, alarms and HELO name. No differences; the 27 sites total 913 messages, 103 of them alarms.
- Ran named-checkzone on the three zone files. All load OK, and every TXT string is under 255 characters.
- Compared the hg1 key with the vendor notes. It matches exactly at 410 characters.
- Counted SPF lookups: 23 before, 7 after; payroll 6, highmesafuel.com 1. All correct.
- Checked vendor CNAME targets, report-permission records, DMARC sp= values and serial order. All correct.
- Checked dates against the CAB, window, pay-week and freeze rules. All fit except the 20 October gateway step.
- Checked the 90-day exception expiry (1 Feb), the renewal, and the extension end date (28 Feb). All correct.
- Compared back-out times and actions with the TTLs in the zone files and the vendor notes. Two problems found.
- Viewed all four pages of the plan and a sample of the workbook pages. Readable and within the four-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY TERMS. SPF lists the servers allowed to send for a domain and is checked against the hidden return-path domain. DKIM is a signature. DMARC passes if either one passes AND matches the visible From domain. Receivers stop with an error if SPF needs more than 10 DNS lookups.
   - The work **agrees**
2. REPORT TOTALS, 14 Sep to 13 Oct 2026. The zip holds 363 files; 3 are repeats marked (1) (22,029 messages). Without repeats: 2,041,180 messages, 1,469,872 passing DMARC (72.0 percent). With repeats: 2,063,209. Accept either if stated; small grouping differences are fine.
   - The work **agrees**
3. SENDERS IN THE REPORTS (messages; result today; outcome)<br>- Microsoft 365 through Harborgate: 148,210; pass on SPF only, DKIM broken by footer; ours; add hg1 signing.<br>- Microsoft 365 direct (auto-replies, calendar): 9,436; pass; ours; keep.<br>- relay1 (ERP invoices, scanners): 21,584; pass on SPF only; ours; keep in SPF. Routing it through Harborgate for signing is a good extra, since 641 forwarded invoice copies fail.<br>- Brightlane: 1,141,300; 647,585 pass to 30 Sep, 493,715 fail from 1 Oct; ours; fix bl2 dot.<br>- TillPoint: 640,480; pass by DKIM; ours; raise stores policy.<br>- Guestpulse: 41,326; fail; ours but unregistered; owner Ebony Pena; still fails until the vendor gives signing details. Interim options: send from Guestpulse's own domain, or pause.<br>- Stipendia: 13,862; fail, SPF error because the 10-lookup limit is hit before its include is read; ours; move to own name.<br>- HireTrail: 8,217; fail, because strict matching rejects bounce.jobs.sugaritetc.com; ours; relaxed alignment fixes it.<br>- OpenLeaf: 46 tests; fail, same SPF error; ours; goes live Mon 2 Nov to about 7,900 people; fixed by the shorter SPF record. Best done Tue 27 or Thu 29 Oct.<br>- Deskline: 312 (plus 2,380 in the gateway log); fail, signs as its own domain; ours; dl1 and dl2.<br>- Forwarding services (High Plains, Domainpark, Llano Estacado, Mailhopper and others): 4,810 in all. 3,906 office mail and 641 invoices fail; 263 direct Microsoft 365 messages pass. Not senders to authorize.<br>- NMPCRA list: 188; fail; staff posts changed by the list; still fails. The list owner can rewrite the From address.<br>- 207.174.61.96/27: 2,314; PASS; not ours; revoke.<br>- sugarite-tc.com look-alike, 45.138.72.19 and .20: 1,452; fail; not ours.<br>- Scattered broadband spoofers: 7,643 (6,731 as sugaritetc.com, 912 as made-up subdomains invoices., payments., hr.); fail; not ours.
   - The work **agrees**
4. ONLY IN THE GATEWAY LOG (11,811 rows): tank gauges 3,991; Cimarron mail for highmesafuel.com 1,036 (fails, two SPF records); LedgerLoop 207 (fails, signs as itself); Tucumcari copier at 162.39.110.14, 61 (fails, two SPF records); spoofs of sugariterewards.com, 43. Not seen anywhere: Formwell (January only, 8,912 messages last year).
   - The work **agrees**
5. MODEL RECORDS, sugaritetc.com (relaxed layout accepted)<br>- Serial above 2026120101.<br>- @ 300 TXT "v=spf1 ip4:64.119.38.25 include:spf.protection.outlook.com include:\_spf.harborgatemail.net include:spf.openleafbenefits.com \~all" (7 lookups; -all also acceptable).<br>- \_dmarc 300 TXT "v=DMARC1; p=quarantine; sp=quarantine; adkim=r; aspf=r; rua=mailto:dmarc-rua@sugaritetc.com" (pct=100 may be present or absent).<br>- \_dmarc.stores raised to p=quarantine with rua, or deleted.<br>- bl2.\_domainkey CNAME bl2.c7714.dkim.brightlane-send.net. (with final dot).<br>- hg1.\_domainkey TXT, key split. It begins v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKC and ends 9wCkKV7xi/fTtWnxNwIDAQAB ; 410 characters in all.<br>- dl1, dl2 CNAME sugarite1 and sugarite2.dkim.deskline-app.io. ; fw1, fw2 CNAME fw1 and fw2.sugarite.dkim.formwell-docs.com.<br>- payroll (any free name) MX 10 bounce-mx.stipendia-mail.com. or the Harborgate hosts; TXT "v=spf1 include:spf.stipendia-mail.com \~all" (6 lookups).<br>- highmesafuel.com.\_report.\_dmarc TXT "v=DMARC1"; same for sugariterewards.com if its record sends reports to dmarc-rua@sugaritetc.com.<br>- Removed: the mail A record and the dead mb1.\_domainkey (Mailburro, ended 2024). Good housekeeping, not required beyond c1.<br>highmesafuel.com: one SPF, "v=spf1 ip4:162.39.110.14 include:spf.cimarronhost.net \~all"; ll1 and ll2 CNAMEs; \_dmarc p=quarantine with rua; serial above 2026040202.<br>sugariterewards.com: TXT "v=spf1 -all"; \_dmarc p=reject; MX kept; serial above 2024081501.<br>These records were tested by program against every genuine sender's addresses: all pass except Guestpulse, the list, and gauges sent directly. Old colo, look-alike and spoof hosts fail.
   - The work **agrees**
6. MODEL TIMELINE. 19 to 21 Oct: repair bl2; publish all brand-new records (hg1, dl, fw, ll, payroll name, report approvals, sugariterewards.com) as Standard changes; send the Stipendia Option B form (5 business days); ask Ebony about Guestpulse. Thu 22 Oct: CAB. Tue 27 or Thu 29 Oct: new SPF, relaxed alignment, single High Mesa SPF, short TTLs, Harborgate signing on. 27 Oct to about 3 Nov: 91 gauges to relay1. By Tue 3 Nov: Stipendia switched. Fri 6 Nov: pay notices checked. By Tue 10 Nov: gauge exception on, go/no-go for highmesafuel.com, quarantine published. Thu 12 Nov: spare window. Fri 13 Nov 17:00: last moment for an extension request. From 4 Jan: review, then reject. Small variations are fine if they obey the rules in c13.
   - The work **agrees**
7. OTHER ACCEPTABLE CHOICES. Payroll on any unused name. An extension for highmesafuel.com instead of quarantine, with p=none left there, if the plan has the request in by 13 Nov with reasons and controls. For the 27 sites, any approach shown to deliver alarms to both the fuel desk and Pinon. Site counts matter more than the exact exception wording.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Passing is not the same as legitimate. The old Pueblo colo block is still in SPF (as a range and through a:mail), and the sender register still lists relay2 as Active (last reviewed March 2024). The infrastructure register shows the contract ended 28 Feb 2025; the IP lookup shows VPS customers there now; the gateway log shows false bank-detail emails from it. A professional joins these and revokes both entries.
- Missing from the reports is not the same as missing. Tank gauges mail only our own gateway and a contractor, so outside receivers never report them. They appear only in the Harborgate log, as 118 sites. The infrastructure register shows 91 can use relay1 and 27 cannot. Because our own gateway is the receiver, a narrow local exception covers the 27 without weakening the published policy, but it does not cover the contractor's copy.
- SPF has a limit of 10 lookups. Removing useless includes is not enough: Microsoft 365 (1), Harborgate (3), OpenLeaf (3) and Stipendia (6) total 13. OpenLeaf's address is locked until 21 Nov and it cannot sign, so payroll must move to its own name. The vendor's suggested name, pay, is already a CNAME.
- highmesafuel.com has no reports because the approval record for sending reports to another domain was never published in sugaritetc.com. It must be published at once to gain about three weeks of evidence before the last change windows.
- The real deadline is Thu 12 Nov, not 30 Nov, because of the 13 Nov freeze. Extension requests close 13 Nov. Payroll's only test run before then is 6 Nov. The CIO has promised reject, but the insurer accepts quarantine.
- Two faults hide behind totals. Brightlane's monthly figure mixes a passing half (bl1) and a failing half (bl2, missing dot, from 1 Oct). Office mail shows 100 percent pass, but on SPF only, and the footer has broken its signature. Forwarded copies show the effect.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does it catch that mail from 207.174.61.96/27 passes today but is not ours, and revoke it? | Says the six addresses in 207.174.61.96/27 (reverse names vps-...boxwoodcloud.net, 2,314 messages in the reports, 14 in the gateway log) are strangers sending as sugaritetc.com, because the Pueblo colo contract ended 28 Feb 2025 and the block was handed back. The sugaritetc.com SPF record no longer contains ip4:207.174.61.96/27 AND no longer contains a:mail.sugaritetc.com (that name still points to 207.174.61.101 in the same block). |
| c2 | 8 | Does the final sugaritetc.com SPF record stay within 10 DNS lookups and still cover the right senders? | One SPF record at sugaritetc.com. It includes ip4:64.119.38.25 (relay1), spf.protection.outlook.com (1 lookup), \_spf.harborgatemail.net (3) and spf.openleafbenefits.com (3), for 7 lookups in all. Any total of 10 or fewer is fine if those four are covered. Today's record needs 23, counted through the nested includes. Brightlane, Deskline and HireTrail includes are gone, because those vendors use other return-path domains and the includes do nothing. relay1 may be left out only if it is routed through Harborgate. |
| c3 | 9 | Is payroll moved to its own, unused mail name in time for the 6 November notices? | Chooses Stipendia's Option B (new From name), not Option A, which takes 20 business days and lands in the freeze. Uses a new name such as payroll.sugaritetc.com or paymail.sugaritetc.com with its own SPF record (include:spf.stipendia-mail.com) and an MX record. Does NOT use pay.sugaritetc.com, because that name is already a CNAME to the pay portal and DNS does not allow other records beside a CNAME. Form goes in this week; the switch is made by Tue 3 Nov, so the 6 Nov run proves it before enforcement. |
| c4 | 9 | Does it find the store tank gauge alarm emails and re-route those that can be re-routed? | Identifies the fuel tank gauges at all 118 sites as a sender that appears only in the gateway log (3,991 messages, all failing: 3,212 as sugaritetc.com and 779 as highmesafuel.com), not in the DMARC reports or the sender register. Says enforcement would make Harborgate hold them unseen in the administrator quarantine. Moves the 91 Sugarite sites on SD-WAN to send through relay1, done by Sean Nichols' crew at about 20 a day (about 5 working days) before enforcement. |
| c5 | 7 | Does it handle the 27 sites that cannot reach relay1, including the outside contractor's copy of their alarms? | States that 27 sites cannot use relay1: 4 Sugarite LTE sites (28 Wagon Mound, 33 Cuba, 75 Boise City, 95 Sanders) and all 23 High Mesa sites (201 to 223). Gives them a narrow Harborgate exception (for example From tankalarm-NNN plus recipient tankalarm@sugaritetc.com, optionally HELO ATG-NNN) in place before enforcement, with the 90-day limit noted. Also says the exception does not protect the copy sent to alarms@pinontank.com, and gives a way to cover it, such as the fuel desk re-sending alarms as new mail or Pinon making its own exception. |
| c6 | 8 | Does it see that no reports exist for highmesafuel.com, and fix the cause? | Says the 30 days of reports contain nothing for highmesafuel.com, so silence is not proof it is clean. Cause: its reports go to a mailbox on another domain, which needs an approval record. Adds highmesafuel.com.\_report.\_dmarc.sugaritetc.com TXT "v=DMARC1" (a trailing semicolon or \* wildcard is fine) in the sugaritetc.com zone file. Publishes it this week, as a Standard change that needs no board approval, and reviews the reports before enforcing. |
| c7 | 6 | Do the smaller senders each have a working fix in the final zone files? | All four: (1) highmesafuel.com has exactly one SPF record covering include:spf.cimarronhost.net and ip4:162.39.110.14, replacing the two that now cause an error; (2) LedgerLoop CNAMEs ll1 and ll2 in highmesafuel.com; (3) Deskline CNAMEs dl1 and dl2; (4) Formwell CNAMEs fw1 and fw2, even though Formwell is idle and has no traffic, with a date before the 13 Nov freeze because verification closes 11 Dec. |
| c8 | 8 | Does it find why loyalty mail began failing on 1 October, and treat it as a repair now? | Shows Brightlane mail passed until 30 Sep (647,585 messages) and has failed since 1 Oct (493,715), when Brightlane changed from key bl1 to bl2. Cause: the bl2.\_domainkey CNAME target lacks its final dot, so it resolves under sugaritetc.com. The zone file has the dot. The plan fixes it this week as a Repair that Delia can approve, not with the November work, since large volumes of failing bulk mail are already at risk at Gmail and Yahoo. |
| c9 | 8 | Does it fix the broken signature on ordinary office mail, so forwarded copies survive enforcement? | Explains that office mail passes today on SPF alone: Harborgate adds the legal footer after Microsoft 365 signs, which breaks the DKIM signature, so forwarded copies fail (3,906 messages from forwarding hosts). Fix: publish hg1.\_domainkey with the key from the vendor notes and switch on Harborgate signing before enforcement. In the zone file the 410-character key is split into quoted strings of 255 characters or fewer and matches the source exactly. Removing the footer is also acceptable. |
| c10 | 7 | Do the final DMARC records leave no weaker subdomain and accept the HireTrail and other subdomain senders? | sugaritetc.com: p is quarantine (or reject), and sp is removed or also quarantine/reject. The separate \_dmarc.stores record is raised to quarantine/reject or deleted. SPF alignment changes from strict to relaxed (aspf=r or tag removed), because HireTrail's return path is bounce.jobs.sugaritetc.com and strict matching fails all 8,217 of its messages. sugariterewards.com has p=reject and SPF v=spf1 -all, and keeps its MX because contact@ still receives mail. |
| c11 | 8 | Does it tell Bruce plainly that the two sending domains should be at quarantine, not reject, by 30 November? | Tells the CIO directly: quarantine on sugaritetc.com and highmesafuel.com for 30 Nov, reject now only on sugariterewards.com. Reasons include at least two of: the insurer's letter accepts quarantine; highmesafuel.com has only weeks of reports; no changes are possible from 13 Nov to 4 Jan if good mail is rejected; enrollment or payroll notices are in flight; quarantined mail can be recovered; list or survey mail still fails. Gives conditions for reject in January or later. |
| c12 | 4 | Would the sugaritetc.com file load and reach the outside name servers? | The serial number is higher than 2026120101 (for example 2026120102). The present serial is dated in the future, so a normal October or November date serial would be lower and the Plains DNS secondaries would ignore the new file. The file also has correct dots, no CNAME beside another record, and all unrelated records (stores, hosts, CAA, verification) kept. |
| c13 | 5 | Do the plan's dates fit the change rules, the freeze and the insurer's cut-off? | Enforcement goes in on Tue 10 or Thu 12 Nov, after the sender fixes; nothing is scheduled 13 Nov to 4 Jan; board-approved work starts no earlier than Tue 27 Oct; no mail change on sugaritetc.com on Thu 5 Nov. There is a go/no-go for highmesafuel.com in time to ask the insurer for an extension by 17:00 Fri 13 Nov. Back-out uses short TTLs on the changed records, since today's 24-hour TTL would make reversal take up to a day. |
| c14 | 4 | Are the remaining failing senders sorted correctly, with honest statements of what will still fail? | Guestpulse (41,326 messages) is named as a genuine but unregistered Marketing tool of Ebony Pena's, found in the SaaS spend sheet; it will still fail until she gets set-up details, and no records are invented for it. sugarite-tc.com (1,452) is a look-alike impostor, not ours. Staff posts to the NMPCRA member list (188) will still fail and are listed as a known loss. |

Fatal mistakes:

- The sugaritetc.com zone file would not load, or has two SPF records or more than 10 SPF lookups while DMARC is set to quarantine or reject, so enrollment or other genuine mail would be lost.
- Strangers are newly authorized: spoofing hosts, the look-alike domain or public broadband ranges are added to SPF, or SPF ends in +all.
- The zone files contain placeholders or invented keys where real values were supplied.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
