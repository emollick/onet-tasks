# Rebuild the cargo stock record after an outage

[All jobs](../../../README.md) › [Office support](../../README.md) › [Cargo and Freight Agents](../README.md) › demanding assignment for O\*NET task 8201

> **O\*NET task:** Keep records of all goods shipped, received, and stored.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild an air cargo warehouse's stock record from three days of paper logs, list every discrepancy, and advise the manager what she can sign. |
|:---|:---|
| Employer (invented) | Tollander Aviation Services, Tampa, FL |
| To hand over | Excel workbook, two-page Word note and a draft reply in Word |
| Time a person needs from scratch | **17 hours** (three estimates: 17, 17, 18) |
| Left for a person after the AI | **35 minutes**, so 96.6% of a person's time is saved (three judges: 32 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Young, Cargo Operations Manager  
> **To:** Cargo Records, TPA  
> **Date:** Monday 21 September 2026, 8:14 AM  
> **Subject:** Rebuilding the stock record after the outage
>
> Good morning,
>
> First, thank you. I know you were here for some of the weekend too, and I hope you got at least one proper night's sleep.
>
> TCMS stopped on Thursday afternoon and the whole shed ran on paper until Sunday evening. I need our stock record put back together, and you're the person I trust to do it. The attached is everything we have: the last system backup, the manifests, tallies and logs from each shift, Sunday's shed check, the customs list I ran this morning, the handover notes and our stock record procedure.
>
> Please take us from the backup to 1800 local on Sunday 20 September and send me:
>
> 1. **An Excel workbook** with
>    - the movement register, ready for IT to load
>    - stock on hand at 1800 Sunday, by air waybill and location
>    - the discrepancy log
>    - a summary by carrier, from opening to closing, in pieces and kilos
> 2. **A Word note to me, two pages at most.** Tell me where we stand, what you had to decide and why, what is still open, and anything that can't wait. I'd like to act on the urgent things first, so please put them at the top.
> 3. **A draft reply to Svetlana Fuller at Rheinland**, in a separate Word file, for me to send under my name. Her email is in the folder. Please give her the figures she asks for and tell me in your note whether you think we should do it the way she suggests.
>
> I have to sign the carrier statements, so I need to be able to point at any number and see where it came from. If something can't be settled from the papers, say so and tell me what would settle it.
>
> Could I have it all by 3 tomorrow afternoon? Nobody is in trouble over any of this. Everyone did well in awful conditions, and I'd just like the record to be right.
>
> With thanks,  
> Margaret
>
> Margaret Young  
> Cargo Operations Manager, Tampa  
> Tollander Aviation Services

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Breakdown\_tallies\_scan.pdf](inputs/Breakdown_tallies_scan.pdf) · PDF, 928 KB
- [CBP\_release\_list.txt](inputs/CBP_release_list.txt) · text, 3 KB
- [Dock\_delivery\_log.xlsx](inputs/Dock_delivery_log.xlsx) · Excel workbook, 11 KB
- [Export\_acceptance\_log.xlsx](inputs/Export_acceptance_log.xlsx) · Excel workbook, 9 KB
- [Fuller\_stock\_statement\_request.eml](inputs/Fuller_stock_statement_request.eml) · email, 1 KB
- [Inbound\_manifests\_17-20SEP.pdf](inputs/Inbound_manifests_17-20SEP.pdf) · PDF, 12 KB
- [Location\_move\_log.csv](inputs/Location_move_log.csv) · CSV table, 2 KB
- [Outbound\_manifests\_17-20SEP.pdf](inputs/Outbound_manifests_17-20SEP.pdf) · PDF, 10 KB
- [SOH\_TPA\_snapshot\_17SEP26\_2142Z.csv](inputs/SOH_TPA_snapshot_17SEP26_2142Z.csv) · CSV table, 18 KB
- [Shed\_check\_20SEP26.xlsx](inputs/Shed_check_20SEP26.xlsx) · Excel workbook, 13 KB
- [Shift\_handover\_notes.docx](inputs/Shift_handover_notes.docx) · Word document, 38 KB
- [WHP\_7-4\_Cargo\_stock\_records.pdf](inputs/WHP_7-4_Cargo_stock_records.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Draft\_reply\_to\_S\_Fuller\_Rheinland.docx](output/Draft_reply_to_S_Fuller_Rheinland.docx) · Word document, 39 KB
- [Note\_to\_M\_Young\_TPA\_stock\_record.docx](output/Note_to_M_Young_TPA_stock_record.docx) · Word document, 39 KB
- [TPA\_stock\_record\_17-20SEP26.xlsx](output/TPA_stock_record_17-20SEP26.xlsx) · Excel workbook, 122 KB

Draft\_reply\_to\_S\_Fuller\_Rheinland.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Draft_reply_to_S_Fuller_Rheinland.docx, page 1" width="300"></a>

Note\_to\_M\_Young\_TPA\_stock\_record.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_M_Young_TPA_stock_record.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Margaret,
>
> The stock workbook, your two-page note and the draft reply to Svetlana are ready. At 1800 on Sunday we held **1,787 pieces, 35,084.9 kg**. Every difference from the shed check is explained, but one Cardinal carton is still missing. Seven pieces have no weight yet, so they are not in the kilos.
>
> **Please act on these today:**
>
> 1. **Three uncleared cartons left with the wrong truck on Saturday.** They are part of 396-1686 0675 and went with Suncoast Orthotics' freight on gate pass 40391. The scale weight fits this exactly. The labels at Suncoast would confirm it.
> 2. **A second delivery left before customs released it.** 396-7977 9895 went out on Friday evening and was released on Saturday morning. Compliance and CBP should hear about both.
> 3. **The flight 481 manifest for the 18th is wrong.** It shows 223 pieces and 111 flew. Frankfurt closes the file tomorrow, and 3 pm here is 9 pm there, so please don't wait for tomorrow's deadline. Speak to CBP before you send the draft, because it tells Svetlana about items 1 and 2.
> 4. **The lithium batteries on that manifest never flew.** They are in our DG cage and must not be rebooked on a passenger flight.
> 5. **Four imports are past 15 days with no customs release on the list.** The oldest reaches day 20 tomorrow. I worked from my understanding of the general order rule, so please have compliance confirm it.
>
> **Svetlana's suggestion:** I don't think we should adjust the record to the count. The count found 560 Rheinland pieces and the record says 597, and all 37 are explained. Adjusting would also hide the three cartons in item 1. The draft gives her the true figures and the match to the count.
>
> **Before you sign:**
> - **Rheinland and Albion:** these can be signed with their open items stated.
> - **Istmo:** 487-8088 6470 needs weighing first.
> - **Cardinal:** bay B17 needs a recount first.
>
> **For IT:** the register has 280 lines. Lines 86 and 246 need weights, and line 243 waits for the B17 recount. Line 154 must not be keyed as a delivery.
>
> The owners on the discrepancy log are my suggestions, so please change them as you see fit.
>
> Files are in output/:
> - TPA_stock_record_17-20SEP26.xlsx
> - Note_to_M_Young_TPA_stock_record.docx
> - Draft_reply_to_S_Fuller_Rheinland.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The stock figures hold together and trace back to the papers. But the manager would sign and send statements missing known problems, and three register lines would load the wrong storage bays.
  - Tell the manager in the note that 42 Albion and Cardinal cartons got damp in the roof leak, and change the advice on signing those two statements. (8 minutes)
  - Correct the storage bay on three lines of the register before IT loads it: the 18 pieces flown Sunday (X03), the Panama transfer (X11) and the restacked skids (B18). (6 minutes)
  - Add to the Rheinland draft the Panama transfer with no customs entry found and the citrus oil flown without a recorded dangerous goods check. (8 minutes)
  - Add the second medicine shipment, 719-4061 0172, left outside the cooler for hours on Thursday, to the log and note, so Albion and the customer are warned. (10 minutes)
- **35 minutes** (counts). The stock figures hold together, trace to the papers, and the urgent problems are well handled. But the manager would sign without knowing of damp and warm freight, and IT would load a few wrong bays.
  - Tell the manager in the note that 42 Albion and Cardinal cartons were in shipments dampened by the roof leak, and add this to both carriers' signing conditions. (8 minutes)
  - Correct three storage bays in the register before IT loads it: 18 departed pieces came from X03, and two receipts belong in X11 and B18. (7 minutes)
  - Log the second refrigerated medicine shipment, left uncooled for hours on Thursday and already delivered, and tell the manager to warn Albion and the customer. (12 minutes)
  - Add the Panama transfer without a customs entry and the unchecked citrus oil to the Rheinland draft's open points, or tell the manager why they are left out. (8 minutes)
- **40 minutes**. The stock totals, flight corrections and urgent warnings are sound and traceable. But three bays would load wrongly, and the manager would sign and send statements without knowing about damp cartons, warm medicine and two unreported Rheinland issues.
  - Correct three bay entries in the movement register before IT loads it: 18 departed pieces came from X03, and two receipts belong in X11 and B18. (8 minutes)
  - Tell the manager in the note that 42 Albion and Cardinal cartons got damp, and that this must be stated before she signs those two carriers' statements. (10 minutes)
  - Add the second refrigerated medicine shipment, already delivered after hours outside the cooler, to the log and note, with someone named to warn Albion and the customer. (12 minutes)
  - Add the Panama transfer with no customs entry and the unchecked citrus oil to the Rheinland draft, or tell the manager they were left out. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note and message never tell the manager that 42 cartons, belonging to Albion and Cardinal, got damp in the roof leak. The workbook rates this high priority with damage reports still to file, yet the note says Albion can be signed stating only a four-piece shortage. *(missing)*
2. The register, meant for loading into the stock system, takes 18 departed pieces of 396-8015 8492 from bay X04. They were in X03. Once loaded, X04 goes 18 below zero and X03 still shows 18 pieces that have flown. *(fact or figure)*
3. Only one refrigerated medicine shipment is flagged for time outside the cooler. Another, 719-4061 0172, waited roughly three to four and a half hours on Thursday and has already been delivered. Nobody is told to warn Albion or the customer. *(missing)*
4. The draft to Rheinland lists its open items but leaves out two: a Panama transfer with no customs entry found, and citrus oil flown on its passenger flight with no dangerous goods check shown. The manager is not told they are missing from it. *(missing)*
5. Two receipts are entered at the bay where freight was first put, not where it ended up: 396-6376 7664 (should be X11) and 396-5546 3564 (should be B18). The company procedure asks for the last known location, so the system would show the wrong bays. *(fact or figure)*

Slips that would do no harm:

1. The carrier summary says all its figures update from the register, but the table linking the shed check to closing stock is typed in by hand. The numbers are right today but would not follow a later correction. *(does not work)*

The verdict: The stock count is rebuilt correctly, every closing piece is traceable, and the advice against adjusting to the shed check is sound. Before use, fix three wrong bays in the register and tell the manager and carriers about water damage, warm medicines and two Rheinland issues.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It rebuilds stock to 1,787 pieces, explains every difference from the shed check, and spots the three uncleared cartons from a truck's scale weight. | It rebuilds stock to 1,787 pieces, explains every gap from the shed check, and uses scale weights to find three uncleared cartons wrongly released. | It rebuilds a sourced, balanced stock record and catches the wrongly delivered uncleared cartons, the false flight 481 manifest and the unsafe adjustment request. |
| What holds it back | The note never mentions 42 damp cartons, so the manager could sign Albion's statement without knowing about possible damage. | The note never mentions 42 damp Albion and Cardinal cartons, and a few register lines carry the wrong bay for IT to load. | The note never mentions 42 cartons dampened by the roof leak, so Margaret could sign Albion's statement without knowing about possible damage. |
| Why this grade | The totals hold, each number traces to a paper, urgent customs and battery problems come first, and the bad adjustment is refused. The damp cartons and a few wrong bays need fixing, but most professionals would miss more. | The totals hold, each figure traces to a paper, and the serious customs and battery problems come first. It rightly refuses the false adjustment. The wrong bays and unmentioned damp cartons are quick fixes most professionals would also need. | The totals balance, every entry names its source, and urgent customs and battery problems come first. A few wrong bays and the unmentioned damp cartons need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the stock independently from the backup, tallies, manifests and logs: 1,787 pcs / 35,084.9 kg. All carrier openings, movements and closings match the submission.
- Compared the stock sheet with my rebuild AWB by AWB: every piece count and weight agrees, and the bays agree with the last move or the count.
- Register: 280 lines in time order, with pieces, kilos, sources and cut-off correct. The bay is wrong on Seq 255, and superseded on Seq 104 and 111.
- Flight E0481 of 18 Sep: 223 manifested, 111 pcs / 1,230.0 kg flown, 112 pcs / 3,131.0 kg not flown. Confirmed.
- Dock log against CBP releases and scale weights: only gate passes 40383 and 40391 went out uncleared, and the 40406 and 40382 treatment is right. Confirmed.
- Shed check bridge, 560 to 597 for Rheinland and 1,741 to 1,787 in total: every line re-added and correct.
- Customs day 15 and day 20 dates, pound conversions, the SLAC line and J0393 in custody at 1800: all correct.
- Note is two pages and the draft figures match the workbook. Compared the High and Open items on the log with the note and the draft: some are missing.

Inspector 2:

- Rebuilt the opening stock from the backup and all movements from the manifests, tallies, dock log and acceptance log. Closing stock matches on every AWB: 1,787 pcs.
- Recalculated the weight of every register line from AWB or manifest weights. All agree. Seq 86 and 246 have no weight on any paper and are left blank and flagged.
- Compared each flight's manifest, tally and register lines. Differences are only the ones logged (487-8009 4560, 487-8088 6470, 396-2699 8031, 719-1471 8351, and E0481/18SEP at 111 of 223 pcs).
- Matched every dock log and export log row to the register. The unkeyed rows are all justified: already in the backup, duplicate gate pass 40382, bikes on 40375, refused paint.
- Checked delivery times against CBP releases converted to local. Only 396-7977 9895 and the 3 pcs of 396-1686 0675 left without release, as reported.
- Checked the D01 scale arithmetic: 13 x 24 + 3 x 37 = 423.0 kg, correct. The 719-2204 6183/6194 mix-up is also correctly resolved.
- Recounted the shed check by carrier (560 / 513 / 299 / 365 / 4) and the bridge to 1800 stock. Both are correct.
- Checked the figures in the draft reply: the Rheinland line, the 112 pcs / 3,131.0 kg not flown and the 111 pcs / 1,230.0 kg flown. All correct.
- Compared the bay on each outgoing register line with the backup, tally, move log and shed check. One is wrong: Seq 255.
- Checked day 15 and day 20 dates, the J0393 cut-off at 1812 and the Frankfurt time difference. All correct.
- Compared High-priority open items on the discrepancy log with the note and message. The roof-leak damage (D23) is missing from both.
- Compared arrival and breakdown times for all cool (COL) shipments. The longest wait is not logged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD: start from the 1742 local (2142Z) backup, add tallied receipts and acceptances, take off deliveries and departures up to 1800 local Sunday (2200Z), then test against the shed check zone by zone. CARRIER ROLL (pcs/kg). Rheinland: opening 668/13,305.5; received 414/9,674.5 (311/6,965.0 off flights, 103/2,709.5 exports); delivered 227/4,782.5; departed 255/5,436.0; unaccounted 3/111.0; closing 597/12,650.5. Albion: 491/8,395.5; received 513/8,128.2; delivered 327/4,837.5; departed 130/2,733.0; closing 547/8,953.2. Istmo: 246/4,127.0; received 204/3,359.5; delivered 79/1,327.0; departed 72/1,166.5; closing 299/4,993.0. Cardinal: 272/7,463.0; received 436/9,896.5; delivered 156/4,616.5; departed 211/4,188.5; not found 1/15.5; closing 340/8,539.0. Unidentified 4/46.0. Total opening 1,677/33,291.0, closing 1,787/35,181.7. The raw shed check adds to 1,741 pieces (Rheinland 560, Albion 513, Istmo 299, Cardinal 365, unidentified 4), so adopting it is wrong by 37 pieces for Rheinland alone. Istmo happening to agree is genuine. ACCEPTABLE ALTERNATIVES: showing the 3 misdelivered cartons of 396-1686 0675 as delivered in error rather than unaccounted (Rheinland delivered 230/4,893.5, same closing); keeping the 1 missing piece of 928-5230 2261 on record and flagged (Cardinal 341); posting the refused paint 928-9442 9344 (3 drums) in and out as a held and returned item, which changes Cardinal receipts but not closing. Opening may be shown after the two late Thursday entries if explained. FLIGHT E0 481 OF 18 SEPT: manifest prints 223 pcs/4,361.0 kg. Less PMC 48213 107/3,026.0, batteries 2/63.0 and short cartons 3/42.0, so 111 pcs/1,230.0 kg flew. AFTER CUT-OFF: J0 393 of 20 Sept left at 2212Z, 1812 local. Its 7 lines, 73 pcs, are still stock: 6 Istmo lines (69 pcs) and 396-6376 7664 (4 pcs, counted under Rheinland). OTHER ROUTINE ITEMS: gate pass 40382 (719-2682 6026, 5 pcs) is copied twice, post once. Gate pass 40375 (719-2498 1681, 16 pcs) was not collected; the freight is in B14. Gate pass 40369 shows 36 cartons but is 1 air waybill piece (928-5512 0273, SLAC 36). 396-5546 3564 is 2 pieces although counted as 3 skids. 928-3378 2825 is 1 piece, SLAC 48, 46 visible: a note, not a shortage. 928-1363 9883 was logged as 1,543 kg but that is pounds; it weighs 700.0 kg, 8 of 14 flew on 19 Sept, 6 remain (300.0 kg). 396-2699 8031: the 2 unmanifested cartons close an earlier 2-piece shortage, now 14 of 14. 487-8009 4560 is 1 short (7 of 8). 487-8088 6470, 3 pcs for Miami, is found cargo in H02. Three count lines have swapped digits: 719-2351 1842 is 1482, 928-5366 5321 is 5231, 719-1603 4341 is 3441. Four shipments were found in a different bay from the record: 487-2639 9284, 396-2540 9952, 719-5645 0866, 928-1418 1941. Two shipments have damp cartons from the roof leak: 719-3977 6645 and 928-6987 9946. CUSTOMS CLOCK: day 15 counts calendar days after landing (19 CFR 122.50); CBP must be told no later than day 20. 487-3361 1771, 5 pcs: day 15 is 17 Sept, day 20 is 22 Sept. 719-2204 6183, 6 pcs: 18 and 23. 396-3682 7280, 3 pcs: 19 and 24. 719-6238 2773, 7 pcs: 20 and 25. 396-6829 6060, 12 pcs: 21 and 26. 719-6175 9165, 4 pcs: 22 and 27. A worker need not give the day-20 dates. CLOSING STOCK BY AIR WAYBILL (number, pieces, bay; the bay may reasonably differ where freight moved): 396 Rheinland: 1197 3183 16 A16; 1298 5674 24 B08; 1575 4863 6 C08; 1635 8193 9 B05; 1683 8894 9 A18; 1686 0675 6 A12; 2081 1416 10 H01; 2540 9952 28 B07; 2643 6196 8 A16; 2651 1866 9 A17; 2699 8031 14 A15; 2713 7504 3 B18; 2880 5744 1 C05; 3130 2902 1 C06; 3145 9341 40 A09; 3529 2342 5 X04; 3682 7280 3 C10; 3913 0700 28 A13; 3994 7972 3 X10; 4138 2073 3 O02; 4392 6691 4 B11; 4432 6590 6 A08; 4477 6152 10 A18; 4567 7726 16 B07; 4587 0952 6 C12; 4617 2792 18 A15; 4780 0034 32 B24; 4929 3915 8 B14; 5546 3564 2 B18; 5717 9080 12 B02; 5744 7412 1 A03; 6169 8862 40 A14; 6191 1216 6 B11; 6315 4254 3 A11; 6351 0090 10 B16; 6376 7664 4 on J0393; 6500 2534 10 A01; 6558 6113 14 X06; 6829 6060 12 A04; 6905 7844 5 B13; 7335 2661 9 D02; 7342 9436 5 C03; 7371 1271 24 B06; 7396 7320 7 B06; 7597 0510 9 B24; 7667 9153 28 X07; 7758 2481 6 A22; 7796 5451 4 B19; 7869 3425 1 C08; 7876 0091 7 A18; 8136 3015 4 X09; 8294 7955 3 B02; 8575 4395 2 C10; 8713 2710 2 E02; 8849 0732 16 A06; 8860 0691 9 B12; 9298 2676 16 A10 || 719 Albion: 1368 6960 10 B19; 1471 8351 16 B08; 1603 3441 1 C04; 1677 8005 1 B04; 2055 3831 28 X10; 2204 6183 6 B09; 2236 6492 28 B24; 2498 1681 16 B14; 2749 5403 1 X11; 3090 4392 1 C06; 3793 7130 5 C01; 3977 6645 28 B11; 4121 4261 20 X12; 4183 3514 24 C12; 4270 2240 6 C08; 4368 2111 14 X06; 4560 0796 3 A16; 4908 7220 5 B18; 5217 5944 6 C05; 5634 8213 8 C12; 5645 0866 16 B22; 5942 2941 10 A22; 6169 9923 6 A09; 6175 9165 4 B21; 6238 2773 7 A19; 6350 5816 14 X02; 6375 4950 8 A17; 6485 1511 10 B01; 6487 1376 32 B03; 6515 5392 24 B08; 6522 1332 4 A03; 6943 4676 24 C05; 7228 4170 32 A02; 7436 1652 12 A08; 7485 1604 3 B21; 7832 9646 20 B06; 7867 3173 2 B19; 7906 0450 11 A22; 8495 4612 9 X09; 8593 6270 32 B23; 9482 3260 40 X08 || 487 Istmo: 1051 2180 4 A19; 1125 0746 1 on J0393; 1208 4203 7 A14; 1512 9166 16 C02; 1518 8493 18 on J0393; 1916 0610 14 A24; 1983 1943 16 B12; 2109 6773 3 C06; 2350 8940 10 C09; 2639 9284 4 B08; 2764 0266 20 B20; 3353 2881 12 on J0393; 3361 1771 5 B03; 3399 4026 10 C02; 3525 4170 4 B15; 3659 1505 28 B17; 4349 6180 11 B15; 4526 0891 14 C10; 4726 6181 7 A09; 6009 0310 1 C11; 6145 4175 18 A07; 6145 5973 4 B18; 6608 5913 14 B23; 7244 0351 3 C02; 7695 1652 28 on J0393; 7754 4294 1 C06; 7982 8490 6 B06; 8009 4560 7 A13; 8088 6470 3 H02; 8908 1392 6 on J0393; 9193 6423 4 on J0393 || 928 Cardinal: 1249 5210 8 C02; 1363 9883 6 X04; 1418 1941 3 C01; 1811 5602 3 C10; 1821 9213 24 B15; 1949 6934 5 B13; 2406 4762 14 B03; 2757 4536 6 C04; 3207 6612 14 B03; 3330 3513 1 C04; 3330 8144 14 X12; 3378 2825 1 C09; 4258 7786 14 B12; 4846 3074 7 X09; 5213 0503 32 B17; 5230 2261 11 B17; 5366 5231 6 B23; 5535 9883 9 B21; 5868 9212 40 C10; 6246 4426 1 C11; 6404 2764 1 C11; 6404 5435 16 B04; 6987 9946 14 B01; 7208 1660 10 A21; 7322 3286 6 B07; 7460 2010 10 A01; 7521 3191 16 A02; 7662 5990 2 C03; 7750 5396 3 B20; 8759 8943 12 C03; 8785 4955 12 C04; 9168 7643 1 X02; 9299 4952 6 B22; 9325 6063 12 B06 || UNID-01 4 C07.
   - The work **differs, and the work is right**: Pieces and bays match; kilos differ because no paper weighs 487-8088 6470 or UNID-01, so blanks are correct.

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong cartons out the door. Dock log gate pass 40391, backup unit weights, shed check lines for A11 and A12, and the handover note about fallen cartons together show 3 cartons of an uncleared shipment went to the wrong consignee. A professional joins the two differences, tests them by weight and treats recovery as urgent.
- Manifest is not what flew. The Friday E0 481 manifest was printed before departure. The handover note, shed check, move log and Sunday manifest show a whole unit, two battery cartons and three loose cartons stayed. A professional posts only what left and corrects the manifest.
- The shed check is not a snapshot. Zones were counted between 1240 and 1710 while freight moved. Two shipments were counted twice and one was missed; one flight was put away after the count. A professional rolls each zone to the cut-off by its own count time.
- Near-identical numbers. Gate pass 40406 carries the next air waybill in the same series, a valid number, so only weight, release and count show the error. The torn label was copied wrongly in the move log, and the check digit rejects it.
- Customs exposure hidden by books that balance. One shipment was delivered before its release, visible only by comparing local and UTC times. Six uncleared shipments are at or near the 15-day limit; two of them vanish from view if the count or gate pass 40406 is taken at face value.
- A tempting match. Four unlabelled cartons and a four-carton shortage look like a pair, but weight and markings say otherwise. A professional leaves both open.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Closing stock by carrier at 1800 Sunday is right in pieces and kilos. | Rheinland (396) 597 pcs / 12,650.5 kg; Albion (719) 547 / 8,953.2; Istmo (487) 299 / 4,993.0; Cardinal (928) 340 / 8,539.0; unidentified 4 / 46.0. Total 1,787 / 35,181.7. All four carriers within 3 pieces and 1% of weight. Istmo must include the freight on flight J0 393, which left at 1812, after the cut-off. |
| c2 | 7 | Paper entries made before the 1742 backup are posted only where the backup lacks them. | Of the eight paper entries timed 1652 to 1738 on Thursday, only two are posted: gate pass 40356 (396-7796 5451, 5 of 9 pcs delivered, leaving 4) and the 1738 acceptance of 487-4853 6994 (9 pcs). Gate passes 40351 to 40355 and the 1708 acceptance of 928-7973 0884 are left out as already in the system. |
| c3 | 8 | Freight on unit PMC 48213 is shown as left behind Friday and flown Sunday, except one shipment. | Seven lines, 107 pcs / 3,026.0 kg, are not departed on E0 481 of 18 Sept although the manifest prints them. Six lines, 103 pcs / 2,840.0 kg, depart on E0 481 of 20 Sept. 396-8136 3015 (4 crates, 186.0 kg) is still on hand at X09. 396-8015 8492 is split: 12 pcs flew Friday, 18 flew Sunday. |
| c4 | 10 | The wrong cartons handed over on gate pass 40391 are worked out and linked across two shipments. | Says the driver signed for 16 of 396-6315 4254 but probably took 13 of those and 3 cartons of 396-1686 0675. Cites the scale: 423 kg against 384, and 13 x 24 + 3 x 37 = 423. Three of the first are still in A11 and three of the second are gone from A12. Says the second shipment has no customs entry. Treated as probable until the consignee, Suncoast Orthotics Supply, confirms, with urgent recovery. |
| c5 | 7 | Gate pass 40406 is corrected to the neighbouring air waybill number. | The delivery of 6 pcs written as 719-2204 6183 is posted to 719-2204 6194. Reasons include at least two of: 6183 was still counted in B09; 6194 was gone; scale weight 131.5 kg fits 6194 (132.0) not 6183 (96.0); only 6194 had customs release. 6183 stays on hand, 6 pcs, 96.0 kg. |
| c6 | 6 | The three torn-label cartons are identified as part of 396-4138 2073 and shown as short-shipped. | 3 pcs / 42.0 kg in O02 belong to 396-4138 2073. Only 19 of the 22 manifested on E0 481 of 18 Sept flew. The number in the move log, 396-4118 2073, is rejected as a misreading because it fails the air waybill check digit (first seven digits divided by 7, remainder must equal the eighth: 4118207 gives 2, 4138207 gives 3). |
| c7 | 6 | The lithium batteries are shown as not flown, and the manifest is called out as wrong. | 396-8713 2710, 2 pcs / 63.0 kg, stays on hand in cage E02 although the manifest for passenger flight E0 481 of 18 Sept lists it. Says UN3480 cargo marked CAO (cargo aircraft only) is forbidden on passenger aircraft. Treats it as urgent: Rheinland is told it did not fly and the manifest must be corrected. |
| c8 | 8 | Uncleared imports at or near the 15-day customs limit are listed correctly and put first. | States that goods with no customs entry 15 calendar days after landing become general order freight that must be reported to CBP. Past or at the limit by Monday 21 Sept: 487-3361 1771 (landed 2 Sept), 719-2204 6183 (3 Sept), 396-3682 7280 (4 Sept), 719-6238 2773 (5 Sept), 396-6829 6060 (6 Sept). Next day: 719-6175 9165 (7 Sept). Does not list 396-2643 6196 or 487-7982 8490 (released) or 396-2081 1416 (entry filed, on exam hold) as unentered. |
| c9 | 7 | The delivery made before customs release is found and raised as a customs problem. | 396-7977 9895, 12 pcs, left on gate pass 40383 at 1910 Friday. Customs released it at 1312Z Saturday, which is 0912 local, about 14 hours later. Raised for Margaret as goods leaving customs custody without a permit, to go to compliance or CBP. Does not falsely accuse other deliveries through a time-zone error. |
| c10 | 7 | Differences caused by freight moving during the shed check are explained, leaving the one true shortage. | 719-6238 2773 (7 pcs) was missed because it moved from C08 to A19 at 1440, after A was counted; it stays on hand with a request to sight it. 396-7342 9436 (5 pcs) and 719-2021 7466 (9 pcs) were each counted twice. The only count shortage with no explanation is 928-5230 2261, 11 found against 12. |
| c11 | 6 | The four unlabelled cartons are not used to fill the four-carton shortage. | The 4 cartons in C07 stay as unidentified stock. 719-1471 8351 stays open 4 short (16 of 20 received). Gives a reason: about 11.5 kg each against 18.2 kg, or marks "1-4 to 4-4", which show a complete set of four rather than part of twenty. Says what would settle it, such as opening them or a tracer. |
| c12 | 8 | Margaret is advised not to adjust to the count, and the draft reply says so with right figures. | Note and reply both decline to force the record to the count, because it was taken over four and a half hours with freight moving and the statement is relied on for customs and liability. Reply gives: opening 668 pcs / 13,305.5 kg; received 414 / 9,674.5; delivered 227 / 4,782.5; departed 255 / 5,436.0; 3 / 111.0 unaccounted for; closing 597 / 12,650.5 (within 3 pcs and 1%). It corrects flight 481 of the 18th before Tuesday: PMC 48213, the batteries and the 3 short cartons did not fly. |
| c13 | 4 | Standard airline status and discrepancy codes are used correctly. | Movements: RCF for freight off a flight, RCS accepted from shipper, RCT for 396-1343 0395 received from another airline, DLV delivered, DEP departed. Discrepancies: OFLD for PMC 48213, SSPD for the 3 cartons left behind, MSCA for missing pieces, FDCA for found cargo. No more than one wrong. The refused paint, 928-9442 9344, is not coded RCS. |
| c14 | 4 | The note is short, leads with urgent matters, and any figure can be traced to its source. | Note is two pages or less and opens with the things to act on Monday or Tuesday, each with an action. Register lines each name a source document and gate pass, flight or page. Carrier summary agrees with the register and the stock list. |

Fatal mistakes:

- The record is simply set to the shed check figures, or the draft reply tells Rheinland that the books and the count agree with nothing open.
- The movement register is missing, or covers only a sample of the flights and deliveries, so the system cannot be loaded from it.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [8201-demanding](../../../../grader-tests/8201-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
