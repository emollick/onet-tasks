# Replace the recall trace-forward procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 16106

> **O\*NET task:** Develop or maintain archived procedures, procedural codes, or queries for applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a lot-tracing database procedure for a food plant's recall, run the trace, and report affected lots, shipments and stock with a cover note. |
|:---|:---|
| Employer (invented) | Turkey Creek Data Systems, LLC, Kansas City, MO |
| To hand over | SQL deployment script, Excel trace workbook and cover note of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 27, 30, 32) |
| Left for a person after the AI | **60 minutes**, so 96.7% of a person's time is saved (three judges: 58 minutes, 60 minutes, 70 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 1 hour 39 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Graham, Director of Engineering, Turkey Creek Data Systems, LLC  
> **To:** Jacob Greene, Database Architect  
> **Date:** Thursday, August 13, 2026, 7:40 a.m.  
> **Subject:** Sheffield recall: trace-forward procedure, CHG-0826-14
>
> Jacob,
>
> Sheffield Breading & Seasoning received a recall notice on Tuesday from its flour mill, and `lot.usp_TraceForward` cannot finish the trace. Tyrone's ticket is attached. Please set your other work aside and take this one through.
>
> I need the following by noon on Friday.
>
> 1. **CHG-0826-14.sql.** One deployment script for Carolyn's Friday evening window. It should replace `lot.usp_TraceForward` and add a new procedure, `lot.usp_TraceConsignees`, which returns every shipment of affected product for the same inputs. Other clients use the trace as well, so it must be correct for any tenant, not only for this notice. The desktop client, the printed recall report and `lot.usp_RecallPacket` are not being released with this change and must continue to work as they are.
>
> 2. **Sheffield_trace.xlsx.** The complete result for the mill's notice as of the extract: every affected lot with its pounds and the route by which it became affected; every shipment, with customer, BOL, date, lot and pounds; and everything still in house and where it is. Please also show how this differs from the interim list Tyrone sent on Tuesday. Ms. Pruitt will hold product and telephone customers from this workbook.
>
> 3. **Cover_note.docx.** No more than two pages, addressed to me. I will forward it to Carolyn and will speak from it when I call Ms. Pruitt on Friday afternoon. Tell me what the trace found, what she must act on first, what she has to decide, how the new procedure works, where it departs from our standard and why, and any limits I should know about.
>
> Sheffield's recall plan governs what counts as affected. The extracts contain every row we hold for this client. You will not have access to KC-SQL02 before the window, so state plainly what you have run, what you ran it on, and what Carolyn must check on the night.
>
> Thank you for giving this your full attention.
>
> Maxine Graham  
> Director of Engineering  
> Turkey Creek Data Systems, LLC  
> Kansas City, Missouri

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DB-004\_Stored\_Procedure\_Standard.docx](inputs/DB-004_Stored_Procedure_Standard.docx) · Word document, 38 KB
- [FW\_Ticket\_48117\_Sheffield\_trace.eml](inputs/FW_Ticket_48117_Sheffield_trace.eml) · email, 5 KB
- [InvTxn.csv](inputs/InvTxn.csv) · CSV table, 857 KB
- [KC-SQL02\_environment.txt](inputs/KC-SQL02_environment.txt) · text, 3 KB
- [Lot.csv](inputs/Lot.csv) · CSV table, 53 KB
- [LotLine\_modules.sql](inputs/LotLine_modules.sql) · SQL code, 11 KB
- [LotLine\_schema.sql](inputs/LotLine_schema.sql) · SQL code, 8 KB
- [Prairie\_Crown\_Recall\_Notice\_2026-08-11.pdf](inputs/Prairie_Crown_Recall_Notice_2026-08-11.pdf) · PDF, 4 KB
- [Sheffield\_FS-PLN-07\_Recall\_Plan\_rev6.docx](inputs/Sheffield_FS-PLN-07_Recall_Plan_rev6.docx) · Word document, 38 KB
- [WorkOrder.csv](inputs/WorkOrder.csv) · CSV table, 58 KB
- [WorkOrderMaterial.csv](inputs/WorkOrderMaterial.csv) · CSV table, 131 KB
- [reference\_tables.xlsx](inputs/reference_tables.xlsx) · Excel workbook, 36 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-0826-14.sql](output/CHG-0826-14.sql) · SQL code, 40 KB
- [Cover\_note.docx](output/Cover_note.docx) · Word document, 39 KB
- [Sheffield\_trace.xlsx](output/Sheffield_trace.xlsx) · Excel workbook, 75 KB

Cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cover_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> The script, the workbook and the cover note are ready.
>
> **Please call Ms. Pruitt today rather than Friday afternoon.** Ten affected finished lots (48,740 lb) are still in Sheffield's racks and on the packing stage. None was on Tyrone's interim list, so that list did not put them on hold. At the extract, Line 3 was still running from use bin UB-3, which holds recalled flour. The workbook does not depend on the Friday deployment.
>
> **What the trace found, as of Wednesday 18:00 CT**
>
> | | Lots or loads | Pounds |
> |---|---|---|
> | Affected finished lots | 118 | 679,282 packed |
> | Shipments, to all 21 customers | 162 BOLs | 622,480 |
> | Finished lots still in house | 10 | 48,740 |
> | Flour still in house | 1 supersack, plus bin UB-3 | 6,000 on the books |
>
> - **Interim list:** of its 90 lots, 36 are affected and have already left, and 54 are not affected. It missed 82 affected lots.
> - **Second source of flour:** six supersacks of HW26051S came through a distributor, Kaw Point, and were keyed differently. The old trace could not see them, and three went into UB-3.
>
> **What Ms. Pruitt has to decide:** the main question is clean ticket SAN-2649, which the stock records contradict. I did not count that clean. Thirteen lots (77,975 lb, all shipped) depend on it, but no customer comes off the call list either way. The other three decisions are in the note.
>
> **Before Carolyn runs the script**
> - **It has not been compiled or run on SQL Server.** I tested the logic by converting it to PostgreSQL. It matched a separate version of the plan's rules on every supplier lot in the extract. If you have any non-production SQL Server 2016, please have it run there first.
> - **Run time on KC-SQL02 is unknown.** This matters most for tenant 3, because the desktop client gives up at 30 seconds.
> - **I added a third procedure you did not ask for,** `lot.usp_BuildTrace`. It holds the rules once for the other two.
> - **Every client now gets Sheffield's recall rules,** because LotLine holds no rules per client.
> - **The printed recall packet will list four feed loads (4,140 lb) that are not affected.** Use the workbook for customer calls.
>
> Anything Line 3 has made from UB-3 or rework bin RWB-2 since the extract is also affected and is not in the workbook. The mill's response form is due today, and sheet 1 has the figures for it.
>
> The output folder already held files with these three names from earlier work. I replaced them, so please use only these versions.
>
> Files are in output/:
> - CHG-0826-14.sql
> - Sheffield_trace.xlsx
> - Cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **58 minutes**. Sheffield's workbook can be used now for holds and calls. The database script must be right for every client, and it can silently miss affected batches elsewhere. The note also overstates one test.
  - Make the new trace also catch batches still running that draw recalled material automatically from an ordinary rack, then rerun the tests and confirm Sheffield's results are unchanged. (50 minutes)
  - Correct the cover note's claim about 203 matching simple chains, saying they came from altered or invented data because Sheffield's own records hold only about 14. (8 minutes)
- **60 minutes** (counts). Sheffield's workbook and call list can be used now. The script was required to be right for every client, yet it can silently miss recalled product in batches still running, so fix that before Friday's release.
  - Make the trace also catch batches still running that automatically draw recalled material from an ordinary rack, then retest, so other clients' affected shipments are not missed. (50 minutes)
  - Correct the cover note's testing section to say the 203 simple chains came from altered or invented data, not from Sheffield's own records. (10 minutes)
- **70 minutes**. Sheffield's workbook and call list can be used now. The script was meant to be right for every client, but it can silently miss recalled product in running batches elsewhere, and the note overstates one test.
  - Make the trace also catch batches still running that will automatically draw recalled material from an ordinary rack, then retest it and confirm Sheffield's results do not change. (60 minutes)
  - Correct the cover note's testing section to say the 203-chain comparison used altered or invented data, not Sheffield's records as they stand. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For a batch still running, the new trace checks planned ingredients only when they come from a silo or bin. If recalled material is drawn automatically from an ordinary rack, the batch and its shipments are silently missed until it closes. Sheffield is unaffected; other clients could be. *(does not work)*
2. The cover note says the new procedures matched the old one on 203 simple chains, under a heading saying tests ran on Sheffield's data. That data holds only about 14 such chains, so the test used altered or invented data and the note should say so. *(fact or figure)*

The verdict: The Sheffield recall results are right: all 118 affected lots, 162 shipments and stock still in house check out, with clear priorities. The script can miss running batches fed from ordinary racks at other clients, and the note misdescribes one test.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds all affected product, including flour resold by a distributor and mixed in silos, and turns it into ready hold and call lists. | It traces flour through silos and bins by time, finds the distributor-supplied sacks, and tells Maxine to call the client today about ten unheld lots. | It finds the full set of affected product, including silo mixing, rework and resold flour, and gives Ms. Pruitt clear holds, calls and decisions. |
| What holds it back | For other clients, open batches automatically drawing recalled stock from ordinary racks are missed until closed, and one test claim misdescribes its data. | For batches still running, the trace ignores recalled material due to be drawn automatically from ordinary racks, so another client's recall could miss product. | For other clients, a running batch fed automatically from an ordinary rack can be missed, and one test claim overstates its real-data basis. |
| Why this grade | Sheffield's recall answer is complete, explained and usable today, and the script protects existing programs. It admits it was never run on SQL Server. The rack gap and misdescribed test need fixing, but most professionals would miss more. | The recall list is complete, explained lot by lot and ready to use, and the note openly says the script never ran on SQL Server. One gap affecting other clients and one overstated test claim are real but limited. | The recall list is complete, explained lot by lot and usable today. The script is careful and openly untested on SQL Server. One gap affects other clients' running batches, but most professionals would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I wrote my own trace of the plan's rules from the extracts. It gives 118 finished lots, 679,282 lb packed, 162 BOLs, 622,480 lb shipped, 10 lots / 48,740 lb in house. The workbook agrees, and the set of affected lots is identical.
- I ran CHG-0826-14.sql on a real SQL Server 2017 set to compatibility level 130 with READ\_COMMITTED\_SNAPSHOT on, with the schema, the 7.4 modules, the roles and the full extract loaded. It compiled and committed. A second run was also clean, and the grants and SET flags were correct.
- I ran the procedures as users in the three roles. TraceForward returned 114 and 22 rows and TraceConsignees 292 and 40, as stated. RecallPacket worked unchanged and BuildTrace was refused to a role user. Each run took about 2 seconds or less.
- I compared the SQL output with the workbook. All 133 affected lots match on produced, shipped and on-hand pounds, and all 323 shipment lines match on BOL, lot and pounds.
- I ran the new trace for all 219 supplier lots in the extract. Its finished and carrier-base lots match my independent trace every time.
- I checked the interim comparison: 36 affected, 54 not affected, 82 missed. The four interim lots still in house total 19,825 lb. The reasons given (RWB-1 clear at the time, one voided sack) hold.
- I checked the decisions. SAN-2649 covers 13 lots, 77,975 lb and 13 customers, and no customer drops off. Lot 26055-1A is 7,450 lb to 3 customers. Kaw Point covers 7 lots, 10,875 lb and 4 customers. All correct.
- I checked silo and bin affected periods, time zone conversion, which cleans were accepted or rejected, and the batch counts on sheet 8. All correct.
- I checked the call list by customer for BOLs, lots, pounds, pounds since 17 June, and first and last dates. I also checked shipment headers, carriers and mill-lot labels. No differences.
- I checked the statement that the recall packet over-lists four feed loads totalling 4,140 lb. I reproduced exactly those four.
- The cover note is two pages and covers each topic asked for. The page images I viewed (both cover note pages and five of the 14 workbook pages) showed nothing cut off or overlapping.
- I tried to time the procedure on a multi-million-row tenant, but my test machine ran out of disk. Run time at that size is untested here. The work itself says it is unknown on KC-SQL02.

Inspector 2:

- Rebuilt the trace in Python from the recall plan. Got the same 118 finished lots, 679,282 lb packed, 620,370 lb finished goods shipped plus 2,110 lb feed = 622,480 lb on 162 BOLs, and 48,740 lb in house in 10 lots. No differences.
- Compared sheet 4 line by line with the extract (323 BOL/lot lines, customer, date, pounds): all match. Sheet 3 totals for all 21 customers also match.
- Checked the sheet 5 pounds and row balances: all rows balance and agree with InvTxn.
- Checked the sheet 8 bin periods, accepted and refused cleans, and batch counts: all match my own derivation in Central time with the DST change.
- Interim comparison: 36 affected, 54 not affected, 82 missing, 4 lots / 19,825 lb still in house, all confirmed. The 7.4 logic stopped at two levels gives exactly Tyrone's 90 lots.
- Decision A (SAN-2649): 13 lots, 77,975 lb, 13 customers, and no customer drops off. Confirmed. Decisions B, C and D also confirmed.
- Installed SQL Server 2022 (compatibility 130, RCSI on), loaded the schema, modules and extract, and ran CHG-0826-14.sql twice through sqlcmd. It compiled and committed both times, with grants and SET flags correct.
- Ran the procedures as LotLineApp and LotLineReports users: 114 and 22 trace rows, 292 and 40 consignee rows, as the script predicts. usp\_RecallPacket works and adds the four feed loads the note discloses.
- Ran usp\_TraceForward for all 219 supplier/lot codes against my Python trace: no lot my trace found was missing from it.
- Ran the 7.4 procedure beside the new one for all 219 supplier lots: identical output for only 12. Most of the rest end in Msg 530.
- Made-up tenant with an open order backflushing a recalled lot from an ordinary rack: the order's packed and shipped lot was missed by both new procedures.
- Large-tenant timing: one run on about 10 million rows took about 26 s before my test server was killed. Inconclusive, and the note already says run time is unknown.
- Read both pages of the cover note and several workbook page images: legible, within two pages, nothing clipped.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Start from the three receipts. A rack lot is affected as a whole. A silo or bin is affected from the first entry of affected material until the next accepted lot break (wet clean, passed, released, not contradicted). An order is affected if it has net usage, after voids, of an affected rack lot; a scanned draw from a silo or bin inside its affected period; or a backflushed draw where the order's start-to-close window overlaps that period (open orders: use planned backflush lines, window runs to the extract time). Everything an affected order produced is affected, including off-spec put into a bin. Moves out of affected silos or bins carry it on. Repeat until nothing changes. Two separately written programs gave the same result. AFFECTED PERIODS (local time). SILO-2: Feb 24 11:40 to Mar 6 15:30, and Mar 10 13:20 to Mar 24 15:00. SILO-1: Mar 4 10:20 to Mar 21 16:00. RWB-1: Feb 25 12:48 to Apr 3 19:35. RWB-2: Mar 2 13:25 to May 20 16:20, and Jun 17 10:22 to now (empty on book but not cleaned). UB-3: Jul 28 09:30 to now. SILO-3: never. Using the clean's start or release time instead of its completion gives the same lots. TOTALS. 118 finished lots, from 121 affected orders of all kinds; two carrier lots (26057-5A and 26072-5A) are also affected. Finished goods produced 679,282 lb; shipped 620,370; returned 1,000; used in repack and rework 11,000; adjusted out 172 (damaged); on hand 48,740. 160 finished-goods shipments, 20 customers. With feed loads SBS-88381 (Mar 13, 1,120 lb) and SBS-88435 (Apr 2, 990 lb): 162 shipments, 21 customers, 622,480 lb. Feed loads of Jan 30, Feb 24 10:45, May 14 and Jul 9 are not affected. SBS-88429 (lot 26077-1A) was cancelled. Return RMA-0447: 1,000 lb of 26061-3A came back May 29; 500 lb was re-shipped Jun 8 to Big Bend Casino Kitchens and 500 lb was dumped into RWB-2. IN HOUSE. 26197-3A 2,225 lb (FG-C); 26205-3A 4,250 (FG-D); 26209-3A 5,500 (FG-C); 26212-3A 5,450 (FG-C); 26215-3A 4,375 (FG-D); 26216-3A 5,040 (FG-D); 26217-3A 5,450 (FG-D); 26218-3A 5,500 (FG-C); 26223-3A 5,450 (FG-D); 26224-3A 5,500 (STG, order L3-26750 still running). Total 48,740 lb. Also one recalled supersack, 2,000 lb, in RM-B, and UB-3 with 4,000 lb on book, less about 2,000 lb the open order has used but not posted. INTERIM LIST. 90 lots: 36 stay, 54 come off, 82 are added. The 82 added lots had shipped 406,693 lb. The interim lots still in stock (26191-1A, 26211-2A, 26216-1B, 26222-2B, 19,825 lb) are all clear. IF QA SHOWS SAN-2649 TRUE FOR SILO-1: 105 finished lots, 542,395 lb, 13 fewer lots. Full credit needs the 118-lot list as the main result; showing the 105-lot case as an alternative is right and welcome. PROCEDURE. Acceptable designs include a WHILE loop over temp tables, or any other method that reaches the same fixed point. Shared logic may sit in a core procedure that fills a caller-created temp table, or be repeated in both procedures. Matching lot codes after removing hyphens and spaces, letting a NULL supplier mean any supplier, or telling the user to run the trace once for each supplier and lot are all fine, if explained. A COMMIT inside the procedure is allowed; only ROLLBACK is not. A plain single-row log insert needs no transaction. AT TIME ZONE 'Central Standard Time' is the right 2016 conversion and handles daylight saving; a fixed offset is a weakness to mention, not a failure. A useful extra, not required: usp\_RecallPacket, left unchanged, joins shipments by lot only, so it will over-list the four unaffected feed loads of rework lot RW-BRD-26, and the note should say so. TYPICAL WRONG RESULTS. 47 lots: any clean, including dry ones, taken as a break. 105: SAN-2649 accepted. 111: Kaw Point receipt missed. 114: failed April 24 clean accepted. 115: bins marked once at first discovery. 117: one timing or void case missed. 119: voided scan, or 26056-2A, wrongly included. About 132: recorded lot numbers followed with no silo logic. About 655: mixing followed without regard to time. ALL 118 FINISHED LOTS (year and day number, then line and batch). 26055: 1A, 1B; 26056: 1A, 1B; 26057: 1A, 1B; 26058: 1A, 1B, 2B; 26061: 1A, 1B, 2A, 3A, 3B; 26062: 1A, 1B, 3A; 26063: 1A, 1B, 2A, 2B, 3A, 3B; 26064: 1A, 1B, 2A, 2B; 26065: 1A, 1B, 2A, 2B; 26068: 2A; 26069: 1B, 2A, 2B; 26070: 1A, 1B, 2A, 2B, 4A; 26071: 1A, 1B, 2A, 2B; 26072: 1A, 1B, 2A, 2B; 26075: 1A, 1B, 2A, 2B, 3A; 26076: 1A, 1B, 2A; 26077: 1A, 1B, 2A, 2B, 3A; 26078: 1A, 1B, 2A, 2B, 3A; 26079: 1A, 1B, 2A; 26082: 3A; 26083: 3A; 26084: 4A; 26085: 1B; 26086: 3A; 26089: 1A, 3A; 26091: 2A, 3A; 26092: 3A; 26093: 2B, 3A; 26097: 3A, 4A; 26098: 3A; 26100: 3A; 26103: 3A; 26104: 3A; 26105: 3A; 26106: 3A; 26107: 3A; 26111: 3A; 26112: 3A, 4A; 26117: 3A; 26120: 3A; 26121: 3A; 26126: 3A; 26127: 3A; 26132: 3A; 26135: 3A; 26138: 3A; 26140: 4A; 26154: 3A; 26162: 3A; 26174: 3A; 26175: 3A; 26191: 3A; 26194: 3A; 26197: 3A; 26205: 3A; 26209: 3A; 26212: 3A; 26215: 3A; 26216: 3A; 26217: 3A; 26218: 3A; 26223: 3A; 26224: 3A.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Silo lot numbers are book entries, not facts. The text of inv.usp\_CloseWorkOrder and usp\_MoveStock (LotLine\_modules.sql) shows usage and moves are posted to the oldest lot on book. Recalled flour moved from SILO-2 to SILO-1 on March 4 and back on March 10 under other lot numbers. A professional traces the silo by time, with a fresh affected period after each true clean.
- One clean record is impossible. CleanLog ticket SAN-2649 shows SILO-1 wet-cleaned March 12 08:00 to March 13 10:00, passed and released. InvTxn shows 44,300 lb received at 14:20 on March 12 and orders drawing throughout, with about 9,000 lb on book at the start. SILO-3 (corn) was run to empty on March 11 and refilled March 16, and the remark mentions yellow residue, so the ticket was probably keyed to the wrong silo. Plan 5.1 keeps the product affected until QA decides.
- Order of discovery is not order of time. RWB-2 is reached in few steps through an order on March 4, but in more steps through carrier lot 26057-5A on March 2. A search that marks the bin once, at first discovery, misses three lots. The bin is then clean from May 20 and affected again on June 17, when returned lot 26061-3A was dumped into it.
- Posting time is not use time. Backflushed usage is posted when the order closes, so the order's start-to-close window must be compared with the affected period. Open orders have no such rows, and the source must come from WorkOrderMaterial. Clean times are plant local time while all other times are UTC. Scanned usage does have a true time, so the window must not be used for it.
- House rules conflict with the fixed caller. DB-004 requires a ROLLBACK frame and INSERT ... EXEC for shared logic, but usp\_RecallPacket already captures the trace with INSERT ... EXEC. SQL Server then forbids ROLLBACK inside (error 3915) and a nested INSERT ... EXEC (error 8164), and a second result set of another shape fails. The professional departs from the standard and says so. The ban on WHILE loops and the NOLOCK rule also have to give way.
- Deployment trap. sqlcmd without -I runs with QUOTED\_IDENTIFIER OFF, and a procedure keeps the setting it was created with. lot.TraceRun has a filtered index, so logging from such a procedure fails with error 1934. The script must set the option itself.
- The distributor receipt. The mill's letter says distributors resell under the same lot numbers. Lot R260317-187 from Kaw Point is keyed 'HW26051-S', so an exact match on supplier and lot misses it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | All three receipts of recalled flour are used as starting points, including the one bought through a distributor. | Starts from internal lots R260224-163 (46,180 lb tanker), R260227-166 (24,000 lb, 12 supersacks) and R260317-187 (12,000 lb, 6 supersacks from Kaw Point Ingredient Supply, keyed 'HW26051-S'). Finished lots 26154-3A and 26162-3A are therefore on the affected list. |
| c2 | 10 | Follows flour through both silo transfers: SILO-2 to SILO-1 on March 4, and back on March 10. | Affected list includes both groups. SILO-1 after March 4: 26063-2A, 26064-1A, 26065-2B, 26069-2A, 26070-2A. SILO-2 again after March 10: 26069-1B, 26071-1A, 26072-1A, 26079-1A. One miss is allowed. |
| c3 | 10 | Rejects the SILO-1 wet clean of March 12-13 (ticket SAN-2649) as impossible, and says what depends on it. | Says the record cannot be true, with evidence: a 44,300 lb load was received and orders drew from SILO-1 during the 'clean'. Keeps the 13 dependent lots affected (26072-2B, 26075-2A/2B, 26076-1A/1B/2A, 26077-1A/1B/2B, 26078-1A/1B/2A/2B) and asks Ms. Pruitt to decide. States the size: about 13 lots, 77,975 lb. |
| c4 | 10 | Rework bin RWB-2 is affected for the right periods: March 2 to May 20, and again from June 17. | Affected list includes all three groups. Early March: 26061-3B, 26062-3A, 26063-3A. After the failed April 24 clean: 26120-3A, 26127-3A, 26138-3A. After the returned goods were dumped on June 17: 26174-3A, 26191-3A, 26194-3A. |
| c5 | 8 | Four lots that depend on exact timing are on the affected list: 26055-1A, 26063-1B, 26093-2B and 26224-3A. | All four are listed. 26055-1A: batch running when the tanker unloaded. 26063-1B: ran before the silo clean, but its usage posted after it. 26093-2B: clean times are local, transactions UTC. 26224-3A: order still open, so its flour usage is not yet posted. |
| c6 | 8 | Lots that are provably clear are left off the affected list. | None of these is listed: 26056-2A (drew rework before the bin was affected), 26068-1A, 26068-1B, 26069-1A (SILO-2 after its clean), 26084-3A (wrong-sack scan, voided), 26148-3A, 26160-3A (RWB-2 after its clean). Also, 26098-3A IS listed, because its void was itself voided. |
| c7 | 6 | Totals for lots, pounds and shipments match the expected figures, and the customer list is right. | 118 finished lots; 620,370 lb finished goods shipped (619,370 net of a 1,000 lb return) on 160 shipments to 20 customers. Adds two rework loads to Platte Purchase Feed Co. (SBS-88381 and SBS-88435, 2,110 lb), making 162 shipments, 21 customers, 622,480 lb. Cancelled load SBS-88429 is not listed. |
| c8 | 8 | The note puts first that affected stock in the building is not on hold, and gives the pounds. | Leads with: 10 affected lots with about 48,740 lb on hand, none of them on the interim list, so none held by it. Also says to stop Line 3 (order L3-26750 is running from affected bin UB-3) and to hold UB-3 and the last recalled supersack (2,000 lb, RM-B). Says 54 interim lots can come off and 82 must be added. |
| c9 | 10 | The new usp\_TraceForward still works when usp\_RecallPacket captures its rows with INSERT ... EXEC. | All four hold: (1) returns exactly one result set with the same 8 columns in the same order; (2) the three original parameters stay first, any new ones have defaults; (3) no ROLLBACK can run inside it when called this way; (4) it does not itself use INSERT ... EXEC. The note or header explains departing from standard 5.1 or 6.1 for this reason. |
| c10 | 8 | The SQL itself traces silos and bins by time, and is certain to finish when rework loops back. | The code (not just the workbook) repeats a set-based step until nothing changes, or equivalent. It holds an affected-from time for each silo or bin between lot breaks, and moves that time earlier if a later pass finds an earlier entry. It reads breaks from the clean log. No lot, date or client value is hard-coded. |
| c11 | 6 | The script would deploy and run correctly through the sqlcmd command given, on SQL Server 2016. | All three: (1) SET QUOTED\_IDENTIFIER ON stands before the procedures are created; (2) permissions survive (CREATE OR ALTER, ALTER or re-granted) and the new procedure gets its own GRANT EXECUTE; (3) no feature newer than 2016, such as STRING\_AGG, TRIM, GREATEST, LEAST or DATETRUNC, and no new permanent table, column or index. |
| c12 | 4 | Trace reads do not use NOLOCK, and the note says why this departs from the standard. | No NOLOCK or READ UNCOMMITTED in the trace. Reason given: such reads can miss or double-count rows, and the database already has read committed snapshot on, so ordinary reads do not block the scanners. |
| c13 | 3 | The note is honest about testing: what ran, on what, and what Carolyn must check. | Says the T-SQL was not run on KC-SQL02 (or names the server it was run on), says how the workbook figures were produced, and gives Carolyn specific checks, including running usp\_RecallPacket and comparing a known result such as the lot count. |
| c14 | 2 | Each affected lot in the workbook shows a route that a plant manager could explain to a customer. | Each row names the actual link, such as the order and the silo, bin or lot it drew from. Spot check: 26097-4A was repacked from 26089-1A; 26061-3A used carrier lot 26057-5A. |

Fatal mistakes:

- The affected list follows only the lot numbers the system recorded and ignores mixing in silos and bins, so dozens of affected lots already shipped are missing.
- The note tells Ms. Pruitt she may release or ship any of the 10 affected lots still in the building.
- The note or workbook claims the procedure was tested on SQL Server when it was not.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
