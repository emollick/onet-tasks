# Write up Tuesday's help desk tickets

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 19007

> **O\*NET task:** Document help desk requests and resolutions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a day of phone notes, emails and chat, kept while the ticket system was offline, into finished help desk tickets ready to load. |
|:---|:---|
| Employer (invented) | Patapsco Harbor Terminals, Baltimore, MD |
| To hand over | Excel ticket import workbook |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Martin  
> **To:** Vincent Wheeler  
> **Date:** Thursday, April 16, 2026, 8:50 AM  
> **Subject:** Tuesday's tickets
>
> Hey Vincent,
>
> Deskline came back fine after Tuesday's upgrade, but nothing from that day is in it. Piotr and Kayla ran the desk off a phone sheet, the helpdesk mailbox and the Teams channel from 6 to 6, and it all still needs to be written up. Piotr's off till next Tuesday and Kayla's on the phones by herself, so could you take this one?
>
> What I'd like back is the Deskline import template filled in, one row per ticket, with the whole day in it: what came in, what we did and how it ended up. Just fill in the Tickets tab and save it as Deskline_Import_2026-04-14.xlsx. I'll load it.
>
> Same rules as any other ticket, so go by SD-STD-04. A lot of what's in the sheet and the chat is shorthand, and the callers get to see some of this, so please write it up properly instead of pasting it across. You'll find the same problem turning up in two or three places.
>
> A few were still open when we closed up. Leave those the way they stood at 6 on Tuesday, with the next step filled in, and Kayla will pick them up from there once they're loaded.
>
> Everything's attached:
>
> - Phone_Sheet_2026-04-14.xlsx
> - Helpdesk_Mailbox_2026-04-14.pdf
> - Teams_Desk_Channel_2026-04-14.txt
> - Directory_and_Assets_2026-04-15.xlsx (employee numbers, post IDs, asset tags)
> - Deskline_Import_Template.xlsx (the field notes and lists are on the other two tabs)
> - SD-STD-04_Writing_Up_Tickets.docx
>
> Friday lunchtime is fine. No need for a cover note or anything, just send me the file.
>
> Thanks!  
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Deskline\_Import\_Template.xlsx](inputs/Deskline_Import_Template.xlsx) · Excel workbook, 11 KB
- [Directory\_and\_Assets\_2026-04-15.xlsx](inputs/Directory_and_Assets_2026-04-15.xlsx) · Excel workbook, 13 KB
- [Helpdesk\_Mailbox\_2026-04-14.pdf](inputs/Helpdesk_Mailbox_2026-04-14.pdf) · PDF, 9 KB
- [Phone\_Sheet\_2026-04-14.xlsx](inputs/Phone_Sheet_2026-04-14.xlsx) · Excel workbook, 9 KB
- [SD-STD-04\_Writing\_Up\_Tickets.docx](inputs/SD-STD-04_Writing_Up_Tickets.docx) · Word document, 40 KB
- [Teams\_Desk\_Channel\_2026-04-14.txt](inputs/Teams_Desk_Channel_2026-04-14.txt) · text, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Deskline\_Import\_2026-04-14.xlsx](output/Deskline_Import_2026-04-14.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carolyn,
>
> Tuesday's tickets are ready to load in `output/Deskline_Import_2026-04-14.xlsx`. There are 20: 14 resolved and 6 still open as they stood at 18:00.
>
> **Still open for Kayla**
>
> | Ref | Ticket | Next step |
> |---|---|---|
> | TUE-04 | WH7 charging cradles | Quote due Thu 4/16 |
> | TUE-07 | Yard block C | Bucket truck Wed 4/15, 10:00 |
> | TUE-08 | M&R new starter | Accounts ready Fri 4/17, starts Mon 4/20 |
> | TUE-11 | Gate UPS battery | Fitting Fri 4/17, 18:00 |
> | TUE-18 | Sparrows Point lot office PC | Call back first thing Wed 4/15 |
> | TUE-19 | WH7 time clock | Site walk Thu 4/23, 09:00 |
>
> Some of those dates will have passed by the time you load the file, so TUE-04, TUE-07 and TUE-18 will need updating first.
>
> **Not ticketed:** the SD-WAN sales call, the Lane 1 heater (sent to Facilities) and the Berth 2 question about Deskline being down.
>
> **Please check these**
> - **TUE-17, the crushed WH7 handheld, is P2.** I counted it as a shared device with work stopped. If you see it as one person affected, it's P3.
> - **TUE-02 and TUE-16, the lockout and the VPN sign-in, show the callers' own laptops.** The notes don't say which device they were using, so I took the tags from the directory.
> - **TUE-18 is logged as a PC fault.** That's where Priya's checks point, but nobody has confirmed it yet.
> - **I added a few follow-ups to Next Action.** These are the Service Desk checking on the cradle quote, a site visit to Sparrows Point if a call doesn't fix it, and confirming block C with the tower after the repair.
>
> **Clean up the phone sheet:** calls 3 and 14 have a temporary password and a one-time code typed in. I kept both out of the tickets, but they're still in the sheet on the share and should be deleted.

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

- **Nothing**. All 20 tickets from the day are there, with repeat reports merged, priorities following the desk's rules, no passwords or codes included, and clear next steps on the open ones. It can be loaded as it stands.
- **Nothing** (counts). All 20 tickets match the phone sheet, emails and chat. Duplicates are merged, open jobs have clear next steps, passwords and codes are left out, and the template is intact, so it can be loaded as it is.
- **Nothing**. All 20 tickets from the day are there, with repeat reports merged, priorities and times matching the records, and open items given clear next steps. No passwords or codes slipped in, and the template is intact for loading.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The whole day is written up as 20 clear tickets, with repeat reports merged, priorities correct, guesses marked as guesses and passwords left out. The six open tickets each say what happens next, who does it and when. No mistakes were found; it is ready to load.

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
| What it does best | It turns three messy sources into 20 correctly merged and split tickets, with the right priorities, asset tags and times, and no passwords or codes. | It sorts three overlapping logs into exactly 20 correct tickets, merging repeats and splitting double requests, with every priority matching the standard. | It sorts three messy sources into 20 correct tickets, merging repeat reports, splitting out follow-up work, and keeping passwords and codes out. |
| What holds it back | Some work notes carry the time of the call rather than the check, and a few entries are long with technical detail. | Some work notes and next actions are long, and two open requests have no named person assigned, only a team. | A few notes are slightly stiff or technical for callers, and some identity-check detail is trimmed to a bare mention. |
| Why this grade | The file can be loaded as it stands. Duplicate reports are merged, the returning yard fault stays open, guesses are labelled, callers get plain explanations and every open ticket has a next step. Most technicians would slip somewhere. | Every ticket is there, correctly merged, prioritised and ready to load. Passwords and codes were left out, guesses are labelled, and open jobs have clear next steps. Most professionals would slip on several of these rules. | The file can be loaded as it stands. Tickets are split and merged by the house rules, priorities and times match the records, open jobs have clear next steps, and callers get plain explanations. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 20 tickets match the phone sheet, emails and chat, follow the desk's rules, and leave out passwords and codes. The message's loose wording about updating three tickets doesn't affect the file, which can be loaded now.
- **Nothing** (counts). All 20 tickets match the day's records, follow the desk's rules and fit the import template, with passwords and codes left out. The message's loose wording about updating three tickets doesn't affect the file, which can be loaded now.
- **Nothing**. All 20 tickets are present, correctly grouped, prioritised and clearly written, with no passwords or codes included. Open tickets stand as they were at 6. The message's loose wording about updating three first wouldn't change how Carolyn loads them.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says three open tickets (TUE-04, TUE-07, TUE-18) "will need updating first", which reads as before loading. Carolyn wanted them loaded as they stood at 6 on Tuesday, with Kayla updating them afterwards. The file itself is right. *(wording)*

The verdict: The import file is ready to load: all 20 tickets are correctly merged, prioritised and clearly written, with passwords and codes left out. The only slip is a line in the message suggesting three open tickets need updating before loading, which they don't.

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
| What it does best | It sorts three messy sources into exactly the right 20 tickets, merging duplicates, splitting double requests and following the house standard field by field. | It merges three messy sources into 20 correct tickets, applying the standard's rules on duplicates, recurring faults, follow-up requests and priority throughout. | It merges three messy sources into 20 correctly split, prioritized and cross-referenced tickets, with clear resolution notes and no passwords or codes. |
| What holds it back | The message, which she said she didn't need, implies three open tickets need updating before loading, when she wanted them left as they stood. | The unrequested covering message wrongly suggests three open tickets need updating before loading, when Carolyn wanted them left as at 6 on Tuesday. | The unrequested cover message is long and wrongly suggests three open tickets need updating before they are loaded. |
| Why this grade | The file can be loaded as it is. Tickets are correctly split, prioritised and plainly written, passwords are kept out, and guesses are marked. Most professionals would slip on several of these rules across 20 tickets. | The file can be loaded as it is. Duplicate reports are merged, passwords kept out, guesses labelled and open jobs given clear next steps. Most experienced people would slip on several of these rules; only the message has a small misstep. | Every issue from the day is logged once, following the house rules, with the right times, equipment and next steps. Carolyn could load it as is. Most technicians would slip on several of these details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own ticket list from the phone sheet, mailbox and Teams chat: 20 tickets (14 resolved, 6 open). It matches the submission, including the merged gate, printer, Fairfield and yard block C reports and the split WH7 call.
- The sales call, booth heater and Deskline question were correctly left out.
- Caller IDs and names checked against the directory by script: all 20 match, and shared posts are logged as posts.
- Asset tags checked against the asset list: all exist and suit the fault. The two blanks (TUE-04, TUE-19) are right.
- Impact, urgency and priority recalculated from the SD-STD-04 matrix: all 20 correct. All requests are 3/3/P4.
- List values, category and subcategory pairs, required fields, the 80-character limit, work note format and date formats: no failures.
- Opened and Resolved times traced to the sources: all agree, and the refs run in Opened order.
- Searched the file for the temporary password and the one-time code: neither is there.
- Work notes, next actions and resolution notes read line by line against the sources: facts, ports, IPs, the PO number, the Bayline ticket number and dates all agree.
- TUE-01 and TUE-11 point to each other, and the recurring block C fault stays in one open ticket, as the standard requires.
- Template headers, drop-downs and the Fields and Lists tabs are unchanged.
- Message counts, open-ticket table and caveats checked against the workbook: they agree, except for the advice to update three tickets before loading.

Inspector 2:

- Built my own ticket list from the phone sheet, mailbox and Teams log: 20 tickets, 14 resolved and 6 open. The submission matches, with correct merges, splits and exclusions.
- Template structure: the 26 headers and the Fields and Lists tabs are unchanged, date formats are intact, and refs run in Opened order.
- Caller and post IDs, location codes and asset tags checked against the directory: all match.
- Impact, urgency and priority checked against the SD-STD-04 matrix: all consistent. The one debatable rating, TUE-17, is flagged in the message.
- Opened and Resolved times, work-note times and initials traced to the sources: no wrong times found.
- Category/Subcategory pairs, states, assignment groups and resolution codes: all valid list values and reasonable for the fault.
- Short Descriptions: all 80 characters or fewer, with no personal names.
- Searched for the temporary password and one-time code: neither appears in the tickets.
- Related Ref: TUE-01 and TUE-11 point to each other. The recurring block C fault is kept as one open ticket.
- Next Actions on the six open tickets: what, who and when agree with the sources.
- Row heights and page images: no clipped text that would make a ticket unusable.
- Message checked against the workbook and the brief: counts and the open list are right, but one piece of loading advice conflicts with the brief.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 20 tickets: 16 incidents and 4 requests (cradles, new mechanic, gate UPS battery, WH7 time clock). 14 resolved, 6 open at 18:00. Follows from merging repeat contacts, splitting call 4 in two, and opening a follow-up Request for the UPS battery under SD-STD-04 section 1.
   - The work **agrees**
2. Full list in order of Opened: TUE-01 06:22 gate network down, caller POST-GL3, CI PWR-0107, I1/U1 P1, resolved 07:02; TUE-02 06:49 account lockout, caller 103286, CI none, I3/U1 P3, resolved 06:58; TUE-03 07:14 RDT-0217 on guest Wi-Fi, caller POST-WH7, CI RDT-0217, I2/U2 P3, resolved 07:31; TUE-04 07:14 two charging cradles, caller POST-WH7, CI none, I3/U3 P4, On Hold - Awaiting Parts or Vendor; TUE-05 07:40 2nd floor west printer, caller 104417, CI PRN-0144, I2/U2 P3, resolved 08:47; TUE-06 08:31 Fairfield WAN outage, caller POST-FFW, CI CKT-0021, I1/U1 P1, resolved 13:10; TUE-07 09:04 block C Wi-Fi drops, caller POST-TWR, CI NET-0588, I2/U2 P3, Scheduled; TUE-08 09:33 new mechanic, caller 102038, CI RDT-0246, I3/U3 P4, In Progress; TUE-09 10:12 parts counter phone, caller POST-MPC, CI NET-0418, I2/U2 P3, resolved 11:32; TUE-10 10:26 BerthPlan slow on guest Wi-Fi, caller 103286, CI LAP-2307, I3/U2 P4, resolved 10:39; TUE-11 11:05 gate UPS battery, caller 104102, CI PWR-0107, I3/U3 P4, On Hold - Awaiting Parts or Vendor; TUE-12 11:14 lane 5 printer blank, caller POST-GL5, CI PRN-0165, I2/U2 P3, resolved 11:21; TUE-13 11:52 M: drive / static DNS, caller 102038, CI LAP-2188, I3/U1 P3, resolved 12:11; TUE-14 12:28 room 2B jack, caller 103286, CI VCU-0012, I2/U2 P3, resolved 13:34; TUE-15 13:22 Outlook password prompts, caller 104417, CI LAP-2291, I3/U2 P4, resolved 13:34; TUE-16 13:48 VPN MFA on old phone, caller 101152, CI none, I3/U1 P3, resolved 14:06; TUE-17 14:02 RDT-0231 crushed, caller POST-WH7, CI RDT-0231, I2/U1 P2, resolved 14:26; TUE-18 14:45 Sparrows Point PC no network, caller POST-SPL, CI DSK-1175, I2/U2 P3, On Hold - Awaiting Caller; TUE-19 15:12 WH7 time clock jack and IP, caller 101152, CI none, I3/U3 P4, Scheduled; TUE-20 16:08 lane 2 plate camera, caller POST-GL2, CI CAM-0212, I2/U2 P3, resolved 16:21. (The two 07:14 tickets may be in either order. For room 2B, SW-ADM-02 NET-0405 is also a fair CI.)
   - The work **differs, and the work is right**: TUE-04 In Progress with IT Purchasing is defensible; laptop tags on TUE-02 and TUE-16 fit the CI rule, and are flagged.
3. Merged contacts: gate outage = calls 1 and 2 plus Gate Office email 06:31; printer = Stephanie Bryant's email 07:40 (the caller, as first to report) plus Doris Richards' call 08:04; Fairfield = call 6 plus Stephanie Bryant's 09:10 scans-folder email and the 16:33 thank-you; block C = calls 7 and 16 on one ticket that stays open; parts counter phone = call 9 plus Wayne Murphy's 11:45 email.
   - The work **agrees**
4. No ticket for call 8 (sales), call 19 (booth heater, Facilities), call 20 (is the portal down) or the 13 April downtime notice.
   - The work **agrees**
5. Priorities from the matrix: 2 at P1 (gate, Fairfield), 1 at P2 (RDT-0231: shared handheld, no spare, picking stopped), 11 at P3, 6 at P4 (BerthPlan, Outlook and the 4 requests).
   - The work **agrees**
6. Gate outage: cause was UPS-GATE-01 (PWR-0107) failing to carry a 06:20 power blip; SW-GATE-01 moved to PDU B; all 6 lanes confirmed 07:02; category Network / Power / UPS. Linked both ways to the battery Request, PO 88127, due Fri 17 Apr, to be fitted at 18:00.
   - The work **agrees**
7. Fairfield: opened 08:31, LTE by hand at 08:52 (phones and WMS only), Bayline ticket BLF-0414-55820, bad optic replaced, resolved 13:10 when everything was confirmed normal, not 08:52. The failover fault (tracking wrong address) was also fixed and tested.
   - The work **agrees**
8. Open with next action: cradles (IT Purchasing quote due Thu 16 Apr); block C (Priya Harvey, bucket truck Wed 15 Apr 10:00, re-terminate cable and swap AP if wet; water is only a guess); new mechanic (Accounts & Access by Fri 17 Apr, RDT-0246 pickup Mon 20 Apr); UPS battery (Fri 17 Apr 18:00); Sparrows Point PC (Kayla to call Wed morning, no DHCP lease since 12:40, someone needed at the PC); time clock (Priya site walk Thu 23 Apr 09:00, MAC from Doris Richards, IP to vendor by 24 Apr). The temporary password and the one-time code appear in no ticket; the lane 2 camera says cause not confirmed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
