Carolyn,

The ST-030 design is ready: the workbook, the drawing (DXF and a two-sheet PDF), the recipe and the design note.

**Design:** two L500 lasers feed four scan heads set at 45° round the wire, each pair sharing a laser through a beam switch. The wire runs at 415 mm/s, slowing to 160 mm/s for the two lead runs. A kit takes 219 s against 225 s. Purchased equipment is $523,000 against $540,000.

**Musts:** on paper the design meets them, with three you should know about:
- **M3, edge position:** this is the tightest. About 10 zones a kit, next to the lead runs, meet the 0.40 mm limit in the worst case only after the heads are trimmed on a first strip.
- **M9, Class 1:** this has to be measured. My estimate of light out of a wire port is about a quarter of the limit, which is not enough for Lisa to sign on.
- **M11, approved list:** AEL-07 has no turning mirrors or beam tubes, and the switches need them. I treated them as made in house.

**Shoulds:**

| Should | Result | What it takes to get it back |
|---|---|---|
| S1, one wire speed | Lost | One laser per head, each about 1.3 times faster than an L500; none on AEL-07 |
| S2, half rate with a laser out | Lost | A third L500 in place, about $111,000 more |
| S3, parts common with Line 1 | Scan heads only | Relaxing M5 to at least 265 s |
| S4, 176 s kit | Lost | A second station or a faster laser |

**Before April 24:** Dwight should run bench test 1. It uses the evaluation laser with the expander taken out. Our pulses are closer together than any he tried. If the enamel needs five passes instead of four, the kit time fails. The laser setting can only lie between 1.52 and 1.59 mJ.

**Other assumptions to check:**
- Sizes marked A on the drawing are mine, because AEL-07 gives none. Anthony needs the makers' outline drawings before he details those parts.
- A. Cruz should confirm two readings of CS-0192 before the recipe is loaded: which way z runs, and whether one line position can have several rows.
- The list of what is in the fume comes from general chemistry. Nobody has sampled our wire.

The full list is on the Assumptions sheet. I left the drawing number, "Drawn" and "Checked" blank.

**Questions for you:**
1. Can the mirrors and beam tubes count as made in house? If not, M11 needs your ruling. $17,000 is left in the budget.
2. Will you buy one spare L500 ($86,400, spares budget)? Without it, a dead laser stops the line for 12 weeks.

Files are in output/:
- strip_station_design.xlsx
- ST-030_arrangement.dxf
- ST-030_arrangement.pdf
- scan_recipe.csv
- design_note.docx
