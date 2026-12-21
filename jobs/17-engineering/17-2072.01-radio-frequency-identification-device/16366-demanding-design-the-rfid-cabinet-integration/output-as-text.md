# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cabinet\_tie-in\_design.docx

[Open the file](output/Cabinet_tie-in_design.docx) · Word document, 187 KB

For Rosemary Boudreaux and Susan Vega. July 23, 2026. The pages after this one are for the builder.

**Do not switch on Vaultrak's connector. Buy Flowbridge's Team plan and have their partner build the connection: \$11,200 once and \$540 a month.** Cabinets will move stock between locations in StockHarbor within seconds. Billing stays with the signed CaseBook sheet, because that is what the contracts require.

|                                                                        | **One time** | **Monthly** |
|------------------------------------------------------------------------|--------------|-------------|
| **Flowbridge: partner build (fixed, up to eight flows) and Team plan** | \$11,200     | \$540       |
| **Your limit**                                                         | \$15,000     | \$600       |
| **Left over**                                                          | \$3,800      | \$60        |

First twelve months: \$17,680. Not priced: plastic caddies for RC-2, where the steel ones block reads. They would come out of the \$3,800.

##### Why not the free connector

VaultLink charges the customer the moment a box leaves any cabinet, and one setting covers all three sites. Rock Creek and St. Columba's owe us only for what is used or deemed used. Fort Totten already paid on shipment. Run on the July 14 to 16 log, it would have raised 93 charges and later reversed 26, where 44 were due. It would also have got 11 of 13 closed usage sheets rejected, against 3 now, because their stock was already gone.

It also does not fit our StockHarbor allowance. Olivia's 1,560 calls a day averages in weekends. On June's traffic, her extra 1,270 breaks the 3,000 limit on 19 of 22 weekdays. On Tuesdays that happens about 3 pm, and every system stops posting until 8 pm. Report-only mode makes the same calls.

##### What happens on Monday, August 17

- **Every site:** cabinets report to Flowbridge. Reps are warned of a mismatched box before they close a case.

- **Rock Creek and St. Columba's:** Bobby stops keying put-aways. They post when he shuts the door, and so do boxes he pulls or anyone moves between sites. Case billing does not change.

- **St. Columba's:** Deborah Abebe gets one deemed-used list at 8:00 each business day, from Tuesday the 18th. Invoices follow a business day later, dated the day the box was removed.

- **Fort Totten:** no stock or billing postings. A proposed order goes out each Friday, from the 21st.

**The date has no slack.** The partner can start July 27 and needs three weeks, which ends Friday, August 14. We test against the July log and decide that afternoon. If it is not ready, we carry on as today and neither hospital loses anything but the new list.

##### What you do not get

- **StockHarbor dropping the second a box leaves.** An unused box is still ours, and 24 of the 84 removals at the two hospitals were put back. Stock drops when the case closes or the deemed-used sheet is approved. A live list shows what is out in between.

- **One setup everywhere.** One system, but three sets of rules, because the three contracts differ.

- **Usage sheets that fill themselves in.** CaseBook cannot accept lines until release 9.2, planned for September 14. The eighth flow is held for it.

##### What I need you to decide

1.  **Sign Flowbridge and this design by Friday, July 24.** Each day later moves August 17. The contract should name August 14, and include the eighth flow in the \$11,200.

2.  **Accept that stock drops when a box is used, not when it leaves.**

3.  **Tell Olivia no,** including report-only.

4.  **Tell both hospitals what the 17th means:** stock records update from the cabinets, invoices still follow the contract, and St. Columba's starts getting its daily list.

5.  **Susan:** confirm that case numbers and surgery dates, with no patient details, may pass through Flowbridge. Team has no HIPAA agreement. The plan that does is \$1,150 a month.

#### 1. What was considered

| **Option**                                                   | **Cost**            | **Verdict**                                                                                                                                                                                                                                    |
|--------------------------------------------------------------|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Flowbridge Team**                                          | \$11,200 + \$540/mo | **Use.** It has the data store and timed steps the rules need: dropping repeats, the 24-hour clock, the daily list.                                                                                                                            |
| **Flowbridge Starter**                                       | \$190/mo            | No. No data store and no timed steps.                                                                                                                                                                                                          |
| **Flowbridge Business**                                      | \$1,150/mo          | No. Over the monthly limit. Needed only if patient data had to pass through.                                                                                                                                                                   |
| **VaultLink**                                                | \$0                 | No. See page 1. Its spec shows no accounting date, so evening removals would be dated the next day.                                                                                                                                            |
| **Custom service**                                           | \$41,000 + \$350/mo | No. Over the limit and four months away.                                                                                                                                                                                                       |
| **StockHarbor file import**                                  | \$0                 | No. Transfers only, three times a day, and a file sent twice moves the stock twice.                                                                                                                                                            |
| **CaseBook connector change**                                | \$9,500             | Not needed. It would take the one-time cost to \$20,700 and lands in September or October.                                                                                                                                                     |
| **StockHarbor Scale plan**                                   | \$1,400/mo          | No. Over the limit, and it fixes only the call limit.                                                                                                                                                                                          |
| **Move stock to a "checked out" location when a box leaves** | \$0                 | Not now. CaseBook would have to issue from that location, so a box the cabinet did not see leave would get its whole sheet rejected. In any hour about 6% of the boxes in RC-2 and 4% in SC-1 cannot be read. Look again when reads are clean. |

#### 2. How each system connects

(picture)

| **Flow**               | **Starts when**                    | **Links** | **Does**                                                                                                                                                        |
|------------------------|------------------------------------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **F1 Door sessions**   | Webhook, session.closed only       | L1, L4    | Drops repeats, applies rules 1 to 7, posts transfers.                                                                                                           |
| **F2 Hourly catch-up** | 40 minutes past each hour          | L2, L6    | Collects lost sessions, misses and finds. Pulls changed cases. Retries held postings.                                                                           |
| **F3 Sheet check**     | Webhooks case.updated, case.closed | L6, L5    | Compares each sheet with what left the cabinets. Emails the rep what does not match and what is still out. Checks 15 minutes after close that the sheet posted. |
| **F4 Deemed used**     | 08:00 business days                | L8        | SCH list to Deborah Abebe and Karen.                                                                                                                            |
| **F5 Replenishment**   | 08:00 Fridays                      | L9        | FT-1 order proposal.                                                                                                                                            |
| **F6 Daily check**     | 06:00 daily                        | L3, L5    | Cabinets against store against StockHarbor. Emails what is out, missing or stuck.                                                                               |
| **F7 Tag loader**      | File dropped in the intake folder  | L10       | Loads tag codes to the store and CabinetConnect.                                                                                                                |
| **F8 CaseBook 9.2**    | After September 14                 | L13       | Suggested lines and draft site sheets.                                                                                                                          |

Every field on every link is in the workbook, sheet "Field mapping". L7 (CaseBook issues) and L12 (nightly ledger) already run and are not touched. L11 is a one-time setting. Nothing new connects to LedgerPoint.

#### 3. Which system is in charge of what

| **Question**                                        | **Decided by**                          | **Who may change it**                                                                                           |
|-----------------------------------------------------|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **Is the box in a cabinet?**                        | CabinetConnect                          | Cabinets only                                                                                                   |
| **What is this tag? (item, lot or serial, expiry)** | Flowbridge tag registry                 | F7, from Bobby's sheet or Halvorsen's ship notice. CabinetConnect holds a copy.                                 |
| **How many do we own, and where?**                  | StockHarbor                             | Transfers: Flowbridge. Issues and returns: CaseBook connector **only**. Shipments, receipts, counts: our staff. |
| **Was it used, on which case, which lot?**          | CaseBook, once signed                   | Nurse and rep. Site sheets: Karen.                                                                              |
| **Do we charge for it?**                            | CaseBook disposition, sent as bill_flag | Nobody sets it in StockHarbor or LedgerPoint.                                                                   |
| **Invoices and ledger**                             | LedgerPoint, from StockHarbor at 23:00  | Corrections go in CaseBook or StockHarbor and flow through the next night.                                      |
| **Fort Totten's stock and cases**                   | The Center                              | We only plan replenishment (FTSC 6.1).                                                                          |

#### 4. What happens when something goes in or comes out

RC-1 and RC-2 are one StockHarbor location, RCMC. SC-1 is SCH. FT-1 is not a StockHarbor location, because Fort Totten owns what is in it. Contract clauses are in brackets.

##### At a glance, by site

|                                              | **Rock Creek (RC-1, RC-2)**                                            | **St. Columba's (SC-1)**                                                       | **Fort Totten (FT-1)**                                |
|----------------------------------------------|------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------|
| **New box goes in**                          | Transfer WH-MAIN to RCMC                                               | Transfer WH-MAIN to SCH                                                        | Nothing. Already shipped and invoiced                 |
| **Nurse or rep takes it**                    | Nothing posts. It is on the "out" list                                 | Nothing posts. A 24-hour clock starts for hospital badges                      | Nothing posts. It is noted for Friday                 |
| **It is put back**                           | Nothing posts                                                          | Nothing posts. Credit if already charged                                       | Comes off the Friday list                             |
| **It is used on a case**                     | CaseBook issues it when the case closes, and we bill                   | Same                                                                           | Their own records                                     |
| **It never comes back and no case lists it** | Still ours. Report within two business days. Settle at the joint count | Deemed used. Listed, then charged the next business day, dated the day removed | On the Friday order proposal                          |
| **Bobby pulls it**                           | Transfer RCMC to WH-RET                                                | Transfer SCH to WH-RET                                                         | Alert. It is theirs, so a return must be agreed first |

##### The rules

| **Rule**                  | **When**                                                                           | **What the system does**                                                                                                                               | **Stock posting**                          | **Bill**                                                        |
|---------------------------|------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|-----------------------------------------------------------------|
| **1 Put away**            | A box StockHarbor has at WH-MAIN or WH-RET is read into RC-1, RC-2 or SC-1         | Location becomes the site                                                                                                                              | Transfer PUT-                              | No                                                              |
| **2 Put back**            | A box returns to the same site, either cabinet                                     | Closes the exit                                                                                                                                        | None                                       | No                                                              |
| **3 Moved**               | A box from one hospital is read in at the other                                    | Location becomes the new site                                                                                                                          | Transfer MOV-                              | No                                                              |
| **4 Fort Totten in**      | Any box read into FT-1                                                             | Marks it as theirs                                                                                                                                     | None                                       | No: billed on shipment (2.1)                                    |
| **5 Pulled**              | Bobby's badge takes a box from RC-1, RC-2 or SC-1                                  | Location becomes WH-RET. Out of FT-1: alert, no posting                                                                                                | Transfer RET-                              | No                                                              |
| **6 Taken**               | A hospital or rep badge takes a box                                                | Starts the clock and waits for a sheet                                                                                                                 | None                                       | Not yet                                                         |
| **7 Fort Totten out**     | Any box leaves FT-1 and is not back by Friday 08:00                                | Goes on the order proposal (6.2)                                                                                                                       | None. Reorder signal only                  | No                                                              |
| **8 Sheet closed**        | Case is CLOSED                                                                     | CaseBook posts as it does today                                                                                                                        | Issue by CaseBook                          | Implanted or wasted: yes. Product fault: no (RCMC 4.4, SCH 3.9) |
| **9 Sheet unsigned**      | AWAITING_SIGNATURE lists the box                                                   | Waits. Never deemed used (SCH 3.4)                                                                                                                     | None                                       | Not yet                                                         |
| **10 Sheet does not fit** | The lot is not at that location, is still in the cabinet, or no exit matches       | Warns the rep, naming the line and the likely box or trunk location                                                                                    | None until fixed                           | After the fix (RCMC 5.3)                                        |
| **11 Deemed used**        | SCH, hospital badge, out 24 hours, not back, on no sheet                           | Lists it at 08:00. Karen keys a site sheet dated the day removed and approves it the next business day (3.3, 3.7)                                      | Issue by CaseBook, SS-nnnnn                | Yes                                                             |
| **12 Back late**          | A box charged as deemed used is back unopened within five business days of removal | Karen confirms it is unopened, then reopens the site sheet (3.5). If it was not yet approved, she does not approve it. Back later than that: no credit | Return by CaseBook                         | Credit in full                                                  |
| **13 Out at Rock Creek**  | Out with no sheet                                                                  | On Hector's list each morning. If not found, report to Perioperative Supply within two business days                                                   | None until the joint count is signed (4.6) | No (4.3)                                                        |
| **14 False out**          | The hourly check finds an "out" box with no door opened since                      | Cancels the exit. Reverses a RET- if one was posted                                                                                                    | None, or REV-                              | No                                                              |
| **15 Unseen**             | Four hourly checks in a row miss a box that has no exit                            | Someone looks in the cabinet. Then treat as rule 13. Do not deem used: no hospital badge took it                                                       | None                                       | No                                                              |

**Reps.** A box Hector or Karen takes is never deemed used (SCH 3.6). With no sheet after 24 hours, the 06:00 email asks the rep. If it went into a trunk, Bobby keys the transfer. **A late case.** If a case listing a deemed-used box turns up after the charge, Karen reopens the site sheet first, then the case closes. The other order is rejected, because the stock is already gone.

**Why four checks in rule 15.** In the July log 382 of 383 missed reads cleared within three hours. The other is the box that is missing. If one hourly check reports both a miss and a find for a box, the find wins.

##### How F1 handles one session

1.  Answer Vaultrak with 2xx, then look up event_id. Already stored: stop.

2.  Order by occurred_at_utc, never arrival. Ignore a session older than the box's last change.

3.  Look up each tag, the badge type and the site. Pick the rule.

4.  Group boxes by from and to location, then by item and lot or serial. Send one transfer for each pair of locations, referenced by prefix and session, such as PUT-SC1-ba005e24 and RET-SC1-ba005e24.

5.  Always send trx_date as the Eastern date of the event. StockHarbor's own default is UTC, which is tomorrow after 8 pm.

6.  On 201, save the transaction number and move the box in the store.

##### St. Columba's clock, worked through

Graft A44172610470300 left SC-1 at 21:37 on Tuesday, July 14. That is already July 15 in UTC, but the date removed is July 14. It reached 24 hours at 21:37 Wednesday. It goes on the Thursday 08:00 list. Karen keys the site sheet that day with usage date July 14, checks again after noon on Friday that it is not back, and approves. StockHarbor invoices at 23:00 Friday. Weekend and holiday removals go on the next business day's list.

#### 5. How tags are numbered

**One box, one tag, one number, never reused.** Our labels carry a GS1 GIAI-96 code built from our own company prefix and the number printed on the label. CabinetConnect decodes it and Bobby can check it by eye.

| **Part**  | **Header** | **Filter** | **Partition** | **Company prefix** | **Asset number** |
|-----------|------------|------------|---------------|--------------------|------------------|
| **Bits**  | 8          | 3          | 3             | 34                 | 48               |
| **Value** | 0x34       | 0          | 2             | 0860009417         | 500201           |

In hex that is 34083342B3C9 followed by the label number as 12 hex digits: ETG-0500201 is 34083342B3C900000007A1E9. Write 96 bits (6 words) to the EPC bank. The code drops the label's leading zero, so a handheld shows 0860009417.500201. Item, lot, serial and expiry are not in the code. They are in the registry. Numbers 500201 to 505200 belong to box labels, so loaner trays must never use them.

| **Maker**                             | **What to do**                      | **Why**                                                                                                                                                                                 |
|---------------------------------------|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Halvorsen**                         | Use their tag. No label of ours.    | Every box has its own code. Lot and expiry come from their ship notice file or the barcode. Ask them to start sending the file.                                                         |
| **Delphine**                          | Add our label and ignore their tag. | Their code carries the lot, so every box of a lot has the same code and the cabinet counts them as one. Their tag cannot be removed or changed.                                         |
| **Brightwater**                       | Our label.                          | No tag today. Do not use their GTINs with our serials: they start tagging in early 2027 from serial 1 and the codes would clash. When factory tags arrive, use those and stop labeling. |
| **Ostermann**                         | Our label.                          | No tag and no GTIN.                                                                                                                                                                     |
| **Corvane (grafts)**                  | Our label, clear of theirs.         | No tag. The donation number is the serial in every system. The registry also keeps the division number, which tells apart two grafts from one donation.                                 |
| **Vaultrak pilot labels (45434B...)** | Leave on until used. Apply no more. | Not a registered numbering scheme. They work only because each was loaded by hand.                                                                                                      |

**Delphine, in this order.** (1) About 31 Delphine boxes are in the cabinets now: 12 at Rock Creek, 11 at St. Columba's and 8 at Fort Totten, which owns its boxes and must agree. Label them from ETG-0500271 up and load the codes. (2) Then Jin sets the L11 mask. Set it first and those boxes vanish from every cabinet. Until both are done, Delphine movements cannot be trusted.

#### 6. What happens when something fails

| **Failure**                          | **What the system does**                                                                                                                                                                                                                                            | **Who acts**                                         |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| **Same event arrives twice**         | Dropped on event_id. 14 of 3,961 deliveries in the July log were repeats.                                                                                                                                                                                           | Nobody                                               |
| **Event late, out of order or lost** | Ordered by event time. Vaultrak gives up after 36 minutes, and F2 collects it within the hour.                                                                                                                                                                      | Nobody                                               |
| **Cabinet silent for 90 minutes**    | Alert. Its boxes stay off the deemed-used list until it has reported a full inventory.                                                                                                                                                                              | Jin calls Vaultrak                                   |
| **Unknown tag in a cabinet**         | It raises no events. F6 finds it at 06:00.                                                                                                                                                                                                                          | Bobby supplies the item and lot                      |
| **StockHarbor 422 on a transfer**    | Nothing posted. Resend each line alone as -L1, -L2. The bad line is held, retried hourly and emailed.                                                                                                                                                               | Bobby, usually a receipt not keyed                   |
| **StockHarbor 5xx or no answer**     | Outcome unknown. Resend with the **same** reference after 5, 15 and 60 minutes. 201 or 409 both mean it is posted.                                                                                                                                                  | Jin, after the third try                             |
| **StockHarbor 429**                  | Wait one minute and retry. Still 429: the day's calls are gone, so hold everything until 00:00 UTC (8 pm in summer).                                                                                                                                                | Jin                                                  |
| **StockHarbor 400**                  | Do not retry. Fault in the mapping.                                                                                                                                                                                                                                 | Jin                                                  |
| **CaseBook sheet rejected**          | F3 sees stock did not fall and emails the rep the line at fault.                                                                                                                                                                                                    | Rep fixes stock_source or lot, then presses Resubmit |
| **Wrong lot found after billing**    | The rep reopens and re-closes. CaseBook posts a return and an -R2 issue.                                                                                                                                                                                            | Rep and nurse                                        |
| **Label damaged or unreadable**      | New label and number. The old number is retired in the registry.                                                                                                                                                                                                    | Bobby                                                |
| **Flowbridge down, or out of tasks** | CaseBook still bills. Vaultrak keeps the events and F2 catches up. Over one business day: pause F1, Bobby keys transfers, and Jin marks those sessions done **before** restart. StockHarbor does not compare references from different systems, so both would post. | Jin and Bobby                                        |

#### 7. Limits, records and upkeep

| **Limit**                    | **Allowed**                   | **Expected**                                        | **Watch**                                                                                  |
|------------------------------|-------------------------------|-----------------------------------------------------|--------------------------------------------------------------------------------------------|
| **Flowbridge tasks a month** | 40,000, then everything stops | About 8,500: F2 4,500, F3 2,300, F1 1,200, rest 500 | Alert at 20,000. Never register heartbeats: they alone are 35,700.                         |
| **StockHarbor calls a day**  | 3,000, all systems together   | About 40 added to June's peak of 2,415              | Alert if Flowbridge passes 150. Jin's Monday evening report causes the Tuesday peak (UTC). |
| **Flowbridge records**       | 100,000                       | Under 30,000 in the first year                      | Clear sessions after 13 months. Never clear boxes.                                         |

**Store tables.** box (key: tag code), session (event_id), usage (case and line), post (external_ref), stock (location, item, lot), badge, cabinet. Fields are in the workbook. box also holds its state (WAREHOUSE, IN, OUT, UNSEEN, LISTED, USED, PULLED, RETIRED), out_at, out_badge, unseen_since and the sheet that used it. StockHarbor's user-defined fields cannot hold the registry: there is one record to a lot, not to a box, and they cannot be searched.

**Patient data.** CaseBook's default view sends patient details. Register both webhooks with view=supply and put it on every pull. Store only the fields mapped. If a patient block arrives, reject the message and alert Jin.

**Grafts (Gloria's question).** StockHarbor holds the movement history under the donation number, for as long as we subscribe. CaseBook ties the graft to the case but deletes it after seven years. CabinetConnect keeps 13 months. Federal tissue rules set ten years from use (21 CFR 1271.270; Gloria to confirm how it applies to us). So each quarter Jin exports graft documents from StockHarbor and closed sheets from CaseBook to company records, kept at least ten years. A deemed-used graft has no case, so Gloria must record where it went. At Fort Totten our record ends with the shipment.

**Upkeep.** Jin reads the 06:00 email, updates the badge table when a site issues a badge, and checks tasks weekly.

#### 8. Build, test and switch over

| **When**              | **What**                                                                                                                                            | **Who**              |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| **Fri Jul 24**        | Sign. Request StockHarbor client ID flowbridge, CaseBook supply-view webhooks and the Vaultrak webhook.                                             | Rosemary, Jin        |
| **Jul 27 to Aug 7**   | Build F7, F1, F2, F3, F4 in that order, then F6 and F5. Label Delphine boxes, then set the mask.                                                    | Partner, Bobby, Jin  |
| **By Wed Aug 12**     | Replay the July log with posting turned off, writing documents to a file. It must match "Box by box".                                               | Partner, Jin         |
| **Fri Aug 14**        | One live box in, moved, pulled and put back. Then go or no-go at 3:00. Bobby keys every open transfer by 5:00.                                      | Jin, Bobby, Rosemary |
| **Sun Aug 16**        | Load the store from cabinet inventory and StockHarbor on-hand. Clear every difference. Load boxes already out at SCH with their true removal times. | Jin                  |
| **Mon Aug 17, 06:00** | Turn on. Bobby stops keying RCMC and SCH transfers from this minute.                                                                                | Jin, Bobby           |

**Replay.** The log's session.closed rows have no tag lists, so build them from the tag.out and tag.in rows with the same session. Expect 66 sessions, 93 exits and 41 entries after repeats. Expect 5 transfers with 15 lines, 4 false outs, 3 boxes on the July 16 deemed-used list and none on July 15, 4 boxes on Hector's list, 6 on the Fort Totten proposal, and sheet warnings on CB-26-07144, 07151 and 07154. CB-26-07145 and 07156 also warn, because Delphine boxes share codes. CB-26-07153 does not: its put-away posts first.

**To confirm.** (1) Case number and lot print on LedgerPoint invoice lines, as RCMC 5.2 requires. (2) Flowbridge's minimum term. (3) CaseBook lets Karen hold a site sheet unapproved overnight. (4) Each hospital's current badge list. (5) Who at Fort Totten receives the Friday proposal.

## Cabinet\_tie-in\_workbook.xlsx

[Open the file](output/Cabinet_tie-in_workbook.xlsx) · Excel workbook, 48 KB

**Sheet: Act now**

| Act now: from the July 14 to 16 cabinet log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Position as of 8:00 am Thursday, July 16, 2026. The data stops there, so check first whether someone has already done it. Times are Eastern. Prices are StockHarbor list, not contract. |   |   |   |   |   |   |   |
| Three closed cases worth \$17,631 at list are stuck and unbilled (A1 to A3). Three boxes at St. Columba's worth \$8,930 are deemed used and on no sheet (A5). |   |   |   |   |   |   |   |
| No. | Who | What to do | Why | When | List price, total | Type | Done / note |
| A1 | Karen | CB-26-07153 (SCH): press Resubmit in the CaseBook error queue. Nothing else to fix. | All 4 lines were rejected on Jul 15 because BW26C01420 was not in StockHarbor at SCH until Bobby keyed REPL-0715B at 18:09. It is there now. | Now | 8216 | Billing stuck |   |
| A2 | Hector | CB-26-07144 (RCMC): enter TRUNK-HC as stock\_source on line 3 (HV-CN45-058, lot H251835), then Resubmit. | That box came from your trunk. One blank field is holding all 4 lines. | Now | 4160 | Billing stuck |   |
| A3 | Hector | CB-26-07154 (RCMC): enter TRUNK-HC as stock\_source on line 1 (BW-PS65-45, serial BW25F01427), then Resubmit. | Same cause. Holding all 3 lines. | Now | 5255 | Billing stuck |   |
| A4 | Hector, with the RCMC nurse | CB-26-07151 (RCMC), line 2: confirm the plate used was HV-DRP-05 lot K257766, not T269577. Reopen, correct the line, sign, close again. | Lot T269577 is still in RC-1. K257766 left for this case and never came back. The wrong lot has been invoiced. Re-closing credits the whole sheet and reissues all 3 lines as -R2 (RCMC 5.3). | Now | 1065 | Wrong lot billed |   |
| A5 | Karen | Check whether these are back in SC-1. If not, send Deborah Abebe the deemed-used list, then key one site sheet for each, using the date removed:<br>OM-FS-01 lot 257-E78, Jul 14<br>CB-TRI-14 graft A44172610470300, Jul 14<br>BW-TLC-2213 serial BW25K01334, Jul 15 | Out more than 24 hours on a hospital badge, on no case (SCH 3.3). Full credit if back unopened by Jul 21 (first two) or Jul 22 (the cage). | List today, approve the next business day at the earliest (3.7) | 8930 | Not billed |   |
| A6 | Gloria, with Karen | Find out what happened to graft A44172610470300 (CB-TRI-14). Left SC-1 at 21:37 on Jul 14, badge S-2240. | No case record names it, so we cannot say who received it. Deeming it used bills it but does not trace it. | Now |   | Graft untraced |   |
| A7 | Karen | Check these three at SCH. They were under 24 hours at 08:00 on Jul 16, and each reached 24 hours later that day unless it came back or went on a case:<br>HV-CX35-059 lot T251753, 09:16<br>BW-TLC-2208 serial BW25C01387, 14:49<br>HV-CX35-039 lot H263468, 16:11 | If still out and on no case, handle as A5 with Jul 15 as the date removed. | Now | 3822 | May be billable |   |
| A8 | Hector and Bobby | Look in RC-2, caddies and all, for HV-LS35-038 lot K254477 (tag 303433B5B413A740000973F1). If it is not there, report it to Perioperative Supply at Rock Creek. | Not read since 19:12 on Jul 14 and no door exit reported. Do not bill it (RCMC 4.6). | Two business days ran out Jul 16 | 128 | Missing |   |
| A9 | Hector | Find out where these went at RCMC:<br>HV-CX35-014 lot K268337, left RC-2 Jul 14 12:42 (second of two; was the quantity on CB-26-07146 right?)<br>OM-BP-54 lot 808-B42, left RC-1 Jul 14 19:27, badge R-4418<br>BW-PS75-35 serial BW25C01250, left RC-2 Jul 15 21:44, badge R-4431 | On no case. Not billable for being out of the cabinet (RCMC 4.3). If they cannot be found, report them (4.6). The last two left in the evening, so ask about an unbooked case. | Two business days: Jul 16, Jul 16, Jul 17 | 2621 | Out, no case |   |
| A10 | Karen and Hector | Get two sheets signed and closed: CB-26-07148 (SCH, 2 lines) and CB-26-07158 (RCMC, 2 lines). | Nothing posts or bills until they close. CB-26-07148 must not be treated as deemed used (SCH 3.4). | Now | 7165 | Awaiting signature |   |
| A11 | Bobby | Key a transfer RCMC to SCH: OM-BP-52 lot 412-B94, qty 1, dated 2026-07-14. | Hector moved it from RC-1 to SC-1. Until this is keyed, a St. Columba's case using it will be rejected. | Now | 1475 | Wrong location |   |
| A12 | Bobby | Key a transfer SCH to WH-RET, dated 2026-07-15, for the three short-dated boxes you pulled:<br>HV-CN45-044 lot T266107<br>OM-FH-28+5 lot 726-E22<br>OM-FS-02 lot 878-A92 | Your Jul 15 transfers covered what went in but not what came out. | Now | 5085 | Wrong location |   |
| A13 | Hector and Gloria | Collect the defective cage BW-TLC-2211 serial BW25K01307 (CB-26-07146) and open the return and complaint with Brightwater. | Already out of stock and correctly not billed. The contract says we collect it (RCMC 4.4). | This week | 3650 | Collect |   |
| A14 | Order desk | Send Fort Totten the Jul 17 replenishment proposal, if it has not gone: HV-PHP-08L, HV-CN45-058, OM-FS-07, HV-CX35-034, HV-LS35-026, HV-DRP-07, one each. Add anything that left on Jul 10 to 13 or after 08:00 on Jul 16. | Six boxes left FT-1 in this log and did not come back (FTSC 6.2). No billing: they own it. | Was due Fri Jul 17 | 6934 | Order proposal |   |
| A15 | Karen | Check that graft CB-FIB-60 A44172610464400, back in SC-1, is unopened and fit to use. | It was out of the cabinet for 26 h 41 min. If opened, it needs a site sheet, not a credit. | Before it is used | 1720 | Check seal |   |
| A16 | Jin and Susan | Delete the CaseBook export of Jul 14 to 16 wherever it was copied and pull it again with view=supply. Susan to decide whether it needs reporting. | It was pulled with view=full and holds record numbers, initials and birth dates for the patients on it. This work did not need them, and none are in this workbook. | Now |   | Patient details |   |

**Sheet: Field mapping**

| Field mapping for every connection |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Links L1 to L13 match section 2 of the design document. L7 and L12 already run and do not change. L13 comes after CaseBook 9.2. Flow numbers F1 to F8 are the eight Flowbridge flows. |   |   |   |   |   |   |
| "box", "session", "usage", "stock", "post", "cabinet" and "check" are tables in the Flowbridge data store. Examples come from the July 14 to 16 data or batch 04. |   |   |   |   |   |   |
| Link | Level and field in the receiving system | Type and size | Required | Comes from | Rule | Example |
| L1   CabinetConnect to Flowbridge: door sessions<br>Runs in: F1.  Call: Webhook, event type session.closed ONLY.<br>One HTTPS address. Do not register heartbeat, door.open, tag.\* or cycle.\* events. Answer 2xx within 10 seconds, then process. |   |   |   |   |   |   |
| L1 | session.event\_id | text 36 | Yes | event\_id | Primary key. If already stored, stop: it is a repeat delivery. | 305f0ce6-be30-43f5-87e8-fad5080f8238 |
| L1 | session.event\_type | text | Yes | event\_type | Must be session.closed. Anything else: discard. | session.closed |
| L1 | session.occurred\_at | UTC timestamp | Yes | occurred\_at\_utc | Keep in UTC for ordering and for the 24-hour clock. Never use arrival time. | 2026-07-14T13:42:21.000Z |
| L1 | session.event\_date\_et | date | Yes | occurred\_at\_utc | Convert to America/New\_York, then take the date. Used as trx\_date. | 2026-07-15T01:37:52Z is Jul 14 |
| L1 | session.tenant | text | Yes | tenant | Must be eckington. | eckington |
| L1 | session.cabinet\_id | text 4 | Yes | cabinet\_id | Look up site: RC-1 and RC-2 = RCMC, SC-1 = SCH, FT-1 = FTSC. Unknown cabinet: hold and alert Jin. | SC-1 |
| L1 | session.session\_id | text 12 | Yes | session\_id | Used to build StockHarbor references. | SC1-ba005e24 |
| L1 | session.badge\_id | text 6 | Yes | badge\_id | Look up holder type in the badge table: WAREHOUSE (Bobby), REP, HOSPITAL, CENTER. Unknown badge: treat as UNKNOWN, never deem used. | S-2203 |
| L1 | session.tags\_out\[\] | array of 24-char hex | Yes | tags\_out\[\] | Upper case. Each code looked up in box.epc. | 45434B000000000000000291 |
| L1 | session.tags\_in\[\] | array of 24-char hex | Yes | tags\_in\[\] | As above. | 303433B5B413B5800009801C |
| L1 | session.tag\_count | integer | No | tag\_count | Store only. Do not use as a stock count: unread boxes make it low. | 83 |
| L2   CabinetConnect to Flowbridge: hourly catch-up<br>Runs in: F2.  Call: GET /events?from=&amp;to=&amp;type= (one call per type), at 40 minutes past each hour.<br>from = last successful pull less 10 minutes. No charge or limit at Vaultrak. Covers lost webhooks and hourly misses. |   |   |   |   |   |   |
| L2 | session.\* | as L1 | Yes | type=session.closed | Any event\_id not in the store: run it through F1. | as L1 |
| L2 | box.state = UNSEEN, box.unseen\_since | UTC timestamp | Yes | type=cycle.miss: epc, occurred\_at\_utc | Set unless the box is already OUT. Still unseen after 4 hourly checks in a row: raise "look for it". | 303433B5B413A740000973F1 from 2026-07-15T00:12:20Z |
| L2 | box.state = IN, clear out\_at and unseen\_since |   | Yes | type=cycle.found: epc, occurred\_at\_utc | If the box was OUT from the same cabinet, it is a false out (rule 14). If F1 had posted a RET- transfer for it, post the reverse. A miss and a find in the same hourly check: the find wins. | 303433B5B413B9C00009783B, Jul 14 19:22 |
| L2 | cabinet.last\_cycle\_at | UTC timestamp | Yes | type=cycle.complete: cabinet\_id, occurred\_at\_utc | Older than 90 minutes: alert Jin and leave that cabinet off the deemed-used list. | SC-1, Jul 16 07:22 |
| L3   CabinetConnect to Flowbridge: daily position<br>Runs in: F6 (06:00).  Call: GET /cabinets/{id}/inventory, once for each of 4 cabinets.<br>Compares what is physically there with the store. |   |   |   |   |   |   |
| L3 | check.cabinet\_id | text 4 | Yes | {id} in the call |   | RC-2 |
| L3 | check.epc | 24-char hex | Yes | EPC | Not in the store: "unknown tag" alert. These never raise door events, so this is the only place they show. | 34083342B3C900000007A1E9 |
| L3 | check.read\_at | UTC timestamp | Yes | read time |   | 2026-07-16T12:00:00Z |
| L4   Flowbridge to StockHarbor: stock transfers<br>Runs in: F1.  Call: POST /v3/transfers, client ID flowbridge.<br>One document for each from/to pair in a session. Moves stock between our own locations. Charges nobody. Never sent for FT-1. |   |   |   |   |   |   |
| L4 | external\_ref | text, 40 max | Yes | prefix + session\_id | PUT- put-away, RET- pulled by Bobby, MOV- moved between sites, REV- reverse of a false RET-. One session can need two documents, so the prefix matters. | PUT-SC1-ba005e24 |
| L4 | trx\_date | YYYY-MM-DD | Always send | session.event\_date\_et | Eastern date. If left out StockHarbor uses the UTC date, which is tomorrow after 8 pm. | 2026-07-15 |
| L4 | from\_location | text, 10 | Yes | box.sh\_location | PUT-: WH-MAIN (or WH-RET). RET-: RCMC or SCH. MOV-: the site it came from. | WH-MAIN |
| L4 | to\_location | text, 10 | Yes | cabinet site, or WH-RET | PUT- and MOV-: site of the cabinet. RET-: WH-RET. | SCH |
| L4 | lines\[\].line\_no | integer 1 to 100 | Yes | counter | More than 100 lines: start a second document, reference ending -2. | 1 |
| L4 | lines\[\].item\_no | text, 20 | Yes | box.item\_no | StockHarbor item number only. Never a GTIN or tag code. | BW-TLC-2610 |
| L4 | lines\[\].lot\_no | text, 20 | If tracking = LOT | box.lot | Send as text, keep leading zeros and hyphens. | 940-B30 |
| L4 | lines\[\].serial\_no | text, 20 | If tracking = SERIAL | box.serial | For grafts this is the donation number. | BW26C01420 |
| L4 | lines\[\].qty | integer | Yes | count of boxes | Add up boxes with the same item and lot into one line. Serial items always 1. | 1 |
| L4 | lines\[\].memo | text, 60 | No | cabinet, badge | Prints on the stock card. | SC-1 badge E-0107 |
| L4 | lines\[\].bill\_flag |   | Do not send |   | Issues only. |   |
| L4 | post.trx\_no, post.status | integer, text | Store | response trx\_no, status | Save with external\_ref. Update box.sh\_location only after 201, or after 409 on a retry. | 549118, POSTED |
| L5   StockHarbor to Flowbridge: on-hand<br>Runs in: F3, F6.  Call: GET /v3/on-hand?location=&amp;page=.<br>200 rows to a page. RCMC is 121 rows today and SCH 69, so one call each. Read the next page whenever a page comes back full. |   |   |   |   |   |   |
| L5 | stock.location | text, 10 | Yes | location | RCMC, SCH, TRUNK-HC, TRUNK-KH. | RCMC |
| L5 | stock.item\_no | text, 20 | Yes | item\_no |   | HV-CN45-058 |
| L5 | stock.lot\_or\_serial | text, 20 | Yes | lot or serial | Text. | H251835 |
| L5 | stock.qty | integer | Yes | quantity on hand | Compare with the count of boxes whose sh\_location is this location. | 1 |
| L6   CaseBook to Flowbridge: usage sheets<br>Runs in: F3, F2, F4.  Call: Webhooks case.updated and case.closed, registered with view=supply. Catch-up: GET /v2/cases?from=&amp;to=&amp;view=supply, hourly and at 07:55.<br>The default view is full, which carries patient details. Every call must say … |   |   |   |   |   |   |
| L6 | usage.case\_no | text | Yes | case\_no | Key with line. | CB-26-07144 |
| L6 | usage.site\_code | text | Yes | site\_code | RCMC or SCH. | RCMC |
| L6 | usage.status | text | Yes | status | BOOKED, AWAITING\_SIGNATURE, CLOSED, CANCELLED. | AWAITING\_SIGNATURE |
| L6 | usage.surgery\_date | date | Yes | scheduled\_start | Eastern date. | 2026-07-14 |
| L6 | usage.closed\_at | timestamp | No | closed\_at | Blank until closed. The 15-minute posting check starts here. | 2026-07-14T15:10:00-04:00 |
| L6 | usage.line | integer | Yes | usage\_lines\[\].line |   | 3 |
| L6 | usage.item\_no | text, 20 | Yes | usage\_lines\[\].item\_no |   | HV-CN45-058 |
| L6 | usage.lot\_or\_serial | text, 20 | Yes | usage\_lines\[\].lot, or .serial when lot is blank | Match to boxes on item + lot or item + serial. Several boxes of one lot out: match the oldest exit first, then the lowest tag code. | H251835 |
| L6 | usage.qty | integer | Yes | usage\_lines\[\].qty | One box matched for each unit. | 1 |
| L6 | usage.disposition | text | Yes | usage\_lines\[\].disposition | IMPLANTED, WASTED\_BY\_SITE, PRODUCT\_FAULT. | IMPLANTED |
| L6 | usage.stock\_source | text, 10 | No | usage\_lines\[\].stock\_source | Blank means the site location. If the lot is not at the site but is in a trunk, warn the rep. | TRUNK-HC |
| L6 | (not stored) |   |   | patient, surgeon\_code, room, po\_number, udi | Drop on arrival. |   |
| L7   CaseBook to StockHarbor: usage (live since February 2024, no change)<br>Runs in: Existing connector.  Call: POST /v3/issues, client ID casebook-connector, when a case closes.<br>This is the only thing that takes used stock out and starts a charge. Flowbridge never posts an issue or a return. |   |   |   |   |   |   |
| L7 | external\_ref | text, 40 max | Yes | case\_no | Reopen and close again: CaseBook posts a return, then a new issue with -R2, -R3. Puts the case number on the invoice (RCMC 5.2). | CB-26-07151-R2 |
| L7 | trx\_date | YYYY-MM-DD | Sent | date of surgery, Eastern |   | 2026-07-15 |
| L7 | lines\[\].from\_location | text, 10 | Yes | stock\_source, else the site location | Site values stay RCMC and SCH. Do not change them. | RCMC |

… (42 more rows in the original file)

**Sheet: Batch 04 tags**

| Batch 04: what to do with each box |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bobby: 46 boxes get our label (blue), 14 Halvorsen boxes do not (grey). Match the line by label number and by lot or serial, not by position. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Blue lines: print and encode the label named on the line, writing the 24 characters exactly, as a 96-bit EPC (6 words) in the EPC bank. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Read it back. The number after the dot must equal the printed number (ETG-0500201 reads 500201; the standard drops the label's leading zero). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Stick it on the outer carton, flat, clear of the maker's label and barcode. One label to a box. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Grey lines: do not encode or apply anything. The box keeps Halvorsen's own tag. Leave labels ETG-0500235 to ETG-0500248 blank and void them. A second tag would make one box count as two. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. If a label will not read back, void it and use the next spare at the foot of this sheet. Write the new number in the How column. Never reuse a number. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. Send this sheet to Jin when done. No box goes into a cabinet until its codes are loaded, and the 12 Delphine boxes also wait until Jin says the Delphine mask is on. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Label number | DO THIS | Write this code to our label | Tag code for this box | Handheld should show | Item | Description | Maker | Lot | Serial | Expiry | Graft division no. | How |
| 1 | ETG-0500201 | ENCODE AND APPLY | 34083342B3C900000007A1E9 | 34083342B3C900000007A1E9 | 0860009417.500201 | BW-PS55-40 | Polyaxial pedicle screw 5.5 x 40 mm, sterile | Brightwater |   | BW25F01696 | 2030-01-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 2 | ETG-0500202 | ENCODE AND APPLY | 34083342B3C900000007A1EA | 34083342B3C900000007A1EA | 0860009417.500202 | BW-PS55-45 | Polyaxial pedicle screw 5.5 x 45 mm, sterile | Brightwater |   | BW25K01715 | 2029-06-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 3 | ETG-0500203 | ENCODE AND APPLY | 34083342B3C900000007A1EB | 34083342B3C900000007A1EB | 0860009417.500203 | BW-PS65-35 | Polyaxial pedicle screw 6.5 x 35 mm, sterile | Brightwater |   | BW26C01725 | 2030-10-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 4 | ETG-0500204 | ENCODE AND APPLY | 34083342B3C900000007A1EC | 34083342B3C900000007A1EC | 0860009417.500204 | BW-PS65-45 | Polyaxial pedicle screw 6.5 x 45 mm, sterile | Brightwater |   | BW26C01664 | 2029-02-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 5 | ETG-0500205 | ENCODE AND APPLY | 34083342B3C900000007A1ED | 34083342B3C900000007A1ED | 0860009417.500205 | BW-PS75-40 | Polyaxial pedicle screw 7.5 x 40 mm, sterile | Brightwater |   | BW25F01732 | 2029-05-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 6 | ETG-0500206 | ENCODE AND APPLY | 34083342B3C900000007A1EE | 34083342B3C900000007A1EE | 0860009417.500206 | BW-PS75-45 | Polyaxial pedicle screw 7.5 x 45 mm, sterile | Brightwater |   | BW26K01671 | 2029-03-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 7 | ETG-0500207 | ENCODE AND APPLY | 34083342B3C900000007A1EF | 34083342B3C900000007A1EF | 0860009417.500207 | BW-TLC-2206 | TLIF cage 22 x 6 mm, 6 deg, titanium | Brightwater |   | BW25K01686 | 2028-04-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 8 | ETG-0500208 | ENCODE AND APPLY | 34083342B3C900000007A1F0 | 34083342B3C900000007A1F0 | 0860009417.500208 | BW-TLC-2210 | TLIF cage 22 x 10 mm, 6 deg, titanium | Brightwater |   | BW25F01721 | 2030-02-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 9 | ETG-0500209 | ENCODE AND APPLY | 34083342B3C900000007A1F1 | 34083342B3C900000007A1F1 | 0860009417.500209 | BW-TLC-2606 | TLIF cage 26 x 6 mm, 6 deg, titanium | Brightwater |   | BW25F01656 | 2028-07-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 10 | ETG-0500210 | ENCODE AND APPLY | 34083342B3C900000007A1F2 | 34083342B3C900000007A1F2 | 0860009417.500210 | BW-TLC-2610 | TLIF cage 26 x 10 mm, 6 deg, titanium | Brightwater |   | BW26F01706 | 2029-01-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 11 | ETG-0500211 | ENCODE AND APPLY | 34083342B3C900000007A1F3 | 34083342B3C900000007A1F3 | 0860009417.500211 | BW-TLC-2611 | TLIF cage 26 x 11 mm, 6 deg, titanium | Brightwater |   | BW25C01675 | 2029-10-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 12 | ETG-0500212 | ENCODE AND APPLY | 34083342B3C900000007A1F4 | 34083342B3C900000007A1F4 | 0860009417.500212 | BW-TLC-2613 | TLIF cage 26 x 13 mm, 6 deg, titanium | Brightwater |   | BW25K01677 | 2030-07-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 13 | ETG-0500213 | ENCODE AND APPLY | 34083342B3C900000007A1F5 | 34083342B3C900000007A1F5 | 0860009417.500213 | BW-TLC-2613 | TLIF cage 26 x 13 mm, 6 deg, titanium | Brightwater |   | BW26C01701 | 2030-01-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 14 | ETG-0500214 | ENCODE AND APPLY | 34083342B3C900000007A1F6 | 34083342B3C900000007A1F6 | 0860009417.500214 | BW-TLC-2613 | TLIF cage 26 x 13 mm, 6 deg, titanium | Brightwater |   | BW26F01691 | 2029-06-28 |   | No tag on the box today. Use our number, not Brightwater's. |
| 15 | ETG-0500215 | ENCODE AND APPLY | 34083342B3C900000007A1F7 | 34083342B3C900000007A1F7 | 0860009417.500215 | CB-CAN-15 | Cancellous chips, freeze-dried, 15 cc | Corvane |   | A44172610510700 | 2029-11-28 | 000007 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 16 | ETG-0500216 | ENCODE AND APPLY | 34083342B3C900000007A1F8 | 34083342B3C900000007A1F8 | 0860009417.500216 | CB-CAN-30 | Cancellous chips, freeze-dried, 30 cc | Corvane |   | A44172610508200 | 2029-07-28 | 000010 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 17 | ETG-0500217 | ENCODE AND APPLY | 34083342B3C900000007A1F9 | 34083342B3C900000007A1F9 | 0860009417.500217 | CB-DBM-05 | Demineralized bone putty, 5 cc | Corvane |   | A44172610494500 | 2029-02-28 | 000021 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 18 | ETG-0500218 | ENCODE AND APPLY | 34083342B3C900000007A1FA | 34083342B3C900000007A1FA | 0860009417.500218 | CB-DBM-10 | Demineralized bone putty, 10 cc | Corvane |   | A44172610508800 | 2028-09-28 | 000010 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 19 | ETG-0500219 | ENCODE AND APPLY | 34083342B3C900000007A1FB | 34083342B3C900000007A1FB | 0860009417.500219 | CB-FIB-60 | Fibula shaft, 60 mm, freeze-dried | Corvane |   | A44172610507200 | 2028-02-28 | 000006 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 20 | ETG-0500220 | ENCODE AND APPLY | 34083342B3C900000007A1FC | 34083342B3C900000007A1FC | 0860009417.500220 | CB-TRI-10 | Tricortical iliac wedge, 10 mm, freeze-dried | Corvane |   | A44172610503900 | 2028-11-28 | 000035 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 21 | ETG-0500221 | ENCODE AND APPLY | 34083342B3C900000007A1FD | 34083342B3C900000007A1FD | 0860009417.500221 | CB-TRI-14 | Tricortical iliac wedge, 14 mm, freeze-dried | Corvane |   | A44172610495500 | 2029-09-28 | 000007 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 22 | ETG-0500222 | ENCODE AND APPLY | 34083342B3C900000007A1FE | 34083342B3C900000007A1FE | 0860009417.500222 | CB-TRI-14 | Tricortical iliac wedge, 14 mm, freeze-dried | Corvane |   | A44172610500500 | 2029-10-28 | 000030 | Graft. Do not cover any of Corvane's label. Check the donation number (A4417...) against this line. |
| 23 | ETG-0500223 | ENCODE AND APPLY, then hold | 34083342B3C900000007A1FF | 34083342B3C900000007A1FF | 0860009417.500223 | DF-SA29-BIO | Suture anchor 2.9 mm BIO, double loaded | Delphine | 26028909 |   | 2030-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 24 | ETG-0500224 | ENCODE AND APPLY, then hold | 34083342B3C900000007A200 | 34083342B3C900000007A200 | 0860009417.500224 | DF-SA29-BIO | Suture anchor 2.9 mm BIO, double loaded | Delphine | 26028909 |   | 2030-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 25 | ETG-0500225 | ENCODE AND APPLY, then hold | 34083342B3C900000007A201 | 34083342B3C900000007A201 | 0860009417.500225 | DF-SA29-BIO | Suture anchor 2.9 mm BIO, double loaded | Delphine | 26028909 |   | 2030-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 26 | ETG-0500226 | ENCODE AND APPLY, then hold | 34083342B3C900000007A202 | 34083342B3C900000007A202 | 0860009417.500226 | DF-SA29-BIO | Suture anchor 2.9 mm BIO, double loaded | Delphine | 26028909 |   | 2030-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 27 | ETG-0500227 | ENCODE AND APPLY, then hold | 34083342B3C900000007A203 | 34083342B3C900000007A203 | 0860009417.500227 | DF-SA45-BIO | Suture anchor 4.5 mm BIO, double loaded | Delphine | 26013639 |   | 2029-07-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 28 | ETG-0500228 | ENCODE AND APPLY, then hold | 34083342B3C900000007A204 | 34083342B3C900000007A204 | 0860009417.500228 | DF-SA45-BIO | Suture anchor 4.5 mm BIO, double loaded | Delphine | 26013639 |   | 2029-07-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 29 | ETG-0500229 | ENCODE AND APPLY, then hold | 34083342B3C900000007A205 | 34083342B3C900000007A205 | 0860009417.500229 | DF-SA45-BIO | Suture anchor 4.5 mm BIO, double loaded | Delphine | 26013639 |   | 2029-07-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 30 | ETG-0500230 | ENCODE AND APPLY, then hold | 34083342B3C900000007A206 | 34083342B3C900000007A206 | 0860009417.500230 | DF-SA45-BIO | Suture anchor 4.5 mm BIO, double loaded | Delphine | 26013639 |   | 2029-07-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 31 | ETG-0500231 | ENCODE AND APPLY, then hold | 34083342B3C900000007A207 | 34083342B3C900000007A207 | 0860009417.500231 | DF-SA45-BIO | Suture anchor 4.5 mm BIO, double loaded | Delphine | 26013639 |   | 2029-07-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 32 | ETG-0500232 | ENCODE AND APPLY, then hold | 34083342B3C900000007A208 | 34083342B3C900000007A208 | 0860009417.500232 | DF-SA55-BIO | Suture anchor 5.5 mm BIO, double loaded | Delphine | 26047920 |   | 2029-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 33 | ETG-0500233 | ENCODE AND APPLY, then hold | 34083342B3C900000007A209 | 34083342B3C900000007A209 | 0860009417.500233 | DF-SA55-BIO | Suture anchor 5.5 mm BIO, double loaded | Delphine | 26047920 |   | 2029-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 34 | ETG-0500234 | ENCODE AND APPLY, then hold | 34083342B3C900000007A20A | 34083342B3C900000007A20A | 0860009417.500234 | DF-SA55-BIO | Suture anchor 5.5 mm BIO, double loaded | Delphine | 26047920 |   | 2029-02-28 |   | Apply ours as well as Delphine's; theirs cannot come off. A handheld will show two codes: ours (3408...) is the right one. Theirs is the same on every box of this lot. Hold until the mask is on. |
| 35 | ETG-0500235 | NO LABEL. Use maker's tag |   | 303433B5B413B100000980C6 | Leave | HV-CN45-051 | Cannulated screw 4.5 x 51 mm, partial thread, sterile | Halvorsen | H257931 |   | 2028-04-28 |   | Leave as it is. Void the blank label. |
| 36 | ETG-0500236 | NO LABEL. Use maker's tag |   | 303433B5B413B100000981B8 | Leave | HV-CN45-051 | Cannulated screw 4.5 x 51 mm, partial thread, sterile | Halvorsen | H257931 |   | 2028-04-28 |   | Leave as it is. Void the blank label. |
| 37 | ETG-0500237 | NO LABEL. Use maker's tag |   | 303433B5B413B100000981C7 | Leave | HV-CN45-051 | Cannulated screw 4.5 x 51 mm, partial thread, sterile | Halvorsen | H257931 |   | 2028-04-28 |   | Leave as it is. Void the blank label. |
| 38 | ETG-0500238 | NO LABEL. Use maker's tag |   | 303433B5B413AB400009818B | Leave | HV-CX35-024 | Cortex screw 3.5 x 24 mm, sterile | Halvorsen | H262682 |   | 2030-09-28 |   | Leave as it is. Void the blank label. |
| 39 | ETG-0500239 | NO LABEL. Use maker's tag |   | 303433B5B413AD40000980F2 | Leave | HV-CX35-044 | Cortex screw 3.5 x 44 mm, sterile | Halvorsen | T259956 |   | 2028-10-28 |   | Leave as it is. Void the blank label. |
| 40 | ETG-0500240 | NO LABEL. Use maker's tag |   | 303433B5B413AE4000098104 | Leave | HV-CX35-054 | Cortex screw 3.5 x 54 mm, sterile | Halvorsen | K268087 |   | 2030-05-28 |   | Leave as it is. Void the blank label. |
| 41 | ETG-0500241 | NO LABEL. Use maker's tag |   | 303433B5B413AEC0000981AE | Leave | HV-CX35-059 | Cortex screw 3.5 x 59 mm, sterile | Halvorsen | K251213 |   | 2028-01-28 |   | Leave as it is. Void the blank label. |
| 42 | ETG-0500242 | NO LABEL. Use maker's tag |   | 303433B5B413BB800009810B | Leave | HV-DRP-07 | Distal radius plate, 7 hole, narrow, sterile | Halvorsen | T262750 |   | 2028-03-28 |   | Leave as it is. Void the blank label. |
| 43 | ETG-0500243 | NO LABEL. Use maker's tag |   | 303433B5B413BB80000981C9 | Leave | HV-DRP-07 | Distal radius plate, 7 hole, narrow, sterile | Halvorsen | T262750 |   | 2028-03-28 |   | Leave as it is. Void the blank label. |
| 44 | ETG-0500244 | NO LABEL. Use maker's tag |   | 303433B5B413BC8000098146 | Leave | HV-DRP-11 | Distal radius plate, 11 hole, narrow, sterile | Halvorsen | K263634 |   | 2030-10-28 |   | Leave as it is. Void the blank label. |
| 45 | ETG-0500245 | NO LABEL. Use maker's tag |   | 303433B5B413BC800009816D | Leave | HV-DRP-11 | Distal radius plate, 11 hole, narrow, sterile | Halvorsen | K269981 |   | 2029-12-28 |   | Leave as it is. Void the blank label. |
| 46 | ETG-0500246 | NO LABEL. Use maker's tag |   | 303433B5B413A68000098142 | Leave | HV-LS35-034 | Locking screw 3.5 x 34 mm, self-tapping, sterile | Halvorsen | T258079 |   | 2029-12-28 |   | Leave as it is. Void the blank label. |
| 47 | ETG-0500247 | NO LABEL. Use maker's tag |   | 303433B5B413A680000981B5 | Leave | HV-LS35-034 | Locking screw 3.5 x 34 mm, self-tapping, sterile | Halvorsen | T264586 |   | 2028-12-28 |   | Leave as it is. Void the blank label. |
| 48 | ETG-0500248 | NO LABEL. Use maker's tag |   | 303433B5B413B9C000098150 | Leave | HV-PHP-12L | Proximal humerus plate, 12 hole, left, sterile | Halvorsen | T253963 |   | 2028-06-28 |   | Leave as it is. Void the blank label. |
| 49 | ETG-0500249 | ENCODE AND APPLY | 34083342B3C900000007A219 | 34083342B3C900000007A219 | 0860009417.500249 | OM-BP-44 | Bipolar head 44 mm OD x 28 mm | Ostermann | 144-A83 |   | 2028-02-28 |   | No tag on the box. Keep ours clear of the HIBC label. |
| 50 | ETG-0500250 | ENCODE AND APPLY | 34083342B3C900000007A21A | 34083342B3C900000007A21A | 0860009417.500250 | OM-BP-48 | Bipolar head 48 mm OD x 28 mm | Ostermann | 749-B13 |   | 2029-01-28 |   | No tag on the box. Keep ours clear of the HIBC label. |
| 51 | ETG-0500251 | ENCODE AND APPLY | 34083342B3C900000007A21B | 34083342B3C900000007A21B | 0860009417.500251 | OM-BP-54 | Bipolar head 54 mm OD x 28 mm | Ostermann | 676-B17 |   | 2029-03-28 |   | No tag on the box. Keep ours clear of the HIBC label. |

… (20 more rows in the original file)

**Sheet: Box by box**

| Box by box: the July 14 to 16 log run through the rules, as of 8:00 am Thursday, July 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 116 boxes: 47 used, 1 defective, 4 on unsigned sheets, 3 deemed used, 25 taken and put back, 14 put away (a further box, BW26C01420, was put away and then used), 1 moved between sites, 3 pulled by Bobby, 4 that never really left, 1 listed on a sheet but still in the cabinet, 6 out at Fort Totten, 3 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| StockHarbor shows / should show = on-hand quantity for that item and lot at the location named, so boxes of one lot repeat the same number. "Should" means every posting due by 8:00 am on the 16th has been made. Deemed-used boxes stay on hand until their site sheet is approved, July 17 at the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stock record: OK = right today (85), FIX = a posting is wrong or missing (17), WAIT = right for now, something is still to happen (14). Rule numbers are in section 4 of the design document. Times are when the door closed. PUT-, MOV- and RET- references are what Flowbridge would post; for this log, … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checks against: 14 repeat deliveries dropped; 5 transfer documents, 15 lines; 35 boxes billed, 15 more to bill. After the fixes, StockHarbor matches the 8:00 am cabinet inventory for every item and lot at Rock Creek and St. Columba's except the 14 WAIT boxes held there and 6 Delphine lots whose … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Site | Cabinet | Item | Lot or serial | Result | What happened | Left (ET) | Badge that opened the door | Back or loaded (ET) | Where | Case | Where it belongs in StockHarbor | StockHarbor shows | StockHarbor should show | Stock record |
| 1 | RCMC | RC-1 | HV-CN45-100 | T269203 | Put away | Bobby put it in RC-1. Keyed by hand at 17:52 that day as REPL-0714; the design posts it when the door closes. |   |   | 2026-07-14 06:18 | First loaded |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 2 | RCMC | RC-1 | OM-FS-02 | 900-A39 | Put away | Bobby put it in RC-1. Keyed by hand at 17:52 that day as REPL-0714; the design posts it when the door closes. |   |   | 2026-07-14 06:18 | First loaded |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 3 | RCMC | RC-1 | OM-FS-08 | 350-E31 | Put away | Bobby put it in RC-1. Keyed by hand at 17:52 that day as REPL-0714; the design posts it when the door closes. |   |   | 2026-07-14 06:18 | First loaded |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 4 | RCMC | RC-1 | HV-PHP-10L | T255545 | Put away | Bobby put it in RC-1. Keyed by hand at 17:52 that day as REPL-0714; the design posts it when the door closes. |   |   | 2026-07-14 06:18 | First loaded |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 5 | RCMC | RC-1 | HV-DRP-09 | K255075 | Back in cabinet | Taken and put back after 2 h 51 min. | 2026-07-14 06:51 | R-4502 (hospital) | 2026-07-14 09:42 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 2 | RCMC: 2 | OK |
| 6 | RCMC | RC-1 | OM-BP-48 | 226-E95 | Used | Implanted. | 2026-07-14 06:51 | R-4502 (hospital) |   |   | CB-26-07141 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 7 | RCMC | RC-1 | HV-CX35-014 | T253679 | Used | Implanted. | 2026-07-14 06:51 | R-4502 (hospital) |   |   | CB-26-07141 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 8 | RCMC | RC-1 | OM-BP-50 | 852-B60 | Used | Implanted. | 2026-07-14 06:51 | R-4502 (hospital) |   |   | CB-26-07141 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 9 | RCMC | RC-1 | OM-FS-03 | 900-D87 | Back in cabinet | Taken and put back after 2 h 51 min. | 2026-07-14 06:51 | R-4502 (hospital) | 2026-07-14 09:42 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 10 | RCMC | RC-2 | BW-TLC-2613 | BW26F01244 | Back in cabinet | Taken and put back after 4 h 13 min. | 2026-07-14 07:08 | R-4418 (hospital) | 2026-07-14 11:21 | RC-2, R-4418 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 11 | RCMC | RC-2 | HV-CN45-100 | H259848 | Used | Opened and wasted by the hospital. | 2026-07-14 07:08 | R-4418 (hospital) |   |   | CB-26-07142 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 12 | RCMC | RC-2 | BW-TLC-2608 | BW26K01281 | Used | Implanted. | 2026-07-14 07:08 | R-4418 (hospital) |   |   | CB-26-07142 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 13 | RCMC | RC-2 | BW-TLC-2607 | BW25K01310 | Used | Implanted. | 2026-07-14 07:08 | R-4418 (hospital) |   |   | CB-26-07142 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 14 | RCMC | RC-2 | HV-LS35-050 | K253349 | Back in cabinet | Taken from RC-2 and put back in RC-1 after 4 h 13 min. Same StockHarbor location. | 2026-07-14 07:08 | R-4418 (hospital) | 2026-07-14 11:21 | RC-1, R-4418 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 15 | RCMC | RC-2 | BW-PS55-50 | BW25K01236 | Used | Implanted. | 2026-07-14 07:08 | R-4418 (hospital) |   |   | CB-26-07142 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 16 | RCMC | RC-1 | HV-PHP-08R | K262700 | Used | Implanted. Sheet rejected because another line came from Hector's trunk with no stock\_source. | 2026-07-14 10:56 | R-4418 (hospital) |   |   | CB-26-07144 | Issued (out of stock) | RCMC: 2 | RCMC: 1 | FIX |
| 17 | RCMC | RC-1 | HV-DRP-13 | T269940 | Used | Implanted. Sheet rejected because another line came from Hector's trunk with no stock\_source. | 2026-07-14 10:56 | R-4418 (hospital) |   |   | CB-26-07144 | Issued (out of stock) | RCMC: 3 | RCMC: 2 | FIX |
| 18 | RCMC | RC-1 | HV-PHP-04R | H262333 | Back in cabinet | Taken and put back after 3 h 33 min. | 2026-07-14 10:56 | R-4418 (hospital) | 2026-07-14 14:30 | RC-1, R-4418 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 19 | RCMC | RC-1 | CB-DBM-05 | A44172610443700 | Used | Implanted. Sheet rejected because another line came from Hector's trunk with no stock\_source. | 2026-07-14 10:56 | R-4418 (hospital) |   |   | CB-26-07144 | Issued (out of stock) | RCMC: 1 | RCMC: 0 | FIX |
| 20 | RCMC | RC-1 | OM-BP-52 | 412-B94 | Moved to other site | Hector took it from RC-1 and put it in SC-1 1 h 00 min later. StockHarbor still has it at RCMC. | 2026-07-14 12:15 | E-0112 (Hector Coleman) | 2026-07-14 13:15 | SC-1, E-0112 (Hector Coleman) |   | SCH | RCMC: 2, SCH: 0 | RCMC: 1, SCH: 1 | FIX |
| 21 | RCMC | RC-2 | HV-CX35-014 | K268337 | Out, no case | Out 43 h 17 min, on no case. Still ours under the contract (4.3). Second of two boxes of this lot; one was used on CB-26-07146. | 2026-07-14 12:42 | R-4467 (hospital) |   |   |   | RCMC | RCMC: 1 | RCMC: 1 | WAIT |
| 22 | RCMC | RC-2 | HV-LS35-054 | H251389 | Used | Implanted. | 2026-07-14 12:42 | R-4467 (hospital) |   |   | CB-26-07146 | Issued (out of stock) | RCMC: 2 | RCMC: 2 | OK |
| 23 | RCMC | RC-2 | BW-TLC-2612 | BW26C01185 | Back in cabinet | Taken and put back after 3 h 28 min. | 2026-07-14 12:42 | R-4467 (hospital) | 2026-07-14 16:11 | RC-2, R-4467 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 24 | RCMC | RC-2 | BW-TLC-2211 | BW25K01307 | Defective | Found defective on opening. Held for Brightwater. | 2026-07-14 12:42 | R-4467 (hospital) |   |   | CB-26-07146 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 25 | RCMC | RC-2 | HV-CX35-014 | K268337 | Used | Implanted. Two boxes of this lot left together and one was used. The tag cannot say which; the lower code is matched first. | 2026-07-14 12:42 | R-4467 (hospital) |   |   | CB-26-07146 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 26 | RCMC | RC-1 | OM-FH-28+5 | 857-E17 | Back in cabinet | Taken and put back after 1 h 07 min. Timing fits cancelled case CB-26-07149. | 2026-07-14 15:27 | R-4431 (hospital) | 2026-07-14 16:34 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 27 | RCMC | RC-1 | HV-LS35-046 | T261832 | Back in cabinet | Taken and put back after 1 h 07 min. Timing fits cancelled case CB-26-07149. | 2026-07-14 15:27 | R-4431 (hospital) | 2026-07-14 16:34 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 2 | RCMC: 2 | OK |
| 28 | RCMC | RC-1 | OM-FH-32-3 | 902-B49 | Back in cabinet | Taken and put back after 1 h 07 min. Timing fits cancelled case CB-26-07149. | 2026-07-14 15:27 | R-4431 (hospital) | 2026-07-14 16:34 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 29 | RCMC | RC-2 | HV-LS35-042 | T258029 | False out | Never left. The reader missed it when the door closed and read it again at an hourly check with no door opening between. | 2026-07-14 17:21 | R-4431 (hospital) | 2026-07-14 19:12 | Hourly check |   | RCMC | RCMC: 2 | RCMC: 2 | OK |
| 30 | RCMC | RC-1 | OM-BP-54 | 808-B42 | Out, no case | Out 36 h 32 min, on no case. Still ours under the contract (4.3). | 2026-07-14 19:27 | R-4418 (hospital) |   |   |   | RCMC | RCMC: 2 | RCMC: 2 | WAIT |
| 31 | RCMC | RC-2 | HV-LS35-038 | K254477 | Missing | Last read 19:12 on Jul 14, unread from Jul 14 20:12 to now, 35 h 47 min. No door exit reported. Could be shielded by a steel caddy, have a dead tag, or have left at a later opening unseen. |   | None reported |   |   |   | RCMC | RCMC: 1 | RCMC: 1 | WAIT |
| 32 | RCMC | RC-2 | BW-TLC-2207 | BW25F01408 | Put away | Bobby put it in RC-2. Keyed by hand at 18:04 that day as REPL-0715A; the design posts it when the door closes. |   |   | 2026-07-15 06:22 | First loaded |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 33 | RCMC | RC-2 | BW-PS75-45 | BW25K01400 | Put away | Bobby put it in RC-2. Keyed by hand at 18:04 that day as REPL-0715A; the design posts it when the door closes. |   |   | 2026-07-15 06:22 | First loaded |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 34 | RCMC | RC-1 | HV-LS35-010 | H263384 | Used | Implanted. | 2026-07-15 06:52 | R-4502 (hospital) |   |   | CB-26-07151 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 35 | RCMC | RC-1 | OM-FS-07 | 240-A35 | Back in cabinet | Taken and put back after 3 h 12 min. | 2026-07-15 06:52 | R-4502 (hospital) | 2026-07-15 10:05 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 36 | RCMC | RC-1 | OM-FH-28+0 | 609-D67 | Used | Implanted. | 2026-07-15 06:52 | R-4502 (hospital) |   |   | CB-26-07151 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 37 | RCMC | RC-1 | HV-CN45-037 | K252952 | Back in cabinet | Taken and put back after 3 h 12 min. | 2026-07-15 06:52 | R-4502 (hospital) | 2026-07-15 10:05 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 3 | RCMC: 3 | OK |
| 38 | RCMC | RC-1 | HV-DRP-05 | K257766 | Used, wrong lot on sheet | Left for this case and never came back, but the sheet lists lot T269577, which is still in RC-1. Almost certainly the box used. Confirm with the nurse. | 2026-07-15 06:52 | R-4502 (hospital) |   |   | CB-26-07151 | Issued (out of stock) | RCMC: 1 | RCMC: 0 | FIX |
| 39 | RCMC | RC-2 | HV-LS35-018 | H251593 | Used | Implanted. | 2026-07-15 07:16 | R-4502 (hospital) |   |   | CB-26-07152 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 40 | RCMC | RC-2 | BW-TLC-2206 | BW25K01222 | Back in cabinet | Taken from RC-2 and put back in RC-1 after 4 h 57 min. Same StockHarbor location. | 2026-07-15 07:16 | R-4502 (hospital) | 2026-07-15 12:13 | RC-1, R-4502 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 41 | RCMC | RC-2 | CB-TRI-14 | A44172610457500 | Used | Implanted. | 2026-07-15 07:16 | R-4502 (hospital) |   |   | CB-26-07152 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 42 | RCMC | RC-2 | BW-TLC-2208 | BW25K01230 | Used | Implanted. | 2026-07-15 07:16 | R-4502 (hospital) |   |   | CB-26-07152 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 43 | RCMC | RC-2 | BW-PS65-45 | BW26K01203 | Back in cabinet | Taken and put back after 4 h 56 min. | 2026-07-15 07:16 | R-4502 (hospital) | 2026-07-15 12:12 | RC-2, R-4502 (hospital) |   | RCMC | RCMC: 1 | RCMC: 1 | OK |
| 44 | RCMC | RC-2 | BW-TLC-2213 | BW26C01194 | Used | Implanted. | 2026-07-15 07:16 | R-4502 (hospital) |   |   | CB-26-07152 | Issued (out of stock) | RCMC: 0 | RCMC: 0 | OK |
| 45 | RCMC | RC-2 | HV-CN45-072 | H254625 | Used | Implanted. Sheet rejected because another line came from Hector's trunk with no stock\_source. | 2026-07-15 11:26 | E-0112 (Hector Coleman) |   |   | CB-26-07154 | Issued (out of stock) | RCMC: 1 | RCMC: 0 | FIX |
| 46 | RCMC | RC-2 | HV-CN45-093 | T255395 | Back in cabinet | Taken and put back after 3 h 49 min. | 2026-07-15 11:26 | E-0112 (Hector Coleman) | 2026-07-15 15:15 | RC-2, E-0112 (Hector Coleman) |   | RCMC | RCMC: 3 | RCMC: 3 | OK |
| 47 | RCMC | RC-2 | BW-TLC-2609 | BW26C01301 | Used | Implanted. Sheet rejected because another line came from Hector's trunk with no stock\_source. | 2026-07-15 11:26 | E-0112 (Hector Coleman) |   |   | CB-26-07154 | Issued (out of stock) | RCMC: 1 | RCMC: 0 | FIX |
| 48 | RCMC | RC-1 | HV-LS35-038 | K264119 | Used | Opened and wasted by the hospital. | 2026-07-15 13:08 | R-4467 (hospital) |   |   | CB-26-07156 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 49 | RCMC | RC-1 | OM-FS-08 | 668-B12 | Used | Implanted. | 2026-07-15 13:08 | R-4467 (hospital) |   |   | CB-26-07156 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 50 | RCMC | RC-1 | HV-CX35-044 | T261959 | Used | Implanted. | 2026-07-15 13:08 | R-4467 (hospital) |   |   | CB-26-07156 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |
| 51 | RCMC | RC-2 | BW-PS65-40 | BW25C01200 | On unsigned sheet | On a sheet that is not signed. | 2026-07-15 15:33 | E-0112 (Hector Coleman) |   |   | CB-26-07158 | RCMC until the sheet closes | RCMC: 1 | RCMC: 1 | WAIT |
| 52 | RCMC | RC-2 | BW-TLC-2207 | BW25F01270 | On unsigned sheet | On a sheet that is not signed. | 2026-07-15 15:33 | E-0112 (Hector Coleman) |   |   | CB-26-07158 | RCMC until the sheet closes | RCMC: 1 | RCMC: 1 | WAIT |
| 53 | RCMC | RC-2 | BW-PS75-35 | BW25C01250 | Out, no case | Out 10 h 15 min, on no case. Still ours under the contract (4.3). | 2026-07-15 21:44 | R-4431 (hospital) |   |   |   | RCMC | RCMC: 1 | RCMC: 1 | WAIT |
| 54 | RCMC | RC-1 | DF-SA65-PEEK | 26049653 | Used | Box 1 of 3 sharing one maker's code. 2 were implanted. The cabinet reported nothing because the third box was still there to answer. |   | Not seen leaving |   |   | CB-26-07156 | Issued (out of stock) | RCMC: 1 | RCMC: 1 | OK |

… (62 more rows and more columns in the original file)
