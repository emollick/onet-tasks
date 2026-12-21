I've charted and coded RCV210 and run it on the 06/09 file. It ended with return code 4 and the counts are in balance.

**For Edward to tie to**

| Item | 06/09 run |
|---|---|
| Records read | 176 |
| Superseded / voided / rejected | 12 / 3 / 11 |
| Accepted tickets, same as settlement records | 150 |
| Net lb | 6,884,720 |
| Clean lb | 6,458,041 |
| Net pay | $371,461.34 |

- **Overage:** Two contracts filled during the day and had a load split: 26-0111 on ticket 2031904 and 26-0160 on ticket 1048250. Contract 26-0126 was already full, so it is all overage.
- **My checks:** I recomputed every ticket with separate code, and all 150 settlement records and the trailer matched. The register foots. I also tested a rain day, short files and bad inputs.

**Rejected tickets to look at now**
- **3017402** weighed in at 05:47, before the day started. It belongs to 06/08, so the scale house can send it again in the next file.
- **3017430** has grower 10346; contract 26-0190 belongs to 10364, so it looks like a keying error.
- **1048268** has contract 26-0180, which isn't on the extract. It may be 26-0108, same grower and block.

**For Monday**
- There are 14 charts, sized 11 x 17; print them full size.
- Tickets 2031904 (split load) and 3017421 (two reject codes) are good ones to follow through.
- For Winona: every box number and its wording match between the charts and the program.

**Where the spec was silent**
- A ticket record with a bad ticket number, revision or type stops the run, because no E code covers it. So does a bad contract row or parameter.
- A contract that runs onto a new page gets its headings printed again. The overage price is blank on acreage contracts.
- I put Carlos's name on the charts and program, dated 06/10/2026. PRINTED on the reports shows 12/11/2026 because that is this machine's clock.

**Questions for Samantha**
1. Should a haul code other than C or G be rejected? There is no edit for it, so today it would pay with no haul deduction. The 06/09 file has none.
2. Can she widen the BOARD ASSESS total on the register? It has room for 999.99 and this run reached 968.74. A bigger day still prints in full, but past the layout.

Files are in output/:
- RCV210_flowcharts.pdf
- RCV210.py
- GRSETTLE_20260609.DAT
- RCV210-1_20260609.txt
- RCV210-2_20260609.txt
