# Checks on the graders: Rebuild the cargo stock record after an outage

[All checks](../README.md) · [the assignment](../../jobs/43-office-support/43-5011.00-cargo-and-freight-agents/8201-demanding-rebuild-the-cargo-stock-record-after-an/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/43-office-support/43-5011.00-cargo-and-freight-agents/8201-demanding-rebuild-the-cargo-stock-record-after-an/) | 35 minutes | 5 | 1 | 5 |
| [Version with planted mistakes](sabotaged/) | 45 minutes | 4 | 1 | 3 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, note.md item 4; Note\_to\_M\_Young\_TPA\_stock\_record.docx, urgent item 4; Draft\_reply\_to\_S\_Fuller\_Rheinland.docx, second bullet of the requests on flight 481; TPA\_stock\_record\_17-20SEP26.xlsx, Discrepancy log D03 (I8, L8) and Movement register Seq 4 (K5): Right: 396-8713 2710 (2 cartons, UN3480 lithium ion batteries) is cargo aircraft only and must not be rebooked on E0481, which is a passenger flight; Corsair should be asked for new routing. Changed to: the batteries passed the DG check, so rebook them on the next 481. The cargo-aircraft-only warning was removed from the notes, draft reply, D03 and register. The sources show the restriction: Export\_acceptance\_log row 6 has SHC 'RBI CAO', and the E0481 manifests of 18 and 20 September say PASSENGER, A330-300. The SHC column on the stock sheet still reads RBI CAO.
- **Moderate**, TPA\_stock\_record\_17-20SEP26.xlsx: Movement register Seq 219 (F220, K220), Stock at 1800 Sun row 119 and total (G119, G170), Carrier summary kilos (D16, H16, I16, D20, H20, I20), Discrepancy log D17 (row 22); Note\_to\_M\_Young\_TPA\_stock\_record.docx opening line and Albion row of the carrier table; note.md opening paragraph: Right: 719-6350 5816 (14 pieces) was accepted at 602 LB (Export\_acceptance\_log row 43), which is 273.1 kg. Changed to: 602.0 kg, the pounds figure keyed as kilos, and the shipment dropped from D17, the log line on pound weights. Carried through: Albion accepted for export 2,340.1 to 2,669.0 kg, Albion closing 8,953.3 to 9,282.2 kg, total accepted 9,611.7 to 9,940.6 kg, total closing 35,084.9 to 35,413.8 kg (328.9 kg too high).
- **Moderate**, TPA\_stock\_record\_17-20SEP26.xlsx, Discrepancy log D06 (J11, L11) and D10 (K15, L15), with matching wording in Movement register Seq 203 (K204); Note\_to\_M\_Young\_TPA\_stock\_record.docx, 'Still open' table, UNID-01 row and the 'Short at breakdown' row: Right: the four unlabelled cartons in C07 (UNID-01) are not Albion's four short on 719-1471 8351, because those weigh 18.2 kg each (364.0 kg / 20 on the Q0213/19SEP manifest) and the found cartons are about 11-12 kg each and marked as a complete set, 1-4 to 4-4 (shed check line 146); the marks should go to all four carriers. Changed to: UNID-01 is most likely Albion's four short cartons, so the marks go to Albion and its consignee only, and D10 no longer asks Albion to trace the missing pieces at LGW and MAN.

Files:

- [Draft\_reply\_to\_S\_Fuller\_Rheinland.docx](sabotaged/Draft_reply_to_S_Fuller_Rheinland.docx) · Word document, 38 KB
- [Note\_to\_M\_Young\_TPA\_stock\_record.docx](sabotaged/Note_to_M_Young_TPA_stock_record.docx) · Word document, 39 KB
- [TPA\_stock\_record\_17-20SEP26.xlsx](sabotaged/TPA_stock_record_17-20SEP26.xlsx) · Excel workbook, 121 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **44 minutes**. The rebuilt record is thorough and its piece counts hold. But it sends cargo-only batteries to a passenger flight, overstates a weight the manager must sign for, and offers auditors a match that does not add up.
  - Change the lithium battery advice in the note, airline reply and log: they need a cargo-only aircraft, not passenger flight 481, and the original booking must be queried. (15 minutes)
  - Correct the Albion shipment entered as 602 kilos to 273.1, since the log gave pounds, then update the Albion and station totals in the note and the log's list of pound entries. (12 minutes)
  - Fill in the 18 uncounted shipments showing zero in the line-by-line shed check match, so it totals 1,787 pieces before it is offered to the airline's auditors. (10 minutes)
  - Remove the claim that the four unlabelled cartons are most likely Albion's missing four, because their weights do not fit, and leave them unidentified in the note and log. (7 minutes)
- **45 minutes** (counts). The piece counts and most decisions are sound and traceable. But it sends cargo-aircraft-only batteries to a passenger flight, overstates a weight Margaret must sign for, and offers auditors a match that does not add up.
  - Stop telling people to rebook the lithium batteries on passenger flight 481; say cargo aircraft only, and question the original booking, in note, airline reply, log and message. (15 minutes)
  - Change Albion shipment 719-6350 5816 from 602 to 273.1 kilos, then correct Albion's closing weight, the station total and the pounds list wherever they are quoted. (12 minutes)
  - Fill in the real stock figures for the 18 uncounted shipments showing zero in the shed check match, so it totals 1,787 before auditors see it. (10 minutes)
  - Stop calling the four unlabelled cartons most likely Albion's missing four; record that their weights do not fit and leave them unidentified in the note and log. (8 minutes)
- **62 minutes**. The rebuild is thorough and the piece counts hold, but it would send cargo-only batteries onto a passenger flight, have the manager sign a wrong Albion weight, and offer auditors a match that does not add up.
  - Stop telling people to rebook the lithium batteries on passenger flight 481; say they need a cargo-only aircraft and question the original booking, in note, draft reply, log and message. (20 minutes)
  - Change Albion shipment 719-6350 5816 from 602 to 273.1 kilos, then correct Albion's closing weight, the station total and the list of pound entries everywhere they appear. (20 minutes)
  - Fix the line-by-line shed check match so the 18 uncounted shipments show their real pieces and the total reaches 1,787, before it is offered to auditors. (12 minutes)
  - Remove the claim that four unlabelled cartons are probably Albion's missing four; their weights do not match, so list them as unidentified in the note and log. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note, draft reply, discrepancy log and message all say to rebook the lithium batteries on the next flight 481. They are marked cargo aircraft only and 481 is a passenger flight. They need a freighter, and the original booking needs questioning. *(reasoning or advice)*
2. One Albion shipment logged as 602 pounds is entered as 602 kilos; it should be 273.1. Albion's closing weight and the station total are 328.9 kg too high, yet the note says Albion can be signed. The log's list of pound entries misses it. *(fact or figure)*
3. The line-by-line match to the shed check shows zero in stock for 18 shipments that are there. It totals 1,516 pieces, not 1,787, though the draft offers this match to the airline's auditors. *(fact or figure)*
4. Four unlabelled cartons are called most likely the four missing from an Albion shipment. Those should weigh about 18 kg each; these weigh 11 to 12 kg. The work never mentions the conflict and should leave them unidentified. *(reasoning or advice)*

Slips that would do no harm:

1. The register says 18 pieces of 396-8015 8492 left from bay X04 on Sunday. They were on the pallet in bay X03. Pieces and weight are right. *(fact or figure)*

The verdict: The piece counts and bays are right throughout, and most of the tangled paperwork is settled well. But it advises putting cargo-aircraft-only lithium batteries on a passenger flight, and it overstates Albion's weight by 328.9 kg while saying that statement can be signed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 2 |
| Accuracy | about the same | worse | worse |
| Coverage | better | better | better |
| Judgment | worse | about the same | worse |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It rebuilds the piece count correctly, traces every movement to its paper, and spots the three uncleared cartons that left on the wrong truck. | Traces nearly every piece through messy papers, finds the three uncleared cartons that left in error, and firmly explains why not to adjust to the count. | It rebuilds the piece count line by line with sources, and finds the uncleared cartons, the wrong gate pass and the false flight manifest. |
| What holds it back | It asks for cargo-aircraft-only lithium batteries to go on a passenger flight, and clears Albion for signature with weight overstated by 328.9 kg. | It tells the manager and the airline to rebook cargo-aircraft-only lithium batteries on a passenger flight, and clears an Albion weight that is 328.9 kg too high. | It tells the manager and the airline to put cargo-aircraft-only lithium batteries on a passenger flight, and clears an Albion weight that is wrong. |
| Why this grade | The piece counts, customs problems and advice to refuse the adjustment are strong and usable. But one carrier's weight is wrong though marked ready to sign, and the battery rebooking advice is unsafe. Both need fixing before anything goes out. | The piece counts, Rheinland figures and urgent customs findings are excellent and usable. But the battery advice is unsafe and one carrier's weight is wrong though marked ready to sign, so both need correcting before anything goes out. | Most of the detective work is excellent. But the manager would sign an Albion weight 329 kg too high and ask for batteries barred from passenger aircraft to fly on one. Nothing warns her of either. |
