Randy,

`mabc` is in `kaspgrid.py` (now 1.5.0), and the workbook for CU26-041 was made with it. The Picks sheet prints on one landscape page for Julia's clipboard.

**This batch**

| Status | Plants |
|---|---|
| Candidate | 37 |
| No target | 134 |
| Re-run | 2 |
| Off-type | 2 |
| Dead | 5 |

Twelve plants are picked, and 68 of the 92 markers count.

**For Julia before Monday**
- **Re-test pick 1 (CU26-041-025, T1 C5) at dm5.2.** Both flanks are clean, so its dm5.2 rests on the peak marker alone. The signal sits well inside the het cluster, so I believe it. If it holds, this is the best plant in the batch.
- **No candidate has more than two clean flanks.** Picks 5 to 12 have one each.
- **Flanks outrank background, as she asked.** Pick 4 (064) is in at 80.5% P114, while 016 and 082 are out at 92.9% with no clean flanks.
- **Seven plants were skipped on the way down.** One is under 80% and six are over the limit of four per mother. They are listed under the picks.
- **She needn't wait for the re-runs (012 and 061).** 012 has no clean flanks, so it can't reach the picks. 061 is clean on both sides of dm5.2, so it most likely doesn't carry it.
- **P114 reads A:G in all four wells at CsK1_26.72,** and the marker segregates in all five families. It's left out as her rule says, but P114 may not be fixed there.

**Choices her write-up didn't cover**
- The one or two donor calls treated as no-calls also count toward missing %.
- Off-types keep their donor calls in the percentages and segments.
- Exact ties would stay in greenhouse list order; there were none among the candidates.

**Checks**
- `grid` and `qc` give byte-identical files from the old and new scripts on this export.
- A separate recalculation from the raw files matched every status, percentage, segment and pick.
- A made-up squash batch (20 chromosomes, one target) ran with only a new config and panel, plus its own export and greenhouse list.

`mabc` stops with a message if the greenhouse list and export disagree on a plant's DNA well, or if a peak marker can't be used. If George marks more plants dead before Monday, update his list and run it again; the command is in the README.

Files are in output/:
- kaspgrid.py
- CU26-041.toml
- README.md
- CU26-041_selection.xlsx
