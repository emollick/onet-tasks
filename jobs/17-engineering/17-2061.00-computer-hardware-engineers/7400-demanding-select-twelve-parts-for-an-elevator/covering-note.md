Karen,

All twelve parts are picked. The selection record (Excel) and the Change Board memo (Word, two pages, dated Monday July 13) are ready.

**Cost:** The twelve parts come to **$150.76 per board, $4.76 over the $146.00 ceiling**. Every Class 1 requirement is met on paper, and cost is the only limit missed. The memo asks Rebecca to sign a cost deviation, about $29,600 over the program.

The other option she could sign is 4 GB memory at $137.36. I recommend against it: it leaves software 3.5 GB, the spec asks for 4.0, and software already peaks at 3.3.

**Dates that can't slip**
- **Monday, July 13 (July 17 at the latest):** Wanda orders the 40 pilot processors from the factory. The order must say date code 2628 or later. The maker changed the lid height in June, and the older parts would crush the heat pad. The distributor's stock is probably the old version.
- **August 3:** The production memory order goes out, after Rebecca signs. It has a 26-week lead time. The pilot boards use a discontinued Hanseo part as a stand-in.
- **August 28:** Adam releases the layout files so the pilot boards can be ordered.

**Joe's list**
- **Heavy gold connector:** No. His log points to tin rubbing on gold, so we go back to the GC-5 tin header.
- **Coating:** Yes, but acrylic. His resistor failures look like sulfur, not water, and silicone could foul the relays on RIO-4.
- **Hold-up caps:** Longer-life ones, because the biggest don't fit.
- **Harness:** It stays as it is.

**Please check**
- The laminate limits come from my knowledge of IPC-4101, because the standard isn't in the folder. Check them against your controlled copy.
- The silicone and relay concern is engineering judgment. The log shows no such failure.
- The clock chip, heat pad and finish each have one source and no published supply date. Wanda should get those in writing.
- The processor's speed margin is 14 ms, measured on a cool bench. Mei should rerun the test hot on the pilot.
- The 40 pilot board serials are blank in the record until they're assigned.

The other assumptions are on the workbook's Assumptions sheet.

Files are in output/:
- GCB-7_selection_record.xlsx
- GC-7_Change_Board_memo.docx
