# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cycle\_Count\_Program\_2027.xlsx

[Open the file](output/Cycle_Count_Program_2027.xlsx) · Excel workbook, 1.5 MB

**Sheet: Rules**

| 2027 Cycle Count Rules |   |   |   |   |   |
|---|---|---|---|---|---|
| Sinnissippi Beverage Equipment Co.  \|  Stockroom 01  \|  In effect January 4, 2027 |   |   |   |   |   |
| This program replaces the December 2027 wall-to-wall inventory. Sections 1 to 5 were agreed between Stephen Pruitt, Controller, and Sophia Bowman of Lindqvist Barr &amp; Co. Section 6 is how the stockroom runs the counts. |   |   |   |   |   |
| 1. What gets counted |   |   |   |   |   |
| Group |   | Parts | What is in it |   |   |
| Counted |   | 1127 | Everything owned in stockroom 01: purchased parts, made parts and raw material. Includes obsolete parts with stock on hand and active parts showing zero. |   |   |
| Left out: vendor-owned fasteners |   | 66 | The supplier owns these until they are pulled. |   |   |
| Left out: expensed shop supplies |   | 24 | Not carried in inventory. |   |   |
| Left out: obsolete, none on hand |   | 13 | No stock to count. |   |   |
| Finished units are not in this stockroom. Shipping checks them by serial number each month. |   |   |   |   |   |
| 2. Classes and how often |   |   |   |   |   |
| Class | Annual usage value, ranked high to low | Parts | Counts in 2027 | When | Accuracy goal |
| A | Running total up to and including 80% | 260 | 4 | Once each calendar quarter | 0.98 |
| B | Next parts, up to and including 95% | 290 | 2 | Once Jan to June, once July to Dec | 0.95 |
| C | The rest | 577 | 1 | Any time through November | 0.9 |
| Annual usage value is the last 12 months of usage (December 2025 to November 2026) times current standard cost. These changes are then made: |   |   |   |   |   |
| Standard cost of \$400 or more per unit |   | A |   |   |   |
| Refrigerants (shop gases go wherever they rank) |   | A |   |   |   |
| Set up on or after July 1, 2026 |   | At least B. Reviewed in July 2027. |   |   |   |
| Obsolete |   | C |   |   |   |
| Every part is counted at least once by November 30. Two counts of the same part are at least 45 days apart. A part kept in more than one location is counted in all of them the same morning, and that is one count. Classes are re-ranked each December. |   |   |   |   |   |
| 3. What counts as a hit |   |   |   |   |   |
| Part |   | Allowed difference from book |   | The percent is of book quantity for the whole part, all locations together.<br>If book is zero, the count has to be zero.<br>The first count is the one that scores. |   |
| Anything in the locked cage |   | 0 |   |   |   |
| Anything carried in LB, FT or CF, whatever the class |   | 0.03 |   |   |   |
| Other A parts |   | 0.01 |   |   |   |
| Other B parts |   | 0.02 |   |   |   |
| Other C parts |   | 0.05 |   |   |   |
| 4. Misses |   |   |   |   |   |
| A miss gets a blind recount the same morning by a different person. If the recount is also outside the limit, book is adjusted to the recount and a reason is written down. Adjustments are approved by value at standard cost: |   |   |   |   |   |
| Adjustment |   | Approved by |   |   |   |
| Up to \$250 |   | Raymond Ortiz |   |   |   |
| Over \$250, up to \$1,500 |   | Monique Nunez, Materials Manager |   |   |   |
| Over \$1,500 |   | Stephen Pruitt, Controller |   |   |   |
| 5. Accuracy |   |   |   |   |   |
| Accuracy is parts that hit divided by parts counted, by class, by month. The goals are in section 2. If a class is under its goal two months in a row, Monique Nunez and Raymond Ortiz find out why and report to Stephen Pruitt. |   |   |   |   |   |
| 6. Running the counts |   |   |   |   |   |
| Counts are made from 6:00 to 7:00 on working mornings, before kitting starts pulling. There are no counts on month-end close days or when the stockroom is closed. Count sheets do not show book quantity. |   |   |   |   |   |

**Sheet: How To**

| How to Run It |   |   |
|---|---|---|
| Each morning |   |   |
| 1. Print | Count Sheet tab: type the date and print. It is one page, in walk order, with no book quantity. |   |
| 2. Count | 6:00 to 7:00. Count every location on the list. "1 of 2" means the part has a second location on the same sheet. |   |
| 3. Key | Count Log tab: click the link at the top to jump to the day. Key book for the whole part, one count per location, and who counted. HIT or MISS shows at once. If stock turned up in a location not listed, put it in the next count cell. |   |
| 4. Recount | Print the Recount Sheet tab. It lists the misses you just keyed. A different person counts. Key it in the recount cells. |   |
| 5. Close out | Next step in the log says what is still needed: a reason, or whose approval. It says Done when there is nothing left. |   |
| When things change |   |   |
| A count is missed | Put the new date in Moved to in the log. The Schedule, Count Sheet and Calendar follow. Next step warns if the date is closed, over 60 minutes, under 45 days from another count, outside the window for its class, or a Monday for pallet rack. |   |
| A part changes location | Overtype the location on its remaining lines in the Schedule tab. |   |
| A part is set up, or an obsolete part gets stock again | Use the yellow rows at the bottom of the Count Log and the Schedule (100 spare in each). Fill in the log row first, then one Schedule line per location with the same count line number. |   |
| July | The 22 NT-20 parts set up since July 1, 2026 are up for review. Their second counts are August 30 to September 23. If one moves to A, it needs one more count in the fourth quarter, at least 45 days later. |   |
| A class changes | Class and allowed difference are fixed on each log row, so past months do not shift. Unprotect the log (no password) to change the remaining rows. |   |
| How the rules were read |   |   |
| Allowed difference | Percent times book, not rounded up. Where that comes to less than one unit, any difference of a whole unit is a miss. At December 4 quantities that is 606 parts, 113 of them A. Cage parts are in that number. |   |
| Month | A count belongs to the month it was made, not the month it was planned. |   |
| Sheets | Parts carried in SH (sheets) use their class percent. The 3% is only for LB, FT and CF. |   |
| Adjustment value | Net change for the whole part times standard cost. Costs are as of December 4, 2026. Overtype the cost in the log if the standard changes. |   |
| Open days | The last two count days of March, June and September and the last three of December have no planned counts, to leave room for make-ups. |   |
| Schedule checks |   |   |
| Counts scheduled against counts required | Every part is scheduled for its number of counts. 2,197 scheduled, 2,197 required. | OK |
| Busiest day | No day over 60 minutes. The busiest is 54.0 minutes. | OK |
| Closed days | No counts on holidays, shutdown, the safety day, weekends or month-end close. | OK |
| Pallet rack on Mondays | No PR location on a Monday, overflow included. | OK |
| First counts by November 30 | Every part has its first count by November 30. | OK |
| Days between counts | At least 45 days between counts of a part. The shortest gap is 80 days. | OK |

**Sheet: Count Sheet**

| Daily Count Sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Stockroom 01. Walk the list in order. Count what is there and write it in. |   |   |   |   |   |   |   |   |
| Date | 2027-01-04 |   | Monday | 13 locations, 45.5 minutes planned |   |   |   | Type the date in the yellow cell, then print. |
| Counter |   |   |   | Start \_\_\_\_\_\_\_\_\_\_\_\_      Finish \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |
| Walk order | Location | Loc no. | Part no. | Description | U/M | Count |   |   |
| 1 | BN-01-04-A1 | 1 of 1 | 21-0140 | BULKHEAD, ACETAL, 5/16in FLARE | EA |   | 1 |   |
| 2 | BN-01-09-B2 | 1 of 1 | 21-0151 | BULKHEAD, BRASS LF, 3/8in FLARE | EA |   | 2 |   |
| 3 | BN-01-09-D1 | 1 of 1 | 21-0159 | BULKHEAD, SS304, 1/4in PTC | EA |   | 3 |   |
| 4 | BN-01-10-E4 | 1 of 1 | 21-0134 | BULKHEAD, ACETAL, 3/8in BARB | EA |   | 4 |   |
| 5 | BN-01-13-C3 | 1 of 1 | 21-0160 | BULKHEAD, SS304, 3/4in BARB | EA |   | 5 |   |
| 6 | BN-01-17-C2 | 1 of 1 | 21-0157 | BULKHEAD, BRASS LF, 5/16in PTC | EA |   | 6 |   |
| 7 | BN-01-17-D1 | 1 of 1 | 21-0178 | BULKHEAD, SS304, 5/16in FLARE | EA |   | 7 |   |
| 8 | BN-01-18-A1 | 1 of 1 | 21-0166 | BULKHEAD, SS304, 3/8in BARB | EA |   | 8 |   |
| 9 | BN-01-18-A4 | 1 of 1 | 21-0139 | BULKHEAD, ACETAL, 5/16in BARB | EA |   | 9 |   |
| 10 | BN-01-18-B2 | 1 of 1 | 21-0130 | BULKHEAD, ACETAL, 3/4in FLARE | EA |   | 10 |   |
| 11 | BN-01-19-D2 | 1 of 1 | 21-0213 | CONN FEMALE, BRASS LF, 3/4in BARB | EA |   | 11 |   |
| 12 | BN-01-20-A1 | 1 of 1 | 21-0125 | BULKHEAD, ACETAL, 3/4in BARB | EA |   | 12 |   |
| 13 | BN-01-21-D4 | 1 of 1 | 21-0203 | CONN FEMALE, BRASS LF, 1/4in BARB | EA |   | 13 |   |
| Stock of these parts found in a location not listed |   |   |   |   |   |   |   |   |

**Sheet: Recount Sheet**

| Recount Sheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blind recount, same morning, by a different person. Do not tell them book or the first count. |   |   |   |   |   |   |   |
| Date | 2027-01-04 |   |   | No misses keyed for this date. |   |   |   |
| Recounter |   |   |   | Start \_\_\_\_\_\_\_\_\_\_\_\_      Finish \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |
| Walk order | Location | Loc no. | Part no. | Description | U/M | Recount | First count by |

**Sheet: Count Log**

| Count Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key the yellow cells. One row is one count of one part. Book is the whole part, all locations together, read before kitting starts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Click to go to 1/4/2027 (date on the Count Sheet) |   |   |   |   |   |   |   | Keyed | 0 | Planned | 2197 |   | Misses | 0 |   |
| The count |   |   |   |   |   |   |   |   |   |   | Book and first count |   |   |   |   |
| Count line | Planned date | Moved to | Count date | Part no. | Description | U/M | Class | Allowed | Locs | Location(s) | Book qty | Count loc 1 | Count loc 2 | Count loc 3 | Count total |
| 1 | 2027-01-04 |   | 2027-01-04 | 21-0140 | BULKHEAD, ACETAL, 5/16in FLARE | EA | A | 0.01 | 1 | BN-01-04-A1 |   |   |   |   |   |
| 2 | 2027-01-04 |   | 2027-01-04 | 21-0151 | BULKHEAD, BRASS LF, 3/8in FLARE | EA | A | 0.01 | 1 | BN-01-09-B2 |   |   |   |   |   |
| 3 | 2027-01-04 |   | 2027-01-04 | 21-0159 | BULKHEAD, SS304, 1/4in PTC | EA | A | 0.01 | 1 | BN-01-09-D1 |   |   |   |   |   |
| 4 | 2027-01-04 |   | 2027-01-04 | 21-0134 | BULKHEAD, ACETAL, 3/8in BARB | EA | C | 0.05 | 1 | BN-01-10-E4 |   |   |   |   |   |
| 5 | 2027-01-04 |   | 2027-01-04 | 21-0160 | BULKHEAD, SS304, 3/4in BARB | EA | A | 0.01 | 1 | BN-01-13-C3 |   |   |   |   |   |
| 6 | 2027-01-04 |   | 2027-01-04 | 21-0157 | BULKHEAD, BRASS LF, 5/16in PTC | EA | A | 0.01 | 1 | BN-01-17-C2 |   |   |   |   |   |
| 7 | 2027-01-04 |   | 2027-01-04 | 21-0178 | BULKHEAD, SS304, 5/16in FLARE | EA | C | 0.05 | 1 | BN-01-17-D1 |   |   |   |   |   |
| 8 | 2027-01-04 |   | 2027-01-04 | 21-0166 | BULKHEAD, SS304, 3/8in BARB | EA | C | 0.05 | 1 | BN-01-18-A1 |   |   |   |   |   |
| 9 | 2027-01-04 |   | 2027-01-04 | 21-0139 | BULKHEAD, ACETAL, 5/16in BARB | EA | A | 0.01 | 1 | BN-01-18-A4 |   |   |   |   |   |
| 10 | 2027-01-04 |   | 2027-01-04 | 21-0130 | BULKHEAD, ACETAL, 3/4in FLARE | EA | C | 0.05 | 1 | BN-01-18-B2 |   |   |   |   |   |
| 11 | 2027-01-04 |   | 2027-01-04 | 21-0213 | CONN FEMALE, BRASS LF, 3/4in BARB | EA | C | 0.05 | 1 | BN-01-19-D2 |   |   |   |   |   |
| 12 | 2027-01-04 |   | 2027-01-04 | 21-0125 | BULKHEAD, ACETAL, 3/4in BARB | EA | C | 0.05 | 1 | BN-01-20-A1 |   |   |   |   |   |
| 13 | 2027-01-04 |   | 2027-01-04 | 21-0203 | CONN FEMALE, BRASS LF, 1/4in BARB | EA | A | 0.01 | 1 | BN-01-21-D4 |   |   |   |   |   |
| 14 | 2027-01-05 |   | 2027-01-05 | 21-0357 | CONN MALE, SS304, 5/16in FLARE | EA | A | 0.01 | 2 | BN-01-16-C3, BN-02-17-C3 |   |   |   |   |   |
| 15 | 2027-01-05 |   | 2027-01-05 | 21-0195 | CONN FEMALE, ACETAL, 3/8in FLARE | EA | C | 0.05 | 1 | BN-01-22-A3 |   |   |   |   |   |
| 16 | 2027-01-05 |   | 2027-01-05 | 21-0132 | BULKHEAD, ACETAL, 3/4in PTC | EA | A | 0.01 | 1 | BN-01-23-F1 |   |   |   |   |   |
| 17 | 2027-01-05 |   | 2027-01-05 | 21-0241 | CONN FEMALE, SS304, 1/4in FLARE | EA | A | 0.01 | 1 | BN-01-24-A4 |   |   |   |   |   |
| 18 | 2027-01-05 |   | 2027-01-05 | 21-0142 | BULKHEAD, ACETAL, 5/16in PTC | EA | C | 0.05 | 1 | BN-01-24-C1 |   |   |   |   |   |
| 19 | 2027-01-05 |   | 2027-01-05 | 21-0227 | CONN FEMALE, BRASS LF, 3/4in PTC | EA | A | 0.01 | 1 | BN-02-01-D3 |   |   |   |   |   |
| 20 | 2027-01-05 |   | 2027-01-05 | 21-0204 | CONN FEMALE, BRASS LF, 1/4in FLARE | EA | A | 0.01 | 1 | BN-02-06-E2 |   |   |   |   |   |
| 21 | 2027-01-05 |   | 2027-01-05 | 21-0250 | CONN FEMALE, SS304, 3/4in FLARE | EA | A | 0.01 | 1 | BN-02-09-F4 |   |   |   |   |   |
| 22 | 2027-01-05 |   | 2027-01-05 | 21-0274 | CONN MALE, ACETAL, 3/4in FLARE | EA | A | 0.01 | 1 | BN-02-10-A4 |   |   |   |   |   |
| 23 | 2027-01-05 |   | 2027-01-05 | 21-0240 | CONN FEMALE, SS304, 1/2in FLARE | EA | A | 0.01 | 1 | BN-02-12-D4 |   |   |   |   |   |
| 24 | 2027-01-05 |   | 2027-01-05 | 21-0200 | CONN FEMALE, BRASS LF, 1/2in PTC | EA | A | 0.01 | 1 | BN-02-16-F2 |   |   |   |   |   |
| 25 | 2027-01-05 |   | 2027-01-05 | 21-0342 | CONN MALE, SS304, 3/8in BARB | EA | A | 0.01 | 1 | BN-02-20-D1 |   |   |   |   |   |
| 26 | 2027-01-06 |   | 2027-01-06 | 55-0141 | COMPRESSOR, R-290, 1-1/4HP, 115V | EA | A | 0.01 | 1 | PR-01-02-A |   |   |   |   |   |
| 27 | 2027-01-06 |   | 2027-01-06 | 55-0134 | COMPRESSOR, R-290, 1-1/2HP, 115V | EA | A | 0.01 | 1 | PR-01-02-D |   |   |   |   |   |
| 28 | 2027-01-06 |   | 2027-01-06 | 55-0154 | COMPRESSOR, R-290, 1/3HP, 208-230V | EA | A | 0.01 | 1 | PR-01-04-B |   |   |   |   |   |
| 29 | 2027-01-06 |   | 2027-01-06 | 55-0193 | COMPRESSOR, R-513A, 1-1/4HP, 208-230V | EA | A | 0.01 | 1 | PR-01-04-C |   |   |   |   |   |
| 30 | 2027-01-06 |   | 2027-01-06 | 55-0171 | COMPRESSOR, R-290, 1/5HP, 208-230V | EA | A | 0.01 | 1 | PR-01-05-B |   |   |   |   |   |
| 31 | 2027-01-06 |   | 2027-01-06 | 55-0181 | COMPRESSOR, R-290, 3/4HP, 208-230V | EA | A | 0.01 | 1 | PR-01-05-C |   |   |   |   |   |
| 32 | 2027-01-06 |   | 2027-01-06 | 55-0144 | COMPRESSOR, R-290, 1-1/4HP, 208-230V | EA | A | 0.01 | 1 | PR-01-06-D |   |   |   |   |   |
| 33 | 2027-01-07 |   | 2027-01-07 | 21-0361 | ELBOW 90, ACETAL, 1/2in FLARE | EA | A | 0.01 | 1 | BN-02-22-B2 |   |   |   |   |   |
| 34 | 2027-01-07 |   | 2027-01-07 | 21-0271 | CONN MALE, ACETAL, 1/4in PTC | EA | A | 0.01 | 1 | BN-02-23-E2 |   |   |   |   |   |
| 35 | 2027-01-07 |   | 2027-01-07 | 21-0320 | CONN MALE, BRASS LF, 3/8in PTC | EA | A | 0.01 | 1 | BN-02-23-F4 |   |   |   |   |   |
| 36 | 2027-01-07 |   | 2027-01-07 | 21-0337 | CONN MALE, SS304, 3/4in PTC | EA | A | 0.01 | 1 | BN-03-03-C4 |   |   |   |   |   |
| 37 | 2027-01-07 |   | 2027-01-07 | 21-0282 | CONN MALE, ACETAL, 5/16in PTC | EA | C | 0.05 | 1 | BN-03-04-D3 |   |   |   |   |   |
| 38 | 2027-01-07 |   | 2027-01-07 | 21-0269 | CONN MALE, ACETAL, 1/4in FLARE | EA | C | 0.05 | 2 | BN-03-04-E3, BN-04-11-A3 |   |   |   |   |   |
| 39 | 2027-01-07 |   | 2027-01-07 | 21-0378 | ELBOW 90, BRASS LF, 1/2in BARB | EA | C | 0.05 | 1 | BN-03-04-F4 |   |   |   |   |   |
| 40 | 2027-01-07 |   | 2027-01-07 | 21-0285 | CONN MALE, BRASS LF, 1/2in BARB | EA | C | 0.05 | 1 | BN-03-05-F2 |   |   |   |   |   |
| 41 | 2027-01-07 |   | 2027-01-07 | 21-0420 | TEE, ACETAL, 1/2in FLARE | EA | C | 0.05 | 1 | BN-03-06-B4 |   |   |   |   |   |
| 42 | 2027-01-07 |   | 2027-01-07 | 21-0380 | ELBOW 90, BRASS LF, 1/2in PTC | EA | C | 0.05 | 1 | BN-03-06-C3 |   |   |   |   |   |
| 43 | 2027-01-07 |   | 2027-01-07 | 21-0370 | ELBOW 90, ACETAL, 3/4in PTC | EA | A | 0.01 | 1 | BN-03-07-C2 |   |   |   |   |   |
| 44 | 2027-01-07 |   | 2027-01-07 | 21-0389 | ELBOW 90, BRASS LF, 3/4in FLARE | EA | A | 0.01 | 1 | BN-03-08-A1 |   |   |   |   |   |
| 45 | 2027-01-08 |   | 2027-01-08 | 56-0123 | COIL, COLD PLATE, 10 CKT ALUM | EA | A | 0.01 | 1 | PR-01-07-D |   |   |   |   |   |
| 46 | 2027-01-08 |   | 2027-01-08 | 55-0204 | COMPRESSOR, R-513A, 1/3HP, 115V | EA | A | 0.01 | 1 | PR-01-08-D |   |   |   |   |   |
| 47 | 2027-01-08 |   | 2027-01-08 | 55-0217 | COMPRESSOR, R-513A, 1/5HP, 208-230V | EA | A | 0.01 | 1 | PR-01-09-A |   |   |   |   |   |
| 48 | 2027-01-08 |   | 2027-01-08 | 55-0194 | COMPRESSOR, R-513A, 1/2HP, 115V | EA | A | 0.01 | 1 | PR-01-09-D |   |   |   |   |   |
| 49 | 2027-01-08 |   | 2027-01-08 | 56-0147 | COIL, CONDENSER, 14X14 3R | EA | A | 0.01 | 1 | PR-01-10-A |   |   |   |   |   |
| 50 | 2027-01-08 |   | 2027-01-08 | 55-0186 | COMPRESSOR, R-513A, 1-1/2HP, 208-230V | EA | A | 0.01 | 1 | PR-01-11-A |   |   |   |   |   |
| 51 | 2027-01-08 |   | 2027-01-08 | 55-0136 | COMPRESSOR, R-290, 1-1/2HP, 208-230V | EA | A | 0.01 | 1 | PR-01-13-C |   |   |   |   |   |
| 52 | 2027-01-11 |   | 2027-01-11 | 21-0299 | CONN MALE, BRASS LF, 1/4in PTC | EA | A | 0.01 | 1 | BN-03-08-A2 |   |   |   |   |   |
| 53 | 2027-01-11 |   | 2027-01-11 | 21-0398 | ELBOW 90, BRASS LF, 3/8in PTC | EA | C | 0.05 | 1 | BN-03-09-F3 |   |   |   |   |   |
| 54 | 2027-01-11 |   | 2027-01-11 | 21-0427 | TEE, ACETAL, 3/4in BARB | EA | A | 0.01 | 1 | BN-03-10-B2 |   |   |   |   |   |
| 55 | 2027-01-11 |   | 2027-01-11 | 21-0440 | TEE, BRASS LF, 1/2in FLARE | EA | A | 0.01 | 1 | BN-03-13-C2 |   |   |   |   |   |

… (2,242 more rows and more columns in the original file)

**Sheet: Accuracy**

| Count Accuracy 2027 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Parts that hit divided by parts counted, by class and month. The first count scores. Fills in from the Count Log. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | A | 0.98 |   |   | B | 0.95 |   |   | C | 0.9 |
| Month | Class A |   |   |   | Class B |   |   |   | Class C |   |   |   |
|   | Counted | Hit | Accuracy | Against goal | Counted | Hit | Accuracy | Against goal | Counted | Hit | Accuracy | Against goal |
| January | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| February | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| March | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| April | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| May | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| June | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| July | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| August | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| September | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| October | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| November | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| December | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| Year to date | 0 | 0 |   |   | 0 | 0 |   |   | 0 | 0 |   |   |
| Under 2 in a row: Monique Nunez and Raymond Ortiz find out why and tell Stephen Pruitt. |   |   |   |   |   |   |   |   |   |   |   |   |
| Was the plan followed? |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Planned A | Planned B | Planned C | Planned, all | Done | Not done |   | Parts in the program |   |   | 1127 |   |
| January | 102 | 31 | 69 | 202 | 0 | 202 |   | Counted at least once by Nov 30 |   |   | 0 |   |
| February | 89 | 64 | 79 | 232 | 0 | 232 |   | Misses |   |   | 0 |   |
| March | 69 | 50 | 17 | 136 | 0 | 136 |   | Misses not closed out |   |   | 0 |   |
| April | 96 | 65 | 62 | 223 | 0 | 223 |   | Adjustments made |   |   | 0 |   |
| May | 90 | 59 | 85 | 234 | 0 | 234 |   | Adjustments, gross value |   |   | 0 |   |
| June | 74 | 21 | 31 | 126 | 0 | 126 |   |   |   |   |   |   |
| July | 90 | 24 | 50 | 164 | 0 | 164 |   |   |   |   |   |   |
| August | 98 | 75 | 77 | 250 | 0 | 250 |   |   |   |   |   |   |
| September | 72 | 46 | 13 | 131 | 0 | 131 |   |   |   |   |   |   |
| October | 92 | 61 | 45 | 198 | 0 | 198 |   |   |   |   |   |   |
| November | 111 | 64 | 49 | 224 | 0 | 224 |   |   |   |   |   |   |
| December | 57 | 20 | 0 | 77 | 0 | 77 |   |   |   |   |   |   |
| Year | 1040 | 580 | 577 | 2197 | 0 | 2197 |   |   |   |   |   |   |
| Months here go by planned date, so a count moved to a later month still clears the month it was planned in. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| 2027 Count Schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per location, in walk order for each day. The Count Sheet tab prints one day. To move a count, use the Count Log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count date | Day | Walk order | Location | Loc no. | Part no. | Description | U/M | Count | Minutes | Planned date | Count line | Order | Key | Sheet key | Recount key |
| 2027-01-04 | Mon | 1 | BN-01-04-A1 | 1 of 1 | 21-0140 | BULKHEAD, ACETAL, 5/16in FLARE | EA |   | 3.5 | 2027-01-04 | 1 | 5 | 11 | 5 |   |
| 2027-01-04 | Mon | 2 | BN-01-09-B2 | 1 of 1 | 21-0151 | BULKHEAD, BRASS LF, 3/8in FLARE | EA |   | 3.5 | 2027-01-04 | 2 | 12 | 21 | 12 |   |
| 2027-01-04 | Mon | 3 | BN-01-09-D1 | 1 of 1 | 21-0159 | BULKHEAD, SS304, 1/4in PTC | EA |   | 3.5 | 2027-01-04 | 3 | 13 | 31 | 13 |   |
| 2027-01-04 | Mon | 4 | BN-01-10-E4 | 1 of 1 | 21-0134 | BULKHEAD, ACETAL, 3/8in BARB | EA |   | 3.5 | 2027-01-04 | 4 | 14 | 41 | 14 |   |
| 2027-01-04 | Mon | 5 | BN-01-13-C3 | 1 of 1 | 21-0160 | BULKHEAD, SS304, 3/4in BARB | EA |   | 3.5 | 2027-01-04 | 5 | 15 | 51 | 15 |   |
| 2027-01-04 | Mon | 6 | BN-01-17-C2 | 1 of 1 | 21-0157 | BULKHEAD, BRASS LF, 5/16in PTC | EA |   | 3.5 | 2027-01-04 | 6 | 19 | 61 | 19 |   |
| 2027-01-04 | Mon | 7 | BN-01-17-D1 | 1 of 1 | 21-0178 | BULKHEAD, SS304, 5/16in FLARE | EA |   | 3.5 | 2027-01-04 | 7 | 20 | 71 | 20 |   |
| 2027-01-04 | Mon | 8 | BN-01-18-A1 | 1 of 1 | 21-0166 | BULKHEAD, SS304, 3/8in BARB | EA |   | 3.5 | 2027-01-04 | 8 | 21 | 81 | 21 |   |
| 2027-01-04 | Mon | 9 | BN-01-18-A4 | 1 of 1 | 21-0139 | BULKHEAD, ACETAL, 5/16in BARB | EA |   | 3.5 | 2027-01-04 | 9 | 22 | 91 | 22 |   |
| 2027-01-04 | Mon | 10 | BN-01-18-B2 | 1 of 1 | 21-0130 | BULKHEAD, ACETAL, 3/4in FLARE | EA |   | 3.5 | 2027-01-04 | 10 | 23 | 101 | 23 |   |
| 2027-01-04 | Mon | 11 | BN-01-19-D2 | 1 of 1 | 21-0213 | CONN FEMALE, BRASS LF, 3/4in BARB | EA |   | 3.5 | 2027-01-04 | 11 | 24 | 111 | 24 |   |
| 2027-01-04 | Mon | 12 | BN-01-20-A1 | 1 of 1 | 21-0125 | BULKHEAD, ACETAL, 3/4in BARB | EA |   | 3.5 | 2027-01-04 | 12 | 25 | 121 | 25 |   |
| 2027-01-04 | Mon | 13 | BN-01-21-D4 | 1 of 1 | 21-0203 | CONN FEMALE, BRASS LF, 1/4in BARB | EA |   | 3.5 | 2027-01-04 | 13 | 29 | 131 | 29 |   |
| 2027-01-05 | Tue | 1 | BN-01-16-C3 | 1 of 2 | 21-0357 | CONN MALE, SS304, 5/16in FLARE | EA |   | 3.5 | 2027-01-05 | 14 | 18 | 141 |   |   |
| 2027-01-05 | Tue | 2 | BN-01-22-A3 | 1 of 1 | 21-0195 | CONN FEMALE, ACETAL, 3/8in FLARE | EA |   | 3.5 | 2027-01-05 | 15 | 30 | 151 |   |   |
| 2027-01-05 | Tue | 3 | BN-01-23-F1 | 1 of 1 | 21-0132 | BULKHEAD, ACETAL, 3/4in PTC | EA |   | 3.5 | 2027-01-05 | 16 | 31 | 161 |   |   |
| 2027-01-05 | Tue | 4 | BN-01-24-A4 | 1 of 1 | 21-0241 | CONN FEMALE, SS304, 1/4in FLARE | EA |   | 3.5 | 2027-01-05 | 17 | 32 | 171 |   |   |
| 2027-01-05 | Tue | 5 | BN-01-24-C1 | 1 of 1 | 21-0142 | BULKHEAD, ACETAL, 5/16in PTC | EA |   | 3.5 | 2027-01-05 | 18 | 33 | 181 |   |   |
| 2027-01-05 | Tue | 6 | BN-02-01-D3 | 1 of 1 | 21-0227 | CONN FEMALE, BRASS LF, 3/4in PTC | EA |   | 3.5 | 2027-01-05 | 19 | 37 | 191 |   |   |
| 2027-01-05 | Tue | 7 | BN-02-06-E2 | 1 of 1 | 21-0204 | CONN FEMALE, BRASS LF, 1/4in FLARE | EA |   | 3.5 | 2027-01-05 | 20 | 45 | 201 |   |   |
| 2027-01-05 | Tue | 8 | BN-02-09-F4 | 1 of 1 | 21-0250 | CONN FEMALE, SS304, 3/4in FLARE | EA |   | 3.5 | 2027-01-05 | 21 | 52 | 211 |   |   |
| 2027-01-05 | Tue | 9 | BN-02-10-A4 | 1 of 1 | 21-0274 | CONN MALE, ACETAL, 3/4in FLARE | EA |   | 3.5 | 2027-01-05 | 22 | 53 | 221 |   |   |
| 2027-01-05 | Tue | 10 | BN-02-12-D4 | 1 of 1 | 21-0240 | CONN FEMALE, SS304, 1/2in FLARE | EA |   | 3.5 | 2027-01-05 | 23 | 56 | 231 |   |   |
| 2027-01-05 | Tue | 11 | BN-02-16-F2 | 1 of 1 | 21-0200 | CONN FEMALE, BRASS LF, 1/2in PTC | EA |   | 3.5 | 2027-01-05 | 24 | 60 | 241 |   |   |
| 2027-01-05 | Tue | 12 | BN-02-17-C3 | 2 of 2 | 21-0357 | CONN MALE, SS304, 5/16in FLARE | EA |   | 3.5 | 2027-01-05 | 14 | 61 | 142 |   |   |
| 2027-01-05 | Tue | 13 | BN-02-20-D1 | 1 of 1 | 21-0342 | CONN MALE, SS304, 3/8in BARB | EA |   | 3.5 | 2027-01-05 | 25 | 64 | 251 |   |   |
| 2027-01-06 | Wed | 1 | PR-01-02-A | 1 of 1 | 55-0141 | COMPRESSOR, R-290, 1-1/4HP, 115V | EA |   | 6.5 | 2027-01-06 | 26 | 960 | 261 |   |   |
| 2027-01-06 | Wed | 2 | PR-01-02-D | 1 of 1 | 55-0134 | COMPRESSOR, R-290, 1-1/2HP, 115V | EA |   | 6.5 | 2027-01-06 | 27 | 961 | 271 |   |   |
| 2027-01-06 | Wed | 3 | PR-01-04-B | 1 of 1 | 55-0154 | COMPRESSOR, R-290, 1/3HP, 208-230V | EA |   | 6.5 | 2027-01-06 | 28 | 962 | 281 |   |   |
| 2027-01-06 | Wed | 4 | PR-01-04-C | 1 of 1 | 55-0193 | COMPRESSOR, R-513A, 1-1/4HP, 208-230V | EA |   | 6.5 | 2027-01-06 | 29 | 963 | 291 |   |   |
| 2027-01-06 | Wed | 5 | PR-01-05-B | 1 of 1 | 55-0171 | COMPRESSOR, R-290, 1/5HP, 208-230V | EA |   | 6.5 | 2027-01-06 | 30 | 965 | 301 |   |   |
| 2027-01-06 | Wed | 6 | PR-01-05-C | 1 of 1 | 55-0181 | COMPRESSOR, R-290, 3/4HP, 208-230V | EA |   | 6.5 | 2027-01-06 | 31 | 966 | 311 |   |   |
| 2027-01-06 | Wed | 7 | PR-01-06-D | 1 of 1 | 55-0144 | COMPRESSOR, R-290, 1-1/4HP, 208-230V | EA |   | 6.5 | 2027-01-06 | 32 | 967 | 321 |   |   |
| 2027-01-07 | Thu | 1 | BN-02-22-B2 | 1 of 1 | 21-0361 | ELBOW 90, ACETAL, 1/2in FLARE | EA |   | 3.5 | 2027-01-07 | 33 | 67 | 331 |   |   |
| 2027-01-07 | Thu | 2 | BN-02-23-E2 | 1 of 1 | 21-0271 | CONN MALE, ACETAL, 1/4in PTC | EA |   | 3.5 | 2027-01-07 | 34 | 71 | 341 |   |   |
| 2027-01-07 | Thu | 3 | BN-02-23-F4 | 1 of 1 | 21-0320 | CONN MALE, BRASS LF, 3/8in PTC | EA |   | 3.5 | 2027-01-07 | 35 | 72 | 351 |   |   |
| 2027-01-07 | Thu | 4 | BN-03-03-C4 | 1 of 1 | 21-0337 | CONN MALE, SS304, 3/4in PTC | EA |   | 3.5 | 2027-01-07 | 36 | 81 | 361 |   |   |
| 2027-01-07 | Thu | 5 | BN-03-04-D3 | 1 of 1 | 21-0282 | CONN MALE, ACETAL, 5/16in PTC | EA |   | 3.5 | 2027-01-07 | 37 | 86 | 371 |   |   |
| 2027-01-07 | Thu | 6 | BN-03-04-E3 | 1 of 2 | 21-0269 | CONN MALE, ACETAL, 1/4in FLARE | EA |   | 3.5 | 2027-01-07 | 38 | 87 | 381 |   |   |
| 2027-01-07 | Thu | 7 | BN-03-04-F4 | 1 of 1 | 21-0378 | ELBOW 90, BRASS LF, 1/2in BARB | EA |   | 3.5 | 2027-01-07 | 39 | 88 | 391 |   |   |
| 2027-01-07 | Thu | 8 | BN-03-05-F2 | 1 of 1 | 21-0285 | CONN MALE, BRASS LF, 1/2in BARB | EA |   | 3.5 | 2027-01-07 | 40 | 89 | 401 |   |   |
| 2027-01-07 | Thu | 9 | BN-03-06-B4 | 1 of 1 | 21-0420 | TEE, ACETAL, 1/2in FLARE | EA |   | 3.5 | 2027-01-07 | 41 | 90 | 411 |   |   |
| 2027-01-07 | Thu | 10 | BN-03-06-C3 | 1 of 1 | 21-0380 | ELBOW 90, BRASS LF, 1/2in PTC | EA |   | 3.5 | 2027-01-07 | 42 | 91 | 421 |   |   |
| 2027-01-07 | Thu | 11 | BN-03-07-C2 | 1 of 1 | 21-0370 | ELBOW 90, ACETAL, 3/4in PTC | EA |   | 3.5 | 2027-01-07 | 43 | 94 | 431 |   |   |
| 2027-01-07 | Thu | 12 | BN-03-08-A1 | 1 of 1 | 21-0389 | ELBOW 90, BRASS LF, 3/4in FLARE | EA |   | 3.5 | 2027-01-07 | 44 | 95 | 441 |   |   |
| 2027-01-07 | Thu | 13 | BN-04-11-A3 | 2 of 2 | 21-0269 | CONN MALE, ACETAL, 1/4in FLARE | EA |   | 3.5 | 2027-01-07 | 38 | 143 | 382 |   |   |
| 2027-01-08 | Fri | 1 | PR-01-07-D | 1 of 1 | 56-0123 | COIL, COLD PLATE, 10 CKT ALUM | EA |   | 6.5 | 2027-01-08 | 45 | 969 | 451 |   |   |
| 2027-01-08 | Fri | 2 | PR-01-08-D | 1 of 1 | 55-0204 | COMPRESSOR, R-513A, 1/3HP, 115V | EA |   | 6.5 | 2027-01-08 | 46 | 971 | 461 |   |   |
| 2027-01-08 | Fri | 3 | PR-01-09-A | 1 of 1 | 55-0217 | COMPRESSOR, R-513A, 1/5HP, 208-230V | EA |   | 6.5 | 2027-01-08 | 47 | 972 | 471 |   |   |
| 2027-01-08 | Fri | 4 | PR-01-09-D | 1 of 1 | 55-0194 | COMPRESSOR, R-513A, 1/2HP, 115V | EA |   | 6.5 | 2027-01-08 | 48 | 973 | 481 |   |   |
| 2027-01-08 | Fri | 5 | PR-01-10-A | 1 of 1 | 56-0147 | COIL, CONDENSER, 14X14 3R | EA |   | 6.5 | 2027-01-08 | 49 | 974 | 491 |   |   |
| 2027-01-08 | Fri | 6 | PR-01-11-A | 1 of 1 | 55-0186 | COMPRESSOR, R-513A, 1-1/2HP, 208-230V | EA |   | 6.5 | 2027-01-08 | 50 | 976 | 501 |   |   |
| 2027-01-08 | Fri | 7 | PR-01-13-C | 1 of 1 | 55-0136 | COMPRESSOR, R-290, 1-1/2HP, 208-230V | EA |   | 6.5 | 2027-01-08 | 51 | 980 | 511 |   |   |
| 2027-01-11 | Mon | 1 | BN-03-08-A2 | 1 of 1 | 21-0299 | CONN MALE, BRASS LF, 1/4in PTC | EA |   | 3.5 | 2027-01-11 | 52 | 96 | 521 |   |   |
| 2027-01-11 | Mon | 2 | BN-03-09-F3 | 1 of 1 | 21-0398 | ELBOW 90, BRASS LF, 3/8in PTC | EA |   | 3.5 | 2027-01-11 | 53 | 98 | 531 |   |   |
| 2027-01-11 | Mon | 3 | BN-03-10-B2 | 1 of 1 | 21-0427 | TEE, ACETAL, 3/4in BARB | EA |   | 3.5 | 2027-01-11 | 54 | 99 | 541 |   |   |
| 2027-01-11 | Mon | 4 | BN-03-13-C2 | 1 of 1 | 21-0440 | TEE, BRASS LF, 1/2in FLARE | EA |   | 3.5 | 2027-01-11 | 55 | 108 | 551 |   |   |

… (2,477 more rows in the original file)

**Sheet: Calendar**

| Count Calendar |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes and lines update when a count is moved. Open days hold no planned counts; use them to make up missed ones. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Day type | Pallet rack | Minutes (60 max) | Minutes left | Location lines | Parts to count | Parts keyed | Planned aisles | Zone | Minutes per location |
| 2027-01-01 | Fri | Closed: New Year's Day |   | 0 |   | 0 | 0 | 0 |   | BN | 3.5 |
| 2027-01-04 | Mon | Count day | No | 45.5 | 14.5 | 13 | 13 | 0 | BN-01 | SH | 3 |
| 2027-01-05 | Tue | Count day | Yes | 45.5 | 14.5 | 13 | 12 | 0 | BN-01, BN-02 | CG | 4 |
| 2027-01-06 | Wed | Count day | Yes | 45.5 | 14.5 | 7 | 7 | 0 | PR-01 | TR | 6 |
| 2027-01-07 | Thu | Count day | Yes | 45.5 | 14.5 | 13 | 12 | 0 | BN-02, BN-03, BN-04 | PR | 6.5 |
| 2027-01-08 | Fri | Count day | Yes | 45.5 | 14.5 | 7 | 7 | 0 | PR-01 | GS | 5 |
| 2027-01-11 | Mon | Count day | No | 45.5 | 14.5 | 13 | 12 | 0 | BN-03, BN-04 |   |   |
| 2027-01-12 | Tue | Count day | Yes | 45.5 | 14.5 | 13 | 11 | 0 | BN-02, BN-04, BN-05 |   |   |
| 2027-01-13 | Wed | Count day | Yes | 49 | 11 | 8 | 7 | 0 | BN-04, PR-01 |   |   |
| 2027-01-14 | Thu | Count day | Yes | 45.5 | 14.5 | 13 | 13 | 0 | BN-04, BN-05 |   |   |
| 2027-01-15 | Fri | Count day | Yes | 45.5 | 14.5 | 7 | 7 | 0 | PR-01, PR-02 |   |   |
| 2027-01-18 | Mon | Count day | No | 45.5 | 14.5 | 13 | 13 | 0 | BN-05 |   |   |
| 2027-01-19 | Tue | Count day | Yes | 45.5 | 14.5 | 13 | 13 | 0 | BN-06 |   |   |
| 2027-01-20 | Wed | Count day | Yes | 45.5 | 14.5 | 7 | 7 | 0 | PR-02 |   |   |
| 2027-01-21 | Thu | Count day | Yes | 45.5 | 14.5 | 13 | 13 | 0 | BN-06 |   |   |
| 2027-01-22 | Fri | Count day | Yes | 45.5 | 14.5 | 7 | 5 | 0 | PR-02, PR-04, PR-07 |   |   |
| 2027-01-25 | Mon | Count day | No | 49 | 11 | 14 | 13 | 0 | BN-02, BN-07, BN-08 |   |   |
| 2027-01-26 | Tue | Count day | Yes | 48 | 12 | 16 | 15 | 0 | SH-01, SH-02 |   |   |
| 2027-01-27 | Wed | Count day | Yes | 49 | 11 | 8 | 7 | 0 | BN-03, PR-02 |   |   |
| 2027-01-28 | Thu | Count day | Yes | 48 | 12 | 16 | 15 | 0 | SH-01, SH-06 |   |   |
| 2027-01-29 | Fri | Month-end close, no counts |   | 0 |   | 0 | 0 | 0 |   |   |   |
| 2027-02-01 | Mon | Count day | No | 48 | 12 | 16 | 15 | 0 | SH-01, SH-02, SH-05 |   |   |
| 2027-02-02 | Tue | Count day | Yes | 48 | 12 | 16 | 15 | 0 | SH-02 |   |   |
| 2027-02-03 | Wed | Count day | Yes | 52 | 8 | 8 | 7 | 0 | PR-03, PR-06 |   |   |
| 2027-02-04 | Thu | Count day | Yes | 45 | 15 | 15 | 15 | 0 | SH-02, SH-03 |   |   |
| 2027-02-05 | Fri | Count day | Yes | 45.5 | 14.5 | 7 | 6 | 0 | PR-01, PR-03 |   |   |
| 2027-02-08 | Mon | Count day | No | 45 | 15 | 15 | 15 | 0 | SH-03 |   |   |
| 2027-02-09 | Tue | Count day | Yes | 45 | 15 | 15 | 14 | 0 | SH-02, SH-03 |   |   |
| 2027-02-10 | Wed | Count day | Yes | 48.5 | 11.5 | 8 | 6 | 0 | SH-01, PR-03, PR-04 |   |   |
| 2027-02-11 | Thu | Count day | Yes | 48 | 12 | 16 | 16 | 0 | SH-04 |   |   |
| 2027-02-12 | Fri | Count day | Yes | 45.5 | 14.5 | 8 | 6 | 0 | BN-04, SH-02, PR-04 |   |   |
| 2027-02-15 | Mon | Count day | No | 51 | 9 | 17 | 16 | 0 | SH-03, SH-05 |   |   |
| 2027-02-16 | Tue | Count day | Yes | 51 | 9 | 17 | 17 | 0 | SH-05, SH-06 |   |   |
| 2027-02-17 | Wed | Count day | Yes | 48.5 | 11.5 | 8 | 7 | 0 | SH-03, PR-04, PR-05 |   |   |
| 2027-02-18 | Thu | Count day | Yes | 48 | 12 | 16 | 16 | 0 | SH-06, SH-07 |   |   |
| 2027-02-19 | Fri | Count day | Yes | 45.5 | 14.5 | 7 | 7 | 0 | PR-05 |   |   |
| 2027-02-22 | Mon | Count day | No | 48 | 12 | 16 | 16 | 0 | SH-07 |   |   |
| 2027-02-23 | Tue | Count day | Yes | 48 | 12 | 16 | 16 | 0 | SH-07, SH-08 |   |   |
| 2027-02-24 | Wed | Count day | Yes | 48.5 | 11.5 | 8 | 7 | 0 | SH-01, PR-05 |   |   |
| 2027-02-25 | Thu | Count day | Yes | 48 | 12 | 16 | 15 | 0 | SH-07, SH-08 |   |   |
| 2027-02-26 | Fri | Month-end close, no counts |   | 0 |   | 0 | 0 | 0 |   |   |   |
| 2027-03-01 | Mon | Count day | No | 45 | 15 | 15 | 15 | 0 | SH-09 |   |   |
| 2027-03-02 | Tue | Count day | Yes | 48 | 12 | 12 | 12 | 0 | CG-01 |   |   |
| 2027-03-03 | Wed | Count day | Yes | 49 | 11 | 8 | 6 | 0 | BN-05, PR-01, PR-05, PR-06 |   |   |
| 2027-03-04 | Thu | Count day | Yes | 48 | 12 | 12 | 12 | 0 | CG-02 |   |   |
| 2027-03-05 | Fri | Count day | Yes | 48.5 | 11.5 | 8 | 7 | 0 | SH-02, PR-06 |   |   |
| 2027-03-08 | Mon | Count day | No | 48 | 12 | 8 | 6 | 0 | TR-01, TR-02 |   |   |
| 2027-03-09 | Tue | Count day | Yes | 48 | 12 | 8 | 6 | 0 | TR-01, TR-02 |   |   |
| 2027-03-10 | Wed | Count day | Yes | 51.5 | 8.5 | 9 | 7 | 0 | SH-05, PR-06 |   |   |
| 2027-03-11 | Thu | Count day | Yes | 48 | 12 | 8 | 6 | 0 | TR-01, TR-02, TR-03 |   |   |
| 2027-03-12 | Fri | Count day | Yes | 48.5 | 11.5 | 8 | 6 | 0 | SH-08, PR-04, PR-06, PR-07 |   |   |
| 2027-03-15 | Mon | Count day | No | 48 | 12 | 8 | 6 | 0 | TR-01, TR-02 |   |   |
| 2027-03-16 | Tue | Count day | Yes | 48 | 12 | 8 | 5 | 0 | TR-02, TR-03 |   |   |
| 2027-03-17 | Wed | Count day | Yes | 46 | 14 | 8 | 6 | 0 | BN-02, BN-04, PR-07 |   |   |
| 2027-03-18 | Thu | Count day | Yes | 48 | 12 | 8 | 4 | 0 | TR-01, TR-02, TR-03 |   |   |
| 2027-03-19 | Fri | Count day | Yes | 52 | 8 | 8 | 8 | 0 | PR-07 |   |   |
| 2027-03-22 | Mon | Count day | No | 48 | 12 | 8 | 6 | 0 | TR-03 |   |   |

… (204 more rows in the original file)

**Sheet: Parts List**

| Parts List |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Highest annual usage value first. Item master and stock by location of 12/4/2026, usage December 2025 to November 2026. The 2019 ABC codes are not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | A up to | 0.8 | B up to | 0.95 | Cost from | 400 | Set up from | 2026-07-01 |   |
| Part no. | Description | U/M | Class | Why it is in that class | Counts in 2027 | Allowed difference | Type | Status | Set up | Standard cost | On hand 12/4 | 12-month usage | Annual usage value | Running total | Class by rank |
| 21-0250 | CONN FEMALE, SS304, 3/4in FLARE | EA | A | Running total 1.80%, in the first 80% | 4 | 0.01 | Purchased | Active | 2025-07-03 | 10.25 | 2147 | 21145 | 216736 | 0.018 | A |
| 33-0138 | SS TUBE, 304 WELDED, 1/4in OD x .028, BA | FT | A | Running total 3.58%, in the first 80% | 4 | 0.03 | Raw material | Active | 2023-09-07 | 1.93 | 9117 | 110832 | 213906 | 0.0358 | A |
| 72-0145 | COMPUTER, SBC, X86 16GB FANLESS | EA | A | Standard cost \$411.87, \$400 or more (ranks A anyway) | 4 | 0 | Purchased | Active | 2019-01-28 | 411.87 | 67 | 485 | 199757 | 0.0524 | A |
| 31-0223 | TUBING, SILICONE FDA, 3/8in ID x 1/2in OD, BLU STRIPE | FT | A | Running total 6.80%, in the first 80% | 4 | 0.03 | Purchased | Active | 2022-11-11 | 1.84 | 3801 | 101959 | 187605 | 0.068 | A |
| 71-0144 | PCB ASSY, MAIN CTRL 8-VALVE, REV C | EA | A | Running total 8.30%, in the first 80% | 4 | 0 | Purchased | Active | 2015-04-10 | 129.65 | 176 | 1393 | 180602 | 0.083 | A |
| 21-0234 | CONN FEMALE, BRASS LF, 3/8in FLARE | EA | A | Running total 9.70%, in the first 80% | 4 | 0.01 | Purchased | Active | 2017-10-02 | 2.37 | 2276 | 71311 | 169007 | 0.097 | A |
| 55-0183 | COMPRESSOR, R-513A, 1-1/2HP, 115V | EA | A | Standard cost \$564.33, \$400 or more (ranks A anyway) | 4 | 0.01 | Purchased | Active | 2025-06-10 | 564.33 | 13 | 284 | 160270 | 0.1104 | A |
| 71-0141 | PCB ASSY, MAIN CTRL 4-VALVE, REV D | EA | A | Running total 12.32%, in the first 80% | 4 | 0 | Purchased | Active | 2017-11-20 | 94.99 | 217 | 1631 | 154929 | 0.1232 | A |
| 62-0110 | FOAM, POLYOL BLEND HFO, 500 LB DRUM | LB | A | Running total 13.55%, in the first 80% | 4 | 0.03 | Raw material | Active | 2014-06-02 | 2.22 | 5892 | 66304 | 147195 | 0.1355 | A |
| 21-0203 | CONN FEMALE, BRASS LF, 1/4in BARB | EA | A | Running total 14.72%, in the first 80% | 4 | 0.01 | Purchased | Active | 2020-06-02 | 1.68 | 7280 | 83935 | 141011 | 0.1472 | A |
| 31-0117 | TUBING, BARRIER PE, 1/2in ID x 3/4in OD, BLU STRIPE | FT | A | Running total 15.85%, in the first 80% | 4 | 0.03 | Purchased | Active | 2014-06-02 | 0.8234 | 13196 | 164855 | 135742 | 0.1585 | A |
| 42-0192 | SOLENOID VALVE, REFRIG NC, 3/8in, 24VDC | EA | A | Running total 16.84%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 25.86 | 290 | 4612 | 119266 | 0.1684 | A |
| 41-0148 | VALVE, DISPENSE, POST-MIX LEVER, 1.5 OZ/S, 24VAC | EA | A | Running total 17.73%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 30.79 | 192 | 3474 | 106964 | 0.1773 | A |
| 55-0134 | COMPRESSOR, R-290, 1-1/2HP, 115V | EA | A | Standard cost \$547.43, \$400 or more (ranks A anyway) | 4 | 0.01 | Purchased | Active | 2018-08-13 | 547.43 | 17 | 193 | 105654 | 0.1861 | A |
| 42-0191 | SOLENOID VALVE, REFRIG NC, 3/8in, 24VAC | EA | A | Running total 19.43%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 24.62 | 241 | 4033 | 99292.5 | 0.1943 | A |
| 32-0145 | COPPER TUBE, ACR DSTR, 3/8in OD x .032 | FT | A | Running total 20.24%, in the first 80% | 4 | 0.03 | Raw material | Active | 2020-06-10 | 1.72 | 7601 | 56707 | 97536 | 0.2024 | A |
| 31-0118 | TUBING, BARRIER PE, 1/2in ID x 3/4in OD, CLR | FT | A | Running total 21.05%, in the first 80% | 4 | 0.03 | Purchased | Active | 2022-02-16 | 0.8599 | 7841 | 113111 | 97264.1 | 0.2105 | A |
| 55-0209 | COMPRESSOR, R-513A, 1/3HP, 208-230V | EA | A | Running total 21.85%, in the first 80% | 4 | 0.01 | Purchased | Active | 2023-08-01 | 196.24 | 20 | 488 | 95765.1 | 0.2185 | A |
| 71-0153 | PCB ASSY, PORTION CTRL, REV C | EA | A | Running total 22.62%, in the first 80% | 4 | 0 | Purchased | Active | 2017-09-15 | 29.91 | 197 | 3101 | 92750.9 | 0.2262 | A |
| 31-0206 | TUBING, SILICONE FDA, 1/2in ID x 3/4in OD, CLR | FT | A | Running total 23.35%, in the first 80% | 4 | 0.03 | Purchased | Active | 2022-03-09 | 2.75 | 1255 | 31883 | 87678.2 | 0.2335 | A |
| 62-0105 | FOAM, ISOCYANATE, 550 LB DRUM | LB | A | Running total 23.98%, in the first 80% | 4 | 0.03 | Raw material | Active | 2016-02-17 | 1.9 | 2468 | 40304 | 76577.6 | 0.2398 | A |
| 55-0217 | COMPRESSOR, R-513A, 1/5HP, 208-230V | EA | A | Running total 24.62%, in the first 80% | 4 | 0.01 | Purchased | Active | 2024-01-15 | 148.17 | 49 | 515 | 76307.6 | 0.2462 | A |
| 51-0119 | PUMP, CONDENSATE, 120V | EA | A | Running total 25.22%, in the first 80% | 4 | 0.01 | Purchased | Active | 2025-06-23 | 36.34 | 271 | 2002 | 72752.7 | 0.2522 | A |
| 83-0148 | FRAME WELDMENT, BT-6 | EA | A | Running total 25.81%, in the first 80% | 4 | 0.01 | Made | Active | 2025-03-05 | 89.81 | 50 | 792 | 71129.5 | 0.2581 | A |
| 71-0112 | PCB ASSY, ICE BANK CTRL, REV C | EA | A | Running total 26.38%, in the first 80% | 4 | 0 | Purchased | Active | 2015-05-01 | 38.12 | 138 | 1799 | 68577.9 | 0.2638 | A |
| 73-0350 | HARNESS, VALVE 4-WAY, 72in, DI | EA | A | Running total 26.94%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 18.07 | 399 | 3733 | 67455.3 | 0.2694 | A |
| 21-0342 | CONN MALE, SS304, 3/8in BARB | EA | A | Running total 27.49%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 4.53 | 805 | 14565 | 65979.4 | 0.2749 | A |
| 21-0274 | CONN MALE, ACETAL, 3/4in FLARE | EA | A | Running total 28.04%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 1.62 | 5760 | 40706 | 65943.7 | 0.2804 | A |
| 41-0189 | VALVE, DISPENSE, POST-MIX PORTION, 1.5 OZ/S, SELF-SERVE | EA | A | Running total 28.59%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 55.78 | 103 | 1176 | 65597.3 | 0.2859 | A |
| 73-0314 | HARNESS, PROBE, 72in, CT | EA | A | Running total 29.12%, in the first 80% | 4 | 0.01 | Purchased | Active | 2015-12-07 | 11.3 | 533 | 5661 | 63969.3 | 0.2912 | A |
| 31-0192 | TUBING, PVC BRAIDED NSF, 3/8in ID x 9/16in OD, CLR | FT | A | Running total 29.64%, in the first 80% | 4 | 0.03 | Purchased | Active | 2014-06-02 | 0.9379 | 6508 | 67526 | 63332.6 | 0.2964 | A |
| 81-0275 | PANEL, SIDE LH, BT-6, SS #4 | EA | A | Running total 30.17%, in the first 80% | 4 | 0.01 | Made | Active | 2016-12-19 | 33.01 | 149 | 1911 | 63082.1 | 0.3017 | A |
| 44-0122 | REGULATOR, CO2 SECONDARY 2-WAY, 0-100 PSI | EA | A | Running total 30.69%, in the first 80% | 4 | 0.01 | Purchased | Active | 2020-07-16 | 38.06 | 87 | 1649 | 62760.9 | 0.3069 | A |
| 72-0163 | DISPLAY, TFT 7in CAP TOUCH | EA | A | Running total 31.20%, in the first 80% | 4 | 0 | Purchased | Active | 2014-06-02 | 118.71 | 63 | 515 | 61135.7 | 0.312 | A |
| 63-0207 | INSULATION, POLYISO FOIL, 1in, 48X48 | SH | A | Running total 31.69%, in the first 80% | 4 | 0.01 | Purchased | Active | 2024-04-05 | 31.17 | 322 | 1913 | 59628.2 | 0.3169 | A |
| 31-0231 | TUBING, SILICONE FDA, 3/8in ID x 1/2in OD, RED STRIPE | FT | A | Running total 32.18%, in the first 80% | 4 | 0.03 | Purchased | Active | 2019-11-04 | 1.84 | 3452 | 32128 | 59115.5 | 0.3218 | A |
| 21-0271 | CONN MALE, ACETAL, 1/4in PTC | EA | A | Running total 32.67%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 0.7192 | 7022 | 81607 | 58691.8 | 0.3267 | A |
| 21-0140 | BULKHEAD, ACETAL, 5/16in FLARE | EA | A | Running total 33.14%, in the first 80% | 4 | 0.01 | Purchased | Active | 2015-05-15 | 1.7 | 6376 | 33287 | 56587.9 | 0.3314 | A |
| 21-0445 | TEE, BRASS LF, 3/4in PTC | EA | A | Running total 33.61%, in the first 80% | 4 | 0.01 | Purchased | Active | 2023-04-03 | 6.52 | 717 | 8641 | 56339.3 | 0.3361 | A |
| 43-0133 | CHECK VALVE, CO2 INLINE, 1/2in | EA | A | Running total 34.07%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 6.65 | 566 | 8360 | 55594 | 0.3407 | A |
| 73-0154 | HARNESS, AGITATOR MTR, 72in, CT | EA | A | Running total 34.53%, in the first 80% | 4 | 0.01 | Purchased | Active | 2019-09-24 | 13.91 | 647 | 3986 | 55445.3 | 0.3453 | A |
| 83-0135 | DRIP TRAY WELDMENT, DI-30 | EA | A | Running total 34.99%, in the first 80% | 4 | 0.01 | Made | Active | 2022-01-06 | 41 | 48 | 1341 | 54981 | 0.3499 | A |
| 21-0160 | BULKHEAD, SS304, 3/4in BARB | EA | A | Running total 35.44%, in the first 80% | 4 | 0.01 | Purchased | Active | 2018-08-23 | 16.66 | 313 | 3282 | 54678.1 | 0.3544 | A |
| 31-0132 | TUBING, BARRIER PE, 3/8in ID x 1/2in OD, BLU STRIPE | FT | A | Running total 35.90%, in the first 80% | 4 | 0.03 | Purchased | Active | 2014-06-02 | 0.5184 | 10932 | 104624 | 54237.1 | 0.359 | A |
| 81-0245 | PANEL, FRONT UPPER, CT-44, SS #4 | EA | A | Running total 36.34%, in the first 80% | 4 | 0.01 | Made | Active | 2023-06-08 | 23.39 | 78 | 2278 | 53282.4 | 0.3634 | A |
| 75-0204 | TRANSFORMER, 208-240/24V, 75VA | EA | A | Running total 36.78%, in the first 80% | 4 | 0.01 | Purchased | Active | 2024-08-13 | 20.89 | 196 | 2533 | 52914.4 | 0.3678 | A |
| 41-0198 | VALVE, DISPENSE, POST-MIX PORTION, 4.5 OZ/S, PUSHBTN | EA | A | Running total 37.20%, in the first 80% | 4 | 0.01 | Purchased | Active | 2016-06-27 | 72.17 | 39 | 703 | 50735.5 | 0.372 | A |
| 63-0136 | INSULATION, EPDM FOAM PSA, 1/2in, 48X96 | SH | A | Running total 37.62%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 20.68 | 312 | 2447 | 50604 | 0.3762 | A |
| 76-0214 | THERMOSTAT, BEV TEMP MECH | EA | A | Running total 38.04%, in the first 80% | 4 | 0.01 | Purchased | Active | 2025-12-15 | 11.94 | 151 | 4208 | 50243.5 | 0.3804 | A |
| 81-0336 | PANEL, SIDE RH, DI-30, SS #4 | EA | A | Running total 38.46%, in the first 80% | 4 | 0.01 | Made | Active | 2014-06-02 | 32.36 | 59 | 1550 | 50158 | 0.3846 | A |
| 83-0172 | ICE BIN LINER FORMED, CT-44 | EA | A | Running total 38.87%, in the first 80% | 4 | 0.01 | Made | Active | 2022-06-20 | 86.27 | 15 | 572 | 49346.4 | 0.3887 | A |
| 31-0243 | TUBING, SILICONE FDA, 3/8in ID x 9/16in OD, RED STRIPE | FT | A | Running total 39.27%, in the first 80% | 4 | 0.03 | Purchased | Active | 2014-06-02 | 2.04 | 1699 | 24088 | 49139.5 | 0.3927 | A |
| 31-0208 | TUBING, SILICONE FDA, 1/2in ID x 3/4in OD, RED STRIPE | FT | A | Running total 39.68%, in the first 80% | 4 | 0.03 | Purchased | Active | 2014-06-02 | 2.84 | 1449 | 17269 | 49044 | 0.3968 | A |
| 31-0121 | TUBING, BARRIER PE, 1/4in ID x 3/8in OD, BLU STRIPE | FT | A | Running total 40.09%, in the first 80% | 4 | 0.03 | Purchased | Active | 2014-06-02 | 0.4435 | 5452 | 110476 | 48996.1 | 0.4009 | A |
| 21-0440 | TEE, BRASS LF, 1/2in FLARE | EA | A | Running total 40.49%, in the first 80% | 4 | 0.01 | Purchased | Active | 2014-06-02 | 4.38 | 825 | 11151 | 48841.4 | 0.4049 | A |
| 41-0218 | VALVE, DISPENSE, PRE-MIX FAUCET, 3.0 OZ/S, SANITARY | EA | A | Running total 40.90%, in the first 80% | 4 | 0.01 | Purchased | Active | 2015-06-23 | 22.61 | 381 | 2151 | 48634.1 | 0.409 | A |

… (1,071 more rows and more columns in the original file)

**Sheet: Left Out**

| Left Out of the Count |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 103 items on the 12/4/2026 item master that the rules leave out. If an obsolete part gets stock again, add it to the count. |   |   |   |   |   |   |
| Part no. | Description | Why | Type | Status | On hand 12/4 | Location |
| 11-0107 | BOLT HEX, #10-32 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 1023 | BN-08-08-C4 |
| 11-0109 | BOLT HEX, #10-32 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 3141 | BN-07-22-E1 |
| 11-0114 | BOLT HEX, #8-32 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 93 | BN-08-08-A3 |
| 11-0115 | BOLT HEX, #8-32 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 534 | BN-08-07-E3 |
| 11-0116 | BOLT HEX, #8-32 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 401 | BN-08-02-A2 |
| 11-0118 | BOLT HEX, #8-32 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 4910 | BN-08-11-D4 |
| 11-0119 | BOLT HEX, 1/4-20 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 4180 | BN-08-02-D2 |
| 11-0124 | BOLT HEX, 1/4-20 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 642 | BN-08-02-B4 |
| 11-0126 | BOLT HEX, 1/4-20 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 128 | BN-08-03-C1 |
| 11-0127 | BOLT HEX, 1/4-20 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 1243 | BN-07-18-D3 |
| 11-0128 | BOLT HEX, 5/16-18 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 393 | BN-07-23-D3 |
| 11-0129 | BOLT HEX, 5/16-18 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 251 | BN-07-21-F4 |
| 11-0131 | BOLT HEX, 5/16-18 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 352 | BN-08-14-B1 |
| 11-0132 | NUT KEPS, #10-32, SS18-8 | Vendor-owned | Vendor-owned | Active | 476 | BN-07-24-D1 |
| 11-0135 | NUT KEPS, #8-32, SS18-8 | Vendor-owned | Vendor-owned | Active | 836 | BN-07-19-F4 |
| 11-0137 | NUT KEPS, 1/4-20, SS18-8 | Vendor-owned | Vendor-owned | Active | 1004 | BN-08-11-A1 |
| 11-0144 | NUT KEPS, 5/16-18, SS18-8 | Vendor-owned | Vendor-owned | Active | 360 | BN-08-03-A3 |
| 11-0151 | NUT NYLOC, #10-32, SS18-8 | Vendor-owned | Vendor-owned | Active | 248 | BN-08-01-F3 |
| 11-0154 | NUT NYLOC, #8-32, SS18-8 | Vendor-owned | Vendor-owned | Active | 886 | BN-08-14-C2 |
| 11-0161 | NUT NYLOC, 1/4-20, SS18-8 | Vendor-owned | Vendor-owned | Active | 2674 | BN-08-12-E3 |
| 11-0168 | NUT NYLOC, 5/16-18, SS18-8 | Vendor-owned | Vendor-owned | Active | 899 | BN-08-13-F2 |
| 11-0173 | RIVNUT, #10-32, SS18-8 | Vendor-owned | Vendor-owned | Active | 1479 | BN-08-13-E1 |
| 11-0175 | RIVNUT, #8-32, SS18-8 | Vendor-owned | Vendor-owned | Active | 459 | BN-08-05-E1 |
| 11-0176 | RIVNUT, 1/4-20, SS18-8 | Vendor-owned | Vendor-owned | Active | 318 | BN-08-07-C1 |
| 11-0183 | RIVNUT, 5/16-18, SS18-8 | Vendor-owned | Vendor-owned | Active | 239 | BN-08-01-D3 |
| 11-0190 | SCREW HWH TEK, #10-32 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 217 | BN-08-06-F2 |
| 11-0197 | SCREW HWH TEK, #10-32 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 7811 | BN-08-03-F4 |
| 11-0198 | SCREW HWH TEK, #8-32 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 313 | BN-08-14-E3 |
| 11-0205 | SCREW HWH TEK, #8-32 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 18983 | BN-08-15-E4 |
| 11-0212 | SCREW HWH TEK, 1/4-20 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 0 | BN-08-11-C4 |
| 11-0219 | SCREW HWH TEK, 1/4-20 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 2965 | BN-08-08-F4 |
| 11-0224 | SCREW HWH TEK, 1/4-20 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 450 | BN-08-15-B4 |
| 11-0231 | SCREW HWH TEK, 5/16-18 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 1295 | BN-08-20-F2 |
| 11-0233 | SCREW HWH TEK, 5/16-18 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 4019 | BN-08-16-F3 |
| 11-0240 | SCREW HWH TEK, 5/16-18 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 36 | BN-08-07-F4 |
| 11-0241 | SCREW HWH TEK, 5/16-18 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 2367 | BN-08-20-B2 |
| 11-0244 | SCREW HWH TEK, 5/16-18 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 150 | BN-08-20-F1 |
| 11-0247 | SCREW PHMS, #10-32 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 2605 | BN-08-12-F2 |
| 11-0252 | SCREW PHMS, #10-32 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 684 | BN-08-06-E1 |
| 11-0259 | SCREW PHMS, #8-32 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 10337 | BN-08-19-E2 |
| 11-0262 | SCREW PHMS, 1/4-20 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 926 | BN-08-20-A4 |
| 11-0269 | SCREW PHMS, 1/4-20 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 21368 | BN-08-07-E4 |
| 11-0270 | SCREW PHMS, 1/4-20 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 2432 | BN-08-11-D2 |
| 11-0277 | SCREW PHMS, 5/16-18 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 2078 | BN-08-17-D4 |
| 11-0279 | SCREW PHMS, 5/16-18 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 2512 | BN-08-21-E4 |
| 11-0280 | SCREW PHMS, 5/16-18 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 3851 | BN-08-21-D2 |
| 11-0283 | SCREW PHMS, 5/16-18 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 3085 | BN-08-20-B1 |
| 11-0286 | SCREW THMS, #10-32 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 132 | BN-08-21-C4 |
| 11-0291 | SCREW THMS, #10-32 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 229 | BN-08-18-B4 |
| 11-0298 | SCREW THMS, #8-32 x .375in, SS18-8 | Vendor-owned | Vendor-owned | Active | 698 | BN-08-13-D3 |
| 11-0303 | SCREW THMS, #8-32 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 10583 | BN-08-15-F4 |
| 11-0305 | SCREW THMS, #8-32 x 1.50in, SS18-8 | Vendor-owned | Vendor-owned | Active | 38 | BN-08-16-D2 |
| 11-0306 | SCREW THMS, 1/4-20 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 226 | BN-08-22-B4 |
| 11-0311 | SCREW THMS, 1/4-20 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 134 | BN-08-23-F2 |
| 11-0312 | SCREW THMS, 5/16-18 x .500in, SS18-8 | Vendor-owned | Vendor-owned | Active | 20118 | BN-08-14-E1 |
| 11-0319 | SCREW THMS, 5/16-18 x .750in, SS18-8 | Vendor-owned | Vendor-owned | Active | 39 | BN-08-16-C2 |
| 11-0324 | SCREW THMS, 5/16-18 x 1.00in, SS18-8 | Vendor-owned | Vendor-owned | Active | 1190 | BN-08-22-F3 |

… (46 more rows in the original file)
