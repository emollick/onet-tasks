# Order tooling for six scheduled jobs

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 24013

> **O\*NET task:** Order tooling for jobs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which cutting tools six machining jobs need beyond crib stock, then complete the supplier's order form and a worksheet showing each quantity. |
|:---|:---|
| Employer (invented) | Curtis Bay Change Parts, Inc., Baltimore, MD |
| To hand over | Completed supplier order form and quantity worksheet, both Excel |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Henry, Curtis Bay Change Parts  
> **To:** Ruben Lawrence  
> **Date:** Tue, Nov 17, 2026, 9:12 AM  
> **Subject:** FW: Your order for Thursday's truck
>
> Ruben, this one is yours. Cover the six jobs marked "Needs tooling" plus anything Linthicum sells us that is under min. The schedule, tool sheets, Bernice's count and our crib rules are in the folder with Alexis's two files. Use PO 26-1101, dated 11/18.
>
> I need two Excel files: her form, filled in and ready for my signature, and a worksheet for me showing how you got each quantity. Put every item the six jobs use on the worksheet, including the ones we don't need to buy.
>
> Diana
>
> ---
>
> **From:** Alexis Rojas <arojas@linthicumcarbide.com>  
> **To:** Diana Henry <dhenry@curtisbaychangeparts.com>  
> **Date:** Tue, Nov 17, 2026, 8:31 AM  
> **Subject:** Your order for Thursday's truck
>
> Diana,
>
> Attached are your current price and availability list and our order form, OF-3. I need your complete order by 2:00 PM Wednesday, November 18. Orders that arrive at 2:05 go on the Tuesday truck, and I will not make exceptions this close to the holiday.
>
> Three lines on your last order were sent back. To avoid that this time:
>
> - Use the form. I will not enter orders from an email, a PDF or a marked-up quote.
> - One line per EDP. Quantities are in sell units. If you want 20 inserts in packs of 10, the quantity is 2.
> - EDP, description, unit and net price must match the list exactly.
> - No discontinued numbers. If you are replacing your usual item, say so in the line note.
> - Every line needs a need-by date, a ship code and a job reference. "ASAP" is not a date.
>
> A line that does not meet these will be dropped and the rest will ship without it.
>
> Alexis Rojas  
> Inside Sales, Linthicum Carbide & Supply Co.  
> 410-555-0142

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crib\_Count\_2026-11-13.xlsx](inputs/Crib_Count_2026-11-13.xlsx) · Excel workbook, 10 KB
- [LCS\_Order\_Form\_OF-3.xlsx](inputs/LCS_Order_Form_OF-3.xlsx) · Excel workbook, 10 KB
- [LCS\_Price\_Availability\_20417\_2026-11-17.xlsx](inputs/LCS_Price_Availability_20417_2026-11-17.xlsx) · Excel workbook, 17 KB
- [Shop\_Schedule\_2026-11-16.xlsx](inputs/Shop_Schedule_2026-11-16.xlsx) · Excel workbook, 7 KB
- [Tool\_Sheets\_6\_Jobs.pdf](inputs/Tool_Sheets_6_Jobs.pdf) · PDF, 16 KB
- [Tooling\_and\_Crib\_Rules\_Rev7.docx](inputs/Tooling_and_Crib_Rules_Rev7.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LCS\_Order\_Form\_OF-3\_PO\_26-1101.xlsx](output/LCS_Order_Form_OF-3_PO_26-1101.xlsx) · Excel workbook, 12 KB
- [Quantity\_Worksheet\_PO\_26-1101.xlsx](output/Quantity_Worksheet_PO_26-1101.xlsx) · Excel workbook, 43 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The Linthicum order on PO 26-1101 is ready for you to sign. It has 31 lines and comes to \$4,080.92: \$4,037.42 in tooling plus \$43.50 freight on three factory-direct lines. Every line can arrive by its need-by date.
>
> **Before it goes out:** I left "Authorized by" (cell I8) blank for you. Alexis needs the Excel form by 2:00 PM Wednesday. If it misses Thursday's truck, the next one is Tuesday 11/24. That is the day 26-1421 starts, and we have none of its 3/8 ball end mills.
>
> **Three lines replace our usual number, each noted on the form:**
>
> | Crib no. | Usual EDP | Ordered | Reason |
> |---|---|---|---|
> | EM-5004CR | 41222 | TM-2254 | None in stock; factory date is 12/14 and we need it 11/30 |
> | RB-2501 | VR-1130 | TM-7025 | Only 2 of 6 in stock; factory date is 12/03 and we need it 11/19 |
> | TP-2520S | BI 61834 | BI 61884 | Discontinued; this is the replacement Linthicum lists |
>
> **Factory-direct lines:** these are the 12 UN thread inserts, the 1/4 ball end mills and the 3/4 cutter body. The thread inserts are the tightest, due 11/23 against an 11/24 need-by.
>
> **Stock only:** three lines just bring bins back to min: 1/8 end mills, DNMG inserts and 1/2 ER32 collets.
>
> **Nothing to buy:** seven items the jobs use are already covered. Two of those, the #7 drills and VNMG inserts, stay at min only if PO 26-1088 arrives Thursday as confirmed.
>
> **Please check:**
> - **Bernice's count is from Friday.** If the running jobs have broken or pulled anything since, beyond what she marked held, tell me before this goes out.
> - **The two 1/2 collets should be on Thursday's truck.** The rules give them a 12/04 stock date, but only two good ones are left, and 26-1418 and 26-1421 each call for two on the router. Linthicum has them in stock, so please ask Alexis not to hold them.
> - **Several small collet sizes have no bin on the count.** The tool sheets say there is none to buy, so I didn't order any. Someone should check the drawer before Monday.
>
> The worksheet's first tab shows how I got each quantity, and the other tabs show the detail behind it.
>
> Files are in output/:
> - LCS_Order_Form_OF-3_PO_26-1101.xlsx
> - Quantity_Worksheet_PO_26-1101.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 31 order lines match the supplier's list, and the quantities, dates and substitutes follow the shop's rules. The form only needs a signature. The loose collet note is a side comment; the collet line itself is correct.
- **Nothing** (counts). All 31 order lines match the supplier's list, quantities and dates follow the shop's rules, and the form only awaits Diana's signature. The collet remark is a side note; correcting it would not change the order.
- **Nothing**. All 31 order lines match the supplier's list, and the quantities, dates and substitutes follow the shop's rules. The form only needs a signature. The loose collet note is a side comment that changes nothing on the order.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A worksheet note says two 1/2-inch collets (tool grips) on order will cover two overlapping router jobs. They are not requested until 12/04, after the overlap ends. The note should say so; the two on hand cover only one job at a time. *(reasoning or advice)*

The verdict: The order form is ready to sign: all 31 lines, quantities, prices, dates and the \$4,080.92 total check out, and the worksheet shows how each was reached. One worksheet note wrongly implies two collets will arrive in time for overlapping jobs.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All 31 order lines have the right quantity, price, date and ship code, so the supplier should have no reason to drop any. | All 31 order lines have the right number, quantity, price, date and ship code, with every quantity traceable back to the tool sheets. | All 31 order lines have the right part, quantity, price, date and ship code, including correct swaps for late and discontinued tools. |
| What holds it back | A worksheet note wrongly suggests two collets due 12/04 will help with router jobs that overlap before then. | A holder note says the two collets on order cover overlapping router jobs, but they are not due until after the overlap ends. | The collet note implies the two on order help the overlapping router jobs, though they are not requested until after that overlap. |
| Why this grade | I reworked the tool quantities and checked every line against the price list; all matched. It handles the cancelled order, held tools, discontinued tap and late stock correctly. Most professionals would slip on at least one line. | The form can be signed and sent as is. It avoids the traps: cancelled delivery, discontinued tap, late stock, held tools and pack sizes. Most experienced people would miss at least one. The only slip is a side note. | The order form can be signed and sent as is, and the supplier should reject nothing. The worksheet traces every quantity and covers items not bought. Most professionals would slip on at least one line here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 31 order lines match the supplier's list on item, price and shipping. Quantities and dates follow the shop's rules, the replacements are sound, and the worksheet shows every step. It only needs the manager's signature.
- **Nothing** (counts). The quantities follow the shop's rules, and all 31 lines match the supplier's list on number, description, unit, price and shipping. Substitutes are valid and noted. Only Diana's signature is missing, as she asked.
- **Nothing**. Every order line matches the supplier's list on number, price, pack and stock. Quantities and dates follow the shop's rules, substitutes are noted, and the worksheet explains each figure. It only needs Diana's signature, as she asked.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The order form is ready to sign: all 31 lines match the supplier's list, and the quantities, dates, substitutions and \$4,080.92 total follow the shop's rules. The worksheet shows how each quantity was reached, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | All 31 order lines have the right quantity, part number, price, date and ship code, and each traces back to the tool sheets and crib rules. | Every quantity, substitute, price break, ship code and need-by date follows the shop's rules and the supplier's list, with the working fully traceable. | All 31 order lines match the supplier's list on number, unit, price, stock and date, with every quantity traceable to tool life and bin minimums. |
| What holds it back | The main worksheet tab is very wide and prints too small to read comfortably on paper. | The worksheet is wide and dense, with small print and several supporting tabs, so a busy manager must work to read it. | The main worksheet tab is very wide with small print, so Diana must zoom or scroll to follow a line across. |
| Why this grade | The order can be signed and sent as is. It avoids the cancelled order, held tools, discontinued tap and late deliveries that commonly trip people up, shows the working clearly, and flags the few real risks. | The order form can be signed as it stands, with no line the supplier would reject. It avoids traps such as cancelled stock, held tools and discontinued numbers, where most experienced people would slip at least once. | The form can be signed and sent as it stands. It handles the cancelled order, held tools, discontinued tap and late stock correctly, where most people would slip on at least one line, and it flags real risks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated tool and insert use for all 47 tool positions on the six sheets from make qty, life table, edges per insert, pockets and spares: every figure matches the Job use sheet
- Netted each bin for on hand, held, open POs (cancelled PO 26-1083 excluded, PO 26-1088 included) and min: all 31 order quantities and the 7 no-buy items match
- Checked every Linthicum bin no job uses against min: only EM-1254, TI-DN43 and ER32-500 are short, and all three are on the order
- Compared EDP, maker, description, unit and net price on all 31 lines with the price list by script: exact matches, with Net 6+ used only where the quantity is 6 or more
- Checked ship codes against local stock, and factory dates against need-by on the three FD lines: all correct and on time
- Recounted need-by dates with the 11/26 and 11/27 closure, and the 12/04 stock date: all correct
- Checked replacements TM-2254, TM-7025 and BI 61884 for diameter, shank, flutes, length of cut, corner, style and coating: all meet the crib rules, and the line notes give the old numbers
- Checked the new tools (43050, 43038, BI 61054, OS-30E12M, OS-41103M, OS-50753) against the tool sheets: all match
- Re-added the order: \$4,037.42 merchandise plus \$43.50 freight comes to \$4,080.92, the same on the form, the worksheet and the message
- Compared the filled form with the blank OF-3: no supplier text or formula changed, header filled in, signature left blank for Diana
- Checked the message's claims on counts, reasons, dates, the PO 26-1088 dependency and the collet overlap against the files: all hold up

Inspector 2:

- Recalculated tool and insert use for all 47 tool lines plus the BUY cutter body (make qty x use, life by material, round up, spares at 3/8 and under, edges per insert, full pocket sets): every job need matches the worksheet.
- Recalculated on hand less held plus open PO, less jobs, against min for every Linthicum bin: the same 31 lines and quantities result, including the three STOCK lines (1/8 end mill, DNMG, 1/2 ER32 collet).
- Checked traps: cancelled PO 26-1083 not counted, 2 held TP-2520P taps excluded, PO 26-1088 drills and VNMG inserts counted in time, TP-1032S covered by its open PO, regrinds used for 26-1430 roughing only. All handled correctly.
- Compared each form line with the price list by code: EDP, mfr, description, sell unit, net (including Net 6+) and LT/FD ship code all match exactly.
- Worked out need-by dates with 11/26 and 11/27 closed: 11/19, 11/20, 11/24, 11/30, 12/03, 12/07 and STOCK 12/04 are all correct, and every line can arrive in time by truck or factory date.
- Checked the substitutes TM-2254, TM-7025 and BI 61884 and the new-tool picks on diameter, shank, flutes, LOC, corner, style, hand and coating: all match, and the replaced numbers are noted on the form.
- Re-added the totals: merchandise 4,037.42 + 3 FD lines at 14.50 = 43.50, total 4,080.92. Form, worksheet and message agree.
- Compared the submitted form with the blank OF-3: layout, formulas, dropdown and instructions are unchanged, header is complete, and Authorized by is left blank for Diana.
- Traced the worksheet formulas and cross-sheet references: lookups point to the right rows and stored values are correct. All items the six jobs use are shown, including the 7 not bought.
- Checked the message's claims (counts, truck dates, substitutes, collets, items dependent on PO 26-1088) against the inputs: all supported.
- Viewed both order form page images and worksheet pages 1, 2 and 8: nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order total: 31 lines, merchandise \$4,037.42, plus 3 factory-direct lines x \$14.50 = \$43.50, no tax, total \$4,080.92. PO 26-1101 dated 11/18/2026, buyer Ruben Lawrence, attention Bernice Pierce, authorization left for Diana Henry to sign.
   - The work **agrees**
2. The 31 lines, as EDP x sell units, by need-by date. 11/19: VR-1150 x 2, VR-1240 x 3, TM-7025 x 6, 44310 x 3, 44120 x 1. 11/20: 43050 x 3, BI 61830 x 7. 11/24: 41010 x 10, 44210 x 1, BI 61012 x 3, OS-10432M x 2, OS-14215M x 1, OS-21030N x 1, BI 61054 x 2, OS-30E12M x 1 (FD). 11/30: 41315 x 10, TM-2254 x 13, 44112 x 2, BI 61020 x 6, BI 61884 x 5, 43038 x 5 (FD). 12/03: 42025 x 3, 42050 x 1, BI 60131 x 1, BI 62313 x 2. 12/07: BI 61026 x 3, OS-41103M x 1, OS-50753 x 1 (FD). 12/04, ref STOCK: 41002 x 3, OS-11431M x 1, ER32-0500 x 2. All others ship LT.
   - The work **agrees**
3. Three replacements, each needing a line note. TM-2254 x 13 at 51.84 for 41222 (none local, factory date 12/14, needed 11/30). TM-7025 x 6 at 20.33 for VR-1130 (2 local, factory date 12/03, needed 11/19). BI 61884 x 5 at 22.90 for BI 61834 (discontinued).
   - The work **agrees**
4. Whole inserts used, from total minutes / life, then edges per insert: CNMG 432 16 edges / 4 = 4; VNMG 331 6 / 4 = 2; CCMT 21.51 5 / 2 = 3; NG 3125 3 / 2 = 2; 16ER 12UN 4 / 3 = 2; single-end part-off 3; SEKT 1204 2 indexes on a 4-edge insert x 4 pockets = 4; APKT 1003 6 indexes / 2 edges x 3 pockets = 9.
   - The work **agrees**
5. Counts are in pieces and inserts sell in packs: CNMG 432 is 4 used + 10 min - 3 on hand = 11 pieces, so quantity 2 (PK10). The other insert lines are 1 pack each.
   - The work **agrees**
6. Items the jobs use that need no purchase: DR-2010 and TI-VN33 (covered by open PO 26-1088), DR-2570, DR-4063, TI-NG31 and TI-SE43. Roughing on 26-1430 uses the 2 EM-5003R regrinds, so only 1 new EM-5003 is ordered.
   - The work **agrees**
7. Crib handling: EM-3755 is ordered at 10 (9 used + 4 min - 3 on hand) because PO 26-1083 was cancelled. TP-2520P is ordered at 7 (7 used + 4 min - 4 available) because 2 of the 6 on hand are held. TP-1032S is below min but not ordered because PO 26-1088 brings 3.
   - The work **agrees**
8. Need-by dates are two shop working days before the first job using the item, with 11/26 and 11/27 closed: 26-1418 11/19, 26-1421 11/20, 26-1424 11/24, 26-1427 11/30, 26-1430 12/03, 26-1433 12/07. Min-only lines are ten working days after 11/18, which is 12/04.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
