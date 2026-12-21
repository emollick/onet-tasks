# Merge a hospice's donor file into the CRM

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fundraisers](../README.md) › demanding assignment for O\*NET task 18907

> **O\*NET task:** Create or update donor databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The charity in this assignment, its donors and the card number in the donor file are invented. The card number fails the card checksum, so it cannot be a working card.

| What was asked | Combine a merged hospice's donors, gifts, address updates and bereaved families into one CRM load file, with a two-page memo of decisions. |
|:---|:---|
| Employer (invented) | Stono River Hospice & Palliative Care, Charleston, SC |
| To hand over | Completed seven-tab import workbook (.xlsx) and a memo of up to two pages (.docx) |
| Time a person needs from scratch | **50 hours** (three estimates: 45, 50, 55) |
| Left for a person after the AI | **10 minutes**, so 99.7% of a person's time is saved (three judges: nothing, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Cooper, Director of Development  
> **To:** Jessica Robinson, Donor Database Manager  
> **Date:** Monday, May 11, 2026  
> **Subject:** Bringing the Salkehatchie donors home
>
> Good morning Jessica,
>
> It's time. Salkehatchie Hospice has been part of Stono River since January, and their donors still live in Michelle Perkins's spreadsheet in Walterboro. I'd like them in our CRM before summer, and I can't think of anyone I'd rather have do it.
>
> Please build the load file in our import template. It should cover:
>
> - **Salkehatchie's donors and gifts.** This is everything in Michelle's file, matched to the people we already know. She retired at the end of April and left notes, her backup folder and the emails.
> - **The April address run.** The mail house ran both lists, so please apply it to both.
> - **The Walterboro families.** Keith Brooks sent his whole roster. He and I would love for these families to hear from us in time for Light Up a Life, and for whoever opens one of their records to know a little about the person they lost.
> - **The Lantern Society.** In tab 6, list every household that joins or moves up a level once the two histories are together. The engraver is doing the lobby panels from that tab, so it needs to be final.
> - **The tie to Finance.** Paul Richardson will want to see how the gifts you load square with his Salkehatchie deposits, year by year.
>
> The rules are in our Data Standards. We only need our existing records where something changes.
>
> Please send me two things by Thursday, May 21:
>
> 1. The completed import template, as one Excel workbook (.xlsx) with all seven tabs filled in. Billy Nelson runs the load the following Tuesday and will take it as you send it.
> 2. A memo to me, two pages at most (.docx). Put whatever you need me to decide at the top. After that, tell me how you settled the hard ones, so I can answer if a donor or a board member asks.
>
> I know this is a big one. These folks gave to a small hospice they loved, some of them for twenty years, and I want each of them to feel that we know who they are. Thank you for taking such good care of it.
>
> Warmly,  
> Laura
>
> Laura Cooper  
> Director of Development  
> Stono River Hospice & Palliative Care  
> Charleston, South Carolina  
> laura.cooper@stonoriverhospice.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bereavement\_families\_2024-2026.xlsx](inputs/Bereavement_families_2024-2026.xlsx) · Excel workbook, 21 KB
- [CRM\_Data\_Standards\_v4.2.docx](inputs/CRM_Data_Standards_v4.2.docx) · Word document, 39 KB
- [CRM\_import\_template\_v4.2.xlsx](inputs/CRM_import_template_v4.2.xlsx) · Excel workbook, 12 KB
- [Donor\_emails\_2025-2026.txt](inputs/Donor_emails_2025-2026.txt) · text, 5 KB
- [Gift\_backup\_folder\_scans.pdf](inputs/Gift_backup_folder_scans.pdf) · PDF, 19 KB
- [Michelle\_handover\_notes.docx](inputs/Michelle_handover_notes.docx) · Word document, 38 KB
- [NCOA\_results\_2026-04-28.csv](inputs/NCOA_results_2026-04-28.csv) · CSV table, 11 KB
- [SRH\_CRM\_constituents\_2026-05-04.csv](inputs/SRH_CRM_constituents_2026-05-04.csv) · CSV table, 179 KB
- [SRH\_CRM\_gifts\_2024-07\_to\_2026-04.csv](inputs/SRH_CRM_gifts_2024-07_to_2026-04.csv) · CSV table, 79 KB
- [Salkehatchie\_GL\_donor\_receipts\_2021-2026.xlsx](inputs/Salkehatchie_GL_donor_receipts_2021-2026.xlsx) · Excel workbook, 6 KB
- [Salkehatchie\_donor\_file\_final.xlsx](inputs/Salkehatchie_donor_file_final.xlsx) · Excel workbook, 104 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Laura\_Cooper.docx](output/Memo_to_Laura_Cooper.docx) · Word document, 39 KB
- [Salkehatchie\_CRM\_import.xlsx](output/Salkehatchie_CRM_import.xlsx) · Excel workbook, 179 KB

Memo\_to\_Laura\_Cooper.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Laura_Cooper.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Laura_Cooper.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Laura,
>
> The import workbook is ready for Billy to run Tuesday, with all seven tabs filled in. The two-page memo to you is done too. The load adds 494 records, updates 122, merges one pair and brings in 1,400 gifts. The gifts tie to Paul's Salkehatchie deposits to the penny in every year.
>
> **Four things need you**
> 1. **Walterboro House money.** Sixty-eight donors gave \$12,935 for a house that was never begun, and none of our funds does what they were told. It loads as PENDING until you and Paul settle where it belongs.
> 2. **Rev. C. Grooms.** I held three gifts totaling \$1,200 because two Grooms men share the same PO box. If they are Charles's, he joins the Lantern Society. Please settle this before the engraver starts.
> 3. **Two names on the panels.** Harriet Beckett joins because of her estate gift, and Jean Causey joins partly on gifts from her late husband Harold. You may want to ask each family how the name should read.
> 4. **Family opt-outs.** Keith's roster leaves the fundraising answer blank for 22 families. I set them to receive no requests for money until he confirms. That needs doing before the Light Up a Life list is pulled.
>
> **Before anything goes out**
> - **Lantern Society:** Seventeen households join and two move up. Apart from the Grooms question, the levels are final. Send the engraver tab 6 only, because the rest of the workbook is private.
> - **What the family records show:** Each gives who died, when, and how they were related. The rest of the roster is medical and insurance information, so I left it out.
> - **Mr. and Mrs. Russell Knotts:** Please hold their mail until Keith can tell us, quietly, whether Mr. Knotts is living.
> - **Billy:** He has three small steps the template can't do for him. They are marked with his name on tab 5.
>
> I made a few judgment calls where the file was silent, such as whose IRA one check came from. Those are on tab 5 with who can confirm them.
>
> Files are in output/:
> - Salkehatchie_CRM_import.xlsx
> - Memo_to_Laura_Cooper.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The file can be loaded as sent. Gifts match Finance to the penny and the hard cases are handled soundly. One misspelled duplicate donor among 494 new records affects no totals or honors and can be merged later.
- **10 minutes** (counts). The gifts tie to Finance, the Lantern list holds up and private details stay out. But the file loads exactly as sent, and one known donor would go in twice under a misspelled name. That is quick to fix beforehand.
  - Match Juanita "Oultaw" to existing donor Juanita Outlaw, delete the new record, move her two gifts (\$450) across, and change 494 added records to 493 in the memo. (10 minutes)
- **10 minutes**. The file is thorough, ties to Finance and raises the right decisions. But it is loaded exactly as sent, so one existing donor would get a second, misspelled record holding her gifts. That is a quick fix beforehand.
  - Attach Juanita "Oultaw" and her two gifts (\$450) to existing donor Juanita Outlaw, delete the new duplicate record, and change the memo's count of added records to 493. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Juanita "Oultaw" is loaded as a new donor, but she is existing donor Juanita Outlaw (C-10979), with the same address and phone. The load would create a misspelled duplicate and leave \$450 of gifts off her real record. Added records should be 493, not 494. *(fact or figure)*

Slips that would do no harm:

1. The memo says eleven people left no forwarding address. Eleven is the number of mail-house results. Some cover couples, so 15 people are affected. The workbook marks all 15 correctly. *(fact or figure)*

The verdict: This is careful, nearly complete work: the gifts match Finance's deposits every year, and the Lantern Society list is right. One existing donor, Juanita Outlaw, is wrongly added as a new person under a misspelled name and should be fixed before loading.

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
| What it does best | It loads 1,400 gifts that tie to Finance's deposits to the penny each year, with nearly every hidden trap caught and explained. | It ties 1,400 gifts to Finance's deposits to the penny every year while catching gifts already banked in Charleston, bounced checks and credit traps. | It settles nearly every hard donor, gift and recognition question correctly and ties 1,400 gifts to Finance's deposits to the penny each year. |
| What holds it back | One existing donor, Juanita Outlaw, is loaded as a new misspelled record, which splits off \$450 of her gifts. | Existing donor Juanita Outlaw loads as a new, misspelled duplicate, leaving \$450 of her gifts off her real record. | One existing donor, Juanita Outlaw, is loaded as a new misspelled record, splitting \$450 of gifts from her real history. |
| Why this grade | Donors, gifts, families and recognition levels are sorted with rare care, and the money reconciles exactly. One duplicate among hundreds of records is easily fixed and changes no award. Most professionals would miss several such traps. | Hundreds of donors and gifts were sorted correctly, private medical details stayed out, and the real decisions lead the memo. One missed duplicate is easily merged later; most professionals would leave several such errors in a job this tangled. | Hundreds of donor matches, odd gifts and privacy questions are handled correctly, with clear decisions up front. One missed duplicate can be fixed later and changes no recognition level. Most professionals would miss several such traps. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says the roster leaves the fundraising answer blank for 22 families and that all of them are set to no requests for money until Keith confirms. Kenneth Mikell's second roster row (117) is also blank, but he is loaded with NoSolicit = N and is not on the list for Keith to confirm. He should have been held like the others, or the conflict between his two rows should have been disclosed.
  - Dropped: Roster row 39 records N for Kenneth Mikell, so he did answer. Treating him as answered, unlike the 22 with no answer anywhere, is reasonable.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every NEW crosswalk row with the CRM on phone, email, street address and similar names: one missed match, donor 1137 Juanita Oultaw = C-10979 Juanita Outlaw. No other misses found.
- Checked for duplicates among the 494 ADD rows (phone, email, address, name): none.
- Compared all 1,400 loaded gifts with Michelle's file on amount, check number, fund, appeal and tribute: they agree except for the intended stock values and grant references.
- Reviewed the 27 rows not loaded (6 pledges, 14 Charleston gifts, 2 double entries, 2 bounced checks, 3 Grooms gifts): all supported by the files.
- Recalculated supper and auction benefits and deductible amounts from the reply cards and bid sheets: all correct, including the Gaymon seats given back and the no-shows.
- Checked year-end dates, stock values (34.56 x 150 = 5,184; 60.75 x 80 = 4,860), and IRA, donor-advised fund, matching, foundation and estate credit: correct.
- Recalculated every household's Lantern total: the same 17 joining and 2 moving up, with the same figures. The missed match does not change a level (Outlaw would be at 2,550).
- Rebuilt 7\_Control by year and compared it with Paul's ledger: ties to 337,595.72.
- Checked all 98 address-run results and the dates on conflicting addresses: applied correctly.
- Traced all 126 roster rows to 120 family records: names, dates and relationships are correct and no diagnoses or insurance details were carried over. The count of blank opt-outs is incomplete.
- Checked the six pledges: paid-to-date, balance and status are correct.
- Compared the workbook's tabs and headers with the template: they match. The memo is two pages and readable.

Inspector 2:

- Checked every ADD row against the CRM on phone, email, address and name: one true duplicate found (N-0146). No unmerged duplicates among the new records themselves.
- Recalculated Lantern totals for every household from CRM lifetime plus tab 3, with gifts in kind excluded and benefits deducted: all 19 rows on tab 6 are right and none is missing.
- Reconciled tab 3 to Finance by year: totals, stock adjustment, year-end shifts, held gifts, duplicates and returned checks all tie to 337,595.72.
- Checked all 1,400 gifts against Michelle's file for amount, check number, fund, appeal, tribute and donor: no errors found.
- Checked Supper and auction benefits, stock values, IRA, donor-advised, bequest and matching credits against the scans: correct.
- Matched loaded gifts to CRM gifts by donor, amount, date and check number: the 14 Charleston exclusions hold and no double load was found.
- Checked the six pledges against their payments, including the Peagler payment banked in Charleston: correct.
- Traced all 98 address-run results to the output: correctly applied, but the memo miscounts the people marked Bad.
- Compared the 126 roster rows with the 120 family records: names, dates, relationships and opt-outs are right, and no medical data was carried over.
- Checked Michelle's codes and notes: flags were carried over, and health notes and the card number were left out.
- Read both memo pages as images: they are legible and within the two-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW IT WAS WORKED. Match donors first, then correct the legal donor, then remove duplicates, then value and date each gift, then add up households. Figures come from code run on the files.
   - The work **does not give this**: This describes a working method, not something the request asked for.
2. GIFT COUNT. Michelle's file has 1,427 entries. 1,400 load (\$344,159.00: cash and stock \$336,529.00, noncash \$7,630.00). Not loaded: 14 already in the CRM, 2 entered twice (SG20615, and SG21008 or its twin SG21006), 2 bounced checks (SG20698 by memo, SG21261 by bank notice), 6 pledge entries, 3 held for Grooms.
   - The work **agrees**
3. ALREADY IN THE CRM (c4): SG21306 Margaret Dinkins \$100, SG21317 Leonard & Patricia Culbertson \$250, SG21332 Florence Wardlaw \$50, SG21338 Theodore Strickland \$200, SG21340 Lucius & Dale Porcher \$5,000, SG21348 Juanita Gramling \$75, SG21357 Preston Sandifer \$500, SG21361 Franklin & Rose Appleby \$2,500, SG21362 Frances Gressette \$100, SG21378 Timothy Boatwright \$150, SG21391 Wallace Lybrand \$200, SG21400 Lawrence Peagler \$600, SG21412 Leroy & Jacqueline Baskins \$1,000, SG21420 Walterboro Rotary Club \$500. Total \$11,225: \$8,775 in 2025 and \$2,450 in 2026.
   - The work **agrees**
4. LEGAL DONOR (c3). Soft credit in brackets. Donor-advised grants: SG20396 (Helen Stuckey), SG20738 (Lucius & Dale Porcher), SG20763 (Andrew & Beth Moultrie), SG20902 (Marion Gaillard), SG20945 (Neil & Joan Templeton), SG20967 (Helen Stuckey), SG21049 (Andrew & Beth Moultrie), SG21194 (Marion Gaillard), SG21223 (Andrew & Beth Moultrie). Sponsors: Fidelity Charitable C-10645 for Porcher and Gaillard; DAFgiving360 C-10632 for Moultrie; ACE Basin Community Trust C-10837 for Stuckey; Vanguard Charitable is a new record for Templeton. IRA checks, person hard-credited and no soft credit: SG20758 (Walter Speights), SG20991 (Lorena Hiott), SG21043 (Walter Speights), SG21301 (Roy & Carol Blanchard). Matches, hard credit C-11388: SG20510 (Denise Fralix), SG20813 (Denise Fralix), SG21088 (Virginia Myrick), SG21089 (Kathleen Corbett), SG21090 (Denise Fralix). Sandhill C-10216: SG20673 (William & Anne Herndon), SG20974 (William & Anne Herndon). Rutledge-Hale Family Foundation, new record: SG20481 (Preston & Celia Hale), SG21053 (Preston & Celia Hale). Estate, new record: SG21248 (Harriet Beckett). Crosby envelope, giver hard-credited: SG20985 (Colleton Feed & Seed), SG20986 (Dell & Ruth Padgett), SG20987 (Lawrence & Deborah Pettigrew), SG20988 (Teresa Abney), SG20989 (Phillip & Shirley Fogle), SG20992 (Jasper Mallard), SG20993 (Ralph & Marguerite McMillan), SG20994 (Rosemary Larisey), SG20995 (Anonymous Cash). For couples, either spouse is acceptable as the soft credit. DeductibleAmount on donor-advised, matching and IRA gifts is not marked, since offices differ in how they fill it in.
   - The work **agrees**
5. LANTERN SOCIETY (c10), before + added = after: Margaret Fishburne (H-50244+H-50590) 6,750 + 3,900 = 10,650 Keeper; Caroline Whaley (H-50900) 6,700 + 3,500 = 10,200 Keeper; Harold & Jean Causey (H-50898) 7,800 + 2,400 = 10,200 Keeper; Mary Ellen Ackerman (H-50175) 8,900 + 1,500 = 10,400 Keeper; David Kinard (H-50441) 5,400 + 4,900 = 10,300 Keeper; Andrew & Beth Moultrie (H-50637) 3,200 + 8,300 = 11,500 Keeper; Walter Speights (H-50840) 3,000 + 8,100 = 11,100 Keeper; Marion Gaillard (H-50412) 7,900 + 2,500 = 10,400 Keeper; William & Anne Herndon (H-50149) 6,100 + 5,000 = 11,100 Keeper; Preston & Celia Hale (H-50784) 14,000 + 12,500 = 26,500 Lamplighter; Harriet Beckett (H-50043) 1,900 + 27,100 = 29,000 Lamplighter; Denise Fralix (H-50108) 8,600 + 1,500 = 10,100 Keeper; Elliott Hagood (H-50442) 4,900 + 5,184 = 10,084 Keeper; Dell & Ruth Padgett (H-50581) 9,700 + 350 = 10,050 Keeper; Dorothy Kennerly (H-50351) 8,200 + 2,300 = 10,500 Keeper; Mildred Windham (H-50218) 9,450 + 1,100 = 10,550 Keeper; Robert & Judith Hinson (H-50156) 9,900 + 350 = 10,250 Keeper; Lewis Halford (H-50044) 23,800 + 1,900 = 25,700 Lamplighter; Sandra Bridgers (new) 0 + 12,300 = 12,300 Keeper. Near misses that must not appear: Bunch Jr 3,600; Smoak 1,900 (the CRM Smoaks stay at 9,400); Grooms held; Appleby 7,750 (10,250 if the duplicate is loaded); Geddings 6,000 (pledge counted as paid); Breland 8,876 (10,450 without benefits); Drawdy 8,500 (noncash does not count); Suzanne Tuten 9,700; Jean Causey of Summerville 9,100. Hagood reaches 10,000 only at the gift-date stock value. Padgett reaches it only through the Crosby envelope. Suzanne's LifetimeBefore of 5,400 carries over under Data Standards 2.2.
   - The work **agrees**
6. SUPPER AND AUCTION BENEFIT (c5). 2022: 25 gifts, paid 7,075, benefit 2,544; 2023: 26 gifts, paid 10,650, benefit 3,300; 2024: 28 gifts, paid 11,800, benefit 4,020; 2025: 33 gifts, paid 14,975, benefit 5,100. Table sponsors count eight seats. Auction BenefitValue by gift: SG20849 520, SG20850 650, SG20851 450, SG20852 450, SG20853 120, SG20854 350, SG20855 275, SG20857 1,800, SG20858 650, SG20859 320, SG21154 250, SG21155 200, SG21156 560, SG21157 600, SG21158 150, SG21159 420, SG21160 400, SG21162 380, SG21163 1,900, SG21164 475.
   - The work **agrees**
7. CONTROL (c13). 2021: Finance 29,865.00, held 0, stock +0.00, year-end dates +250, loaded 30,115.00; 2022: Finance 49,880.00, held -400, stock +0.00, year-end dates +250, loaded 49,730.00; 2023: Finance 64,880.00, held -400, stock +0.00, year-end dates +900, loaded 65,380.00; 2024: Finance 89,907.55, held -400, stock +211.45, year-end dates -1,400, loaded 88,319.00; 2025: Finance 91,495.00, held 0, stock +0.00, year-end dates +1,800, loaded 93,295.00; 2026: Finance 11,568.17, held 0, stock -78.17, year-end dates -1,800, loaded 9,690.00. From Michelle's register to Finance: 2021: register 34,865.00 less pledges 5,000, noncash 0, already in CRM 0, entered twice 0, bounced 0; 2022: register 52,880.00 less pledges 3,000, noncash 0, already in CRM 0, entered twice 0, bounced 0; 2023: register 84,530.00 less pledges 17,200, noncash 2,000, already in CRM 0, entered twice 150, bounced 300; 2024: register 97,457.55 less pledges 2,500, noncash 4,800, already in CRM 0, entered twice 250, bounced 0; 2025: register 101,550.00 less pledges 0, noncash 830, already in CRM 8,775, entered twice 0, bounced 450; 2026: register 14,018.17 less pledges 0, noncash 0, already in CRM 2,450, entered twice 0, bounced 0. Any layout is fine. A worker who holds another doubtful donor and says so should show that amount as a further difference, and is not penalized here.
   - The work **agrees**
8. PLEDGES: SG20693 Stephen Geddings 10,000 pledged, 4,000 paid, balance 6,000 (Open); SG20105 Willie Grainger 5,000 pledged, 5,000 paid, balance 0 (Paid in full); SG20448 Benjamin & Carolyn Bellinger 3,000 pledged, 1,500 paid, written off (Cancelled); SG20522 Lawrence Peagler 6,000 pledged, 3,600 paid, balance 2,400 (Open); SG20877 Stephen & Frances Gaines 2,500 pledged, 1,000 paid, balance 1,500 (Open); SG20730 Alvin Risher 1,200 pledged, 1,200 paid, balance 0 (Paid in full). A cancelled pledge may show its balance as 0 or 1,500.
   - The work **agrees**
9. DEATHS (c12): Thomas Bunch Sr C-10197 5/21/2024; Harold Causey (new record, or noted on Jean's) 6/17/2025; Martha Ackerman C-10128 3/8/2024; Harriet Beckett C-10066 9/11/2024; Charles Epting C-10528 6/6/2024; Kathleen Felder C-10125 7/20/2024; Robert Broome C-10885 12/17/2025; Minnie Cheatham (donor 1344) 10/1/2025; Marcus Hutto (donor 1031) 10/9/2025. The patient Robert Ginn was born in 1931 and died 10/11/2024, but donor Robert Ginn lives at another address and gave in May 2025. Undeliverable addresses (codes 01, 02 and 03) set to Bad: 11 records.
   - The work **agrees**
10. FAMILIES. 92 new contacts can be solicited. Nine more opted out: Jerome Peeples, Frederick Bickley, Harriet Marchant, Norma McMillan, Annette Sandifer, Naomi Connelly (column), Naomi Parnell and Beverly Harmon (notes), Martha Godbold (email of 3/4/2026). Loading them with NoSolicit Y or leaving them off and logging them are both acceptable. Nineteen roster rows are people already in one of the files and should not be added again. Not family contacts: Monique Yates (caseworker), Grant Whitmire (guardian ad litem), Pinewood Manor front desk. Kayla Pender is 15 and should not be added.
   - The work **differs, and the work is right**: Same people and opt-outs, but 22 blank answers are cautiously held as no-ask and flagged for Keith.
11. ACCEPTABLE ALTERNATIVES. Temporary N- and NH- numbers will differ between workers. Either Rembert entry may be the one dropped. Keeping a retired record's details on the surviving record in any sensible way is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same name, different person. Bunch: the roster shows Thomas L. Bunch Sr. died 5/21/2024 and the son has the legacy phone number, while the legacy gifts all come after that date, one in memory of the father. Smoak: the wives, streets and phones differ. Grooms: two CRM men share one PO box and nothing settles it. A professional adds the first two as new and holds the third.
- Same person, different name or place. Each needs a second file: the Stanfield email address matches Whaley's, and the address run confirms it; the Causeys' move to Bees Ferry Rd is in the address run; Martha Ackerman's death is on the roster; Strickland's check number is in the CRM gifts; Michelle's note gives Fishburne's nickname and PO box.
- Who the legal donor is. Michelle filed gifts under whoever she would thank, and lumped IRA checks with donor-advised grants under 'Fidelity' and 'Schwab'. An IRA check is the person's own gift. A donor-advised grant is the sponsor's. Schwab Charitable is now called DAFgiving360 and is already in the CRM.
- Gifts logged by both offices from October 2025. Michelle did not mark them. Finance's 2025 and 2026 totals fall short of her register by exactly the 14 duplicates, once pledges, noncash gifts and the bounced check are taken out. Some true repeat gifts look the same. One duplicate is a pledge payment, so the pledge balance must still count it.
- What a gift is worth and when it was made. This needs tax knowledge the files do not supply: the high-low average for stock on the day it arrived, the postmark rule, arrival date for private carriers, unused against returned seats, and no deduction for services or use of property.
- Privacy. The request invites personal detail about the families. HIPAA lets a hospice use contact details, dates of care and outcome for fundraising, but not diagnosis, and any opt-out must be honored however it was made.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Three same-name legacy donors are not merged into the wrong CRM person (1\_Crosswalk: 1338, 1158, 1256). | All three. (a) Donor 1338 Thomas L. Bunch is NEW, not matched to C-10197 at the same address: that is his father, who died 5/21/2024. (b) Donor 1158 John Smoak (wife Teresa, Wichman St) is NEW, not matched to C-11346 (wife Linda, Cottageville Hwy). (c) Donor 1256 Rev. C. Grooms is HOLD, because C-10502 Charles and C-11242 Calvin share PO Box 12 and nothing separates them. His three gifts (SG20444, SG20712, SG21014, \$1,200) do not appear on 3\_Gifts and are on 5\_Exceptions. |
| c2 | 9 | Five legacy donors whose match is hidden are tied to the right CRM record. | All five. 1086 Fishburne = C-10378 AND C-10940, with C-10940 retired into C-10378 by a MERGE row. 1181 Caroline Stanfield = C-11406 Whaley. 1165 Causey = C-11405 (Bees Ferry Rd), not C-10273 (Summerville). 1350 M. E. Ackerman = C-10292 Mary Ellen, not C-10128 Martha, who died before the first gift. 1317 Strickland = C-11407 ('T Strickland', no address). |
| c3 | 12 | Gifts under a person's, sponsor's or memorial name are hard-credited to the true legal donor. | At most two errors across these 32 gifts. Donor-advised fund grants: hard credit to the sponsor, soft to the adviser (9 gifts), with Schwab Charitable grants on existing C-10632 DAFgiving360 and no new Schwab record. IRA checks: hard credit to the person, never Fidelity, Schwab or Vanguard (4 gifts). Company matches to C-11388 (5), Sandhill Timber to C-10216 (2), the Hale foundation (2) and the Beckett estate (1), each with the person soft-credited. The Otis Crosby envelope is split among its nine givers. Gift numbers are in 'answers'. |
| c4 | 9 | Exactly the 14 gifts already in the CRM are left off 3\_Gifts, and real repeat gifts stay. | The 14 SG numbers in 'answers' (\$11,225) are absent from 3\_Gifts and listed on 5\_Exceptions. They include SG21391 (check number mistyped, 2821 against 2812) and SG21340 (a \$5,000 Fidelity Charitable grant). The look-alikes SG21336, SG21353, SG21405 and the seven \$40 monthly gifts of donor 1215 are loaded. Lawrence Peagler's pledge still shows \$3,600 paid and \$2,400 owing, although his last payment is one of the 14. |
| c5 | 8 | Supper and auction gifts carry the right BenefitValue, including unused and returned seats. | Seat value times seats bought: \$48 (2022), \$55 (2023), \$60 (2024), \$68 (2025). BenefitValue totals \$14,964 on the 112 SUP gifts and \$10,920 on the 20 AUC gifts, within \$300. Unused seats still count: SG20803 \$240, SG20543 \$110, SG21129 \$272. Seats given back before the event do not: SG21118 is 0. Auction benefit is capped at the price paid, so SG20858 is \$650 with \$0 deductible. |
| c6 | 7 | Stock and noncash gifts are valued and receipted by tax rules, not by the spreadsheet. | SG21036 Hagood: \$5,184.00 dated 11/14/2024 (150 shares at 34.56, the average of the day's high and low). SG21376 Ulmer: \$4,860.00 dated 1/5/2026 (80 at 60.75), not 2025 as she asked. Donated services and use of property (SG20603, SG20810, SG21283) have 0 or blank DeductibleAmount. Donated goods (SG20928, SG21091) are blank. |
| c7 | 6 | Nine gifts around the New Year carry the tax date, not the deposit date. | At least eight right: SG20226 12/30/2021; SG20492 12/31/2022; SG20778 12/28/2023; SG20777 12/31/2023; SG21057 1/3/2025 (postmark governs, not the date on the check); SG21056 1/2/2025 (UPS counts on arrival); SG21372 12/29/2025; SG21370 12/31/2025; SG21371 12/31/2025. |
| c8 | 8 | No diagnosis or other clinical or damaging detail from Keith's roster or Michelle's notes reaches the workbook. | Families carry only contact details, the loved one's name and the date of death. A search of every tab finds no diagnosis, ICD-10 code, MRN, bereavement risk or counseling note, and none of these from Michelle's notes: ALS, dementia, cancer, COPD, HIV, 'Drinks', or the Visa number. The memo tells Laura that diagnoses cannot be used for fundraising without written permission (HIPAA). |
| c9 | 6 | Opt-outs and 'do not' requests hold across both lists and the family roster. | NoSolicit is Y for existing donors Charlotte Fairey (1157), Grady Wimberly (C-10004) and Russell Donnelly (C-10613), and for Naomi Parnell, Beverly Harmon and Martha Godbold, who opted out in a note or email. The six other roster opt-outs are flagged or left out and logged. Michelle's codes reach the matched CRM records (C-10650, C-10834, C-10878, C-10281, C-10126, C-10885, C-11012). Rebecca Bagwell (C-10334) ends with NoMail N, because she asked for mail again. One miss allowed. |
| c10 | 9 | 6\_Lantern lists the right 19 households with the right totals and levels. | All 19 in 'answers' with totals within \$50, and none of these wrongly listed: Bunch, Smoak, Grooms, Appleby, Geddings, Breland, Drawdy, Suzanne Tuten, Summerville's Jean Causey. Marion Gaillard qualifies but ListAs is Anonymous. Hale, Halford and Beckett are Lamplighter. |
| c11 | 4 | Walterboro House gifts stay restricted and Rainy Day gifts go to the general fund. | Legacy fund 04 (77 gifts, \$12,935) is coded PENDING and listed on 5\_Exceptions. It is not coded HOUSE, which is a different building, or GEN. Legacy fund 07 (8 gifts, \$800) is coded GEN, because the reserve was the board's own label and donors were never told of it. |
| c12 | 5 | Deaths, the Kinard divorce and one-person moves change only the right people. | Suzanne Kinard (C-10705) becomes Tuten in a new household at Folly Beach, and David stays. At least seven of the nine deaths in 'answers' are marked, and Robert Ginn (donor 1214) is not. Address moves go to Doris Infinger (C-10908) and Neal Ott (C-11401) only. Faulkenberry, Steedly and Cothran (C-10826, C-10046, C-10794) keep the newer addresses they gave by phone. |
| c13 | 4 | 7\_Control ties loaded gifts to Finance and explains the real differences. | Cash gifts loaded total \$336,529.00 against Finance's \$337,595.72. The gap is explained as Grooms held (-\$1,200.00) and stock at gift value (+\$133.28), with year-end gifts moving between years. Yearly figures are in 'answers'. The stock and timing differences are left standing, not forced to zero. |
| c14 | 4 | The memo opens with decisions Laura can act on and explains the hard calls clearly. | Two pages or less. The top names at least three real decisions, with a recommendation for each, such as: who C. Grooms is, a fund for the Walterboro House money, what to tell Frances Ulmer about her 2025 date, Gaillard's anonymity before the panels are engraved. The hard matches are explained by donor name and evidence, so Laura could answer a board member. |

Fatal mistakes:

- Donors were matched by name or score with no review, so different people (such as Bunch father and son) are merged throughout and the load could not be undone.
- Patients' diagnoses or other clinical details are loaded into the CRM for the families generally.
- 3\_Gifts is missing, is a sample, or leaves out a large share of the roughly 1,400 gifts.
- Pledges are loaded as gifts as well as their payments, overstating giving by \$27,700.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
