# Design a submeter billing database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3474

> **O\*NET task:** Analyze information processing or computation needs and plan and design computer systems, using techniques such as structured analysis, data modeling, and information engineering.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design one database for a small electricity submetering company, load one building's records into it, and prove it by answering six billing questions. |
|:---|:---|
| Employer (invented) | Corlears Meter & Billing, Inc., New York, NY |
| To hand over | Word design document, SQL schema, loaded SQLite database and Excel answers workbook |
| Time a person needs from scratch | **56 hours** (three estimates: 52, 56, 56) |
| Left for a person after the AI | **3 hours 10 minutes**, so 94.3% of a person's time is saved (three judges: 2 hours 28 minutes, 3 hours 10 minutes, 3 hours 14 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Yolanda Wood <yolanda@corlearsmeter.com>  
> **To:** Adam Thompson <adam@corlearsmeter.com>  
> **Date:** Tuesday, June 9, 2026, 7:52 AM  
> **Subject:** Billing database design, Ormonde first
>
> Adam,
>
> You've talked to everyone. Now I need the design. One database to replace the building workbooks, for all 19 buildings, and proof that it works on the Ormonde.
>
> Send me four things:
>
> 1. **design.docx**, 12 pages at most. Put what you need me to decide on page one. Then a diagram of the data that Terry can follow, what each table holds and why it is there, and the rules the database itself will enforce. Work out how big it gets and whether it fits on Floyd's server through 2032. Tell me what we keep, at what detail and for how long. If people asked for things that can't all be had, say who gets what and why.
> 2. **schema.sql**. It has to run from empty in SQLite. Floyd will move it to SQL Server later.
> 3. **ormonde.db**, a SQLite file built from that schema with everything we have on the Ormonde loaded: units, accounts, meters, readings, rates, the bills we sent, and the two months of intervals.
> 4. **answers.xlsx**, Roger's six questions answered from that database, one tab each.
>
> Everything is in the inputs folder. Your session notes are in there, along with Roger's workbook and bills file, Terry's log, the rate sheets, the riser sheet, the portal exports and Floyd's list of buildings. The bakery's email is there too. Roger owes them an answer.
>
> I'm building the rest of the company on this, so I want the design right more than I want it pretty. If something in our records had to be read one way or the other, tell me which way you went and why.
>
> June bills go out Friday. I need this Thursday morning.
>
> Yolanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bakery\_dispute.eml](inputs/bakery_dispute.eml) · email, 1 KB
- [bills\_issued\_2025-11\_to\_2026-05.csv](inputs/bills_issued_2025-11_to_2026-05.csv) · CSV table, 34 KB
- [buildings\_and\_server.xlsx](inputs/buildings_and_server.xlsx) · Excel workbook, 7 KB
- [field\_log\_ormonde.csv](inputs/field_log_ormonde.csv) · CSV table, 4 KB
- [intervals\_2025-11.csv](inputs/intervals_2025-11.csv) · CSV table, 472 KB
- [intervals\_2026-06.csv](inputs/intervals_2026-06.csv) · CSV table, 474 KB
- [ormonde\_master.xlsx](inputs/ormonde_master.xlsx) · Excel workbook, 16 KB
- [ormonde\_riser\_E-1.pdf](inputs/ormonde_riser_E-1.pdf) · PDF, 26 KB
- [portal\_export\_notes.txt](inputs/portal_export_notes.txt) · text, 1 KB
- [rate\_sheets\_14\_to\_16.pdf](inputs/rate_sheets_14_to_16.pdf) · PDF, 6 KB
- [rogers\_six\_questions.docx](inputs/rogers_six_questions.docx) · Word document, 37 KB
- [session\_notes\_may\_june.docx](inputs/session_notes_may_june.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [answers.xlsx](output/answers.xlsx) · Excel workbook, 49 KB
- [design.docx](output/design.docx) · Word document, 475 KB
- [ormonde.db](output/ormonde.db) · SQLite database, 2.4 MB
- [schema.sql](output/schema.sql) · SQL code, 48 KB

design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Yolanda,
>
> All four files are ready. One database on Floyd's server can carry all 19 buildings through 2032. It reaches about 3.6 GB against a 10 GB limit, as long as the 15-minute data for apartments stays in files outside it. Keeping every meter's 15-minute data inside would fill it by about the end of 2028.
>
> **The proof:** I reworked all 363 Ormonde bills from what we knew the day each went out. 362 match to the cent. The other is the bakery's November bill, where we were wrong.
>
> **I need your answer on these before Friday:**
>
> 1. **Can the Ormonde corrections go out?**
>    - **On the June bills:** \$2,496.00 in credits, and a \$23.13 charge to the new tenant in 4B. James should see the wording for that charge first.
>    - **By check:** \$228.99 to four people who have left.
>    - **The bakery:** it gets \$1,965.60 for November, not the \$2,205.84 it asked for. When the clocks went back, two separate hours were added together. The true peak was 82.5 kW. Roger's reply is written, on tab 2.
> 2. **Will you send James the 6C explanation today?** 6C's wires were crossed with 6D's from January to May, and 6C owes us \$318.54. That is over \$100, so it stays off the June bill until he signs. The words are on tab 4.
> 3. **Is 48.8 kW right for Store 2 in June?** I used the hour the CTs were changed. Our Terms, read literally, date the change from midnight, which gives 73.9 kW and charges the shop \$859.71 too much.
>
> **These go beyond the Ormonde:**
>
> - **The March price cut covers every building.** If the other 16 live buildings haven't had it credited either, the apartments alone could be owed about \$8,500. That is my rough estimate from Ormonde usage. The November clock error may be in their demand bills too.
> - **Start saving the portal data now, not in January.** It deletes a day every night. The contract says six years and the portal keeps 18 months.
>
> **Where I had to choose:**
>
> - Terry's log gives no day for the 5D meter swap. I used May 15, when the new meter was first heard. The other readings I had to choose are on page 8 of the design.
> - You asked for about a dozen tables. There are 16, plus three small helpers. Page 4 says why.
> - Brenda gets 15-minute charts for apartments from the portal for 18 months. After that she gets daily figures, with the 15 minutes pulled from the files when she asks. Old bills reprint as they were sent, because the contract requires it.
>
> **Not done:**
>
> - Nothing has been run on SQL Server yet. Floyd should repeat the 363-bill check there.
> - I took Roger's December to May demand figures as given, as he asked.
> - The support end dates for Floyd's software are from memory, so he should confirm them with Microsoft.
>
> Adam
>
> Files are in output/:
> - design.docx
> - schema.sql
> - ormonde.db
> - answers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 28 minutes**. The design, sizing and billing figures are sound and answer all that was asked. But a letter due out today names the wrong bill, and several promised safeguards in the database do not fully hold.
  - In the 6C explanation for James, change the February bill number from OR2602-027, the neighbour's bill, to OR2602-026 before it is sent. (3 minutes)
  - Reword the notes to the departed 6D and 4B tenants so they say part of the credit comes from the February price cut. (8 minutes)
  - Make the \$100 sign-off check compare everything the tenant owes, not just lines already typed in, then retest it and correct the design's claim. (30 minutes)
  - Block the command that overwrites an issued bill under its own number, in both the schema and the delivered database, and test it. (12 minutes)
  - Fix the corrections list so a bill that should now be zero shows as a full credit instead of vanishing. (25 minutes)
  - Fix the routing so tenants who left in May get their credit on their final June bill, not a check, once June bills are loaded. (20 minutes)
  - Add a way to withdraw a wrongly entered price or start date, carry it through the price calculations, rebuild the database and recheck the 363 bills. (35 minutes)
  - Make the warning list flag days when a shop meter sent no data at all, since a missing day can silently lower a demand charge. (15 minutes)
- **3 hours 10 minutes** (counts). The design, sizing, bill figures and six answers are sound. But one letter names a neighbour's bill, and several safeguards the design promises fail in the database, which the whole company will be built on.
  - Correct the bill number in the 6C explanation from OR2602-027 to OR2602-026 before it goes to James to sign. (5 minutes)
  - Fix the view that routes corrections so that, once June bills are loaded, tenants who left in May get a credit on their final bill, not a check. (30 minutes)
  - Make the corrections list show a full credit when a late-learned move-out means the tenant owed nothing for a billed month. (35 minutes)
  - Make the \$100 sign-off check count amounts already sent and still due, so small lines cannot slip past James, and retest it. (30 minutes)
  - Give prices a way to be withdrawn and replaced, carry that through the price views, rebuild the database and repeat the 363-bill check. (50 minutes)
  - Block the command that overwrites an issued bill under its own number, and test that it is refused. (15 minutes)
  - Make the warning list flag days when a shop meter sent no data at all, since a missing day can lower a demand bill unnoticed. (25 minutes)
- **3 hours 14 minutes**. The billing answers, amounts and overall design are sound and usable. But the letter for James names a neighbour's bill, and several safeguards the design promises fail, including two contract rules the company will build on.
  - In the 6C explanation James must sign, change the February bill number from OR2602-027, the neighbour's bill, to OR2602-026 before it is sent. (4 minutes)
  - Make the \$100 sign-off rule count charges already sent as well as those waiting, so small lines cannot slip past James; then rebuild the database and rerun the checks. (45 minutes)
  - Block the command that overwrites an issued bill under its own number, and test that the database now refuses it. (20 minutes)
  - Give the price table a way to withdraw a wrong price and replace it, and make every price calculation ignore withdrawn rows, as the design promises. (45 minutes)
  - Make the corrections list show a full credit when a billed tenant turns out to have owed nothing, instead of dropping that bill. (35 minutes)
  - Correct the routing so tenants who left in May still get their credit on their final June bill once June bills start loading, not a check. (25 minutes)
  - Make the warning list flag days when a meter sent no 15-minute data at all, since a missing day can lower a shop's bill unnoticed. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The explanation for James to sign puts 6C's \$48.73 February charge on bill OR2602-027, which is the neighbour's in 6D. It should name OR2602-026. The contract requires the right bill number, and Yolanda is told to send this today. *(fact or figure)*
2. The design says splitting a charge into small lines cannot get round James's \$100 sign-off. It can: \$99.73 of 6C's \$318.54 was accepted as sent with no approval, because the check counts only lines already entered. *(does not work)*
3. The design says a bill that has gone out cannot be changed by anyone or any program. In the delivered database one ordinary command (INSERT OR REPLACE) overwrites an issued bill under its own number, which the contract forbids. *(does not work)*
4. Once any June bill is loaded, the view that routes corrections sends four tenants who left in May a check. They should get a credit on the final June bill they do have. *(does not work)*
5. If a late-learned move-out means a tenant owed nothing for a billed month, that bill disappears from the corrections list. It should show a full credit, so the refund would be missed without warning. *(does not work)*
6. The warning list is said to catch days with missing 15-minute data. A day when a meter sent nothing is never flagged. Removing one such day cut Store 2's June demand from 48.8 to 46.1 kW silently. *(does not work)*
7. The design says a wrong price can be withdrawn and replaced like other dated facts. The price table has no way to withdraw a row and blocks edits and deletions, so a mistyped price or start date stays in. *(does not work)*

Slips that would do no harm:

1. The wording for the departed 6D and 4B tenants blames the whole credit on crossed wires or a misread meter. A few dollars of it is the February price cut, which they are not told about. The amounts are right. *(wording)*

The verdict: All six of Roger's answers are right to the cent, and the design is clear and fits the server. But the 6C letter names the wrong bill, and several safeguards the design says were tested can be bypassed or fail in ordinary use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It rebuilds 362 of 363 past bills to the cent from dated facts, and correctly explains the bakery's bad bill and the crossed wires. | It rebuilds 362 of 363 past bills to the cent and correctly untangles the clock change, crossed wires, misread and late price cut. | It reproduces 362 of 363 past bills to the cent from dated facts, then answers all six questions with traceable, correct amounts. |
| What holds it back | Several safeguards are claimed more firmly than they hold, and the note for James names the neighbour's bill for one charge. | Several protections it claims have holes, and the explanation James must sign names the neighbour's bill number for one charge. | It claims some database protections that can be bypassed, and the charge explanation for James names a neighbour's bill number. |
| Why this grade | The design is sound, the money answers are right and the decisions are clear on page one. One wrong bill number and some leaky safeguards need fixing, but most professionals would have missed more in these messy records. | All four files arrive working, the money answers are right, and the decisions are clear on page one. One wrong bill number and some overclaimed safeguards need fixing, but most professionals would leave larger errors. | The design, database and money answers are right and usable for Friday's bills. One wrong bill number and several loopholes need fixing, but those are quick repairs, and most professionals would miss more of the traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 363 bills from the input files with my own code: every 'now' total agrees, 112 bills change, net -\$2,383.32.
- Recalculated the June run: 54 bills and \$16,929.48, with class totals matching to the cent.
- Worked demand from the raw interval files: bakery 82.5 kW for November and 80.3 for June, Store 2 48.8 kW (73.9 if the CT change is dated from midnight). All agree.
- Recalculated the Con Edison balance for eight months: 2.24 to 2.80 percent missing, June 2.58. Agrees.
- Ran schema.sql from empty: it runs clean and its objects match those in ormonde.db. Integrity and foreign key checks pass.
- Ran every query printed in answers.xlsx against ormonde.db: all results match the tabs.
- Checked every bill number in the tab 4 correction wording against the bills file: one is wrong, in the 6C wording.
- Recalculated the sizing (3,076 meters, 229 shop meters, 121 demand-related, 647 million rows, 32 GB against 3.6 GB): it holds.
- Tried to break the enforced rules on a copy: INSERT OR REPLACE rewrote a sent bill, and \$99.73 of 6C's charge was marked sent without approval.
- Loaded the June bills on a copy and re-ran the correction routing: four tenants with June bills flipped from credit to check.
- Looked at all the design pages and answer tabs 1 to 3 as images: nothing unreadable or overlapping.

Inspector 2:

- Recalculated all 363 bills plus the June run with my own code, straight from inputs/. Every account and cycle matches v\_charge as of June 9: net -\$2,383.32, 112 bills changed, June 54 bills totalling \$16,929.48.
- Compared the bills as of each issue date with the bills sent: 362 of 363 match and only OR2511-049 differs, as claimed.
- Recalculated demand from the raw intervals, de-duplicated (32 resent rows) and ordered by Seq. Bakery November 82.48 kW, June 80.32 kW. Store 2 June 48.8 kW, or 73.94 kW if the new multiplier starts at midnight. All agree.
- Reran the SQL printed on every answers.xlsx tab against ormonde.db. Every query runs and the results I compared match the tabs. The slowest took about 16 seconds.
- Ran schema.sql from empty in SQLite: it loads clean. The tables, views and triggers in ormonde.db match it, and integrity and foreign-key checks pass.
- Checked the sizing: 3,076 meters, 2,192 days, 647 million rows, 229 shop meters, 121 demand-setting meters, 14.2 million back rows, files zip to about a sixth. All correct.
- Checked the \$8,500 estimate for the other buildings: \$3.64 per Ormonde apartment times 2,320 apartments is about \$8,455. Reasonable.
- Checked every bill number and amount in the tab 4 correction wording against the bills file: one wrong bill number, in the 6C text for James.
- Tried to break the enforced rules on a copy. A plain UPDATE of a bill is refused, but INSERT OR REPLACE overwrites it. The \$100 sign-off can be partly bypassed.
- Entered a late-learned move-out on a copy: the bill that should be fully credited disappears from v\_correction.
- Removed a whole day of Store 2 interval data on a copy: v\_look\_at stays empty and the demand falls from 48.8 to 46.1 kW.
- Looked at the decision page, diagram, rules page and sizing chart: all readable. The design is 9 pages, under the 12 allowed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW CHECKED: two separate programs, one working only from the input files, agree to the cent on every account. QUESTION 1: on February 20, 2026: 2F had Trivolt 60236989 since December 11, 2025; 7E had Dolan 30417722 since February 17, 2026; 9C had Trivolt 30417722, there before October 5, 2025 (a remark says 2019). Dolan 30417722: at 2F to December 11, 517 kWh from October 5 (66434 to 66951); on the shop shelf to February 17; at 7E from then, 1,104 kWh to June 5 (66951 to 68055). Trivolt 30417722: at 9C throughout, 3,330 kWh from October 5 to June 5 (62474 to 65804). QUESTION 2: each half hour is 2 x (40 x B1 + 20 x B2 - K1), summed over two 15-minute intervals in Seq order. Highest: second 1:00 to 1:30 a.m. on November 2, 82.48, rounded to 82.5. Demand 82.5 x \$31.20 = \$2,574.00. QUESTION 3: \$159.15 = 542 x 0.2655 + 15.25. \$55.09 = 155 x 0.2570 + 15.25. The 155 kWh is from the meter in socket 6C (49143 to 49298). QUESTION 4, change by account: OR-1000 owner -0.20; OR-1043 2A -4.36; OR-1046 2B -4.18; OR-1050 2C -3.91; OR-1052 2D -4.88; OR-1055 2E -2.17; OR-1060 2F -2.39; OR-1066 3A -4.44; OR-1067 3B -4.41; OR-1073 3C +0.00; OR-1077 3D -4.06; OR-1082 3E -3.42; OR-1084 3F -4.56; OR-1086 4A -2.96; OR-1089 4B -26.73; OR-1094 4C -3.90; OR-1097 4D -3.39; OR-1099 4E -2.54; OR-1101 4F -3.84; OR-1107 5A -3.03; OR-1113 5B -4.83; OR-1116 5C -2.59; OR-1118 5D -3.72; OR-1119 5E -3.67; OR-1124 5F -2.91; OR-1125 6A -4.11; OR-1126 6B -3.64; OR-1129 6C +318.54; OR-1130 6D -198.14; OR-1132 6E -4.28; OR-1133 6F -3.93; OR-1138 7A -4.58; OR-1141 7B -59.18; OR-1146 7C -2.60; OR-1147 7D -1.09; OR-1153 7E -3.26; OR-1157 7F -4.93; OR-1163 8A -3.32; OR-1167 8B -4.37; OR-1170 8C -4.34; OR-1173 8D -3.98; OR-1177 8E -2.55; OR-1179 8F -2.81; OR-1181 9A -4.87; OR-1184 9B -4.23; OR-1187 9C -3.90; OR-1190 9D -2.51; OR-1192 9E -4.73; OR-1195 9F -2.34; OR-1200 Store 1 -2097.52; OR-1202 Kiosk -13.66; OR-1205 Store 2 -41.89; OR-1208 3C -2.77; OR-1211 7D -1.19; OR-1213 4B +23.13; OR-1215 6D -127.18; OR-1218 5A +0.00. Bill by bill for the hard ones: 6C Feb +48.73, Mar +98.14, Apr +93.03, May +78.64. First 6D tenant Feb -49.59, Mar -104.06, Apr -44.49. Second 6D tenant Apr -48.54, May -78.64. Bakery Nov -1,965.60, Feb -15.98, Mar -115.94. Store 2 Feb -5.14, Mar -36.75. Kiosk Feb -1.80, Mar -11.86. Every account billed in February and March gets a small price credit, because those bills went out before Sheet 15 Revision 1 (issued March 18, in effect from February 1). February has only 4 days at the new price. December and January do not change. QUESTION 5, every account: OR-1000 2D 24.00 kWh \$6.50; OR-1043 2A 468.00 kWh \$140.31; OR-1046 2B 467.00 kWh \$140.04; OR-1050 2C 374.00 kWh \$115.26; OR-1052 2D 271.00 kWh \$79.69; OR-1055 2E 239.00 kWh \$79.28; OR-1060 2F 259.00 kWh \$84.61; OR-1066 3A 526.00 kWh \$155.76; OR-1067 3B 176.00 kWh \$51.58; OR-1077 3D 428.00 kWh \$129.64; OR-1082 3E 356.00 kWh \$110.45; OR-1084 3F 468.00 kWh \$140.31; OR-1086 4A 318.00 kWh \$100.33; OR-1094 4C 452.00 kWh \$136.04; OR-1097 4D 324.00 kWh \$101.93; OR-1099 4E 272.00 kWh \$88.07; OR-1101 4F 477.00 kWh \$142.70; OR-1113 5B 506.00 kWh \$150.43; OR-1116 5C 256.00 kWh \$83.81; OR-1118 5D 153.00 kWh \$46.30; OR-1119 5E 397.00 kWh \$121.38; OR-1124 5F 335.00 kWh \$104.86; OR-1125 6A 433.00 kWh \$130.98; OR-1126 6B 439.00 kWh \$132.57; OR-1129 6C 565.00 kWh \$166.13; OR-1132 6E 488.00 kWh \$145.64; OR-1133 6F 431.00 kWh \$130.44; OR-1138 7A 499.00 kWh \$148.57; OR-1141 7B 192.61 kWh \$66.92; OR-1146 7C 289.00 kWh \$92.60; OR-1153 7E 334.00 kWh \$104.60; OR-1157 7F 518.00 kWh \$153.62; OR-1163 8A 605.00 kWh \$177.94; OR-1167 8B 217.00 kWh \$64.24; OR-1170 8C 420.00 kWh \$127.51; OR-1173 8D 417.00 kWh \$126.71; OR-1177 8E 284.00 kWh \$91.27; OR-1179 8F 328.00 kWh \$102.99; OR-1181 9A 563.00 kWh \$165.62; OR-1184 9B 405.00 kWh \$123.52; OR-1187 9C 437.00 kWh \$132.04; OR-1190 9D 246.00 kWh \$81.14; OR-1192 9E 455.00 kWh \$136.84; OR-1195 9F 237.00 kWh \$78.75; OR-1200 Store 1 27,682.40 kWh \$7,248.12; OR-1202 Kiosk 1,669.00 kWh \$448.68; OR-1205 Store 2 11,654.40 kWh \$3,607.61; OR-1208 3C 308.00 kWh \$97.66; OR-1211 7D 462.00 kWh \$138.70; OR-1213 4B 256.00 kWh \$83.81; OR-1215 6D 178.00 kWh \$63.03; OR-1218 5A 313.00 kWh \$99.00; OR-1220 3B 287.00 kWh \$87.43; OR-1221 5D 208.00 kWh \$65.52. Bakery June: energy \$4,425.02, demand \$2,750.41, customer \$72.69. Store 2: \$1,863.44, \$1,671.48, \$72.69. The June cycle has 31 days, 10 at the old prices and 21 at Sheet 16. From May 20 the 8B meter is billed to the 8A account with one customer charge. 2D is billed to the owner from May 22. 9F passed 99999 (99871 to 00108 is 237 kWh). 7B is spread evenly over April 5 to June 5 (379 kWh over 61 days), so June is 192.61 kWh. QUESTION 6: accounted for = 59,366.41 billed + 15,232.40 house + 1,927 laundry = 76,525.81. Con Edison: (19137.68 - 19039.49) x 800 = 78,552. SIZE: the 19 buildings have 2,764 apartment, 137 small shop, 92 demand and 83 house meters, 3,076 in all. x 96 x 365 = 107.8 million rows a year, 647 million in six years. A lean row is 16 to 20 bytes of data and overhead at the very least, about 25 as normally stored, so 10 to 16 GB before indexes and more with them. Small meters behind demand customers total about 30 (9+2+1+1+4+5+1+6, plus the newsstand). 122 meters for six years is about 26 million rows, 0.6 GB. 15-minute data for the other 2,954 for 18 months is about 155 million rows, 3.9 GB; for 13 months about 2.8 GB. Daily readings for all meters for six years are about 6.7 million rows, 0.2 GB. Total about 4 to 5 GB. ACCEPTABLE ALTERNATIVES: any online period from about 12 to 24 months for ordinary meters if the sum fits. Compressed export files kept on the server's disk outside the database are a good way to meet Floyd's wish. Page or columnstore compression is available in 2019 Express and may be proposed with a worked estimate. Any table and column names. More than a dozen tables is fine if explained. House meters may be given an account with no bill. Treating the date learned for field facts as the Friday written up is fine. Differences of a cent or two from rounding are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The repeated hour. Clocks went back on November 2, 2025, so the November interval file has the times 01:00 to 01:45 twice, with different Seq numbers. No file says so. Adding rows by clock time gives 145.5 kW, the billed figure. Dropping repeated times gives 74.8, the customer's figure. The real peak, 82.5 kW, is in the second 1:00 to 1:30. The files also hold true repeats (same Seq), 4 per meter per file, which must be dropped. A professional keys on meter and Seq, or on UTC.
- Crossed wires at 6C and 6D. The field log entries of January 23 and May 29 together show the two meters fed each other's apartments from January 22 to May 29. The 6D tenant changed on March 20, and the reading taken that day was on the meter then feeding 6C. The real 6D meter has no reading that day, so its March 5 to April 5 usage is split by days (Terms 2). The price revision applies on top.
- Server limit against wishes. Brenda and Floyd want all 15-minute data for six years. Yolanda will not buy software. Floyd's sheet names SQL Server 2019 Express and shows plenty of disk, but that edition stops at 10 GB per database, which no file says. Something has to give. The contract only requires what is needed to work out each bill again.
- Small meters behind demand customers. They look like ordinary low-use meters, but their 15-minute data is needed to work out the demand of the customer they sit behind. The riser sheet, Terms 5 and 6 and the remarks in the buildings list have to be read together. The link is dated: the kiosk moved on May 19.
- Two kinds of date. Roger and James need the bill as sent; Brenda wants a corrected reprint. The design needs the date a fact was true and the date it was learned, with corrections as new rows and as separate bill lines. Brenda gets a corrected statement, not a changed bill.
- What identifies a meter. Terry wants the serial number as the key, but 30417722 belongs to a Dolan and a Trivolt, and the Dolan moved from 2F to 7E. Store 2's multiplier changed with no change of meter. The 5D swap is in the log under May 22 with no day given; the portal shows May 15, and the May 18 reading of 38 proves the new meter was in by then.
- When an account ends. Closed is the day the deposit was returned, not the end of service, and is blank for 2D though the tenant left May 22. The final reading sets the end. 3B would otherwise overlap and 2D would be billed to the wrong party.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Question 2: corrected November 2025 bakery bill | 27,828.8 kWh, 82.5 kW, energy \$4,146.49, demand \$2,574.00, customer \$68.00, total \$6,788.49 (billed \$8,754.09, so a credit of \$1,965.60). Allow 10 cents. |
| c2 | 5 | The reply to Billy rejects both 145.5 and 74.8 kW and explains why | A sendable letter. Says the clocks went back on November 2, so 1 to 2 a.m. happened twice and the two hours were added together. Says the busy night was real, so it cannot be thrown out. Gives 82.5 kW and the \$1,965.60 credit, not \$2,205.84. |
| c3 | 10 | Question 5: June run totals by class match | Total \$16,929.48 on 59,366.41 kWh. Class A \$5,625.07 (18,360.61 kWh), B \$448.68 (1,669 kWh), C \$10,855.73 (39,336.8 kWh). Allow \$1 on each. Corrections to old bills are not mixed in. |
| c4 | 6 | June demand for the bakery and for Store 2 | Bakery 80.3 kW and Store 2 48.8 kW. The kiosk comes off the bakery only before 6:00 on May 19. Store 2 uses multiplier 20 before the May 21 change and 40 after. |
| c5 | 10 | Crossed wires: the change on each of the three 6C and 6D accounts | Usage swapped from January 22 to May 29, not from the day it was found. OR-1129 (6C) owes \$318.54. OR-1130 (first 6D tenant) is credited \$198.14. OR-1215 (second 6D tenant) is credited \$127.18. Allow 10 cents each. April is split 15 and 16 days between the two 6D tenants. |
| c6 | 8 | Question 4: corrections sorted into June bills, checks and waiting | Net of all bills -\$2,383.32. On June bills: -\$2,472.87. Checks to accounts with no June bill: -\$228.99 (OR-1089 \$26.73, OR-1107 \$3.03, OR-1130 \$198.14, OR-1147 \$1.09). Waiting for James Henderson: OR-1129, +\$318.54. Allow \$1. |
| c7 | 4 | Corrections for the misread at 4B and the estimate at 7B | 4B: first tenant's March bill -\$26.37, second tenant's April bill +\$23.13. 7B: May bill -\$55.41. Allow 10 cents. |
| c8 | 5 | Question 6: kWh seen, accounted for and missing in June | Con Edison meter 78,552 kWh. Ours 76,525.8 kWh. Missing 2,026.2 kWh, 2.58% (2.6% is fine). The kiosk's 759 kWh before May 19 is counted once, inside bakery meter B2. |
| c9 | 8 | Sizing shows full 15-minute data will not fit the server's database limit | Works from about 3,076 meters, about 35,040 rows each a year, about 108 million rows a year and 647 million over six years. Turns rows into gigabytes (about 10 to 30) and states the 10 GB per-database limit of SQL Server 2019 Express. Concludes it does not fit uncompressed. |
| c10 | 8 | What is kept keeps every demand bill re-workable for six years and fits | 15-minute data is kept six years for every demand meter AND for small meters connected behind one, such as the kiosk, about 122 meters. Other meters get a shorter 15-minute period, then daily or monthly readings. Gives the new size, under 10 GB with room, and says what Brenda and Floyd do not get. Keeping everything is fine if a worked compression estimate leaves clear room. |
| c11 | 8 | ormonde.db keeps meter, place, apartment served and multiplier as separate dated facts | In the loaded tables: serial 30417722 is two meters (Dolan and Trivolt). The Dolan sits at 2F to December 11 and at 7E from February 17. Store 2's one meter has multiplier 20 then 40. 6C and 6D show the crossing with dates. The kiosk has a dated link to the bakery that ends May 19. |
| c12 | 8 | Facts carry the date learned, so the 6D March bill comes out both ways | Readings, prices and wiring hold both when true and when learned, and old versions stay. Question 3 comes from stored rows: \$159.15 (542 kWh at \$0.2655) as sent, \$55.09 (155 kWh at \$0.2570) now. Changes listed: price revision learned March 18; crossed wires learned May 27 (May 29 is accepted). |
| c13 | 6 | schema.sql itself blocks overlaps, changed bills and lost intervals | All three are in the code. (1) Triggers or equal refuse overlapping dates for one meter, place or account; a plain UNIQUE on start date does not. (2) Triggers refuse UPDATE and DELETE on sent bills. (3) Intervals are unique by meter plus Seq or true (UTC) time, not clock time; the database holds 23,824 intervals. |
| c14 | 5 | Page one and the diagram can be used by Yolanda and Terry without help | Page one lists real decisions, each with a recommendation, including what 15-minute data to give up and 6C's \$318.54 waiting on James Henderson. The diagram is legible at page size, shows how tables connect, and uses words Terry uses (meter, place, apartment). |

Fatal mistakes:

- schema.sql does not run in SQLite, or ormonde.db is missing, empty or cannot be opened.
- The design keeps only today's meter, tenant and price for each apartment, so past bills cannot be worked out again.
- Sent bills are overwritten with corrected figures, so the bill the tenant received is lost.
- The bakery is told that 145.5 kW was right.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
