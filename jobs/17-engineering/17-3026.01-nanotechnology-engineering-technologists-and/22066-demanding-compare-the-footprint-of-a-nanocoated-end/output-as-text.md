# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DLN\_end\_mill\_footprint\_model.xlsx

[Open the file](output/DLN_end_mill_footprint_model.xlsx) · Excel workbook, 231 KB

**Sheet: Answer**

| DLN-coated 1/2-inch end mill against the uncoated tool it replaces |   |   |   |   |
|---|---|---|---|---|
| Latham bracket LB-2207, Op 20, Loves Park. kg CO2e per 1,000 good brackets. Everything on this page is live. |   |   |   |   |
| Today the DLN tool is 6.8% higher than the uncoated tool: Latham Band 4. |   |   |   |   |
| With ideas A and B running it would be 7.6% lower: Band 2. |   |   |   |   |
| Allowing for what we know only roughly: today +2% to +12%; with A and B -11% to -4%. |   |   |   |   |
| kg CO2e per 1,000 good brackets | Uncoated | DLN today | DLN with A + B | DLN with burner too |
| Machine electricity | 498.204 | 354.959 | 354.959 | 354.959 |
| Shop air for MQL | 0 | 59.0969 | 59.0969 | 59.0969 |
| Coolant and oil | 23.3997 | 8.2341 | 8.2341 | 8.2341 |
| Carbide and grinding | 20.2405 | 10.0323 | 10.0323 | 10.0323 |
| CF4: strip | 0 | 114.531 | 35.4291 | 3.5429 |
| CF4: chamber clean | 0 | 23.2192 | 23.2192 | 2.3219 |
| Coater electricity, other gases, wash | 0 | 13.7334 | 13.1096 | 14.8318 |
| Regrind and van | 8.9322 | 4.5773 | 4.5773 | 4.5773 |
| Total | 550.776 | 588.384 | 508.658 | 457.596 |
| Against uncoated |   | 0.0683 | -0.0765 | -0.1692 |
| Latham band |   | 4 | 2 | 1 |
| Other answers |   |   |   |   |
| One-time cost of A + B | 10300 |   |   |   |
| Door to door with A + B, working days (promise is 10) | 8 |   |   |   |
| Shop gas and power saved by A + B, t CO2e a year | 71.9244 |   |   |   |
| A recoat trip today, kg CO2e | 23.6081 |   |   |   |
| A new coated tool today, kg CO2e | 8.4317 |   |   |   |
| A recoat trip after A + B, kg CO2e | 10.8306 |   |   |   |
| Good pieces per edge, DLN ÷ uncoated | 1.9644 |   |   |   |
| Machine electricity per piece, same machine | -0.2875 |   |   |   |
| The same with shop air | -0.1689 |   |   |   |
| Model checks | all OK |   |   |   |
| How to use this workbook |   |   |   |   |
| Change a blue cell on Inputs and every sheet follows. To try something without touching the base, use the "Your case" column on Cases. |   |   |   |   |
| Model: today, line by line.  Options: Bobby's ideas.  Recoat\_vs\_new: Bruce's question.  Sensitivity: what matters.  Nano: film amounts. |   |   |   |   |
| Checks: gas and power records against the model.  Hold\_rule: FY26 strip loads replayed.  Gas: recipes and exhaust test.  D\_ sheets and Factors: source data. |   |   |   |   |
| Bands: 1 = at least 15% lower. 2 = at least 5% lower. 3 = within 5%. 4 = more than 5% higher. |   |   |   |   |
| Your case (Cases, column D): DLN is 6.8% higher, Band 4 |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on cream = typed in, change these. Black = worked out from the data sheets. Low and High feed the Sensitivity sheet. |   |   |   |   |   |   |
| Input | Value | Unit | Where it comes from | Kind | Low | High |
| Basis |   |   |   |   |   |   |
| Good brackets the result is reported for | 1000 | pieces | Latham guide SFG-03, section 2 | Guide |   |   |
| Grid region, both sites | RFCW |   | Rockford and Loves Park are on ComEd, in the PJM grid, which eGRID places in RFC West. The region code is not in the folder. | Judgment |   |   |
| Electricity factor: 1 = stack only, 2 = delivered, full fuel cycle | 2 |   | A life cycle study needs fuel supply and grid losses, so delivered | Judgment |   |   |
| Grid factor | 0.53 | kg CO2e/kWh | Library, Electricity sheet | Library |   |   |
| CF4, 100-year warming factor | 6630 | kg CO2e/kg | IPCC Fifth Assessment Report, WG1 table 8.A.1, no carbon feedback. Not in the library or the folder; check against the published table. | Outside |   | 7380 |
| NF3, 100-year warming factor | 16100 | kg CO2e/kg | Same table | Outside |   |   |
| How many tools and edges (Latham crib history, 40 tools of each, first issue to scrap) |   |   |   |   |   |   |
| DLN tools followed | 40 | tools | D\_Crib | Measured |   |   |
| Uncoated tools followed | 40 | tools | D\_Crib | Measured |   |   |
| DLN edges used in total | 152 | edges | D\_Edges | Measured |   |   |
| Uncoated edges used in total | 148 | edges | D\_Edges | Measured |   |   |
| DLN good pieces in total | 17950 | pieces | D\_Crib | Measured |   |   |
| Uncoated good pieces in total | 8897 | pieces | D\_Crib | Measured |   |   |
| DLN good pieces per edge | 118.092 | pieces | Low and High are plus or minus two standard errors | Measured | 114.382 | 121.802 |
| Uncoated good pieces per edge | 60.1149 | pieces | As above | Measured | 57.898 | 62.3317 |
| DLN edges per tool | 3.8 | edges | One first edge plus 2.8 recoats on average | Measured |   |   |
| Uncoated edges per tool | 3.7 | edges | One first edge plus 2.7 regrinds on average | Measured |   |   |
| DLN good pieces on the first edge | 124.85 | pieces | D\_Edges | Measured |   |   |
| Scrap rate, uncoated | 0.0051 | of pieces | Crib history, both tools pooled: the two rates are not different (see Checks) | Measured |   |   |
| Scrap rate, DLN | 0.0051 | of pieces | Same pooled rate | Measured |   |   |
| Bracket blank | 1.42 | kg of 7075 | Trial report. Counts only when the two scrap rates differ. | Measured |   |   |
| 7075 plate | 9.8 | kg CO2e/kg | Library M-022 | Library |   |   |
| Machining at Latham, Op 20 |   |   |   |   |   |   |
| Machine electricity, uncoated, flood, on VMC-7 | 0.9352 | kWh/piece | Power log, 10 June, 15 pieces with the old tool on the same machine the DLN tool used. Range is judgment: a short run on one day. | Measured | 0.9071 | 0.9633 |
| Machine electricity, DLN, MQL, on VMC-7 | 0.6663 | kWh/piece | Power log, 11 June, 48 pieces | Measured |   |   |
| Machine electricity, uncoated, flood, on older VMC-4 | 1.2804 | kWh/piece | Power log, 9 June, 40 pieces. Not used in the main result: different machine. | Measured |   |   |
| Cutting time, DLN | 6.4 | min/piece | Trial report | Measured |   |   |
| Shop air through the MQL head while cutting | 5.2 | scfm at 90 psi | Trial report. Comes from the plant compressor, so the logger never saw it. | Measured |   |   |
| Compressor power per unit of air | 0.2 | kW per scfm | Nobody measured it. Typical rotary-screw compressor near 100 psi, including part load. | Assumed | 0.16 | 0.25 |
| MQL ester oil | 32 | mL per cutting hour | Trial report | Measured |   |   |
| Flood coolant concentrate | 5.5 | L/1,000 pieces | Trial report | Measured |   |   |
| Flood water | 75 | L/1,000 pieces | Trial report | Measured |   |   |
| Spent coolant hauled | 60 | L/1,000 pieces | Trial report | Measured |   |   |
| Ester oil | 2.4 | kg CO2e/L | Library C-015 | Library |   |   |
| Coolant concentrate | 2.7 | kg CO2e/L | Library C-014 | Library |   |   |
| City water | 0.0004 | kg CO2e/L | Library W-001 | Library |   |   |
| Spent coolant treatment | 0.14 | kg CO2e/L | Library W-006 | Library |   |   |
| Making and regrinding the tool |   |   |   |   |   |   |
| Carbide rod per new tool | 142 | g | Run log workbook, Tool and route | Measured |   |   |
| Carbide rod | 22 | kg CO2e/kg | Library M-014. Made with 60% recycled feed that enters free of burden. Range is judgment. | Library | 15.4 | 28.6 |
| Credit for carbide sent back as scrap | 0 | kg CO2e/kg | Left at zero. The rod factor already takes the benefit of recycled feed, so adding library M-015 (-19) would count it twice. | Judgment |   |   |
| Grinding a new tool from rod | 2.6 | kWh | Tool and route | Measured |   |   |
| Regrind, either tool | 0.95 | kWh | Tool and route | Measured |   |   |
| Wash line, electricity | 0.12 | kWh | Tool and route; one wash before each coat | Measured |   |   |
| Wash detergent | 4 | g | Tool and route | Measured |   |   |
| DI water | 0.6 | L | Tool and route | Measured |   |   |
| Alkaline wash concentrate | 1.6 | kg CO2e/kg | Library C-010 | Library |   |   |
| DI water | 0.0016 | kg CO2e/L | Library W-002 | Library |   |   |
| Van loop | 19 | miles | Tool and route | Measured |   |   |
| Van loops a week | 2 |   | Tool and route | Measured |   |   |
| Tools carried a week | 130 |   | Tool and route | Measured |   |   |
| Cargo van | 0.58 | kg CO2e/mile | Library T-001 | Library |   |   |
| Coater C-2 |   |   |   |   |   |   |
| Strip runs in the year | 99 | runs | D\_RunLog | Measured |   |   |
| Coating runs in the year | 105 | runs | D\_RunLog | Measured |   |   |
| Positions stripped in the year | 5637 | positions | D\_RunLog | Measured |   |   |

… (30 more rows in the original file)

**Sheet: Model**

| Today, line by line, per 1,000 good brackets |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Amount × factor for both tools, sorted by the life cycle stages in Latham's guide. Worked separately from the Cases sheet; Checks compares the two. |   |   |   |   |   |   |   |   |   |
| Amounts |   |   |   |   |   |   |   |   |   |
| Per 1,000 good brackets | Uncoated | DLN | Unit |   |   |   |   |   |   |
| Cutting edges used | 16.6348 | 8.468 | edges |   |   |   |   |   |   |
| New tools | 4.4959 | 2.2284 | tools |   |   |   |   |   |   |
| Trips back (regrind, or strip-regrind-recoat) | 12.1389 | 6.2396 | trips |   |   |   |   |   |   |
| Pieces machined, with scrap | 1005.14 | 1005.14 | pieces |   |   |   |   |   |   |
| Carbide bought | 0.6384 | 0.3164 | kg |   |   |   |   |   |   |
| Line | Stage | Source | Amount, uncoated | Amount, DLN | Unit | kg CO2e per unit | Uncoated, kg CO2e | DLN today, kg CO2e | Difference |
| Carbide rod | Raw material | Carbide | 0.6384 | 0.3164 | kg | 22 | 14.0452 | 6.9616 | -7.0836 |
| Grinding new tools | Manufacture | Shop electricity | 11.6893 | 5.7939 | kWh | 0.53 | 6.1953 | 3.0708 | -3.1246 |
| First coat: CF4 from its share of chamber cleans | Manufacture | CF4 | 0 | 0.0009 | kg CF4 | 6630 | 0 | 6.1103 | 6.1103 |
| First coat: coater electricity | Manufacture | Shop electricity | 0 | 3.8379 | kWh | 0.53 | 0 | 2.0341 | 2.0341 |
| First coat: other gases, chromium, wash | Manufacture | Other | 0 | 2.2284 | coats | 0.1054 | 0 | 0.2348 | 0.2348 |
| Van, new tools out | Manufacture | Other | 1.3142 | 0.6514 | miles | 0.58 | 0.7622 | 0.3778 | -0.3844 |
| Machine electricity, Op 20 | Use | Machining electricity | 940.007 | 669.734 | kWh | 0.53 | 498.204 | 354.959 | -143.245 |
| Shop air for the MQL head | Use | Shop air | 0 | 111.504 | kWh | 0.53 | 0 | 59.0969 | 59.0969 |
| Flood coolant: concentrate | Use | Coolant and oil | 5.5283 | 0 | L | 2.7 | 14.9263 | 0 | -14.9263 |
| Flood coolant: water | Use | Coolant and oil | 75.3855 | 0 | L | 0.0004 | 0.0302 | 0 | -0.0302 |
| Flood coolant: spent, hauled and treated | Use | Coolant and oil | 60.3084 | 0 | L | 0.14 | 8.4432 | 0 | -8.4432 |
| MQL ester oil | Use | Coolant and oil | 0 | 3.4309 | L | 2.4 | 0 | 8.2341 | 8.2341 |
| Strip: CF4 leaving the stack | Reconditioning | CF4 | 0 | 0.0173 | kg CF4 | 6630 | 0 | 114.531 | 114.531 |
| Strip: coater electricity | Reconditioning | Shop electricity | 0 | 9.123 | kWh | 0.53 | 0 | 4.8352 | 4.8352 |
| Strip: other gases | Reconditioning | Other | 0 | 6.2396 | strips | 0.0443 | 0 | 0.2764 | 0.2764 |
| Regrind | Reconditioning | Shop electricity | 11.532 | 5.9276 | kWh | 0.53 | 6.1119 | 3.1416 | -2.9703 |
| Recoat: CF4 from its share of chamber cleans | Reconditioning | CF4 | 0 | 0.0026 | kg CF4 | 6630 | 0 | 17.1089 | 17.1089 |
| Recoat: coater electricity | Reconditioning | Shop electricity | 0 | 10.7461 | kWh | 0.53 | 0 | 5.6954 | 5.6954 |
| Recoat: other gases, chromium, wash | Reconditioning | Other | 0 | 6.2396 | coats | 0.1054 | 0 | 0.6575 | 0.6575 |
| Van, trips back | Reconditioning | Other | 3.5483 | 1.8239 | miles | 0.58 | 2.058 | 1.0578 | -1.0002 |
| Worn tools and swarf to the rod supplier | End of life | Carbide | 0.6384 | 0.3164 | kg | 0 | 0 | 0 | 0 |
| TOTAL |   |   |   |   |   |   | 550.776 | 588.384 | 37.6074 |
| DLN against uncoated |   |   |   |   |   |   |   | 0.0683 |   |
| Latham band |   |   |   |   |   |   |   | 4 |   |
| By stage in Latham's guide, kg CO2e per 1,000 good brackets |   |   |   |   |   |   |   |   |   |
| Stage | Uncoated | DLN today | Difference |   |   |   |   |   |   |
| Raw material | 14.0452 | 6.9616 | -7.0836 |   |   |   |   |   |   |
| Manufacture | 6.9576 | 11.8278 | 4.8702 |   |   |   |   |   |   |
| Use | 521.604 | 422.29 | -99.3134 |   |   |   |   |   |   |
| Reconditioning | 8.17 | 147.304 | 139.134 |   |   |   |   |   |   |
| End of life | 0 | 0 | 0 |   |   |   |   |   |   |
| Total | 550.776 | 588.384 | 37.6074 |   |   |   |   |   |   |
| By source, kg CO2e per 1,000 good brackets |   |   |   |   |   |   |   |   |   |
| Source | Uncoated | DLN today | Difference | Share of DLN total |   |   |   |   |   |
| Machining electricity | 498.204 | 354.959 | -143.245 | 0.6033 |   |   |   |   |   |
| Shop air | 0 | 59.0969 | 59.0969 | 0.1004 |   |   |   |   |   |
| Coolant and oil | 23.3997 | 8.2341 | -15.1656 | 0.014 |   |   |   |   |   |
| Carbide | 14.0452 | 6.9616 | -7.0836 | 0.0118 |   |   |   |   |   |
| CF4 | 0 | 137.75 | 137.75 | 0.2341 |   |   |   |   |   |
| Shop electricity | 12.3073 | 18.7771 | 6.4698 | 0.0319 |   |   |   |   |   |
| Other | 2.8202 | 2.6043 | -0.2159 | 0.0044 |   |   |   |   |   |
| Total | 550.776 | 588.384 | 37.6074 |   |   |   |   |   |   |
| Left out because it is the same for both tools or too small to matter: the bracket material, machine warm-up, packing, rod delivery, scrubber caustic (no record of use), tools chipped in our shop (14 in the year). |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Bobby's ideas, one at a time and together |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every figure comes from the Cases sheet. Costs are from the ideas list, 30 June 2026. |   |   |   |   |   |   |   |   |   |   |
| Idea | One-time cost | Yearly cost | Within this year's money? | Door to door, working days | Keeps the 10-day promise? | DLN against uncoated | Latham band | Shop gas and power saved, t CO2e a year | One recoat trip, kg CO2e | What we would do (our call, July 2026) |
| Today, no change | 0 | 0 | yes | 5 | yes | 0.0683 | 4 | 0 | 23.6081 |   |
| A as written: wait for 144 every time | 3800 | 0 | yes | 17 | no | -0.0611 | 2 | 64.1984 | 12.1885 | No. Breaks the 10-day promise. |
| A with a limit: strip when full or after 3 working days | 3800 | 0 | yes | 8 | yes | -0.029 | 3 | 48.2661 | 15.0225 | DO THIS YEAR |
| B: leaner recipe, trial S3 | 6500 | 0 | yes | 5 | yes | -0.0188 | 3 | 43.3735 | 15.9229 | DO THIS YEAR |
| A with a limit + B | 10300 | 0 | yes | 8 | yes | -0.0765 | 2 | 71.9244 | 10.8306 | RECOMMENDED |
| A with a limit + recipe S2 | 10300 | 0 | yes | 8 | yes | -0.0572 | 2 | 62.3212 | 12.5312 | Fallback if S3 fails requalification. S2 exhaust was never tested. |
| D: switch to NF3 | 37500 | 0 | yes | 5 | yes | -0.0351 | 3 | 56.5492 | 14.9824 | No. Costs more and saves less than A + B. |
| A with a limit + D | 41300 | 0 | no | 8 | yes | -0.0953 | 2 | 86.3541 | 9.6762 | No. Over this year's money. |
| C: burner on the exhaust | 66000 | 2900 | no | 5 | yes | -0.1534 | 1 | 118.851 | 4.8757 | Not this year: over the money. Best case for the next capital request. |
| A + B + C | 76300 | 2900 | no | 8 | yes | -0.1692 | 1 | 126.602 | 3.4826 | The next step after A + B. |
| E: renewable certificates | 0 | 1900 | yes | 5 | yes | 0.0683 | 4 | 0 | 23.6081 | No. Latham scores on the local grid; certificates are only a note. |
| Not on the list: sell a new coated tool instead of recoating | 0 | 0 | yes | 5 | yes | -0.1107 | 2 | depends on runs dropped | none | Raise with Samantha. See note below. |
| Best Latham result inside the money and the 10-day promise, from the ideas list |   |   |   |   |   | -0.0765 |   |   |   |   |
| Left over after A + B, against this year's money | 29700 |   |   |   |   |   |   |   |   |   |
| The burner figure assumes the vendor's 90% CF4 destruction, which has not been proved on C-2. |   |   |   |   |   |   |   |   |   |   |
| D: chamber clean and strip both tested once, with a borrowed bottle. A third of the NF3 still got through, and NF3 warms more than CF4 for each kilogram. |   |   |   |   |   |   |   |   |   |   |
| New tool instead of recoat: lower per bracket on today's strip, at no cost here, but it uses about 3.6 times the carbide and Latham would pay for new tools. The air only benefits if we then run fewer strips. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Recoat\_vs\_new**

| Does a trip through strip, regrind and recoat beat a new coated tool? |   |   |   |   |   |
|---|---|---|---|---|---|
| kg CO2e to put one sharp, coated tool back in Latham's crib. |   |   |   |   |   |
| kg CO2e per tool | Today | After A + B | With NF3 (D) | With a burner (C) | A + B + burner |
| RECOAT TRIP |   |   |   |   |   |
| Strip: etch gas | 18.3557 | 5.6781 | 11.1963 | 1.8356 | 0.5678 |
| Strip: electricity and other gases | 0.8192 | 0.7193 | 0.7638 | 0.9462 | 0.8208 |
| Regrind | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 |
| Coat: chamber-clean gas | 2.742 | 2.742 | 1.3324 | 0.2742 | 0.2742 |
| Coat: electricity, other gases, wash | 1.0182 | 1.0182 | 1.0169 | 1.1467 | 1.1467 |
| Van | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 |
| Recoat trip, total | 23.6081 | 10.8306 | 14.9824 | 4.8757 | 3.4826 |
| NEW COATED TOOL |   |   |   |   |   |
| Rod and grinding of a new tool | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 |
| Coat: chamber-clean gas | 2.742 | 2.742 | 1.3324 | 0.2742 | 0.2742 |
| Coat: electricity, other gases, wash | 1.0182 | 1.0182 | 1.0169 | 1.1467 | 1.1467 |
| Van | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 |
| New coated tool, total | 8.4317 | 8.4317 | 7.0208 | 6.0925 | 6.0925 |
| Which is lower? | New tool | New tool | New tool | Recoat | Recoat |
| Recoat as a multiple of new | 2.7999 | 1.2845 | 2.134 | 0.8003 | 0.5716 |
| Strip load at which recoat breaks even, positions (fixture holds 144) | 289.741 | 171.853 | 179.068 | 38.2744 | 30.9903 |
| Good pieces, average recoated edge | 115.679 | 115.679 | 115.679 | 115.679 | 115.679 |
| Good pieces, first edge | 124.85 | 124.85 | 124.85 | 124.85 | 124.85 |
| Recoat, kg CO2e per 1,000 brackets | 204.084 | 93.6268 | 129.517 | 42.1488 | 30.1055 |
| New coated tool, kg CO2e per 1,000 brackets | 67.5348 | 67.5348 | 56.2338 | 48.7985 | 48.7985 |
| The uncoated tool, for comparison |   |   |   |   |   |
| Regrind and van | 0.673 |   |   |   |   |
| New uncoated tool and van | 4.6715 |   |   |   |   |
| Which is lower? | Regrind |   |   |   |   |
| A regrind saves the carbide and costs very little. The strip is what turns the trip against us. |   |   |   |   |   |

**Sheet: Sensitivity**

| What moves the answer |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| DLN against uncoated, %, when one thing changes at a time. Low and High settings are on Inputs. |   |   |   |   |   |   |
| Main result | 0.0683 | today |   | -0.0765 | after A + B |   |
| Ranges: things we know only roughly |   |   |   |   |   |   |
| Input and range | Today, better end | Today, worse end | Half-width, points | After A + B, better end | After A + B, worse end | Half-width, points |
| Compressor power, 0.16 to 0.25 kW per scfm (assumed) | 0.0468 | 0.0951 | 2.4142 | -0.0979 | -0.0496 | 2.4142 |
| Uncoated pieces per edge, plus or minus two standard errors | 0.0661 | 0.0703 | 0.2089 | -0.0783 | -0.0747 | 0.1806 |
| DLN pieces per edge, plus or minus two standard errors | 0.0591 | 0.0781 | 0.9484 | -0.0812 | -0.0714 | 0.4931 |
| Uncoated machine electricity, plus or minus 3% (judgment) | 0.0401 | 0.0981 | 2.9011 | -0.1009 | -0.0507 | 2.508 |
| CF4 leaving the pump, plus or minus 8% (exhaust report) | 0.0483 | 0.0883 | 2.0008 | -0.085 | -0.068 | 0.8519 |
| Positions per strip, plus or minus 10% (judgment) | 0.0488 | 0.0921 | 2.1614 | -0.0828 | -0.0688 | 0.6993 |
| Carbide rod factor, plus or minus 30% (judgment) | 0.0639 | 0.0727 | 0.4381 | -0.0797 | -0.0732 | 0.3274 |
| All of them together (square root of the sum of squares) | 0.0192 | 0.1173 | 4.9045 | -0.1135 | -0.0394 | 3.7035 |
| Choices: what if we had done it another way? |   |   |   |   |   |   |
| Choice | Today | Band | After A + B | Band | Why we did not |   |
| Both tools on the older VMC-4 | -0.0208 | 3 | -0.1293 | 2 | Nobody has run the DLN tool there. This scales both by the old tool's power ratio, VMC-4 to VMC-7. |   |
| Grid factor at the stack only | 0.1014 | 4 | -0.0651 | 2 | Leaves out fuel supply and line losses |   |
| Newer warming factor for CF4 (AR6, 7,380) | 0.0966 | 4 | -0.0644 | 2 | The guide asks for the Fifth Assessment Report |   |
| CF4 scaled up to the cylinder weights | 0.0733 | 4 | -0.0744 | 2 | Gap is 2%, about what the March trials would have used |   |
| CF4 left in returned bottles ends up in the air | 0.0905 | 4 | -0.0661 | 2 | The vendor's practice is not known. Ask. |   |
| Credit for carbide scrap | 0.0812 | 4 | -0.0668 | 2 | Counts the recycling twice |   |
| Each tool's own crib scrap rate, brackets counted | 0.0891 | 4 | -0.0557 | 2 | The two rates are not different beyond chance |   |
| C-2 standby power left out | 0.0606 | 4 | -0.0841 | 2 | The meter shows it is a third of C-2 electricity |   |
| Shop air left out | -0.039 | 3 | -0.1838 | 1 | It is real electricity that the logger missed |   |
| Trial energy as published: two machines, no shop air | -0.2795 | 1 | -0.3881 | 1 | Compares a 2006 machine with a 2023 one |   |
| Trial scrap at face value, 2 of 40 against 0 of 48 | -0.5518 | 1 | -0.6127 | 1 | Contradicted by 27,000 pieces of crib history |   |
| Etch gas dropped under the 1% of mass rule | -0.1818 | 1 | -0.183 | 1 | Tiny by weight, about a quarter of our footprint |   |
| Tipping points for compressor power, today |   |   |   |   |   |   |
| Compressor power at which today's result is exactly +5% (Band 3/4 line), kW per scfm | 0.1659 |   |   |   |   |   |
| Compressor power at which A + B is exactly -5% (Band 2/3 line), kW per scfm | 0.2493 |   |   |   |   |   |

**Sheet: Nano**

| Where the nanocomposite film goes |   |   |   |
|---|---|---|---|
| Amounts we can work out. Nobody has measured particles at any stage. |   |   |   |
| Item | Value | Unit | How |
| Coated area per tool | 21 | cm² | Tool and route |
| Film thickness | 2.2 | µm | Recipe card |
| Film density | 2 | g/cm³ | Recipe card |
| Film on one tool | 9.24 | mg | Area × thickness × density |
| Film put on tools, per 1,000 brackets | 78.244 | mg | One coat per edge. Also the most that can come off in use. |
| The same, per bracket | 0.0782 | mg | If every bit wore off at Latham, which it does not |
| Film left on tools at strip, per 1,000 brackets, at most | 57.6535 | mg | Turned to gas in C-2 |
| Film left on tools at scrap, per 1,000 brackets, at most | 20.5905 | mg | Goes to the rod supplier with the carbide |
| Dust vacuumed per chamber clean | 40 | g | Recipe card CLN-3 |
| Dust drummed a year | 1.05 | kg | Drum DR-3 |
| Dust per 1,000 brackets, DLN tool share | 786.568 | mg | Shared by coating position |
| Dust against film on tools | 10.0528 | times |   |
| HMDSO and acetylene fed per coating run | 86.3655 | g | Gas sheet |
| Film on tools per coating run | 0.9948 | g | Takes every position as one end mill |
| Share of feed that ends as film on tools | 0.0115 |   |   |
| Feed not on tools and not in the dust, per run | 75.3707 | g | Film on the walls, later removed as gas, or out of the pump. Not measured. |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Does the model agree with the gas cage, the meter and itself? |   |   |   |   |
| Gas and power | Recipe cards × runs | Records | Records ÷ recipes | Comment |
| CF4 bought, kg (three 11.34 kg fills) |   | 34.02 |   | Not used. Fills bought overstate what was used: one bottle is still on line and the other two went back with gas in them. |
| CF4 used, kg (cylinder weights) | 24.8064 | 25.3 | 1.0199 | Close. The four March recipe trials are not in the run log and would have used about 0.6 kg. |
| CF4 leaving the stack, kg | 20.2815 |   | 0.8176 | Share of the CF4 fed that reaches the air. Shop total in t CO2e is on Cases. |
| March trials, CF4, kg | 0.5968 | 0.4936 |   | Column C is the gap in the row above. One run of each trial. |
| C-2 electricity, kWh | 18330.8 | 27492 | 1.4998 | The gap is pumps and chiller between runs. Shared over every position, so it is in the result. |
| HMDSO, kg | 5.775 | 5.7 | 0.987 | Agrees. The log notes ten bottle changes against three bottles received; no effect on the result. |
| Nitrogen, kg | 1858.86 | 1733.5 | 0.9326 | Close enough for a gas worth under 0.1% of the result. |
| Oxygen, kg | 26.614 | 107.6 | 4.043 | We bought about four times what the recipes use. Worth under 0.1 t CO2e a year, but Bobby should look for a leak or extra stock. |
| The model against itself |   |   |   |   |
|   | Model sheet | Cases sheet | Difference | OK? |
| Uncoated, kg CO2e | 550.776 | 550.776 | 0 | OK |
| DLN today, kg CO2e | 588.384 | 588.384 | 0 | OK |
| DLN by stage adds up | 588.384 | 588.384 | 0 | OK |
| Scrap: is there a real difference? |   |   |   |   |
|   | Uncoated | DLN | Chance of a gap like this from luck alone | Comment |
| Crib history, scrap rate | 0.0046 | 0.0054 | 0.3932 | About 27,000 pieces. No real difference, and the DLN rate is if anything the higher one. |
| June trial, scrap rate | 0.05 | 0 | 0.2038 | Two pieces. If the tools were equal, both would still land on the old tool one time in five. |
| Where the 48% goes |   |   |   |   |
| kWh per piece | Uncoated | DLN | DLN against uncoated | Comment |
| Trial report: old tool on VMC-4, DLN on VMC-7 | 1.2804 | 0.6663 | -0.4796 | Two things changed at once: the tool and the machine |
| Both tools on VMC-7 | 0.9352 | 0.6663 | -0.2875 | Uses Tunde's 15 proving pieces of 10 June |
| Both on VMC-7, with shop air | 0.9352 | 0.7772 | -0.1689 | Adds the compressed air the MQL head needs |
| Tool life |   |   |   |   |
|   | Uncoated | DLN | DLN ÷ uncoated |   |
| Good pieces per edge | 60.1149 | 118.092 | 1.9644 |   |
| Good pieces per tool, first issue to scrap | 222.425 | 448.75 | 2.0175 |   |
| Does sharing C-2 by average load treat Latham's tools fairly? |   |   |   |   |
| Average share of a strip run per position, all tools | 0.0176 |   |   |   |
| The same, weighted to the runs Latham's tools were in | 0.0177 |   | 0.0079 | Under 1% apart, so the average is fair. |
| Etch gas by weight |   |   |   |   |
| CF4 fed per 1,000 brackets, g | 25.4668 |   |   |   |
| Carbide, oil and wash water per 1,000 brackets, kg | 8.5536 |   |   |   |
| CF4 share of mass | 0.003 |   |   | Under 1%, so the guide's small-input rule would let us leave it out. We keep it. ISO 14044 also looks at environmental weight. Oil density taken as 0.92. |
| CF4 share of the DLN footprint | 0.2341 |   |   |   |

**Sheet: Hold\_rule**

| Idea A: how full would strips be if we held returns? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Replays the 99 FY26 strip loads in date order. A load joins the waiting batch if the first tool in it has waited no longer than the limit and the fixture has room. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The rule: strip when the fixture is full, or when the oldest tool has waited this many working days |   |   | Wait limit, days | Strip runs a year | Average load | Door to door, days | DLN against uncoated with B |   |   |   |   |   |   |   |   |
| Wait limit, working days (set on Inputs) | 3 |   | 0 | 99 | 56.9394 | 5 | -0.0188 |   |   |   |   |   |   |   |   |
| Strip runs a year, as logged | 99 |   | 1 | 71 | 79.3944 | 6 | -0.0547 |   |   |   |   |   |   |   |   |
| Strip runs a year under the rule | 54 |   | 2 | 59 | 95.5424 | 7 | -0.0701 |   |   |   |   |   |   |   |   |
| Average positions per strip under the rule | 104.389 |   | 3 | 54 | 104.389 | 8 | -0.0765 |   |   |   |   |   |   |   |   |
| Door to door for the longest-held tool, working days | 8 |   | 4 | 54 | 104.389 | 9 | -0.0765 |   |   |   |   |   |   |   |   |
| Days spare against the 10-day promise | 2 |   | 5 | 50 | 112.74 | 10 | -0.0816 |   |   |   |   |   |   |   |   |
| Waiting for 144 every time, no limit |   |   | A 3-day and a 4-day limit give the same 54 runs, so we take 3 and keep the extra day. Public holidays are counted as working days, which slightly overstates the wait. |   |   |   |   |   |   |   |   |   |   |   |   |
| Average wait of the first tool in a fixture, working days | 6.6667 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Longest wait, working days | 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fixtures where the first tool breaks the 10-day promise | 24 of 39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Waiting for 144 every time |   |   |   | Same replay at other limits |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | day limit |   | 1 |
| Run | Date | Positions | Working day | First day of its batch | Batch no. | Batch total so far | Running total, all loads | Fixture | First tool in, day | Full, day | Wait | Batch | First day | Total | Batch |
| C2-2602 | 2025-07-01 | 38 | 1 | 1 | 1 | 38 | 38 | 1 | 1 | 5 | 4 | 1 | 1 | 38 | 1 |
| C2-2603 | 2025-07-02 | 38 | 2 | 1 | 1 | 76 | 76 | 2 | 5 | 12 | 7 | 2 | 2 | 38 | 1 |
| C2-2605 | 2025-07-03 | 26 | 3 | 1 | 1 | 102 | 102 | 3 | 12 | 17 | 5 | 3 | 3 | 26 | 2 |
| C2-2607 | 2025-07-07 | 70 | 5 | 5 | 2 | 70 | 172 | 4 | 17 | 22 | 5 | 4 | 5 | 70 | 3 |
| C2-2608 | 2025-07-08 | 57 | 6 | 5 | 2 | 127 | 229 | 5 | 22 | 28 | 6 | 5 | 6 | 57 | 3 |
| C2-2610 | 2025-07-15 | 38 | 11 | 11 | 3 | 38 | 267 | 6 | 28 | 38 | 10 | 6 | 11 | 38 | 4 |
| C2-2611 | 2025-07-16 | 40 | 12 | 11 | 3 | 78 | 307 | 7 | 38 | 41 | 3 | 7 | 12 | 40 | 4 |
| C2-2613 | 2025-07-17 | 39 | 13 | 11 | 3 | 117 | 346 | 8 | 41 | 49 | 8 | 8 | 13 | 39 | 5 |
| C2-2616 | 2025-07-23 | 115 | 17 | 17 | 4 | 115 | 461 | 9 | 49 | 53 | 4 | 9 | 17 | 115 | 6 |
| C2-2618 | 2025-07-28 | 76 | 20 | 20 | 5 | 76 | 537 | 10 | 53 | 63 | 10 | 10 | 20 | 76 | 7 |
| C2-2620 | 2025-07-30 | 58 | 22 | 20 | 5 | 134 | 595 | 11 | 63 | 66 | 3 | 11 | 22 | 58 | 8 |
| C2-2622 | 2025-08-04 | 76 | 25 | 25 | 6 | 76 | 671 | 12 | 66 | 75 | 9 | 12 | 25 | 76 | 9 |
| C2-2624 | 2025-08-07 | 69 | 28 | 28 | 7 | 69 | 740 | 13 | 75 | 80 | 5 | 13 | 28 | 69 | 10 |
| C2-2627 | 2025-08-12 | 44 | 31 | 28 | 7 | 113 | 784 | 14 | 80 | 88 | 8 | 14 | 31 | 44 | 11 |
| C2-2629 | 2025-08-13 | 31 | 32 | 32 | 8 | 31 | 815 | 15 | 88 | 95 | 7 | 15 | 32 | 31 | 11 |
| C2-2630 | 2025-08-14 | 30 | 33 | 32 | 8 | 61 | 845 | 16 | 95 | 101 | 6 | 16 | 33 | 30 | 12 |
| C2-2633 | 2025-08-21 | 107 | 38 | 38 | 9 | 107 | 952 | 17 | 101 | 111 | 10 | 17 | 38 | 107 | 13 |
| C2-2635 | 2025-08-26 | 140 | 41 | 41 | 10 | 140 | 1092 | 18 | 111 | 121 | 10 | 18 | 41 | 140 | 14 |
| C2-2639 | 2025-09-05 | 105 | 49 | 49 | 11 | 105 | 1197 | 19 | 121 | 126 | 5 | 19 | 49 | 105 | 15 |
| C2-2640 | 2025-09-08 | 43 | 50 | 50 | 12 | 43 | 1240 | 20 | 126 | 138 | 12 | 20 | 50 | 43 | 16 |
| C2-2643 | 2025-09-11 | 57 | 53 | 50 | 12 | 100 | 1297 | 21 | 138 | 143 | 5 | 21 | 53 | 57 | 17 |
| C2-2646 | 2025-09-16 | 119 | 56 | 56 | 13 | 119 | 1416 | 22 | 143 | 150 | 7 | 22 | 56 | 119 | 18 |
| C2-2648 | 2025-09-25 | 136 | 63 | 63 | 14 | 136 | 1552 | 23 | 150 | 157 | 7 | 23 | 63 | 136 | 19 |
| C2-2651 | 2025-09-29 | 31 | 65 | 65 | 15 | 31 | 1583 | 24 | 157 | 163 | 6 | 24 | 65 | 31 | 20 |
| C2-2653 | 2025-09-30 | 36 | 66 | 65 | 15 | 67 | 1619 | 25 | 163 | 167 | 4 | 25 | 66 | 36 | 20 |
| C2-2654 | 2025-10-06 | 26 | 70 | 70 | 16 | 26 | 1645 | 26 | 167 | 171 | 4 | 26 | 70 | 26 | 21 |
| C2-2655 | 2025-10-07 | 30 | 71 | 70 | 16 | 56 | 1675 | 27 | 171 | 180 | 9 | 27 | 71 | 30 | 21 |
| C2-2657 | 2025-10-08 | 29 | 72 | 70 | 16 | 85 | 1704 | 28 | 180 | 187 | 7 | 28 | 72 | 29 | 22 |
| C2-2659 | 2025-10-13 | 36 | 75 | 75 | 17 | 36 | 1740 | 29 | 187 | 198 | 11 | 29 | 75 | 36 | 23 |
| C2-2661 | 2025-10-15 | 40 | 77 | 75 | 17 | 76 | 1780 | 30 | 198 | 201 | 3 | 30 | 77 | 40 | 24 |
| C2-2663 | 2025-10-16 | 37 | 78 | 75 | 17 | 113 | 1817 | 31 | 201 | 208 | 7 | 31 | 78 | 37 | 24 |
| C2-2665 | 2025-10-20 | 56 | 80 | 80 | 18 | 56 | 1873 | 32 | 208 | 212 | 4 | 32 | 80 | 56 | 25 |
| C2-2667 | 2025-10-23 | 42 | 83 | 80 | 18 | 98 | 1915 | 33 | 212 | 221 | 9 | 33 | 83 | 42 | 26 |
| C2-2668 | 2025-10-28 | 67 | 86 | 86 | 19 | 67 | 1982 | 34 | 221 | 226 | 5 | 34 | 86 | 67 | 27 |
| C2-2671 | 2025-10-30 | 66 | 88 | 86 | 19 | 133 | 2048 | 35 | 226 | 233 | 7 | 35 | 88 | 66 | 28 |
| C2-2672 | 2025-11-03 | 44 | 90 | 90 | 20 | 44 | 2092 | 36 | 233 | 237 | 4 | 36 | 90 | 44 | 29 |
| C2-2674 | 2025-11-05 | 54 | 92 | 90 | 20 | 98 | 2146 | 37 | 237 | 245 | 8 | 37 | 92 | 54 | 30 |
| C2-2677 | 2025-11-10 | 45 | 95 | 95 | 21 | 45 | 2191 | 38 | 245 | 253 | 8 | 38 | 95 | 45 | 31 |
| C2-2678 | 2025-11-11 | 42 | 96 | 95 | 21 | 87 | 2233 | 39 | 253 | 261 | 8 | 39 | 96 | 42 | 31 |
| C2-2681 | 2025-11-17 | 64 | 100 | 100 | 22 | 64 | 2297 |   |   |   |   | 40 | 100 | 64 | 32 |
| C2-2682 | 2025-11-18 | 48 | 101 | 100 | 22 | 112 | 2345 |   |   |   |   | 41 | 101 | 48 | 32 |
| C2-2685 | 2025-11-24 | 31 | 105 | 105 | 23 | 31 | 2376 |   |   |   |   | 42 | 105 | 31 | 33 |
| C2-2686 | 2025-11-25 | 36 | 106 | 105 | 23 | 67 | 2412 |   |   |   |   | 43 | 106 | 36 | 33 |
| C2-2688 | 2025-12-02 | 41 | 111 | 111 | 24 | 41 | 2453 |   |   |   |   | 44 | 111 | 41 | 34 |

… (55 more rows and more columns in the original file)

**Sheet: Gas**

| What each recipe feeds and what leaves the pump |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flow in sccm is at 0 °C and 101.325 kPa, so 22,414 cm³ is one mole. The wet scrubber takes out HF, SiF4 and COF2. It does not take out CF4 or NF3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Molar volume, cm³/mol | 22414 | N2 purge, slm | 42 |   |   |   |   |   |   |   |   |   |   |   |
| Recipe | Etch gas | Fed, sccm | Leaving pump, sccm | Plasma, min | Process gas on, min | g/mol | Fed, g/run | Leaves pump, g/run | Share that gets through | Warming factor | kg CO2e per run, etch gas | O2, cm³ per run | Other gases and scrubber pump, kg CO2e per run | Note |
| STR-4 strip, today | CF4 | 450 | 365 | 110 | 118 | 88.0043 | 194.352 | 157.641 | 0.8111 | 6630 | 1045.16 | 154900 | 2.5223 | Exhaust test, 58 positions loaded |
| Trial S3 strip | CF4 | 200 | 138 | 165 | 173 | 88.0043 | 129.568 | 89.4021 | 0.69 | 6630 | 592.736 | 270400 | 2.8688 | Exhaust test. 1.7 at% Si left, limit 2.0 |
| Trial S2 strip | CF4 | 300 | 221.533 | 135 | 143 | 88.0043 | 159.016 | 117.424 | 0.7384 | 6630 | 778.522 | 208900 | 2.6483 | Never exhaust-tested. Outlet interpolated between S3 and STR-4 |
| Trial S4 strip | CF4 | 100 | 58 | 290 | 298 | 88.0043 | 113.863 | 66.0405 | 0.58 | 6630 | 437.849 | 499400 | 4.3599 | Fails release: 3.4 at% Si left, limit 2.0 |
| CLN-3 chamber clean, today | CF4 | 600 | 504 | 90 | 96 | 88.0043 | 212.021 | 178.097 | 0.84 | 6630 | 1180.79 | 126000 | 2.3625 | Exhaust test |
| NF3 strip | NF3 | 380 | 125 | 100 | 108 | 71.0019 | 120.374 | 39.5968 | 0.3289 | 16100 | 637.509 | 148400 | 1.9961 | Exhaust test, borrowed bottle. O2 assumed to fill to 1,800 sccm |
| NF3 chamber clean | NF3 | 380 | 125 | 90 | 96 | 71.0019 | 108.337 | 35.6372 | 0.3289 | 16100 | 573.758 | 145800 | 1.8038 | As above |
| Coating recipe DLN-7, other inputs per run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Input | Amount | Unit | Factor, kg CO2e/kg | kg CO2e per run | Where from |   |   |   |   |   |   |   |   |   |
| Argon | 0.0217 | kg | 0.29 | 0.0063 | Recipe card: etch and chromium steps |   |   |   |   |   |   |   |   |   |
| HMDSO | 0.055 | kg | 6.3 | 0.3465 | 22 g/h for 150 min |   |   |   |   |   |   |   |   |   |
| Acetylene | 0.0314 | kg | 4.2 | 0.1317 | 180 sccm for 150 min |   |   |   |   |   |   |   |   |   |
| Chromium target | 0.011 | kg | 27 | 0.297 | About 11 g a run |   |   |   |   |   |   |   |   |   |
| Nitrogen purge | 10.6034 | kg | 0.22 | 2.3328 | 42 slm while process gas is on |   |   |   |   |   |   |   |   |   |
| Total |   |   |   | 3.1143 |   |   |   |   |   |   |   |   |   |   |
| Process gas on, min | 202 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By-products. COF2, SiF4 and HF have little or no warming effect and the scrubber takes them out. C2F6 was below 0.5 sccm in every run, under 0.4% of the CF4 effect, so it is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cases**

| Every case, worked in full, one per column |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column starts from the case named in row 4. Orange cells are what that case changes. Column D is yours: overtype any blue cell. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Inputs | Inputs | from Today | from Today | from Today | from Today | from Today | from Today | from Today | from Today | from Today | from Today | from Today | from Today |
| Case | Unit | Today | Your case | A as written: wait for 144 | A with a 3-day limit | B leaner recipe, S3 | C burner | D switch to NF3 | E certificates | A + B | A + recipe S2 (fallback) | A + D | A + B + C | No recoats: new coated tool each edge | Compressor, low |
| Grid factor | kg/kWh | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 |
| Machine electricity, uncoated | kWh/pc | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 | 0.9352 |
| Machine electricity, DLN | kWh/pc | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 | 0.6663 |
| Compressor power | kW/scfm | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.16 |
| Scrap rate, uncoated |   | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 |
| Scrap rate, DLN |   | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 |
| Good pieces per edge, uncoated | pieces | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 | 60.1149 |
| Edges per tool, uncoated |   | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 | 3.7 |
| Good pieces per edge, DLN | pieces | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 118.092 | 124.85 | 118.092 |
| Edges per tool, DLN |   | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 3.8 | 1 | 3.8 |
| Carbide rod | kg/kg | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| Carbide scrap credit | kg/kg | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Positions per strip run |   | 56.9394 | 56.9394 | 144 | 104.389 | 56.9394 | 56.9394 | 56.9394 | 56.9394 | 104.389 | 104.389 | 104.389 | 104.389 | 56.9394 | 56.9394 |
| Positions per coating run |   | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 | 107.657 |
| Strip: etch gas leaving the pump | g/run | 157.641 | 157.641 | 157.641 | 157.641 | 89.4021 | 157.641 | 39.5968 | 157.641 | 89.4021 | 117.424 | 39.5968 | 89.4021 | 157.641 | 157.641 |
| Strip: warming factor | kg/kg | 6630 | 6630 | 6630 | 6630 | 6630 | 6630 | 16100 | 6630 | 6630 | 6630 | 16100 | 6630 | 6630 | 6630 |
| Strip: other gases | kg/run | 2.5223 | 2.5223 | 2.5223 | 2.5223 | 2.8688 | 2.5223 | 1.9961 | 2.5223 | 2.8688 | 2.6483 | 1.9961 | 2.8688 | 2.5223 | 2.5223 |
| Strip: electricity | kWh/run | 51.7333 | 51.7333 | 51.7333 | 51.7333 | 78.7333 | 51.7333 | 46.8333 | 51.7333 | 78.7333 | 63.7333 | 46.8333 | 78.7333 | 51.7333 | 51.7333 |
| Strip: process gas on | min | 118 | 118 | 118 | 118 | 173 | 118 | 108 | 118 | 173 | 143 | 108 | 173 | 118 | 118 |
| Clean: etch gas leaving the pump | g/run | 178.097 | 178.097 | 178.097 | 178.097 | 178.097 | 178.097 | 35.6372 | 178.097 | 178.097 | 178.097 | 35.6372 | 178.097 | 178.097 | 178.097 |
| Clean: warming factor | kg/kg | 6630 | 6630 | 6630 | 6630 | 6630 | 6630 | 16100 | 6630 | 6630 | 6630 | 16100 | 6630 | 6630 | 6630 |
| Clean: other gases | kg/run | 2.3625 | 2.3625 | 2.3625 | 2.3625 | 2.3625 | 2.3625 | 1.8038 | 2.3625 | 2.3625 | 2.3625 | 1.8038 | 2.3625 | 2.3625 | 2.3625 |
| Standby electricity | kWh/position | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 | 0.5408 |
| Share of etch gas destroyed by a burner |   | 0 | 0 | 0 | 0 | 0 | 0.9 | 0 | 0 | 0 | 0 | 0 | 0.9 | 0 | 0 |
| Burner gas | m3/h | 0 | 0 | 0 | 0 | 0 | 1.5 | 0 | 0 | 0 | 0 | 0 | 1.5 | 0 | 0 |
| Extra days held before strip | working days | 0 | 0 | 12 | 3 | 0 | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 0 | 0 |
| One-time cost | \$ | 0 | 0 | 3800 | 3800 | 6500 | 66000 | 37500 | 0 | 10300 | 10300 | 41300 | 76300 | 0 | 0 |
| Yearly cost | \$ | 0 | 0 | 0 | 0 | 0 | 2900 | 0 | 1900 | 0 | 0 | 0 | 2900 | 0 | 0 |
| Per tool, kg CO2e |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod and grinding, one new tool |   | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 | 4.502 |
| One regrind |   | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 | 0.5035 |
| One van trip |   | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 | 0.1695 |
| One coat: chamber-clean gas share |   | 2.742 | 2.742 | 2.742 | 2.742 | 2.742 | 0.2742 | 1.3324 | 2.742 | 2.742 | 2.742 | 1.3324 | 0.2742 | 2.742 | 2.742 |
| One coat: electricity, other gases, wash |   | 1.0182 | 1.0182 | 1.0182 | 1.0182 | 1.0182 | 1.1467 | 1.0169 | 1.0182 | 1.0182 | 1.0182 | 1.0169 | 1.1467 | 1.0182 | 1.0182 |
| One strip: etch gas |   | 18.3557 | 18.3557 | 7.2581 | 10.0122 | 10.4099 | 1.8356 | 11.1963 | 18.3557 | 5.6781 | 7.4579 | 6.1071 | 0.5678 | 18.3557 | 18.3557 |
| One strip: electricity and other gases |   | 0.8192 | 0.8192 | 0.4972 | 0.5771 | 1.0798 | 0.9462 | 0.7638 | 0.8192 | 0.7193 | 0.64 | 0.5469 | 0.8208 | 0.8192 | 0.8192 |
| Per 1,000 good brackets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New uncoated tools |   | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 | 4.4959 |
| Uncoated edges |   | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 | 16.6348 |
| New DLN tools |   | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 2.2284 | 8.0096 | 2.2284 |
| DLN edges (coats) |   | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.468 | 8.0096 | 8.468 |
| kg CO2e per 1,000 good brackets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uncoated: rod and grinding |   | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 | 20.2405 |
| Uncoated: machine electricity |   | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 | 498.204 |
| Uncoated: coolant |   | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 | 23.3997 |
| Uncoated: regrind |   | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 | 6.1119 |
| Uncoated: van |   | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 | 2.8202 |
| Uncoated: extra scrapped brackets against DLN |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UNCOATED TOTAL |   | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 | 550.776 |
| DLN: rod and grinding |   | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 10.0323 | 36.0593 | 10.0323 |
| DLN: machine electricity |   | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 | 354.959 |
| DLN: shop air for MQL |   | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 59.0969 | 47.2775 |
| DLN: MQL oil |   | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 | 8.2341 |
| DLN: strip gas |   | 114.531 | 114.531 | 45.2871 | 62.4716 | 64.9534 | 11.4531 | 69.8598 | 114.531 | 35.4291 | 46.534 | 38.1053 | 3.5429 | 0 | 114.531 |
| DLN: strip electricity and other gases |   | 5.1116 | 5.1116 | 3.1024 | 3.601 | 6.7374 | 5.9036 | 4.7658 | 5.1116 | 4.4878 | 3.9936 | 3.4124 | 5.1212 | 0 | 5.1116 |
| DLN: chamber-clean gas |   | 23.2192 | 23.2192 | 23.2192 | 23.2192 | 23.2192 | 2.3219 | 11.2825 | 23.2192 | 23.2192 | 23.2192 | 11.2825 | 2.3219 | 21.9624 | 23.2192 |

… (12 more rows and more columns in the original file)

**Sheet: Factors**

| Emission factor library 2026-1 (copied), kg CO2e per unit |   |   |   |   |   |
|---|---|---|---|---|---|
| Rock River Manufacturing Resource Center. The library holds no 100-year warming factor for CF4 or NF3; those are on Inputs. |   |   |   |   |   |
| Code | Item | Unit | kg CO2e per unit | Covers | Remarks |
| M-014 | Cemented carbide rod, 10% Co, 60% recycled feed | kg | 22 | Cradle to gate | Recycled feed enters free of burden (cut-off) |
| M-015 | Cemented carbide scrap, virgin carbide avoided | kg | -19 | Credit | Per kg scrap sent |
| M-022 | Aluminum plate 7075-T651 | kg | 9.8 | Cradle to gate | North American mix |
| M-023 | Aluminum scrap, primary avoided | kg | -6.9 | Credit | Clean segregated chip |
| M-031 | Tool steel bar, H13 | kg | 4.1 | Cradle to gate |   |
| M-040 | Chromium sputter target | kg | 27 | Cradle to gate |   |
| G-001 | Argon, bulk liquid | kg | 0.29 | Cradle to gate |   |
| G-002 | Oxygen, cylinder | kg | 0.41 | Cradle to gate |   |
| G-003 | Nitrogen, bulk liquid | kg | 0.22 | Cradle to gate |   |
| G-004 | Acetylene, dissolved | kg | 4.2 | Cradle to gate |   |
| G-009 | Compressed specialty gas, not otherwise listed | kg | 5.5 | Cradle to gate |   |
| C-003 | Organosilicon precursor (HMDSO, TMS) | kg | 6.3 | Cradle to gate |   |
| C-010 | Alkaline wash concentrate | kg | 1.6 | Cradle to gate |   |
| C-014 | Semi-synthetic coolant concentrate | L | 2.7 | Cradle to gate |   |
| C-015 | Ester oil for minimum-quantity lubrication | L | 2.4 | Cradle to gate |   |
| W-001 | City water, supplied and treated | L | 0.0004 | Supply and sewer |   |
| W-002 | DI water | L | 0.0016 | Cradle to gate |   |
| W-006 | Spent coolant, hauled and treated | L | 0.14 | End of life |   |
| W-009 | Industrial dust or filter, drummed, landfill | kg | 0.35 | End of life |   |
| W-010 | Hazardous waste incineration | kg | 2.1 | End of life |   |
| T-001 | Cargo van, gasoline | mile | 0.58 | Fuel cycle and tailpipe |   |
| T-004 | Heavy truck | ton-mile | 0.17 | Fuel cycle and tailpipe |   |
| F-001 | Natural gas, burned | m3 | 2.45 | Fuel cycle and combustion |   |
| F-003 | Propane, burned | kg | 3.5 | Fuel cycle and combustion |   |
| Subregion | At the power plant stack | Delivered to the meter, full fuel cycle |   |   |   |
| CAMX | 0.226 | 0.283 |   |   |   |
| ERCT | 0.35 | 0.419 |   |   |   |
| MROE | 0.673 | 0.768 |   |   |   |
| MROW | 0.427 | 0.498 |   |   |   |
| NWPP | 0.275 | 0.327 |   |   |   |
| NYUP | 0.125 | 0.166 |   |   |   |
| RFCE | 0.298 | 0.361 |   |   |   |
| RFCM | 0.556 | 0.643 |   |   |   |
| RFCW | 0.455 | 0.53 |   |   |   |
| SRMV | 0.336 | 0.407 |   |   |   |
| SRMW | 0.622 | 0.711 |   |   |   |
| SRTV | 0.425 | 0.494 |   |   |   |
| US average | 0.375 | 0.444 |   |   |   |

… (5 more sheets in the original file: D\_RunLog, D\_Meter\_CF4, D\_Crib, D\_Edges, D\_Power)

## DLN\_end\_mill\_footprint\_report.docx

[Open the file](output/DLN_end_mill_footprint_report.docx) · Word document, 188 KB

*Compared with the uncoated tool it replaces on Latham bracket LB-2207, Op 20, Loves Park. Sinnissippi Tool Coating, Inc., Rockford, IL. July 2026. For Latham supplier guide SFG-03.*

#### 1. The answer

**As we run things today, our coated tool has a 6.8% higher footprint than the uncoated one: 588 against 551 kg CO₂e for every 1,000 good brackets.** (CO₂e counts all greenhouse gases as the equal weight of carbon dioxide.) That is Latham Band 4, just past the 5% line. Allowing for what we know only roughly, the true figure lies between about 2% and 12% higher. That reaches into Band 3. It does not reach a saving. On Latham's older machine the two tools might come out about level, but the DLN tool has not been run there.

**With two changes to our strip process it would be 7.6% lower, Band 2.** Band 2 earns Latham's preferred status. The range is about 4% to 11% lower, so Band 2 is likely but not certain.

- **What drives it.** The coated tool lasts twice as long and saves 99 kg at Latham's machine. We give back 138 kg as CF₄, the gas we use to strip returned tools and clean the coater. One kilogram of CF₄ warms the climate as much as 6,630 kg of CO₂, most of it goes through the process unused, and our wet scrubber does not catch it.

- **What to do this fiscal year.** Ideas A and B from the shop list, for \$10,300 in all. Hold returned tools for up to three working days so that each strip is fuller (A), and use the leaner strip recipe (B). Door to door goes from 5 to 8 working days, inside the 10 we promise.

- **Recoat or new tool?** Recoating does not always win. Today one trip through strip, regrind and recoat costs 23.6 kg CO₂e. A new coated tool costs 8.4 kg. The new tool still wins after A and B, 8.4 against 10.8.

- **Nanomaterial.** The film does come off, in use and in our shop. We can say how much at most and where it goes. Nobody has measured particles at any stage.

|                    | **Uncoated** | **DLN today** | **DLN with A and B** |
|--------------------|--------------|---------------|----------------------|
| Footprint, kg CO₂e | 551          | 588           | 509                  |
| Against uncoated   |              | +6.8%         | −7.6%                |
| Likely range       |              | +2% to +12%   | −11% to −4%          |
| Latham band        |              | **4**         | **2**                |

Table 1. Result per 1,000 good brackets

**Next steps.** Ideas A and B start once Olga approves the \$10,300. Latham gets today's figure by 14 August, with the A and B figure beside it marked as a projection for a full year of running. Neither change will have run long enough by then to be claimed.

#### 2. What we compared

The job is 1,000 good brackets through Op 20 at Loves Park. One case uses our DLN tool (DLN is diamond-like nanocomposite, a hard film about 2.2 micrometers thick) with minimum-quantity lubrication, or MQL: a little oil carried in compressed air. The other uses the uncoated tool with flood coolant, because it cannot run on MQL. We count the carbide, grinding, coating, machining, coolant, regrinding, recoating, van trips and end of life. The bracket itself is the same in both cases and is left out.

- **Tool life** comes from Latham's crib history: 40 tools of each kind, first issue to scrap. The DLN tool makes 118 good brackets per edge and the uncoated tool 60.

- **Coater gas and power** come from our run log for July 2025 to June 2026, recipe cards, meter and the April exhaust test. Each run is shared equally over the tools in it. Gas worked out from the recipes is within 2% of the cylinder weights.

- **Electricity** uses the factor for our local grid (the RFC West region, which covers both towns), delivered to the meter: 0.53 kg per kWh. Other factors are from the Rock River library, 2026-1.

- **CF₄ is kept in.** The guide lets us skip inputs under 1% of mass. CF₄ is about 0.3% of the mass but 23% of our footprint. Leaving it out would put us in Band 1 on paper.

- **No scrap credit for carbide.** Our rod is already counted as 60% recycled at no burden. A credit on top would count the same recycling twice.

#### 3. Where today's footprint comes from

Figure 1. Footprint by source

(picture: Stacked bars. Uncoated 551, DLN today 588, DLN with ideas A and B 509 kg CO2e per 1,000 good brackets. CF4 is 138 kg of the DLN total today.)

| **Stage**      | **Uncoated** | **DLN today** | **Difference** | **What is in it**                                                     |
|----------------|--------------|---------------|----------------|-----------------------------------------------------------------------|
| Raw material   | 14.0         | 7.0           | −7.1           | Carbide rod                                                           |
| Manufacture    | 7.0          | 11.8          | +4.9           | Grinding, first coat, delivery                                        |
| Use            | 521.6        | 422.3         | −99.3          | Machine electricity, shop air, coolant and oil                        |
| Reconditioning | 8.2          | 147.3         | +139.1         | Strip, regrind, recoat, van                                           |
| End of life    | 0.0          | 0.0           | 0.0            | Tools and swarf go to the rod supplier for recycling; no credit taken |
| **Total**      | **550.8**    | **588.4**     | **+37.6**      |                                                                       |

Table 2. Footprint by life cycle stage, kg CO₂e per 1,000 good brackets

Three figures here differ from ones already in circulation.

- **Energy at the machine is down 29%, not 48%.** The June trial ran the old tool on a 2006 machine and ours on a 2023 one. Tunde Ryan also ran 15 pieces with the old tool on the newer machine. Against those, the saving is 29% at the machine. MQL also needs compressed air that the power logger could not see. With that counted, the saving is 17%.

- **The tool lasts 2.0 times as long, not three.** That holds per edge and over the whole life of the tool. Many crib entries are job changes where the same edge goes back out, so we added those up.

- **There is no scrap saving.** The trial lost 2 of 40 brackets with the old tool and none of 48 with ours. With equal tools, chance alone would do that one time in five. Over 27,000 brackets in the crib history the rates are 0.46% uncoated and 0.54% DLN, which is no real difference.

#### 4. What to change this year

Strips and chamber cleans released 20 kg of CF₄ last year, or 134 tonnes CO₂e. We strip returns as they land, so a fixture that holds 144 averages 57. The gas is the same either way.

| **Idea**                          | **One-time cost, plus any yearly** | **Days door to door** | **DLN against uncoated** | **Band** | **Shop saving, t CO₂e a year** | **Our call**                    |
|-----------------------------------|------------------------------------|-----------------------|--------------------------|----------|--------------------------------|---------------------------------|
| A as written: wait for a full 144 | \$3,800                            | 17                    | −6.1%                    | 2        | 64                             | No. Breaks the 10-day promise   |
| A, three-day limit                | \$3,800                            | 8                     | −2.9%                    | 3        | 48                             | **Do**                          |
| B, leaner recipe (S3)             | \$6,500                            | 5                     | −1.9%                    | 3        | 43                             | **Do**                          |
| **A and B together**              | **\$10,300**                       | **8**                 | **−7.6%**                | **2**    | **72**                         | **Recommended**                 |
| D, switch to NF₃                  | \$37,500                           | 5                     | −3.5%                    | 3        | 57                             | No. Costs more, saves less      |
| A and D together                  | \$41,300                           | 8                     | −9.5%                    | 2        | 86                             | No. Over this year's money      |
| C, burner on the exhaust          | \$66,000 + \$2,900 a year          | 5                     | −15.3%                   | 1        | 119                            | Not this year. Over the money   |
| A, B and C together               | \$76,300 + \$2,900 a year          | 8                     | −16.9%                   | 1        | 127                            | Next capital request            |
| E, renewable certificates         | \$1,900 a year                     | 5                     | +6.8%                    | 4        | 0                              | No. Does not count in the score |

Table 3. The shop's ideas, each worked through the whole model

**A, with a limit.** If every strip waited for 144 tools, the first tool in would wait 6.7 working days on average and 12 at worst. That breaks the 10-day promise on 24 of 39 fixtures. So we set a rule: strip when the fixture is full, or when the oldest tool has waited three working days. Replaying last year's returns, that cuts strips from 99 to 54 a year and lifts the average load to 104. Two days stay in hand.

**B, recipe S3.** It cuts CF₄ released per strip by 43%. It leaves 1.7% residual silicon on the carbide against a release limit of 2.0%, so the margin is thin. It was tried only on coupons and scrap tools and must pass requalification on a full fixture. The leanest recipe, S4, fails at 3.4%. If S3 fails, S2 with A gives about 5.7% lower, only just Band 2, and its exhaust has not been tested.

**D, NF₃.** In the April test a third of it still left the pump unused, and it warms 16,100 times as much as CO₂. **C, the burner,** is the only single idea that reaches Band 1, at −15.3%, and that rests on a vendor figure of 90% CF₄ destroyed. **E, certificates,** may be noted, but Latham scores on the local grid.

#### 5. Is recoating better than a new tool?

Not as a rule. A regrind saves the carbide and costs almost nothing; for the uncoated tool it always wins (0.7 kg against 4.7). For the coated tool, the strip comes first, and today its gas alone is 18.4 kg a tool. A new tool needs 4.5 kg of carbide and grinding.

Figure 2. One recoat trip against one new coated tool

(picture: Bars. Today recoat 23.6 and new 8.4 kg CO2e. After A and B 10.8 and 8.4. With burner only 4.9 and 6.1.)

No load fixes this with today's recipe or with S3: the strip would need 290 or 172 tools in a fixture that holds 144. With a burner the recoat wins once about 38 tools are loaded. Recoated edges also make slightly fewer brackets, 116 against 125 for a first edge.

This raises an option that is not on the list: sell Latham a new coated tool each time. It works out 11.1% below uncoated, also Band 2. We do not recommend it on this study alone. It uses 3.6 times the carbide, we have not priced it, and the air gains only if we then run fewer strips.

#### 6. How sure we are

The result turns on a few things. Table 4 shows how far each one moves it.

| **Assumption or input**                                                      | **Today**      | **With A and B** |
|------------------------------------------------------------------------------|----------------|------------------|
| **Main result**                                                              | **+6.8%**      | **−7.6%**        |
| Compressor power for MQL air. Assumed 0.20 kW per scfm; tried 0.16 to 0.25   | +4.7% to +9.5% | −9.8% to −5.0%   |
| Old tool's energy on the newer machine. Only 15 pieces on one day; tried ±3% | +4.0% to +9.8% | −10.1% to −5.1%  |
| CF₄ leaving the pump. Exhaust test is good to ±8%                            | +4.8% to +8.8% | −8.5% to −6.8%   |
| Tools per strip, ±10%                                                        | +4.9% to +9.2% | −8.3% to −6.9%   |
| DLN life per edge, ±2 standard errors                                        | +5.9% to +7.8% | −8.1% to −7.1%   |
| Both tools on the older machine (estimated; DLN has not run there)           | −2.1%          | −12.9%           |
| Grid factor at the power plant only                                          | +10.1%         | −6.5%            |
| Gas left in returned CF₄ bottles is vented by the vendor                     | +9.0%          | −6.6%            |
| Credit taken for carbide scrap                                               | +8.1%          | −6.7%            |

Table 4. What moves the result: DLN against uncoated

A compressor figure below 0.17 kW per scfm would put today's result in Band 3. One above 0.25 would put A and B there too. If Latham makes these brackets on the older machine, the two tools come out about level today. Two checks would settle most of this: Latham's compressor power, and a repeat run of both tools on the same machine with an air meter fitted.

#### 7. Nanomaterial: what comes off and where it goes

The film is a solid layer with a structure 3 to 8 nanometers across. It is not made of loose particles. One tool carries about 9 mg. We have no measurement of the size or number of any particles it sheds.

| **Stage**         | **What we know**                                                                                                | **Where it goes**                                                                                                               | **What we do not know**                                             |
|-------------------|-----------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| Coating           | About 1% of the 86 g of film-forming feed in a run ends up on tools                                             | Chamber walls, dust, pump exhaust                                                                                               | Particles in the exhaust. The April test did not cover coating runs |
| Chamber clean     | About 40 g of fine silicon-oxygen-carbon dust each time, 1.1 kg a year. That is ten times the film on the tools | HEPA vacuum, then drum DR-3. The operator wears a P100 mask, gloves and sleeves                                                 | Particle size, and what the operator breathes                       |
| Use at Latham     | Film wears off. At most 78 mg per 1,000 brackets, if all of it went                                             | Chips, oil mist, bracket surface                                                                                                | How much really comes off, its size, and whether it is in the mist  |
| Strip and regrind | All remaining film is removed, at most 58 mg per 1,000 brackets. Some silicon stays on the carbide              | Turned mostly to gas. The scrubber takes out 99.1% of water-soluble fluoride. Silicon left on the tool goes into grinding swarf | Particles after the scrubber. Nothing has been sampled there        |
| End of life       | Last coat stays on, at most 21 mg per 1,000 brackets                                                            | Rod supplier, with the carbide                                                                                                  | What happens to it in recycling                                     |

Table 5. Film releases by stage

We suggest three measurements: an air sample on the operator during a chamber clean, a particle count on the pump exhaust during a coating run, and a mist sample at Latham's machine. Our shop can also measure the film left on returned tools, which would replace the "at most" figures. Until then we cannot call the tool safe or unsafe on nano grounds.

#### 8. Limits, and before anything is printed

This study follows the structure of ISO 14040 and 14044. It covers climate only and has had no outside review. Latham plans to print each supplier's band and percentage in a public report. ISO 14044 asks for a critical review by a panel, and for more than one kind of impact, before a comparison between products goes to the public. **We ask Latham how it will handle that, and that our figure not be printed until it is settled.**

| **Assumption**                                                              | **Why**                                                                       | **Does it matter?**                                 |
|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------|
| Plant compressor draws 0.20 kW per scfm                                     | Nobody measured it. Typical for a screw compressor near 100 psi               | **Yes.** It can move today between Bands 3 and 4    |
| CF₄ warms 6,630 times as much as CO₂                                        | Fifth Assessment Report, as the guide asks. The library does not list it      | A little. The newer value, 7,380, gives +9.7% today |
| All CF₄ leaving the pump reaches the air                                    | The scrubber certificate covers water-soluble fluoride. CF₄ does not dissolve | **Yes.** It is why the strip costs so much          |
| Scrap is the same for both tools                                            | Crib history shows no real difference                                         | A little. Each tool's own crib rate gives +8.9%     |
| Coater standby power is shared over every tool                              | The meter reads half as much again as the logged runs                         | Hardly. Leaving it out gives +6.1%                  |
| Crib pieces are like LB-2207 pieces, and both tools start from the same rod | The records do not say otherwise                                              | Cannot be tested from the records                   |
| Packing, rod delivery and scrubber chemicals left out                       | No records; small and much the same for both tools                            | Not expected to                                     |

Table 6. Assumptions we made, and whether they matter

Every input and its source is in the workbook, DLN_end_mill_footprint_model.xlsx.

##### What happens next

| **Action**                                                                                       | **Who**            | **When**                       |
|--------------------------------------------------------------------------------------------------|--------------------|--------------------------------|
| Approve A and B, \$10,300                                                                        | Olga               | Before either can start        |
| Send Latham today's figure, the projection and this report                                       | Mei                | By 14 August                   |
| Order the spare rings, then start the three-day rule                                             | Bobby              | Once approved                  |
| Requalify recipe S3 on a full fixture: residual silicon, film adhesion and a repeat exhaust test | Samantha           | Before S3 goes into production |
| Find the compressor power and repeat the trial with both tools on one machine                    | Latham, Tunde Ryan | Before the figure is updated   |
| Take the three particle samples in section 7                                                     | To be agreed       | This fiscal year               |

Table 7. Actions, with suggested owners

#### Sinnissippi only: the flyer

**Take this page out before the report goes to Latham.**

Bruce, the flyer cannot run as written. Four of its claims are wrong, and no footprint claim is open to us yet. There is wording you can use now, below.

| **Draft says**                                                      | **Print it?** | **Why**                                                                                                                                                         |
|---------------------------------------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "Cut your machining carbon footprint nearly in half"                | No            | The 48% is electricity on two different machines. On the same machine it is 29%, or 17% with shop air. Over the whole life cycle our tool is 6.8% higher today. |
| "Three times the tool life"                                         | No. Say twice | 118 good parts per edge against 60. Per tool, 449 against 222.                                                                                                  |
| "Recoat, don't replace: every trip back is greener than a new tool" | No            | Today it is the other way round: 23.6 kg CO₂e a trip against 8.4 for a new tool. A and B do not change that.                                                    |
| "Nano-safe: nothing comes off"                                      | No            | Film wears off in use and we strip off the rest. Nobody has tested whether what comes off is safe.                                                              |
| Scrap savings (your email)                                          | No            | Two brackets in one trial. 27,000 brackets of crib history show no difference.                                                                                  |

Table 8. The draft, claim by claim

##### Wording you can print now

> "In aluminum milling at a customer's plant, our DLN-coated half-inch end mills made about twice as many good parts per edge as the uncoated tools they replaced (118 against 60, averaged over the full life of 40 tools of each). In a trial on one part, the DLN tool ran at a higher feed on minimum-quantity lubrication and took 7.7 minutes a part. The uncoated tool took 9.6 minutes on flood coolant."

The data are Latham's, so get Latham's permission first, and do not name them without it. Keep the numbers as they are; do not round up. Do not add "green", "low-carbon" or an energy figure next to it.

##### After A and B are running

The 7.6% is a projection. It can go in print only once both changes are running, the result has been measured, and the study has had the ISO 14044 panel review. Even then it would cover this one job, not "your" machining.

##### Two other points

- **Band 1.** Olivia has been told to expect Band 1. Today is Band 4, and the best we can fund this year is Band 2. Someone should tell her before she opens this report.

- **Money.** A is \$3,800 and B is \$6,500, which is Bobby's own estimate. That leaves \$29,700 of the \$40,000. A with D comes to \$41,300, over the limit. D alone fits but does less than A and B. The turnaround you asked us to protect stays inside ten days. The repeat exhaust test and the particle samples are not priced, so get quotes before the rest is spent.
