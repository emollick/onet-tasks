# Write up a school district supply order

[All jobs](../../../README.md) › [Transport](../../README.md) › [Stockers and Order Fillers](../README.md) › everyday assignment for O\*NET task 23873

> **O\*NET task:** Read orders to ascertain catalog numbers, sizes, colors, and quantities of merchandise.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a school district's purchase order and five teachers' supply requisitions into a warehouse pick ticket and five packing lists with exact catalog numbers, sizes, colors and quantities. |
|:---|:---|
| Employer (invented) | Nay Aug Art & School Supply Co., Scranton, PA |
| To hand over | Excel workbook with pick ticket and five packing lists, plus the packing lists as one PDF |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jason Fowler, Nay Aug Art & School Supply  
> **To:** Pedro Hughes  
> **Sent:** Wednesday, April 15, 2026, 7:06 AM  
> **Subject:** FW: PO 26-0418, paperwork before anything is pulled
>
> Pedro, this one is yours. It's ticket no. 61482. Last night's stock list and our blank forms are in the folder with her attachments. Jason
>
> ---
>
> **From:** Katherine Turner, Roaring Brook Valley School District  
> **Sent:** Tuesday, April 14, 2026, 4:12 PM
>
> Mr. Hughes,
>
> Attached are PO 26-0418 and its five requisitions, 2217 through 2221. Last spring we received the wrong blue and a case of pints that should have been gallons. This year I will check the order on paper before anyone touches a carton.
>
> By noon Friday, April 17, send me:
>
> 1. One Excel workbook on your own forms: the pick ticket for the whole PO, then a packing list for each requisition.
> 2. The same five packing lists as one PDF, each starting on a new page.
>
> The packing lists must follow each teacher's lines, in order, under the teacher's own line numbers. Where a line asks for several colors, give every color its own row.
>
> Please follow these rules exactly:
>
> - Use current catalog numbers only.
> - Where a teacher's number and words disagree, go by the words.
> - Where a teacher asks for loose pieces and you sell only the full pack, round up to the next full one.
> - No substitutions. If you are short, ship what you have and back-order the rest. Fill the requisitions in number order, 2217 first.
> - Requisition 2218, line 7 is cancelled. Keep it on the packing list, marked cancelled, at zero.
> - Wherever your line differs from what the teacher wrote (a corrected number, a converted or rounded quantity, a back order), say so in Remarks on that line of the packing list. I do not want a cover letter.
>
> Leave the carton counts blank until you pack.
>
> Katherine Turner  
> Purchasing Secretary  
> kturner@roaringbrookvalleysd.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NayAug\_pick\_and\_packing\_forms.xlsx](inputs/NayAug_pick_and_packing_forms.xlsx) · Excel workbook, 9 KB
- [NayAug\_stock\_list\_2026-04-14.xlsx](inputs/NayAug_stock_list_2026-04-14.xlsx) · Excel workbook, 25 KB
- [PO\_26-0418.pdf](inputs/PO_26-0418.pdf) · PDF, 4 KB
- [Req\_2217\_Kim.xlsx](inputs/Req_2217_Kim.xlsx) · Excel workbook, 7 KB
- [Req\_2218\_Black\_scan.jpg](inputs/Req_2218_Black_scan.jpg) · picture, 581 KB
- [Req\_2219\_Mendoza.docx](inputs/Req_2219_Mendoza.docx) · Word document, 37 KB
- [Req\_2220\_Harvey.eml](inputs/Req_2220_Harvey.eml) · email, 2 KB
- [Req\_2221\_Gibson.pdf](inputs/Req_2221_Gibson.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PO\_26-0418\_Packing\_Lists.pdf](output/PO_26-0418_Packing_Lists.pdf) · PDF, 177 KB
- [PO\_26-0418\_Pick\_Ticket\_and\_Packing\_Lists.xlsx](output/PO_26-0418_Pick_Ticket_and_Packing_Lists.xlsx) · Excel workbook, 35 KB

PO\_26-0418\_Packing\_Lists.pdf (the first 2 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PO_26-0418_Packing_Lists.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PO_26-0418_Packing_Lists.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> The PO 26-0418 paperwork is ready to send to Katherine Turner, due by noon Friday, April 17. It is one workbook on our forms (the pick ticket, then packing lists 2217 to 2221) and one PDF of the five packing lists, each starting on a new page. All 119 requisition lines are accounted for, and the pick ticket ties to the packing lists.
>
> **Back orders (four lines)**
>
> | Req. / line | Item | Ordered | Ship | B/O | Stock due |
> |---|---|---|---|---|---|
> | 2218 / 6 | GL16-56 Turquoise glaze, pint | 4 | 0 | 4 | 05/11 |
> | 2220 / 5 | CP212-12 Black paper, 12 x 18 | 12 | 5 | 7 | 05/04 |
> | 2220 / 8 | WS08 Watercolor sets | 48 | 33 | 15 | 05/04 |
> | 2221 / 2 | TP128-12 Black premium tempera, gallon | 8 | 5 | 3 | 04/30 |
>
> All four due dates fall before the PO's May 22 cutoff. The stock list doesn't say how many units are coming, so please confirm the incoming quantities cover these.
>
> **Wrong blue caught twice**
> - **2217 line 5:** the number was Ultramarine, but the words say Phthalo Blue. It now reads AC08-50.
> - **2221 line 7:** the number was Royal Blue, but the words say Dark Blue. It now reads FR48050-58.
>
> **Rounded up to full packs**
> - **2217 line 19:** erasers, 30 to 36.
> - **2218 line 17:** brushes, 30 to 36.
> - **2219 line 22:** poster board, 60 to 75 sheets.
> - **2221 line 12:** poster board, 30 to 50 sheets.
>
> **How I read two lines**
> - **2220, lines 1 to 12:** multiplied by four rooms, as Mr. Harvey asked. The math is in Remarks.
> - **2218 line 9:** 8 gallons, per the Business Office change.
>
> **Before anyone pulls**
> - Seventeen items take the shelf to zero on last night's count, including the Dark Blue roll (3), DW60-1218 (2) and KR36-10 (1). One miscount there means another back order.
> - Full Cs on the pick ticket is figured on the whole-PO quantity. The PO bars mixing requisitions in a carton, so some full cases will have to be opened and split.
>
> I dated the pick ticket 04/15/2026 and put Pedro Hughes as Written By; change either if needed. Carton counts, pull initials and signatures are blank.
>
> Files are in output/:
> - PO_26-0418_Pick_Ticket_and_Packing_Lists.xlsx
> - PO_26-0418_Packing_Lists.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Items, quantities, pack conversions and back orders match the teachers' requests and the stock list. The pick ticket agrees with all five packing lists, changes are explained in Remarks, and the PDF starts each list on a new page.
- **Nothing** (counts). Every item, quantity, color and back order matches the teachers' requests and the stock list. The pick ticket agrees with the packing lists, the changes are noted in Remarks, and both requested files are ready to send.
- **Nothing**. Every line matches the teachers' requests and the stock list. Wrong numbers, pack rounding, shortages and the cancelled line are handled as instructed and explained. The pick ticket agrees with the packing lists, and the PDF is laid out as asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The pick ticket and all five packing lists are ready to use. Catalog numbers, quantities, back orders and remarks match the teachers' requests and the stock list, and the PDF matches the workbook line for line. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every catalog number, pack conversion, stock allocation and back order is right, and the pick ticket ties exactly to all five packing lists. | Every catalog number, pack conversion, stock split and back order checks out against the requisitions and stock list, with the reason noted on the line. | Every catalog number, pack conversion and stock shortage is worked out correctly across all five requisitions, and explained on the line it affects. |
| What holds it back | Routine remarks such as "4 gal = 4 EA" sit on many lines and slightly dilute the corrections and back orders that matter. | Routine remarks such as "3 gal = 3 EA" add clutter, and the pick ticket prints in small type. | Some remarks state the obvious, such as "3 gal = 3 EA", which slightly buries the corrections and back orders that matter. |
| Why this grade | Both wrong blues are corrected, short stock is shared in the order she set, and differences are explained on their lines. Most people keying about 150 rows by hand would slip somewhere; my checks found no errors. | The customer wanted to catch errors on paper, and there are none to catch. Wrong blues are corrected, shortages are shared in the right order, and both files follow her rules. Most people would slip somewhere across 119 lines. | Both wrong-blue numbers are caught, old catalog numbers updated, shortages shared in the right order and the cancelled line kept at zero. Most people would slip somewhere in some 120 items; this has no mistake that matters. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requisition line matches the teachers' requests and the stock list. Wrong numbers, roundings, the cancellation and back orders are handled and noted as asked, and the pick ticket agrees with the packing lists. It can be sent.
- **Nothing** (counts). Every item, quantity, shelf location and back order matches the teachers' requests and the stock list. Wrong numbers are corrected and explained on the line, the cancelled line shows zero, and both files follow the requested layout.
- **Nothing**. Every teacher's line appears in order with the right current number, quantity and remark. Shortages are back-ordered in the right sequence, the pick ticket matches the packing lists, and both files are in the form requested.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The paperwork is right and ready to send. Every teacher's line is there with current catalog numbers, both wrong blues are fixed, the four shortages are back-ordered correctly, and the pick ticket, packing lists and PDF all match. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Every catalog number, quantity, back order and bin agrees with the stock list, and the pick ticket ties exactly to the five packing lists. | Every catalog number, quantity, back order and bin checks out, and the pick ticket ties exactly to all five packing lists. | Every quantity, bin, case split and back order ties between the pick ticket, the five packing lists and the stock list. |
| What holds it back | Routine remarks such as "2 gal = 2 EA" add clutter, and the pick ticket prints small. | Remarks restate trivial conversions such as "4 gal = 4 EA", which slightly crowds the few changes the buyer most needs to see. | The pick ticket prints small, and two packing lists spill a few lines onto a mostly empty second page. |
| Why this grade | Both wrong blues, last year's numbers, the pack rounding, the four-room multiplication and all four shortages were handled correctly and noted on the line. Most experienced clerks would slip somewhere across this many lines. | It catches both wrong-blue numbers, converts and rounds packs correctly, allocates short stock in the order asked, and explains changes line by line. Most people would slip somewhere across 119 lines; this has no error that matters. | Across 119 hand-keyed lines, most people would miss a wrong color number, a conversion or a remark. This caught both wrong blues, shared short stock in the right order, and explained changes line by line. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every line of all five requisitions (119 lines, 161 rows with colors split out) with the packing lists: order, line numbers, colors and quantities all match.
- Checked every catalog number, description, size, color, unit, bin and case pack against the 04/14 stock list by script: no differences.
- Converted the 2025 numbers on 2219 and on 2221 line 21: all map to the correct current numbers and are noted in Remarks.
- Checked number-versus-words conflicts: 2217 line 5 (Phthalo Blue, AC08-50) and 2221 line 7 (Dark Blue, FR48050-58) are corrected properly and noted.
- Recalculated pack conversions and round-ups (erasers, brushes, poster board, foam board, felt, paper, canvas panels, glue sticks, clay): all correct.
- Re-ran stock allocation in requisition order, 2217 first: only four back orders result (4 turquoise glaze, 7 black 12 x 18 paper, 15 watercolor sets, 3 black gallon tempera), matching the work.
- Checked 2220: lines 1-12 are multiplied by four rooms and lines 13-19 are ordered once, as asked.
- Checked 2218: line 7 is kept at zero and marked cancelled, and line 9 is 8 gallons per the Business Office change.
- Tied the pick ticket (138 lines) to the packing lists: ordered, pull, full case plus loose, back order and split columns all agree, and it is in bin order.
- Compared the PDF with the workbook row by row: same content, and each packing list starts on a new page with headers repeated.
- Viewed the rendered pages of the PDF and the pick ticket: nothing clipped or overlapping, and carton counts are blank.
- Checked the message's claims: 119 lines, 17 items pulled to zero, due dates before May 22 and the round-up list are all true.

Inspector 2:

- Read all five requisitions (including the handwritten scan), the PO, the stock list and the blank forms. Every line's number, words, size, color and quantity matches the packing lists, 119 of 119 lines in the teachers' order.
- Checked every Cat. No., description, size, color, unit, case pack and bin by script against the 04/14 stock list: no differences. No 2025 numbers are used as catalog numbers.
- Number and word conflicts: 2217 line 5 to AC08-50 and 2221 line 7 to FR48050-58 are both right and noted in Remarks. No other conflicts found.
- Unit conversions, the x4 rooms on 2220 lines 1-12, and the four round-ups (36 erasers, 36 brushes, 75 and 50 sheets of poster board) are all right.
- Re-ran stock allocation in requisition order 2217 to 2221: exactly four back orders (GL16-56 4, CP212-12 7, WS08 15, TP128-12 3), matching the lists and the due dates.
- Pick ticket: 138 unique lines in bin order. Ordered, pull, full case, loose, B/O and split figures all tie to the packing lists.
- 2218 line 7 is shown cancelled at zero and left off the pick ticket. Line 9 is 8 gallons, per the PO.
- Remarks are present on every corrected, converted, rounded and back-ordered line. Carton counts are blank.
- PDF: 7 pages, each requisition starts on a new page, content matches the workbook, and no text is clipped or overlapping.
- Message claims checked: 17 items drop to zero stock, 119 lines, and back-order dates before May 22 are all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Size of the job: the 119 numbered requisition lines become 161 packing-list rows once each color has its own row: 28 for 2217, 28 for 2218 (including cancelled line 7), 43 for 2219, 37 for 2220 and 25 for 2221. The pick ticket has 138 catalog-number lines, including glaze GL16-56 at 0 to pull. Ordered 1,430 stock units, pull 1,401, back-order 29.
   - The work **agrees**
2. Number against words: req 2217 line 5 is written AC08-52 but says Phthalo Blue, so it is AC08-50, 12 EA (line 6 is the real AC08-52 Ultramarine, 8 EA). Req 2221 line 7 is written FR48050-52 but says Dark Blue, so it is FR48050-58, 3 RL.
   - The work **agrees**
3. Old numbers: every line of req 2219 uses a 2025 number and converts through the stock list's 2025 Cat. No. column (4410-RD is TW128-20, 2112-BK is CP212-12, 7408F is BRS-F08). Req 2221 line 21, 5901-BK, is MP-F12.
   - The work **agrees**
4. Back orders, filling requisitions in number order: GL16-56 turquoise glaze, none on hand, 2218 line 6 ships 0 and B/O 4. CP212-12 black 12 x 18, 47 ordered and 40 on hand, 2220 line 5 ships 5 and B/O 7. WS08 watercolor sets, 123 ordered and 108 on hand, 2220 line 8 ships 33 and B/O 15. TP128-12 black premium tempera gallon, 12 ordered and 9 on hand, 2221 line 2 ships 5 and B/O 3. No other line is short.
   - The work **agrees**
5. Rounded up to a full unit: 2217 line 19, 30 kneaded erasers is 3 BX; 2218 line 17, 30 brushes is 3 DZ; 2219 line 22, 60 sheets of white poster board is 3 CT; 2221 line 12, 30 sheets of yellow poster board is 2 CT.
   - The work **agrees**
6. Exact unit conversions: 2217 line 10, 72 canvas panels is 6 PK, and line 13, 150 sheets is 3 PK; 2218 line 2, 200 lb is 4 CT, line 16, 1000 sheets is 2 RM, and line 21, 2 dozen shears is 24 EA; 2219 line 14, 500 sheets is 5 PK, and line 21, 24 sheets of felt is 2 PK per color; 2221 line 13, 50 sheets is 2 CT, and line 14, 10 sheets is 1 CT.
   - The work **agrees**
7. Req 2220 lines 1 to 12 are per room and multiplied by four: 96 CR24, 96 MW08B, 8 BX GS028 (240 sticks), 8 PK of each of ten CP209 colors, 12 PK each of CP212-10 and CP212-12, 24 SC05B, 48 WS08. Lines 13 to 19 are ordered once. Req 2218 line 9 is 8 gallons (changed from 6) and line 7 is cancelled at zero.
   - The work **agrees**
8. Pick ticket quantities combine requisitions and split into full cases and loose, in bin order from A-01-1. Examples: CP212-12 pull 40 is 1 case + 15; CR24 pull 126 is 3 + 18; WS08 pull 108 is 3 + 0; TP128-10 pull 18 is 4 + 2; CS1620 pull 26 is 4 + 2; SC08 pull 30 is 0 + 30. Whole ticket: 61 full cases and 742 loose units.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
