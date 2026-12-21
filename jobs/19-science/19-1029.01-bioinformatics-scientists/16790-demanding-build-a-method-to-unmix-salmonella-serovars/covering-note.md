Denise,

I've built the new method, run it on TF-26-04, and written the workbook and the four-page note. Under section 6 the answer for Rachel is **go**.

| Endpoint (New minus Standard) | Difference, log10 | 95% interval |
|---|---|---|
| Infantis | −0.06 | −0.31 to 0.19 |
| Total Salmonella | −1.43 | −1.63 to −1.22 |

- **Infantis:** New did not raise it. It is in all 16 houses on both programs. Kentucky fell about 40-fold, so Infantis is now a bigger share of much less Salmonella, and the picks started finding it.
- **Typhimurium:** both culture picks came from pools where the only Typhimurium we see is the Corvane vaccine strain. The field strain is in one New house (Beasley H1) and one Standard house (Magee East H6). Ruth should confirm the two colonies before a customer hears this.

**Please don't let this wait: Tullos.** A group D Salmonella that isn't in our library is in all 12 Tullos pools, both houses. The two referred colonies (O:9, H antigens not resolved) came from pools that hold it, and the records note down hens from a neighboring pasture. Fowl typhoid or pullorum is a possibility, not a finding, and both are reportable. Kavita should call the reference lab today. I'd hold phase 2 chicks from Tullos until it is named.

**How well it does**
- On mock mixes scored without using their own data, 95% of the intervals held the true share.
- There were no false calls in 80 control and empty wells.
- All 12 blinds are committed, so Ruth can open the sheet. BL05 and BL07 hold the Tullos organism, so her sheet may name it.

**Calls I made**
- **Pools with no Infantis call:** the protocol left this open, so I used half of each pool's detection limit. It affects six pools, all Standard. I set this after seeing the data, so the note shows the alternatives. The answer moves from "go" to "sponsor decides" only if those pools are set below about 1/66 of the limit. Patricia will likely press on this.
- **Infantis at 0.5%:** six pools can't support a call that low, mostly because of low DNA. They are listed in the note.
- **Broth, not ceca:** shares come from enriched broth. Growth bias would have to differ twofold between the programs to threaten the "go".

**August plates:** add `--calibration TF-26-04_SeroSeq_results.xlsx` to the command, and no code changes are needed. The full command is at the top of the script. I tested this by calibrating on plate 3 alone and running plates 1 and 2 as a new batch, and the Infantis result was the same.

Files are in output/:
- seroseq_share.py
- TF-26-04_SeroSeq_results.xlsx
- TF-26-04_SeroSeq_note.docx
