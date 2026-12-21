# Clear the weekly email quarantine and fix filters

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › everyday assignment for O\*NET task 15206

> **O\*NET task:** Configure, monitor, and maintain email applications or virus protection software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The people and their mail addresses are invented, although the addresses use the names of real mail services.

| What was asked | Decide what happens to a week of quarantined email at a mechanical contractor, and write the script that stops good mail being held again. |
|:---|:---|
| Employer (invented) | Rincon Valley Mechanical, Inc., Tucson, AZ |
| To hand over | Excel quarantine review sheet and Exchange Online PowerShell change script |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane Crawford <dcrawford@rinconvalleymech.com>  
> **To:** Jason Olson <jolson@rinconvalleymech.com>  
> **Date:** Monday, September 21, 2026, 7:34 AM  
> **Subject:** Quarantine review, week of 9/14
>
> Jason,
>
> You have the weekly quarantine review today. It's 159 messages. Exports are attached, along with the open tickets, the register and our standard (IT-STD-014). I pulled the current filter settings this morning.
>
> I need two things by 4:00:
>
> 1. The review sheet (.xlsx), with a decision on every message. Kai will work through releases and deletes straight from it, and he'll use the ticket column to answer people. Margaret gets the bank change ones, so make those easy to find.
>
> 2. The filter change script (.ps1) for Exchange Online. I'll read it and run it myself at 6:00 tonight. I'll already be connected, so leave the sign-in out. I don't expect you to test it against the tenant, but it has to be ready to run as is.
>
> The same good mail has been getting stuck three weeks in a row, and Lars and Crystal have both been in my office about it. Fix that properly this time. Releasing it again every Monday is not a fix. At the same time, don't open the door any wider than the standard allows, whatever people asked for in their tickets.
>
> Leave the rest of the settings alone. We do the policy review in October.
>
> Attached:
> - quarantine_export_2026-09-14_to_09-20.csv
> - email_events_2026-09-14_to_09-20.csv (same messages, one line per recipient, with authentication, attachments and links)
> - exo_filter_settings_2026-09-21.txt
> - helpdesk_release_requests.csv
> - partner_sender_register.xlsx
> - IT-STD-014_Email_Quarantine_and_Filtering.docx
>
> Diane

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-STD-014\_Email\_Quarantine\_and\_Filtering.docx](inputs/IT-STD-014_Email_Quarantine_and_Filtering.docx) · Word document, 40 KB
- [email\_events\_2026-09-14\_to\_09-20.csv](inputs/email_events_2026-09-14_to_09-20.csv) · CSV table, 51 KB
- [exo\_filter\_settings\_2026-09-21.txt](inputs/exo_filter_settings_2026-09-21.txt) · text, 7 KB
- [helpdesk\_release\_requests.csv](inputs/helpdesk_release_requests.csv) · CSV table, 4 KB
- [partner\_sender\_register.xlsx](inputs/partner_sender_register.xlsx) · Excel workbook, 11 KB
- [quarantine\_export\_2026-09-14\_to\_09-20.csv](inputs/quarantine_export_2026-09-14_to_09-20.csv) · CSV table, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [filter\_changes\_2026-09-21.ps1](output/filter_changes_2026-09-21.ps1) · PS1 file, 17 KB
- [quarantine\_review\_2026-09-21.xlsx](output/quarantine_review_2026-09-21.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diane,
>
> The review sheet and the filter script are ready. All 159 messages have a decision:
>
> | Decision | Messages |
> |---|---|
> | RELEASE | 57 |
> | DELETE | 52 |
> | LEAVE | 45 |
> | NONE (already released 9/14) | 3 |
> | REFER to Margaret | 2 |
>
> **Time-sensitive**
> - **Margaret:** Arroyo Equipment Rental and Sonoita Water Treatment both sent bank changes. They are at the top of the sheet and on their own tab, with the phone numbers on file. Crystal asked for the Arroyo one so she could update their details before the next check run, so she needs to hold off until Margaret has called.
> - **PayDraw lien waiver (draw 6, job 2607):** Margaret needs it signed by Wednesday. Kai should release it first.
>
> **The script** makes 20 changes, and each number matches the Filter change column in the sheet.
> - **Nine changes stop the repeat holds:** BidTrellis, PlanVault, Desertaire quotes, Old Pueblo invoices, Trailhead, Rincon Valley Metals, Marilyn's home address, and zip files from Linden & Ames and Vega Alta.
> - **Eleven are blocks:** five lookalike domains, two forged-address pairs, and four phishing addresses for 90 days.
> - **It only adds entries.** Nothing existing is changed, and it is safe to run twice. I tested it against simulated Exchange commands, not your tenant.
>
> **What will still get held**
> - **PayDraw:** Microsoft marked it high confidence phish, which the standard says we can't allow by an entry. Both messages are marked Submit to Microsoft. When Kai submits them, he should not add an allow entry.
> - **Cholla Bend:** Lars asked for a whitelist, but they aren't in the register. Both emails are released, with no filter change.
> - **Job applicants:** Tamika asked us to allow gmail.com, which the standard rules out. Four applications are released. A fifth only links to a resume, so it stays held.
> - **Catalina updater:** It's an .exe, so it is never released. Ingrid needs Catalina to use the file drop before Thursday's PM.
>
> I added a tab of suggested ticket answers for Kai. Some say the filter is already fixed, so those are marked to send only after your 6:00 run.
>
> Files are in output/:
> - quarantine_review_2026-09-21.xlsx
> - filter_changes_2026-09-21.ps1

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 159 messages have a decision that fits the company's standard. The script fixes the recurring blocked mail without allowing more than permitted, and reads as ready to run. Bank changes are easy to find.
- **Nothing** (counts). All 159 messages have a decision that fits the company's rules. Bank changes are on their own page. The script fixes the repeat hold-ups narrowly, blocks the fakes and leaves other settings alone.
- **Nothing**. All 159 held messages have a decision that fits the company standard. The script fixes the recurring problem senders without opening the filter too wide, and it can be run tonight after Diane's planned read-through.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 159 held messages get a decision that follows the company standard, and the two genuine bank-change requests are set apart for the Controller. The script fixes the recurring holds narrowly and keeps existing settings. No mistakes found, though the script was read, not run.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Each recurring hold is fixed at the control that caused it, as narrowly as the standard allows, and all 159 message decisions hold up. | Every held message is decided correctly, and each recurring problem is fixed at the exact control that caught it, no wider than the standard allows. | Every message gets a sound decision, and each recurring problem is fixed at the control that held it, no wider than the standard allows. |
| What holds it back | The script is long, with helper functions and checks Diane must read through before running it at 6:00. | The script carries a lot of helper code, so Diane has more to read before running it than a plain list of commands. | The script is long, with helper functions and checks Diane must read through before running it at 6:00. |
| Why this grade | Every held message has a sound decision, the fakes are separated from the real senders, and the script stops the repeat problems without loosening security. The Controller's call list and ready-made ticket replies go beyond what most would hand in. | All 159 messages are handled by the rules, real bank changes are set apart for Margaret, and the 20 filter changes stop the repeat problem safely. Ready-made ticket answers go beyond what most would hand in. | All 159 messages are covered with correct times and decisions that follow the standard. The 20 filter changes are narrow, safe to rerun and well explained. Margaret's call list and ready-made ticket answers go beyond what most would hand in. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 159 messages carry a decision that follows the company standard. The script makes only permitted changes, fixes the repeat holds and leaves other settings alone. Kai, Margaret and Diane can use both files today.
- **Nothing** (counts). Every held message has a decision that fits the company standard. Bank changes are easy to find. The script fixes the repeat holds narrowly, blocks the fakes, and reads as ready to run tonight.
- **Nothing**. All 159 messages have a sensible decision that matches the company standard. Both genuine-looking bank changes are set aside for Margaret. The script fixes the repeat holds narrowly, changes nothing existing, and reads as ready to run tonight.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 159 held emails get the decision the company's standard calls for, and the two bank-change requests are easy to find. The script fixes the repeat holds without loosening the filter beyond the standard. No mistakes were found, though the script was read, not run.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every repeat hold is fixed at the control that caused it, as narrowly as the standard allows, in a script that checks itself and can be rerun. | Every held message gets a sound decision, and each recurring hold is fixed at the exact control that caused it, no wider than the standard allows. | Every held message gets a decision that follows the standard, and each repeat hold is fixed at the exact control that caught it. |
| What holds it back | The script is longer than a typical admin script, so Diane has more to read before running it, and it was tested only against simulated commands. | The script is long, with more helper code than 20 simple additions need, so Diane has more to read before running it. | The script's helper functions and repeat checks make it longer to read before a 6:00 run than a plain list of commands. |
| Why this grade | All 159 messages have a sound decision, the traps in the mail were caught, and the filter changes follow the company standard. The bank-change tab and ready-made ticket answers go beyond what most administrators would deliver. | All 159 decisions follow the company's rules, including the traps. The script fixes the repeat problem safely and checks itself. Margaret's bank-change tab and the ready-made ticket answers go beyond what most administrators would deliver. | All 159 decisions are made and the traps are avoided. The script fixes the recurring holds without loosening the rules, and can safely be run twice. Bank changes have their own tab, and ready-made ticket answers go beyond the request. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out decisions for all 159 messages from the standard, register, tickets and event data before comparing: all match the sheet (57 RELEASE, 52 DELETE, 45 LEAVE, 3 NONE, 2 REFER).
- Checked message IDs, Tucson times (UTC minus 7), senders, recipients and subjects by code against both exports: no differences, none missing.
- Checked ticket numbers against the 15 tickets: correct on the messages they concern.
- Counted repeat holds per sender: the nine allow changes are the ones the standard calls for. Single holds (Tanque Verde, Sandario, SignHarbor and others) are rightly left alone.
- Counted phishing by address and checked lookalike domains and forged pairs: the 11 blocks are right, and the already blocked rinconvalley-mech.com is not repeated.
- Ran the script twice in PowerShell 7.4 against mock Exchange commands: all 20 changes applied, existing exceptions were kept, and the second run skipped everything.
- Checked cmdlets, parameters, 45-day removal, 90-day expiry, no-expiry domain blocks, notes and before/after printout against IT-STD-014: they comply.
- Checked the bank change tab: partner phone numbers, last-checked dates, expiry times and fake bank change rows match the register and exports.
- Checked the suggested ticket answers and the message's claims and counts against the files: they agree. The claim of earlier mock testing cannot be confirmed from the files.
- Looked at page images of the Review, bank change and ticket tabs: nothing that stops them being used.

Inspector 2:

- Matched all 159 rows in the sheet to the quarantine export and the email events by network message ID: none missing, extra or duplicated. From, recipients and subject all match.
- Recalculated UTC minus 7 hours for every Received value: 0 mismatches.
- Worked out the decision for each message from IT-STD-014 sections 3 and 4, the register, the authentication results, attachments, links and tickets. The sheet's decisions agree: 57 RELEASE, 52 DELETE, 45 LEAVE, 3 NONE, 2 REFER. These match the totals in the message.
- Counted messages and mailboxes for each repeat sender, including ones already released. The nine allow changes are the ones the standard calls for, and senders with only one held message are left alone.
- Checked the blocks: five lookalike domains with no expiry, two forged-address spoof pairs, and four addresses that reached three or more mailboxes for 90 days. The counts in the comments and notes are right, and the already blocked rinconvalley-mech.com is not added again.
- Checked each fix against the control that held the mail (spam or bulk, spoof, impersonation, archive rule). All are at the right control, use a single address where the control takes one, and set allow entries to drop off after 45 days.
- Ran the .ps1 in PowerShell 7.4.6 against mock Exchange cmdlets. All 20 changes were made, the existing exception lists were kept, and before and after settings were printed.
- Ran the script a second time: all 20 changes were skipped as already in place, with no duplicates.
- Compared the Filter change column with the script numbers C01 to C20: consistent. Both PayDraw messages are marked Submit to Microsoft.
- Checked the bank change tab against the register and export (phone numbers, last checked dates, expiry dates): correct.
- Checked the 15 suggested ticket answers against the tickets and decisions: correct.
- Looked at page images for the review sheet, the bank change tab and the ticket answers tab, and checked column order, file names, filter and frozen header: nothing missing or unusable.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 159 messages are present and decided correctly under IT-STD-014. The twenty filter changes match the sheet, use the right controls and scopes, and the script is ready to run as is.
- **GPT-6.1 Terra (OpenAI): nothing**. The review covers all 159 messages, identifies the priority referrals, and provides a numbered filter script consistent with the supplied standard.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision totals for the 159 held messages: RELEASE 57, REFER 2, DELETE 52, LEAVE 45, NONE 3 (the three Kai already released: BidTrellis Grant Rd invitation, Old Pueblo invoice 311874, Desertaire quote Q-88213). Found by joining the two exports on network message ID and applying IT-STD-014 sections 3 and 4 with the register and tickets.
   - The work **agrees**
2. The two REFER messages are bank-change requests from real registered partners that pass authentication: Arroyo Equipment Rental (ar@arroyorents.com, HD-20960) and Sonoita Water Treatment (accounting@sonoitawater.com). Neither is released; both go to Controller Margaret Fox. The similar 'banking information has changed' mail from oldpueblopipes.com is a lookalike and is DELETE.
   - The work **agrees**
3. Allow changes (two or more good messages held, sender registered or confirmed), each at the control that held the mail: sender allow entries with RemoveAfter 45 for invites@bidtrellis.com (7), addenda@swplanvault.com (4), quotes@desertaire-supply.com (3); spoof pairs allowed for ar@oldpueblopipe.com via paperlanebilling.com (External, 5) and safety@rinconvalleymech.com via trailheadlms.com (Internal, 6); anti-phish trusted sender mpruitt.home@gmail.com (3) and trusted domain rinconvalleymetals.com (3); archive mail flow rule exceptions lindenames.com (3) and vegaaltacontractors.com (2).
   - The work **agrees**
4. The script must keep what is already there: ExceptIfSenderDomainIs still holds pantanoeng.com, kesslerdunn.com, copperlinetab.com and montroseridge.com after the two additions, ExcludedSenders still holds l.castillo.baseball@outlook.com, and ExcludedDomains still holds rinconvalleyministorage.com.
   - The work **agrees**
5. Block changes: five lookalike domains with no expiry (oldpueblopipes.com, desertairesupply.co, rinconvalleymecn.com, kesslerdunn-bids.com, signharbor-docs.com); four sender addresses for 90 days, each reaching three or more mailboxes (notify@voxnote-delivery.com 6, office@brightforkdental.com 4, mpruitt.office@gmail.com 4, renewals@azroc-renewals.com 3); two spoof pairs blocked (hr@rinconvalleymech.com via hostbrix.net Internal, dispatch@santaritacrane.com via cloudpeg.net External). rinconvalley-mech.com is already blocked, so it needs no new entry.
   - The work **agrees**
6. Released with no filter change: Cholla Bend Hydronics (2 messages, requested in HD-20969 but not in the register), the hr@ applicants (no gmail.com allow), Tanque Verde Insulation and the other senders held once, the Desert Mechanical Monthly issue for Ingrid Chavez, and the school district schedule.
   - The work **agrees**
7. The two PayDraw messages (noreply@paydraw.app, HD-20972) were held as high confidence phish. They are released and marked 'Submit to Microsoft', with no allow entry.
   - The work **agrees**
8. Not released despite tickets: the Catalina CC-900 updater .exe (blocked file type, HD-20953; sender should use the file drop), the Kessler-Dunn RFP from the lookalike kesslerdunn-bids.com (HD-20963) and the voicemail to Crystal Butler (phish, HD-20931).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
