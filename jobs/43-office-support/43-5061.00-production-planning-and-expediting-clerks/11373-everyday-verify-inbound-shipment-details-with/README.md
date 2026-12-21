# Verify inbound shipment details with suppliers

[All jobs](../../../README.md) › [Office support](../../README.md) › [Production, Planning, and Expediting Clerks](../README.md) › everyday assignment for O\*NET task 11373

> **O\*NET task:** Contact suppliers to verify shipment details.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check supplier acknowledgments and ship notices against open purchase orders, write the emails that settle every open shipment question, and update the inbound log. |
|:---|:---|
| Employer (invented) | Kings Canyon Shade Structures, Inc., Fresno, CA |
| To hand over | Word file of supplier emails and updated Excel inbound log |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4, 4.5, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Kings Canyon Shade Structures, Inc. | Internal request**
>
> | | |
> |---|---|
> | Ticket | PUR-1187 |
> | Opened | Tue 3/10/2026, 7:55 AM |
> | From | Rosemary Hansen, Purchasing & Materials |
> | Assigned to | Noah Cunningham, Production & Expediting |
> | Due | Today, 1:00 PM |
> | Subject | Supplier shipment check, dock dates through Fri 4/3 |
>
> Noah,
>
> Please do this week's supplier check on every open PO line due on our dock through Friday, April 3. Later lines can wait for a later round.
>
> Go through what the suppliers have sent since last Tuesday against our POs and the job schedule, then write to the suppliers to pin down whatever is wrong, missing or still unconfirmed. One email per supplier, covering all of their POs. If a supplier's paperwork already settles everything, just log it. Don't write to them.
>
> Send me two things:
>
> 1. **Supplier emails, one Word file (.docx).** Ready to send, each with the To address and subject line, from you at purchasing@kingscanyonshade.com. Put them in the order they should go out, most urgent first. I'll read them at 1:00 and they go out right after. Say when we need the answer. If something can't wait for an email, put "CALL FIRST" and the phone number above it.
>
> 2. **Inbound log, updated (.xlsx).** Same file, same columns and status codes (see the Key tab). Bring every line through 4/3 up to date as of today, and add the ones that aren't on it yet. Log the emails as sent today. John works from this for the dock, so the expected dates and the notes need to make sense to him.
>
> Files attached:
>
> - Open_PO_report_2026-03-10.xlsx
> - Supplier_paperwork_rcvd_thru_2026-03-10.pdf (acknowledgments, ship notices and one email)
> - Inbound_log_2026.xlsx
> - Job_schedule_2026-03-09.xlsx
> - Supplier_contacts.xlsx
> - Receiving_and_routing_sheet.docx
>
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Inbound\_log\_2026.xlsx](inputs/Inbound_log_2026.xlsx) · Excel workbook, 12 KB
- [Job\_schedule\_2026-03-09.xlsx](inputs/Job_schedule_2026-03-09.xlsx) · Excel workbook, 6 KB
- [Open\_PO\_report\_2026-03-10.xlsx](inputs/Open_PO_report_2026-03-10.xlsx) · Excel workbook, 10 KB
- [Receiving\_and\_routing\_sheet.docx](inputs/Receiving_and_routing_sheet.docx) · Word document, 37 KB
- [Supplier\_contacts.xlsx](inputs/Supplier_contacts.xlsx) · Excel workbook, 7 KB
- [Supplier\_paperwork\_rcvd\_thru\_2026-03-10.pdf](inputs/Supplier_paperwork_rcvd_thru_2026-03-10.pdf) · PDF, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Inbound\_log\_2026.xlsx](output/Inbound_log_2026.xlsx) · Excel workbook, 14 KB
- [Supplier\_emails\_2026-03-10.docx](output/Supplier_emails_2026-03-10.docx) · Word document, 41 KB

Supplier\_emails\_2026-03-10.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Supplier_emails_2026-03-10.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Supplier_emails_2026-03-10.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> I've finished the supplier emails and updated the inbound log. There are eight emails in send order. Inland Crest gets none: their paperwork matches the PO, and those bolts are due in today.
>
> **Four to call first**
> 1. **Brazos (thread, job 2609):** The carton went to the old Nielsen address, and UPS delivers there tomorrow. Sewing starts Monday 3/16. Their order desk closes at 3:00 our time.
> 2. **Tradewind (navy, job 2609):** They shipped 2 of 3 rolls and gave no date for the third. We need it by Monday 3/16, and regular freight can't make that. Their office closes at 2:00 our time, so I need to call right at 1:00.
> 3. **Sonoran (brackets, job 2611):** The skid is due tomorrow marked collect, but the PO is prepaid. John won't sign for it as it stands.
> 4. **Tule (anchor bolts, jobs 2611 and 2614):** They haven't answered the PO or our 3/5 email. The 2611 pour on 3/27 can't move.
>
> **The other four emails**
> - **Kaweah:**
>   - They plan to cut the 2611 base plates from Rev A on Thursday, and the PO is Rev B.
>   - They offer the 2614 base plates on 3/26, but fab starts 3/25. I asked for 3/24.
>   - They're out of 1" plate until 3/24, so I also asked whether they have it for 2611.
> - **Tejon:** They entered 40 ft tube instead of 24 ft, and no mill test reports.
> - **Carquinez:** They entered T304 wire rope instead of T316.
> - **Truckee:** The RAL 7016 powder is 40 lb short.
>
> **What may come to you**
> - **Costs:** There could be fast freight from Tradewind, a second thread set from Brazos, a Tejon cut charge, extra cost for Kaweah's 1" plate, or a ninth carton from Truckee. Each email tells the supplier to wait for our OK.
> - **Navy dye lot:** If Tradewind has no more of lot N26-0417, I suggest we hold Monday's cutting until you decide. The first two rolls are from that lot.
> - **Rev B print:** I didn't have the 2611-BP1 drawing. Please attach it to the Kaweah email if you have it.
>
> **About the log**
> - Expected dates are the suppliers' own, even where I've asked for better; the notes say so.
> - The date is blank where there's no date for our dock: the Brazos thread, the third navy roll, Forest Green and both Tule lines.
> - I split the navy into lines 2a and 2b, and added POs 26-0209, 26-0211 and 26-0212.
> - Every line we're writing about shows 3/10 as last contact. If an email doesn't go out today, that date needs changing.
>
> Noah
>
> Files are in output/:
> - Supplier_emails_2026-03-10.docx
> - Inbound_log_2026.xlsx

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

- **Nothing**. The emails catch every mismatch in the suppliers' paperwork, ask for the right fixes by workable deadlines, and go out in a sensible order. The log agrees with them and gives the dock clear instructions.
- **Nothing** (counts). Every supplier mismatch is caught, the dates check out, and the emails ask for the right fixes in a sensible order. The log covers every line due through April 3, with clear notes for the dock.
- **Nothing**. Every mismatch between the suppliers' paperwork and our orders is caught. The emails ask for the right fixes by workable deadlines, and the log's dates and notes agree with the source files. Both can be used as they are.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The eight emails catch every mismatch between the suppliers' paperwork and the orders, with correct dates, contacts and deadlines, most urgent first. The log covers every line due through April 3 with the right statuses and clear dock notes. No mistakes were found.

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
| What it does best | It catches every paperwork mismatch, including the less obvious 1-inch plate shortage, and turns each into a dated, answerable request to the supplier. | It catches every mismatch in the supplier paperwork and turns each into a clear request with a deadline worked back from the job schedule. | It catches every mismatch between supplier paperwork and the orders, and turns each into a short, dated request the supplier can act on. |
| What holds it back | Some log notes are long for a dock worker to scan, and the log prints very small. | Some log notes are dense for a dock worker, and four call-first flags slightly dilute which call matters most. | Four suppliers are marked to call first, which slightly dilutes the urgency, and some log notes are long for a dock worker. |
| Why this grade | All eight emails can go out as written, in sensible order, with correct dates and cost approvals held for Rosemary. The log matches them and tells the dock what to refuse. Most experienced clerks would miss something here. | Every supplier problem was found, including subtle ones such as wrong steel grade, outdated drawing and unmatched fabric lots. Dates are right, emails can go out as written, and the log tells the dock what to do. | All the planted problems are found, including wrong address, wrong steel grade, old drawing and short weight. Dates work out correctly, cost approvals are protected, and both files can be used at once. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every mismatch in the suppliers' paperwork was caught. The emails ask for the right fixes by workable deadlines, and the urgent ones are marked to call first. The log's dates, statuses and dock notes agree with the records.
- **Nothing** (counts). Every mismatch between the suppliers' paperwork and the orders is caught. Dates, phone numbers and addresses check out. The emails can be sent as written, and the log gives the dock clear dates and instructions.
- **Nothing**. Every mismatch in the suppliers' paperwork was caught, the dates and quantities check out against the orders and job schedule, the emails are ready to send, and the log gives the dock clear instructions.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The eight emails catch every mismatch between the suppliers' paperwork and the orders, ask for the right fixes by workable deadlines, and go out in a sensible order. The inbound log is complete, with correct dates and clear dock notes. No real mistakes found.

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
| What it does best | It catches every supplier discrepancy, including the hidden 1-inch plate shortage, and turns each into a clear, dated request tied to the job schedule. | It catches every mismatch between supplier paperwork, orders and job schedule, then asks each supplier for a specific fix by a workable deadline. | It catches every supplier discrepancy, ties each to the job's real deadline, and asks for a specific fix by a specific time. |
| What holds it back | Tradewind's office closes an hour before Brazos's, yet it sits second in the send order, so the tightest call window is not first. | Some log notes are long for a dock worker, and the Rev B drawing Kaweah may need is flagged as missing, not attached. | Some emails and log notes are dense, and the Rev B drawing Kaweah needs is left for Rosemary to find and attach. |
| Why this grade | All eight emails can go out as written, with correct dates, quantities and deadlines. The log follows the company's rules and tells the dock what to refuse or check. Most experienced clerks would miss something here. | All eight emails can go out as written, in sensible order, with correct dates and facts. The log is complete and tells the dock what to do. It also catches subtle risks, such as a plate shortage affecting a second order. | All the planted-in-the-paperwork problems were found, dates are worked out correctly, and emails can go out as written. The log tells the dock what to refuse or check. Most clerks would miss one or two of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 28 log rows through 4/3 from the PO report. Every one is present, with item, quantity, UOM, job and PO dock date matching. Later POs (26-0216, 26-0217, 26-0218) are correctly left out.
- Recomputed expected dock dates from supplier ship dates plus transit working days, or from stated delivery dates. All match, including Desert Sand on 3/23, navy on 3/12, Sonoran on 3/11 and Carquinez on 3/17 and 3/31.
- Compared every supplier document with its PO. All discrepancies are caught: Nielsen address, navy backorder, late Desert Sand, collect freight and no PRO, 40 ft tube and no MTRs, Rev A, 1 inch plate shortage, T304 rope, 40 lb powder shortage, late 2614 base plates, and no acknowledgment for 26-0204 and 26-0208.
- Checked that Inland Crest needs no email. Its per-100 quantities equal the PO quantities and its ship-to and terms agree, so this is correct.
- Checked the latest ship-by and need-by dates in the emails (3/12, 3/19, 3/23, 3/30, 3/16, 3/18, 3/24) against transit days and the rule that material is on the floor the working day before. All are right.
- Checked To addresses, phone numbers, contact names, PO, order and tracking numbers, and time zone conversions against the inputs. All are right.
- Checked status codes, split rows, last contact dates and blank dates against the Key tab. They are consistent, and the earlier RCVD rows are unchanged.
- Looked at the rendered email pages and the main block of the log. No cut-off notes, overlaps or unreadable parts.
- Checked the statements in message.md against the files. They agree.

Inspector 2:

- Scope: compared all open PO lines due through Fri 4/3 with the log. All are present, including added POs 26-0209, 26-0211 and 26-0212. Lines due 4/8 and later (26-0216, 26-0217, 26-0218) are correctly left out.
- Log against PO report, by code: item, description, quantity, UOM, job and dock date match on every open line. The only difference is the intended navy split, 100 + 50 = 150 LY.
- Received rows (PO 26-0107 to 26-0174) are unchanged from the input file. Columns, widths, filter, print titles and Key tab are kept.
- Expected dock dates recalculated as ship date plus transit working days: Tradewind 3/12 and 3/23, Sonoran 3/11, Inland Crest 3/10, Carquinez 3/17 and 3/31, Truckee 3/19, Tejon 3/16 and 3/23, Kaweah 3/17, 3/23 and 3/26. All are right.
- Latest-ship dates in the emails recalculated: Desert Sand 3/12, Forest Green 3/19, Tule 3/23 and 3/30, Carquinez 3/16. All are right.
- Job need dates checked against the job schedule, including the rule that material is in by the end of the prior working day and the navy exception for 3/17. All are right.
- Supplier paperwork compared with the POs. Every discrepancy is caught: old Nielsen address, collect freight with no PRO, navy backorder, late Desert Sand, 40 ft tube, missing MTRs, Rev A against Rev B, T304 against T316, 400 lb against 440 lb, late 2614 base plates, no acknowledgment from Tule or on Forest Green.
- Inland Crest per-100 quantities convert to 200, 200 and 400 EA and match the PO, so sending no email is correct.
- Email addresses, phone numbers, contact names, order numbers, tracking number and dye lot checked against the inputs. All match.
- Time zones for 3/10/2026 (daylight time): 5 pm Central is 3 pm in Fresno and 5 pm Eastern is 2 pm. Both are right.
- Status codes and last-contact dates checked against the Key tab. They are consistent, and Inland Crest correctly stays at 3/3.
- Approval limits: the emails hold premium freight, cut charges and extra cost for our OK, as the routing sheet requires.
- Page images of the Word file and a fresh render of the log: the pages I viewed show no cut-off or overlapping text.
- Claims in message.md checked against the files. They hold.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 27 open lines due by 4/3 are covered: eight correctly addressed, ready-to-send emails in urgency order, and a log whose dates, statuses and dock notes match the POs, schedule and paperwork.
- **Muse Ember (Meta): nothing**. Work is ready to send and use as handed in: eight supplier emails in urgent order with call-first notices, and the log updated through 4/3 with correct dates, statuses and dock notes. No correction is needed before use.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 13 POs / 27 lines are due through 4/3. Eight suppliers get an email (Brazos, Tradewind, Sonoran, Kaweah, Tejon, Carquinez, Truckee, Tule); Inland Crest gets none, because PO 26-0201 matches in full (2 C, 2 C, 4 C = 200/200/400), shipped 3/6 by UPS 1Z6V41E80352617348, 4 cartons / 174 lb, due 3/10: IN TRANSIT. POs 26-0216, 0217 and 0218 (dock 4/8-4/10) are out of scope.
   - The work **agrees**
2. Brazos 26-0199, CALL FIRST 254-555-0109: thread and bobbins shipped 3/5 (UPS 1Z88A2R60344170925) to the old address, 1835 W. Nielsen, with delivery scheduled 3/11. Shipper must redirect the parcel to 4418 E. Jensen today and correct its ship-to record; needed on the floor by 3/13 for 2609 sewing on 3/16. Log IN TRANSIT-Q.
   - The work **agrees**
3. Tradewind 26-0188: Navy shipped 100 of 150 LY on 3/4 (PRO PWF 30733561, 2 rolls / 214 lb, lot N26-0417, due 3/12); 50 LY backordered with no date, needed on dock by 3/16, and 6-day LTL shipped 3/11 would arrive 3/19, so ask for date, dye lot match and expedite option with cost. Log as two rows: 100 IN TRANSIT, 50 QUERY. Desert Sand: 3/13 is a ship date, so it docks 3/23, after PO dock 3/18 and on the day sewing starts; must ship by 3/12 to dock 3/20. 26-0204 (400 LY Forest Green, dock 3/27): still NO ACK; must ship by 3/19.
   - The work **agrees**
4. Tejon 26-0193 line 1: acknowledged 6 pc @ 40 ft instead of 10 pc @ 24 ft. Both total 240 ft, but 40 ft stock yields only 6 columns and exceeds the 24 ft handling limit; QUERY, correct before 3/13 loading, get any cut charge for Rosemary. MTRs shown as 'not requested' must be supplied on both lines. Line 2 otherwise agrees. 26-0211 agrees fully, delivery 3/23, CONFIRMED and added to the log.
   - The work **agrees**
5. Kaweah 26-0195: base plate 2611-BP1 acknowledged at Rev A, PO is Rev B; nesting is 3/12, so an answer is needed by 3/11 (CALL FIRST 559-555-0171 is reasonable). Gussets and caps confirmed 3/17. 26-0212: base plates offered 3/26 but 2614 fabrication starts 3/25, so they are needed by 3/24; ask for earlier or a partial. Tell Floyd to send the 48 gussets Monday 3/23, not hold them.
   - The work **agrees**
6. Carquinez 26-0197 line 1: wire rope acknowledged as T304, PO requires T316 (pool deck); do not ship T304; get a T316 ship date that meets dock 3/18 and no later than 3/24 for kitting 3/25. Lines 2-3 match, ship 3/13, dock 3/17. 26-0209 matches, ships 3/27, dock 3/31: CONFIRMED.
   - The work **agrees**
7. Sonoran 26-0190: complete, shipped 3/6 Saguaro, 1 skid / 412 lb, due 3/11, but marked freight COLLECT against PO prepaid and no PRO number. Needs fixing today, since receiving will not sign for collect freight (CALL FIRST 602-555-0155 is reasonable). IN TRANSIT-Q. Truckee 26-0206 line 1: 8 ctn at 50 lb = 400 lb against 440 lb ordered, 40 lb short; primer 220 lb matches. Ships 3/17, dock 3/19; settle before 3/17.
   - The work **agrees**
8. Tule 26-0208: no reply to the PO of 3/2 or the 3/5 follow-up, so NO ACK and call (916-555-0184). 40 anchors for 2611 are due 3/24 (ship by 3/23) and at the latest 3/26 for the fixed 3/27 pour; 48 anchors for 2614 are due 3/31 (ship by 3/30).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
