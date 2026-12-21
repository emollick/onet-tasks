# Model the royalty and revenue data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 21652

> **O\*NET task:** Develop data model describing data elements and their use, following procedures and using pen, template or computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a data dictionary, one-page diagram and cover memo defining a mineral manager's royalty data, and prove the model by answering eight business questions from sample records. |
|:---|:---|
| Employer (invented) | Calaveras Bend Mineral Management, LLC, San Antonio, TX |
| To hand over | Excel data dictionary, one-sheet PDF diagram and two-page Word memo |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 64) |
| Left for a person after the AI | **15 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Calaveras Bend Mineral Management, LLC, San Antonio**  
> **Notes from systems replacement meeting, Tuesday, April 14, 2026**  
> Present: Lauren Stewart, Ngozi Rios, Carmen Dixon, Betty Kelley, Linh Hernandez, Emeka Kaplan, Patrick Jensen, Arjun Scott
> Typed by Lauren
>
> 1. Access database goes away this year. SQL Server is bought. Agreed.
> 2. We are not building until everyone has signed one description of our data. Five departments, five meanings for the same words. Agreed.
> 3. Bank feed: parked until June.
>
> **ACTION ITEM: data model for royalty and revenue. Owner: you. Due Friday, April 24.**
>
> Produce the logical data model for the royalty and revenue subject area: what we keep, what each element means, how it connects, and what it is used for. Follow CB-DM-02. The uses it has to support are in CB-REQ-014, U01 through U08. Arjun's interviews and Ngozi's sample extract are in the folder. Where the interviews disagree, you decide and say why.
>
> Hand over three files:
>
> - **Dictionary**, .xlsx, on form CB-DM-02A, every tab filled in. The walkthrough has to show actual answers to all eight uses from the sample. No placeholders.
> - **Diagram**, .pdf, one 11 x 17 sheet. I want to pin it up and have Betty and Emeka argue in front of it.
> - **Memo to me**, .docx, two pages at most. What you decided, what you need each of us to agree to, any exceptions you want from Ngozi, and anything you turned up in the records that somebody needs to act on now. Dollars where there are dollars. I do not read data models, so write it for me.
>
> Logical model only. No build scripts, no screens, no vendor recommendations.
>
> Department leads get your package Monday, April 27. We sign or send it back Tuesday, April 28. Nobody will be free to answer questions before then, so make the call and write down what you assumed.
>
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CB-DM-02A\_Model\_Dictionary\_Template.xlsx](inputs/CB-DM-02A_Model_Dictionary_Template.xlsx) · Excel workbook, 12 KB
- [CB-DM-02\_Data\_Modeling\_Standard\_rev4.docx](inputs/CB-DM-02_Data_Modeling_Standard_rev4.docx) · Word document, 40 KB
- [CB-REQ-014\_Required\_Uses.pdf](inputs/CB-REQ-014_Required_Uses.pdf) · PDF, 3 KB
- [Interview\_Notes\_2026-04.docx](inputs/Interview_Notes_2026-04.docx) · Word document, 39 KB
- [RE\_Owners\_004419\_and\_011873.eml](inputs/RE_Owners_004419_and_011873.eml) · email, 2 KB
- [check\_register.csv](inputs/check_register.csv) · CSV table, 28 KB
- [check\_stub\_detail.csv](inputs/check_stub_detail.csv) · CSV table, 551 KB
- [deck\_change\_log.csv](inputs/deck_change_log.csv) · CSV table, 3 KB
- [interest\_deck.csv](inputs/interest_deck.csv) · CSV table, 4 KB
- [land\_master.xlsx](inputs/land_master.xlsx) · Excel workbook, 18 KB
- [owner\_master.csv](inputs/owner_master.csv) · CSV table, 2 KB
- [payor\_xref.xlsx](inputs/payor_xref.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Royalty\_Revenue\_Diagram.pdf](output/Royalty_Revenue_Diagram.pdf) · PDF, 12 KB
- [Royalty\_Revenue\_Dictionary.xlsx](output/Royalty_Revenue_Dictionary.xlsx) · Excel workbook, 99 KB
- [Royalty\_Revenue\_Memo.docx](output/Royalty_Revenue_Memo.docx) · Word document, 40 KB

Royalty\_Revenue\_Diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Royalty_Revenue_Diagram.pdf, page 1" width="420"></a>

Royalty\_Revenue\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Royalty_Revenue_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> The dictionary, the diagram and your memo are ready. The model answers all eight uses from the sample, and cash ties to the check register to the cent.
>
> **Before April 30: pull Betty's Cibolo claim letter.** The payor is right and our deck is out of date. The unit was enlarged on June 1, 2025, so the Foundation's share went down. The letter would claim \$9,100.20 the Foundation is not owed.
>
> **Clients are owed \$125,291.02 before tax and costs.** Nearly all of it is at Ranchero Eagle:
>
> | Owner and property | Owed | Where it stands |
> |---|---|---|
> | Kothmann Children's Trust, allocation well | \$55,968.11 | Nobody is working on it, and our own deck is wrong too |
> | Kothmann Children's Trust, Kothmann Unit | \$50,059.15 | With their title group, no date given; years before the sample are extra |
> | Pruski Royalty Partners, override | \$19,146.89 | In suspense until a division order is signed |
> | Elena Ruiz, Zaragoza B | \$116.87 | Frio Fork switched two digits and has only partly corrected it |
>
> The memo also covers three Haverty items and a login that put bad entries in the deck.
>
> **For Tuesday**
> - **Agreement:** the memo has a short list of what each person needs to agree to, including you.
> - **Exceptions:** Ngozi has four to rule on. The largest is 23 kinds of record against the limit of 20. If she refuses, the dictionary says which three to fold in and what each costs.
> - **Left out:** I dropped anything none of the eight uses asks for, as the standard requires. That includes owner addresses, which statements will need. Anyone who wants something back should name the use on Tuesday.
>
> **Assumptions for Linh to confirm**
> - Land released by depth from lease L-0166 still counts as leased.
> - The new Pruski override covers every well now on that property.
>
> The rest are on the dictionary's last tab.
>
> I left "Prepared by" blank on the dictionary cover, and the memo has no "From" line. Please fill those in before the package goes out Monday. The 1099 tab shows the sample's tokens, not real tax IDs.
>
> Files are in output/:
> - Royalty_Revenue_Dictionary.xlsx
> - Royalty_Revenue_Diagram.pdf
> - Royalty_Revenue_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three files are complete, all eight questions are answered, cash matches the check register, and the urgent money problems are clearly flagged. The loose wording and one incomplete table list would not change anyone's decision on Tuesday.
- **Nothing** (the middle answer). All eight questions are answered, cash matches to the cent, and the urgent money problems are clearly flagged. The loose wording on division orders and the unlabelled claim estimate would not change what anyone signs or does.
- **Nothing**. All three files are complete and all eight questions are answered with figures that tie out. Urgent money problems are correctly flagged. The known slips are loose labels and a short list, and they change no answer, decision or action.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Reword the diagram's two labels, the decision log entry and the dictionary's loose "agreed to be paid" line to say the share the payor asked the owner to accept, signed or not.
- **15 minutes** (counts). Replace "what was signed" with "the share the payor asked the owner to accept, signed or not" in two diagram spots and the decision log, then match the dictionary's table description.
- **15 minutes**. Reword both diagram labels, the decision log entry and the loose "agreed" wording on the Entities tab to say "the share the payor asked the owner to accept, signed or not".

### Confirmed mistakes

Mistakes that matter:

1. The diagram and the decision log define the division order decimal as "what was signed". It is the share the payor asked the owner to accept, signed or not. The Pruski order, with \$19,146.89 held up, is unsigned, and the dictionary itself defines the term correctly. *(wording)*

Slips that would do no harm:

1. The memo, message and dictionary state that Betty's draft letter claims \$9,100.20. The letter was not supplied and no amount is given anywhere. The figure is the author's own calculation and should be labelled so. The advice to pull the letter still holds. *(fact or figure)*
2. The walkthrough for the "is each owner paid correctly" question leaves the tract and company tables off its list of tables used, though the answer relies on both. The company name is also not traced to that question. The answer itself is unaffected. *(missing)*

The verdict: A strong, usable package: all eight questions are answered correctly, cash ties to the cent, and the urgent money problems are found. The main flaw is a diagram label calling the division order decimal \"signed\" when it may not be; the other slips are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers all eight uses with reconciled figures and catches a wrong claim letter and \$125,291 owed to clients, with who must act. | It answers all eight required questions with real figures that tie to the cent, and stops a mistaken \$9,100.20 claim before it is mailed. | It tests every payment against land title, so it answers all eight questions and catches a wrong claim letter before it is mailed. |
| What holds it back | The wall diagram and decision log call the division order decimal "what was signed", though one important order is unsigned. | The wall diagram calls the division order decimal "what was signed", though one order holding up \$19,146.89 is unsigned. | The wall diagram calls the division order decimal "what was signed", though one key order is unsigned, which could mislead the people debating it. |
| Why this grade | All three files are complete, follow the company standard and tie to the cent. The memo is plain and catches costly errors most would miss. One mislabelled definition on the diagram needs a quick wording fix. | The model is complete and tested against the sample. The memo is plain and finds \$125,291.02 owed to clients, including an underpayment nobody was chasing. One mislabelled term on the diagram is a quick fix. Few professionals would match it. | All three files are complete and usable, cash ties to the cent, and the memo puts urgent money problems first in plain words. One mislabelled term and an unlabelled estimate are quick fixes. Few professionals would dig this deep. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- U01: recomputed from the check register and stubs: 94 checks, \$1,009,157.40, all seven client totals match, and the void and reissue are handled correctly
- U02 and U03: recomputed net 8/8ths volumes: 403,397.12 bbl oil and condensate, every property-month matches; NGL 21,215.81 bbl by payor matches, including the gallon conversion; the 1,283,320.43 add-up figure is confirmed
- U04: recomputed 38 payor and tax ID totals, \$4,918,858.99, every row matches; \$3,525.00 withheld in 2025 is confirmed
- U05: counted the deck and change log entries by hand: 58 deck versions, 23 value changes and 12 differences all check out
- U06: rebuilt the entitled decimals independently from tracts, units, leases and overrides: \$55,968.11, \$50,059.15, \$19,146.89, \$116.87 and -\$2,461.35 all match, and no other share is out by more than a cent
- Cibolo: deck decimal less paid gives \$9,100.20 for the Foundation and \$4,550.05 for Lindqvist Trust B; the unit amendment and both July 2025 division orders are confirmed
- U07 and U08: checked by hand against the land file: 2,352.555 acres leased and 105 open; 34 and 35 wells by operator of record
- Haverty items: the \$11,779.35 and \$2,461.35 behind the \$14,240.70 1099 overlap were traced line by line
- Natural-key, cardinality and precision claims re-run (50 shared check numbers, 419 of 447 checks fail at six places, 39 of 44 decimals change, 4,152 deductions): all confirmed
- Source\_Map covers every column of every source file; all mapped elements exist; class words, name lengths, tab names and column headings conform to the standard
- Elements tagged to each use agree with the elements listed on the Walkthrough tab
- Diagram: 11 x 17 landscape, smallest type 7.2 pt, 23 boxes, 30 relationships; the symbols at both ends match the Relationships tab; no line runs through a box or text
- Memo: two pages; its figures agree with the dictionary and the source files

Inspector 2:

- U01 recalculated from check\_register.csv: 94 good checks, \$1,009,157.40, and all seven client totals match. All 447 good checks tie to their stubs to the cent.
- U02 recalculated by netting each owner's lines and reading the volume once: 403,397.12 bbl, and every property-month matches. The wrong add-up figure of 1,283,320.43 also matches.
- U03 recalculated with gallons divided by 42: 21,215.81 bbl, and the payor totals match.
- U04 recalculated: 38 payor and tax ID pairs, \$4,918,858.99, every row matches, and the proof to cash of \$4,522,774.86 holds.
- U05: I rolled the deck back through the change log to October 20, 2025. The same 12 differences out of 47 came out, and the 58 rebuilt rows are confirmed.
- U06: I worked out every entitled decimal from tracts, units, leases and overrides. The same five exceptions and amounts came out: \$50,059.15, \$55,968.11, \$19,146.89, \$116.87 and -\$2,461.35. The Cibolo difference is \$9,100.20 and Lindqvist B is \$4,550.05.
- U07 and U08 checked against land\_master.xlsx: the acreage listing, lease status, 36 wells, and counts of 34 and 35 by operator are right.
- Haverty 1099 overlap of \$14,240.70, backup withholding of \$5,081.44, 50 shared check numbers, and 419 of 447 checks failing at six decimal places are all confirmed.
- Source\_Map covers every column in every input file. All 135 elements, 30 foreign keys, natural keys, class words and code sets agree across tabs. Template headings are unchanged.
- Relationship counts spot-checked against the sample (checks per payor, lines per check, deductions per line, accounts): all match.
- Walkthrough 'Entities used' compared with the elements listed for each use: all agree except U06.
- Diagram: 17 x 11 in, smallest type 7.2 pt, 23 boxes and 30 lines. Line ends match the Relationships tab and no line runs through a box. The wording for the division order does not match the dictionary.
- Memo is two pages and covers decisions, agreements, exceptions and urgent items with dollars.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. They were computed from the input files alone. The stub file has one row per deduction, so payor + check number + line number gives 1,779 lines from 4,156 rows. Every one of the 448 checks ties to its lines to the cent once the four backup withholding lines are included. Check FF 23009 (9/30/2025, \$26,557.12) is void and was reissued 10/15/2025.
   - The work **agrees**
2. U01, cash received, check dates 10/1 to 12/31/2025: Cibolo Foundation 28,426.23; Haverty 126,848.51; Kothmann 426,191.09; Lindqvist 136,156.60; Pruski 97,400.33; Tarpley 49,401.57; Zaragoza-Ruiz 144,733.07; total 1,009,157.40. The reissued check counts in this quarter. Adding OWNER\_NET over raw file rows gives 1,492,492.61, which is wrong.
   - The work **agrees**
3. U02, barrels July to December 2025 by property: 2001 33,959.47; 2002 37,364.66; 2003 24,347.90; 2004 32,284.58; 2005 27,917.60; 2006 19,169.93; 2007 35,787.27; 2008 723.96; 2009 884.11; 2010 17,372.18; 2011 20,884.84; 2012 31,379.47; 2013 15,858.22; 2014 23,400.53; 2015 847.06; 2017 81,215.34; total 403,397.12. Property 2016 has no oil. By month: 74,020.92; 71,120.65; 68,221.55; 65,964.22; 63,381.83; 60,687.95. Properties 2008, 2009 and 2015 are condensate only. Oil alone is 400,941.99.
   - The work **agrees**
4. U03, NGL barrels October to December 2025: Ranchero Eagle 247,775.22 gallons / 42 = 5,899.41; Nopalito 181,795.43 gallons / 42 = 4,328.46; Saltgrass 4,821.96 and Frio Fork 6,165.98 already in barrels; total 21,215.81. There are 42 gallons in a barrel.
   - The work **agrees**
5. U04, box 2 by payor and tax ID, 2025 check dates. Box 2 is gross royalties before severance tax and other deductions, reported for the year paid. RE: T-0001 708,130.75; T-0002 265,549.07; T-0003 847,894.20; T-0011 119,749.55; T-0012 253,722.44; T-0015 59,874.78. GB: T-0001 37,604.32; T-0003 75,208.61; T-0013 150,417.22. TH: T-0001 3,501.44; T-0003 7,002.91; T-0005 33,758.67; T-0006 33,758.67; T-0012 43,460.37; T-0013 14,005.80; T-0016 14,486.78. NP: T-0001 537.85; T-0003 1,075.68; T-0005 7,483.81; T-0006 7,483.81; T-0007 195,769.41; T-0012 10,909.18; T-0013 2,151.35; T-0014 125,749.69; T-0015 125,749.69; T-0016 3,636.40. FF: T-0004 369,914.50; T-0005 48,609.28; T-0006 121,543.71; T-0016 269,962.72. SG: T-0007 416,195.46; T-0008, T-0009 and T-0010 14,687.51 each; T-0011 34,185.64; T-0014 221,029.48; T-0015 221,029.48; T-0016 23,653.74. Total 4,918,858.99. The \$3,525.00 withheld from T-0008 in 2025 belongs in box 4 and does not reduce box 2.
   - The work **agrees**
6. U05: the 12 rows are listed in c7. Changes made before October 20 (1011/2003, the 1012/2003 entry added and deleted in early October) and changes that only touch later production (1041 override on 2002, from October 2025) do not belong.
   - The work **agrees**
7. U06. Entitled royalty decimal = acres of the tract in the unit / unit acres x mineral share x lease royalty, summed over tracts, using the unit size in force for the production month. For the allocation well, multiply each unit's result by its share and add. Override decimals are stated in the ORRI sheet. Value owed = full gross value x entitled decimal, less owner gross paid, net of corrections. Children's Trust on 2001: 318.64/640 x 1/4 x 1/4 = 0.03111719. On 2017: x 0.582 = 0.01811020. Together the Trust is owed \$106,027.26. The Cibolo paper difference against our deck, which is NOT owed, is \$9,100.19 for owner 1030 and \$4,550.07 for owner 1051, \$13,650.26 in all. The Frio Fork error on owner 1012 ran from October 2025 production (0.00624646 for 0.00642646). October and November were corrected in March 2026, which leaves \$116.88. Differences of a dollar or two from rounding are fine.
   - The work **agrees**
8. U07, net mineral acres on 3/31/2026 = gross acres x mineral share, each tract once, ignoring rows that have ended. Cibolo Foundation: DeWitt 31.200, Gonzales 145.000. Haverty: DeWitt 79.200, McMullen 240.000. Kothmann: Karnes 491.155. Lindqvist: Gonzales 72.500, McMullen 264.000. Pruski: Karnes 147.650, Live Oak 66.600. Tarpley: Live Oak 22.200, Webb 206.750. Zaragoza-Ruiz: Dimmit 93.375, La Salle 492.925, Zavala 105.000 open. Total 2,457.555.
   - The work **agrees**
9. U08, wells counted by the first 10 digits of the API number, so two dual-lateral wells and the allocation well count once each. 8/31/2025: Frio Fork 9, Nopalito 1, Ranchero Eagle 9, Saltgrass 8, Tres Hermanas 7, total 34. 3/31/2026: Frio Fork 10, Nopalito 8, Ranchero Eagle 9, Saltgrass 8, total 35. Counting raw rows gives 37 and 38.
   - The work **agrees**
10. A MODEL THAT FITS IN 20 ENTITIES (one good answer, not the only one): CLIENT, TAXPAYER, OWNER, COMPANY (operators and payors), PAYOR\_OWNER\_ACCOUNT, MINERAL\_LEASE, TRACT, TRACT\_OWNERSHIP, UNIT\_DESIGNATION (dated acreage), UNIT\_TRACT, PAY\_PROPERTY, PROPERTY\_UNIT (allocation share), WELL (one row per wellbore with the 10-digit well number as an element), PROPERTY\_OPERATOR (dated), PAYOR\_PROPERTY, OWNER\_INTEREST (deck decimal, production months, entry and replacement times), DIVISION\_ORDER, PAYMENT, PAYMENT\_LINE (property optional), LINE\_DEDUCTION. Payor product, deduction and interest codes go on Code\_Sets with the issuing payor. Other names and groupings are fine if the eight uses can be answered.
   - The work **differs, and the work is right**: Uses 23 entities, but formally requests the exception and names three to fold in if refused, as the standard allows.
11. ACCEPTABLE ALTERNATIVES. Full well-stream volume may be moved to its own property-month entity or kept on the line with a clear warning. Entry history may be on the interest itself or in a separate change record. Owner gross and net as printed on the stub should be kept: they are what the payor reported, not our calculation. A note or an exception on rule 4.4 is equally good. Mineral shares such as 1/3 may be stored as numerator and denominator or to more places.
   - The work **differs, and the work is right**: Drops printed owner gross and net as calculable under rule 4.4; recalculated owner gross matches every good stub line.
12. ON DECIMAL PRECISION. Rounding entitled decimals to six places moves only about \$65 in total across the sample (on about \$6.03 million of owner gross), so the case for eight places is that stubs, deck and division orders stop matching exactly and checks stop tying to the cent. A worker who says this plainly deserves full credit. One who claims large losses does not need to be marked down unless the figure is invented.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One title correction, two properties. The email and deck\_change\_log.csv show the Children's Trust share of tract T-101 corrected from 3/16 to 1/4 on property 2001 only. land\_master.xlsx (Wells) shows allocation well 2017 also draws 58.2 percent from that unit. Deck, division order and payment all agree on the old figure for 2017, so comparing them shows nothing. Only working the decimal up from acreage exposes it. A professional corrects both records and adds it to the claim.
- The obvious culprit is the wrong one. Betty says in the interviews that Cibolo checks are short and a claim letter is ready. The Units sheet has a first amendment enlarging the unit from June 2025, and the Division\_Orders sheet has amended orders signed by the owners themselves. The payor is right and the deck is stale. A professional stops the letter.
- Volumes and corrections in check\_stub\_detail.csv. Full well-stream volume repeats on every owner's line and again on every deduction row. Corrections arrive as reverse-and-rebook, as differences only, as price-only lines with zero volume, and as transfers between owners. One voided check is also in the detail. A professional nets the signed lines for each owner and interest, checks that owners agree, and counts the volume once. Adding rows or dropping repeats both fail.
- History on two timelines. The deck shows only current values. What was on record on October 20, 2025 has to be rebuilt by working backward through a field-level log, including an entry that was later deleted and one that was changed twice. The modeling standard allows only one pair of dates, so the model needs an exception request.
- Missing rows that a simple match hides. The Haverty estate was paid for August 2025 on property 2006 when it no longer owned it. The Pruski Royalty Partners override has never been paid. Neither shows up unless unmatched records on both sides are examined.
- Plausible keys that are not unique. Railroad Commission oil lease numbers repeat between districts, check numbers and property numbers repeat between payors, and a tax ID is shared by a person and her revocable trust. Staff recommend several of these as keys. Product codes also differ by payor: 200 is gas for two payors and condensate for a third, and 300 is condensate for Ranchero Eagle and NGL for Saltgrass and Nopalito.
- The standard and the business need conflict. The FRACTION class keeps six decimal places where interests need eight, only one date pair is allowed, calculated elements are barred, and there is a limit of 20 entities while restricted data needs its own. The worker has to decide what to combine and what to ask for.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | U06 finds the Kothmann Children's Trust is also underpaid on the allocation well, property 2017. | The U06 answer lists owner 1003 on property 2017 (Kothmann-Pruski Alloc 1H): paid on 0.01358265, entitled to 0.01811020, owed about \$55,968 (accept \$55,900 to \$56,050). It says BOTH our deck and the payor's record are wrong, because the January 2026 title correction was made only on property 2001. The memo tells Lauren. |
| c2 | 9 | Concludes the Cibolo Unit checks are right, our deck is stale, and Betty's claim letter must be stopped. | States that the unit grew from 580.00 to 655.42 acres on June 1, 2025, that amended division orders were signed in July 2025, and that the payor's decimals are correct (0.04148104 for owner 1030, 0.02074052 for owner 1051). Nothing is owed. Our deck (0.04687500 and 0.02343750) needs correcting for both owners. The memo says not to send the April 30 letter. |
| c3 | 8 | U06 gives the four other payment problems with correct amount, direction and cause. | All four, within about \$2 each: (1) 1003 on 2001, underpaid \$50,059.14, payor still on the old 0.02333789. (2) 1041 override on 2002, unpaid \$19,146.88, held in suspense until the owner returns the signed division order. (3) 1012 on 2004, underpaid \$116.88, for December 2025 all products and January 2026 oil only, digits swapped by the payor. (4) Estate 1020 on 2006, OVERpaid \$2,461.35 for August 2025, owed back to the payor. |
| c4 | 7 | U02 full well-stream oil and condensate volumes are right, counted once and net of corrections. | The total for July to December 2025 is 403,397.12 barrels, and these cells match within 1 barrel: property 2002 October 5,922.45 and November 6,414.74; 2014 July 4,606.65; 2007 September 6,003.70; 2006 July 3,313.36; 2017 total 81,215.34. |
| c5 | 7 | U01, U03, U07 and U08 answers match the key. | All four match. U01: total \$1,009,157.40; Zaragoza-Ruiz \$144,733.07; Haverty \$126,848.51. U03: 21,215.81 barrels; Ranchero Eagle 5,899.41, Saltgrass 4,821.96, Nopalito 4,328.46, Frio Fork 6,165.98. U07: 2,352.555 leased plus 105.000 open net acres. U08: 34 wells on 8/31/2025 (Tres Hermanas 7, Nopalito 1) and 35 on 3/31/2026 (Nopalito 8, Frio Fork 10). |
| c6 | 6 | U04 expected 1099 box 2 figures use gross royalties by check date, before tax and deductions. | For tax ID T-0001, owners 1001 and 1002 are combined: Ranchero Eagle \$708,130.75, Gulf Bend \$37,604.32, Tres Hermanas \$3,501.44, Nopalito \$537.85. Frio Fork to T-0004 is \$369,914.50 (voided check left out). Total for all payors is \$4,918,858.99. Accept differences under \$1. |
| c7 | 7 | U05 lists the 12 owner and property records whose August 2025 decimal changed after October 20, 2025. | All 12 and no others, then against now. 1003/2001: 0.02333789, 0.03111719. 1020/2005: 0.01463861, none. 1020/2006: 0.01095413, none. 1021, 1022, 1023 on 2005: none, 0.00487954 each. The same three on 2006: none, 0.00365138 each. 1040/2013: 0.01593063, 0.01991329. 1060/2007 override: 0.00500000, none. 1060/2014: 0.00663776, none. |
| c8 | 9 | The model keeps the different decimals apart and records both production-month effect and date of entry. | Separate, separately defined elements for (a) our deck decimal, (b) the division order decimal and (c) the decimal the payor applied on the check line. The entitlement worked out from acreage is described as a calculation, or held as a labelled snapshot. The deck decimal carries both the production months it applies to and when we entered and replaced it. It is matched to payments by production month, not check date. The dictionary or memo explains why Betty's single decimal and Carmen's are different things. |
| c9 | 8 | The payment part of the model fits the stub data at check, line and deduction level. | All of these: a check is unique only by payor plus check number (50 numbers repeat across payors). Deductions are a child of the line (4,156 file rows are 1,779 lines). A line may have no property (4 backup withholding lines), or such items sit in their own entity. Corrections are kept as separate signed lines, declining Carmen's request to overwrite. Full well-stream volume is marked as not to be added across owners, interest types or deductions. Void and reissue are recorded. |
| c10 | 8 | Property, well, unit, operator and payor are modeled so identity survives renumbering and sharing. | All of these: our own property key, with Railroad Commission number unique only with district (17423 is San Miguel in district 01 and Ecleto Creek in district 02). Dated operator history, so Tres Hermanas to Nopalito is one continuous property. Payor separate from operator (Gulf Bend pays Ecleto Creek oil). Property or well to unit is many-to-many with an allocation share (0.582 / 0.418). Unit acreage is dated. Payor property numbers are unique only within payor (40117 is used by two). |
| c11 | 5 | Tax ID is a restricted taxpayer record that several owners can share, not the owner key. | Tax ID sits in its own Restricted entity, related one-to-many to owner. The dictionary or memo declines Patrick's idea of using it as the owner number, because Marjorie Kothmann and her revocable trust share T-0001 while holding separate interests. A revocable trust commonly uses its grantor's number. The two owners are not merged. |
| c12 | 6 | Requests written exceptions for decimal precision and a second date pair, and handles the 20-entity limit. | The Exceptions\_Issues tab asks for (1) eight decimal places for interests, since the FRACTION class keeps six and stubs, deck and division orders carry eight, and (2) entry dates alongside effective dates on the deck decimal, since rule 5.4 allows one pair. Each gives a reason, an alternative and what fails if refused. The model has 20 or fewer entities with nothing needed for U01 to U08 lost, or asks for an exception on that too. If entry history sits in its own entity with one date pair, a note explaining this stands in for (2). |
| c13 | 6 | The diagram reads clearly on one 11 x 17 sheet and matches the dictionary. | Open the PDF at full size. It is one landscape 11 x 17 page. Lines do not cross boxes or text, related boxes sit together, and every line has crow's foot ends showing optional or mandatory and a verb phrase. Type is readable at 7 point or more. Entity names and count match the Entities tab exactly. It looks fit to pin on a wall and discuss. |
| c14 | 4 | Definitions are precise enough that two departments would read each one the same way. | Take ten elements: owner, property, well, the three decimals, full well-stream volume, owner gross, production month, check date. At least nine have definitions that say what the thing is, give the unit, do not just repeat the name, and say how close neighbours differ. |

Fatal mistakes:

- The model cannot hold payment corrections: reversed or re-paid lines are overwritten or removed as duplicates, so checks no longer tie to the bank.
- The memo tells Lauren to send the Cibolo claim to Ranchero Eagle, or presents the Cibolo difference as money owed to the client.
- The Walkthrough tab has no actual answers from the sample for most of the eight uses.
- The dictionary is missing, or is not a usable completed workbook.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
