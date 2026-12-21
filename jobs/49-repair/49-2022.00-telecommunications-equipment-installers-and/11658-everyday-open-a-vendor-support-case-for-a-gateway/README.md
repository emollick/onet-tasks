# Open a vendor support case for a gateway

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11658

> **O\*NET task:** Request support from technical service centers when on-site procedures fail to solve installation or maintenance problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in the manufacturer's support request and cut the log extract for a phone gateway slot that keeps restarting after every on-site repair step failed. |
|:---|:---|
| Employer (invented) | Calloway Gulf Refining & Chemical, Ship Channel Complex, Houston, TX |
| To hand over | Completed support request form (Word) and event log extract (text file) |
| Time a person needs from scratch | **4 hours** (three estimates: 3.5, 4, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maria Walsh <maria.walsh@callowaygulf.com>  
> **To:** Selam Cole <selam.cole@callowaygulf.com>  
> **Date:** Friday, March 13, 2026, 10:24 AM  
> **Subject:** FW: B47 gateway, I'm out of steps
>
> Hey Selam,
>
> Larry's hit the end of the book on the B47 gateway, so let's get Talbridge on it. Can you write up the TAC case for me? I'm submitting it on the portal under my name at 3 this afternoon, so I need it ready to send.
>
> Two files back to me:
>
> - their service request form, all filled in (.docx)
> - the event log extract they want with it (.txt)
>
> Put Larry down as the main contact and Hector for nights, with the on-call number for the weekend. Their case guide is in the folder, so go by that for the severity and the extract. Larry's work order has everything he and Hector tried.
>
> I'll upload the full log, the show tech and Larry's dump zip myself. Just list them on the form.
>
> I'd really like whoever picks this up to start on the real problem and not send us back out to reseat a card. And if it turns out they need to ship us hardware, I want that request already in there.
>
> Thanks!  
> Maria
>
> ---------- Forwarded message ----------  
> **From:** Larry Mensah <larry.mensah@callowaygulf.com>  
> **To:** Maria Walsh <maria.walsh@callowaygulf.com>  
> **Date:** Friday, March 13, 2026, 9:52 AM  
> **Subject:** B47 gateway, I'm out of steps
>
> Slot 4 dropped again at 0629. That's after the new card, the card swap with slot 5, pulling the station cable and Hector's cold start. I've been all the way through 7-4 and I've got nothing left to try that doesn't need Talbridge.
>
> Log and show tech are from this morning, after the last drop. Dumps are zipped. The critical phones are still fine on slots 3 and 5, but the other 14 are going to keep dropping till this gets fixed.
>
> Larry

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B47\_analog\_station\_list.xlsx](inputs/B47_analog_station_list.xlsx) · Excel workbook, 9 KB
- [TAC-SR-07\_service\_request\_form.docx](inputs/TAC-SR-07_service_request_form.docx) · Word document, 38 KB
- [TMG-B47\_events\_20260313.log](inputs/TMG-B47_events_20260313.log) · log, 271 KB
- [TMG-B47\_show\_tech\_20260313.txt](inputs/TMG-B47_show_tech_20260313.txt) · text, 5 KB
- [Talbridge\_TAC\_case\_guide\_TAC-G-002F.pdf](inputs/Talbridge_TAC_case_guide_TAC-G-002F.pdf) · PDF, 6 KB
- [Talbridge\_support\_contract\_TS-448210.xlsx](inputs/Talbridge_support_contract_TS-448210.xlsx) · Excel workbook, 9 KB
- [WO-26-03187\_work\_order.pdf](inputs/WO-26-03187_work_order.pdf) · PDF, 6 KB
- [helpdesk\_tickets\_phone\_B47.csv](inputs/helpdesk_tickets_phone_B47.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TAC-SR-07\_WO-26-03187.docx](output/TAC-SR-07_WO-26-03187.docx) · Word document, 46 KB
- [WO-26-03187\_extract.txt](output/WO-26-03187_extract.txt) · text, 5 KB

TAC-SR-07\_WO-26-03187.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TAC-SR-07_WO-26-03187.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TAC-SR-07_WO-26-03187.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maria,
>
> The TAC case is ready for 3:00. Both files are attached: the service request form and the log extract. The form is filled in except Talbridge's own "For TAC use" box.
>
> **What it tells Talbridge**
> - **Severity 2.** Slot 4 keeps dropping, and the workaround covers only 8 of its 22 phones. It isn't Severity 1 because the critical phones are all off slot 4 and working.
> - **The problem is slot 4, not the card.** The log shows 17 drops since March 3 across three different cards. Each one starts with CRC errors on slot 4's backplane link, 60 to 93 seconds before the card goes down. No other slot shows those errors. That isn't in Larry's notes, so I put it up front.
> - **Hardware is already requested.** Section 9 asks them to review the dumps and authorize a chassis, a supervisor card (SP-2), or both. It gives the Warehouse 2 ship-to address. It also says not to send us back through 7-4 and that we don't want another AM-24.
> - **Firmware 41.24 is listed as not ruled out.** The other three gateways upgraded that night were clean when Larry checked on March 9, but that doesn't clear it here.
>
> **Before you submit**
> 1. **Ask Larry if slot 4 has dropped since 9:20.** If it has, the form needs another row, and the extract, log, show tech and dump zip all need redoing.
> 2. **Check the dump zip.** I didn't have it. The form says it holds all 8 dumps, for drops 10 through 17.
> 3. **Check cage B for another AM-24.** The form says we have no unused one, because Larry's notes show the spare now in slot 5.
>
> **After you submit**
> - **Tonight's calls:** Talbridge has until 5:00 to make first contact, but you and Larry are off at 4:00. Hector works Sunday through Thursday nights, so I listed the on-call phone from 4:00 today until 10:00 Sunday night. Whoever has it should know this is coming.
> - **Remote access:** It's off now. Steven needs an hour's notice and leaves at 5:00, so ask him by 4:00 if you want it open today. After that, it goes through on-call.
> - **If they ship parts:** The swap takes the whole gateway down, including the fire panel dialers. It can only happen between midnight and 4:00 AM, with Michael Green's OK and notice to Sandra Vandenberg.
>
> Files are in output/:
> - TAC-SR-07_WO-26-03187.docx
> - WO-26-03187_extract.txt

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

- **Nothing**. Every field is filled in. The outage list and log extract match the gateway's own records, the severity follows the vendor's guide, and the case points at the real fault with the hardware request already included.
- **Nothing** (counts). The form is fully filled in, and its outage times, serial numbers, contacts and severity match the records. The log extract follows the vendor's rules exactly. It points the engineer at the real fault and already requests the hardware.
- **Nothing**. Every field is filled, the 17 failures and the log extract match the gateway's own records, the urgency level follows the vendor's guide, and the hardware request is already included. Maria can submit it as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form is complete and ready to send. Its 17 outages, times, card serials and error counts match the log, and it points the vendor at slot 4 and asks for hardware up front. The log extract is complete and unedited; no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It ties all 17 drops to slot 4 backplane errors, rules out the card with evidence, and asks for the right hardware conditionally. | It finds the slot 4 backplane errors that precede all 17 drops and uses them to steer the vendor away from repeating card swaps. | It finds the slot 4 backplane errors that precede every drop and uses them to steer the vendor past another card swap. |
| What holds it back | Some answers run long and repeat each other, so the support engineer has a lot to read on a six-page form. | Some fields are dense, so the engineer must read through a lot of text to reach the suspected cause and the hardware request. | The form is dense in places, with checks split into repetitive rows and long result text an engineer must wade through. |
| Why this grade | The form is complete and ready to submit. Occurrence times, card serials and the log extract match the source files, the severity is right, and it steers the vendor to the real fault with a parts request included. | Every drop, time, serial number and dump file I checked matches the log. The extract follows the vendor's rules exactly, the severity is right, and the hardware request is specific. Maria could submit it unchanged. | Every field is filled, all 17 failures match the log, and the extract follows the vendor's rule exactly. It spots a warning sign the technicians' notes never mention and requests the right hardware conditionally. Maria could submit it unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every form field is filled, the 17 failures match the log, the extract follows the vendor's rules, severity is right, and the hardware request and evidence pointing to slot 4 are already included. Maria can submit it.
- **Nothing** (counts). The form is fully filled in, matches the log and work order, picks the right severity, points to the slot rather than the card, and requests hardware. The log extract follows the supplier's rules. It can be submitted today.
- **Nothing**. Every field is filled in, all 17 failures match the log, and the extract is complete. The severity fits the vendor's guide. The hardware request and ship-to address are included, so Maria can submit it as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form and log extract are ready to send. All 17 failures match the gateway's log, the evidence points to the slot rather than the card, and replacement hardware is already requested. Checking against the source files turned up no mistakes.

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
| What it does best | It finds the backplane errors on slot 4 before all 17 drops, which the technician's notes missed, and puts that evidence up front. | It finds the link errors on slot 4 that precede all 17 drops, which points the vendor at the chassis or supervisor card instead of the module. | It finds the slot 4 backplane errors before every drop, which the work order missed, and builds the case and hardware request around them. |
| What holds it back | The form is dense in places, with long cells and repeated "trouble came back" notes that a support engineer must wade through. | The form is dense in places, with long problem and work-history sections that a vendor engineer must read through. | The form is dense in places, and a few work-log results repeat "trouble came back" for simple checks. |
| Why this grade | The form is complete and ready to send. Drop times, serial numbers and the log extract match the source files. It points the vendor at the real fault and already requests the hardware, with delivery details. | Every outage, time and serial number I checked matches the logs, and the extract follows the vendor's rules exactly. It surfaces key evidence the technician's notes missed, requests hardware properly, and warns Maria what to check before sending. | All 17 failures, time conversions and the log extract match the source records. Severity is right, parts are requested properly, and the cover note flags tonight's contact gap. Most technicians would miss some of this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 3,072 log events: 17 MODMGR-2-HBLOST events. UTC time, local time (CST/CDT change on 03/08), module serial, down\_for value and dump file match all 17 rows of section 6.
- Operator resets (reseat, card change, firmware reload, card swap, cold start) are correctly left out of the occurrences.
- CRC claims: 47 BPLINK-4-CRCERR events, all slot 4, all within 93 seconds before a drop. The 1386 in show tech equals the log total before Nos. 16 and 17. Correct.
- Statistics: gaps 4.8 to 32.4 h, average 15.0 h. Outage 3:28 to 4:22, average 3:52. Drops per card 5/6/6. All correct.
- Rebuilt the extract from the log (10 min before HBLOST to 5 min after INSVC) for Nos. 15 to 17: 19, 21 and 16 lines, identical to the submitted file. Headings and file name follow the guide.
- Severity 2 checked against guide section 3: 22 stations on slot 4, 8 moved, 14 still dropping. Both extension lists match the station list.
- Contract line, site ID, service level, end date, ship-to, access rules and all contact names, hours, phones and emails match the contract workbook.
- Equipment fields (serials, HW/FW, backplane rev, firmware banks, schema) match show tech.
- Work done on site traced row by row to the work order and log: dates, results, names and recurrences are correct. Untried steps and their reasons match the guide.
- First known occurrence (02/27 ticket HD-261959) and the changes of 02/21 and 02/25 match the help desk file and work order.
- Hardware request for chassis and SP-2, with ship-to address, is in section 9 as the guide requires. All attachments are listed, including the three Maria uploads herself.
- Viewed all 6 page images: no cut-off or overlapping text. Every customer field is filled and only the TAC-use box is blank. Form template is otherwise unchanged.
- Message claims (2-hour response to 5:00, staff hours, remote access notice, swap window, zip not seen) agree with the files.

Inspector 2:

- Parsed the full event log: 17 HBLOST events, all on slot 4. UTC times, card serials, down\_for values and dump names match section 6 row for row.
- Local times: CST through 03/07 and CDT from 03/08 are converted correctly and agree with the work order times.
- Operator resets (reseat, card change, firmware reload, card swap, cold start) are correctly left out of the occurrences, and No. 15 with the cable unplugged is correctly kept in.
- CRC claims: 47 BPLINK-4-CRCERR events, all on slot 4, each 28 to 93 seconds before a drop, with counts climbing. The 1386 in show tech equals the sum logged ahead of Nos. 16 and 17.
- Statistics: gaps of 4.8 to 32.4 h averaging 15.0 h, outages of 3:28 to 4:22 averaging 3:52, and drops per card of 5, 6 and 6 all recompute correctly.
- Extract: rebuilt the window from 10 minutes before HBLOST to 5 minutes after INSVC for Nos. 15 to 17. All 19, 21 and 16 lines match the log exactly, with none missing or extra. The file name and block headings follow the guide.
- Dump files: the 8 names in show tech map to Nos. 10 to 17, and Nos. 1 to 9 are correctly marked overwritten.
- Severity 2 and the 2-hour Premium contact time match guide section 3. The 14 remaining and 8 moved extensions match the station list.
- Contract line, site ID, chassis serial, end date, ship-to address, access rules, contacts, phone numbers and hours match the contract workbook.
- Section 7 was compared with the work order: every Procedure 7-4 step, time, serial and result agrees, and the untried items and reasons are given.
- First known occurrence (02/27 ticket HD-261959) and the 30-day changes match the help desk file and the work order.
- All six page images were viewed: no cut-off or overlapping text, and no blank fields outside the TAC-use box.
- The message's claims and its pre-submission and after-hours advice are consistent with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 17 unplanned restarts of slot 4, all MODMGR-2-HBLOST with reason HB\_TIMEOUT(0x21), from 2026-03-03 11:12:47 UTC (05:12:47 CST) to 2026-03-13 11:29:04 UTC (06:29:04 CDT). Operator actions are left out: reseat 3/4, card change 3/5, firmware reload 3/9, slot swap 3/10, cold start 3/12. Local time is UTC-6 through occurrence 8 (3/7) and UTC-5 from occurrence 9 (3/8 21:03 CDT), because daylight time began 3/8.
   - The work **agrees**
2. Out-of-service time (down\_for) runs from 03:28 to 04:22 per restart, 65 min 41 s in total, about 1 to 3 restarts a day. Dumps for occurrences 10 to 17 are on flash and in B47\_dumps\_0313.zip; dumps for 1 to 9 are overwritten.
   - The work **agrees**
3. Module in slot 4 by occurrence: 21TB30417 for 1-5, shop spare 23TB11183 for 6-11, 21TB30422 (from slot 5) for 12-17. 23TB11183 has run in slot 5 since 3/10 with no restart. The fault stays with slot 4. Occurrence 15 came with the station cable unplugged and 16-17 came after the cold start, so the modules, station wiring, trailer lines and a stuck state are ruled out. Chassis/backplane, SP-2 and firmware 41.24 are still open.
   - The work **agrees**
4. Each of the 17 restarts follows BPLINK-4-CRCERR bursts on slot 4 (2 or 3 lines in the 95 seconds before). No other slot logs any. show tech has 1386 CRC errors on slot 4 since boot and 0 on every other slot. Rails, power, ground, LAN and the H.248 link are clean.
   - The work **agrees**
5. Severity 2 (Major) under guide section 3: a module goes out repeatedly, 22 working stations were affected, and the workaround moved only the 8 critical ones to slots 3 and 5, leaving 14 on slot 4. Premium level gives first engineer contact in 2 hours, 24x7.
   - The work **agrees**
6. Equipment and entitlement: TMG-B47 (gateway 047), TMG-450, chassis serial TG45-21C30822, HW rev C, backplane rev 2, firmware 41.24 active and 41.16 standby, Concourse CS 8.1.3, contract TS-448210-06, site CGRC-HOU-01, Premium to 06/30/2026, reference WO-26-03187.
   - The work **agrees**
7. First known occurrence: first logged 3/3 05:12 CST; a probable earlier one is the 2/27 Gate 9 ticket HD-261959 (about 05:45), which is before the log starts on 3/2. Changes in the 30 days before: firmware 41.16 to 41.24 and call servers 8.1.2 to 8.1.3 on 2/21, and 4 trailer lines added to slot 4 on 2/25. TMG-ADM, B12 and B30 took the same upgrade with no HBLOST.
   - The work **agrees**
8. The extract is WO-26-03187\_extract.txt with occurrences 15, 16 and 17, unedited: log sequence 120814-120832 (19 lines), 121037-121057 (21 lines) and 121223-121238 (16 lines). The requests should include dump review, a chassis (and SP-2 if indicated) authorization shipped to Warehouse 2 receiving, and a ruling on firmware, with no rollback unless TAC directs it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
