mallocate 4.8.0, the June files and the release note are finished. The June charges come to $39,516.06, which equals the three utility bills. Run on the May readings, 4.8.0 returns both issued files byte for byte.

**Needs attention before Friday**
- **Two Harkness Mill meters appear crossed.** The changeout log puts M400 26119 on Loaf & Ladle Bakery and 26120 on Studio Varga Architects, but the readings show the reverse. I billed by the readings. If the log is right, $194.61 moves from the architects to the bakery, and no other account changes. Tariq, please check HM-2A and HM-2B on site. If you can't get there by Friday, I would issue the statements as they are.
- **One June demand must be marked as estimated.** Ellery Photo & Film Stage's readings for the peak were lost. The allocation file has a new last column that flags this.

**T-231:** Kiln Street's May demand charge should have been $439.86, not $1,790.06. There were two causes:
- The program put 1¾ hours of energy, from a gap in the logger readings, into one 15-minute interval.
- It also read the utility's daylight-time peak as standard time.

The note has an answer for Ms. Crawford that can be sent as written.

**The clock error goes beyond T-231.** It affected May demand charges at all three buildings, and April's as well. The June figures are correct. Exhibit C requires a report to each owner, and adjustments reach back only twelve months from that report. The note gives the May amounts for all 21 accounts. Earlier months need readings I was not given.

**Other points**
- **Fairmount Offset:** its new meter was programmed at half the correct ratio until June 4, and the June figures correct this.
- **Arkwright Cabinet Shop:** the log lists 100:5 CTs. I kept 200:5, because only that agrees with the main meter. Tariq, please confirm.
- **Run time:** June ran in 6 seconds or less on my machine. I have not timed it on the billing workstation.
- **File date:** the June LeaseLedger file is dated June 16. A rerun takes the date it is run.
- **July run:** each meter change must first be added to `conf/changeouts.csv`, or the run stops and names the point.

Files are in output/:
- mallocate-4.8.0.zip
- alloc_2026-06.csv
- LEDGER_2026-06.txt
- release_note_4.8.0.docx
