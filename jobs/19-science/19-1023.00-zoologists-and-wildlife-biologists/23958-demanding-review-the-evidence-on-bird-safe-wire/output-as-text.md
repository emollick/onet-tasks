# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BIO-7\_Wire\_Marking\_Evidence\_Table.xlsx

[Open the file](output/BIO-7_Wire_Marking_Evidence_Table.xlsx) · Excel workbook, 72 KB

**Sheet: README**

| Wire marking at Segment 3: evidence table and calculations |   |   |   |   |
|---|---|---|---|---|
| Newby Slough 230-kV Connector, Final EIR technical appendix, companion workbook to the literature review. December 2026. |   |   |   |   |
| Result |   |   |   |   |
|   | Best estimate | Low | High | Where it is worked out |
| Reduction in collisions, Segment 3, all hours | 0.2911 | 0.0703 | 0.4573 | Seg3\_result, step 3 |
| Birds per year remaining with BIO-7 | 151.704 | 198.954 | 116.144 | Seg3\_result, step 3. Low reduction leaves more birds. |
| EIR threshold, birds per year | 60 |   |   | DEIR, Impact BIO-4 |
| Reduction needed to reach the threshold | 0.7196 |   |   | Seg3\_result, step 4 |
| Reduction by day | 0.624 | 0.4339 | 0.7503 | Day\_night\_effect |
| Reduction at night | 0.1331 | -0.1022 | 0.3182 | Day\_night\_effect. A negative low end means no benefit is possible. |
| How to trace a number |   |   |   |   |
| 1. Click the cell. Every result is a formula. Follow it back until you reach Source\_data (or a Raw sheet). |   |   |   |   |
| 2. Source\_data gives the printed page, the table or paragraph, the packet file and the PDF page. |   |   |   |   |
| 3. Blue type = typed from a source. Black = calculated. Yellow = carried to the report. |   |   |   |   |
| Sheets |   |   |   |   |
| Evidence\_table | All 19 packet items: what each did, found, and what we took from it and why |   |   |   |
| Source\_data | Every number taken from a source, with its page |   |   |   |
| Study\_recalc | Each study reworked, with intervals |   |   |   |
| Review\_75pct | The eight estimates behind the 75 percent |   |   |   |
| Day\_night\_effect | Items 06 and 07 combined |   |   |   |
| Seg3\_passage | DEIR Table 3.4-8 put into birds |   |   |   |
| Seg3\_result | The figure, the range and the new Table 3.4-10 |   |   |   |
| Sensitivity | The same answer under other choices |   |   |   |
| Screening\_check | Three null studies left out at screening; search flow |   |   |   |
| Devices | Spiral against swinging plate, counts and cost |   |   |   |
| Item12\_spans | Five seasons of counts by span, used to correct item 01 |   |   |   |
| Raw\_day, Raw\_night, Raw\_thermal | Cell-for-cell copy of Seg3\_avian\_passage\_2025-26.xlsx, rev. 3 |   |   |   |
| Checks |   |   |   |   |
| Check | Calculated | Expected | OK? |   |
| Survey file totals reproduce DEIR Table 3.4-8 (1,239,900) | 1239900 | 1239900 | OK |   |
| Item 12 column totals match the printed 392 | 392 | 392 | OK |   |
| Item 12 (2003-04) matches item 01, six spans | 63 | 63 | OK |   |
| Item 12 (2003-04) matches item 01, other spans | 41 | 41 | OK |   |
| Item 17 group strikes sum to 264, with rails | 264 | 264 | OK |   |
| Review mean reproduces 75% | 0.75 | 0.75 | OK |   |
| DEIR baseline sums to 214 | 214 | 214 | OK |   |
| Sensitivity row 5 equals the carried result | 151.704 | 151.704 | OK |   |
| Packet count from the log | 19 | 19 | OK |   |

**Sheet: Evidence\_table**

| Evidence table: all 19 items in the packet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Percentages are live links to Study\_recalc. "Used for" says what we took. Source numbers with page references are in Source\_data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Citation | File and PDF page | What they did (design) | Place, line and birds | Marker and spacing | How collisions were counted | What they reported | Published reduction | Re-calculated | Re-calculated, night only | Main weakness or strength | Used for | What we took from it, and why | Where the number goes |
| 01 | Halvorsen &amp; Pruitt 2008. Prairie Wildlife Journal 41:212-213 | Packet\_1\_items\_01-04.pdf, PDF p. 1-2 | Before and after, 6 spans, one season each. The 34 unmarked spans were counted but not used. | Stroud Marsh, prairie; 115 kV, one shield wire. Snow goose, mallard. Flight mostly by day. | Yellow PVC spiral, 33 cm, 5 m | Weekly carcass search, 60 m strip | 63 carcasses before, 12 after | 0.81 | 0.4923 | n/a | Spans chosen because they had just had their worst year; counts would fall anyway. | Supporting, corrected | Reduction of about half, by day, for geese and ducks. Baseline rebuilt from four earlier seasons (item 12) and the other 34 spans. | Sensitivity row 10 |
| 02 | Okonski, Reyes-Dahl &amp; Trent 2013. Western Wetlands Research 9:141-142 | Packet\_1\_items\_01-04.pdf, PDF p. 3-4 | Before and after with reference. 12 pairs of spans, coin toss, two winters each side. | Tule Basin, freshwater; 230 kV, two shield wires. Ducks, coot. A little over four-fifths of passage by day. | Swinging plate, 10 m, staggered | Weekly carcass search | Marked spans 88 to 27; reference spans 74 to 47 | 0.69 | 0.5169 | n/a | Good design. The fall at reference spans was reported but not subtracted. | Supporting, corrected | Reduction of about half, mostly by day, for ducks. Best of the carcass studies. | Sensitivity row 10 |
| 03 | Lindqvist &amp; Mears 2016. Applied Ornithology Reports 12:88-89 | Packet\_1\_items\_01-04.pdf, PDF p. 5-6 | Before and after, whole line, one year each. No reference. | Port Elgin Falls landfill; 138 kV, one shield wire. Ring-billed and herring gulls. Flight by day. | Spiral, 5 m | Carcass search every 14 days | 41 carcasses before, 46 after; "no benefit" | -0.122 | 0.5208 | n/a | Searchers changed from people (34% found) to a dog (79% found). Uncorrected counts hide the drop. | Supporting, corrected | Reduction of about half, by day, for gulls. Not evidence that markers fail. | Sensitivity row 10 |
| 04 | Abernathy &amp; Soto 2011. Intermountain Field Biology 27:30-31 | Packet\_1\_items\_01-04.pdf, PDF p. 7-8 | Before and after, whole crossing, two winters each. No reference. | Lonetree Reservoir; 161 kV, two shield wires. Canada goose, mallard, goldeneye. Flight mostly by day. | Spiral, spacing not given | Carcass search: every 7 days before, every 28 days after | 72 carcasses before, 17 after | 0.76 | 0.4657 | n/a | Fewer searches after marking. Scavengers took most birds before they were counted. | Supporting, corrected | Reduction of about half, by day, for geese and ducks. 36 to 47% depending on the correction. | Sensitivity row 10 |
| 05 | Ferrante &amp; Boyle 2014. Journal of Field Wildlife Research 78:904-905 | Packet\_2\_items\_05-07.pdf, PDF p. 1-2 | Sensors and cameras on 6 spans, then search within 12 hours of each strike. Not a marker test. | Corbin Lakes, freshwater; 115 kV. Geese, ducks, coots, shorebirds | Spirals on 3 of 6 spans | Strike sensors, thermal video, carcass search | 90 of 310 struck birds found (29%); 35% over land, 11% over water | none | none | n/a | Sound method. Authors say not to use it for marker effect. | Baseline | The DEIR estimate of 214 is a minimum. Share found was the same with and without markers, so percentages are not affected. | Study\_recalc, lower block |
| 06 | Whitcomb, Fairbairn &amp; Ochoa 2015. Journal of Field Wildlife Research 79:1120-1121 | Packet\_2\_items\_05-07.pdf, PDF p. 3-4 | Crossover. 10 spans in two sets; markers swapped every year for four winters. | River roost, central plains; 230 kV double circuit, two shield wires. Sandhill crane 71%, geese, ducks | Swinging reflective, 12 m | Strike sensors checked by thermal video; crossings counted day and night | Day 65% lower (42 to 79%); night 13% lower (-12 to 32%) | 0.65 | 0.6501 | 0.1249 | Strong design. Cranes and freshwater. Night strikes came in bursts. | CARRIED | Day and night effects. One of two studies that timed strikes on marked and unmarked wire. | Day\_night\_effect rows 6, 16 |
| 07 | Castellane, Urrutia, Voss &amp; Abe 2018. Western Wetlands Research 14:12-13 | Packet\_2\_items\_05-07.pdf, PDF p. 5-6 | Random assignment of 24 spans: 12 bare, 6 spirals, 6 swinging. Two years. | Salt Creek saline impoundments; 230 kV, two shield wires. Ducks, shorebirds, gulls, grebes, coots | Spiral or swinging plate, 10 m, staggered | Strike sensors, thermal video, carcass search; passage by radar | 33% lower overall; 60% by day, 14% at night (-15 to 36%). Ducks 48, gulls 59, shorebirds 21, grebes and coots 10 | 0.33 | 0.3257 | 0.1443 | Best match to Segment 3. Markers were new. No rail or tern recorded. Grebe strikes came in a few events. | CARRIED | Day and night effects; device comparison (spiral 61, plate 57). | Day\_night\_effect rows 7, 17; Devices |
| 08 | Dray &amp; Holub 2021. Crane and Waterbird Conservation 6:41 | Packet\_3\_items\_08-11.pdf, PDF p. 1 | Lamps on or off on alternate nights, 48 nights, one span already marked. | River crane roost; 69 kV. Sandhill crane (38 of 40 birds) | Near-ultraviolet lamps on top of existing markers | Watched from a blind with thermal scopes | 37 collisions off, 3 on | 0.92 | none | n/a | One span, one season, one species. No data near salt marsh or colonies. | Context | Lighting may help at night but is untested on Segment 3 birds. Trial only. | Not used |
| 09 | Pell &amp; Arsenault 2005. Wetland Birds 18:77 | Packet\_3\_items\_08-11.pdf, PDF p. 2 | Watched flocks before and after marking, daylight only. | Point Wolfe tidal marsh; 138 kV, one shield wire. Ducks, scoters, gulls | Yellow spiral, 8 m | Collisions not counted (3 seen) | Flocks within 5 m of wire fell from 27.1% to 10.0% | 0.63 | none | n/a | Measures behavior, not deaths. Authors say it does not follow that deaths fall by 63%. | Context | Birds see markers by day. The DEIR cites the 63% as a fall in collisions; that should be removed. | Not used |
| 10 | Vanterpool, Griggs &amp; Ito 2019. Reviews in Applied Wildlife Science 4:201-202 | Packet\_3\_items\_08-11.pdf, PDF p. 3-4 | Average of eight estimates, equal weight. | Mixed; mainly geese, ducks, cranes | Spiral, swinging, sphere | As in each study | 75% mean | 0.75 | none | n/a | One study counted twice, one is behavior, one unobtainable, one has 10 birds. Night results and one null result left out. | Rejected | Nothing carried. See Review\_75pct for each estimate. | Review\_75pct |
| 11 | Western Utilities Avian Working Group 2020. Avian Collision Guidance, ch. 5 | Packet\_3\_items\_08-11.pdf, PDF p. 5 | Industry guidance, not a study. | General | All types | None | 60 to 80% | none | none | n/a | Takes its range from items 09 and 10. | Devices only | Unit costs and staggering advice. The 60 to 80% is not independent evidence. | Devices |
| 12 | Caddo Field Services 2004. Line 1142 avian mortality surveys, 1999-2004 | Packet\_4\_items\_12-15.pdf, PDF p. 1-2 | Five seasons of weekly carcass counts on all 40 spans before marking. | Stroud Marsh; same line as item 01 | None | Weekly carcass search, 60 m strip | 392 carcasses; high spans change from year to year | none | none | n/a | No markers. Supplies the history item 01 left out. Gunshot exclusion is stated only in item 01. | Correction of item 01 | Four-season baseline for the six marked spans. | Item12\_spans; Study\_recalc row 5 |
| 13 | Rasmussen 2001. Prairie Naturalist Notes 33:54 | Packet\_4\_items\_12-15.pdf, PDF p. 3 | One observer, dead geese seen on weekly rounds. Three winters before, one after. | Elm Creek; 69 kV. Canada goose | 14 orange spheres | Informal count | 9 geese in three winters, then 1 in one | 0.89 | 0.6667 | n/a | Ten birds. Unequal periods: per winter the fall is 67%, with no useful precision. | Rejected | Nothing carried. | Not used |
| 14 | Njoroge &amp; Haas 2017. Applied Ornithology Reports 13:210 | Packet\_4\_items\_12-15.pdf, PDF p. 4 | Marked 4 km against unmarked 4 km, one winter. No before data. | Cardwell delta; 115 kV. Swan, pintail, goose | Spiral, spacing not given | Weekly carcass search; crossings by day only | 57 carcasses marked, 42 unmarked; 46% lower per daytime crossing | 0.46 | 0.4629 | n/a | Marked segment was the busier one. Authors do not claim 46% as the effect. | Context | Shows why marked and unmarked spans must be chosen fairly. | Not used |
| 15 | Fairbairn, Ochoa &amp; Whitcomb 2012. State Division of Wildlife Technical Report 12-07 | Packet\_4\_items\_12-15.pdf, PDF p. 5-6 | First two winters of the item 06 trial. | Same as item 06 | Same as item 06 | Same as item 06 | 71% by day; night counts in an appendix (60 and 55) | 0.71 | 0.7097 | 0.0833 | Same strikes as item 06, so counting both counts it twice. | Superseded by 06 | Nothing carried. Night counts were there in 2012 but not in the summary. | Not used |
| 16 | Zabala &amp; Montoya 2012. Iberian Journal of Steppe Ecology 22:63 | Packet\_5\_items\_16-19.pdf, PDF p. 1 | Before and after with matched control sections; 68 km, four years. | Cereal steppe; 132 kV. Larks, pigeons, bustards | Grey spiral, 10 m | Monthly carcass search | 12% lower (-11 to 30%) | 0.12 | 0.1212 | n/a | Largest and well controlled, but land birds. Authors warn against applying it to ducks or gulls. | Context | Not carried. A warning that marking does not work everywhere. | Not used |
| 17 | Harlow &amp; Dietz 1996. South Bay Wildlife Investigations Report 96-2 | Packet\_5\_items\_16-19.pdf, PDF p. 2-3 | Two years of timed strikes on an unmarked line, 1993-95. | Alviso to Newark, south San Francisco Bay salt ponds and marsh; 115 kV, one shield wire. Same bird groups as Segment 3 | None | String-and-switch recorders, search at dawn and dusk; passage day and night in birds | 191 of 264 timed strikes at night (72%). 3 California clapper rails (now Ridgway's rail) | none | none | n/a | Local, right species, correct units. Old; one shield wire; no estimate for rails. | CARRIED | Strike rate per crossing, day and night, by group. Evidence that rails hit wires here at night. | Seg3\_result step 1 |
| 18 | Sundaram &amp; Kettle 2022. Transmission Asset Practice 11(4):28 | Packet\_5\_items\_16-19.pdf, PDF p. 4 | Yearly drone inspection of 800 markers, four years. | Port Alder estuary, 24 ppt; 115 and 230 kV. No birds | 420 swinging plates, 380 PVC spirals, 8 m | Not applicable | Not functional by year 4: 47% of plates, 6% of spirals | none | none | n/a | Direct evidence for salt air. Nothing past year 4. | Device choice | Specify spirals; yearly inspection. | Devices |
| 19 | Ostrander 2024. Pacific Waterbird Symposium, abstract 44 | Packet\_5\_items\_16-19.pdf, PDF p. 5 | Abstract only. Before and after, season and numbers not given. | Duck wintering area | LED-lit diverters | Not stated | 88% fewer night strikes | 0.88 | none | n/a | No counts, no methods, maker of the product, no reply to requests. | Rejected | Nothing carried. | Not used |
| Items 06 and 15: columns I and J are daylight only. Item 07: columns I and J are all hours; the day result is 60%. The night result for item 06 is 12.5%, printed as 13% in the paper. n/a = no separate night result for markers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Source\_data**

| Source data: every number taken from a source, once |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from the source. All other sheets read these cells. PDF page = page of the packet file, counting from 1. |   |   |   |   |   |   |   |   |   |
| ID | Packet item | Source | What the number is | Value | Unit | Printed page | Where on the page | File | PDF page |
| HB | 01 | Halvorsen &amp; Pruitt 2008 | Carcasses, 6 marked spans, 2003-04 (before) | 63 | carcasses | 213 | Table 1 | Packet\_1\_items\_01-04.pdf | 2 |
| HA | 01 | Halvorsen &amp; Pruitt 2008 | Carcasses, 6 marked spans, 2004-05 (after) | 12 | carcasses | 213 | Table 1 | Packet\_1\_items\_01-04.pdf | 2 |
| HRB | 01 | Halvorsen &amp; Pruitt 2008 | Carcasses, other 34 spans, 2003-04 | 41 | carcasses | 213 | Results, text under Fig. 1 | Packet\_1\_items\_01-04.pdf | 2 |
| HRA | 01 | Halvorsen &amp; Pruitt 2008 | Carcasses, other 34 spans, 2004-05 | 52 | carcasses | 213 | Results, text under Fig. 1 | Packet\_1\_items\_01-04.pdf | 2 |
| HP | 01 | Halvorsen &amp; Pruitt 2008 | Published reduction | 0.81 | share | 212 | Abstract | Packet\_1\_items\_01-04.pdf | 1 |
| OMB | 02 | Okonski et al. 2013 | Carcasses, marked spans, two winters before | 88 | carcasses | 141 | Table 1 | Packet\_1\_items\_01-04.pdf | 3 |
| OMA | 02 | Okonski et al. 2013 | Carcasses, marked spans, two winters after | 27 | carcasses | 141 | Table 1 | Packet\_1\_items\_01-04.pdf | 3 |
| ORB | 02 | Okonski et al. 2013 | Carcasses, reference spans, before | 74 | carcasses | 141 | Table 1 | Packet\_1\_items\_01-04.pdf | 3 |
| ORA | 02 | Okonski et al. 2013 | Carcasses, reference spans, after | 47 | carcasses | 141 | Table 1 | Packet\_1\_items\_01-04.pdf | 3 |
| OP | 02 | Okonski et al. 2013 | Published reduction | 0.69 | share | 141 | Abstract | Packet\_1\_items\_01-04.pdf | 3 |
| OD0 | 02 | Okonski et al. 2013 | Daytime passage, marked spans, 2007-08 | 212 | birds/hour/span | 142 | Table 2 | Packet\_1\_items\_01-04.pdf | 4 |
| OD1 | 02 | Okonski et al. 2013 | Daytime passage, marked spans, 2008-09 | 198 | birds/hour/span | 142 | Table 2 | Packet\_1\_items\_01-04.pdf | 4 |
| OD2 | 02 | Okonski et al. 2013 | Daytime passage, marked spans, 2010-11 | 141 | birds/hour/span | 142 | Table 2 | Packet\_1\_items\_01-04.pdf | 4 |
| OD3 | 02 | Okonski et al. 2013 | Daytime passage, marked spans, 2011-12 | 127 | birds/hour/span | 142 | Table 2 | Packet\_1\_items\_01-04.pdf | 4 |
| LB | 03 | Lindqvist &amp; Mears 2016 | Carcasses, year before marking | 41 | carcasses | 88 | Table 2 | Packet\_1\_items\_01-04.pdf | 5 |
| LA | 03 | Lindqvist &amp; Mears 2016 | Carcasses, year after marking | 46 | carcasses | 88 | Table 2 | Packet\_1\_items\_01-04.pdf | 5 |
| LPB | 03 | Lindqvist &amp; Mears 2016 | Test carcasses placed, before | 62 | carcasses | 88 | Table 1 | Packet\_1\_items\_01-04.pdf | 5 |
| LFB | 03 | Lindqvist &amp; Mears 2016 | Test carcasses found, before (two observers) | 21 | carcasses | 88 | Table 1 | Packet\_1\_items\_01-04.pdf | 5 |
| LPA | 03 | Lindqvist &amp; Mears 2016 | Test carcasses placed, after | 58 | carcasses | 88 | Table 1 | Packet\_1\_items\_01-04.pdf | 5 |
| LFA | 03 | Lindqvist &amp; Mears 2016 | Test carcasses found, after (detection dog) | 46 | carcasses | 88 | Table 1 | Packet\_1\_items\_01-04.pdf | 5 |
| LOB | 03 | Lindqvist &amp; Mears 2016 | Carcasses judged older than one search interval, before | 5 | carcasses | 88 | Methods, right column | Packet\_1\_items\_01-04.pdf | 5 |
| LOA | 03 | Lindqvist &amp; Mears 2016 | Carcasses judged older than one search interval, after | 2 | carcasses | 88 | Methods, right column | Packet\_1\_items\_01-04.pdf | 5 |
| AB | 04 | Abernathy &amp; Soto 2011 | Carcasses, two winters before | 72 | carcasses | 30 | Table 2 | Packet\_1\_items\_01-04.pdf | 7 |
| AA | 04 | Abernathy &amp; Soto 2011 | Carcasses, two winters after | 17 | carcasses | 30 | Table 2 | Packet\_1\_items\_01-04.pdf | 7 |
| AIB | 04 | Abernathy &amp; Soto 2011 | Search interval before | 7 | days | 30 | Table 1 | Packet\_1\_items\_01-04.pdf | 7 |
| AIA | 04 | Abernathy &amp; Soto 2011 | Search interval after | 28 | days | 30 | Table 1 | Packet\_1\_items\_01-04.pdf | 7 |
| AT | 04 | Abernathy &amp; Soto 2011 | Mean carcass persistence | 9 | days | 30 | Results / Fig. 1 | Packet\_1\_items\_01-04.pdf | 7 |
| AE | 04 | Abernathy &amp; Soto 2011 | Searcher efficiency, both periods | 0.62 | share | 30 | Methods | Packet\_1\_items\_01-04.pdf | 7 |
| AP | 04 | Abernathy &amp; Soto 2011 | Published reduction | 0.76 | share | 30 | Abstract | Packet\_1\_items\_01-04.pdf | 7 |
| FS | 05 | Ferrante &amp; Boyle 2014 | Camera-confirmed strikes | 310 | strikes | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FM | 05 | Ferrante &amp; Boyle 2014 | Strikes matched to a carcass | 90 | carcasses | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FLS | 05 | Ferrante &amp; Boyle 2014 | Strikes over land | 236 | strikes | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FLM | 05 | Ferrante &amp; Boyle 2014 | Matched over land | 82 | carcasses | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FWS | 05 | Ferrante &amp; Boyle 2014 | Strikes over open water | 74 | strikes | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FWM | 05 | Ferrante &amp; Boyle 2014 | Matched over open water | 8 | carcasses | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FMU | 05 | Ferrante &amp; Boyle 2014 | Matched, unmarked spans | 57 | carcasses | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FSU | 05 | Ferrante &amp; Boyle 2014 | Strikes, unmarked spans | 192 | strikes | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FMM | 05 | Ferrante &amp; Boyle 2014 | Matched, marked spans | 33 | carcasses | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FSM | 05 | Ferrante &amp; Boyle 2014 | Strikes, marked spans | 118 | strikes | 904 | Table 1 | Packet\_2\_items\_05-07.pdf | 1 |
| FD1 | 05 | Ferrante &amp; Boyle 2014 | Birds that dropped directly | 81 | strikes | 905 | Table 2 | Packet\_2\_items\_05-07.pdf | 2 |
| FD2 | 05 | Ferrante &amp; Boyle 2014 | Birds that fell beyond 50 m | 65 | strikes | 905 | Table 2 | Packet\_2\_items\_05-07.pdf | 2 |
| WDU | 06 | Whitcomb et al. 2015 | Day strikes, unmarked | 58 | strikes | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WDM | 06 | Whitcomb et al. 2015 | Day strikes, marked | 20 | strikes | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WNU | 06 | Whitcomb et al. 2015 | Night strikes, unmarked | 131 | strikes | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WNM | 06 | Whitcomb et al. 2015 | Night strikes, marked | 117 | strikes | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WCDU | 06 | Whitcomb et al. 2015 | Day crossings, unmarked | 41200 | birds | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WCDM | 06 | Whitcomb et al. 2015 | Day crossings, marked | 40600 | birds | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WCNU | 06 | Whitcomb et al. 2015 | Night crossings, unmarked | 9700 | birds | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WCNM | 06 | Whitcomb et al. 2015 | Night crossings, marked | 9900 | birds | 1121 | Table 2 | Packet\_2\_items\_05-07.pdf | 4 |
| WVD | 06 | Whitcomb et al. 2015 | Dispersion (extra scatter because flocks strike together), day | 1.3 | ratio | 1120 | Methods | Packet\_2\_items\_05-07.pdf | 3 |
| WVN | 06 | Whitcomb et al. 2015 | Dispersion, night | 1.6 | ratio | 1120 | Methods | Packet\_2\_items\_05-07.pdf | 3 |
| WPD | 06 | Whitcomb et al. 2015 | Published reduction, day | 0.65 | share | 1120 | Abstract | Packet\_2\_items\_05-07.pdf | 3 |
| WPN | 06 | Whitcomb et al. 2015 | Published reduction, night | 0.13 | share | 1120 | Abstract | Packet\_2\_items\_05-07.pdf | 3 |
| GDU | 07 | Castellane et al. 2018 | Ducks, collisions, 12 unmarked spans | 64 | collisions | 12 | Table 1 | Packet\_2\_items\_05-07.pdf | 5 |
| GDM | 07 | Castellane et al. 2018 | Ducks, collisions, 12 marked spans | 33 | collisions | 12 | Table 1 | Packet\_2\_items\_05-07.pdf | 5 |
| GSU | 07 | Castellane et al. 2018 | Shorebirds, collisions, 12 unmarked spans | 38 | collisions | 12 | Table 1 | Packet\_2\_items\_05-07.pdf | 5 |
| GSM | 07 | Castellane et al. 2018 | Shorebirds, collisions, 12 marked spans | 30 | collisions | 12 | Table 1 | Packet\_2\_items\_05-07.pdf | 5 |

… (116 more rows in the original file)

**Sheet: Study\_recalc**

| Recalculation of each study that counted collisions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reduction = 1 minus the ratio shown. Intervals are approximate 95% confidence intervals on the log ratio (count data); they do not include differences between places. |   |   |   |   |   |   |   |   |
| Item | Study | Step | Published reduction | Ratio (marked / expected) | Recalculated reduction | 95% low | 95% high | Reason and method |
| 01 | Halvorsen &amp; Pruitt 2008 | Remove choice of worst spans: compare with the same 6 spans in the four earlier seasons, and allow for change at the other 34 spans | 0.81 | 0.5077 | 0.4923 | 0.0025 | 0.7416 | The 6 spans were chosen because 2003-04 was their worst year. Counts would have fallen the next year with no markers. 2003-04 is left out of the baseline. |
| 01 | Halvorsen &amp; Pruitt 2008 | Same 6 spans only, against their own four-season mean | 0.81 | 0.5333 | 0.4667 | 0.0259 | 0.708 | Cross-check without the other 34 spans. |
| 02 | Okonski et al. 2013 | Allow for the fall at the 12 reference spans | 0.69 | 0.4831 | 0.5169 | 0.1498 | 0.7255 | Drought cut bird numbers. Unmarked spans fell too (74 to 47); the authors did not subtract that. |
| 02 | Okonski et al. 2013 | Allow for the fall in daytime passage instead | 0.69 | 0.4694 | 0.5306 | 0.2776 | 0.695 | Cross-check from Table 2. Gives the same answer. |
| 03 | Lindqvist &amp; Mears 2016 | Correct each count for the share of carcasses the searchers found | -0.122 | 0.4792 | 0.5208 | 0.1598 | 0.7268 | People found 34% of test carcasses before marking; a trained dog found 79% after. Better searching hid the drop. |
| 03 | Lindqvist &amp; Mears 2016 | Same, fresh carcasses only | -0.122 | 0.522 | 0.478 | 0.0711 | 0.7067 | Cross-check: leaves out birds older than one search interval, which had a second chance of being found. |
| 04 | Abernathy &amp; Soto 2011 | Correct for carcasses removed between searches (exponential loss, mean 9.0 days) | 0.76 | 0.5343 | 0.4657 | 0.0935 | 0.685 | Searches went from every 7 days to every 28 days. 70% of carcasses were still there at a weekly search and 31% at a four-weekly one. |
| 04 | Abernathy &amp; Soto 2011 | Same, and allow missed carcasses to be found at a later search | 0.76 | 0.6364 | 0.3636 | -0.0796 | 0.6249 | Cross-check: the lowest reasonable value for this study. Assumes a missed carcass is as easy to find next time. |
| 06 | Whitcomb et al. 2015 | Day: strikes per crossing | 0.65 | 0.3499 | 0.6501 | 0.4183 | 0.7895 | Reproduces the paper (42 to 79%). |
| 06 | Whitcomb et al. 2015 | Night: strikes per crossing | 0.13 | 0.8751 | 0.1249 | -0.1229 | 0.318 | Reproduces the paper (-12 to 32%). Unrounded value is 12.5%; the paper prints 13%. |
| 07 | Castellane et al. 2018 | Day: marked against unmarked spans (12 each) | 0.6 | 0.4038 | 0.5962 | 0.3297 | 0.7567 | Published 60% (Table 2). Equal numbers of spans, passage within 4%. |
| 07 | Castellane et al. 2018 | Night: marked against unmarked spans | 0.14 | 0.8557 | 0.1443 | -0.1471 | 0.3617 | Published 14% (-15 to 36%). |
| 07 | Castellane et al. 2018 | All hours | 0.33 | 0.6743 | 0.3257 | 0.1484 | 0.4661 | Reproduces the paper. |
| 07 | Castellane et al. 2018 | Ducks, all hours | 0.48 | 0.5156 | 0.4844 | 0.2152 | 0.6612 | Reproduces the paper (p. 13). Interval added here. |
| 07 | Castellane et al. 2018 | Shorebirds, all hours | 0.21 | 0.7895 | 0.2105 | -0.2742 | 0.5108 | Reproduces the paper (p. 13). Interval added here. |
| 07 | Castellane et al. 2018 | Gulls, all hours | 0.59 | 0.4091 | 0.5909 | 0.1116 | 0.8116 | Reproduces the paper (p. 13). Interval added here. |
| 07 | Castellane et al. 2018 | Grebes and coots, all hours | 0.1 | 0.902 | 0.098 | -0.3436 | 0.3945 | Reproduces the paper (p. 13). Interval added here. |
| 13 | Rasmussen 2001 | Per winter, not in total | 0.89 | 0.3333 | 0.6667 | -1.6311 | 0.9578 | Three winters before were set against one after. Ten birds in all: too few to use. |
| 16 | Zabala &amp; Montoya 2012 | Allow for change at control sections | 0.12 | 0.8788 | 0.1212 | -0.1108 | 0.3047 | Reproduces the paper. No correction needed. Steppe birds, not waterbirds. |
| 14 | Njoroge &amp; Haas 2017 | Carcasses per daytime crossing | 0.46 | 0.5371 | 0.4629 | 0.1999 | 0.6395 | Reproduces the paper. Its authors say 46% is not the effect of marking; not used. |
| 15 | Fairbairn et al. 2012 | Day, winters 1-2 (inside item 06) | 0.71 | 0.2903 | 0.7097 | 0.3902 | 0.8618 | Same strikes as winters 2009-10 and 2010-11 in item 06, Table 1. |
| 15 | Fairbairn et al. 2012 | Night, winters 1-2 (inside item 06; not in the summary) | - | 0.9167 | 0.0833 | -0.3216 | 0.3642 | From Appendix A. Counts only, not adjusted for crossings. |
| Other measures (not collisions, or not a test of markers) |   |   |   |   |   |   |   |   |
|   | Pell &amp; Arsenault 2005 | Fall in share of flocks crossing within 5 m |   |   | 0.631 |   |   | Behavior of flocks in daylight. Not collisions. |
|   | Dray &amp; Holub 2021 | Fall in collisions per flock, lamps on against off |   |   | 0.9161 |   |   | Effect of ultraviolet lamps added to existing markers. One span, cranes. |
|   | Ferrante &amp; Boyle 2014 | Share of struck birds found, all |   |   | 0.2903 |   |   | Basis for calling the DEIR baseline a minimum. |
|   | Ferrante &amp; Boyle 2014 | Share found over land |   |   | 0.3475 |   |   |   |
|   | Ferrante &amp; Boyle 2014 | Share found over open water |   |   | 0.1081 |   |   |   |
|   | Ferrante &amp; Boyle 2014 | Share found, unmarked spans |   |   | 0.2969 |   |   | Same with and without markers, so percent reductions from carcass counts are not biased by this. |
|   | Ferrante &amp; Boyle 2014 | Share found, marked spans |   |   | 0.2797 |   |   |   |
|   | Ferrante &amp; Boyle 2014 | Birds that dropped or fell, per bird found |   |   | 1.6222 |   |   | At least this many deaths per bird found at that site. Shown for scale; not applied to Segment 3. |

**Sheet: Review\_75pct**

| Where the 75 percent comes from (item 10, Table 1) |   |   |   |   |   |
|---|---|---|---|---|---|
| The eight estimates behind the mean, and what is left of each after checking it. |   |   |   |   |   |
| Estimate in the review | Review value | Usable as a collision reduction? | Recalculated (blank = none) | Packet item | Why |
| Keogh 1998 | 0.85 | No |   | not held | Unpublished report. No copy exists in the packet or at the successor utility. Cannot be checked. |
| Rasmussen 2001 | 0.89 | No |   | 13 | Ten geese in all. Three winters before compared with one winter after. Not usable. |
| Pell and Arsenault 2005 | 0.63 | No |   | 09 | Counts flocks passing close to the wire in daylight, not collisions. Its authors warn against this use. |
| Halvorsen and Pruitt 2008 | 0.81 | After correction | 0.4923 | 01, 12 | Markers went on the six spans that had just had their worst year. |
| Abernathy and Soto 2011 | 0.76 | After correction | 0.4657 | 04 | Searches went from weekly to four-weekly after marking. |
| Fairbairn et al. 2012 | 0.71 | No |   | 15 | First two winters of Whitcomb et al. 2015. Counted twice. Daylight only. |
| Okonski et al. 2013 | 0.69 | After correction | 0.5169 | 02 | Unmarked spans fell by 36% in the same drought. |
| Whitcomb et al. 2015 | 0.66 | Daylight only | 0.6501 | 06 | Night result (13%) left out of the review, though 69% of strikes at unmarked spans were at night. |
| Mean of the eight | 0.75 |   |   |   | Reproduces the published 75%. |
| Mean of the four that survive |   |   | 0.5312 |   | For illustration. Freshwater sites, mostly daylight flight. Not carried to Segment 3. |
| Left out by the review |   |   | 0.5208 | 03 | Lindqvist and Mears 2016, set aside as "anomalous" because it found no drop. Corrected for the change of search method it shows about the same effect as the others. |
| The industry guidance (item 11, section 5.2) takes its "60 to 80 percent" from items 09 and 10. It is not a separate source. |   |   |   |   |   |

**Sheet: Day\_night\_effect**

| Effect of markers by day and by night |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Only items 06 and 07 recorded the time of each collision on marked and unmarked wire. They are combined by standard inverse-variance weighting of the log ratios. |   |   |   |   |   |   |
| Input | Ratio | Log ratio | Variance of log ratio | Weight | Reduction | Note |
| Day |   |   |   |   |   |   |
| Whitcomb et al. 2015 | 0.3499 | -1.05 | 0.0672 | 14.8718 | 0.6501 |   |
| Castellane et al. 2018 | 0.4038 | -0.9067 | 0.0668 | 14.9589 | 0.5962 |   |
| Combined | 0.376 | -0.9782 | 0.0335 | 29.8307 | 0.624 | Carried to Seg3\_result |
| Low end of 95% interval |   |   |   |   | 0.4339 | Widened for birds striking in flocks, using the dispersion reported in item 06 for both studies (assumption: item 07 does not report it) |
| High end of 95% interval |   |   |   |   | 0.7503 |   |
| Low end without widening |   |   |   |   | 0.4617 |   |
| High end without widening |   |   |   |   | 0.7374 |   |
| Night |   |   |   |   |   |   |
| Whitcomb et al. 2015 | 0.8751 | -0.1334 | 0.0162 | 61.8024 | 0.1249 |   |
| Castellane et al. 2018 | 0.8557 | -0.1559 | 0.0224 | 44.7278 | 0.1443 |   |
| Combined | 0.8669 | -0.1429 | 0.0094 | 106.53 | 0.1331 | Carried to Seg3\_result |
| Low end of 95% interval |   |   |   |   | -0.1022 | Widened for birds striking in flocks, using the dispersion reported in item 06 for both studies (assumption: item 07 does not report it) |
| High end of 95% interval |   |   |   |   | 0.3182 |   |
| Low end without widening |   |   |   |   | -0.0482 |   |
| High end without widening |   |   |   |   | 0.2831 |   |

**Sheet: Seg3\_passage**

| Segment 3 passage, day and night, both in birds |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Corrects DEIR Table 3.4-8, which adds birds (day) to radar echoes (night). Method otherwise as in the survey file. |   |   |   |   |   |   |   |   |   |   |
| Species group | Birds per daylight hour | Day passages (birds) | Share of identified night echoes | Night echoes per year | DEIR night column (echoes) | Birds per echo (thermal camera) | Night passages (birds) | All passages (birds) | Day share, corrected | Day share, DEIR |
| Ducks | 26.2347 | 116200 | 0.2122 | 13191.6 | 13200 | 6.3985 | 84500 | 200700 | 0.579 | 0.898 |
| Shorebirds | 86.8231 | 384600 | 0.1699 | 10563.4 | 10600 | 20.8995 | 221500 | 606100 | 0.6345 | 0.9732 |
| Gulls and terns | 148.058 | 655900 | 0.3951 | 24563.7 | 24600 | 3 | 73800 | 729700 | 0.8989 | 0.9639 |
| Grebes and coots | 0.4456 | 2000 | 0.1724 | 10715 | 10700 | 1.1981 | 12800 | 14800 | 0.1351 | 0.1575 |
| Herons, egrets, pelicans | 4.2857 | 19000 | 0.0504 | 3133.64 | 3100 | 1.0968 | 3400 | 22400 | 0.8482 | 0.8597 |
| All groups | 265.847 | 1177700 | 1 | 62167.3 | 62200 | 6.3666 | 396000 | 1573700 | 0.7484 | 0.9498 |
| Constants and checks |   |   |   |   |   |   |   |   |   |   |
| Daylight hours per year | 4430 | Survey file, README row A8 |   |   |   |   |   |   |   |   |
| Darkness hours per year | 4330 | Survey file, README row A8 |   |   |   |   |   |   |   |   |
| Echoes per hour of darkness | 14.3573 | Survey file, Night\_radar |   |   |   |   |   |   |   |   |
| Echoes per hour, nights with high tide 2100-0300 | 20.2778 | 24 of 52 nights |   |   |   |   |   |   |   |   |
| Echoes per hour, other nights | 9.2463 | 28 of 52 nights |   |   |   |   |   |   |   |   |
| Ratio, high-tide nights to other nights | 2.1931 | Item 17 (p. 2) reports about three times for shorebirds |   |   |   |   |   |   |   |   |
| Assumptions: the 388 echoes the camera could not identify had the same mix and flock size as the identified ones. Large flocks are easier to identify, so birds per echo may be somewhat high. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Seg3\_result**

| Segment 3: the figure, its range and the new Table 3.4-10 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Deaths are split into day and night using strike rates from the unmarked south Bay line (item 17), then reduced by the day and night effects from items 06 and 07. |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. What share of collisions happens at night? |   |   |   |   |   |   |   |   |   |   |   |
| Species group | Deaths per year before mitigation (DEIR) | Strikes per 100,000 birds, day (item 17) | Strikes per 100,000 birds, night (item 17) | Day passages, Segment 3 | Night passages, Segment 3 | Expected strikes, day | Expected strikes, night | Night share of collisions | Deaths by day | Deaths at night | Night share in item 17 itself |
| Ducks | 92 | 9.2105 | 35.4067 | 116200 | 84500 | 10.7026 | 29.9187 | 0.7365 | 24.2396 | 67.7604 | 0.7789 |
| Shorebirds | 58 | 2.1092 | 8.5028 | 384600 | 221500 | 8.1119 | 18.8336 | 0.699 | 17.4608 | 40.5392 | 0.7302 |
| Gulls and terns | 24 | 3.0879 | 4.9587 | 655900 | 73800 | 20.2534 | 3.6595 | 0.153 | 20.3272 | 3.6728 | 0.1875 |
| Grebes and coots | 33 | 86.9565 | 187.097 | 2000 | 12800 | 1.7391 | 23.9484 | 0.9323 | 2.2342 | 30.7658 | 0.9355 |
| Herons, egrets, pelicans | 7 | 12.1951 | 35.2941 | 19000 | 3400 | 2.3171 | 1.2 | 0.3412 | 4.6117 | 2.3883 | 0.375 |
| All groups | 214 |   |   | 1177700 | 396000 | 43.1242 | 77.5602 | 0.6782 | 68.8734 | 145.127 | 0.7103 |
| Step 2. How much do markers reduce each part? (from Day\_night\_effect) |   |   |   |   |   |   |   |   |   |   |   |
|   | Best estimate | Low | High |   |   |   |   |   |   |   |   |
| By day | 0.624 | 0.4339 | 0.7503 |   |   |   |   |   |   |   |   |
| At night | 0.1331 | -0.1022 | 0.3182 |   |   |   |   |   |   |   |   |
| Step 3. New Table 3.4-10 |   |   |   |   |   |   |   |   |   |   |   |
| Species group | Before mitigation | Reduction | With BIO-7 | Low reduction | With BIO-7, low | High reduction | With BIO-7, high | DEIR reduction | DEIR with BIO-7 |   |   |
| Ducks | 92 | 0.2625 | 67.8543 | 0.039 | 88.4104 | 0.4321 | 52.2509 | 0.75 | 23 |   |   |
| Shorebirds | 58 | 0.2809 | 41.7079 | 0.0592 | 54.5685 | 0.4483 | 31.9992 | 0.75 | 14.5 |   |   |
| Gulls and terns | 24 | 0.5489 | 10.8269 | 0.3519 | 15.5553 | 0.6841 | 7.5805 | 0.75 | 6 |   |   |
| Grebes and coots | 33 | 0.1664 | 27.5103 | -0.0659 | 35.1762 | 0.3475 | 21.5333 | 0.75 | 8.25 |   |   |
| Herons, egrets, pelicans | 7 | 0.4565 | 3.8044 | 0.251 | 5.2431 | 0.6029 | 2.78 | 0.75 | 1.75 |   |   |
| All groups | 214 | 0.2911 | 151.704 | 0.0703 | 198.954 | 0.4573 | 116.144 | 0.75 | 53.5 |   |   |
| California Ridgway's rail | not est. | none claimed | not est. |   |   |   |   |   |   |   |   |
| California least tern | not est. | none claimed | not est. |   |   |   |   |   |   |   |   |
| Low and high pair the low ends (or the high ends) of both the day and the night interval, which is wider than a true 95% interval. Group rows show timing only; they are not tested group effects. Herons, egrets and pelicans have no marker trial at all. |   |   |   |   |   |   |   |   |   |   |   |
| Step 4. Against the threshold |   |   |   |   |   |   |   |   |   |   |   |
| Threshold, birds per year | 60 |   |   |   |   |   |   |   |   |   |   |
| Residual, best estimate | 151.704 |   |   |   |   |   |   |   |   |   |   |
| Over the threshold by | 91.7038 |   |   |   |   |   |   |   |   |   |   |
| Reduction needed to reach the threshold | 0.7196 |   |   |   |   |   |   |   |   |   |   |
| Residual at the high end of the range | 116.144 |   |   |   |   |   |   |   |   |   |   |
| Is the threshold met anywhere in the range? | No |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| What if we had made a different choice? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each row changes one thing. Residual is birds per year, all groups, against a threshold of 60. |   |   |   |   |   |   |
| Case | Day effect | Night effect | Night share of collisions | Reduction | Residual, birds per year | Note |
| CARRIED: site timing, items 06 and 07 combined | 0.624 | 0.1331 | 0.6782 | 0.2911 | 151.704 | Matches Seg3\_result, cell D25. |
| Item 07 alone | 0.5962 | 0.1443 | 0.6782 | 0.2897 | 151.995 |   |
| Item 06 alone | 0.6501 | 0.1249 | 0.6782 | 0.2939 | 151.099 |   |
| Night share taken straight from item 17, by group | 0.624 | 0.1331 | 0.7103 | 0.2753 | 155.082 | No use of Segment 3 passage counts at all. |
| No credit for markers at night | 0.624 | 0 | 0.6782 | 0.2008 | 171.023 | Neither trial showed a night benefit that could be told apart from zero. |
| Day effect taken from the four corrected carcass studies | 0.4989 | 0.1331 | 0.6782 | 0.2509 | 160.318 | Items 01, 02, 03, 04. These are mostly-daylight sites, not pure daylight. |
| Night effect with the two night-flight studies that screening left out | 0.624 | 0.1069 | 0.6782 | 0.2733 | 155.515 | Figures from the search log only; papers not in hand. |
| DEIR passage counts left uncorrected (echoes treated as birds) | 0.624 | 0.1331 | 0.3165 | 0.4686 | 113.713 | Shows how much the unit error matters. |
| Every collision in daylight | 0.624 | 0.1331 | 0 | 0.624 | 80.4636 | Best case for timing. Still over the threshold. |
| Item 07 group-by-group reductions applied directly |   |   |   | 0.3573 | 137.53 | Ducks 48%, shorebirds 21%, gulls 59%, grebes and coots 10%. Herons and pelicans: 33% (item 07 overall), as none were studied. |
| Item 07 overall result applied directly |   |   |   | 0.3257 | 144.297 | 33% from the most similar site. |
| DEIR as circulated |   |   |   | 0.75 | 53.5 | 75% for all groups. |
| Red = over the threshold of 60. |   |   |   |   |   |   |

**Sheet: Screening\_check**

| Screening: what was left out, and whether it matters |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From Literature\_search\_log.xlsx. The three studies below were excluded with the reason "NS - no significant effect, no reduction to extract". We do not hold the papers. |   |   |   |   |   |   |
| A. Studies excluded for finding no effect (figures from the log only) |   |   |   |   |   |   |
| Study (log number) | Unmarked or before | Marked or after | Ratio | Reduction | In night pool? | What the log says |
| X3 Brandvold &amp; Sye 2014, ducks and coots, brackish lagoon | 31 | 28 | 0.9032 | 0.0968 | Yes | Spirals on alternate spans, 10 and 10. Equal passage. Strike sensors, two winters. Most birds crossed between dusk and dawn. P = 0.70. |
| X12 Murchison &amp; Oyelaran 2020, eared grebes, saline lake | 44 | 45 | 1.0227 | -0.0227 | Yes | Swinging markers on 16 of 32 spans, three autumns. Passage equal by radar. All timed strikes at night. |
| X14 Tennant 2016, waterbirds, managed wetland (thesis) | 24 | 22 | 0.9676 | 0.0324 | No | Before-after with reference spans (19 and 18). Too small to detect an effect under about 60%. Time of day not given. |
| Leaving out studies because they found nothing pushes any average upward. All three are relevant here: ducks, coots and grebes, two of them in salty or brackish water. |   |   |   |   |   |   |
| B. Night effect if X3 and X12 are added |   |   |   |   |   |   |
| Study | Ratio | Log ratio | Variance | Weight | Reduction | Note |
| Whitcomb et al. 2015, night | 0.8751 | -0.1334 | 0.0162 | 61.8024 | 0.1249 |   |
| Castellane et al. 2018, night | 0.8557 | -0.1559 | 0.0224 | 44.7278 | 0.1443 |   |
| X3 Brandvold &amp; Sye | 0.9032 | -0.1018 | 0.068 | 14.7119 | 0.0968 |   |
| X12 Murchison &amp; Oyelaran | 1.0227 | 0.0225 | 0.0449 | 22.2472 | -0.0227 |   |
| Combined, four studies | 0.8931 | -0.113 | 0.007 | 143.489 | 0.1069 | X3 is treated as all night, which the log does not quite say. Used only in Sensitivity. |
| C. Night share if the DEIR passage table is not corrected |   |   |   |   |   |   |
| Species group | Deaths per year | Expected strikes, day | Night echoes (DEIR) | Expected strikes, night | Night share |   |
| Ducks | 92 | 10.7026 | 13200 | 4.6737 | 0.304 |   |
| Shorebirds | 58 | 8.1119 | 10600 | 0.9013 | 0.1 |   |
| Gulls and terns | 24 | 20.2534 | 24600 | 1.2198 | 0.0568 |   |
| Grebes and coots | 33 | 1.7391 | 10700 | 20.0194 | 0.9201 |   |
| Herons, egrets, pelicans | 7 | 2.3171 | 3100 | 1.0941 | 0.3207 |   |
| All groups, weighted by deaths | 214 |   |   |   | 0.3165 |   |
| D. Search flow (recalculated from the log) |   |   |   |   |   |   |
| Records found, four searches | 412 | Log, sheet "Searches", column F |   |   |   |   |
| Duplicates removed | 125 |   |   |   |   |   |
| Titles and abstracts screened | 287 |   |   |   |   |   |
| Set aside at title or abstract | 251 |   |   |   |   |   |
| Full text sought | 36 |   |   |   |   |   |
| Not obtained | 2 | Keogh 1998; Tolliver 1987 |   |   |   |   |
| Assessed in full | 34 |   |   |   |   |   |
| Excluded at full text | 15 |   |   |   |   |   |
| In the packet | 19 |   |   |   |   |   |

**Sheet: Devices**

| Marker choice: what it would mean for Segment 3 |   |   |   |
|---|---|---|---|
| Durability from item 18 (salt-water estuary, 115 and 230 kV). Unit costs from item 11 (2019 survey) and item 18. |   |   |   |
|   | Spiral (PVC) | Swinging plate | Source or method |
| Collisions on 6 spans each, same line (item 07) | 61 | 57 | Random assignment, P = 0.71. No difference shown. |
| Not functional after 4 years in salt air | 0.06 | 0.47 | Item 18, Table 1 |
| Markers needed on two shield wires | 740 | 740 | 2.3 miles at 10 m on each wire |
| Not functional by year 4 if none are replaced | 44.4 | 347.8 | Count of markers |
| Purchase and installation by ground crew, low | 28120 | 40700 | Item 11, Table 5-1. Over-water access will cost more. |
| Purchase and installation by ground crew, high | 44400 | 81400 | Item 11, Table 5-1 |
| Replacing the year-4 failures by helicopter | 9324 | 73038 | Item 18: about \$210 each |

**Sheet: Item12\_spans**

| Item 12: carcasses by span, Stroud Marsh, five seasons |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Caddo Field Services 2004, Table 4-1 (Packet\_4\_items\_12-15.pdf, PDF pages 1-2). Column H marks the six spans that item 01 later fitted with diverters. |   |   |   |   |   |   |   |
| Span | 1999-00 | 2000-01 | 2001-02 | 2002-03 | 2003-04 | 5-season total (printed) | Marked in 2004? (item 01, Table 1) |
| 1 to 2 | 0 | 0 | 2 | 0 | 0 | 2 | No |
| 2 to 3 | 2 | 4 | 0 | 1 | 0 | 7 | No |
| 3 to 4 | 2 | 2 | 2 | 1 | 2 | 9 | No |
| 4 to 5 | 0 | 2 | 0 | 1 | 3 | 6 | No |
| 5 to 6 | 1 | 3 | 1 | 2 | 1 | 8 | No |
| 6 to 7 | 1 | 2 | 0 | 0 | 1 | 4 | No |
| 7 to 8 | 4 | 7 | 2 | 3 | 12 | 28 | Yes |
| 8 to 9 | 3 | 1 | 0 | 2 | 1 | 7 | No |
| 9 to 10 | 2 | 1 | 2 | 2 | 1 | 8 | No |
| 10 to 11 | 2 | 2 | 1 | 1 | 1 | 7 | No |
| 11 to 12 | 0 | 1 | 1 | 1 | 1 | 4 | No |
| 12 to 13 | 2 | 2 | 0 | 1 | 2 | 7 | No |
| 13 to 14 | 4 | 4 | 2 | 5 | 14 | 29 | Yes |
| 14 to 15 | 5 | 6 | 4 | 6 | 11 | 32 | Yes |
| 15 to 16 | 2 | 0 | 3 | 2 | 0 | 7 | No |
| 16 to 17 | 0 | 1 | 1 | 1 | 2 | 5 | No |
| 17 to 18 | 3 | 1 | 3 | 4 | 3 | 14 | No |
| 18 to 19 | 1 | 5 | 1 | 4 | 2 | 13 | No |
| 19 to 20 | 0 | 0 | 1 | 1 | 0 | 2 | No |
| 20 to 21 | 2 | 0 | 2 | 2 | 0 | 6 | No |
| 21 to 22 | 2 | 3 | 4 | 4 | 10 | 23 | Yes |
| 22 to 23 | 6 | 3 | 3 | 4 | 9 | 25 | Yes |
| 23 to 24 | 3 | 2 | 0 | 1 | 0 | 6 | No |
| 24 to 25 | 0 | 1 | 2 | 1 | 0 | 4 | No |
| 25 to 26 | 3 | 4 | 0 | 3 | 1 | 11 | No |
| 26 to 27 | 3 | 3 | 0 | 2 | 1 | 9 | No |
| 27 to 28 | 0 | 2 | 3 | 0 | 2 | 7 | No |
| 28 to 29 | 3 | 1 | 1 | 2 | 2 | 9 | No |
| 29 to 30 | 0 | 0 | 0 | 4 | 3 | 7 | No |
| 30 to 31 | 1 | 2 | 8 | 4 | 3 | 18 | No |
| 31 to 32 | 0 | 3 | 4 | 2 | 7 | 16 | Yes |
| 32 to 33 | 1 | 1 | 0 | 0 | 0 | 2 | No |
| 33 to 34 | 0 | 0 | 0 | 1 | 1 | 2 | No |
| 34 to 35 | 1 | 0 | 1 | 2 | 4 | 8 | No |
| 35 to 36 | 0 | 2 | 2 | 0 | 0 | 4 | No |
| 36 to 37 | 2 | 3 | 3 | 4 | 1 | 13 | No |
| 37 to 38 | 3 | 3 | 2 | 1 | 0 | 9 | No |
| 38 to 39 | 1 | 0 | 2 | 1 | 1 | 5 | No |
| 39 to 40 | 2 | 1 | 2 | 0 | 2 | 7 | No |
| 40 to 41 | 1 | 1 | 0 | 0 | 0 | 2 | No |
| 6 marked spans | 21 | 26 | 19 | 24 | 63 | 153 |   |
| 34 other spans | 47 | 53 | 46 | 52 | 41 | 239 |   |
| All spans | 68 | 79 | 65 | 76 | 104 | 392 |   |
| Share at the 6 spans | 0.3088 | 0.3291 | 0.2923 | 0.3158 | 0.6058 | 0.3903 |   |
| The six spans took 29 to 33% of carcasses in each of the four earlier seasons and 61% in the one year used to choose them. |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Raw\_day, Raw\_night, Raw\_thermal)

## BIO-7\_Wire\_Marking\_Literature\_Review.docx

[Open the file](output/BIO-7_Wire_Marking_Literature_Review.docx) · Word document, 344 KB

Technical appendix to Final EIR Section 3.4, Impact BIO-4 and Mitigation Measure BIO-7. State Clearinghouse No. 2025080417. Guadalupe Institute for Applied Ecology, San Jose. December 2026.

#### Summary

[TABLE]

Table 1. Studies excluded for finding no effect (figures from the search log only)

**How much does marking reduce collisions, for which birds, and how good is the evidence?** By day, markers cut collisions by about 60 percent (62; range 43 to 75). At night the best estimate is 13 percent, and the range (−10 to 32) includes no benefit. The evidence is moderate for ducks, fair for gulls, and weak for shorebirds, grebes and coots. There is none for herons, egrets, pelicans, terns or rails. The Draft EIR’s 75 percent comes from a review that used daylight results only, counted one study twice and averaged in studies with counting errors. The sound studies in it show about half once those errors are corrected.

**What figure can Segment 3 carry?** 29 percent, because about two-thirds of collisions there are expected at night (68 percent). The Draft EIR says 95 percent of passages are in daylight, but it compares *birds* by day with radar *echoes* by night, and one echo is often a flock. Counted in birds, 75 percent are in daylight. A bird crossing at night is also about 1.6 to 4 times as likely to hit the wire.

**Which device, and what care?** A PVC spiral, every 10 meters on both shield wires, staggered. In the one side-by-side test, spirals and swinging plates did equally well (61 and 57 collisions). In salt air, 6 percent of spirals had failed after four years, against 47 percent of swinging plates. Inspect every September, keep at least 95 percent working, and count collisions by day and by night.

|                                                | **Draft EIR** | **This review** | **Range**        |
|------------------------------------------------|---------------|-----------------|------------------|
| Reduction in collisions, all groups            | 75%           | **29%**         | 7 to 46%         |
| Birds killed per year with BIO-7 (214 without) | 54            | **152**         | 116 to 199       |
| Below the threshold of 60?                     | Yes           | **No**          | No, at any point |

Table 2. The marker studies, judged

#### 1. What CDFW asked, and where it is answered

| **CDFW comment, November 20, 2026**                                                                 | **Answer**                                                                                                       |
|-----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| 4\. Describe the design, methods and limits of each study. Let the reader reproduce any percentage. | Sections 2 to 4. Every percentage is a live formula in the companion workbook, traced to a source page.          |
| 5\. Explain why results from elsewhere hold for Segment 3, including for rail and tern.             | Section 5. They hold in part for ducks, shorebirds, gulls, grebes and coots. They do not extend to rail or tern. |
| 6\. Name the device, its upkeep, a performance standard and a way to check it.                      | Sections 6 and 8.                                                                                                |
| 7\. Supply copies of all literature relied on.                                                      | All 19 packet items are in hand. Nothing outside the packet is relied on (see References).                       |

Table 3. The eight estimates behind the 75 percent

**Terms.** A *shield wire* is the thin top wire that guards against lightning; most birds that collide hit this one. *Passage* is the number of birds crossing the line. *Reference spans* are unmarked spans watched over the same period, to show what would have happened without markers. A *range* is a 95 percent confidence interval unless the text says otherwise; if it includes zero, the study could not rule out no effect. *Item* numbers are those of the literature packet.

#### 2. How the evidence was gathered and judged

##### 2.1 Search and screening

Four searches on November 23 to 30, 2026 returned 412 records, or 287 after duplicates were removed. Of these, 36 were sought in full, 2 could not be obtained, 15 were excluded after reading, and 19 went into the packet. One person, on the Applicant’s staff, did all the screening. We worked from the packet and the log and ran no new searches.

Twelve of the 15 exclusions are sound: the studies had no markers, no power line or no data, or did not look at collisions. **Three are not.** The log gives the reason as “NS – no significant effect, no reduction to extract.” Leaving out studies because they found nothing pushes any average upward, and these three concern birds and settings close to ours.

| **Log no.** | **Birds and place**                                                  | **Result in the log**                          | **Reduction we calculate** |
|-------------|----------------------------------------------------------------------|------------------------------------------------|----------------------------|
| X3          | Ducks and coots, brackish lagoon; most crossed between dusk and dawn | 31 collisions at unmarked spans, 28 at marked  | 10%                        |
| X12         | Eared grebes, saline lake; all timed strikes at night                | 44 unmarked, 45 marked                         | −2%                        |
| X14         | Waterbirds, managed wetland                                          | 24 before, 22 after; reference spans 19 and 18 | 3%                         |

Table 4. Strength of evidence that markers reduce collisions, by bird group

We have not read these papers and do not rely on them. We used the log entries once, as a test of our figure (Section 5.4). The papers should be obtained and read before the Final EIR is certified.

##### 2.2 Five questions asked of every study

A study can give a wrong answer in predictable ways. We asked: (1) Did it count collisions, or something else? (2) Was there a fair comparison with unmarked wire over the same period? (3) Were the marked spans chosen without bias? (4) Was the search effort the same throughout? (5) Was the time of day recorded? Table 2 gives the answers. Where a study reported enough to fix a problem, we fixed it and show both figures.

| **Item and study** | **Counts collisions** | **Fair comparison** | **Unbiased choice of spans** | **Same search effort** | **Day and night apart** | **Reported**       | **After checking**      | **Use**     |
|--------------------|-----------------------|---------------------|------------------------------|------------------------|-------------------------|--------------------|-------------------------|-------------|
| 07 Castellane 2018 | Yes                   | Yes                 | Yes, random                  | Yes                    | Yes                     | 33%                | 33%; day 60%, night 14% | **Carried** |
| 06 Whitcomb 2015   | Yes                   | Yes                 | Yes, swapped yearly          | Yes                    | Yes                     | Day 65%, night 13% | Same                    | **Carried** |
| 02 Okonski 2013    | Yes                   | Yes, but not used   | Yes, coin toss               | Yes                    | No                      | 69%                | 52%                     | Support     |
| 01 Halvorsen 2008  | Yes                   | Yes, but not used   | **No**, worst spans          | Yes                    | No                      | 81%                | 49%                     | Support     |
| 04 Abernathy 2011  | Yes                   | No                  | Yes, whole line              | **No**                 | No                      | 76%                | 47%                     | Support     |
| 03 Lindqvist 2016  | Yes                   | No                  | Yes, whole line              | **No**                 | No                      | −12%               | 52%                     | Support     |
| 16 Zabala 2012     | Yes                   | Yes                 | Yes, matched                 | Yes                    | No                      | 12%                | 12%                     | Context     |
| 14 Njoroge 2017    | Yes                   | No                  | **No**, busiest part         | Yes                    | No                      | 46% per crossing   | 46%                     | Context     |
| 13 Rasmussen 2001  | Yes                   | No                  | Yes, whole crossing          | **No**                 | No                      | 89%                | Not usable              | None        |
| 09 Pell 2005       | **No**, close passes  | No                  | Yes, whole line              | Yes                    | Day only                | 63%                | Not collisions          | Context     |
| 15 Fairbairn 2012  | Yes                   | Yes                 | Same trial as 06             | Yes                    | Yes                     | 71%, day           | Part of item 06         | None        |
| 08 Dray 2021       | Yes, lamps            | Yes                 | One span only                | Yes                    | Night only              | 92%                | Not markers             | Context     |
| 19 Ostrander 2024  | Not stated            | Not stated          | Not stated                   | Not stated             | Night only              | 88%                | Cannot be checked       | None        |

Table 5. Corrected Table 3.4-8: estimated passages per year through the wire zone, in birds

Items 05, 12, 17 and 18 do not test markers and are used for other purposes. Items 10 and 11 are a review and a guide (Section 3.4). “Reported” for item 03 is our percentage from its counts.

#### 3. The studies, one by one

The page and table behind every number in this section are listed in the companion workbook, sheet Source_data.

##### 3.1 Two trials that timed each collision: the basis for our figure

**Castellane et al. 2018 (item 07).** *Design.* A 230-kV line with two shield wires crosses 14 diked salt ponds. Of its 24 spans, 12 were chosen at random to stay bare, 6 got spirals and 6 got swinging plates with glow-in-the-dark panels, all every 10 meters and staggered. Strike sensors, thermal video and carcass searches ran for two years. Radar showed that passage over marked and unmarked spans was within 4 percent. *Result.* 175 collisions at unmarked spans and 118 at marked: 33 percent fewer. By day the drop was 60 percent (52 to 21). At night it was 14 percent (97 to 83; range −15 to 36). Gulls fell by 59 percent, ducks 48, shorebirds 21, grebes and coots 10; the ranges for the last two include zero. *Limits.* The markers were new, 24 spans is a small number, and grebe strikes came in a few large events. No rail or tern was recorded, and the authors call extending the result to species they did not record “guesswork.” *What we took.* The day and night effects and the device comparison. This is the closest match to Segment 3 in the packet.

**Whitcomb et al. 2015 (item 06), with its interim report, Fairbairn et al. 2012 (item 15).** *Design.* Ten spans of a 230-kV line at a river crane roost were split into two sets of five. Swinging markers moved from one set to the other each year for four winters, so every span served as both. Sensors and thermal video recorded strikes; crossings were counted by day and by night. *Result.* Strikes per crossing fell 65 percent by day (42 to 79) and 13 percent at night (−12 to 32). At unmarked spans, 69 percent of strikes were at night. *Limits.* Freshwater, and 71 percent cranes. Night strikes came in bursts when flocks were flushed, so the true night range is somewhat wider; we allow for that. *What we took.* The day and night effects. Item 15 covers the first two winters of this same trial. It reported the daylight drop of 71 percent in its summary and left the night counts (60 unmarked, 55 marked) to an appendix. We do not count it separately.

##### 3.2 Four carcass studies: about half, once corrected

**Halvorsen and Pruitt 2008 (item 01), corrected with Caddo Field Services 2004 (item 12).** *Design.* All 40 spans of a 115-kV line over a prairie marsh were searched weekly for a season. The six spans with the most carcasses got yellow spirals, and the search was repeated. *Reported.* 63 carcasses fell to 12: 81 percent. *Problem.* The spans were picked because they had just had their worst year. Such spans tend to fall back the next year whatever is done. Item 12, the utility’s own record for the four years before, shows those six spans averaging 22.5 carcasses, not 63. *Corrected.* In those four years the six spans had 90 carcasses for every 198 at the other 34 (0.455). After marking they had 12 for every 52 (0.231). That is a 49 percent drop (range 0 to 74). *Use.* Support for a daytime effect on geese and ducks.

**Okonski et al. 2013 (item 02).** *Design.* Twelve pairs of spans on a 230-kV line at a freshwater wetland; a coin toss decided which of each pair got swinging plates. Two winters before and two after, searched weekly. *Reported.* Marked spans fell from 88 carcasses to 27: 69 percent. *Problem.* Drought cut bird numbers, and the unmarked spans fell too, from 74 to 47. The authors say so but did not subtract it. *Corrected.* Marked spans fell to 0.307 of their earlier count and unmarked spans to 0.635, a drop of 52 percent due to marking (range 15 to 73). Using the authors’ passage counts instead gives 53 percent. *Limits.* No data from darkness; a little over four-fifths of passage was by day. *Use.* Support; the best of the four.

**Abernathy and Soto 2011 (item 04).** *Design.* Nine spans at a reservoir, all marked with spirals; two winters before and two after. *Reported.* 72 carcasses fell to 17: 76 percent. *Problem.* Searches went from every 7 days to every 28 days after marking. Scavengers removed carcasses after 9 days on average, so about 70 percent were still there at a weekly search but only 31 percent at a four-weekly one. The authors made no adjustment. *Corrected.* 47 percent (range 9 to 69), or 36 percent if missed carcasses could be found on a later visit. *Limits.* No reference spans. *Use.* Support.

**Lindqvist and Mears 2016 (item 03).** *Design.* A 138-kV line crossed daily by gulls between a landfill and a roost, all marked with spirals; one year before and one after. *Reported.* 41 carcasses before and 46 after: no benefit. *Problem.* People searched the first year and found 34 percent of test carcasses. A trained dog searched the second and found 79 percent. *Corrected.* 121 estimated carcasses fell to 58: 52 percent (range 16 to 73). *Limits.* No reference spans, one year each side. *Use.* Support for a daytime effect on gulls. This study does not show that markers fail.

##### 3.3 Studies we read but do not carry

**Zabala and Montoya 2012 (item 16).** The largest study: 68 km of line for four years, with matched unmarked sections. Grey spirals cut carcasses by 12 percent (−11 to 30). It is well designed and needs no correction, but the birds were larks, pigeons and bustards of dry farmland. The authors warn against applying it to ducks or gulls. It shows that markers do not work everywhere.

**Njoroge and Haas 2017 (item 14).** One winter, 4 km marked and 4 km bare. More carcasses lay under the marked part (57 against 42) because it crossed the busier pond edge. Per daytime crossing the rate was 46 percent lower, but crossings at night were not counted. The authors do not claim 46 percent as the effect, and nor do we.

**Rasmussen 2001 (item 13).** Nine dead geese in three winters, then one in the winter after 14 spheres were hung. The reported 89 percent sets three winters against one. Per winter the drop is 67 percent, on ten birds in all. Too few to use.

**Pell and Arsenault 2005 (item 09).** Observers watched flocks in daylight before and after spirals went up. The share passing within 5 meters of a wire fell from 27.1 to 10.0 percent, a 63 percent drop. This is behavior, not collisions; the authors say it does not follow that deaths would fall by 63 percent. The Draft EIR cites it as a 63 percent reduction in collisions, which is wrong.

**Dray and Holub 2021 (item 08).** Near-ultraviolet lamps on one already-marked span, on alternate nights: 37 collisions with lamps off and 3 with them on. Promising, but it is one span, one spring and almost entirely cranes. The authors did not test salt-marsh edges or nesting colonies and raise insects and disorientation in fog as open questions. **Ostrander 2024 (item 19)** reports 88 percent fewer night strikes with LED markers. It is an abstract by the maker of the product, with no counts or methods and no reply to requests for more. Neither supports a claim at Segment 3.

##### 3.4 The review and the guide behind the 75 percent

**Vanterpool et al. 2019 (item 10)** averaged eight percentages with equal weight. The arithmetic is right; the inputs are not.

| **Estimate in the review** | **Value** | **What we found**                              | **After checking**     |
|----------------------------|-----------|------------------------------------------------|------------------------|
| Keogh 1998                 | 85%       | Unpublished; no copy exists to check           | None                   |
| Rasmussen 2001             | 89%       | Ten geese; three winters against one           | None                   |
| Pell and Arsenault 2005    | 63%       | Close passes, not collisions                   | None                   |
| Fairbairn et al. 2012      | 71%       | Same strikes as Whitcomb et al.; counted twice | None                   |
| Halvorsen and Pruitt 2008  | 81%       | Worst spans chosen after their worst year      | 49%                    |
| Abernathy and Soto 2011    | 76%       | Fewer searches after marking                   | 47%                    |
| Okonski et al. 2013        | 69%       | Drop at unmarked spans not subtracted          | 52%                    |
| Whitcomb et al. 2015       | 66%       | Daylight only; the night result (13%) left out | 65%, day               |
| **Average**                | **75%**   |                                                | **53% (four studies)** |

Table 6. Expected share of collisions at night

The review also set aside Lindqvist and Mears as “anomalous” because it found no drop. The 53 percent is for illustration only. It describes geese, ducks and cranes at freshwater sites, mostly by day. **The industry guide (item 11)** gives 60 to 80 percent, but takes it from Pell and Arsenault and from this review. The Draft EIR’s three sources are therefore one line of evidence, not three.

##### 3.5 Studies used for other purposes

**Harlow and Dietz 1996 (item 17)** recorded strikes on 4.4 km of unmarked 115-kV line across salt ponds and marsh between Alviso and Newark for 24 months. Recorders printed the time of each strike, and passage was counted by day and by night *in birds*. Of 264 timed strikes, 191 (72 percent) were at night. It is 30 years old and the line had one shield wire, but it is local, covers the same bird groups and is the only source of strike rates by hour for them. We use those rates in Section 5. **Ferrante and Boyle 2014 (item 05)** watched 310 birds hit a wire and searched within 12 hours. Only 29 percent were found (35 percent over land, 11 percent over water), and the share was the same with and without markers. We use it in Section 5.5. **Sundaram and Kettle 2022 (item 18)** is covered in Section 6.

#### 4. What the evidence shows

Three conclusions stand out. First, markers work by day. Two sensor trials and four corrected carcass studies agree on roughly half to two-thirds. Second, no one has shown that they work at night. Both trials found a small drop that could be chance. Third, the result at any site therefore depends on when its birds hit the wire. The 75 percent figure left that question out.

Figure 1. What each study found. Filled circles: after checking. Open circles: as reported, where different. Bars: 95 percent range.

(picture: Chart of percent reduction in collisions for each study. Day results cluster between 47 and 65 percent; night results are near 13 percent with ranges that include zero; the Draft EIR value of 75 percent lies above every checked estimate.)

Source: workbook, sheet Study_recalc. Three errors raised published figures and one hid a benefit. Corrected, all four studies land between 47 and 52 percent.

| **Birds**                       | **Best evidence**                   | **Reduction found**                                                         | **Strength for Segment 3**                                              |
|---------------------------------|-------------------------------------|-----------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Ducks                           | Item 07; items 01, 02, 04 corrected | 48% at salt ponds, all hours (22 to 66). About half at mostly-daytime sites | **Moderate.** One random trial in the right habitat; three others agree |
| Gulls                           | Item 07; item 03 corrected          | 59% (11 to 81); 52% (16 to 73)                                              | **Fair.** Two studies agree; small counts                               |
| Shorebirds                      | Item 07                             | 21% (−27 to 51)                                                             | **Weak.** One study; no effect not ruled out                            |
| Grebes and coots                | Item 07                             | 10% (−34 to 39)                                                             | **Weak.** One study; strikes mostly at night                            |
| Cranes and geese                | Item 06; items 01, 04               | 65% by day, 13% at night                                                    | Not among the groups counted at Segment 3                               |
| Herons, egrets, pelicans        | None                                | Not tested                                                                  | **None**                                                                |
| Terns, including least tern     | None                                | Not tested                                                                  | **None**                                                                |
| Rails, including Ridgway’s rail | None                                | Not tested                                                                  | **None**                                                                |

Table 7. Replacement for Table 3.4-10: estimated annual collision mortality with BIO-7

#### 5. What this means for Segment 3

##### 5.1 When birds cross: Table 3.4-8 mixes birds and echoes

The day surveys counted birds. The night survey counted radar targets, and the survey file says “a target is one radar echo.” Table 3.4-8 adds the two. The same file has the fix: the thermal camera counted the birds in each identified echo. One duck echo held 6.4 birds on average and one shorebird echo 20.9.

| **Species group**        | **Day (birds)** | **Night in Draft EIR (echoes)** | **Birds per echo** | **Night (birds)** | **Total (birds)** | **Day share, Draft EIR** | **Day share, corrected** |
|--------------------------|-----------------|---------------------------------|--------------------|-------------------|-------------------|--------------------------|--------------------------|
| Ducks                    | 116,200         | 13,200                          | 6.4                | 84,500            | 200,700           | 90%                      | 58%                      |
| Shorebirds               | 384,600         | 10,600                          | 20.9               | 221,500           | 606,100           | 97%                      | 63%                      |
| Gulls and terns          | 655,900         | 24,600                          | 3.0                | 73,800            | 729,700           | 96%                      | 90%                      |
| Grebes and coots         | 2,000           | 10,700                          | 1.2                | 12,800            | 14,800            | 16%                      | 14%                      |
| Herons, egrets, pelicans | 19,000          | 3,100                           | 1.1                | 3,400             | 22,400            | 86%                      | 85%                      |
| **All groups**           | **1,177,700**   | **62,200**                      | **6.4**            | **396,000**       | **1,573,700**     | **95%**                  | **75%**                  |

Table 8. Segment 3 compared with the three studies used in the calculation

Assumes the 388 echoes the camera could not identify were like those it could. Large flocks are easier to identify, so birds per echo may be somewhat high. On nights with high tide between 9 p.m. and 3 a.m., radar counted 2.2 times as many echoes per hour as on other nights.

##### 5.2 When birds collide: mostly at night

Passage is not risk. On the local line, a duck or shorebird crossing at night was about four times as likely to hit the wire as one crossing by day. We multiplied each group’s Segment 3 passages by the local strike rate for day and for night, which gives the share of collisions in each, and applied that share to the deaths in Table 3.4-9.

| **Species group**        | **Strikes per 100,000 crossings, day** | **Strikes per 100,000 crossings, night** | **Share of Segment 3 collisions at night** | **Deaths per year, day** | **Deaths per year, night** |
|--------------------------|----------------------------------------|------------------------------------------|--------------------------------------------|--------------------------|----------------------------|
| Ducks                    | 9.2                                    | 35.4                                     | 74%                                        | 24                       | 68                         |
| Shorebirds               | 2.1                                    | 8.5                                      | 70%                                        | 17                       | 41                         |
| Gulls and terns          | 3.1                                    | 5.0                                      | 15%                                        | 20                       | 4                          |
| Grebes and coots         | 87.0                                   | 187.1                                    | 93%                                        | 2                        | 31                         |
| Herons, egrets, pelicans | 12.2                                   | 35.3                                     | 34%                                        | 5                        | 2                          |
| **All groups**           |                                        |                                          | **68%**                                    | **69**                   | **145**                    |

Table 9. Marker types compared

Two-thirds of deaths (68 percent) are expected at night. The local line on its own recorded 72 percent, and unmarked spans at the salt ponds in item 07 recorded 65 percent.

##### 5.3 The figure

We combined items 06 and 07, giving more weight to the more precise result. By day markers cut collisions by 62.4 percent (43 to 75); at night by 13.3 percent (−10 to 32). Applied to the 69 deaths by day and 145 at night:

69 × (1 − 0.624) + 145 × (1 − 0.133) = 26 + 126 = 152 birds per year. 1 − 152 ÷ 214 = **29 percent**

| **Species group**         | **Before mitigation** | **Reduction** | **With BIO-7** | **Range of reduction** | **Range with BIO-7** |
|---------------------------|-----------------------|---------------|----------------|------------------------|----------------------|
| Ducks                     | 92                    | 26%           | 68             | 4 to 43%               | 52 to 88             |
| Shorebirds                | 58                    | 28%           | 42             | 6 to 45%               | 32 to 55             |
| Gulls and terns           | 24                    | 55%           | 11             | 35 to 68%              | 8 to 16              |
| Grebes and coots          | 33                    | 17%           | 28             | −7 to 35%              | 22 to 35             |
| Herons, egrets, pelicans  | 7                     | 46%           | 4              | 25 to 60%              | 3 to 5               |
| California Ridgway’s rail | Not estimated         | None claimed  | Not estimated  |                        |                      |
| California least tern     | Not estimated         | None claimed  | Not estimated  |                        |                      |
| **All groups**            | **214**               | **29%**       | **152**        | **7 to 46%**           | **116 to 199**       |

Groups do not add to the total because of rounding. The range pairs the low ends (or the high ends) of both the day and the night results, so it is wider than a true 95 percent interval. Differences between groups reflect only when they fly; they are not separate tests. The row for herons, egrets and pelicans assumes they respond like the other groups. “Gulls and terns” rests on gulls alone.

**The residual of 152 is two and a half times the threshold of 60, and the best case in the range, 116, is nearly twice it.** On this evidence, Impact BIO-4 is significant with wire marking alone.

##### 5.4 How firm is the conclusion?

Figure 2 changes one choice at a time. The carried figure moves between 20 and 47 percent. No defensible choice brings deaths to 60. If every collision took place in daylight, the best estimate would still be 80.

Figure 2. Birds killed per year with BIO-7 under different choices

(picture: Bar chart of birds killed per year with BIO-7 under ten choices. All are above the threshold of 60 except the Draft EIR value of 54.)

Source: workbook, sheet Sensitivity. “Screened-out night studies” are X3 and X12 in Table 1.

##### 5.5 The starting number, 214, is a minimum

The Draft EIR corrected its carcass count for birds that searchers missed and scavengers took. It did not correct for birds that hit the wire and fell or died beyond the search strip, and it notes that open water could not be searched. In item 05, 47 percent of struck birds dropped or fell from the air in view of the camera, while only 29 percent were found. The true number of deaths at Segment 3, before and after marking, is therefore likely to be higher. We have not scaled it up: the authors warn against doing so, and conditions differ. The *percent* reduction is not affected. But the threshold was set against the size of wintering populations, so setting a minimum count against it favors the project.

##### 5.6 California Ridgway’s rail and California least tern

**Ridgway’s rail.** An estimated 9 to 14 pairs live in the Newby Slough marsh, which the line crosses between Structures 30 and 35. The rails’ absence from the project data does not show that they are safe. Radar cannot detect rails. No rails were seen crossing by day. The carcass searches were on the Pond N5 and N6 levees, not in the marsh. The one local study found four rails dead at first light in the marsh: a sora and three “California clapper rails,” the former name of this bird (general professional knowledge). The deaths were at night, when markers have not been shown to work for any bird. We can give no number for rail deaths, and no reduction.

**Least tern.** Least terns foraged over Pond N5 in August 2025 and July 2026, with a largest count of 23. They feed by day (general professional knowledge), when markers can be seen, so some benefit is plausible. That is professional judgment, not a finding. No tern was recorded at any marked line in the packet. Item 17 found three Forster’s terns killed by day on an unmarked wire. We give no percentage.

Wire marking therefore cannot be the measure that protects either species. The options that remove the hazard are to move, bury or rearrange the wires at the marsh (Structures 30 to 35) and to keep them clear of tern foraging areas. The packet does not test these. Western snowy plover, which nested in Pond N8 in 2024, is in the same position: no study recorded it.

##### 5.7 Why results from elsewhere apply, and where they do not

|                                        | **Segment 3**                                         | **Item 07, Salt Creek**                 | **Item 06, river roost** | **Item 17, Alviso–Newark** |
|----------------------------------------|-------------------------------------------------------|-----------------------------------------|--------------------------|----------------------------|
| **Line**                               | 230 kV, 2 shield wires                                | 230 kV, 2 shield wires                  | 230 kV, 2 shield wires   | 115 kV, 1 shield wire      |
| **Setting**                            | Salt ponds, tidal slough                              | Salt ponds, no marsh or tide described  | Freshwater river         | Salt ponds, tidal slough   |
| **Birds**                              | Ducks, shorebirds, gulls, grebes, coots, terns, rails | Ducks, shorebirds, gulls, grebes, coots | Cranes, geese, ducks     | Same as Segment 3          |
| **Spacing**                            | 10 m, staggered                                       | 10 m, staggered                         | 12 m                     | None                       |
| **Collisions at night, unmarked wire** | 68% (estimated)                                       | 65%                                     | 69%                      | 72%                        |
| **Used for**                           |                                                       | Effect of markers                       | Effect of markers        | Strike rates               |

The match is good for line type, spacing, salt ponds and the main bird groups. It is poor in three ways. Birds here also cross on night tides, which no marker study covered. Fog, present in 31 of the 264 timed strikes in item 17, may make markers harder to see. And every effect was measured on new markers, so the figure holds only while the markers are kept in working order.

#### 6. Which device, and how to look after it

|                                             | **Spiral (PVC)**         | **Swinging plate**                           | **Sphere**                          | **Lit markers or lamps**                                     |
|---------------------------------------------|--------------------------|----------------------------------------------|-------------------------------------|--------------------------------------------------------------|
| **Effect on birds**                         | 61 collisions on 6 spans | 57 on 6 spans; no real difference (P = 0.71) | Ten geese (item 13); no usable test | Cranes only, or no data (items 08, 19)                       |
| **Failed after 4 years in salt air**        | 6%                       | 47%                                          | No data                             | No data; item 08 lamps needed two battery changes in 7 weeks |
| **Cost each, installed by ground crew**     | \$38–60                  | \$55–110                                     | \$180–400                           | By quotation                                                 |
| **About 740 markers for Segment 3**         | \$28,000–44,000          | \$41,000–81,000                              |                                     |                                                              |
| **Not working by year 4, if none replaced** | About 44                 | About 350                                    |                                     |                                                              |

Sources: items 07, 08, 11, 13, 18. Costs are from a 2019 survey of utilities; work over water will cost more. A helicopter replacement cost about \$210 per marker in item 18.

**We recommend the spiral.** The two types protected birds equally in the only fair test. What separates them is salt air: Sundaram and Kettle (item 18) inspected 800 markers over an estuary every year for four years, and the swivels on swinging plates seized or broke. Glow-in-the-dark panels add nothing here; those in item 07 faded within two and a half hours of sunset. The packet does not show that color or closer spacing matters. We specify yellow because items 01 and 09 used it, 46-centimeter spirals because those are the ones tested for durability, and 10 meters because that is the spacing tested in item 07.

**Upkeep.** Spirals failed at 1 to 2 percent per year in item 18. A yearly check with prompt replacement should keep well over 95 percent working. Item 18 ends at year 4, so later years are unknown and inspection must run for the life of the line. September is the best month. It is after the rail nesting season (general professional knowledge: February 1 to August 31) and ahead of November to January, when 137 of the 264 timed strikes in item 17 took place.

**Monitoring.** With every span marked there is no unmarked wire to compare with, so monitoring cannot measure a percent reduction. It can measure what matters for the threshold: how many birds still die. Leaving some spans bare would allow a comparison, but we advise against it over habitat of fully protected species. Sensors are needed because carcass searches miss most birds over water and say nothing about time of day.

#### 7. Other changes needed in Section 3.4

| **Draft EIR text**                                                                                                 | **Change**                                                                                                                                                    |
|--------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Table 3.4-8 and “95 percent of bird passages … took place in daylight”                                             | Replace with Table 5 above. “About 75 percent of bird passages were in daylight. About two-thirds of collisions are expected at night.”                       |
| “Marking reduces collisions by 75 percent (Vanterpool et al. 2019)” and “industry guidance gives 60 to 80 percent” | Delete both. Cite this review: “29 percent, with a range of 7 to 46 percent.”                                                                                 |
| “Pell and Arsenault (2005) found that marking reduced collisions by 63 percent”                                    | Delete. The study did not measure collisions.                                                                                                                 |
| Table 3.4-9                                                                                                        | Add: “These are minimum estimates. They exclude birds lost on open water and birds that died outside the search strip. Rails and terns were not estimated.”   |

… (the rest is in the original file)
