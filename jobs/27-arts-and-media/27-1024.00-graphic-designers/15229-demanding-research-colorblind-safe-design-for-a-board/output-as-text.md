# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Upbound\_color\_and\_costing.xlsx

[Open the file](output/Upbound_color_and_costing.xlsx) · Excel workbook, 161 KB

**Sheet: Read me**

| Upbound second printing: color comparisons and costing |   |
|---|---|
| Working file behind the report. Yellow cells are inputs. Everything else is a live formula unless the sheet says otherwise. |   |
| What is here |   |
| Order | Dye number for every ship and cargo, the five press sheets, the four deck marks. This is what goes to Minh. |
| Costing | Built from Longwell quote LP-26-3371-C. Change an input and the total, the headroom and the 70/30 split follow. |
| Options priced | What each thing we turned down would have cost. |
| Pairs | Every ship against every ship (and the black Winter Layup ship), every cargo against every cargo, for the first printing, Palette B and the second printing. |
| Against the board | Every ship against every lake, every cargo against the port pad. |
| Dye screen | Every stock dye tested against the three cargo dyes that cannot move, and against the lakes. Shows why the choice is so narrow. |
| Set search | Every set of ship dyes whose names stay true to the rulebook, ranked. Values from a script, not formulas. |
| Huewright check | Our model run on Huewright's own hex values. It reproduces their numbers, then runs the check they did not. |
| Sessions | Emma's log, tallied with formulas from the Log sheet (her data, unchanged). |
| Buyers | The colorblind-buyer estimate. |
| Marks | Sizes, line and gap widths, contrast, and how alike the marks get when turned. |
| Colors, Model | The arithmetic. Colors holds one row per color and each step from CIELAB to what each player sees. |
| How a number is made |   |
| 1 | Start from Longwell's measured CIELAB value (D50) for the dye, not from a screen swatch. Board areas use Jorge's spectro readings of 14 October. |
| 2 | Convert to linear RGB (Bradford D50 to D65). Apply the Machado, Oliveira and Fernandes 2009 matrix at full severity for protan, deutan or tritan. Clip to 0 to 1. Convert back to CIELAB, D50. |
| 3 | Difference is the straight-line distance in CIELAB (dE\*ab, 1976), the measure Huewright and Longwell's tolerance both use. 0 is identical. |
| 4 | Pass line is 20, the same as Huewright's, so the results can be laid side by side. It is a floor and not a guarantee: in Emma's log a protan player took a red ship for a black one at 23.7, and protan players mixed up red and green at 27.7. |
| 5 | Batch drift: Longwell allows 3.0 on each color. Two colors can drift toward each other, so the worst case is the number less 6. |
| Limits | Full severity is the hard case; most colorblind players have a milder form. The tritan matrix is the least certain of the three. The model assumes good light. It does not model warm bulbs, so lightness difference (L\*) is shown beside every pair. |

**Sheet: Order**

| The order: for Longwell |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dye numbers and deck marks by 4 December 2026. Print files by 11 December 2026. |   |   |   |   |   |   |
| Part | Now | Second printing | Changed? | Pieces in the run | Mark | Note |
| Ship, red | 11 Cardinal Red | 11 Cardinal Red | same | 30000 | ring, white |   |
| Ship, green | 24 Leaf Green | 23 Mint | CHANGE | 30000 | compass star, black | Light green. The rulebook says green and it is |
| Ship, blue | 20 Royal Blue | 20 Royal Blue | same | 30000 | disc, white |   |
| Ship, yellow | 07 Sun Yellow | 07 Sun Yellow | same | 30000 | none | Blank on purpose |
| Ship, purple | 16 Violet | 17 Plum | CHANGE | 30000 | bow tie, white | Dark purple |
| Cargo, iron ore | 10 Rust | 16 Violet | CHANGE | 90000 | none on the cube | No longer rust colored |
| Cargo, coal | 01 Black | 01 Black | same | 90000 | none on the cube |   |
| Cargo, stone | 03 Pebble Grey | 04 Signal White | CHANGE | 70000 | none on the cube | Two coats, same price |
| Cargo, grain | 06 Straw | 06 Straw | same | 70000 | none on the cube |   |
| Cargo, lumber | 24 Leaf Green | 24 Leaf Green | same | 70000 | none on the cube | Must not move: Winter Layup adds 8 plain cubes of this dye |
| Cargo, salt | 14 Rose Pink | 14 Rose Pink | same | 50000 | none on the cube | Must not move: Winter Layup adds 8 plain cubes of this dye |
| Press sheet | What is on it | Change? |   |   |   | What changes |
| 1 | Game board | NEW PLATES |   |   |   | Ore and stone squares take the new colors. Mark in every port square and market square. Market squares get a cream outline so coal shows on the dark strip |
| 2 | Contract cards 1 to 45 | NEW PLATES |   |   |   | As sheet 1 for the squares. Squares spread to 10.6 mm apart. Cargo name under each on the black plate, English or German |
| 3 | Contract cards 46 to 90 | NEW PLATES |   |   |   | As sheet 2 |
| 4 | Event cards | held plates |   |   |   | Already in words |
| 5 | Player boards | NEW PLATES |   |   |   | Strip squares and marks. Border colors for green (23) and purple (17). Small ship with its mark beside the three hold squares |
| 6 | Demand tokens, coins | NEW PLATES |   |   |   | Mark in each dot. Coins unchanged |
| 7 | Rulebook | held plates |   |   |   | v1.4 stays true word for word |
| 8 | Box | held plates |   |   |   | No claim, no badge |
| Print target | Match the square to the dye | L\* | a\* | b\* | Screen hex |   |
| iron ore | 16 Violet | 39.8 | 32 | -38.5 | #774A9E |   |
| coal | 01 Black | 17.2 | 0.6 | 0.4 | #2B2A2A | Existing swatch stays |
| stone | 04 Signal White | 92.4 | -0.6 | 3.1 | #EAE9E3 |   |
| grain | 06 Straw | 84.1 | 1.2 | 41.5 | #E8D082 | Existing swatch stays |
| lumber | 24 Leaf Green | 50.4 | -35.8 | 31 | #3D873F | Existing swatch stays |
| salt | 14 Rose Pink | 70.5 | 27.5 | 4.2 | #DD99A6 | Existing swatch stays |

**Sheet: Costing**

| Cost of the second printing changes |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices from Longwell LP-26-3371-C, 3 November 2026. USD, ex works, whole run. |   |   |   |   |   |
| Input | Value |   |   |   | Source |
| Copies, English | 3500 |   |   |   | Parts list |
| Copies, German | 1500 |   |   |   | Sven Burton, 29 Oct |
| Copies, total | 5000 |   |   |   |   |
| Ceiling for the run | 1750 |   |   |   | Alice Russell, 9 Nov |
| New plates, per press sheet | 185 |   |   |   | Quote section 1 |
| Pad print set-up, per design and face | 45 |   |   |   | Quote section 3 |
| Pad print, per piece and face | 0.0045 |   |   |   | Quote section 3 |
| Ships per fleet per copy | 6 |   |   |   | Parts list rev F |
| Stock dye change | 0 |   |   |   | Quote section 2 |
| What we do | Units | Pieces | Set-up or plates | Printing | Why |
| Sheet 1, game board | 1 |   | 185 |   | New stone and ore squares, marks on every port square and on the market strip |
| Sheet 2, contract cards 1 to 45 | 1 |   | 185 |   | New squares, marks, cargo name under each square |
| Sheet 3, contract cards 46 to 90 | 1 |   | 185 |   | As sheet 2 |
| Sheet 5, player boards | 1 |   | 185 |   | New squares and marks on the strip, borders for green and purple, small marked ship |
| Sheet 6, demand tokens and coins | 1 |   | 185 |   | New dots and marks. Coins unchanged |
| Deck mark, red ship: ring | 1 | 30000 | 45 | 135 | Splits red from black (23.7) and from everything in poor light |
| Deck mark, green ship: compass star | 1 | 30000 | 45 | 135 | Splits green from yellow when color is gone |
| Deck mark, blue ship: disc | 1 | 30000 | 45 | 135 | Splits blue from purple under warm bulbs |
| Deck mark, purple ship: bow tie | 1 | 30000 | 45 | 135 | Splits purple from black (16.0), the one pair the dyes cannot fix |
| Stock dyes, 11 colors | 11 |   | 0 |   | 4 change: iron ore, stone, green ship, purple ship |
| Total |   |   | 1105 | 540 |   |
| Whole run | 1645 |   |   |   |   |
| Under the ceiling by | 105 |   |   |   | Keep it. Not enough for a fifth mark (\$180) |
| Per copy | 0.329 |   |   |   |   |
| Kearsley Street share | 1151.5 |   |   |   | Split by copies |
| Hafenlicht share | 493.5 |   |   |   | Split by copies |
| If you want to spend less, stop here | Cost so far |   |   |   | What you have |
| Plates and dyes only | 925 |   |   |   | 94% of the minutes lost in the sessions were on cargo. This goes after all of it |
| ... plus purple deck mark | 1105 |   |   |   | Closes the one ship pair under 20 |
| ... plus red | 1285 |   |   |   | Red and black, which a protan player has already mixed up |
| ... plus blue | 1465 |   |   |   | Blue and purple under warm bulbs |
| ... plus green | 1645 |   |   |   | Every ship can be told with no color at all |
| Excluded: base reprint price, German/English black plates (included in the base), freight, software. |   |   |   |   |   |

**Sheet: Options priced**

| What the things we turned down would cost |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same quote. "With the five sheets" adds the \$925 of plates every version needs, because the printed squares are where the trouble is. |   |   |   |   |   |   |
| Option | Pieces per copy | Price per piece | Designs or tools | Cost | With the five sheets | Why not |
| One mark on one face of all six cargo cubes | 88 | 0.0045 | 6 | 2250 | 3175 | Face down five times in six. Winter Layup cubes would be blank |
| One mark on all six faces of all six cargo cubes | 528 | 0.0045 | 36 | 13500 | 14425 | Over the ceiling many times |
| One mark on one face of iron ore and stone only | 32 | 0.0045 | 2 | 810 | 1735 | Just fits with the plates (\$1,735) but leaves no ship marks, and a face-up mark only one time in six |
| Deck marks on all five fleets | 30 | 0.0045 | 5 | 900 | 1825 | \$75 over with the plates. Yellow is safe blank |
| Shaped: nugget for ore (ST-14) | 18 | 0.003 | 0 | 270 |   | 9.5 mm, will not go in an 8.5 mm well |
| Shaped: hexagon for stone (ST-03) | 14 | 0.0018 | 0 | 126 |   | Can be felt in the bag |
| Shaped: sack for grain (ST-17) | 14 | 0.0035 | 0 | 245 |   | 9.0 mm, will not go in an 8.5 mm well |
| Shaped: half log for lumber (ST-11) | 14 | 0.0026 | 0 | 182 |   | 12.0 mm, will not go in an 8.5 mm well |
| Shaped: barrel for salt (ST-08) | 10 | 0.0032 | 0 | 160 |   | Can be felt in the bag |
| Shaped cargo, all five above (coal stays a cube) |   |   |   | 983 | 1908 | Breaks the blind draw; does nothing for the printed squares |
| Custom dye, per color (30,000 pieces or more) |   |   | 1 | 260 | 1185 | Adds 15 working days. A deck mark does the same job for \$180 |
| Palette B, dyes and plates |   |   |   | 0 | 925 | Same five sheets. Fails for protan players and on Lake Huron |
| Badge or claim on the box (sheet 8) |   |   | 1 | 185 | 1110 | A sixth sheet, and nothing to show the lawyer |
| Software, separate from the ceiling | Seats | Per month | Months | Per year |   | Note |
| Huewright Standard | 2 | 49 | 12 | 1176 |   | Deutan only, hex only, no board colors |
| Huewright Pro | 2 | 89 | 12 | 2136 |   | Adds protan and tritan. Still screen values, not dyes |

**Sheet: Pairs**

| Every pair, as each player sees it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Difference in dE\*ab. Red cells are under the pass line of 20. "Black" ship is the sixth fleet from Winter Layup. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Group | Piece A | Dye A | Piece B | Dye B | Normal | Protan | Deutan | Tritan | Lowest of four | Lowest, red-green and normal | Lightness gap (L\*) | Lowest after batch drift | Color alone passes? | Mark on A |
| First printing | ships | red | 11 | green | 24 | 91.6695 | 27.6567 | 8.5976 | 103.119 | 8.5976 | 8.5976 | 9.2 | 2.5976 | no | none |
| First printing | ships | red | 11 | blue | 20 | 93.2467 | 65.0266 | 86.8722 | 104.198 | 65.0266 | 65.0266 | 3.3 | 59.0266 | yes | none |
| First printing | ships | red | 11 | yellow | 07 | 76.4109 | 76.8995 | 53.4121 | 59.5678 | 53.4121 | 53.4121 | 41.4 | 47.4121 | yes | none |
| First printing | ships | red | 11 | purple | 16 | 74.3901 | 60.5371 | 73.2157 | 69.7064 | 60.5371 | 60.5371 | 1.4 | 54.5371 | yes | none |
| First printing | ships | red | 11 | black | 01 | 67.7047 | 23.7396 | 44.9447 | 79.8065 | 23.7396 | 23.7396 | 24 | 17.7396 | yes | none |
| First printing | ships | green | 24 | blue | 20 | 92.0954 | 84.9476 | 80.1638 | 18.1531 | 18.1531 | 80.1638 | 12.5 | 12.1531 | no | none |
| First printing | ships | green | 24 | yellow | 07 | 68.7486 | 49.5734 | 55.8131 | 65.3823 | 49.5734 | 49.5734 | 32.2 | 43.5734 | yes | none |
| First printing | ships | green | 24 | purple | 16 | 97.6701 | 80.8759 | 66.3448 | 43.0665 | 43.0665 | 66.3448 | 10.6 | 37.0665 | yes | none |
| First printing | ships | green | 24 | black | 01 | 57.9962 | 51.3648 | 42.6488 | 43.9239 | 42.6488 | 42.6488 | 33.2 | 36.6488 | yes | none |
| First printing | ships | blue | 20 | yellow | 07 | 130.696 | 131.322 | 131.768 | 71.2729 | 71.2729 | 130.696 | 44.7 | 65.2729 | yes | none |
| First printing | ships | blue | 20 | purple | 16 | 25.3744 | 4.602 | 13.9593 | 37.0239 | 4.602 | 4.602 | 1.9 | 0 | no | none |
| First printing | ships | blue | 20 | black | 01 | 53.8213 | 52.1405 | 54.5056 | 36.8277 | 36.8277 | 52.1405 | 20.7 | 30.8277 | yes | none |
| First printing | ships | yellow | 07 | purple | 16 | 123.139 | 127.655 | 117.897 | 48.2883 | 48.2883 | 117.897 | 42.8 | 42.2883 | yes | none |
| First printing | ships | yellow | 07 | black | 01 | 98.8094 | 100.612 | 98.0545 | 70.4236 | 70.4236 | 98.0545 | 65.4 | 64.4236 | yes | none |
| First printing | ships | purple | 16 | black | 01 | 54.8628 | 47.5828 | 44.1173 | 27.6934 | 27.6934 | 44.1173 | 22.6 | 21.6934 | yes | none |
| First printing | cargo | iron ore | 10 | coal | 01 | 56.9812 | 35.0283 | 47.4 | 62.8258 | 35.0283 | 35.0283 | 30.1 | 29.0283 | yes | none |
| First printing | cargo | iron ore | 10 | stone | 03 | 52.501 | 34.0774 | 37.2476 | 59.5745 | 34.0774 | 34.0774 | 19.5 | 28.0774 | yes | none |
| First printing | cargo | iron ore | 10 | grain | 06 | 51.9865 | 44.079 | 35.6824 | 51.1283 | 35.6824 | 35.6824 | 36.8 | 29.6824 | yes | none |
| First printing | cargo | iron ore | 10 | lumber | 24 | 72.6816 | 16.4082 | 6.3652 | 83.3118 | 6.3652 | 6.3652 | 3.1 | 0.3652 | no | none |
| First printing | cargo | iron ore | 10 | salt | 14 | 37.7574 | 36.6002 | 35.9072 | 32.1239 | 32.1239 | 35.9072 | 23.2 | 26.1239 | yes | none |
| First printing | cargo | coal | 01 | stone | 03 | 49.6372 | 49.7043 | 49.569 | 49.5856 | 49.569 | 49.569 | 49.6 | 43.569 | yes | none |
| First printing | cargo | coal | 01 | grain | 06 | 78.5187 | 77.6917 | 79.1204 | 69.282 | 69.282 | 77.6917 | 66.9 | 63.282 | yes | none |
| First printing | cargo | coal | 01 | lumber | 24 | 57.9962 | 51.3648 | 42.6488 | 43.9239 | 42.6488 | 42.6488 | 33.2 | 36.6488 | yes | none |
| First printing | cargo | coal | 01 | salt | 14 | 59.8242 | 50.4001 | 55.1572 | 63.3733 | 50.4001 | 50.4001 | 53.3 | 44.4001 | yes | none |
| First printing | cargo | stone | 03 | grain | 06 | 43.5398 | 43.4787 | 43.6896 | 26.7078 | 26.7078 | 43.4787 | 17.3 | 20.7078 | yes | none |
| First printing | cargo | stone | 03 | lumber | 24 | 48.4905 | 38.9673 | 31.9902 | 32.9295 | 31.9902 | 31.9902 | 16.4 | 25.9902 | yes | none |
| First printing | cargo | stone | 03 | salt | 14 | 28.7578 | 2.9772 | 7.2196 | 35.415 | 2.9772 | 2.9772 | 3.7 | 0 | no | none |
| First printing | cargo | grain | 06 | lumber | 24 | 51.1365 | 30.6446 | 37.8338 | 58.2083 | 30.6446 | 30.6446 | 33.7 | 24.6446 | yes | none |
| First printing | cargo | grain | 06 | salt | 14 | 47.6229 | 45.9588 | 37.1065 | 20.9565 | 20.9565 | 37.1065 | 13.6 | 14.9565 | yes | none |
| First printing | cargo | lumber | 24 | salt | 14 | 71.618 | 41.9136 | 31.5156 | 66.3974 | 31.5156 | 31.5156 | 20.1 | 25.5156 | yes | none |
| Palette B, as dyes | ships | red | 11 | green | 25 | 82.643 | 3.0878 | 27.8463 | 98.6819 | 3.0878 | 3.0878 | 7.6 | 0 | no | none |
| Palette B, as dyes | ships | red | 11 | blue | 21 | 92.8494 | 55.6342 | 67.7581 | 113.7 | 55.6342 | 55.6342 | 24.6 | 49.6342 | yes | none |

… (the rest is in the original file)

## Upbound\_marks/cargo/coal\_board-port\_5.0mm.svg

[Open the file](output/Upbound_marks/cargo/coal_board-port_5.0mm.svg) · drawing (SVG), 4 KB

```
coal: sheet 1, port panels 
   Prints on sheet 1, port panels. Square 5.0 mm, mark inside a 3.9 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/coal\_contract-card\_4.5mm.svg

[Open the file](output/Upbound_marks/cargo/coal_contract-card_4.5mm.svg) · drawing (SVG), 4 KB

```
coal: sheets 2 and 3, contract cards 
   Prints on sheets 2 and 3, contract cards. Square 4.5 mm, mark inside a 3.5 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/coal\_demand-token\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/coal_demand-token_7.0mm.svg) · drawing (SVG), 4 KB

```
coal: sheet 6, demand tokens 
   Prints on sheet 6, demand tokens. Dot 7.0 mm, mark inside a 4.6 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/coal\_market-strip\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/coal_market-strip_7.0mm.svg) · drawing (SVG), 4 KB

```
coal: sheet 1, market strip 
   Prints on sheet 1, market strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/coal\_player-board\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/coal_player-board_7.0mm.svg) · drawing (SVG), 4 KB

```
coal: sheet 5, conversion strip 
   Prints on sheet 5, conversion strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/grain\_board-port\_5.0mm.svg

[Open the file](output/Upbound_marks/cargo/grain_board-port_5.0mm.svg) · drawing (SVG), 9 KB

```
grain: sheet 1, port panels 
   Prints on sheet 1, port panels. Square 5.0 mm, mark inside a 3.9 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/grain\_contract-card\_4.5mm.svg

[Open the file](output/Upbound_marks/cargo/grain_contract-card_4.5mm.svg) · drawing (SVG), 9 KB

```
grain: sheets 2 and 3, contract cards 
   Prints on sheets 2 and 3, contract cards. Square 4.5 mm, mark inside a 3.5 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/grain\_demand-token\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/grain_demand-token_7.0mm.svg) · drawing (SVG), 9 KB

```
grain: sheet 6, demand tokens 
   Prints on sheet 6, demand tokens. Dot 7.0 mm, mark inside a 4.6 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/grain\_market-strip\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/grain_market-strip_7.0mm.svg) · drawing (SVG), 9 KB

```
grain: sheet 1, market strip 
   Prints on sheet 1, market strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/grain\_player-board\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/grain_player-board_7.0mm.svg) · drawing (SVG), 9 KB

```
grain: sheet 5, conversion strip 
   Prints on sheet 5, conversion strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/iron-ore\_board-port\_5.0mm.svg

[Open the file](output/Upbound_marks/cargo/iron-ore_board-port_5.0mm.svg) · drawing (SVG), 4 KB

```
iron ore: sheet 1, port panels 
   Prints on sheet 1, port panels. Square 5.0 mm, mark inside a 3.9 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/iron-ore\_contract-card\_4.5mm.svg

[Open the file](output/Upbound_marks/cargo/iron-ore_contract-card_4.5mm.svg) · drawing (SVG), 4 KB

```
iron ore: sheets 2 and 3, contract cards 
   Prints on sheets 2 and 3, contract cards. Square 4.5 mm, mark inside a 3.5 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/iron-ore\_demand-token\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/iron-ore_demand-token_7.0mm.svg) · drawing (SVG), 4 KB

```
iron ore: sheet 6, demand tokens 
   Prints on sheet 6, demand tokens. Dot 7.0 mm, mark inside a 4.6 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/iron-ore\_market-strip\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/iron-ore_market-strip_7.0mm.svg) · drawing (SVG), 4 KB

```
iron ore: sheet 1, market strip 
   Prints on sheet 1, market strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/iron-ore\_player-board\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/iron-ore_player-board_7.0mm.svg) · drawing (SVG), 4 KB

```
iron ore: sheet 5, conversion strip 
   Prints on sheet 5, conversion strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/lumber\_board-port\_5.0mm.svg

[Open the file](output/Upbound_marks/cargo/lumber_board-port_5.0mm.svg) · drawing (SVG), 9 KB

```
lumber: sheet 1, port panels 
   Prints on sheet 1, port panels. Square 5.0 mm, mark inside a 3.9 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/lumber\_contract-card\_4.5mm.svg

[Open the file](output/Upbound_marks/cargo/lumber_contract-card_4.5mm.svg) · drawing (SVG), 9 KB

```
lumber: sheets 2 and 3, contract cards 
   Prints on sheets 2 and 3, contract cards. Square 4.5 mm, mark inside a 3.5 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/lumber\_demand-token\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/lumber_demand-token_7.0mm.svg) · drawing (SVG), 9 KB

```
lumber: sheet 6, demand tokens 
   Prints on sheet 6, demand tokens. Dot 7.0 mm, mark inside a 4.6 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/lumber\_market-strip\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/lumber_market-strip_7.0mm.svg) · drawing (SVG), 9 KB

```
lumber: sheet 1, market strip 
   Prints on sheet 1, market strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/lumber\_player-board\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/lumber_player-board_7.0mm.svg) · drawing (SVG), 9 KB

```
lumber: sheet 5, conversion strip 
   Prints on sheet 5, conversion strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints as paper white, knocked out of the color.
```

## Upbound\_marks/cargo/salt\_board-port\_5.0mm.svg

[Open the file](output/Upbound_marks/cargo/salt_board-port_5.0mm.svg) · drawing (SVG), 5 KB

```
salt: sheet 1, port panels 
   Prints on sheet 1, port panels. Square 5.0 mm, mark inside a 3.9 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/salt\_contract-card\_4.5mm.svg

[Open the file](output/Upbound_marks/cargo/salt_contract-card_4.5mm.svg) · drawing (SVG), 5 KB

```
salt: sheets 2 and 3, contract cards 
   Prints on sheets 2 and 3, contract cards. Square 4.5 mm, mark inside a 3.5 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/salt\_demand-token\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/salt_demand-token_7.0mm.svg) · drawing (SVG), 5 KB

```
salt: sheet 6, demand tokens 
   Prints on sheet 6, demand tokens. Dot 7.0 mm, mark inside a 4.6 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/salt\_market-strip\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/salt_market-strip_7.0mm.svg) · drawing (SVG), 5 KB

```
salt: sheet 1, market strip 
   Prints on sheet 1, market strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/salt\_player-board\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/salt_player-board_7.0mm.svg) · drawing (SVG), 5 KB

```
salt: sheet 5, conversion strip 
   Prints on sheet 5, conversion strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/stone\_board-port\_5.0mm.svg

[Open the file](output/Upbound_marks/cargo/stone_board-port_5.0mm.svg) · drawing (SVG), 3 KB

```
stone: sheet 1, port panels 
   Prints on sheet 1, port panels. Square 5.0 mm, mark inside a 3.9 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/stone\_contract-card\_4.5mm.svg

[Open the file](output/Upbound_marks/cargo/stone_contract-card_4.5mm.svg) · drawing (SVG), 3 KB

```
stone: sheets 2 and 3, contract cards 
   Prints on sheets 2 and 3, contract cards. Square 4.5 mm, mark inside a 3.5 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/stone\_demand-token\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/stone_demand-token_7.0mm.svg) · drawing (SVG), 3 KB

```
stone: sheet 6, demand tokens 
   Prints on sheet 6, demand tokens. Dot 7.0 mm, mark inside a 4.6 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/stone\_market-strip\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/stone_market-strip_7.0mm.svg) · drawing (SVG), 3 KB

```
stone: sheet 1, market strip 
   Prints on sheet 1, market strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/cargo/stone\_player-board\_7.0mm.svg

[Open the file](output/Upbound_marks/cargo/stone_player-board_7.0mm.svg) · drawing (SVG), 3 KB

```
stone: sheet 5, conversion strip 
   Prints on sheet 5, conversion strip. Square 7.0 mm, mark inside a 5.4 mm box. Mark prints in the dark line ink.
```

## Upbound\_marks/ships/blue-ship\_deck\_5.0mm\_print-white.svg

[Open the file](output/Upbound_marks/ships/blue-ship_deck_5.0mm_print-white.svg) · drawing (SVG), 4 KB

```
blue ship: disc 
   Pad print on the ship deck, one ink: WHITE. Drawn in black as plate art. 5.0 x 5.0 mm. Dye under it: 20 Royal Blue.
```

## Upbound\_marks/ships/blue-ship\_player-board\_3.0mm.svg

[Open the file](output/Upbound_marks/ships/blue-ship_player-board_3.0mm.svg) · drawing (SVG), 4 KB

```
blue player board: small ship with disc 
   Sheet 5, beside the three hold squares on the blue player board. Hull 12.1 mm, mark 3.0 mm.
```

## Upbound\_marks/ships/green-ship\_deck\_5.0mm\_print-black.svg

[Open the file](output/Upbound_marks/ships/green-ship_deck_5.0mm_print-black.svg) · drawing (SVG), 1 KB

```
green ship: compass star 
   Pad print on the ship deck, one ink: BLACK. Drawn in black as plate art. 5.0 x 5.0 mm. Dye under it: 23 Mint.
```

## Upbound\_marks/ships/green-ship\_player-board\_3.0mm.svg

[Open the file](output/Upbound_marks/ships/green-ship_player-board_3.0mm.svg) · drawing (SVG), 1 KB

```
green player board: small ship with compass star 
   Sheet 5, beside the three hold squares on the green player board. Hull 12.1 mm, mark 3.0 mm.
```

## Upbound\_marks/ships/purple-ship\_deck\_5.0mm\_print-white.svg

[Open the file](output/Upbound_marks/ships/purple-ship_deck_5.0mm_print-white.svg) · drawing (SVG), 1 KB

```
purple ship: bow tie 
   Pad print on the ship deck, one ink: WHITE. Drawn in black as plate art. 5.0 x 5.0 mm. Dye under it: 17 Plum.
```

## Upbound\_marks/ships/purple-ship\_player-board\_3.0mm.svg

[Open the file](output/Upbound_marks/ships/purple-ship_player-board_3.0mm.svg) · drawing (SVG), 1 KB

```
purple player board: small ship with bow tie 
   Sheet 5, beside the three hold squares on the purple player board. Hull 12.1 mm, mark 3.0 mm.
```

## Upbound\_marks/ships/red-ship\_deck\_5.0mm\_print-white.svg

[Open the file](output/Upbound_marks/ships/red-ship_deck_5.0mm_print-white.svg) · drawing (SVG), 7 KB

```
red ship: ring 
   Pad print on the ship deck, one ink: WHITE. Drawn in black as plate art. 5.0 x 5.0 mm. Dye under it: 11 Cardinal Red.
```

## Upbound\_marks/ships/red-ship\_player-board\_3.0mm.svg

[Open the file](output/Upbound_marks/ships/red-ship_player-board_3.0mm.svg) · drawing (SVG), 8 KB

```
red player board: small ship with ring 
   Sheet 5, beside the three hold squares on the red player board. Hull 12.1 mm, mark 3.0 mm.
```

## Upbound\_marks/ships/yellow-ship\_player-board\_no-mark.svg

[Open the file](output/Upbound_marks/ships/yellow-ship_player-board_no-mark.svg) · drawing (SVG), 1 KB

```
yellow player board: small ship, no mark 
   Sheet 5. Yellow carries no mark on the deck, so none here.
```

## Upbound\_proof\_sheet\_11x17.pdf

[Open the file](output/Upbound_proof_sheet_11x17.pdf) · PDF, 409 KB

```
UPBOUND
Second printing: proof
iron ore
coal
stone
grain
lumber
salt
red
green
blue
purple
yellow
black
Winter Layup's
sixth player
Today
ﬁrst prinng
Second printing new dyes, a mark for each cargo, a mark on four ﬂeets
As most people see it
Colorblind, deutan
red-green, the most common kind
Colorblind, protan
red-green, and reds go dark
Board, card, tokens and wood at actual size. Same table, same pieces, le and right; to ﬁt the crop, two lake names are moved and the Escanaba sign is le out. The lower two rows are full-strength simulaons; most colorblind players see a lile more than this. Screen and oﬃce-printer color: check dyes against Longwell's loose wood.
iron ore
iron ore
lumber
stone
iron ore
iron ore
lumber
stone
iron ore
iron ore
lumber
stone
```

## Upbound\_report.pdf

[Open the file](output/Upbound_report.pdf) · PDF, 582 KB

```
--- page 1 of 8 ---
Upbound, second printing
What to change so colorblind players can play it. For Alice Russell and Sven Burton. November 20, 2026
Print a symbol in every cargo square, change four dyes, and print a mark on four of the five
fleets. It costs $1,645 of the $1,750. The rulebook, the box and the cutting dies do not change.
Today, as most people see it
Today, as a deutan player sees it, the most
common colorblindness
Second printing, same player
Ship colors bring the complaints and the returns. Cargo colors lose the games. In Emma's 14 sessions, color mix-
ups cost 524 minutes. Cargo took 494 of them and ships took 29. Most of the loss happened on small printed
squares that carry nothing but a color. A dye change alone would leave those squares as they are, so most of the
money goes on print.
What stays broken: the cubes themselves carry no mark, so a player holding one has only its color to go by. There
is no money to fix that inside the ceiling. Page 8 has the full list.
Your four questions
Jorge's Palette B
No
It passes a test for one kind of colorblindness. For protan players, who are also red-
green colorblind, its red and green ships look the same, and its ore and lumber are close.
Its blue ship is the color of Lake Huron for everybody. We keep two of his ideas: white
stone and plum ships.
Shaped cargo
No
You can feel the shapes in the bag. The bag is meant to be blind.
Two Huewright seats
No
$1,176 a year for a check that missed the faults in Palette B. Illustrator, which you
already pay for, previews both red-green types.
Huewright badge
No
Hafenlicht's lawyer will ask what it rests on. It rests on one test of screen colors, for one
type.
For Janet
About 1 in 17 of our buyers is colorblind, roughly 6 in 100. It is an estimate, and page 8 shows how it is made. The
"8%" in circulation is the rate for men only. Please also drop "can't play the game": they play it, and lose time and
points doing so.
What we need from you
Ask Minh on Monday, November 23 for 40 loose pieces in the new dyes. They are free and take four working days.
Emma tests them the week of November 30. You confirm to Minh by Friday, December 4. Sven, please confirm six
German cargo words by December 9 (page 6).
Upbound, second printing
1

--- page 2 of 8 ---
The order
Shaded rows change. All of these are stock dyes at no charge.
Ship
Dye now
Second printing
Deck mark
Red
 11 Cardinal Red
 11 Cardinal Red
same
ring, white
Green
 24 Leaf Green
 23 Mint
new
compass star, black
Blue
 20 Royal Blue
 20 Royal Blue
same
disc, white
Yellow
 07 Sun Yellow
 07 Sun Yellow
same
none
Purple
 16 Violet
 17 Plum
new
bow tie, white
Cargo
Dye now
Second printing
Printed mark
Iron ore
 10 Rust
 16 Violet
new
anvil
Coal
 01 Black
 01 Black
same
flame
Stone
 03 Pebble Grey
 04 Signal White
new
cut blocks
Grain
 06 Straw
 06 Straw
same
ear of wheat
Lumber
 24 Leaf Green
 24 Leaf Green
same
end of a log
Salt
 14 Rose Pink
 14 Rose Pink
same
shaker
Lumber and salt cannot move. Winter Layup puts 16 plain cubes in those two dyes into the same bag, 2,310
copies are sold, and 1,150 are sealed and promise "for every printing of Upbound". Every other choice was made
around them.
Press sheets
Sheet
1 Board
new plates
2, 3 Contract cards
new plates
4 Event cards
held plates
5 Player boards
new plates
6 Tokens and coins
new plates
7 Rulebook
held plates
8 Box
held plates
Cost for all 5,000
Item
Five sheets of plates at $185
$925.00
Four deck marks, set-up at $45
$180.00
Printing 120,000 ships at $0.0045
$540.00
Dyes
$0.00
Total
$1,645.00
Left under the ceiling
$105.00
About 33 cents a copy. Split by copies: Kearsley Street $1,151.50,
Hafenlicht $493.50. No step adds days to Longwell's schedule.
If you want to spend less, drop the deck marks in this order: green, blue, red. Each saves $180. Keep purple to the
last, because it covers the one pair the dyes cannot separate. The plates are where the gain is.
What changes on the plates
Every cargo square gets its mark, and the ore and stone squares take the new colors. They should match the dyed
wood, so a square and its cube look alike; the target values are in the workbook, sheet "Order". Squares on the
contract cards move apart to make room for a word under each. Market squares get a cream outline, because black
coal sits on a dark strip today and has no edge. Player board borders follow the new green and purple ships, and
each board shows its own small ship and mark. Nothing else moves.
Upbound, second printing
2

--- page 3 of 8 ---
What makes a board game work for colorblind players
Colorblind players see colors, but some pairs collapse into one. There are two red-green types: deutan, the most
common, and protan, for whom reds also go dark. Tritan, which affects blue and yellow, is very rare. We tested our
game against the published guidance and Emma's log. Five things matter.
1. Color never carries a fact alone
This is the main one, and our own game proves it. Event cards say "iron ore" in words: no color mix-ups in 14
sessions. Coins carry figures: none. Lakes carry a tint and a name: one slip, by a player with ordinary color vision.
Cargo squares carry only a color: 82 mix-ups out of 114.
What people write to us about
Ships: 31 comments
5
What costs players time
Cargo: 494 minutes lost
29
ship colors
cargo colors
Top: Janet's file, 36 of 44 entries that complain about or discuss ship or cargo color. Bottom: Emma's log, minutes lost to color mix-ups
(one further minute was a lake). Comments pile up after the July 2025 video, which talked only about ships. All four returned copies in the
file were ship complaints, so the ships still have to be fixed.
2. Light against dark beats hue against hue
A difference in lightness survives every kind of colorblindness, and bad lamps too. Eight of the nine mix-ups by
players with ordinary color vision came under warm bulbs. Four of those were blue and purple ships, which today
are almost equally dark.
3. Test what is made, where it sits
A screen swatch is not a dyed block, and a ship is never seen alone. It sits on a blue lake, sometimes beside a black
ship from the expansion. Huewright checks neither.
4. The fix must not break the game
Shape is a good answer in many games. In ours the cargo is drawn blind by hand, so anything you can feel is an
advantage.
5. It has to work from every chair, in both languages, with every copy sold
Players sit all round the board, so no symbol may turn into another when seen upside down. No letters, because
Holz does not begin with W. And Winter Layup has to go on working.
Upbound, second printing
3

--- page 4 of 8 ---
Where Upbound goes wrong
Where the mix-up happened
Mix-ups
Minutes lost
Points moved
What fixes it
Contract cards
43
262
208
marks, words
Port squares on the board
14
40
31
marks
Demand tokens
11
68
53
marks
Market strip
8
34
34
marks
Player board strip
6
34
26
marks
All printed squares
82
438
352
Cube in the hand
13
56
31
dyes only
Ship on the board
18
29
11
dyes, deck marks
Lake on the board
1
1
0
nothing needed
Total
114
524
394
Two pairs cause every cargo mix-up: iron ore and lumber (53 mix-ups) and stone and salt (42). A ship mistake is
seen at once, because someone says "that's mine". A cargo mistake usually comes out at delivery or at final scoring,
after a turn or a whole game was built on it.
The eleven colorblind players made 105 of the 114 mix-ups. Emma invited colorblind players on purpose, so
eleven out of 46 says nothing about how common they are among buyers.
The same board, before and after
First printing as a protan player sees it. Ore and lumber are two
close browns. Salt and stone are one gray. Blue and purple ships
match.
Second printing, same player. Every square can be read by its
mark, with the color as a second clue.
The proof sheet shows this at actual size, for deutan and protan players.
Upbound, second printing
4

--- page 5 of 8 ---
How the colors were chosen

… (the rest is in the original file)
```
