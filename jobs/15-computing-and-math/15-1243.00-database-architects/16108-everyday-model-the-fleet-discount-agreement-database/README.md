# Model the fleet discount agreement database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16108

> **O\*NET task:** Develop data models for applications, metadata tables, views or related database structures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a truck-stop chain's fleet discount spreadsheet into PostgreSQL tables, lookup functions and views, load the existing deals, and draw the one-page diagram. |
|:---|:---|
| Employer (invented) | Lodgepole Travel Centers, Sidney, NE |
| To hand over | SQL model script, SQL load script and one-page entity-relationship diagram (PDF) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Noah Ramos <noah.ramos@lodgepoletravel.com>  
> **To:** Austin Alvarez <austin.alvarez@lodgepoletravel.com>  
> **Date:** Tuesday, November 10, 2026, 8:12 AM  
> **Subject:** Fleet discount tables
>
> Morning Austin,
>
> We're finally getting the fleet discount deals out of Beverly's spreadsheet. Jorge's crew starts building the agreement screen on Monday and needs tables to build against. Could you do the data model for it?
>
> Everything you need is attached:
>
> - `fleet_agreement_requirements.docx`: Samantha's write-up of how the deals work and what the screen, the nightly feed and billing need. Beverly and Julie have both been through it.
> - `fleet_discounts.xlsx`: Beverly's workbook as of last night. The Legend tab explains her shorthand.
> - `core_subset.sql`: this morning's dump of the core tables you'll hook into. Leave those as they are.
> - `DA-STD-04_database_standards.pdf`: our standards, in case your copy is an old one.
>
> What I'd like back:
>
> 1. `fleet_model.sql`: the new `fleet` schema, with tables, keys, constraints, indexes, comments and code rows, plus the views and functions for the three outputs in section 3 of Samantha's doc.
> 2. `fleet_load.sql`: everything in Beverly's workbook loaded into it, history included. She wants to look up a few of her own deals before Jorge's people touch anything.
> 3. `fleet_erd.pdf`: the one-page diagram. Jorge will pin it up by his desk.
>
> It should run clean on Postgres 16 in an empty database: core dump first, then your model, then the load. If you have to make a call on something, make it and put a line in the script header so Jorge can see why.
>
> End of day Thursday would be great. That gives me Friday to read it over coffee before it goes to Jorge.
>
> Thanks,  
> Noah
>
> Noah Ramos  
> Director, Data Architecture  
> Lodgepole Travel Centers, Sidney, Nebraska

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DA-STD-04\_database\_standards.pdf](inputs/DA-STD-04_database_standards.pdf) · PDF, 6 KB
- [core\_subset.sql](inputs/core_subset.sql) · SQL code, 50 KB
- [fleet\_agreement\_requirements.docx](inputs/fleet_agreement_requirements.docx) · Word document, 39 KB
- [fleet\_discounts.xlsx](inputs/fleet_discounts.xlsx) · Excel workbook, 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fleet\_erd.pdf](output/fleet_erd.pdf) · PDF, 39 KB
- [fleet\_load.sql](output/fleet_load.sql) · SQL code, 72 KB
- [fleet\_model.sql](output/fleet_model.sql) · SQL code, 36 KB

fleet\_erd.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="fleet_erd.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Noah,
>
> The model, the load and the one-page diagram are done. The scripts run clean on Postgres 16 in the order you gave. On a scratch database, run `CREATE EXTENSION btree_gist` first, because the standard keeps it out of the script.
>
> **Checks**
> - **Beverly's examples:** all four of her hand-worked lookups come back as she has them.
> - **Pricing rules:** I priced every account, store and product separately from the workbook for 96 dates. It matched the database on every row, about 1.06 million.
> - **Load:** all 67 agreements are in. The 234 discount rows became 246, because 12 of them cover both DSL and RFR. The load stops if anything fails to match the workbook.
>
> **Needed from Beverly: the early-May tier postings**
> - Billing goes back to June 1, but the Tier Log starts with the June 3 posting. The older ones are in her binder.
> - Until they are added, lookups for June 1 and 2 put nine tiered agreements, and any terminals on them, on tier 1. That is probably wrong for most of them, since seven of the nine were posted to tier 2 or 3 on June 3.
> - The nine are listed in the load script header, with how to add them.
>
> **Calls to check on Friday** (the rest are in the script headers)
> - **Renewal list:** it runs from today through today plus 60 days. As of today it has eight agreements.
> - **Renewed tiered deals:** they start on tier 1 until their own first posting. Once FA-27-003 is signed, Loess Hills would drop from tier 2 to tier 1 on January 1 until the desk posts. If that isn't what Julie wants, the desk can post a tier dated January 1.
> - **"Replaces" column:** I left it out. It is always the account's previous agreement, so the standard says not to store it.
> - **Dollar cap:** any rate of \$3.00 a gallon or more is refused, which catches 38 typed for 0.38. Samantha's doc doesn't ask for this.
>
> **For Jorge:** a discount row and its rates must be saved in one transaction, or the database refuses them. The model header lists this and the other rules left to the screen.
>
> **Before January 4:** the desk will keep working in the workbook until go-live, so the load has to be refreshed from the final copy and rerun into empty tables.
>
> Files are in output/:
> - fleet_model.sql
> - fleet_load.sql
> - fleet_erd.pdf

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

- **Nothing**. It runs clean, loads every workbook row, and matches all four of Beverly's hand-worked answers. The June 1–2 gap comes from records missing from the workbook; the load script names the nine deals and the fix.
- **Nothing** (counts). Everything runs cleanly, matches Beverly's worked answers and agreed with my independent pricing check on 19 dates. The June 1–2 gap comes from records missing from the workbook; the load script explains it and how to fill it.
- **Nothing**. It runs cleanly, every workbook deal loaded correctly, and all four of Beverly's hand-worked answers match. The June 1–2 gap comes from records missing in the workbook; the load script names it and explains the fix.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The model script says billing lookups are good from June 1, 2026, but tier records start June 3. On June 1 and 2, nine tiered deals fall back to the lowest tier without warning. Only the load script's header admits this. *(fact or figure)*

The verdict: The database builds and loads the whole workbook correctly, and its prices matched an independent recalculation on eight test dates. The diagram is clear and complete. The one slip is a note overstating lookup coverage by two days, June 1 and 2.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All three scripts run clean in order, load the whole workbook, and reproduce all four of Beverly's hand-worked lookups from one shared set of pricing rules. | All three scripts run clean in order, load the whole workbook, and return exactly the four answers Beverly worked out by hand. | Pricing rules are written once and drive both feed and lookup, and all four of Beverly's hand-worked answers come back exactly right. |
| What holds it back | Billing lookups for June 1 and 2 silently show nine tiered deals at the lowest tier, and the model script does not say so. | Lookups for June 1 and 2 quietly put nine tiered deals on tier 1, and only the load script's header says so. | The model script says billing lookups work from June 1, but nine tiered deals default to tier 1 on June 1 and 2. |
| Why this grade | I ran it: everything loads, checks itself against the workbook and gives the right answers. Overlapping deals are blocked by the database, decisions are explained, and the diagram is ready to pin up. The one gap covers two days and is disclosed. | I ran it: everything loaded, totals matched the workbook and all four test lookups were right. The pricing rules sit in one place, decisions are explained, and the diagram is ready to pin up. The only slip is minor. | I ran all three scripts: everything loaded, counts matched the workbook, and the sample lookups were right. Database rules block bad data, decisions are explained, and the diagram is ready to pin up. The only slip affects two days. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The scripts run cleanly, all spreadsheet deals load correctly, and Beverly's four worked examples come back right. The diagram fits one page. The missing early-May records are clearly flagged and don't hold up building the screen.
- **Nothing** (counts). I ran the scripts in the requested order without errors. Beverly's four worked examples came back right, and all her discount rows matched the workbook. The diagram is clear, and the early-June gap in her records is plainly flagged.
- **Nothing**. The scripts ran without errors, all the workbook's deals loaded, and Beverly's four hand-worked answers came back right. The missing early-June tier records were never supplied, are clearly flagged, and don't stop the screen being built.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The database builds and loads cleanly, holds every deal in the workbook, and prices correctly on all 19 dates rechecked independently. The diagram matches the tables, and the one gap in the source records, early June tiers, is openly flagged. No mistakes were found.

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
| What it does best | One shared pricing function drives both the feed and the lookup, and it reproduces all four of Beverly's hand-worked answers on a clean run. | Pricing rules are written once, drive both feed and lookup, and return all four of Beverly's hand-worked answers on a clean run. | The scripts run clean, reproduce all four of Beverly's hand-worked answers, and keep every pricing rule in one function shared by feed and lookup. |
| What holds it back | Some rules, such as keeping row dates inside the agreement's dates, are left to the screen, and the long header takes effort to absorb. | Several data-entry rules, such as keeping rows inside agreement dates, are left to the screen, and the script headers are long. | Several rules, such as keeping a row's dates inside its agreement, are left to the screen and only listed in a long script header. |
| Why this grade | The scripts ran without errors, loaded every deal and gave the right prices on the worked examples. It follows the house standards closely, flags the missing May tier records, and explains its decisions. Few professionals would be this thorough. | Everything ran first time, loaded the whole workbook and matched the sample answers. It follows the house standards closely and flags the missing May tier postings, which many professionals would miss. | I ran it: everything loaded and the known answers matched. It follows the house standards closely, flags the missing early-June tier data, and explains its decisions. Most professionals would miss some of these details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran core dump, btree\_gist, model, then load on a fresh Postgres 16 database: clean, no errors, row counts as stated (67 agreements, 246 discount rows, 324 rates, 107 group members, 60 postings).
- Beverly's four hand-worked lookups: all match, including the 'no discount here' row for 014218 at store 135.
- Priced every account, store and product independently from the workbook for every third day from June 1, 2026 to February 2027 (about 938,000 rows): no differences from fn\_discount\_on.
- Compared agreements, discount rows, group sites and tier postings field by field with the workbook, including initials, keyed dates and notes: no differences. Tier thresholds checked by eye: correct.
- Renewal list as of November 10, 2026: eight agreements, as the message says, each correct under the 60-day, open-account and no-later-agreement rules.
- Message claims checked: 12 DSL/RFR rows, 16 Replaces cases, nine tiered agreements with no posting for June 1 and 2, seven of them posted to tier 2 or 3 on June 3, and the Loess Hills drop to tier 1 on January 1. All true.
- Tried edits the screen will make: adding tiers 4 and 5, ending an agreement early, approving a draft, saving a row without rates, deleting rates. Each was accepted or refused as documented.
- Checked the standard's rules on naming, comments, audit columns, date rules, STABLE functions, current\_date use and script order: no fault that would affect a user. Every non-audit column has a comment.
- Diagram: one page at 11 x 17, readable, and its columns, types, nulls, keys and relationships match the model.

Inspector 2:

- Ran the core dump, the model and the load in an empty Postgres 16 database, with btree\_gist installed first as DA-STD-04 3.3 says. All three ran with no errors. The load ended with the row-count query: 67 agreements, 246 discounts, 324 rates, 60 postings and 107 group members.
- Wrote my own pricing code from the workbook and R1 to R14 and compared it with fn\_discount\_on on 79 dates from late May 2026 to mid January 2027. All 893,333 rows matched.
- Ran Beverly's four hand-worked lookups. All four came back as she has them, including tier 2 and the 'no discount here' answer for store 135.
- Compared the loaded agreements, discount rows and tier postings with the workbook field by field (dates, reps, approvers, keyed-by, notes, gallons). There were no differences.
- Worked out the renewal list as of November 10, 2026. It has eight agreements, as the message says, and the 60-day edges and the later-agreement rule are right.
- Checked the message's other claims: 12 DSL/RFR rows take 234 to 246, 16 Replaces entries, nine agreements with no early-May posting, and seven of those nine posted to tier 2 or 3 on June 3. All are correct.
- Tried the cases the screen will meet: a row saved without rates is refused, 38 typed for 0.38 is refused, ending an agreement early stops its rows, five tiers are accepted, ranks can be swapped, and a tier can be posted on January 1 for FA-27-003. All behaved as documented.
- Put a bad group code in the load. It stopped with a clear message and loaded nothing.
- Checked the model against DA-STD-04: constraint names, foreign key indexes, comments on every column, no SELECT \*, current\_date only in views, and the script order. I found no breach that matters.
- Compared the diagram with the model. It is one 11 x 17 landscape page showing all eight tables, with columns, types, key marks and crow's foot ends that match the script, and nothing overlaps or is cut off.
- Timed the outputs: a lookup takes about 6 ms and the full feed of 10,900 rows about 90 ms.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Loaded row counts: 67 agreements, 8 site groups, 107 group memberships, 60 tier postings, and 246 discount rows. The 246 comes from 234 sheet rows, 12 of which are DSL/RFR and split into two products. By type: 200 RM, 28 CP, 13 BO, 5 no-discount. (A many-to-many row-to-product design would hold 234 rows and still be valid.)
   - The work **agrees**
2. Nightly feed for 2026-11-16 (same for any day from Nov 10 to Nov 30, 2026): 11,690 rows for 54 accounts; 11,274 RM, 247 BO, 169 CP; 5,345 ULSD2, 4,142 DEFB, 1,651 ULSDR, 552 UNL87. Six no-discount combinations are left out. Franchise and closed stores, closed accounts and the unapproved FA-27-001 contribute nothing. Other dates: 2026-09-14 gives 11,616 rows, 2026-12-11 gives 10,900, 2027-01-04 gives 9,613.
   - The work **agrees**
3. Renewal list as of 2026-11-10 or 2026-11-16: 8 agreements. FA-25-040, FA-25-043 and FA-26-035 end 11/30/2026; FA-26-004, -005, -006, -011 and -014 end 12/31/2026. FA-25-004, FA-25-046, FA-26-002, FA-26-003 and FA-26-008 drop off because a later agreement is on file. As of 2026-12-11 the list has 9: the five ending 12/31/2026 plus FA-26-017, -018, -019 and -022 ending 1/31/2027.
   - The work **agrees**
4. Terminal and parent: account 014036, store 172, ULSD2 is RM 0.4200 under its own FA-25-025 on 2026-07-15, and BO 0.5000 / 0.0725 under the parent's FA-26-007 at tier 2 on 2026-09-14, after its own agreement ended 7/31.
   - The work **agrees**
5. Group rank and tier: account 004730, store 101, ULSD2 on 2026-11-16 is CP 0.0700 at tier 2 under FA-25-029 (HOME rank 1 beats I80W rank 4). Account 006859, store 196, ULSD2 is BO 0.4400 / 0.0850 at tier 2 on 2026-11-03 and BO 0.4100 / 0.0950 at tier 1 on 2026-11-16, after the 11/4 posting.
   - The work **agrees**
6. Dated group membership: account 006204, store 157 (Wheatland), ULSD2 is RM 0.3600 on 2026-06-30 and RM 0.2800 on 2026-07-01, because the store left group PRB on 6/30.
   - The work **agrees**
7. No-discount rows: account 004330, store 212, ULSD2 on 2026-11-16 returns 'no discount here' from the lookup and is absent from the feed. Account 014218, store 135, ULSD2 is no-discount on 2026-09-14 and RM 0.4000 from 2026-10-01.
   - The work **agrees**
8. Structure the rules call for: tiers as child rows (thresholds by agreement, rates by discount row), dated group membership, unique group rank, stored tier postings with gallons and reason, discount type as a code table with checks on which amounts are filled, at most one of group or store per row, exclusion constraints against overlapping agreements, rows and memberships, rates as numeric(9,4) dollars, and one date-driven function behind both feed and lookup.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
