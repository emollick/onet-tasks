# Prepare the March bank stock quote sheet

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 23215 of [Securities, Commodities, and Financial Services Sales Agents](../../../jobs/41-sales/41-3031.00-securities-commodities-and-financial/README.md)

> **O\*NET task:** Supply the latest price quotes on any security, as well as information on the activities or financial positions of the corporations issuing these securities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/41-sales/41-3031.00-securities-commodities-and-financial/23215-everyday-prepare-the-march-bank-stock-quote-sheet/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Produce a quarterly client quote sheet giving current prices, financial measures and short factual notes for ten thinly traded local companies, with the supporting workbook. |
|:---|:---|
| Employer (invented) | Perrine Securities, Inc., Twin Falls, ID |
| To hand over | Mail-ready quote sheet (PDF) and supporting Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **20 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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
- [Quote\_Sheet\_52\_Workbook.xlsx](output/Quote_Sheet_52_Workbook.xlsx) · Excel workbook, 86 KB

Quote\_Sheet\_52\_March\_2026.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Quote_Sheet_52_March_2026.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Quote_Sheet_52_March_2026.pdf, page 2" width="420"></a>

Covering note. The graders did not see it.

> Jonathan,
>
> Quote Sheet No. 52 is ready for your check: a three-page PDF and a newly built workbook. The approval line is blank, so the PDF needs your signature and date before it mails.
>
> **To tick off the figures:** `In_Packet` lists every issuer figure with its packet page and a tick column. `Notes_TieOut` does the same for the figures in the notes. The workbook has 92 cross-checks between your files, and all pass.
>
> **Calls for you to confirm**
> - **Camas Prairie:** the last sale was February 6, 42 days before pricing, so the price is the \$58.00 midpoint, marked m. The change reads +7.4%. On the \$56.50 last sale it would be +4.6%. The note says the midpoint is used.
> - **Ruby Valley:** I adjusted for the 5% stock dividend, so reported EPS of \$3.18 becomes \$3.03. The price change is +3.1%, measured from an adjusted \$28.48. Market cap uses 2,610,000 shares times 1.05, because the exact count after cash for fractions isn't in the packet.
> - **Owyhee:** the dividend and the yield both show as nil.
> - **Portneuf:** the company gives only the EPS effect of its conversion costs, about \$0.05. The note also says they reduced the returns shown, which is our arithmetic.
>
> **Unusual items named in the notes**
> - **Wood River:** the \$1.20 per share gain is in the \$2.52 EPS.
> - **Owyhee:** the dairy provision and the loans moved to nonaccrual affect several of its figures.
> - **Portneuf:** the system conversion costs.
> - **Cassia:** the \$0.25 special dividend is left out of the indicated dividend.
>
> **Lemhi:** the terms are 0.8500 Portneuf share plus \$19.00 cash. At Friday's \$33.10 that is \$47.14 per Lemhi share. The release's \$47.39 used Portneuf's February 23 close.
>
> **Disclosures**
> - Camas Prairie is added to the market-making list, and Cassia to the ownership list.
> - The Snake Canyon placement fee stays, since it falls within twelve months.
> - I added that the firm has no role in the Portneuf–Lemhi merger and will receive no fee.
>
> **Other points**
> - The two canceled prints are out of the volume: Snake Canyon 1,000 shares and Owyhee 2,500.
> - "How to read this sheet" is word for word from No. 51.
> - All three tables now fit on page 1.
> - Notes run 72 to 76 words, not counting the bold headings.
>
> Liam
>
> Files are in output/:
> - Quote_Sheet_52_March_2026.pdf
> - Quote_Sheet_52_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The prices, ratios, trade counts, merger value and disclosures I recomputed or compared match the source files, and the approval line is blank. The known faults affect only future reuse or wording that is still accurate.
- **Nothing** (the middle answer). The figures I checked match the sources, the notes cover the required events, and disclosures are current. The known faults affect only future issues or two accurate descriptive phrases, so it can go for signature and mailing.
- **Nothing**. The prices, ratios, trading volumes, deal value and disclosures I checked match the source files, and the notes are factual and within length. The known faults affect only future issues or two accurate opening lines, so it can be signed and mailed.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Extend the trade ranges in the volume and check formulas well past row 315, add a check that every trade is counted, correct the instruction, and test with an extra trade.
- **20 minutes** (counts). Extend every trade formula well past row 315, add a check that all pasted trades are counted, correct the instruction's wording, and test with extra rows.
- **20 minutes**. Extend the trade and dividend formulas, including those in the checks, well past the current last row, add a check that catches uncounted rows, correct the instruction, and test.

### Confirmed mistakes

Mistakes that matter:

1. The workbook says to change the dates for the next issue and everything follows. It does not: trade formulas stop at row 315, so a longer trade list would be undercounted while every check still reads OK. This issue's figures are unaffected. *(does not work)*

Slips that would do no harm:

1. The workbook's check labeled "50 to 80 words" tests only the 80-word maximum, so a three-word note passes. It should also fail notes under 50 words. All ten delivered notes are within the limits. *(does not work)*
2. The request said all issuer notes were to be rewritten, but the opening descriptions of Wood River Telephone and Minidoka Cold Storage are copied word for word from the last issue. They are still accurate. *(wording)*

The verdict: The quote sheet is accurate and ready for the principal's review: its prices, ratios, deal value and disclosures match the source files. The main flaw is in the workbook, which wrongly says it can be reused next quarter just by changing the dates.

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
| What it does best | Every printed figure follows the sheet's own rules, including the stale Camas price and Ruby Valley stock dividend, and traces to a packet page. | The published figures I tested hold up, including hard cases: the stale Camas price, Ruby Valley's stock dividend, canceled trades and Cache Junction's preferred stock. | Every table figure I checked is right, including the tricky stale price, stock dividend and canceled trades, and each traces to a packet page. |
| What holds it back | The workbook claims it will roll forward by changing dates, but a longer trade list next quarter would be undercounted without any warning. | The workbook promises easy reuse next issue, but its trade formulas stop at a fixed row and would silently undercount a longer list. | The workbook claims it rolls forward by changing dates, but trade formulas stop at a fixed row and could silently undercount next time. |
| Why this grade | The client sheet is correct and ready to sign, with the tricky adjustments and new disclosures handled. The workbook makes checking every number easy. Its one real flaw affects only future issues, not this mailing. | The sheet is ready to sign and mail: figures are right, notes explain unusual items, disclosures are current. The workbook makes checking easy. Its known faults affect future reuse and two copied opening lines, not this issue. | The quote sheet can be signed and mailed as is: figures, merger value, notes and disclosures are right. The workbook makes checking easy. Its flaws affect only future issues or are trivial, and most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 10 rows of the Quotes table from the quotes file, the 311 prints, the dividend master and No. 51: bid/ask, last sale, change, range, volume (2 canceled trades excluded), dividend and yield all agree
- Recomputed the bank table (8 issuers) and the other-issues table (2 issuers) from the packet: every printed figure agrees, including the CSVF and MNCS twelve-month roll-forwards, CJBK preferred stock and the RBYV 5% adjustment
- CMSP 30-day rule: last sale is 42 days old, so the \$58.00 midpoint marked m is correct; MNCS at 17 days correctly uses its last sale
- Merger value: 0.85 x 33.10 + 19.00 = 47.135, printed as \$47.14; the release's \$47.39 at \$33.40 also reproduces
- Checked the facts and figures in all ten issuer notes against the packet: no wrong figure found; all are 72 to 76 words and expectations are attributed to the companies
- Compared 'How to read this sheet' and the disclosures word for word with No. 51: definitions unchanged; CMSP market making, CSVF ownership and the merger statement are correctly added; approval line is blank
- Compared the workbook inputs with the source files: all 311 prints and 41 dividends match, and the packet figures and page numbers are found on the cited pages
- Recalculated the workbook in LibreOffice: no values changed and no errors; calculation tabs are live formulas
- Stress-tested the workbook with an extra print in row 316 and a 3-word note: neither was picked up and the Guide still said 'All 92 checks OK'
- Looked at all PDF page images and the workbook page images supplied: nothing clipped, overlapping or unreadable

Inspector 2:

- Recomputed all three tables from the CSVs, packet and master (price, change, volume, dividend, yield, EPS, P/E, tangible book, market cap, NPAs, returns, EBITDA, debt ratios): every printed figure agrees
- Edge cases: CMSP 58.00m midpoint (last sale 42 days old), RBYV 5% stock dividend on EPS, shares and No. 51 price, two canceled prints excluded, LMHI/CSVF/CMSP/MNCS dividends by declaration date, OWYH nil, CJBK preferred excluded, CSVF and MNCS rolling twelve months: all right
- Lemhi deal value: 0.85 x 33.10 + 19.00 = 47.135, printed as \$47.14: right
- Checked every fact and number in the ten issuer notes against the packet: no wrong figure found; company expectations are attributed; body lengths are 72 to 76 words
- Compared 'How to read this sheet' with No. 51: text identical
- Disclosures against the master: CMSP market making, CSVF ownership, SNKC placement and the no-role merger statement are all present; approval line is blank
- Workbook inputs: all 311 prints and all dividends match the source files; packet figures and page references I checked against the packet are correct
- Workbook formulas: full recalculation matches the stored values, no errors, no typed numbers on the Calc tabs or Sheet\_52
- Changed inputs in a copy: price and change formulas respond, but the note-length check still says OK for a three-word note
- Looked at all three PDF pages: legible, no overlap or clipping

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
