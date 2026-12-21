**From:** Randy Baker <randy.baker@braddockbayseed.com>
**To:** Ruben Grant <ruben.grant@braddockbayseed.com>
**Cc:** Julia Larson <julia.larson@braddockbayseed.com>
**Date:** Wednesday, July 15, 2026, 10:12 AM
**Subject:** kaspgrid for Julia's cucumber backcross

Hi Ruben,

The genotypes for Julia's BC2F1 cucumbers came back from Cayuga yesterday. She's been doing her backcross selections by hand in a spreadsheet, and with two QTL and 180 plants she's had enough of that. Could you add a command to kaspgrid that goes from the export to the selection workbook she wants? Call it `mabc`.

Her write-up has the rules and the sheets. George's greenhouse list has the mothers, the tray positions and what's died. The rest of the folder is the current script, its README, the v3 panel and the export.

A couple of things from me:

- Keep the project stuff (parents, targets, flanks, cutoffs, how many to pick) in a small config file, not in the code. She has a squash backcross coming in September with other parents, 20 chromosomes and only one target, and I'd like that to be just a new config and a new panel.
- `grid` and `qc` have to keep working just as they do now. Gloria's nightly job uses both.
- Keep it one file, with nothing to install beyond pandas and openpyxl.

What I need back:

- the updated `kaspgrid.py`
- the config file for CU26-041
- the README with the new command and the config explained
- the finished workbook for this batch (.xlsx), made by the new command

End of day Friday is fine. Julia transplants Monday morning and will be walking the bench with the picks page, so that's the one that has to be easy to read.

Thanks!
Randy

Randy Baker
Molecular Breeding, Braddock Bay Seed Co., Rochester, NY
