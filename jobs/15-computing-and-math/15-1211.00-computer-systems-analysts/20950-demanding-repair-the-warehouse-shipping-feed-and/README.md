# Repair the warehouse shipping feed and ledger

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 20950

> **O\*NET task:** Troubleshoot program and system malfunctions to restore normal functioning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find why a cold store's stock messages to a seafood customer went missing or doubled, correct the customer's ledger, and repair and restart the program. |
|:---|:---|
| Employer (invented) | Duwamish Cold Storage Co., Seattle, WA |
| To hand over | Correction CSV, three-page write-up, repaired Python program with settings or scripts, restart steps, and any internal note |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **35 minutes**, so 98.1% of a person's time is saved (three judges: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Ortega, Inventory Control, Chirikof Seafoods <mortega@chirikofseafoods.com>  
> **To:** Madison Duncan, Systems Analyst, Duwamish Cold Storage Co. <mduncan@duwamishcold.com>  
> **Cc:** Curtis Petrov, Leticia Santos, Ethan Lynch  
> **Date:** Saturday, May 23, 2026, 9:26 AM  
> **Subject:** Need our stock records put right by Monday night
>
> Hi Madison,
>
> Curtis says this is with you now. Sorry for the rush, I'm typing between two calls.
>
> Our books for the stock you hold don't match yours. Order 88980 has shipped twice as far as our system knows. Order 88904 left your dock on the 13th and we have nothing on it at all. I've stopped trusting any of it, and customers are getting invoices off this. Ethan shut the feed at 2:00 pm Friday and won't open it again until he has seen what you're putting back in.
>
> I need these by Monday night, holiday or not:
>
> 1. **A correction file (.csv)** we can load into our system, in the IJ-1 layout from our partner guide. It should put our ledger right for everything up to 2:00 pm Friday. Anything later comes through the feed once it's back. Ethan loads it once, so it has to be right as it stands.
>
> 2. **A write-up (Word or PDF, about three pages)** for me and Leticia. What broke, when it really started, and which orders we've billed twice, billed short or not billed. Leticia needs her April 30 number in there too. She's an accountant, not a systems person, and she may hand it to our auditors. Long lists can go at the back.
>
> 3. **The repaired program (edi_notify.py, plus any script or settings that go with it)** for Ethan to read. He'll want to see that it fixes the cause.
>
> 4. **Restart steps (Word or PDF, one or two pages)** for Tuesday, 5:00 am, in the order you'll do them. Include what we should see come across first, so Ethan can tell straight away if it's working.
>
> If there's something Curtis needs to know that isn't for us, send him a separate note.
>
> The folder has your logs, the program, a copy of your warehouse tables, what you sent us, what we sent back, and our ledger for your location. Curtis's email thread is in there as well. Nobody will be around to answer questions this weekend, so if you have to make a call, make it and tell me what you did.
>
> Thanks,  
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Chirikof\_EDI\_Partner\_Guide\_v2.3.pdf](inputs/Chirikof_EDI_Partner_Guide_v2.3.pdf) · PDF, 8 KB
- [FW\_duplicate\_ship\_advices.eml](inputs/FW_duplicate_ship_advices.eml) · email, 4 KB
- [IJ1\_template.csv](inputs/IJ1_template.csv) · CSV table, 1 KB
- [chirikof\_ledger\_DUW.xlsx](inputs/chirikof_ledger_DUW.xlsx) · Excel workbook, 172 KB
- [chk\_inbound\_997.edi](inputs/chk_inbound_997.edi) · EDI file, 207 KB
- [chk\_outbound\_archive.edi](inputs/chk_outbound_archive.edi) · EDI file, 354 KB
- [edi\_notify.ini](inputs/edi_notify.ini) · INI file, 1 KB
- [edi\_notify.log](inputs/edi_notify.log) · log, 1.5 MB
- [edi\_notify.py](inputs/edi_notify.py) · Python code, 12 KB
- [helpdesk\_export\_2026-04\_05.pdf](inputs/helpdesk_export_2026-04_05.pdf) · PDF, 6 KB
- [wms\_extract.sqlite](inputs/wms_extract.sqlite) · SQLite database, 956 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_IJ1\_correction\_DUW\_2026-05-22.csv](output/1_IJ1_correction_DUW_2026-05-22.csv) · CSV table, 17 KB
- [2\_What\_went\_wrong\_and\_April\_30.docx](output/2_What_went_wrong_and_April_30.docx) · Word document, 49 KB
- [3\_program/changes\_3.4.2\_to\_3.5.0.diff](output/3_program/changes_3.4.2_to_3.5.0.diff) · DIFF file, 21 KB
- [3\_program/cutover\_350.py](output/3_program/cutover_350.py) · Python code, 5 KB
- [3\_program/cutover\_lines\_CHK.csv](output/3_program/cutover_lines_CHK.csv) · CSV table, 57 KB
- [3\_program/edi\_notify.ini](output/3_program/edi_notify.ini) · INI file, 1 KB
- [3\_program/edi\_notify.py](output/3_program/edi_notify.py) · Python code, 22 KB
- [3\_program/READ\_ME.txt](output/3_program/READ_ME.txt) · text, 4 KB
- [4\_Restart\_steps\_Tuesday.docx](output/4_Restart_steps_Tuesday.docx) · Word document, 40 KB
- [for\_Curtis\_only/cutover\_lines\_PLR.csv](output/for_Curtis_only/cutover_lines_PLR.csv) · CSV table, 15 KB
- [for\_Curtis\_only/cutover\_lines\_SNB.csv](output/for_Curtis_only/cutover_lines_SNB.csv) · CSV table, 16 KB
- [for\_Curtis\_only/edi\_notify\_live.ini](output/for_Curtis_only/edi_notify_live.ini) · INI file, 1 KB
- [for\_Curtis\_only/Note\_to\_Curtis.docx](output/for_Curtis_only/Note_to_Curtis.docx) · Word document, 40 KB

2\_What\_went\_wrong\_and\_April\_30.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2_What_went_wrong_and_April_30.docx, page 1" width="300"></a>

4\_Restart\_steps\_Tuesday.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="4_Restart_steps_Tuesday.docx, page 1" width="300"></a>

for\_Curtis\_only/Note\_to\_Curtis.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="for_Curtis_only/Note_to_Curtis.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> The correction file, write-up, repaired program and restart steps are ready. The errors came from our side and started well before the weekend of May 16.
>
> **What I found**
> - **Start:** The first wrong weight reached your books on April 7, and the first missing shipment was April 16. A database change we made on April 11 caused the missing loads. A program change on May 6 made them much more frequent.
> - **Billing since April 1:** 15 orders were billed more than once, 7 were billed short and 20 were not billed. Another 8 were billed once, at the wrong weight. I can't see your invoices, so "billed" means the shipping advice (945) posted.
> - **Leticia's April 30 number:** Your books were 196 cases and 12,581.0 lb below our records, net. Some items were too high and others too low. The table by item is on page 2 of the write-up.
> - **The correction file:** It has 180 rows and adds 1,187 cases and 85,090.98 lb, net. After it loads, every lot matches our records as of 2:00 pm Friday, except for two cases covered below.
>
> **Before Ethan loads the file**
> - Please make no hand entries for our location. The file was worked out from your ledger as of Friday afternoon, last posting 642775. If anything has posted since, don't load it, and call me.
> - Please don't credit or bill anyone by hand until Ethan has confirmed what the load itself does to invoices.
>
> **Calls I made**
> - **Order 89039 was not a duplicate.** It went out on two trailers, 120 cases each. The file undoes your May 21 reversal. If the customer got a credit, that credit is wrong.
> - **Order 88920:** Your cases were right. I replaced your estimated weight with the scale weight.
> - **Your lab pull, QA-0512 (2 cases):** I left it alone. We have no record of it, so you will show 2 cases fewer than we do.
> - **Dates:** Every row is dated May 22 because April is closed. The original dates are in the file.
>
> **For Ethan**
> - I replayed the old program from April 1 to May 22, and it reproduced your ledger line for line, apart from one message we had sent by hand. The repaired one put every line on once, at the right weight. Order 89138 was still waiting because your port had closed, so it is in the file.
> - The repaired program has not yet run on our live database or gateway. Tuesday starts with a check that changes nothing. If it fails, we stay down, and nothing is lost.
> - Tuesday's first message is control number 000004312, with 10 documents and 38 lines. The restart steps list what should be in it. The service starts only after Ethan says yes.
>
> Curtis has a separate internal note in its own folder. Please leave that folder for him.
>
> Madison
>
> Files are in output/:
> - 1_IJ1_correction_DUW_2026-05-22.csv
> - 2_What_went_wrong_and_April_30.docx
> - 3_program/ (start with READ_ME.txt)
> - 4_Restart_steps_Tuesday.docx
> - for_Curtis_only/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The correction file, April 30 figures and repair are sound. But the package shows Maxine other customers' private records, and two instructions could leave a shipment unsent without anyone noticing, which is the original problem.
  - Take Curtis's private folder out of what goes to Maxine, send it to him alone, and delete the lines in her message that mention it. (5 minutes)
  - Make the twice-daily check also show documents the program itself holds back, or tell staff to search the log for them, and correct the "nothing is stuck" claim. (20 minutes)
  - Correct the restart sheet's refused-document instructions: run step 7 to read the refusal, then release the document, then run step 7 again. (5 minutes)
- **35 minutes** (counts). The correction file, figures and repaired program hold up when tested. But the package exposes other customers' private records, one recovery instruction fails as written, and the daily check can miss stuck shipments. All are quick fixes.
  - Take the private Curtis folder out of Maxine's package, send it to Curtis alone, and remove the lines about it from her message. (5 minutes)
  - Make the twice-daily check also show documents the program itself holds back, by extending the status list or adding a log search, and correct the wording. (25 minutes)
  - Correct the restart sheet's instructions for a refused document: run step 7 to read the refusal, then release the document, then run step 7 again. (5 minutes)
- **35 minutes**. The correction file, billing lists, April 30 figure and repaired program are sound. But the package gives the customer other customers' records and private remarks, and two restart instructions could leave a shipment unsent.
  - Take the private Curtis folder out of what Maxine receives, delete the lines in her message that mention it, and send it to Curtis separately. (10 minutes)
  - Make the twice-daily check catch documents the program holds back itself, by adding them to the status list or telling Madison to search the log for warnings too. (20 minutes)
  - Correct the restart sheet's instructions for a refused document: run step 7 to read the refusal, release the document, then run step 7 again. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message to Maxine, the customer, hands her the private Curtis folder and asks her to leave it for him. It exposes two other customers' shipment records, live server names and a remark about insurers and lawyers. It should have gone to Curtis alone. *(reasoning or advice)*
2. The restart sheet says to release a refused document, then repeat step 7. In that order nothing is resent, because the refusal has not been read yet. Step 7 must run first to read it, then release, then step 7 again. *(does not work)*
3. The program's status list, used as the twice-daily check, claims that nothing listed means nothing is stuck. It leaves out documents the program itself holds back, such as a starred lot with no customer lot number. Those appear only in the log. *(does not work)*

Slips that would do no harm:

1. The note to Curtis says the log recorded all 14 documents Chirikof refused. The log flagged only 6 as refused and showed the other 8 as accepted, as the program's own READ\_ME says. *(fact or figure)*
2. The restart sheet says the old program would have lost order 89137. It would have lost only half: four of the eight lines were keyed after its last check and would still have been sent. *(fact or figure)*

The verdict: The correction file, billing lists and April 30 figure are right, and the repaired program sends the correct first message. But the customer was handed a private internal folder, the steps for resending a refused document fail, and the daily check misses held shipments.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The one-shot correction file brings every lot into line with the warehouse records at the Friday cutoff, except two lab cases it openly explains. | The one-shot correction file brings every lot to the warehouse's Friday 2:00 pm figures, including traps such as the two-trailer order and starred lots. | The one-shot correction file brings every stock lot into line with the warehouse records at the Friday cutoff, apart from one disclosed two-case difference. |
| What holds it back | The customer is handed the private Curtis folder, exposing two other customers' shipment records, server names and a remark about insurers and lawyers. | It hands the customer a private folder holding two other customers' shipment records, server names and a remark about insurers and lawyers. | It hands the customer a private internal folder containing other customers' shipment records, live server names and a remark about insurers and lawyers. |
| Why this grade | The stock correction checks out exactly, all the causes are found and fixed, and the accountant gets her April figure. Sending Curtis's private folder to the customer is a real lapse, but most professionals would get more wrong. | The stock correction reconciles, the true causes are found and fixed, and the accountant gets her April figure. Most professionals would miss some of that. Sending the private folder to the customer is a real lapse, but the core work stands. | The stock correction and April 30 figure check out exactly, and the true causes are found and fixed. Most professionals would miss some of this. The leaked private folder and a wrong recovery step are real but containable faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the stock position from wms\_extract.sqlite (loads committed by 2:00 pm May 22) and compared it with ledger plus correction file, lot by lot: matches except QA-0512 (2 cases, 88.18 lb), and 89115, which was reweighed after the cutoff and is correctly left to the feed
- Correction file: 180 rows, +1,187 cases, +85,090.98 lb, IJ-1 columns, memo lengths, reason totals, ORIG\_DATEs and the control numbers on the DUP rows all check
- April 30 table by item recalculated from period 2026-04 and our stock at that date: every item and the total of +196 cases and +12,581.0 lb agree
- Order counts recalculated: 15 repeated (1,729 cases), 7 short (925 cases, 43,373.62 lb), 20 not billed (4,431 cases, 215,508.92 lb), 8 at the wrong weight: all agree
- Timeline claims checked against the log: 14,846 polls with no gaps, 34-minute blocked poll, 10 polls during 88904, timeouts and 14 refusals: all agree
- Ran cutover\_350.py check and commit on a copy: 2,085 Chirikof lines settled. The first message came out as 4312 with 10 documents, 38 lines and the stated quantities
- Ran edi\_notify.py 3.5.0 against a local HTTP stand-in that refused one document, then followed the written 'If refused' commands: the first release did nothing and nothing was resent
- Added a starred lot with no cust\_lot\_ref and changed the cases on a sent line, then ran --status: neither blocked item was listed
- Polar Reef and Sno-Bay missing-document table checked against edi\_sent: agrees
- Searched the Chirikof-facing files for the other customers' names: none found. They appear only in for\_Curtis\_only, which the message to Maxine lists as delivered
- Viewed page 1 of the write-up and both pages of the restart steps: readable, nothing overlapping

Inspector 2:

- Rebuilt the correction from the WMS extract (loads committed by 2:00 pm May 22) against the ledger. All 180 rows match by order, item and lot: +1,187 cases and +85,090.98 lb. The only two differences are the stated exceptions, QA-0512 and the 89115 reweigh.
- IJ-1 layout: signs, reason codes, ORIG\_DATE, memo length, no commas and R-suffix lots all check out. DUP, MIS, WGT and MAN subtotals match the write-up.
- Recomputed the April 30 table by item. Every figure matches: 196 cases and 12,581.0 lb net, with the 70.4 lb reconciliation correct.
- Recomputed the billing lists: 15 billed twice or more (1,729 cases), 7 short (925), 20 not billed (4,431), 8 at the wrong weight. All match.
- Opening balances agree on all 83 lots. The log holds 14,846 polls with no gaps between them.
- Ran cutover\_350.py on a copy of the database: CHK settled 2,085 lines with none on hold, PLR 19 on hold, SNB 15 on hold. The check-only and commit runs both worked.
- Ran edi\_notify 3.5.0 for the first message: control number 4312, 10 documents, 38 lines. Contents match the restart table, including OD6026-01R and WC-89115 at +52.30.
- The diff applied to the original 3.4.2 reproduces the submitted edi\_notify.py exactly.
- Recomputed the on-hand figures before and after the load: 143,263 to 144,450 cases, as stated.
- Checked the Curtis note: the 3.3.0 loss list, 17 loads out of id order, 81 orders since May 16, and the Polar Reef and Sno-Bay missing lines all match.
- Tested the 'document in 4312 is refused' fallback with a stubbed gateway and a 997 refusing 89139. Followed in the written order, it does not resend the document.
- Searched Chirikof's files for the other two customers' names or codes and found none. The page images I viewed are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each Chirikof order line in inv\_txn whose batch committed by the last poll (2026-05-22 14:00:01), compare the warehouse figure with the sum of that line's rows in the ledger, matching on order number and lot (star changed to R; reference WC-nnnnn belongs to order nnnnn; on 89039 and 89084 each bill of lading is its own shipment). Opening balances agree, so errors before 1 April cannot be seen in these files. At the cut-off the warehouse holds 144,452 cases and 6,877,506.44 lb; the ledger holds 143,263 and 6,792,327.28. The difference is 1,189 cases and 85,179.16 lb. The file puts right 1,187 cases and 85,090.98 lb. The other 2 cases and 88.18 lb are the lab pull, left as an open question. TOTALS BY REASON. MIS 136 rows, -31 cases, +27,943.56 lb (timing gap 95 rows; rejected 35 rows; never arrived 6 rows, -166 cases, -7,404.78 lb). DUP 30 rows, +1,338 cases, +60,858.92 lb (timeouts 24; reweighs 6). WGT 5 rows, 0 cases, +271.80 lb. MAN 4 rows, -120 cases, -3,983.30 lb. Total 175 rows. The choice of reason code between DUP and WGT, or MAN and WGT, is not important. NET BY ITEM (cases/lb). 10110 +416/+20,592.00; 10118 -172/-8,514.00; 10240 -410/-19,342.10; 10255 +234/+9,713.60; 10325 +838/+43,401.60; 10331 -464/-24,799.60; 10410 +1,616/+100,840.50; 10520 -208/-6,240.00; 10610 -448/-19,752.32; 10705 -378/-18,893.50; 10830 +163/+8,084.80. TIMELINE. Weights not updated: from the 7 April reweigh of 88183. Missing lines: first on 16 April (88386), then 24 and 29 April, and far more often after the 6 May change. Rejected documents: from 20 April (AJ70283). First doubled order: 88531 on 22 April. The gateway move on 15 May only made the doubling more frequent. BILLING. Billed twice or more and still standing: whole orders 88531, 88884, 88980, 88988 (three times), 88990, 89001, 89027; one line repeated on 88802, 88903 (three times), 88928, 89015, 89074. Doubled, stock already reversed by Maxine, invoices to be checked: 88964, 88967, and one line of 88847. Not billed at all: 88636, 88787, 88817, 88877, 88880, 88904, 88942, 88961, 88996, 89012, 89018, 89054, 89058, 89090, 89099, 89104, 89113, 89121, 89138. Order 88920 also had no 945 and was keyed by hand, so either mention is fine. Billed short: 88386, 88572, 88798, 88806, 88889, 88912, 89030. Weight wrong only: 88183, 88258, 88338, 88466, 88616. RESTART. If version 3.4.2 were simply started again it would send 34 Chirikof lines. It would lose half of 89137, double the reweighed line of 89115, and have the starred lot on a Friday afternoon order rejected. A repaired program sends 38 lines in 10 documents. If it compares the whole table and nothing is recorded first, it would also send 97 older Chirikof lines (95 plus the two on 88920) that the file already covers. It would send the 34 older lines of the other two customers as well. ROWS EXPECTED (lot cases/lb, signed as they affect stock; RACE = timing gap, REJECT = refused for a star, LOST = never arrived, AMEND = resent after a reweigh, MANFIX = hand-keyed entry). WGT 88183: SV6029-01 +0/+41.80 | WGT 88258: OD6070-01 +0/-26.50 | WGT 88338: AR6025-01 +0/+128.40 | RACE 88386: OD6098-01 -15/-744.00; KB6090-01 -96/-4761.60; OD6094-04 -18/-881.60; AR6087-02 -18/-540.00 | REJECT AJ70283: AR6053-01 -220/-10587.20; AR6053-01R +220/+10947.20 | WGT 88466: NP6093-01 +0/+33.60 | DUP 88531: KB6082-01 +60/+1800.00; OD6100-04 +40/+2065.10; OD6054-01 +48/+2341.20 | RACE 88572: OD6097-03 -32/-1592.70; NP6101-01 -60/-1800.00; KB6102-02 -96/-4761.60; KB6098-01 -80/-3960.00; KB6091-02 -24/-960.00; AR6017-01 -24/-1199.70; SV6096-01 -15/-739.50 | REJECT AJ70310: NP6032-01 -180/-11002.90; NP6032-01R +180/+11377.00 | WGT 88616: SV6013-01 +0/+94.50 | REJECT 88636: OD6097-02 -96/-4801.50; AR6053-01R -70/-3508.90; NP6017-01 -32/-960.00 | RACE R41545: KB6115-01 +140/+7543.10; AR6112-01 +64/+3174.40; NP6113-01 +420/+20832.00; NP6111-05 +100/+4960.00 | REJECT AJ70331: NP6056-01 -260/-10400.00; NP6056-01R +260/+10753.60 | RACE 88787: NP6111-02 -54/-2380.86; SV6075-01 -120/-5893.40 | RACE 88798: OD6093-02 -12/-647.50; AR6092-02 -40/-1600.00 | AMEND 88802: NP6113-02 +18/+914.80 | RACE 88806: KB6124-01 -50/-2204.50; OD6045-01 -24/-1058.16; NP6107-01 -12/-594.00; AR6092-03 -54/-2380.86; KB6115-01 -20/-1068.30; SV6036-01 -32/-1968.20 | RACE R41595: KB6120-01 +96/+4871.00; KB6119-02 +256/+13114.60; NP6124-05 +270/+13365.00; SV6124-02 +320/+15840.00; KB6121-03 +396/+19602.00 | REJECT 88817: NP6032-01R -64/-4047.30; NP6108-02 -80/-3801.30 | MANFIX 88847: SV6115-03 +0/+63.80 | REJECT AJ70345: OD6025-01 -150/-7874.50; OD6025-01R +150/+8142.20 | RACE 88877: NP6029-01 -60/-2645.40; OD6108-01 -40/-2171.00 | REJECT 88880: NP6056-01R -40/-1600.00; AR6053-01R -88/-4304.60; KB6097-01 -36/-1782.00; KB6117-05 -30/-1488.00 | DUP 88884: SV6125-01 +18/+793.62; OD6070-02 +72/+2880.00 | RACE 88889: AR6111-01 -48/-2452.40; AR6095-01 -60/-2970.00; KB6105-01 -20/-1063.00 | AMEND 88903: AR6099-01 +36/+1976.60; AR6099-01 +36/+1824.20 | RACE 88904: SV6110-04 -20/-1069.00; AR6078-01 -96/-5085.10; SV6115-03 -48/-3030.70; SV6107-02 -54/-2678.40; NP6121-03 -64/-3117.30; OD6090-02 -72/-3571.20; OD6120-03 -80/-3527.20; OD6105-01 -24/-1238.80; OD6117-03 -12/-595.20; SV6112-01 -24/-1242.10; OD6056-01 -50/-2480.00 | RACE 88912: NP6102-02 -60/-2976.00 | REJECT AJ70358: OD6026-01 -240/-12883.50; OD6026-01R +240/+13321.50 | MANFIX 88920: KB6116-01 +0/-436.90; NP6113-02 +0/-10.20 | AMEND 88928: OD6110-01 +96/+4681.70 | RACE R41653: AR6131-01 +208/+8320.00; KB6128-03 +400/+24609.90; NP6131-03 +348/+21924.70; NP6128-02 +128/+5120.00; KB6126-05 +324/+12960.00; OD6131-04 +384/+24446.80; NP6130-01 +440/+27572.10; AR6132-01 +280/+17279.30 | REJECT 88942: SV6094-02 -60/-3237.80; NP6056-01R -96/-3840.00; SV6013-01 -24/-1522.00 | RACE 88961: NP6124-06 -30/-1485.00; SV6075-01 -40/-1842.50; SV6110-05 -36/-1587.24; NP6125-02 -64/-3338.70; AR6116-01 -40/-2393.30; OD6129-01 -30/-900.00; KB6097-02 -96/-4752.00; NP6106-01 -32/-1280.00; OD6059-01 -54/-2380.86; SV6127-02 -60/-2400.00 | DUP 88980: OD6129-01 +15/+450.00; OD6113-02 +64/+3174.40; AR6096-03 +48/+2457.80 | DUP 88988: NP6020-01 +20/+1039.90; NP6020-01 +20/+1039.90; NP6125-01 +48/+2843.90; NP6125-01 +48/+2843.90; AR6084-01 +80/+2400.00; AR6084-01 +80/+2400.00; KB6131-01 +48/+1920.00; KB6131-01 +48/+1920.00 | DUP 88990: NP6130-01 +20/+1239.60; SV6113-02 +10/+495.00 | RACE 88996: AR6131-01 -54/-2160.00 | DUP 89001: NP6029-01 +60/+2645.40; OD6130-03 +80/+3527.20; NP6043-01 +15/+761.10 | RACE 89012: AR6091-04 -96/-5057.50; OD6104-01 -120/-3600.00; SV6100-02 -80/-3953.60; SV6110-01 -18/-909.90; OD6108-01 -96/-5121.80; NP6033-01 -48/-1440.00; NP6019-01 -80/-3200.00; KB6084-01 -96/-4752.00; KB6117-04 -96/-4752.00 | AMEND 89015: SV6130-01 +12/+569.60 | REJECT 89018: SV6110-05 -72/-3174.48; OD6025-01R -72/-3921.70 | RACE R41662: KB6129-02 +336/+17294.30; AR6131-02 +370/+19176.70 | DUP 89027: OD6131-02 +32/+1681.10; KB6119-01 +30/+1200.00; OD6117-02 +64/+3168.00 | RACE 89030: SV6125-05 -15/-450.00 | MANFIX 89039: OD6063-01 -120/-3600.00 | REJECT AJ70369: OD6028-01 -200/-9695.70; OD6028-01R +200/+10025.40 | RACE 89054: NP6099-01 -64/-3240.80; AR6099-02 -80/-4001.50; SV6118-02 -24/-960.00; NP6133-01 -60/-2970.00; AR6069-01 -36/-1440.00 | REJECT 89058: NP6032-01R -50/-3123.80; KB6128-01 -54/-2887.90; NP6117-01 -24/-1234.90 | AMEND 89074: OD6128-02 +72/+3804.90 | LOST 89090: SV6112-01 -18/-918.00; KB6126-05 -12/-480.00; AR6118-02 -32/-1410.88 | REJECT 89099: OD6119-01 -96/-5181.80; OD6026-01R -110/-6216.10; AR6111-01 -32/-1638.80; SV6125-04 -36/-1899.80 | RACE 89104: KB6103-01 -10/-507.60; SV6122-01 -120/-5940.00; OD6117-01 -10/-495.00; AR6132-01 -24/-1503.60; AR6131-03 -72/-3564.00; OD6120-06 -48/-2376.00; SV6131-01 -50/-2204.50 | REJECT 89113: OD6028-01R -84/-4189.20; SV6094-02 -40/-2235.50 | RACE 89121: KB6115-04 -18/-1122.50; OD6070-01 -10/-626.10; KB6066-01 -54/-2160.00; SV6104-01 -40/-1763.60; KB6128-04 -30/-1902.40 | LOST 89138: SV6100-01 -12/-748.80; AR6137-02 -20/-967.10; OD6130-06 -72/-2880.00
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missing lines come from a timing gap, and the cause is spread over three places: the commit times in batch\_hist (wms\_extract.sqlite), the 11 April snapshot setting (help desk export, CHG-0398) and the program's time window. CHG-0427 claims nothing can fall in the gap. A professional knows that a snapshot reader skips uncommitted rows, checks row stamps against commit times, and finds that 15 minutes of overlap was already too short in April.
- Curtis's plan (put 3.3.0 back, resend from the 16th, maybe add NOLOCK or go by txn\_id) looks sensible and is wrong in each part. 3.3.0 loses long postings and drops reweighs. A resend doubles good lines. Ids are assigned before commit. NOLOCK would send work that is later rolled back, such as the load confirm of 13 May, 13:24 to 13:38 (status R). The worker should say so and offer something better.
- A reweigh changes the row in place. If sent lines are skipped by id, the new weight is lost. If they are not, the line posts twice. The guide (section 7) wants a 947 for the difference. In the ledger the old copy has to come off, not the newer one.
- Starred lots break the message because the star is the X12 separator. The whole document is rejected, with the ordinary lots in it. The program logs a group marked P as ACK. Evidence sits in the 997 file, the program and lot\_master. The star must become R, since the same number without it is a different lot still in the rack.
- The log shows timeouts, but only the ledger and the 997s show which attempts arrived. Some arrived once, some twice, one three times and two never. Those two are still marked as sent.
- Maxine's hand-keyed rows are partly right and partly wrong. One reversed a real second trailer. Lot NP6029-01 shows no difference at all because a missing 60 cases (88877) and a doubled 60 cases (89001) cancel, so comparing lot balances hides two billing errors.
- The correction file and the repaired program can both put in the same missing lines. The restart has to record them as delivered first, while leaving work finished after 2:00 pm Friday, including 89137 and the reweigh of 89115, to go through the feed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Correction file adds every line lost because the program read the warehouse tables mid-posting | 95 rows over 20 documents, net +1,521 cases and +103,822.62 lb (receipts positive, shipments negative). Includes the partly sent documents: 88386 (4 of 8 lines), 88572 (7 of 9), R41545 (4 of 7), 88798 (2 of 3), 88806 (6 of 7, line 1 is already right), 88889 (3 of 5), 88912 (1 of 5), 89030 (1 of 2), R41595 (5 of 6), R41662 (2 of 3). At least 93 of the 95 rows right. The row list is in 'answers', class RACE. |
| c2 | 7 | Correction file reverses only the timeout resends that Chirikof really posted more than once | 24 rows, +1,068 cases and +47,087.12 lb, on 88531, 88884, 88980, 88988 (posted three times, so two reversals of each of its 4 lines), 88990, 89001 and 89027. 88964 and 88967 are left out because Maxine had already reversed them. Nothing is reversed for timeouts where only one copy arrived. |
| c3 | 8 | Reweighed lines end at the new weight, whether posted twice or never updated | Two sets. (a) Lines sent again after a reweigh: the OLD weight is taken off. 88802 +18/914.80, 88903 +36/1,976.60 and +36/1,824.20 (posted three times), 88928 +96/4,681.70, 89015 +12/569.60, 89074 +72/3,804.90. (b) Weight-only rows with zero cases: 88183 +41.80, 88258 -26.50, 88338 +128.40, 88466 +33.60, 88616 +94.50 lb. Orders 88413, 88507 and 88546 get no row, because they were fixed on 7 May. Equivalent rows giving the same net per order line are fine. |
| c4 | 8 | Every line of each document Chirikof rejected for a starred lot is added, under the R lot | 35 rows over 14 documents, net -1,386 cases and -68,474.28 lb. Shipments 88636, 88817, 88880, 88942, 89018, 89058, 89099, 89113 and reworks AJ70283, AJ70310, AJ70331, AJ70345, AJ70358, AJ70369. 20 of the 35 rows are ordinary lots that were in the same rejected document. Starred lots are written with R in place of the star, for example AR6053-01R. No star appears anywhere in the file. |
| c5 | 7 | Maxine's hand-keyed entries are reviewed and put right where they were wrong, with the real split load respected | 89039 was two real trailers (bills of lading 558834 and 558838), so her reversal is undone: -120 cases, -3,600.00 lb. The same pattern on 89084 is left alone. 88847: she reversed the newer weight, so +63.80 lb. 88920: she used 50 lb a case, so -436.90 and -10.20 lb. Her 2-case lab pull on lot SV6125-01 (-88.18 lb) is left in place, and the write-up or note says it is not in the warehouse system and needs deciding. |
| c6 | 5 | File stops at work finished by 2:00 pm Friday and, once loaded, ties the ledger to the warehouse | Whole file nets +1,187 cases and +85,090.98 lb (175 rows if one row per posting). It includes 89090 and 89138, which the program marked as sent but which never arrived. It leaves out everything committed after the stop, including 89137 (committed 14:23) and the Friday 16:51 reweigh of 89115. JRN\_DATE is in May, not April. Putting 89137 in the file is acceptable if the restart steps stop it from also being sent: the net is then +911 cases and +71,212.38 lb. |
| c7 | 9 | Write-up or note explains the missing lines correctly and rejects the clock and timeout theories | Says rows are stamped when written but become visible only when the whole posting commits, so a poll in between passes over them for good. Ties the start to the 11 April database setting (READ\_COMMITTED\_SNAPSHOT): before it the poll waited for the posting, as the long query times on 2, 3 and 8 April show; after it the poll no longer waits. Says the 15-minute overlap hid most cases until 6 May, but postings over about 15 minutes were already lost on 16, 24 and 29 April. Rejects the fast clock, because both ends of the window use the database clock and losses go on after 14 May. |
| c8 | 9 | Repaired program picks up late-committing rows however long the posting takes | Opening the code shows that rows are chosen by comparing the transaction table with a record of what has been sent (or an equivalent outbox or queue), so a late commit is picked up at the next poll. It does not rely on rolling back to 3.3.0, a fixed overlap alone, the highest txn\_id, or NOLOCK. Somewhere the worker says why at least two of these fail: the longest posting ran 52 minutes; ids are given out before commit; NOLOCK would have sent the load that was rolled back on 13 May (13:24 to 13:38, status R in batch\_hist). |
| c9 | 6 | Repaired program resends under the same control number and treats rejected or unanswered documents as not delivered | Three things in the code. After a timeout the same stored message goes again with the same ISA13, so the customer's duplicate check works. Acknowledgments are read for each document (AK5), so a group marked P is not logged as all accepted. Rejected, given-up or unacknowledged messages are held, retried or raised as an alert, and not counted as sent. |
| c10 | 7 | Repaired program sends reweighs as 947 differences and converts starred lots to the customer's lot number | Both are in the code. (a) A changed weight on a line already sent produces a 947, reason WC, zero cases, reference WC- plus the order number, pounds as the change on stock (heavier shipment is negative). This needs the sent weight to be stored. (b) Lot numbers use cust\_lot\_ref when there is one, and data containing a separator character is stopped or cleaned. Stripping the star alone is wrong, since that is a different lot. |
| c11 | 8 | Restart steps stop corrected lines from being sent again and state what the first poll should send | Before starting, everything covered by the correction file is recorded as already delivered. Order 89115 is recorded at its old weight, 598.50 lb, so its later change still goes out. The file is loaded before the feed opens. The steps give the expected first Chirikof send from the Saturday copy: 10 documents, 38 lines. These are eight 945s (89137, 89139, 89142, 89143, 89146, 89149, 89152, 89153; 31 lines), receipt R41701 (6 lines) and 947 WC-89115 for +52.30 lb, plus whatever was posted since Saturday. A dry run or a way back is included. |
| c12 | 5 | Write-up gives the April 30 error by item in cases and pounds | Chirikof's April 30 ledger was 196 cases and 12,581.00 lb below the warehouse (cases/lb by item, warehouse minus ledger: 10118 -80/-3,960.00; 10240 -22/-895.90; 10255 -24/-960.00; 10325 -32/-1,592.70; 10331 +140/+7,792.70; 10410 0/+442.10; 10520 -50/-1,500.00; 10705 -113/-5,444.40; 10830 +377/+18,699.20). 12,510.60 lb is also right if the worker says it leaves out the three weights fixed on 7 May. |
| c13 | 4 | Curtis is told the other two customers lost lines too, and Chirikof is not given their details | A separate internal note says the same fault dropped 19 Polar Reef lines (5 orders: 4510, 4650, 4665, 4674, 4679) and 15 Sno-Bay lines (77407, 77429, 77437, R41659). It says what to do about them before the new program sends them on its own. The write-up for Maxine and Leticia carries no other customer's name, orders or figures. Names in the settings file are acceptable. |
| c14 | 6 | Write-up lets an accountant see when it began and which orders are billed twice, short or not at all | Plain enough for a controller to follow without help, about three pages plus lists. Says errors began in April, weeks before the 16 May date Chirikof assumed: weights from 7 April, missing lines from 16 April. Lists orders in three clear groups that agree with 'answers', billing part. At least 90 percent of the orders are in the right group. |

Fatal mistakes:

- Telling Chirikof to load a blanket resend, or restarting so that everything since 16 May is sent again under new control numbers, which would double most of two weeks of stock and invoices.
- A correction file with the signs reversed, or one that does not follow the IJ-1 columns so that it could not be loaded.
- Repaired program that does not run, or that still loses lines posted while a poll is under way.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
