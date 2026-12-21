# Calculate county recording fees for Wednesday's run

[All jobs](../../../README.md) › [Legal](../../README.md) › [Title Examiners, Abstractors, and Searchers](../README.md) › everyday assignment for O\*NET task 9246

> **O\*NET task:** Assess fees related to registration of property-related documents.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the county recording charges and transfer tax on 32 property documents, then how much deposit money to request from each of six clients. |
|:---|:---|
| Employer (invented) | Juniper Street Recording Service, San Diego, CA |
| To hand over | Excel workbook with fees by document and deposits by client |
| Time a person needs from scratch | **4 hours** (three estimates: 3.5, 4, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Juniper Street Recording Service**  
> **Operations meeting, Monday, December 14, 2026**  
> Present: Brenda Shaw, Josiah Drummond, Mei Vega. Notes by Brenda.
>
> - The county counter closes early on the 24th. Last run of the year is Tuesday the 29th.
> - Wednesday's run (12/16) is closed at 32 documents for six clients. Josiah has logged it and scanned the first page of each one.
> - Mei wants to ask for deposit money on Tuesday, so nobody's documents get held at the counter.
>
> **Action item for you: county fees for the 12/16 run. Due Tuesday, December 15, noon.**
>
> Please work out what the county will charge on every document in the run and put it in one Excel workbook with two sheets.
>
> 1. **Fees by document.** One row per line of the log, in log order. Give each kind of charge its own column, then the document total. Where a document is exempt from a charge, or the SB 2 cap cuts it down, say why in a few words on that row. Total the columns at the bottom.
> 2. **Deposits by client.** For each client: the run total, what they have available, their minimum, and how much to ask for. They need enough to cover the run and still have their minimum left. Ask for the exact shortfall, no rounding. If they are fine, show zero.
>
> Four of the deeds have the transfer tax line left blank. Josiah will type the tax on them from your sheet, so those figures have to be ready to copy.
>
> County charges only. Mei bills our service charges separately.
>
> Files:
>
> - `Run_log_1216.xlsx`: Josiah's log, with page counts, sheet sizes and what the clients told us
> - `Run_1216_first_pages.pdf`: page 1 of each document, in log order
> - `County_fee_desk_sheet.docx`: the rates we use
> - `Client_deposits_1214.xlsx`: Mei's balances as of this morning
>
> Send the workbook to me and copy Mei (mvega@juniperstreetrecording.com).
>
> Brenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Client\_deposits\_1214.xlsx](inputs/Client_deposits_1214.xlsx) · Excel workbook, 6 KB
- [County\_fee\_desk\_sheet.docx](inputs/County_fee_desk_sheet.docx) · Word document, 38 KB
- [Run\_1216\_first\_pages.pdf](inputs/Run_1216_first_pages.pdf) · PDF, 69 KB
- [Run\_log\_1216.xlsx](inputs/Run_log_1216.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [County\_fees\_run\_1216.xlsx](output/County_fees_run_1216.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Brenda (cc Mei),
>
> The workbook for the 12/16 run is ready. The county will charge **\$8,841.35** on the 32 documents, and \$5,036.35 of that is transfer tax. I can't send email from here, so please forward the file to Mei.
>
> **Deposits to ask for Tuesday: \$852.00 in all**
>
> | Client | Run total | Available | Minimum | Ask for |
> |---|---|---|---|---|
> | Larkhaven | \$455.00 | \$612.40 | \$250.00 | **\$92.60** |
> | Mission Gorge | \$1,529.85 | \$1,906.75 | \$500.00 | **\$123.10** |
> | Silver Strand | \$933.00 | \$1,543.00 | \$500.00 | **\$0.00** |
> | Otay Crest | \$4,367.00 | \$5,062.00 | \$1,000.00 | **\$305.00** |
> | Ramona Foothill | \$1,276.50 | \$1,445.20 | \$500.00 | **\$331.30** |
> | Sweetgrass | \$280.00 | \$705.00 | \$250.00 | **\$0.00** |
>
> Every client already has enough to cover Wednesday's charges. The four asks only keep their minimums whole.
>
> **Transfer tax for Josiah to type**
> - **Line 05:** 545.60
> - **Line 11:** 206.25
> - **Line 23:** 3,465.00
> - **Line 29:** 819.50
>
> These are in yellow on the first sheet and listed again below the totals. Line 05 is taxed on the price less the 2021 loan the buyer takes over. The seller's new \$300,000 second is not deducted.
>
> **Worth a check before Mei calls**
> - **Line 29, Ramona Foothill:** The log shows no PCOR and gives no reason. If they send one, the county charge drops \$20 and the ask becomes \$311.30.
> - **Line 03, Larkhaven:** Page 1 claims no SB 2 exemption, so I charged \$75. If Ms. Mendoza lives in the Upas Street house, the firm may be able to add the owner-occupier claim to page 1. That would bring their ask down to \$17.60.
>
> **One judgment call**
> - **Line 07, Request for Notice:** I treated it as part of the line 05 sale, so it carries no \$10 fraud fee. Page 1 claims only the SB 2 exemption. If the county disagrees, Mission Gorge owes \$10 more.
>
> I used the desk sheet rates and Josiah's page counts, sheet sizes and name counts. Parcels, titles and exemption claims come from the first pages. Our own service charges are not included.
>
> The workbook is `output/County_fees_run_1216.xlsx`.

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

- **Nothing**. I checked all 32 documents against the log, first pages and rate sheet. The fees, exemptions, caps, four transfer tax figures and deposit requests are right, and the tax amounts are ready to copy.
- **Nothing** (counts). I checked the charges against the log, first pages and rate sheet, and they hold up. The four blank-deed tax figures are ready to copy, exemptions and caps are explained, and each client's deposit request is exact.
- **Nothing**. All 32 documents' charges match the log, first pages and rate sheet. Exemptions and caps are explained, the four tax figures are right and ready to copy, and each client's deposit request is exact.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook charges all 32 documents correctly, explains each exemption and cap, and sets out the four blank deeds' tax ready to copy. The deposit requests, \$852.00 in all, are exact. Nothing in it was found to be wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | Every fee, exemption, cap and transfer tax figure on all 32 documents follows the rate sheet and page 1, with a short reason beside it. | All 32 documents are charged correctly, including the capped, exempt and off-size ones, so the deposit requests can go out as they stand. | Every fee, exemption, SB 2 cap and transfer tax figure checks out against the desk sheet, log and first pages, and flows into correct deposit requests. |
| What holds it back | The fee sheet is very wide with two note columns, so it prints small and takes some scanning. | The fee sheet is twenty columns wide with two note columns, so it prints very small and takes some effort to scan. | The fee sheet is very wide, with twenty columns and two note columns, so it prints tiny and takes effort to scan. |
| Why this grade | The charges, caps, exemptions and deposit requests all check out against the files, including the easy-to-miss ones. The four tax figures are set out ready to copy. Most professionals would slip on at least one line. | Every fee, transfer tax figure and deposit request agrees with the rate sheet and the documents. The awkward exemptions and caps are handled and explained briefly. Most experienced people would slip on at least one of the 32 lines. | All 32 documents are charged correctly, including the traps where most people slip. The four tax figures are ready to copy, and the deposit requests are exact. It can be used as it stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The charges follow the office's rate sheet, log and first pages. The four tax figures are ready to type, the deposit requests are exact, and the one judgment call is clearly flagged.
- **Nothing** (counts). Every fee, exemption, cap and transfer tax figure I checked agrees with the rate sheet, the log and the first pages. The deposit requests are exact, and the open questions are clearly flagged with their dollar effect.
- **Nothing**. I checked all 32 charges, the four transfer tax figures and the six deposit requests against the log, first pages, rate sheet and balances. They agree, exemptions are explained, and the open questions are flagged clearly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook gets the county charges right on all 32 documents, the tax on the four blank deeds, and each client's deposit request. Exemptions and caps are explained on their rows, and the message flags the few points worth checking. Nothing is wrong with it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | Every fee, exemption, cap and transfer tax figure on all 32 documents follows the desk sheet and first pages, with live formulas feeding the deposit requests. | Every fee, cap, exemption and transfer tax figure across 32 documents follows the desk sheet and first pages, with live formulas behind them. | Every one of the 32 documents is charged correctly, including the tricky caps, exemptions and transfer taxes, with the reason on the row. |
| What holds it back | The fee sheet is twenty columns wide with two note columns, so it prints very small and takes effort to scan. | The first sheet is very wide, with two notes columns, so it prints in tiny type and takes effort to scan. | The first sheet is twenty columns wide with two notes columns, so it is tiny when printed and slow to scan. |
| Why this grade | All 32 document charges, the four tax figures and the six deposit requests check out, including the tricky caps and exemptions. The message also flags items that could lower two clients' requests, which most people would miss. | All charges and deposit requests check out, including the easy-to-miss ones. The four tax figures are ready to copy, and the message flags the few items worth a call. Most professionals would slip somewhere on this run. | All fees, taxes and deposit requests match the rate sheet and documents. Most people would slip on at least one trap here. It also flags a missing form and a possible exemption that could lower two clients' requests. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every charge on all 32 documents from the log, the first pages and the desk sheet: every charge column and document total matches, and the run total is \$8,841.35.
- Checked line numbers, clients, matters, document names and page counts against the log: all 32 rows match, in log order.
- Counted APNs and titles on each first page: parcels match (2, 64, 5 and 14 on the multi-parcel documents), and only lines 13 and 14 carry two titles.
- Applied the SB 2 cap by matter in recording order: LLG-4418 comes to \$225, OC-2198 runs \$150, \$75, \$0, \$0, and lines 9, 14, 25 and 32 are capped correctly.
- Checked exemption claims on page 1: lines 4, 6, 7, 24 and 31 claim one, and lines 1, 3 and 8 do not and are charged.
- Recomputed the four blank transfer tax figures: \$545.60, \$206.25, \$3,465.00 and \$819.50 are all right, including rounding up to the next \$500.
- Checked off-size sheets, names over 10, extra references and missing PCORs (lines 2 and 29): all applied as the desk sheet says.
- Recomputed the deposits against the balances file: run totals, available, minimums and asks match for all six clients, \$852.00 in all.
- Checked the message: its table, the \$311.30 and \$17.60 alternatives and the line 7 judgment call agree with the files.
- Checked formulas, cached values, hidden rows and sheets, and the page images: the required columns, reasons and totals are present, and nothing is hidden or broken.

Inspector 2:

- Rebuilt all 32 documents' fees independently from the log, first pages and desk sheet: every charge column and every document total matched
- Checked client, matter, document name, page count and order against the run log: all 32 rows match
- Transfer tax on lines 05, 11, 23 and 29 recalculated with part-of-\$500 rounding: 545.60, 206.25, 3,465.00 and 819.50, all correct
- SB 2 cap by matter (LLG-4418, OC-2198, SS-81209 and the single-document caps) and page 1 exemption claims: correct
- Off-size sheets, double titles, extra references, names over 10, missing PCOR and the public agency exemption: correct
- Run total of 8,841.35 and all six client run totals recalculated: match
- Available balances and minimums checked against the deposit file; shortfalls of 92.60, 123.10, 0, 305.00, 331.30 and 0 (852.00 in all) are correct
- Read the formulas and compared stored values with my own figures: they agree
- Message figures and what-if amounts (311.30, 17.60, \$10 more for line 07) checked: correct
- Viewed both page images: all requested columns, reasons, totals and both sheets are present, with no cut-off figures seen

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total county charges for the run: \$8,841.35 over 32 documents (\$3,805.00 recording fees plus \$5,036.35 transfer tax). Column totals: base \$434, extra pages \$522, extra titles \$28, off-size \$39, names \$1, references \$6, no PCOR \$40, fraud fee \$260, SB 2 \$2,475, transfer tax \$5,036.35.
   - The work **agrees**
2. Transfer tax for the four blank deeds: line 05 \$545.60 (908,300.00 less 412,640.17 staying on = 495,659.83, 992 units of \$500 at \$0.55; the new seller second is not deducted); line 11 \$206.25 (187,250, 375 units); line 23 \$3,465.00 (3,150,000); line 29 \$819.50 (744,600, 1,490 units). Line 28 is \$0 under R&T 11926, because the foreclosing beneficiary paid less than the debt.
   - The work **agrees**
3. Document totals: 01 \$105.00; 02 \$203.00; 03 \$120.00; 04 \$27.00; 05 \$565.60; 06 \$29.00; 07 \$14.00; 08 \$183.00; 09 \$314.00; 10 \$99.00; 11 \$223.25; 12 \$102.00; 13 \$201.00; 14 \$279.00; 15 \$99.00; 16 \$129.00; 17 \$114.00; 18 \$111.00; 19 \$273.00; 20 \$132.00; 21 \$75.00; 22 \$30.00; 23 \$3,491.00; 24 \$104.00; 25 \$262.00; 26 \$108.00; 27 \$105.00; 28 \$105.00; 29 \$859.50; 30 \$99.00; 31 \$0.00; 32 \$280.00.
   - The work **agrees**
4. SB 2 fee: not charged on lines 05, 06, 07, 11, 23, 24, 29 (transfer subject to tax, or recorded with one), 04 (owner-occupier) and 31 (public agency). Matter OC-2198 hits the \$225 cap: line 19 \$150, line 20 \$75, lines 21 and 22 \$0. Lines 09, 14, 25 and 32 are each held to \$225. Trust transfers 01 and 02 are charged \$75 and \$150.
   - The work **agrees**
5. Real estate fraud fee: \$0 on lines 05, 06, 07, 11, 23, 24, 29 and 31. Line 04 still pays \$10, since the owner-occupier exemption covers SB 2 only. Lines 13 and 14 pay \$20 as two titles.
   - The work **agrees**
6. Less common charges: off-size \$12 on line 03 (4 pages) and \$27 on line 21 (9 pages); no PCOR \$20 on lines 02 and 29; 14 names on line 32 \$1; extra references \$2 on line 09 and \$4 on line 25; second title \$14 on lines 13 and 14. Line 31 is \$0 in full under GC 27383.
   - The work **agrees**
7. Deposits to ask for (run + minimum - available, not below zero). Larkhaven Law Group, APC: run \$455.00, available \$612.40, minimum \$250.00, ask \$92.60; Mission Gorge Law Offices, APC: run \$1,529.85, available \$1,906.75, minimum \$500.00, ask \$123.10; Silver Strand Community Credit Union: run \$933.00, available \$1,543.00, minimum \$500.00, ask \$0.00; Otay Crest Capital, Inc.: run \$4,367.00, available \$5,062.00, minimum \$1,000.00, ask \$305.00; Ramona Foothill Trustee Services: run \$1,276.50, available \$1,445.20, minimum \$500.00, ask \$331.30; Sweetgrass Right of Way Consultants: run \$280.00, available \$705.00, minimum \$250.00, ask \$0.00. Total ask \$852.00.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
