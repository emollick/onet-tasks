Isabella, the Module 200 design is settled. The calculations workbook, the general arrangement drawing (DXF and D-size PDF) and the memo are ready. With both decks running it meets the 1.3% minus 200 limit in every quarter of the mine plan. With one deck running it does not always.

| Minus 200 mesh in the sand (limit 1.3%) | Both decks | One deck |
|---|---|---|
| Average upper-bench sand | 1.16% | 1.26% |
| Finest quarter (2027 Q3) | 1.24% | 1.34% |
| Finest single hole (AH-05) | 1.33% | 1.44% |

**Orders for Friday**
- **Kessler DW-612 screen, $88,200:** it takes 10 weeks, so ordering Friday lands it on 23 October with no slack.
- **Talus TC-20 four-place cluster with cyclones, $60,800:** it takes 8 weeks. 28 August is the last safe order date.
- **Smaller items:** about $19,500. That figure is my allowance, not a quote.

**Yard parts**
- **Used:** the P-07 pump, the 30 hp motor and drive, the 8-inch and 10-inch lined pipe, and steel, grating and ladders.
- **Not used, TC-15 cones:** they cut too fine and leave about 1.8% minus 200 in the sand. Even with all six running, no spare and too little pressure, they reach only 1.32%.
- **Not used, DW-512 screen:** it is rated for 115 tons an hour and would see 129.

**Before you commit money**
- **Don't guarantee 1.3% with one deck running.** These numbers come from typical vendor curves, and I judge them good to about 0.2 points. Ask both vendors to test our sand alongside the orders.
- **The Rev 1 balance used dry-sieve results, which missed most of the clay.** The wash tests show about 17% minus 200 on the upper bench, not 3%.
- **Call Bryan about the thickener.** It will get about 27 tons an hour of solids, where Rev 1 showed 5.8. Sand output is 123 tons an hour, not 144.

**My assumptions to confirm before any pipe is cut**
- the Talus outlet positions
- the height of the P-07 discharge flange
- where the M100 flange sits north to south

The rest are on the Assumptions sheet. The Oklahoma legal load size there is from general knowledge, so have the carrier confirm it.

Nothing was solved outside Excel. I checked the minus 200 results with a separate Python script; they agreed, and its two answers are pasted on the Summary sheet. I left the memo's "From" line and the drawing sign-off boxes blank, and the drawing number, 26-031-G200, is my suggestion.

Everything is in `output/`:
- 26-031_M200_design_calculations.xlsx
- 26-031-G200_M200_general_arrangement_revA.dxf
- 26-031-G200_M200_general_arrangement_revA.pdf
- 26-031_M200_design_memo.docx
