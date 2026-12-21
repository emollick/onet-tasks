# Bring an extinguisher service register up to date

[All jobs](../../../README.md) › [Office support](../../README.md) › [First-Line Supervisors of Office and Administrative Support Workers](../README.md) › demanding assignment for O\*NET task 9714

> **O\*NET task:** Maintain records pertaining to inventory, personnel, orders, supplies, or machine maintenance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a customer's fire extinguisher register from a year of service papers, then tell the owner what she can confirm to the customer's insurer. |
|:---|:---|
| Employer (invented) | Comite River Fire Equipment, Inc., Baton Rouge, LA |
| To hand over | Excel register workbook and a one- to two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 22) |
| Left for a person after the AI | **30 minutes**, so 97.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Madison,
>
> Today, Friday 15 May 2026, is my last day, so the Brusly Landing register is yours. It is the one piece of my work I have not finished, and I want it finished properly.
>
> `brusly_register_apr2025.xlsx` was right for what we knew on 30 April 2025. Nothing has been posted to it since. Everything that has happened there between then and today is in the folder: work orders, the April field sheets (sheet 9 got wet, so it is a phone picture), the pull, return and sale tickets, the shop log, the loaner pool, van stock, the licence list and two emails from Robert Hollis. The shop log and van stock cover all our customers, not just Brusly.
>
> I need two things from you, both for Laura Shaw.
>
> **1. The register as it stands today, in Excel.** Save it as `brusly_register_may2026.xlsx`.
>
> - **Current:** one line for every wall number in use, with the unit that is hanging there now and that unit's own history. Keep my columns in my order, then add next internal, next hydro, remove by and status. The Columns sheet says what each one means. Work the due years from NFPA 10 for what each unit actually is.
> - **Retired:** add to it. Delete nothing.
> - **Postings:** new sheet. One line for each change you make: wall number, serial, what it was, what it is now, and the paper it came from. If a paper says something and you did not post it, that gets a line too, with your reason.
>
> **2. A memo to Laura in Word, one page, two at the very most.** Robert wants a list for Brusly's insurer and a line from us confirming every extinguisher is in date. Laura has to answer him by the 29th. Tell her what she can and cannot say, with the count by status, which walls need something done and in what order, and anything she has to decide.
>
> This register is what we show the Fire Marshal. Do not guess. Where you have to make a call, write down why. Where you cannot tell, say so.
>
> Jonathan, Dmitri and Hiroshi are out on jobs all next week and will not be answering questions, so work from the papers.
>
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [brusly\_register\_apr2025.xlsx](inputs/brusly_register_apr2025.xlsx) · Excel workbook, 20 KB
- [field\_sheet\_09\_phone.jpg](inputs/field_sheet_09_phone.jpg) · picture, 227 KB
- [field\_sheets\_apr2026.pdf](inputs/field_sheets_apr2026.pdf) · PDF, 43 KB
- [hollis\_2025-11-18\_lab\_move.eml](inputs/hollis_2025-11-18_lab_move.eml) · email, 1 KB
- [hollis\_2026-05-08\_insurer\_list.eml](inputs/hollis_2026-05-08_insurer_list.eml) · email, 1 KB
- [licences\_and\_approvals.xlsx](inputs/licences_and_approvals.xlsx) · Excel workbook, 6 KB
- [loaner\_pool.xlsx](inputs/loaner_pool.xlsx) · Excel workbook, 7 KB
- [shop\_log\_may25\_may26.csv](inputs/shop_log_may25_may26.csv) · CSV table, 21 KB
- [tickets\_brusly\_apr\_may2026.pdf](inputs/tickets_brusly_apr_may2026.pdf) · PDF, 31 KB
- [van\_stock\_issues\_mar\_may2026.csv](inputs/van_stock_issues_mar_may2026.csv) · CSV table, 3 KB
- [work\_orders\_brusly.csv](inputs/work_orders_brusly.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [brusly\_register\_may2026.xlsx](output/brusly_register_may2026.xlsx) · Excel workbook, 54 KB
- [memo\_laura\_brusly.docx](output/memo_laura_brusly.docx) · Word document, 39 KB

memo\_laura\_brusly.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_laura_brusly.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo_laura_brusly.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> I've finished the register and the two-page memo to Laura. **We can't give Robert the line he wants.** Brusly has 172 wall numbers in use, not 178, because 131 to 136 are closed:
>
> | Status | Walls |
> |---|---|
> | IN DATE | 122 |
> | DUE 26 | 25 |
> | OVERDUE | 18 |
> | REMOVE | 4 |
> | OFF WALL | 3 |
>
> **Wall 034 should not wait for the 29th.** Its CO2 cylinder is logged as passing the November test. The shop's own figures show 11.8% permanent expansion, and the limit is 10%. It is hanging in MCC 2 now.
>
> **Calls I made, each with its reason on Postings:**
> - **Eight CO2 and nitrogen tests not counted.** Our DOT cylinder-testing approval ran out on 31 March, and these were tested after that. Ten cylinders for six other customers and one of our loaners have the same problem. If there is a paper showing we were covered, all eight Brusly walls become IN DATE.
> - **Sixteen six-years and three hydros on Dmitri's sheets not posted.** He drew no collars, labels or powder for Brusly, and there is no ticket or shop record. I took them as due, not done. Only he can confirm.
> - **Wall 040 marked REMOVE.** The plate reads 1983, not 1993, and a dry chemical unit that old should not have gone back up after its 2023 six-year.
>
> Some overdue dates were already past in your April 2025 register: 046, 052, 076, 097, 118, 124, 145 and 163.
>
> **What I could not tell:**
> - Three units are missing: HN-819649, NL-167273 and GX-469241. They are on NOT FOUND lines, not Retired.
> - At 043 and 127 the April sheets read the serials differently from yours. I kept yours until someone reads the plates.
>
> **Before anyone relies on these:**
> - The folder has no copy of NFPA 10, so I worked from its standard intervals as I know them. Someone should check the table on the Columns sheet against the shop copy before the Fire Marshal sees it.
> - The Remarks column mentions our lapsed approval and the 034 test. Laura should read it before the list goes to Robert.
> - The loaner pool sheet is out of date. L-03, L-05, L-08, L-09 and L-11 are on Brusly's walls, and L-05 is itself overdue.
>
> Madison
>
> Files are in output/:
> - brusly_register_may2026.xlsx
> - memo_laura_brusly.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The register shows the right unit, dates and status for each wall, and the memo gives Laura a safe answer and clear priorities. The unlogged loaner swaps and one dropped note change nobody's decision.
- **Nothing** (the middle answer). The register, counts and due dates match the papers, and the memo tells Laura plainly what she can and cannot say. The unlogged temporary loaners and one dropped note change no status, date or action.
- **Nothing**. The wall list matches the papers, the memo's counts add up, and the dangerous unit and lapsed testing approval are caught. The two gaps in the change log alter no date, status or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Add "Not posted" lines to the Postings sheet covering the 26 returned loaners, with wall, loaner number, both tickets and the reason: temporary, collected before 15 May.
- **30 minutes** (counts). Add a "Not posted" line to Postings for each of the 26 loaners, giving wall, serial, drop-off and pick-up tickets, and the reason: temporary, already collected.
- **30 minutes**. Add a "Not posted" line to the Postings sheet for each of the 26 loaners, giving wall, serial, delivery and pickup tickets, and the reason: hung temporarily, since collected.

### Confirmed mistakes

Mistakes that matter:

1. The change log never mentions 26 loaner extinguishers hung in April and collected by mid-May while Brusly's own units were at the shop. Rebecca asked for a line, with a reason, for anything in the papers not posted. The final register is still correct. *(missing)*

Slips that would do no harm:

1. The note 'Sodium chloride agent' on the metal-fire extinguisher was dropped when the unit moved from wall 136 to 144. The change log says the old note was blank. It should have moved with the unit, or its removal been logged. *(missing)*

The verdict: The register's units, due years and status counts are right, and the memo correctly tells Laura she cannot say everything is in date, with a clear order of work. The main gap is a change log that leaves out 26 temporary loaner swaps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the hidden traps, such as the failed cylinder logged as a pass and the lapsed testing approval, and tells Laura what to do. | It catches the failed cylinder logged as a pass, the lapsed testing approval and the unproven six-year exams, and explains each call. | It catches the traps in the papers: the failed cylinder logged as a pass, the lapsed testing approval, and the unproven six-year exams. |
| What holds it back | The change log says nothing about 26 loaners hung in April and since collected, though Rebecca asked for a line on everything not posted. | The change log omits 26 loaner extinguishers hung and collected in April and May, though Rebecca wanted every unposted paper entry explained. | The change log says nothing about 26 loaners hung and collected this spring, though Rebecca asked for a line on anything not posted. |
| Why this grade | The register is right wall by wall, and the memo gives Laura wording she can send, a ranked fix list and clear decisions. Most professionals would miss several buried problems. The loaner gap leaves the final register correct. | The final register is right, and the memo tells Laura plainly what she can say, what to fix first and what to decide. Most professionals would miss at least one buried problem; the log gap changes no result. | The final register is right, and the memo tells Laura what she can say, what to fix first and what to decide. Most professionals would miss some of these traps. The missing loaner lines are a small record-keeping gap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the register from the April 2025 list, 12 field sheets, tickets, work orders and shop log, then compared unit, serial, make, mfg year and last dates on every Current line: all agree
- Recomputed next internal, next hydro, remove by and status for all 172 walls from NFPA 10 intervals: all agree, allowing for the stated REMOVE calls at 031, 034, 040 and 178
- Status counts recount to 122 / 25 / 18 / 4 / 3 = 172, the same in the register, memo and message; 131-136 are correctly closed
- Traced moved units: 057/058 swap, 104/117/122 shuffle, 019 to 149, 136 to 144, 088 to 091, 131/132 crossed at 170/169. All are right
- Checked permanent expansion on every cylinder test in the shop log: only S5266 (wall 034, 11.8%) is over 10%, as stated
- Checked tests under RIN J412 after 3/31/2026: 8 Brusly, 10 for six other customers, 1 loaner. The memo's 19 is right
- Checked van stock against the sheets: Bell's 11 collars match 11 posted six-years; Gonzales drew none, so 16 six-years and 3 hydros have no support. Right
- Retired: the 9 old lines are kept and 5 correct ones added. The two SHOP and three NOT FOUND lines are right
- Memo: two pages, wall lists match the register statuses, Memorial Day date right, PK loaner count right
- Searched Postings for every work order, ticket and loaner number: all work orders are there; T-7731, T-7732 and T-7752 are not

Inspector 2:

- Built the expected end state for every wall from the field sheets, tickets, shop log and work orders, then compared it with Current: all 172 wall numbers, serials and own histories match, including the 057/058 swap, 169/170 as read, 104/117/122 and 019 to 149.
- Recalculated next internal, next hydro, remove by and status by code, with wheeled, foam and Kidde units checked by hand: no differences.
- Recounted the statuses: 122 in date, 25 due 26, 18 overdue, 4 remove, 3 off wall. This matches the memo, the message and the Columns sheet.
- Checked permanent expansion for every CO2 and N2 test in the shop log: only 430544 (wall 034, 11.8%) is over 10%, as the memo says.
- Counted J412 tests done after 31 March 2026: 8 Brusly, 10 for six other customers, plus loaner L-20. The memo's 19 is right.
- Checked Dmitri's April six-years against van stock: no collars, labels or powder were issued to him for Brusly, and 16 walls are affected, as stated. Bell's 11 collars, 26-0411 to 26-0421, tally.
- Compared the old register with the new one by serial: no Retired line was lost and the five new Retired lines are right. One original remark was dropped (FS-770716).
- Searched Postings for every ticket, work order and loaner number: all work orders are covered, but the temporary loaner hangs and pick-ups are not.
- Memo: two pages, readable, wall lists add up to the status counts, and the Memorial Day date is right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Register as at 15 May 2026. 172 walls in use (168 at the start, less 131-136 closed, plus 169-178). COUNT: IN DATE 122; DUE 26 25; OVERDUE 18; REMOVE 4; OFF WALL 3. DUE 26: 022, 027, 028, 032, 036, 062, 066, 089, 102, 103, 106, 109, 111, 113, 114, 116, 120, 125, 126, 128, 137, 142, 157, 160, 168. OVERDUE: 030, 046, 052, 058, 070, 071, 076, 097, 101, 104, 105, 118, 123, 124, 139, 145, 163, 165. REMOVE: 031, 034, 040, 178. OFF WALL: 019, 095, 174. WHY OVERDUE: 030, 139 CO2 last validly tested 2020; 145 CO2 last tested 2019; 046 and 058 Red Line hydro due 2024 and 2025; 052 and 163 nitrogen cylinder due 2024 and 2023; 076 hydro due 2024, recharged July 2025 without it; 097 and 165 foam internal; 101 hydro and internal due 2025; 104 loaner L-05 hydro and internal due 2025; 105 unit from the Addis yard made 2017, no internal exam on record, due 2023; 118 and 124 internal due 2024; 070, 071, 123 not inspected in April 2026, so last annual is April 2025. INTERVALS (NFPA 10). Stored-pressure dry chemical, dry powder (Class D) and Halotron: internal 6 years, hydro 12. Cartridge-operated Red Line and the wheeled shells: internal at each annual, hydro 12. CO2, water and wet chemical: 5 and 5. AFFF foam: internal 3, hydro 5. Nitrogen cylinder on a wheeled unit: 5. Non-rechargeable: thrown away 12 years after manufacture. The internal clock runs from the latest of manufacture, internal exam, full recharge or hydro. The hydro clock runs from the latest of manufacture or hydro. Due dates run to 31 December. RETIRED SHEET: nine old lines kept, five added: Badger 861763 (from 091, 12/2025), Amerex AY-208381 (from 149, 08/2025), Badger 496563 (from 098, 05/2026), Buckeye 13310905 (from 122, 05/2026), Buckeye 59374386 (from 159, 04/2026). Retiring month may be the test date or the scrapping date. BELOW THE WALL LINES: SHOP AE-375918 (from 143), RA-886505 (from 151); NOT FOUND HN-819649 (from 095), NL-167273 (from 105), GX-469241 (from 144). Units in SHOP passed hydro in May 2026 but have not been returned. CROSS-CHECK: 168 units at start + 4 trailers + 1 Addis + 1 new at 159 = 174; less 5 retired = 169 owned: 164 on walls, 2 at shop, 3 not found. Walls: 164 + 5 loaners + 3 empty = 172. April annual tags: 166 hung, which is 172 less 3 empty and 3 not reached. SAME SERIAL, DIFFERENT MAKE: 417702 is both an Amerex at 015 (no 2026 hydro) and a Badger at 130 (hydro 2026). Serial 62280543 is a Buckeye at 008 and also a Kidde belonging to another customer; that Kidde's six-year exam must not be posted to 008. ACCEPTABLE ALTERNATIVES: for CO2, water and wet chemical units the next internal may be shown as equal to the next hydro or as n/a with a note. For Red Line and wheeled units next internal may read annual, 2027 or n/a. Last annual for units returned in May may be 04/2026 or 05/2026. The six units at 027, 028, 032, 066, 089 and 126 may be given a stricter status if the reason is written down; counts then shift by six and should be judged on that basis. A worker may ask for Delta Cylinder's approval to be confirmed while still posting its tests. A worker who leaves 043 and 127 as 'check serial at next visit' is right. FULL REGISTER (wall, make, serial, next internal, next hydro, other due year, status): 001 Badger 574474 int 2029, hyd 2029 IN DATE; 002 Badger 569605 int 2029, hyd 2035 IN DATE; 003 Amerex DD-878820 int 2032, hyd 2032 IN DATE; 004 Amerex HX-807153 int 2031, hyd 2037 IN DATE; 005 Amerex DF-842593 int 2032, hyd 2038 IN DATE; 006 Badger 633686 int 2031, hyd 2037 IN DATE; 007 Badger 304164 int 2032, hyd 2032 IN DATE; 008 Buckeye 62280543 int 2030, hyd 2036 IN DATE; 009 Amerex ZS-248114 int 2029, hyd 2035 IN DATE; 010 Amerex PK-604464 int 2030, hyd 2036 IN DATE; 011 Buckeye 65728661 int 2027, hyd 2027 IN DATE; 012 Badger 788627 int 2031, hyd 2028 IN DATE; 013 Amerex LH-577210 int 2032, hyd 2032 IN DATE; 014 Amerex GB-881363 int 2031, hyd 2031 IN DATE; 015 Amerex 417702 int 2030, hyd 2036 IN DATE; 016 Badger 588408 int 2032, hyd 2032 IN DATE; 017 Buckeye 47368842 int 2027, hyd 2033 IN DATE; 018 Buckeye 33556445 int 2032, hyd 2038 IN DATE; 019 empty OFF WALL; 020 Amerex PA-670981 int 2027, hyd 2027 IN DATE; 021 Buckeye 73830738 int 2032, hyd 2032 IN DATE; 022 Kidde W-5243993 remove by 2026 DUE 26; 023 Amerex WA-495062 int 2028, hyd 2034 IN DATE; 024 Amerex RC-206636 int 2031, hyd 2031 IN DATE; 025 Amerex KW-938385 int 2028, hyd 2034 IN DATE; 026 Amerex CC-141199 int 2029, hyd 2029 IN DATE; 027 Amerex YT-149402 int 2026, hyd 2026 DUE 26; 028 Badger 503356 int 2026, hyd 2026 DUE 26; 029 Amerex RE-680615 int 2031, hyd 2031 IN DATE; 030 Amerex HH-389992 int 2025, hyd 2025 OVERDUE; 031 Badger 969583 int 2027, hyd 2027 REMOVE; 032 Amerex DA-322463 int 2026, hyd 2026 DUE 26; 033 Amerex KA-863279 int 2027, hyd 2027 IN DATE; 034 Badger 430544 int 2025, hyd 2025 REMOVE; 035 Amerex AT-427858 int 2029, hyd 2029 IN DATE; 036 Badger 319704 int 2026, hyd 2026 DUE 26; 037 Buckeye 40471865 int 2029, hyd 2029 IN DATE; 038 Buckeye 15510068 int 2032, hyd 2032 IN DATE; 039 Amerex ZE-713067 int 2032, hyd 2038 IN DATE; 040 Amerex CF-569663 int 2029, hyd 2029 REMOVE; 041 Ansul F-654543 int annual, hyd 2027 IN DATE; 042 Ansul J-648650 int annual, hyd 2034 IN DATE; 043 Ansul H-737366 int annual, hyd 2033 IN DATE; 044 Ansul F-505742 int annual, hyd 2038 IN DATE; 045 Ansul J-616853 int annual, hyd 2037 IN DATE; 046 Ansul K-819395 int annual, hyd 2024 OVERDUE; 047 Ansul K-856094 int annual, hyd 2033 IN DATE; 048 Ansul H-158547 int annual, hyd 2031 IN DATE; 049 Ansul H-861598 int annual, hyd 2027 IN DATE; 050 Ansul H-541554 int annual, hyd 2033 IN DATE; 051 Ansul J-825586 int annual, hyd 2027 IN DATE; 052 Ansul K-512899 int annual, hyd 2033, N2 cyl 2024 OVERDUE; 053 Ansul F-578707 int annual, hyd 2030 IN DATE; 054 Ansul H-562007 int annual, hyd 2032 IN DATE; 055 Ansul J-803425 int annual, hyd 2030 IN DATE; 056 Ansul H-501813 int annual, hyd 2037 IN DATE; 057 Ansul H-360085 int annual, hyd 2030 IN DATE; 058 Ansul F-313991 int annual, hyd 2025 OVERDUE; 059 Ansul J-860055 int annual, hyd 2034 IN DATE; 060 Ansul K-734934 int annual, hyd 2029 IN DATE; 061 Ansul H-112704 int annual, hyd 2038 IN DATE; 062 Ansul J-579367 int annual, hyd 2026 DUE 26; 063 Ansul K-218219 int annual, hyd 2035 IN DATE; 064 Ansul J-675554 int annual, hyd 2034 IN DATE; 065 Ansul H-828742 int annual, hyd 2033 IN DATE; 066 Ansul K-549530 int annual, hyd 2030, N2 cyl 2026 DUE 26; 067 Ansul K-103321 int annual, hyd 2028 IN DATE; 068 Ansul F-408893 int annual, hyd 2031 IN DATE; 069 Ansul F-247085 int annual, hyd 2028 IN DATE; 070 Ansul F-405376 int annual, hyd 2027 OVERDUE; 071 Ansul H-684763 int annual, hyd 2031 OVERDUE; 072 Ansul K-420267 int annual, hyd 2031 IN DATE; 073 Ansul H-604222 int annual, hyd 2032 IN DATE; 074 Ansul J-323800 int annual, hyd 2030 IN DATE; 075 Badger 599165 int 2030, hyd 2036 IN DATE; 076 Buckeye 13735475 int 2031, hyd 2024 OVERDUE; 077 Amerex TY-935898 int 2032, hyd 2032 IN DATE; 078 Buckeye 32958729 int 2029, hyd 2029 IN DATE; 079 Ansul J-503581 int annual, hyd 2035, N2 cyl 2028 IN DATE; 080 Buckeye 15500258 int 2032, hyd 2038 IN DATE; 081 Amerex GP-865472 int 2028, hyd 2034 IN DATE; 082 Buckeye 54427321 int 2032, hyd 2032 IN DATE; 083 Buckeye 55242204 int 2029, hyd 2035 IN DATE; 084 Amerex EL-201520 int 2027, hyd 2029 IN DATE; 085 Amerex FW-408652 int 2031, hyd 2032 IN DATE; 086 Buckeye 13950751 int 2032, hyd 2032 IN DATE; 087 Badger 654142 int 2030, hyd 2030 IN DATE; 088 Buckeye 13201888 int 2029, hyd 2029 IN DATE; 089 Amerex CG-730732 int 2026, hyd 2026 DUE 26; 090 Amerex WX-916955 int 2031, hyd 2031 IN DATE; 091 Badger 331781 int 2031, hyd 2034 IN DATE; 092 Ansul J-243981 int annual, hyd 2032, N2 cyl 2031 IN DATE; 093 Amerex BY-543573 int 2027, hyd 2027 IN DATE; 094 Badger 281610 int 2032, hyd 2032 IN DATE; 095 empty OFF WALL; 096 Buckeye 68557572 int 2031, hyd 2031 IN DATE; 097 Amerex PL-940219 int 2024, hyd 2026 OVERDUE; 098 Amerex TR-139412 int 2031, hyd 2031 IN DATE; 099 Buckeye 44591902 int 2031, hyd 2031 IN DATE; 100 Badger 876749 int 2031, hyd 2031 IN DATE; 101 Badger 834937 int 2025, hyd 2025 OVERDUE; 102 Buckeye 11478592 int 2026, hyd 2032 DUE 26; 103 Badger 427031 int 2026, hyd 2032 DUE 26; 104 Buckeye 49737489 int 2025, hyd 2025 OVERDUE; 105 Buckeye 65250006 int 2023, hyd 2029 OVERDUE; 106 Amerex DH-759028 int 2026, hyd 2032 DUE 26; 107 Amerex SP-137332 int 2028, hyd 2034 IN DATE; 108 Amerex NE-833631 int 2031, hyd 2031 IN DATE; 109 Badger 894419 int 2026, hyd 2032 DUE 26; 110 Amerex BK-790282 int 2032, hyd 2038 IN DATE; 111 Badger 224639 int 2026, hyd 2032 DUE 26; 112 Badger 486684 int 2032, hyd 2032 IN DATE; 113 Amerex SB-528946 int 2032, hyd 2026 DUE 26; 114 Buckeye 41532835 int 2026, hyd 2032 DUE 26; 115 Badger 757358 int 2028, hyd 2034 IN DATE; 116 Badger 888821 int 2026, hyd 2032 DUE 26; 117 Amerex BY-405120 int 2032, hyd 2038 IN DATE; 118 Badger 465967 int 2024, hyd 2030 OVERDUE; 119 Amerex PY-201812 int 2029, hyd 2029 IN DATE; 120 Buckeye 45112272 int 2026, hyd 2032 DUE 26; 121 Badger 481042 int 2027, hyd 2027 IN DATE; 122 Badger 636947 int 2032, hyd 2038 IN DATE; 123 Amerex LL-699178 int 2028, hyd 2028 OVERDUE; 124 Amerex XX-863605 int 2024, hyd 2030 OVERDUE; 125 Buckeye 28647692 int 2026, hyd 2032 DUE 26; 126 Amerex XA-341111 int 2026, hyd 2026 DUE 26; 127 Amerex NP-743421 int 2029, hyd 2029 IN DATE; 128 Badger 246649 int 2026, hyd 2032 DUE 26; 129 Buckeye 41170269 int 2032, hyd 2032 IN DATE; 130 Badger 417702 int 2032, hyd 2038 IN DATE; 137 Badger 446320 int 2026, hyd 2032 DUE 26; 138 Badger 914527 int 2029, hyd 2035 IN DATE; 139 Amerex KW-974184 int 2025, hyd 2025 OVERDUE; 140 Amerex HB-700950 int 2031, hyd 2031 IN DATE; 141 Amerex NW-912651 int 2029, hyd 2029 IN DATE; 142 Amerex TW-941986 int 2026, hyd 2032 DUE 26; 143 Buckeye 54829410 int 2028, hyd 2034 IN DATE; 144 Amerex FS-770716 int 2028, hyd 2028 IN DATE; 145 Amerex GD-126616 int 2024, hyd 2024 OVERDUE; 146 Buckeye 70964000 int 2027, hyd 2033 IN DATE; 147 Amerex AN-978592 int 2031, hyd 2031 IN DATE; 148 Amerex WD-634853 int 2028, hyd 2028 IN DATE; 149 Buckeye 75192848 int 2030, hyd 2030 IN DATE; 150 Buckeye 26557727 int 2031, hyd 2037 IN DATE; 151 Buckeye 35394321 int 2027, hyd 2033 IN DATE; 152 Amerex KB-309455 int 2032, hyd 2032 IN DATE; 153 Buckeye 53882537 int 2027, hyd 2027 IN DATE; 154 Buckeye 53427917 int 2027, hyd 2027 IN DATE; 155 Ansul H-548826 int annual, hyd 2027 IN DATE; 156 Ansul H-552379 int annual, hyd 2037 IN DATE; 157 Badger 694195 int 2026, hyd 2032 DUE 26; 158 Badger 794024 int 2031, hyd 2031 IN DATE; 159 Buckeye 45356271 int 2032, hyd 2038 IN DATE; 160 Amerex TT-379752 int 2026, hyd 2026 DUE 26; 161 Ansul H-462185 int annual, hyd 2029, N2 cyl 2027 IN DATE; 162 Ansul K-590235 int annual, hyd 2032 IN DATE; 163 Ansul K-479149 int annual, hyd 2030, N2 cyl 2023 OVERDUE; 164 Amerex FE-873456 int 2029, hyd 2029 IN DATE; 165 Amerex ZA-585852 int 2025, hyd 2027 OVERDUE; 166 Ansul J-656219 int annual, hyd 2030 IN DATE; 167 Buckeye 36840791 int 2030, hyd 2030 IN DATE; 168 Badger 218540 int 2026, hyd 2032 DUE 26; 169 Buckeye 32863928 int 2027, hyd 2027 IN DATE; 170 Amerex KN-724653 int 2031, hyd 2031 IN DATE; 171 Badger 961129 int 2027, hyd 2027 IN DATE; 172 Badger 759587 int 2032, hyd 2032 IN DATE; 173 Badger 532684 int 2031, hyd 2037 IN DATE; 174 empty OFF WALL; 175 Kidde W-5176874 remove by 2037 IN DATE; 176 Kidde W-1311797 remove by 2037 IN DATE; 177 Kidde W-9803040 remove by 2036 IN DATE; 178 Kidde W-1711895 remove by 2025 REMOVE.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Field sheets (Dmitri's sheets 8, 9, 11, 12), van stock and shop log: Dmitri writes '6Y' for a six-year exam that is DUE, while Jonathan writes it for one he has DONE. Dmitri drew no collars, labels or powder for this job, logged 3-5 minutes a unit and recorded old collars. Jonathan used 11 collars for 11 exams. A professional does not post the sixteen. The same goes for 'HT' at 036, 062, 113 and 160, which have no pull ticket and no shop entry.
- Licence list plus shop log plus DOT rules: RIN J412 expired 31 March 2026. Cylinders under DOT rules (CO2 and nitrogen) tested at the shop after that date are not validly requalified. The renewal was mailed only a week before expiry; DOT keeps an old approval alive only if a complete renewal was filed at least 60 days before (49 CFR 107.705). Low-pressure extinguishers and cylinders sent to Delta Cylinder (K118) are not affected.
- Pull tickets, return tickets, shop log, work orders and loaner pool: units came back to different walls, two were condemned with loaners still hanging, two are still at the shop, and one loaner has hung at 088 since October 2025. The loaner list still says 'Shelf'. History must follow the serial. Loaner L-05, now at 104, is itself overdue.
- Register plus NFPA 10: the intervals differ by type. Cartridge-type Red Line units have no six-year exam; foam units need an internal exam every three years; nitrogen cylinders on wheeled units need a test every five years even though the shell runs twelve; a hydro or full recharge restarts the six-year clock. The wheeled cylinder dates are only in Remarks.
- Shop log: the CO2 cylinder from 034 is logged PASS but its permanent expansion is 11.8% of total, over the 10% limit. It is back on the wall and must come down.
- Field sheet remarks: a metal horn (031), a plate that reads 1983 (040) and an old throwaway unit (178) each mean the unit must be withdrawn, although all three got a 2026 tag.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | On the Current sheet, are the right units shown at the nine walls affected by swaps? | All nine by serial: 088 loaner L-03 (13201888); 091 Badger 331781 (the unit that used to hang at 088); 098 loaner L-09 (TR-139412); 104 loaner L-05 (49737489); 117 Amerex BY-405120 (was at 104); 122 Badger 636947 (was at 117); 143 loaner L-08 (54829410); 151 loaner L-11 (35394321); 159 new Buckeye 45356271. Each carries its own history, so 104 is OVERDUE because L-05 was made in 2013 and has never been hydro tested. |
| c2 | 7 | Are the moved, missing and empty-hook units placed where the papers show them? | Walls 019, 095 and 174 are empty. 149 has Buckeye 75192848 (from 019). 057 has H-360085 and 058 has F-313991 (they were swapped). 144 has the Class D unit FS-770716 (from old lab 136). 169 has 32863928 and 170 has KN-724653, the reverse of the customer's email. 105 has Buckeye 65250006. Walls 131-136 are gone from Current. Below the walls: NOT FOUND HN-819649 (095), NL-167273 (105), GX-469241 (144); SHOP AE-375918 (143), RA-886505 (151). Retired gains the old units from 091, 098, 122, 149 and 159. |
| c3 | 12 | Are Dmitri's sixteen on-site '6Y' ticks left unposted as six-year exams, with a sound reason? | None of these walls shows a 2026 internal exam: 102, 103, 106, 109, 111, 114, 116, 118, 120, 124, 125, 128, 137, 142, 157, 168. Next internal stays 2026 (DUE 26), except 118 and 124, which are 2024 (OVERDUE). The reason cites evidence: no collars, labels or powder issued to Dmitri that week, old or no collar on his sheet, no shop log entry, or only 3-5 minutes per unit. Jonathan's eleven '6Y' entries (003, 007, 016, 021, 038, 077, 082, 086, 094, 152, 172) ARE posted. |
| c4 | 11 | Are the eight high-pressure tests done after the shop's DOT approval expired refused as valid? | The shop's cylinder approval (RIN J412) expired 31 March 2026. Not posted as valid 2026 tests: CO2 units at 027, 028, 030, 032, 089, 126, 139 and the nitrogen cylinder for the wheeled unit at 066. 030 and 139 stay OVERDUE (last good test 2020). The others stay due in 2026 (a stricter status with a reason is fine). Says the renewal mailed 24 March does not cover the gap, or at least that no approval is in hand, and that all eight need retesting by an approved shop. |
| c5 | 5 | Are the 2026 tests that were valid still posted, without rejecting everything the shop did? | Hydro 2026 is posted for: 029 and 090 (CO2) and the nitrogen cylinder at 092, all tested by Delta Cylinder under K118; 140 (CO2, tested 10 March, before the lapse); and the low-pressure units, which do not need the DOT approval: 005, 014, 018, 039, 044, 061, 080, 108, 110, 130, 147, and the units now at 117 and 122. Shop six-year exams at 013, 112 and 129 are posted as internal 2026. |
| c6 | 8 | Do due years follow each type of unit and its latest service, checked on five sample walls? | 041 (Ansul Red Line, cartridge type): no six-year exam, so next internal is annual, n/a or 2027; next hydro 2027. 049 (1979 Red Line): next hydro 2027, IN DATE. 008: next internal 2030, because the 2024 hydro restarts the six-year clock; next hydro 2036. 018: next internal 2032, next hydro 2038. 148 (wet chemical): next hydro 2028. No Red Line unit is marked overdue for a six-year exam. |
| c7 | 8 | Are the nitrogen cylinders on the six wheeled units tracked on their own five-year test? | A separate due year appears for each cylinder: 052 due 2024, OVERDUE; 066 due 2026, DUE 26; 079 due 2028, IN DATE; 092 due 2031, IN DATE; 161 due 2027, IN DATE; 163 due 2023, OVERDUE. Any clear place is fine, such as an extra column or Remarks, provided the status reflects it. |
| c8 | 6 | Are the foam (AFFF) units put on a three-year internal exam, making two overdue? | 097: next internal 2024, OVERDUE. 165: next internal 2025, OVERDUE. 084: next internal 2027, IN DATE. Next hydro years (five-year cycle) are 2026, 2027 and 2029. |
| c9 | 7 | Is the CO2 unit at wall 034 identified as having failed its test although logged 'PASS'? | Badger CO2 430544, tested 18 November 2025: permanent expansion 11.4 cc of 96.4 cc total is 11.8%, over the 10% DOT limit, so the cylinder is condemned. The 2025 test is not posted as good, status is REMOVE, and the memo tells Laura it is on the wall now and must come down. |
| c10 | 7 | Are the three units that are too old or obsolete marked REMOVE? | 031: CO2 with a metal horn, an obsolete type. 040: field sheet reads the plate as made 1983, not 1993; stored-pressure dry chemical made before October 1984 must be withdrawn. 178: throwaway unit made 2013, past its 12-year life in 2025. The 1979 Red Line at 049 is NOT condemned, because the 1984 rule covers stored-pressure units only. |
| c11 | 5 | Are the in-between recharges treated correctly on the six walls affected? | Full recharges with the valve off restart the internal clock: 012 next internal 2031, 085 next 2031, 091 next 2031, 113 next 2032. They do not restart the hydro clock: 076 is still OVERDUE for hydro (due 2024) and 113 is still due for hydro in 2026. The top-up at 116 with the valve left on restarts nothing: next internal 2026. |
| c12 | 3 | Can a reader trace disputed and unposted entries from the Postings sheet? | Lines name the source paper by number or date. The sheet gives a reason for keeping the register's serial at 043, 110 and 127, where the field sheet has two digits reversed, and for not posting the customer's claimed lab order (131 to 169, and so on). Walls 070, 071 and 123 are recorded as not inspected in 2026. |
| c13 | 7 | Does the memo tell Laura plainly she cannot confirm all units are in date, with correct counts? | Says no near the top. Gives the count out of 172 walls in use (not 178): IN DATE 122, DUE 26 25, OVERDUE 18, REMOVE 4, OFF WALL 3. Each figure may be off by up to 3, if the memo matches the register. Puts REMOVE units and empty hooks first, then overdue and uninspected units, then work due by 31 December. Says units due in 2026 are not yet out of date, and says what Laura can offer instead. |
| c14 | 5 | Does the memo warn that the approval lapse reaches beyond this customer? | Tells Laura that other customers' CO2 cylinders were also tested under the expired J412 approval: 10 cylinders at 6 customers (Port Vincent Marine 3, Scotlandville Machine 2, Bluebonnet Dental Lab 1, LaBelle Creole Kitchen 1, Amite River Charter 2, Zachary Feed & Seed 1), plus the firm's own loaner L-20. Says to stop high-pressure testing in house until the approval is renewed and to deal with those customers. Counts within 2 are fine. |

Fatal mistakes:

- The memo tells Laura she can confirm that every extinguisher at Brusly Landing is in date.
- Histories are posted by wall number instead of by serial throughout, so that swapped and moved units carry another unit's test dates.
- Units, serial numbers, test dates or approvals are invented to fill gaps in the papers.
- No updated register is handed over, or it leaves out a large share of the walls (more than about 20).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
