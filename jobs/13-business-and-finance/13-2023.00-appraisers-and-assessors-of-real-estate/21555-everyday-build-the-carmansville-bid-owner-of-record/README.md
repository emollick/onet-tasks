# Build the Carmansville BID owner-of-record roll

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Appraisers and Assessors of Real Estate](../README.md) › everyday assignment for O\*NET task 21555

> **O\*NET task:** Identify the ownership of each piece of taxable property.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Determine who owned each of 54 Manhattan tax lots on August 31, 2026, and fill in a business improvement district's owner roll and mailing list. |
|:---|:---|
| Employer (invented) | Lockhart & Abernathy Assessment Rolls, New York, NY |
| To hand over | Excel workbook (owner-of-record roll and owner mailing list) |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#carmansville-roll** · Tuesday, September 15, 2026
>
> **Joyce Lockhart** 9:06 AM  
> @Justin Berry Carmansville is yours this week. They need to know who owns every tax lot in the district as of August 31. Stephanie Alvarado at the BID is mailing notice of the October 22 annual meeting, and last year eleven envelopes went to people who had sold.
>
> **Joyce Lockhart** 9:08 AM  
> Hand me one Excel workbook, our template filled in: the Roll, all 54 lots, and the Owner List. Name it Carmansville_FY27_Owner_Roll.xlsx. The Conventions tab governs. Read it before you start, not after.
>
> **Roy Abernathy** 9:15 AM  
> Everything's in the folder:
> - DOF final roll 2026/27 for the BID lots
> - ACRIS index by lot, run through 9/11, retired lots included
> - copies of the instruments where the index line doesn't tell you enough (marked Y in the last column)
> - tax map with the lot changes
> - DOS lookups
> - the owner update forms Stephanie got back this year
> - the template
>
> **Joyce Lockhart** 9:19 AM  
> DOF's owner name is where you start, not your answer. Every line needs the recorded instrument that supports it. Where you and DOF differ, I want the reason in Remarks in one line I can repeat to Stephanie on the phone.
>
> **Joyce Lockhart** 9:21 AM  
> The Owner List goes to her mail house exactly as you leave it. One envelope per owner, complete address, nobody twice. AV has to foot to the Roll.
>
> **Joyce Lockhart** 9:22 AM  
> Thursday noon, please. I'll read it that afternoon and it goes out Friday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACRIS\_index\_by\_lot.csv](inputs/ACRIS_index_by_lot.csv) · CSV table, 25 KB
- [DOF\_final\_roll\_2026-27\_BID\_lots.xlsx](inputs/DOF_final_roll_2026-27_BID_lots.xlsx) · Excel workbook, 12 KB
- [DOS\_entity\_lookups.csv](inputs/DOS_entity_lookups.csv) · CSV table, 3 KB
- [Owner\_roll\_TEMPLATE.xlsx](inputs/Owner_roll_TEMPLATE.xlsx) · Excel workbook, 8 KB
- [Owner\_update\_forms\_2026.pdf](inputs/Owner_update_forms_2026.pdf) · PDF, 11 KB · marked "simulated" for this repository
- [Recorded\_instrument\_copies.pdf](inputs/Recorded_instrument_copies.pdf) · PDF, 27 KB
- [Tax\_map\_BID\_blocks.pdf](inputs/Tax_map_BID_blocks.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Carmansville\_FY27\_Owner\_Roll.xlsx](output/Carmansville_FY27_Owner_Roll.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joyce,
>
> The Carmansville owner roll is ready: our template, with all 54 lots on the Roll and 51 envelopes on the Owner List. AV foots between the two sheets and to DOF: \$24,733,890 total, \$19,131,100 taxable.
>
> We differ from DOF on 23 lots. Each has its reason in Remarks:
>
> | Why we differ | Lots |
> |---|---|
> | Sold or foreclosed; DOF still shows the old owner | 2060-56, 2060-61, 2061-1, 2061-56, 2061-1004, 2061-1007, 2061-1009, 2078-32, 2078-38, 2079-35, 2079-37 |
> | Half interest deeded to the owner's LLC | 2060-63 |
> | Owner or co-owner died | 2060-5, 2060-7 |
> | DOF shows a tenant, remaindermen, a beneficial owner, or the trustee as an individual | 2060-59, 2061-5, 2078-35, 2061-6 |
> | Former or wrong company name | 2060-62, 2078-26, 2078-28 |
> | DOF has no name on file | 2079-30, 2079-32 |
>
> **Please look at these before Friday**
> 1. **2061-60, 1751 Amsterdam:** This envelope goes to an owner who has since sold. Pinnock's deed to 1751 Hamilton LLC was recorded September 3, after the record date, so Pinnock stays on the roll. Stephanie should know before she mails. If she wants to send the buyer a courtesy copy, the deed address is 146 Montague Street, 3rd Floor, Brooklyn 11201.
> 2. **2060-5, Lewis:** I show Samuel Lewis alone. His wife's death rests on his signed form; nothing is recorded, and we have no death certificate. Stephanie could ask him for a copy.
> 3. **2078-26, Larkfield:** The merger is on the Department of State record but not on ACRIS. I used Larkfield's East Meadow address from that filing, not DOF's address at the building.
>
> **For the mail house**
> - **Envelopes:** Print from Mail to through Zip. Mail to already carries the owner's name, any c/o, and the executor for the Porter estate, so printing the Owner column too would double the name.
> - **Order:** The list is alphabetical by name as written, so individuals fall under their first names.
> - **Lot count:** 2060-63 appears on two lines, Melissa Sanchez and CS 1729 LLC, at half the AV each. The No. of lots column therefore adds to 55, not 54.
> - **Percentages:** They total 100.00% unrounded. Adding the two-decimal figures by hand gives 100.04%.
>
> Title is as indexed on ACRIS through September 11. I read the deeds we have copies of and relied on the index line for the rest.
>
> The file is `output/Carmansville_FY27_Owner_Roll.xlsx`.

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

- **Nothing**. All 54 properties show the right owner, backed by a recorded document. Differences from the city's records are explained in short remarks, values add up, and the mailing list has one complete address per owner.
- **Nothing** (counts). All 54 lots show the right owner, supporting deed, address and values when checked against the source records. The mailing list has one complete line per owner, and its totals match the roll. It can go out as is.
- **Nothing**. All 54 lots name the right owner on the record date, with supporting deed and plain reasons where the city differs. The mailing list has one complete address per owner, and its totals match the roll.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook names the right owner, supporting deed and mailing address for all 54 lots, and explains each difference from the city's records. The 51-line mailing list has no duplicates and its totals match the roll. No mistakes were found.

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
| What it does best | It gets the owner right on every tricky lot, including the nominee, life estate, merger, split lot and late-recorded deed, and cites the supporting instrument. | It names the right owner, supporting deed and mailing address for all 54 lots, including foreclosure, life estate, nominee, merger and late-recorded sale cases. | It names the right owner, supporting instrument and mailing address on all 54 lots, including every tricky case such as the late-recorded sale and split lot. |
| What holds it back | A few remarks run to two sentences, and open points, such as the Lewis death resting only on his form, are not flagged separately. | Individuals are alphabetised by first name, and a few remarks run longer than the one phone-ready line requested. | Some remarks pack in document numbers and run past the single phone-ready line Joyce asked for. |
| Why this grade | All 54 lots carry the right owner, supporting deed and address. The 51-line mailing list has no duplicates and its totals match the Roll. Most professionals would slip on at least one of the many title traps. | I checked it against the deeds, state filings and owner forms. The ownership traps are handled correctly, the totals match, and the mailing list can go out as it stands. Most professionals would slip on at least one. | Every lot checks out against the deeds, owner forms and city roll. The mailing list has one complete line per owner and its totals match. Most professionals would miss at least one of the many ownership traps here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 54 lots show the right owner on the record date, backed by the recorded document. Addresses follow the office's rules, totals match the city's roll, and the mailing list has one complete line per owner.
- **Nothing** (counts). All 54 lots carry the right owner, supporting deed and mailing address under the office's rules. The values match the city's roll, each difference is explained in plain words, and the mailing list has one complete line per owner.
- **Nothing**. All 54 lots show the right owner, supporting deed and mailing address under the office's own rules. The values match the city's roll, the mailing list has no duplicates, and the few judgement calls are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The roll names the right owner, supporting deed and mailing address for all 54 lots, and the 51-line mailing list adds up to it exactly. The covering note flags the few points needing a decision before mailing. No mistakes were found.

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
| What it does best | It names the right owner, supporting deed and mailing address for all 54 lots, including every tricky one, with one-line reasons for each disagreement with the city. | It gets the owner right on all 54 lots, including the hard ones, and cites the recorded deed behind each. | It names the right legal owner on every one of the 54 lots, tied to the recorded deed, with a plain phone-ready reason wherever the city differs. |
| What holds it back | Individuals are alphabetised by first name, and the mail house must be told which columns to print. | Individuals are alphabetized by first name, and the sheets print small and plain, so finding a person takes slightly longer. | Individuals are alphabetized by first name, and some remarks run longer than the single line requested. |
| Why this grade | Every owner, address and value I checked against the records held up, totals match, and house rules were followed. Most professionals would slip on at least one of the many traps; this did not. | Every ownership trap in the records was caught: late deed, life estate, nominee, merger, lot split and deaths. Totals tie to the city's roll, the mailing list is ready to use, and the few judgment calls are flagged. | Every lot's owner, deed, address and assessed value checks out against the records, including the tricky ones. Totals match, no owner gets two envelopes, and the cover note flags the few points needing a decision before mailing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the owner of all 54 lots from the ACRIS index, deed copies, DOS lookups, tax map and owner forms: every owner, owner type and tenancy on the Roll agrees.
- Matched every vesting CRFN or reel/page, document date and recording date to the ACRIS index by code: no mismatches.
- Compared AV total, exempt, taxable, tax class and unit with the DOF final roll for all 54 lots: all agree, and taxable status Y/P/N is right on each.
- Recalculated totals: \$24,733,890 total, \$5,602,790 exempt, \$19,131,100 taxable. The Owner List foots to the Roll and to DOF.
- Tested the address order (owner form, then DOF if same party, then instrument or filing) on every lot: all correct, including Tolland, W & L, Edgecombe, Hamilton Heights, Porter and Larkfield.
- Checked the Owner List: 51 owners, none twice, multi-lot owners grouped, 2060-63 split 50/50, names and addresses the same as the Roll, zips stored as text (07306 keeps its zero).
- Checked the traps: Pinnock deed recorded 9/3 held over, Ravenhall deed recorded 8/27 included, correction deed, life estate, nominee HDFC, ground lease, contract vendee, lot 31/32 split, condo sponsor units, merger and name change. All handled under the Conventions tab.
- Counted DOF match N lines: 23, each with a reason in Remarks, matching the table in the message.
- Checked the message's claims: 51 envelopes, lot column adding to 55, and rounded percentages adding to 100.04% are all true.
- Checked list order: alphabetical by name as written, with individuals under first names, which the message discloses.
- Viewed page images of the Roll and Owner List: no cut-off or unreadable content that affects use. The Conventions tab matches the template.

Inspector 2:

- Matched all 54 Roll lots to the DOF final roll: addresses, tax class, unit, AV total, exempt and taxable all agree; taxable status Y/P/N is right on every lot.
- Traced every vesting instrument, document date and recorded date to the ACRIS index. All agree. Sponsor units 1002 and 1006 correctly cite the former lot 58 deed, and 2079-32 the partial-lot deed indexed under lot 31.
- Worked out the owner of each lot as of 8/31/2026 from the index, deed copies, DOS lookups and owner forms. All 54 match, including the life estate, nominee HDFC, ground lease, merger, correction deed, 8/27 deed and the 9/3 post-record-date deed.
- Checked mailing addresses against the Conventions order (owner form, then DOF, then instrument or filing). All follow it, including W & L at both lots.
- Checked DOF match: 23 lots marked N, each with a reason in Remarks that the files support; the message table lists the same 23.
- Recalculated the Owner List: 51 lines, no duplicates, alphabetical as written, addresses agree with the Roll, and 2060-63 is split 50/50 over two lines.
- Footed AV: \$24,733,890 total and \$19,131,100 taxable on both sheets and DOF; percentages total 100.00%, and the rounded figures add to 100.04% as the message says.
- Compared the workbook with the template: headings and Conventions tab unchanged, file name as asked, zip codes stored as text on the Owner List (07306 keeps its zero).
- Viewed page images of the Roll and the first Owner List page: no unreadable or missing content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Size and totals: 54 Roll lines (no 7501 billing lot, no retired lots 2060-60 or 2061-58). AV total \$24,733,890, exempt \$5,602,790, taxable \$19,131,100. Taxable status: 45 Y, 4 P (2060-3, 2060-7, 2061-5, 2078-34), 5 N (2060-54, 2061-64, 2078-35, 2078-39, 2079-38).
   - The work **agrees**
2. DOF match is N on 23 lots: 2060-5, 7, 56, 59, 61, 62, 63; 2061-1, 5, 6, 56, 1004, 1007, 1009; 2078-26, 28, 32, 35, 38; 2079-30, 32, 35, 37. The other 31 are Y.
   - The work **agrees**
3. New owners by deed recorded on or before 8/31/2026: 2060-56 Tiller Ridge SPE 4 LLC (referee's deed CRFN 2026000091060); 2060-61 1735 Sugar Hill Owner LLC (2026000202971); 2061-1 1741 Amst Partners LLC (2026000141822); 2061-56 Ruben and Elena Castellano, TE (executor's deed 2026000245020); 2061-1004 Theodore Lindqvist (2026000176132); 2061-1007 Hana Sugimoto (2026000059974); 2061-1009 Ines Duarte (2025000420475); 2078-32 Sable Court Properties LLC (2025000406064); 2078-38 502 West 146 Street Realty LLC (2024000354639); 2079-35 and 2079-37 Ravenhall Amsterdam Portfolio LLC (2026000287257).
   - The work **agrees**
4. Title questions settled from copies and forms: 2060-5 Samuel Lewis alone, surviving tenant by the entirety (Reel 2621 Page 1913); 2060-7 Estate of Estelle Porter, mail to Robert Porter, Executor, New Rochelle (Reel 1280 Page 1115); 2060-59 Edgecombe Land Company, fee owner, not ground tenant 1739 Amsterdam Lessee LLC (Reel 426 Page 1983); 2060-63 Melissa Sanchez 50% and CS 1729 LLC 50%, TIC (2004000343677 and 2026000050038); 2061-5 Margaret Murphy, life tenant, Christine and Brian Murphy remaindermen (2021000294259); 2061-6 Grace Okafor as Trustee of the Grace Okafor Revocable Trust dated January 8, 2026 (2026000034794); 2078-35 Carmansville Housing Development Fund Company, Inc., nominee for Carmansville Apartments L.P. (2017000241311).
   - The work **agrees**
5. Name changes and corrections: 2060-62 TBF Properties Corp., formerly Tri-Boro Fixture Supply Corp., amendment filed 5/21/2019 (vesting Reel 867 Page 2033); 2078-26 Larkfield Residential Corp. by merger filed 10/3/2022, East Meadow address (vesting Reel 2302 Page 828); 2078-28 501 West 145 Street LLC by correction deed 2026000065631 (citing the 10/2025 deed as well is fine).
   - The work **agrees**
6. Lot history: 2079-32 is 1746 Amsterdam Retail LLC, by the partial-lot deed indexed under lot 31 (2025000388188), and 2079-31 stays with Pell Brothers Holding Corp. for the remaining southerly 25 ft. 2079-29 and 2079-30 are both Audubon Amsterdam Associates under one deed (Reel 2817 Page 1220). Unsold condo units 2061-1002 and 2061-1006 stay with 1755 Amsterdam Development LLC under the parent lot 58 deed (2019, CRFN in index) and declaration.
   - The work **agrees**
7. No change of owner: 2061-60 stays Pinnock Realty Corp. because the deed to 1751 Hamilton LLC was recorded 9/3/2026, after the record date (Remarks only). 2061-62 stays Devanand Narine (contract memorandum only), 2061-61 stays Feld & Sons Hardware Inc. (air rights only), 2060-57 stays Keisha Butler (tax lien certificate only), and 2060-3 and 2061-3 stay with the co-op corporations.
   - The work **agrees**
8. Owner List has 51 lines: 54 lots, less 4 for owners of two lots each (W & L, Audubon, Ravenhall, 1755 Amsterdam Development), plus 1 for the tenancy in common at 2060-63 (\$81,900 each). It foots to the Roll. Largest taxable shares: Ravenhall 10.51%, 1721 Amsterdam Holdings 9.79%, 1720 Amsterdam Owner 9.22%. New addresses from the forms apply to 2060-1, 2060-7, 2060-59, 2078-34, 2078-31 and 2079-26.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
