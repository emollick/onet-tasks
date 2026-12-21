The routine runs on both flights, and the corrected grids, results CSV and memo are ready. Deck C is not ready for the Regional Board yet: 29 of the 38 stations are under 1.00 ft, and 9 cannot be called from either flight.

**RS-12 section 5**

| Item | 18 March | 9 July |
|---|---|---|
| 5.1 pavement, gravel, bare soil (0.10 ft) | Met, 0.05 | Met, 0.05 |
| 5.2 grass (0.20 ft) | Met, 0.10 | Met, 0.08 |
| 5.2 turf | Met, 0.04 | Met, 0.04 |
| 5.2 ice plant | Met, 0.08 | Met, 0.07, west patch only |
| 5.2 brush and wet area | Not shown, no usable survey | Not shown, no usable survey |
| 5.3 share of cells accepted (97%) | **Not met, 86.2%** | **Not met, 84.2%** |
| 5.4 change between flights (0.10 ft) | First flight | Met, 0.04 at most |

I held accuracy over coverage. Brush alone takes about 9 percent of the grid, and the laser does not reach the ground through it.

**Please look at these before the memo goes on**
- **SM-07:** I overruled K. Moore's "do not use" note. The July lidar it relied on was reading the top of green growth, 1.6 ft above the cap. The monument is 1.56 ft down, and C-18, 9 ft away, is very likely over too.
- **Afternoon shots of 8 July:** I lowered all 60 by 0.13 ft. The crew closed high on control after putting a topo foot on the rod. Please ask Tyrone Crabtree for the foot's length.
- **C-03 and C-11:** they show as risen because of the October 2024 soil lift. They need a footnote on the map.
- **C-34:** its "no" rests on March alone. July had no shots in that ice plant patch.

**Reading the files**
- Where no correction could be supported, the grid has no data and the CSV is blank, so nobody mistakes plant tops for ground.
- Station values are interpolated between cell centres. On the slope, the single cell holding a station can differ from it by up to 0.8 ft.
- I saw the check points while developing the routine. The next flight's survey will be the first blind test.
- I dated the memo 31 July, the due date. It is from Survey and Remote Sensing, with no preparer named.

**To make 30 September:** the wet area survey needs to happen by mid-August, and the brush cut in the first days of September. Ask the biologist now whether lanes can be cut sooner.

Everything is in `output/`; start with the memo:
- DeckC_memo.docx
- DeckC_results.csv
- grids/
- routine/ (`deckground.py`, `settings.toml`, `README.md`)
- diagnostics/ (run reports and check points behind every figure)
