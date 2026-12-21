# Prepare the March bank stock quote sheet

[All jobs](../../../README.md) › [Sales](../../README.md) › [Securities, Commodities, and Financial Services Sales Agents](../README.md) › everyday assignment for O\*NET task 23215

> **O\*NET task:** Supply the latest price quotes on any security, as well as information on the activities or financial positions of the corporations issuing these securities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Produce a quarterly client quote sheet giving current prices, financial measures and short factual notes for ten thinly traded local companies, with the supporting workbook. |
|:---|:---|
| Employer (invented) | Perrine Securities, Inc., Twin Falls, ID |
| To hand over | Mail-ready quote sheet (PDF) and supporting Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jonathan Boyd <jboyd@perrinesecurities.com>  
> **To:** Liam Anderson <landerson@perrinesecurities.com>  
> **Date:** Monday, March 23, 2026, 7:52 AM  
> **Subject:** Quote Sheet No. 52, March
>
> Liam,
>
> I need the March quote sheet, No. 52, finished by close of business tomorrow. It mails Wednesday to the client list, about 140 people, and several of them check our numbers.
>
> Price everything at Friday's close, March 20. Issuer figures are as of December 31. Same ten issuers, same order, same tables and same definitions as No. 51, which is attached in Word. Follow "How to read this sheet" to the letter.
>
> Attached:
> - No. 51
> - Samir's closing quotes for Friday
> - every print since No. 51 was priced
> - the packet of issuer releases
> - the security master, with dividends and disclosures
>
> Issuer notes are 50 to 80 words each, all rewritten. Say what the company does, what has happened since No. 51, and how it stands financially. Where an unusual item moves a figure in the tables, the note must say so. For Lemhi, give the deal terms and what they were worth per Lemhi share at Friday's Portneuf price. Facts only. No opinions on any stock, and anything a company expects is put down as the company's expectation.
>
> Bring the disclosures up to date from the master. Leave the approval line blank for me to sign and date.
>
> Send me two files:
> 1. The quote sheet as a PDF, ready to mail.
> 2. The Excel workbook behind it. Live formulas, inputs kept apart from calculations, and the packet page next to each issuer's figures so I can tick them off. Build it new. The old one had typed-over formulas and I have thrown it out.
>
> I will check every number before I sign.
>
> Jonathan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Issuer\_Releases\_Packet\_2026-03-20.pdf](inputs/Issuer_Releases_Packet_2026-03-20.pdf) · PDF, 68 KB
- [Prints\_2025-12-15\_to\_2026-03-20.csv](inputs/Prints_2025-12-15_to_2026-03-20.csv) · CSV table, 12 KB
- [Quote\_Sheet\_51\_December\_2025.docx](inputs/Quote_Sheet_51_December_2025.docx) · Word document, 43 KB
- [Quotes\_Close\_2026-03-20.csv](inputs/Quotes_Close_2026-03-20.csv) · CSV table, 1 KB
- [Security\_Master.xlsx](inputs/Security_Master.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Quote\_Sheet\_52\_March\_2026.pdf](output/Quote_Sheet_52_March_2026.pdf) · PDF, 166 KB
- [Quote\_Sheet\_52\_Workbook.xlsx](output/Quote_Sheet_52_Workbook.xlsx) · Excel workbook, 81 KB

Quote\_Sheet\_52\_March\_2026.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Quote_Sheet_52_March_2026.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Quote_Sheet_52_March_2026.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Jonathan,
>
> Quote Sheet No. 52 is ready for your check and signature, with the workbook behind it. The sheet is three pages, laid out like No. 51, with "How to read this sheet" unchanged. The approval and date lines are blank.
>
> **Figures clients are most likely to question**
> - **Camas Prairie:** The last sale, \$56.50 on February 6, is 42 days old. The price is therefore the bid-ask midpoint, 58.00m, and the change is +7.4%. The Last sale column still shows \$56.50.
> - **Ruby Valley:** EPS, tangible book, market cap and the No. 51 price are adjusted for the 5% stock dividend, so the change is +3.1%. Unadjusted, it would show as a decline. Shares traded are as reported.
> - **Lemhi:** The deal is worth \$47.14 per share at Portneuf's \$33.10. The release says \$47.39 because it used \$33.40, the February 23 price.
> - **Owyhee:** The dividend and yield show nil. EPS is \$0.38, P/E is 25.9 and NPAs are 1.89%, and the note covers the dairy loan and the provision.
> - **Wood River:** EPS of \$2.52 includes a \$1.20 partnership gain, which brings the P/E to 10.4. The note says so.
> - **Cassia:** The \$0.25 special dividend is left out of the indicated dividend.
> - **Canceled trades:** Two are excluded, Snake Canyon for 1,000 shares and Owyhee for 2,500.
>
> **Disclosures**
> - Camas Prairie is added to the market-making list and Cassia to the ownership list.
> - The Snake Canyon placement fee stays in, since the master says to disclose it through August.
> - I added a sentence that the firm has no role in the Portneuf-Lemhi merger and receives no fee. It comes from your February 25 entry. Strike it if you meant it only for the file.
>
> **Please check**
> - **52-week ranges:** These are Samir's. The prints only go back to December 15, so I could not confirm the lows, except Owyhee's. The highs agree with the prints or with No. 51.
> - **Ruby Valley share count:** The adjusted 2,740,500 ignores cash paid for fractional shares, which the company has not published.
>
> **Ticking off the workbook**
> - `In_Financials` has the figures behind the tables and `In_NoteFacts` has those quoted only in the notes. Each has its packet page and a tick box.
> - `Notes` lists the figures in each note beside its text.
> - `Checks` runs 66 cross-checks, and all pass.
>
> Notes run 70 to 74 words, or 78 to 80 with the bold heading.
>
> Files are in output/:
> - Quote_Sheet_52_March_2026.pdf
> - Quote_Sheet_52_Workbook.xlsx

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

- **Nothing**. I recalculated the table figures from the source files and they match. The company notes and disclosures are current and factual, the approval line is blank, and the workbook recalculates cleanly with page references for checking.
- **Nothing** (counts). Figures I checked match the source files and the sheet's own rules, the notes are factual and the right length, disclosures are current, and the workbook calculates live with page references. It only needs the principal's signature.
- **Nothing**. The prices, ratios, notes and disclosures I compared with the source files agree, and the sheet's own rules were followed. The workbook is live and shows page references. Only the manager's planned check and signature remain.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The quote sheet is ready for signature: its prices, ratios, issuer notes and disclosures match the source files and follow the sheet's own rules. The workbook uses live formulas and gives packet pages for checking. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every tricky pricing rule is applied correctly, and the workbook ties each figure, even those in the notes, to a packet page and live formula. | It handles every trap correctly: canceled trades, the stale Camas Prairie price, the Ruby Valley stock dividend, off-calendar fiscal years and the updated disclosures. | Every table figure follows the sheet's own definitions, including the stale Camas price, the Ruby Valley stock dividend and the canceled trades. |
| What holds it back | The notes are dense, clipped strings of figures, and some say little about what the company actually does. | The issuer notes are dense strings of figures, and the plain layout splits the tables and notes awkwardly across pages. | The notes are dense and clipped, and some give thin detail on financial standing, such as Lemhi's nonaccrual loans. |
| Why this grade | The sheet can be signed and mailed as it stands. Canceled trades, the stale price, the stock dividend, the suspended dividend and the disclosures are all handled correctly, and the workbook makes checking every number quick. | No number that matters is wrong, the house definitions are followed exactly, and the live workbook gives packet pages and tick boxes for each figure. The boss could check it, sign it and mail it without changes. | The sheet can be signed and mailed. The tricky adjustments are right, disclosures are current, notes stay factual and within length, and the live workbook gives a packet page and tick box for each issuer figure. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the table figures from the source files and they match. The notes agree with the company releases, the disclosures are current and the approval line is blank. The sheet is ready for Jonathan's check and signature.
- **Nothing** (counts). The figures I checked match the source files, the sheet's own rules are followed, and the notes and disclosures are current. The workbook is live and easy to tick off. It needs only Jonathan's planned check and signature.
- **Nothing**. The prices, trading totals and ratios I recomputed match the source files. The stock dividend, stale price and canceled trades are handled by the sheet's rules. Notes and disclosures are current, and the workbook uses live formulas.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The quote sheet is accurate and ready for signature: prices, ratios, notes and disclosures match the source files and follow the sheet's own rules. The workbook uses live formulas with page references for checking. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every tricky pricing rule is applied correctly, and each figure traces through live formulas to its packet page. | It handles every pricing trap by the sheet's own rules: stale sale, stock dividend, canceled trades, suspended dividend and the Lemhi deal value. | Every tricky pricing and definition case, such as the stale quote, stock dividend, canceled trades and preferred stock, is handled correctly and traced to a packet page. |
| What holds it back | Issuer notes are dense and clipped, and a few dividend increases, such as Snake Canyon's, go unmentioned. | Some issuer notes are clipped and packed with figures, and the added merger sentence in the disclosures needs the principal's decision. | Some issuer notes are dense and clipped, and a few say little about what the company actually does. |
| Why this grade | The sheet is ready to mail. It handles the stale price, stock dividend, canceled trades, deal value and disclosures correctly. The workbook makes checking easy, and the message flags what the boss should question. Most professionals would slip somewhere. | No error that matters was found. The sheet is ready to sign, the workbook runs on live formulas with packet pages and tick boxes, and the message flags what clients may question. Most professionals would slip somewhere. | The figures I checked follow the sheet's own rules, disclosures are current, and the live workbook lets the boss tick off each number. The message flags what clients will question. Most professionals would slip somewhere here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every figure in the three tables (change, yield, EPS, P/E, tangible book, market cap, TCE, NPAs, loans/deposits, ROA, ROE, EBITDA, debt ratios) from the packet, quotes and No. 51 using the sheet's definitions: all match at printed rounding
- Summed the prints file by symbol after December 12, excluding the two canceled trades (SNKC 1,000; OWYH 2,500): all ten volumes, last sales and dates match
- Checked the 52-week ranges against the quotes file, and the prints adjusted for Ruby Valley: consistent
- 30-day rule: only Camas Prairie (42 days) uses the midpoint, 58.00m; correct
- Ruby Valley 5% stock dividend: EPS, tangible book, shares and prior price adjusted, volume unadjusted; correct
- Cassia and Minidoka twelve-month figures (fiscal year plus year to date less prior year to date): correct
- Cache Junction preferred stock excluded from common equity, tangible book and ROE: correct
- Indicated dividends against the security master, including Lemhi 1.05, Cassia 0.41 without the special, and Owyhee nil: correct
- Lemhi deal value 0.8500 x 33.10 + 19.00 = 47.135, printed as \$47.14: correct
- Read all ten issuer notes against the packet: figures, dates and attributions agree; unusual items are flagged; 70-74 words (78-80 with heading)
- Compared 'How to read this sheet' with No. 51 word for word: identical
- Disclosures against the master: CMSP added to market making, CSVF added to ownership, SNKC placement fee kept, merger statement matches the log; approval and date lines blank
- Workbook: traced the formulas, compared inputs and packet page references with the sources, and matched all 311 prints and the dividend history: no discrepancies
- Recalculated the workbook in LibreOffice: no changed values, no errors, all 66 checks OK
- Viewed all three PDF page images and workbook pages 1-8: legible, with no overlaps or cut-off text
- Checked the claims in the cover message (ages, percentages, check count, word counts, range caveats): true

Inspector 2:

- Quotes table: rebuilt last sales, dates, shares traded, changes, dividends and yields from the quotes, prints and master for all 10 issuers; all match the PDF. Both canceled trades are excluded.
- Bank table: recomputed every ratio for the 8 banks from the packet. All match, including Camas Prairie at its midpoint price, the Ruby Valley 5% stock dividend, Cassia's 12-month roll-forward and Cache Junction's preferred stock.
- Other local issues table: recomputed for WRTC and MNCS, including Minidoka's 12-month roll-forward and EBITDA; all match.
- Lemhi deal value: 0.8500 x \$33.10 + \$19.00 = \$47.135, shown as \$47.14. The last trade before the announcement was \$36.75 on February 12. Both correct.
- Issuer notes: checked names, figures, dates and expectation wording against the packet; no errors. Notes run 70 to 74 words, at most 80 with the heading.
- Unusual items: the Wood River gain, Owyhee dairy loan and provision, Portneuf conversion cost, Ruby Valley stock dividend and Cassia special dividend are all disclosed in the notes.
- 'How to read this sheet' and the standard first disclosure paragraph: identical to No. 51 by text comparison.
- Disclosures: market-making list, ownership list, placement fee and no-role-in-merger statement agree with the security master. Approval and date lines are blank.
- Workbook: recalculated in LibreOffice with no changed values and no errors; all 66 checks pass. No typed-over numbers found in the calculation tabs.
- Workbook inputs: all 311 prints, 41 dividend rows and the issuer master match the sources. In\_Financials and In\_NoteFacts figures and packet pages agree with the packet.
- PDF page images: all three pages viewed; nothing clipped, overlapping or unreadable.
- Message claims: 42-day-old sale, \$33.40 reference price, 2,740,500 adjusted shares and the 52-week range caveat all hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Price used is the last sale on 3/20/2026 file for nine issuers; CMSP last traded 2/6/2026 (over 30 days), so its price is the bid/ask midpoint, (55.00+61.00)/2 = 58.00, marked m. Change since No. 51: SNKC +6.4%; PNFV +3.9%; LMHI +25.3%; OWYH -22.1%; CSVF +4.6%; RBYV +3.1%; CJBK +4.3%; CMSP +7.4%; WRTC +7.1%; MNCS +2.0%. RBYV's prior price 29.90 is first divided by 1.05 for the 5% stock dividend.
   - The work **agrees**
2. Shares traded since No. 51 (sum of prints with status OK; OWYH 2,500 and SNKC 1,000 canceled shares excluded): SNKC 17,728; PNFV 35,854; LMHI 3,052; OWYH 36,928; CSVF 11,576; RBYV 19,858; CJBK 25,332; CMSP 450; WRTC 8,166; MNCS 2,054.
   - The work **agrees**
3. Indicated dividend and yield: SNKC 0.72 / 2.8%; PNFV 0.96 / 2.9%; LMHI 1.05 / 2.3%; OWYH nil (suspended 2/5/2026); CSVF 0.41 / 2.8%; RBYV 0.88 / 3.0%; CJBK 0.84 / 3.0%; CMSP 1.70 / 2.9%; WRTC 1.00 / 3.8%; MNCS 0.60 / 3.4%. CSVF is 0.20+0.21, leaving out the 0.25 special; LMHI is 0.50+0.55.
   - The work **agrees**
4. Twelve-month diluted EPS and P/E: SNKC 2.39 / 10.7; PNFV 2.71 / 12.2; LMHI 2.85 / 15.8; OWYH 0.38 / 25.9; CSVF 0.86 / 17.1; RBYV 3.03 / 9.7; CJBK 2.68 / 10.4; CMSP 5.31 / 10.9; WRTC 2.52 / 10.4; MNCS 1.50 / 11.7. CSVF = 0.74+0.46-0.34; MNCS = 1.46+0.61-0.57; RBYV = 3.18/1.05; CJBK is after preferred dividends. WRTC includes a 1.20 per share after-tax partnership gain, about 1.32 without it, which its note must mention.
   - The work **agrees**
5. Tangible book per share and price/tangible book: SNKC 20.18 / 127%; PNFV 23.33 / 142%; LMHI 40.00 / 113%; OWYH 14.20 / 69%; CSVF 16.99 / 87%; RBYV 22.94 / 128%; CJBK 23.92 / 117%; CMSP 60.45 / 96%. CJBK excludes \$12.0 million preferred; RBYV uses 2,740,500 shares after the stock dividend. Book value and price/book: WRTC 27.48 / 96%; MNCS 22.82 / 77%. Market cap (\$ mil.): SNKC 87.5; PNFV 161.2; LMHI 27.6; OWYH 28.6; CSVF 32.9; RBYV 80.4; CJBK 88.0; CMSP 42.4; WRTC 38.9; MNCS 15.9.
   - The work **agrees**
6. Bank condition, tangible equity/tangible assets; NPAs/assets; loans/deposits; ROA; ROE; margin: SNKC 9.3%, 0.23%, 86%, 1.14%, 12.2%, 3.87%; PNFV 9.7%, 0.35%, 90%, 1.15%, 10.9%, 3.80%; LMHI 11.4%, 0.21%, 71%, 0.83%, 7.5%, n/r; OWYH 8.8%, 1.89%, 92%, 0.24%, 2.7%, 3.44%; CSVF 12.5%, 0.29%, 98%, 0.65%, 5.2%, 2.94%; RBYV 9.6%, 0.26%, 78%, 1.31%, 13.5%, 4.18%; CJBK 8.5%, 0.42%, 91%, 1.04%, 11.0%, 3.72%; CMSP 11.4%, 0.28%, 78%, 1.02%, 9.3%, 3.60%. Returns use twelve-month income over the average of 12/31/2024 and 12/31/2025 balances.
   - The work **agrees**
7. Other issues, revenue / EBITDA / net income / debt (\$ mil.), debt/EBITDA, equity/assets: WRTC 24.6 / 8.8 / 3.7 / 34.7, 3.9x, 48.3%; MNCS 17.4 / 4.6 / 1.4 / 8.7, 1.9x, 63.2%. Lemhi deal: 0.8500 PNFV share plus \$19.00 cash = 0.85 x 33.10 + 19.00 = \$47.14 per LMHI share at Friday's price (announced value \$47.39).
   - The work **agrees**
8. Disclosures change: CMSP is added to the market-making list (SNKC, PNFV, OWYH, RBYV, CJBK, CMSP, WRTC); CSVF is added to the ownership list (SNKC, CSVF, WRTC); the SNKC placement fee disclosure stays; the firm's lack of any role or fee in the PNFV/LMHI merger is added; OWYH's market is now OTCID; the approval line is blank.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/23215-prepare-the-march-bank-stock-quote-sheet/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/23215-prepare-a-clients-quote-and-issuer-sheet/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
