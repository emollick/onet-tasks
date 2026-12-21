Walter, all three are done: HS-014 Rev D (7 pages), the loss workbook with live formulas, and your memo (2 pages). Omar's and Keith's answers are in the memo.

**What they say**
- **Rev F at Gen4: no, as built.** In J9, 22 of 32 pairs are over the loss budget at 85 C, the worst by 5 dB. J12 fits with about half a dB left.
- **Omar's run:** it was J12 on a cool bench, and it logged 9 corrected errors. J9 was never run.
- **Gen5:** it takes a new board, not a rework.
- **SX-8:** design J9 for Gen4 x16 and leave J12 at Gen3. That carries Keith's 17 GB/s at about 60% load on our current laminate, if the longest J9 pair comes down from 12.4 to 11.0 in.
- **Gen6 for the 2028 card: no.** The new module stops at Gen5. The card should still run in J9 at Gen4.
- **Rev C's layer rule was backwards.** It sent us to L3, which leaves an 81 mil dead-end in every via. Rev D moves 16 and 32 GT/s pairs to L12.
- **Susan's laminate comparison changes.** With the connectors and the glass-weave effect taken out, the low-loss laminate is 36% better at 16 GHz, not 9%.

**Check before you sign Rev D**
- **Limits from outside the folder:** the end-to-end loss limits (22, 28 and 36 dB), the Gen4 and Gen5 clock limits and the capacitor range are widely published figures. Someone with a PCI-SIG copy needs to confirm them. J9 fails unless the Gen4 limit is above 33 dB, but 1 dB would flip J12.
- **My judgment calls:** the 1 dB guard band, the clean-via and capacitor-site losses, and the wider pair spacing. They are marked in the files.
- **Low-loss laminate when hot:** this is an estimate, because Susan had no chamber time for it.
- **Capacitors:** the 0.1 uF parts on rev F are below the published range even at Gen3. I'd change them at the next build, not recall boards.

**Questions for Keith before Ruth starts Friday**
1. Is the new accelerator card x16? If it is x8, Gen4 is too slow and SX-8 becomes a Gen5 board.
2. Where do the cameras plug in? 17 GB/s cannot come in through J12 if J12 stays as it is.

I left the author, "From" and approval lines blank for you.

Files are in output/:
- HS-014_RevD_PCIe_rules.docx
- PCIe_loss_budget_workbook.xlsx
- Memo_PCIe_Gen4_Gen5_SX-7_SX-8.docx
