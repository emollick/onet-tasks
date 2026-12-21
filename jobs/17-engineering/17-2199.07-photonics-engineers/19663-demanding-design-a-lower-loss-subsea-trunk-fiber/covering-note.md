Leticia,

The design release, calculation workbook and build sheet are ready, plus the script that solves the modes.

**The design is core rod PR-2211 in overclad tube FT-28, drawn at 60 g.** It is a pure-silica-core fiber, and all the glass is on the floor.

| Line | Your limit | Predicted | Worst case, all tolerances |
|---|---|---|---|
| 3.1 Installed loss, 1550 nm | 20.8 dB max | 20.61 dB | 20.78 dB |
| 3.2 Stowed loss per housing, 1625 nm | 0.10 dB max | 0.02 dB | 0.096 dB |
| 3.3 100 turns at 30 mm radius, 1625 nm | 0.10 dB max | 0.002 dB | 0.021 dB |
| 3.4 Cable cutoff | 1480 nm max | 1235 nm | 1295 nm |
| 3.5 Effective area | 125 µm² min | 103 µm² | **100.7 µm²: not held** |

**Line 3.5 is the one to give up. We will hold 100 µm² minimum instead.** The 125 figure dates from Rev A, with eight carriers at +13 dBm. Rev B has one carrier at +4 dBm, so you no longer need the area. With the glass in stock, 125 µm² would put you at least 0.9 dB over on loss.

**Before Monday**
- **Peter Tesfaye** has to lift the QA hold on PR-2211. Two trials from that lot were very lossy. The cause was light leaking into the undoped overclad tube used on those trials, not contamination. The calculation matches both trials within about 1% at 1550 and 1625 nm. Without his release there is no design, because no other glass in stock holds both 3.1 and 3.2.
- **You** need to accept 100 µm² on line 3.5 in writing.
- **Josiah Hill** must not send the three rods back.
- **Ebony Khoury** needs to reserve the three full-length FT-28 tubes.

**Risks**
- **No spare glass.** We need three preforms and have exactly three rods and three sound tubes. If we lose one, there is enough for three fibers over the route, not four. Ebony and Randy will prove the first preform before cutting the second rod.
- **60 g has not been drawn yet.** Our trials were at 45 and 80 g, so the first 5 km is a test draw with pass limits on the build sheet.
- **Loss margin is thin.** The fits carry about ±0.08 dB beyond the table. That is covered at the predicted loss, but not if every tolerance also runs to its limit along the whole route.
- **Housing loss is tested, not assumed.** Our bend formula has read up to 18% low. At every limit at once, a housing could reach 0.11 dB. Every spool gets a test on a Ø38 former, and none over your limit ships.

**For you to check**
- One-way loss at 1625 nm is about 26 dB. This is an estimate, because our cabling records are at 1550 nm only. Please confirm your shore OTDR reaches that.
- The Ø38 former stresses the glass to about a third of proof level. I have not done a lifetime calculation.

The signature blocks are blank.

Files are in output/:
- PGS-2287_design_release.pdf
- PGS-2287_calculation_workbook.xlsx
- PGS-2287_build_and_draw_sheet.pdf
- PGS-2287_modes.py
