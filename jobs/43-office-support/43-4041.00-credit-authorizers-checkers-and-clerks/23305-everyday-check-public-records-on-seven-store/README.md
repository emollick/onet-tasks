# Check public records on seven store guarantors

[All jobs](../../../README.md) › [Office support](../../README.md) › [Credit Authorizers, Checkers, and Clerks](../README.md) › everyday assignment for O\*NET task 23305

> **O\*NET task:** Examine city directories and public records to verify residence property ownership, bankruptcies, liens, arrest record, or unpaid taxes of applicants.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check seven store owners' homes, taxes, judgments, liens and bankruptcies against county and court records, and fill in the grocer's public records workbook. |
|:---|:---|
| Employer (invented) | Quiver River Grocer Company, Indianola, MS |
| To hand over | Excel workbook with batch log and seven guarantor check forms |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Bergstrom, Credit Manager  
> **To:** Credit Desk  
> **Date:** Thursday, November 12, 2026, 8:20 AM  
> **Subject:** FW: Seven new accounts for the Thanksgiving trucks
>
> Good morning!
>
> Arthur has had a good couple of weeks, and all seven of these need their public records check before I can open anything. Would you take the batch, please? The courthouse pulls came back Tuesday, so everything you need is in the folder.
>
> Please send me the finished CR-14 workbook (.xlsx), with the batch log filled in and a tab for each of the seven guarantors. This is week 46, so name it PRC_2026-46.xlsx. CD-07 is in there too if you want to look up a code.
>
> What I look at first is who really holds title to the house, whether the taxes are paid, and anything on the record that the guarantor didn't tell us. I'll make the credit decisions from your log, so just tell me what the record shows.
>
> Monday at noon would be perfect. Thank you so much for this. I know it's a busy stretch, and I appreciate you.
>
> Janice
>
> ---
>
> **From:** Arthur Reyes, Territory Sales <areyes@quiverrivergrocer.com>  
> **To:** Janice Bergstrom <jbergstrom@quiverrivergrocer.com>  
> **Date:** Friday, November 6, 2026, 4:47 PM  
> **Subject:** Seven new accounts for the Thanksgiving trucks
>
> Hi Janice,
>
> Here are the signed guarantor statements for my new stores:
>
> - Hannah Lucas, Lucas Corner Market, Ruleville
> - Randy Hamilton, Hamilton's Quick Stop, Cleveland
> - Priya Fernandez, Main Street Food Mart, Greenville
> - Leticia Martinez, La Esperanza, Indianola
> - Hassan Reed, Reed's Grill & Grocery, Greenwood
> - Rosa Carlson, Carlson's Cafe, Drew
> - Jessica Sorensen, Depot Deli, Merigold
>
> They're all hoping to be on the trucks that leave Thursday the 19th. They're good folks and I'd love to get them stocked for the holiday. Thanks for looking after them!
>
> Arthur

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CD-07\_public\_records\_check.docx](inputs/CD-07_public_records_check.docx) · Word document, 37 KB
- [CR-14\_public\_records\_check.xlsx](inputs/CR-14_public_records_check.xlsx) · Excel workbook, 10 KB
- [chancery\_index.xlsx](inputs/chancery_index.xlsx) · Excel workbook, 14 KB
- [city\_directory\_2025\_pages.pdf](inputs/city_directory_2025_pages.pdf) · PDF, 42 KB
- [guarantor\_statements.pdf](inputs/guarantor_statements.pdf) · PDF, 20 KB
- [judgment\_rolls.pdf](inputs/judgment_rolls.pdf) · PDF, 14 KB
- [land\_rolls\_2026.xlsx](inputs/land_rolls_2026.xlsx) · Excel workbook, 27 KB
- [statewide\_searches.pdf](inputs/statewide_searches.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PRC\_2026-46.xlsx](output/PRC_2026-46.xlsx) · Excel workbook, 43 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Janice,
>
> The finished CR-14 workbook is ready: the batch log and a tab for each of the seven guarantors. The record backs up two of the statements, Hannah Lucas and Priya Fernandez. The other five differ.
>
> | Guarantor | Who holds title | Taxes through 2025 | What the statement left out |
> |---|---|---|---|
> | **Lucas** | Hannah and her husband Daniel | Current | Nothing |
> | **Hamilton** | Randy alone | **Delinquent:** 2025 taxes sold 8/31/26 for \$1,451.92, not redeemed | The tax sale; a second deed of trust for \$18,500 (Magnolia State Home Lending); an open \$8,412.77 judgment to Mid-South Tobacco & Candy |
> | **Fernandez** | Priya and her husband Marco, by deed of 3/13/26 | Current | Nothing. The state tax lien she listed was released in 2024. |
> | **Martinez** | **Ramon and Elvia Martinez**; Leticia is not on the deed | Current | An open \$1,946.20 judgment to Leflore Regional Medical Center |
> | **Reed** | Hassan alone, both the house and the Moorhead rental | Current | **An open \$11,982.55 IRS lien** for 2021 and 2022, separate from the released one he mentioned |
> | **Carlson** | **Rosa has a life estate only.** She and her late husband deeded the house to Thomas W. Carlson and Karen C. Hollis in 2023. | Current | The 2023 deed. She did list her Chapter 13. |
> | **Sorensen** | Rents; the landlord she named is the owner | n/a | A 2019 Chapter 7 under her former name, Jessica Tate |
>
> - **Unconfirmed item:** There is an \$875.00 judgment against a "Leticia Martinez" in Washington County (2021-0302), with no address on the record. I kept it out of her open judgments. The court file may settle whether it is her.
> - **Same name, different person:** The \$31,870.22 IRS lien belongs to Randy **D.** Hamilton of Shaw, not our Randy L. The other look-alikes are marked X on the tabs.
> - **Lapsed judgments:** Hamilton (\$2,960.00) and Sorensen (\$3,377.15) each have a 2018 judgment with no satisfaction or renewal shown. They are past seven years, so I listed them but did not count them as open.
> - **Fernandez house:** The land index was pulled by guarantor surname. A lien filed only under the sellers' name, Whittington, would not show in it.
>
> The court and land records run through November 6, so anything filed or paid since then, including a redemption on the Hamilton house, won't show. I left "Checked by / date" blank on the log and all seven tabs for you to complete.
>
> The workbook is at `output/PRC_2026-46.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked titles, taxes, mortgages, judgments, liens and bankruptcies against the source records, and they agree. Undisclosed items are flagged and namesakes ruled out. The blank "checked by" box changes no credit decision.
- **Nothing** (counts). Ownership, taxes, liens, judgments and bankruptcies match the courthouse records for all seven people, and undisclosed items are clearly flagged. The empty "checked by" box changes no credit decision and can be initialed when filed.
- **Nothing**. Titles, taxes, mortgages, judgments, liens and bankruptcies match the source records, and undisclosed items and namesakes are handled correctly. The empty "Checked by" box changes no credit decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Checked by / date" box is empty on the batch log and all seven guarantor tabs, and nothing says it was left for someone to sign. A finished form should show who made the check and when, or flag the gap. *(missing)*

The verdict: The workbook reports title, taxes, liens, judgments and bankruptcies correctly for all seven guarantors, separates out people with similar names, and catches what they left off their statements. The only flaw is that the \"Checked by / date\" boxes are blank without explanation.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every trap in the records: same-name strangers, lapsed judgments, a life estate, a bankruptcy under a maiden name, and a deed newer than the roll. | It gets title, taxes and undisclosed items right for all seven guarantors, separating same-name strangers from the real person with a cited source each time. | It gets every ownership, tax, lien and identity call right, including the life estate, the former-name bankruptcy and the look-alike names. |
| What holds it back | The "Checked by / date" box is blank on every tab with no note that a signature is still needed. | The "Checked by / date" box is blank on all eight sheets with no note, and the log's remarks are dense to read. | The "Checked by / date" box is blank on every sheet and not flagged, and the log remarks are dense. |
| Why this grade | I checked the key titles, taxes, liens, judgments and bankruptcies against the source records and they agree. Undisclosed items are flagged with references, and no credit advice is given. Only the unsigned checker box needs filling in. | The entries I checked against the courthouse records held up, including easily missed ones: a life estate, a former-name bankruptcy, lapsed judgments and look-alike names. The manager can decide from it; only a sign-off box is blank. | I checked its figures against the land, court and lien records and they matched. It catches every undisclosed problem, separates namesakes, follows the desk procedure and makes no credit recommendation. Only an unsigned check box is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Titles, taxes, liens, judgments and bankruptcies match the source records, and look-alike names are correctly separated. The cover note's slightly early cut-off date for tax payments changes no decision, and the workbook has it right.
- **Nothing** (counts). Ownership, taxes, debts and undisclosed items match the courthouse records for all seven people, and look-alike names are correctly separated. The message's slightly wrong tax cut-off date changes no decision, and the workbook has it right.
- **Nothing**. Owners, taxes, debts and bankruptcies match the courthouse records for all seven people, and the undisclosed items are flagged. The message's cut-off date for one tax payment is three days early, but the workbook has it right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says a tax redemption on the Hamilton house after November 6 would not show. The tax receipts were pulled November 9, so that is the right cut-off. The workbook gives the correct date, and the gap is one weekend. *(fact or figure)*

The verdict: The workbook correctly reports title, taxes, liens, judgments and bankruptcies for all seven guarantors, and catches everything they left out. The only slip is in the cover message, which dates the property tax records November 6 instead of November 9.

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
| What it does best | It catches every title problem, tax sale, undisclosed lien and look-alike name, each with a book, page or case number to pull again. | It catches every hidden title, tax, lien and bankruptcy problem, separates look-alike names correctly, and cites a source for each finding. | It catches every hidden record problem, separates look-alike names correctly, and gives a book, page or case number so each item can be pulled again. |
| What holds it back | The cover message gives the wrong cut-off date for a tax redemption, and the log's remarks are dense to read. | The remarks on the batch log are dense, and the cover message slightly misstates the tax-record cut-off date. | The log's remarks are dense, and the cover message slightly misstates the cut-off date for a tax redemption. |
| Why this grade | The entries I checked against the courthouse records matched. It found the hidden liens, the house sold for taxes and the two guarantors without full title, and left the credit decision to the manager. Most clerks would miss something. | I checked the findings against the courthouse records and they held up. It follows the company's procedure, makes no credit recommendation, and opens with the title, tax and disclosure answers the manager asked for. Most clerks would miss something. | The entries I checked against the source records matched. It found the life estate, the tax sale, the undisclosed liens and the old bankruptcy, followed the office procedure, and left the credit decisions to the manager. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out title for all 7 from the land rolls and chancery index: JO, SO, JO, FO, SO, LE, RN. All match the log. Fernandez correctly uses the 3/13/2026 deed over the older roll.
- Checked every 2023-2025 tax amount, date and sale on the tabs against the land rolls: all match. Hamilton 2025 is sold and not redeemed; Reed's Walnut St 2024 sale was redeemed.
- Traced deeds of trust and cancellations by book/page: open counts 1, 2, 1, 0, 0, 0, n/a are right.
- Searched all 5 judgment rolls under current and former names: open, lapsed, satisfied, U and X items are all present and correctly classed. The seven-year lapse dates are right.
- Checked federal and state tax liens and releases: Reed's \$11,982.55 is open, his \$23,604.18 and Fernandez's \$6,218.40 are released, and the \$31,870.22 belongs to Randy D. Hamilton.
- Checked the bankruptcy search by name and SSN last 4: Carlson and Sorensen/Tate are logged, Reed's 2015 case is in Notes only, and Hannah E. Lucas is marked X. All correct.
- Compared directory quotations and page numbers with the PDF: they agree.
- Compared the workbook with the blank CR-14: labels, sections and dropdowns are intact, there is one log plus 7 tabs, and the file name is right.
- Rendered all 8 sheets and looked closely at the log and four tabs: no text cut off or overlapping.
- Compared the cover message with the workbook and sources: it agrees except for the cut-off date given for tax redemptions.

Inspector 2:

- Worked all seven guarantors from the inputs before comparing: ownership codes, open deeds of trust, open judgments, tax liens and bankruptcies on the log all match my results.
- Compared all 21 tax-year rows (amount and date) with the land rolls by script: all match, including Hamilton's unredeemed 2025 sale and Reed's redeemed 2024 sale.
- Checked the seven-year rule: Hamilton 2018-0098 and Sorensen/Tate 2018-0412 have lapsed; Hamilton 2023-0217 and Martinez 2022-0641 are open. All are handled correctly.
- Checked the ten-year bankruptcy rule: Reed's 2015 Chapter 13 is in Notes and off the log; Carlson 2017 and Sorensen/Tate 2019 are on the log. Correct under CD-07.
- Checked C/U/X matching: Randy D. Hamilton, Hannah E. Lucas, Rosa M. Carlson and Jessica K. Sorensen are excluded with reasons; the \$875 Leticia Martinez judgment is U and kept out of the totals. Correct.
- Checked titles against deeds: Fernandez by the 03/13/2026 deed over the roll, Carlson life estate by 2023/0426, Martinez not on title. Correct.
- Checked directory quotations and page numbers against the PDF: all match.
- Checked deed and lien book/page references, parcel numbers, true values and homestead codes: all match.
- Checked the file name, the seven tabs, the template labels and the dropdowns: all in place, and no credit recommendation was made.
- Rendered the workbook and read the log and the Fernandez, Martinez, Carlson and Sorensen tabs at full size, and viewed the supplied Hamilton and Reed page images: no cut-off or overlapping text seen.
- Compared the cover message with the workbook and inputs: its figures and names agree; one cut-off date is loosely stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hannah Lucas: code JO. Daniel R & Hannah M Lucas, Sunflower parcel 086-14-1-079.00, WD 08/14/2020 Bk/Pg 2020/2377; taxes current 2023-2025; one open deed of trust (First Delta, \$84,000, 2020/2378), as stated; no judgments or liens. Ch. 7 case 21-11276 is Hannah E. Lucas of Tupelo, SSN 9023, so match X. No differences.
   - The work **agrees**
2. Randy L. Hamilton: code SO, Bolivar 2nd parcel 31B-23-620. 2025 tax of \$1,349.46 sold 08/31/2026 for \$1,451.92, not redeemed, so Delinquent. One open judgment, \$8,412.77 (2023-0217, Mid-South Tobacco & Candy). The \$2,960.00 judgment (2018-0098, rendered 03/09/2018, not renewed) lapsed 03/09/2025. Two open deeds of trust; the \$18,500 Magnolia State one (2022/1033) is not on his statement. He answered No to judgments and past-due taxes. Randy D. Hamilton of Shaw (FTL \$31,870.22, judgment \$4,115.60, two parcels) is match X.
   - The work **agrees**
3. Priya S. Fernandez: code JO by deed. The roll still shows Whittington (ownership at 1/1/2026), but WD 03/13/2026, Washington 2026/0760, conveys 2217 Cypress Ln to Marco A & Priya S Fernandez. Taxes current; one open deed of trust (Delta Heritage, \$121,500, 2026/0761). State sales tax lien 418826, \$6,218.40, released 03/27/2024, so zero open liens. No differences.
   - The work **agrees**
4. Leticia G. Martinez: code FO. Title to 308 Catchings is in Ramon & Elvia Martinez (Sunflower 061-14-2-069.00, WD 2011/1693); no deed to her, and the directory lists her as a roomer (r). Taxes current, no open deed of trust. One open confirmed judgment, \$1,946.20 (Leflore 2022-0641, matched on former address 1109 Poplar). Washington 2021-0302, \$875.00, has no address, so U, 1 unconfirmed. She stated Own and no judgments, so differences Y.
   - The work **agrees**
5. Hassan A. Reed: code SO, home Leflore 142N 22 038; rent house Sunflower 133-35-1-019.00 also in his name. Taxes current; the rent house's 2024 tax was sold 08/25/2025 and redeemed 02/11/2026. 2021 FTL of \$23,604.18 (2021/1444) released 08/06/2024; a second FTL, \$11,982.55 (2024/2806, filed 09/24/2024), is open and not disclosed. \$5,230.00 judgment satisfied 02/15/2022. Ch. 13 case 15-10488 (filed 02/11/2015) is over 10 years old: Notes only. Home deed of trust cancelled 03/19/2025.
   - The work **agrees**
6. Rosa J. Carlson: code LE. WD 02/09/2023 (Sunflower 2023/0426) conveyed the house to Thomas W Carlson and Karen C Hollis, reserving a life estate; roll shows L/E. Taxes current, no open deed of trust. Ch. 13 case 17-11843 filed 05/17/2017, discharged 06/22/2022, disclosed. Differs only on title. Rosa M. Carlson of Greenwood (judgment \$2,210.00) is match X.
   - The work **agrees**
7. Jessica A. Sorensen: code RN. Owner of record of 520 Robinson Dr is Crosstie Properties LLC, the landlord she named. Under former name Tate: Ch. 7 case 19-10921, filed 03/05/2019, discharged 06/18/2019 (SSN 8845), although she answered No to bankruptcy, so differences Y. \$3,377.15 Leflore judgment 2018-0412, rendered 09/20/2018, lapsed 09/20/2025, so zero open. Jessica K. Sorensen of Greenville (\$1,310.45) is match X.
   - The work **agrees**
8. Batch totals: two open confirmed judgments, \$10,358.97 (\$8,412.77 + \$1,946.20); one open tax lien, \$11,982.55; one guarantor with delinquent property tax (Hamilton); one unconfirmed item (Martinez); five of seven differ from their statements (all but Lucas and Fernandez).
   - The work **does not give this**: No batch totals stated or requested; the log's individual rows add up to these figures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
