# Fix email authentication and enforce DMARC

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21775

> **O\*NET task:** Identify or implement solutions to information security problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Correct a property manager's DNS records so its real email passes authentication, and write the change request that moves the domain to blocking spoofed mail. |
|:---|:---|
| Employer (invented) | Corlears Residential Management, New York, NY |
| To hand over | Updated DNS zone file and Word change request |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **15 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#infosec-eng** | Tuesday, May 12, 2026
>
> **Grace Myers** 9:52 AM  
> @Madison need you on the spoofing thing today. another shareholder got a fake "new payment portal" email from billing@ our domain, five since April. Scott wants it stopped and he's right, DMARC has sat at p=none since 2024
>
> **Grace Myers** 9:55 AM  
> what I agreed with him:
> - Thu May 14 window: get our own senders passing
> - Thu May 28: quarantine
> - Thu June 18: reject
>
> we can't lose real mail on the way. statements go out on the 1st, if those land in junk I'll be hearing about it till Christmas
>
> **Zachary Green** 10:01 AM  
> I'm the one pushing DNS. for Thursday pls give me the full zone file ready to load, not a list of edits. start from yesterday's export. the two later ones I'll do by hand from the CR so put the exact records in there
>
> **Grace Myers** 10:06 AM  
> so two things:
> 1. updated zone file for May 14
> 2. one change request covering all three windows, on Diane's template (Word)
>
> CAB is tomorrow at 2, Diane chairs and reads every line. she'll ask what happens to each sender and how we back out of each step
>
> **Grace Myers** 10:08 AM  
> in the folder: zone export, Zach's lookups, last 30 days of DMARC reports, Tyrone's sender list, vendor answers (all in his email), CR template
>
> oh and Frances says the doormen's schedule emails keep going to junk, has to be the same mess. fix that too
>
> walking into budget, back around 3. need both by end of day

Files that came with it ([all of them as text](inputs-as-text.md)):

- [change\_request\_template\_IT-CR-04.docx](inputs/change_request_template_IT-CR-04.docx) · Word document, 39 KB
- [corlearsresidential.com.zone](inputs/corlearsresidential.com.zone) · ZONE file, 4 KB
- [dmarc\_aggregate\_2026-04-11\_to\_2026-05-10.csv](inputs/dmarc_aggregate_2026-04-11_to_2026-05-10.csv) · CSV table, 1.2 MB
- [dns\_lookups\_2026-05-11.txt](inputs/dns_lookups_2026-05-11.txt) · text, 5 KB
- [email\_sender\_inventory.xlsx](inputs/email_sender_inventory.xlsx) · Excel workbook, 7 KB
- [vendor\_replies\_2026-05-08.eml](inputs/vendor_replies_2026-05-08.eml) · email, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [change\_request\_DMARC\_2026-05-13.docx](output/change_request_DMARC_2026-05-13.docx) · Word document, 48 KB
- [corlearsresidential.com.zone](output/corlearsresidential.com.zone) · ZONE file, 5 KB

change\_request\_DMARC\_2026-05-13.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="change_request_DMARC_2026-05-13.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="change_request_DMARC_2026-05-13.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Grace, the May 14 zone file and the change request on Diane's template are both ready. Your three dates hold, but May 28 depends on Domara.
>
> **Why we can't go straight to quarantine:** a quarter of our own mail would fail today, including every Domara statement. May 14 fixes everything except leasing and one outside mailing list, both covered below.
>
> **Statements**
> - Domara switches us over within 2 business days of hearing the records are live, so Tyrone needs to tell them Friday morning, May 15. That puts the switch at Tuesday, May 19.
> - The first statements under quarantine go out June 1.
> - The change request says no quarantine unless Domara shows five clean days first. If it doesn't, quarantine moves to June 4, and June 18 can still hold.
>
> **Doormen's emails:** it is the same mess. PorterShift depends entirely on our approved-sender list, which is over the size limit, so receivers reject the check. May 14 fixes that and adds a signature. The first weekly schedule to check is May 21, so Frances should confirm then.
>
> **What this won't stop**
> - **Leasing:** Keylight can't sign as us until July 14. I gave leasing its own monitor-only policy so its mail keeps flowing, but that address can still be faked until a follow-up change.
> - **Look-alike domains:** one faker already uses corlears-residents-notice.com. Reject can't block mail sent openly from that name, so Scott should know. I'd ask for a takedown.
> - **Block associations mailing list:** staff posts to it (85 in 30 days) will go to junk, then be refused, unless the list owner changes a setting.
>
> **Zach**
> - The file only loads safely if the live serial is still 2026042301.
> - I had no zone checker here, only my own syntax and sender tests, so run yours first.
> - Look up the new Fixwell and Domara names before the window, since they weren't in your May 11 lookups.
> - I also removed the four leftover Minutebook records and cut the DMARC record's TTL to 5 minutes so back-outs are quick.
> - Once Domara switches, don't reload the old file, because it would break their mail.
>
> **Please check before CAB**
> - I put you down as go/no-go decider and Madison as preparer.
> - The change request gives jobs to Tyrone, Frances, A. Simmons and Madison that they haven't agreed to yet.
> - It also asks CAB to pre-approve back-outs outside the Thursday window.
>
> Files are in output/:
> - corlearsresidential.com.zone
> - change_request_DMARC_2026-05-13.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The file is ready to load, and the request covers every sender, exact values and back-outs. The newsletter check is already set for that afternoon, and the miscounted old records are listed correctly where it matters.
- **Nothing** (counts). The settings file is correct and matches the change request and vendor answers. Every sender, check and back-out is covered. The newsletter check is already set for that afternoon, and the miscounted leftover records change nothing anyone does.
- **Nothing**. The settings file matches the vendors' instructions, and the figures match the mail reports. Every sender and back-out is covered. The newsletter check is already written down for that afternoon, and the miscounted records change nothing anyone does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The go/no-go for May 28 is decided at noon on May 27, but one of its pass marks is a newsletter not sent until May 28. The plan needs a final check that afternoon, before the 10 PM change. *(reasoning or advice)*
2. The service table says four leftover Minutebook records are removed. Only three are deleted; the fourth item is an entry taken out of the approved-senders record, which stays. The exact-changes table has it right. *(fact or figure)*

The verdict: The zone file is complete and correct, and the change request gives exact records, sender-by-sender effects and workable back-outs that protect the June 1 statements. Its only faults are a newsletter check scheduled after the decision it feeds and a small miscount.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It repairs every fixable sender, shields leasing mail with its own policy, and blocks enforcement until the statement vendor is proven to pass. | The zone file fixes every sender that can be fixed, and the plan blocks quarantine until Domara's statements are proven to pass. | The zone file is ready to load, and the staged plan holds back quarantine until the billing vendor's statements are proven to pass. |
| What holds it back | The May 28 go/no-go is decided the day before, yet one of its checks depends on a newsletter sent on May 28 itself. | The May 28 go/no-go is decided at noon the day before, yet one pass mark needs a newsletter sent on May 28. | The May 28 go/no-go is decided a day before one of its own checks, the newsletter, can be done. |
| Why this grade | The zone file is ready to load, message counts match the reports, and traps like the leasing system and unsafe rollback are handled. The two slips are trivial; most professionals would miss something more important. | Both files can be used as they stand. It catches the traps many would miss: the overlong sender list, the unlisted relay, leasing mail and unsafe back-outs. The two slips are minor and easily corrected. | Both files can be used as they stand. The records and message counts match the source files, every sender is covered, and the back-out steps avoid traps many professionals would miss. The two slips are trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The file to load and the exact records for all three dates are right, every sender is covered, and each step can be undone. The slips are in wording and timing of minor checks, and wouldn't cause lost mail.
- **Nothing** (the middle answer). The zone file and exact records match the vendors' instructions, and every sender and back-out is covered. The newsletter timing, leasing check wording and Minutebook count are small slips that would not change what anyone does.
- **Nothing**. The settings file is right, and the change request gives exact values, effects on each sender and back-outs. The newsletter check falls after the decision but clearly says when to do it, and that sender already passes. Other slips change nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Make the May 27 decision provisional, then add a May 28 afternoon newsletter check with a named checker and a final written go or hold before the 10 PM change.
- **15 minutes** (counts). Make the May 27 decision provisional, then add a May 28 afternoon newsletter check with a named checker and Grace's final go or hold before 10 PM, matching all sections.
- **20 minutes**. Make the May 27 decision provisional, then add a named person's May 28 afternoon newsletter check and Grace's final go-or-hold before 10 PM, matching the schedule, checks and notification sections.

### Confirmed mistakes

Mistakes that matter:

1. The May 28 go/no-go decision is due at noon on May 27, but one required check is on a newsletter sent May 28. No step, person or final hold covers that later check, so the decision cannot be completed as written. *(reasoning or advice)*

Slips that would do no harm:

1. The leasing check passes if reports show policy "none", but they already show that today, inherited from the main domain. It should check that reports name leasing.corlearsresidential.com as the policy's own domain. *(reasoning or advice)*
2. The change request and message say four leftover Minutebook records are removed. Only three are deleted; the fourth item is an entry taken out of the approved-sender record, which stays. The exact change list is correct. *(fact or figure)*

The verdict: The zone file is correct and ready to load, and the change request protects the statement runs with exact records and workable back-outs. Its one notable flaw is a May 28 newsletter check scheduled after the go/no-go decision that depends on it.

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
| What it does best | It fixes every sender that can be fixed, protects leasing mail, and blocks quarantine until Domara's statements are proven to pass. | The zone file is ready to load, fixes every sender that can be fixed, and blocks quarantine until Domara's statements are proven to pass. | The zone file is correct and ready to load, and the plan blocks quarantine until Domara's statements are proven to pass. |
| What holds it back | The May 28 go/no-go is due at noon on May 27 but relies on a newsletter not sent until the next day. | The May 28 go/no-go is set for noon May 27, yet one check needs a newsletter sent May 28, with no one assigned. | The May 28 go/no-go is decided at noon on May 27 but relies partly on a newsletter not sent until May 28. |
| Why this grade | The zone file is right and the message counts match the reports. It handles traps many would miss, such as leasing mail and unsafe back-outs. The newsletter timing clash is real but easily fixed before May 28. | The file and exact records are right, message counts match the reports, and each sender and back-out is covered. The newsletter timing clash is real but takes one line to fix and concerns a sender that already passes. | Every record and mail count I checked matches the source files. It repairs the failing senders that can be fixed, shields leasing mail and gives exact back-outs. The newsletter timing clash is real but takes one line to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the 30-day DMARC totals by sender: 397,582 messages in all, 6,604 fake, 390,978 ours, 97,537 of ours failing. Every sender count in section 2 matches.
- Counted SPF lookups from the May 11 dig output: 15 in the old record, 3 in the new one. Both match the work. The new SPF covers both relays, Microsoft 365 and PorterShift.
- Parsed the submitted zone file with dnspython: it loads with no errors, and the \_dmarc TTL is 300.
- Diffed the new zone against the export: only the intended edits are present, and they match section 3 of the change request.
- Compared the PorterShift key in the zone file and the Word document with the vendor email: identical in both, split into strings of 200 and 210 characters.
- Checked the Domara, Fixwell and Keylight records and dates against the vendor replies: correct.
- Checked weekdays, the 2-business-day Domara timing, the newsletter cycle (Apr 16, Apr 30, then May 14, May 28) and the Thursday schedule runs: dates are right, but the newsletter check falls after its decision point.
- Checked the DMARC quarantine, reject and back-out records and serials: syntax and order are correct.
- Looked at all eight page images: readable, no overlaps, and all template sections are filled in.

Inspector 2:

- Parsed both zone files with dnspython and compared them: the submission loads, the serial rises to 2026051401, and the only differences are the ones listed in CR section 3.
- Joined the two PorterShift DKIM strings: 200 + 210 characters, identical to the vendor's value in both the zone and the CR, and a valid 2048-bit key.
- Counted SPF lookups from the dig output: old record 15, new record 3. Both claims are correct, and both relay IPs, Microsoft 365 and PorterShift are covered.
- Checked the Domara and Fixwell CNAMEs against the vendor email: exact match. fw1 and all four Minutebook records are removed.
- Recalculated every volume from the DMARC CSV: 390,978 own messages, 97,537 failing, 6,604 spoofed. All per-sender counts in section 2 match.
- Checked that SendGrid, Mailchimp, Domara and Fixwell use their own or a subdomain return-path. Taking them out of the root SPF breaks nothing.
- Checked the May 28 and June 18 DMARC records, serials and back-out values: valid syntax and consistent. Leasing is shielded by its own \_dmarc record.
- Checked weekdays, Domara's 2-business-day switch (May 15 to May 19), the statement and arrears dates, and the fortnightly newsletter dates (Apr 16 and 30, so May 14 and 28): all correct.
- Compared the CR with Diane's template: every section is kept and filled in. All 8 page images are readable with no overlaps.
- Checked the go/no-go checks against the implementation timeline: one check falls after its own decision point, and one pass mark proves nothing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Current SPF for corlearsresidential.com needs 15 DNS lookups (a 1, mx 1, outlook 1, sendgrid 2, mcsv 1, domara 3, minutebook 3, fixwell 1, portershift 2) against the RFC 7208 limit of 10. Evaluation stops with permerror before reaching spf.portershift.io, which is why all 14,514 reported PorterShift messages fail (spf permerror, no DKIM) and doormen's schedules go to junk. The same happens to relay02.
   - The work **agrees**
2. DMARC reports, Apr 11-May 10: 397,582 messages, 293,441 pass (73.8%). Legitimate senders failing: Domara 52,825 (signs d=domara-mail.net, bounces.domara-mail.net, so unaligned); Fixwell 16,991 (signs with fw2, key not published); PorterShift 14,514; relay02 203.0.113.140 8,889 (not in SPF); Keylight 4,233 (leasing subdomain, unaligned). Passing and needing no new records: Microsoft 365, SendGrid, Mailchimp (by DKIM), relay01. Spoofing is 6,604 messages from 192.0.2.14/.77/.78/.131/.203, 950 of them as the non-existent billing.corlearsresidential.com. About 85 mailing-list messages fail because the list breaks DKIM; small accepted loss.
   - The work **agrees**
3. New SPF is equivalent to: v=spf1 ip4:203.0.113.25 ip4:203.0.113.140 include:spf.protection.outlook.com include:spf.portershift.io \~all - 3 lookups (-all also acceptable). relay02 is added; a, mx, sendgrid, mcsv, domara, minutebook and fixwell are removed because none of those services uses corlearsresidential.com itself as return-path (see spf\_domains in the reports) or they are retired. Only one SPF record at the apex. Keeping a needless include or two is tolerable only if the total stays at 10 or below and PorterShift and relay02 pass.
   - The work **agrees**
4. Records added on May 14: CNAME dmr1.\_domainkey, dmr2.\_domainkey and ledger-bounce (Domara targets with trailing dots); CNAME fw2.\_domainkey -> fw2.dkim.fixwelldesk.com.; TXT ps2026.\_domainkey with the 410-character key split into quoted strings of 255 characters or fewer that join back to the exact value.
   - The work **agrees**
5. Records removed: fw1.\_domainkey, mb1.\_domainkey, board CNAME (target is NXDOMAIN, dangling), minutebook-verify TXT. All other records are kept, including pay (Domara), em7714, s1/s2, k2/k3 and leasing MX/TXT. SOA serial is raised above 2026042301, e.g. 2026051401. The May 14 zone file still has p=none at \_dmarc.
   - The work **agrees**
6. Keylight cannot align before July 14, 2026, after the June 18 reject date. leasing.corlearsresidential.com therefore needs its own record, \_dmarc.leasing TXT v=DMARC1; p=none; rua=mailto:dmarc-rua@corlearsresidential.com (fo=1 optional), live before quarantine on May 28, and tightened after the Keylight 8.4 upgrade. Setting sp=none on the main domain is the weaker answer, because it leaves invented subdomains such as billing. open to the spoofing seen in the reports.
   - The work **agrees**
7. Later windows: May 28 \_dmarc TXT v=DMARC1; p=quarantine; rua=mailto:dmarc-rua@corlearsresidential.com; fo=1. June 18 same with p=reject. Subdomains inherit (sp equal to p or omitted); alignment stays relaxed, since SendGrid's em7714 and Domara's ledger-bounce return-paths are subdomains.
   - The work **agrees**
8. Domara gate: reply on case 00718834 after the May 14 change (by Fri May 15), switch due within 2 business days (by Tue May 19). Daily receipts must show aligned DKIM/SPF before quarantine on May 28, otherwise it is held, because the statement run is June 1 (32,179 messages reported on May 1). The June 1 run and June 15 arrears run are then checked before reject on June 18. The May 15 arrears run still goes out unaligned under p=none, which does no harm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
