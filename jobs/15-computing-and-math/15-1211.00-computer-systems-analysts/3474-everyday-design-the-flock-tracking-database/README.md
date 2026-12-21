# Design the flock tracking database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3474

> **O\*NET task:** Analyze information processing or computation needs and plan and design computer systems, using techniques such as structured analysis, data modeling, and information engineering.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The AI had been told that there is no internet, but at the time nothing blocked it. It downloaded SQL Server to test its work.

| What was asked | Design a database to replace a poultry company's flock spreadsheets, and deliver the relationship diagram, data dictionary and SQL Server create script. |
|:---|:---|
| Employer (invented) | Coonewah Foods, Tupelo, MS |
| To hand over | Entity relationship diagram (PDF), data dictionary workbook (Excel) and SQL Server create script |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 36) |
| Left for a person after the AI | **60 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brittany Bradley, Manager, Business Systems  
> **To:** Alexis Silva  
> **Date:** Thursday, January 15, 2026, 9:12 AM  
> **Subject:** Flock Tracking database design
>
> Morning Alexis,
>
> We got through the last of the live production sessions Tuesday, so the flock database is ready for you to design. This is the one that replaces the three Flock Tracker workbooks. Guadalupe's group has signed off on how everything works, and it's all in the session notes.
>
> What I need is the full design package for Thomas's database review on Tuesday the 27th, set up the way his standard asks for it:
>
> - the ERD (PDF)
> - the data dictionary (Excel, all five tabs, including the source map and volumes)
> - the SQL Server create script (.sql)
>
> Call it Flock Tracking, version 1.0. The developers start building off the script right after the review, so make it the real thing and not a first pass.
>
> Here's what's attached:
>
> - My session notes
> - Lisa's tracker, just Jorge's route out of Nettleton so it opens before lunch. The other two complexes use the same layout
> - A filled-out LP-14, the form the techs use on farm visits
> - A closeout Lisa printed for us. The settlement folks live off this one, so make sure your tables can produce it
> - Guadalupe's 2025 volumes, for the sizing
> - Thomas's data modeling standard
>
> Lisa will be in the review too, and the first thing she'll do is hunt for her columns, so the source map matters to her more than the rest of it.
>
> If you can get it to me by end of day Thursday the 22nd, I'll read it over the weekend and we'll send it to Thomas Monday.
>
> Thanks! Holler when it's in the folder.
>
> Brittany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Flock\_Closeout\_N-25-0597.pdf](inputs/Flock_Closeout_N-25-0597.pdf) · PDF, 4 KB
- [Flock\_System\_Session\_Notes.docx](inputs/Flock_System_Session_Notes.docx) · Word document, 40 KB
- [Flock\_Tracker\_Nettleton\_Rt4.xlsx](inputs/Flock_Tracker_Nettleton_Rt4.xlsx) · Excel workbook, 264 KB
- [IS-STD-014\_Data\_Modeling\_Standard.pdf](inputs/IS-STD-014_Data_Modeling_Standard.pdf) · PDF, 69 KB
- [LP-14\_Service\_Visit\_N-25-0526.pdf](inputs/LP-14_Service_Visit_N-25-0526.pdf) · PDF, 6 KB
- [Live\_Production\_2025\_Volumes.xlsx](inputs/Live_Production_2025_Volumes.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FlockTracking\_v1.0\_Create.sql](output/FlockTracking_v1.0_Create.sql) · SQL code, 58 KB
- [FlockTracking\_v1.0\_DataDictionary.xlsx](output/FlockTracking_v1.0_DataDictionary.xlsx) · Excel workbook, 44 KB
- [FlockTracking\_v1.0\_ERD.pdf](output/FlockTracking_v1.0_ERD.pdf) · PDF, 61 KB

FlockTracking\_v1.0\_ERD.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FlockTracking_v1.0_ERD.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Brittany,
>
> The Flock Tracking design package is ready for you to read. All three files are version 1.0, dated 01/22/2026:
>
> - **ERD:** 28 tables on one 11 x 17 page.
> - **Data dictionary:** all five tabs. The source map covers every column on every tracker tab, in tracker order, with a reason for each one we leave behind. The database comes to about 2 GB at seven years.
> - **Create script:** it runs clean on an empty SQL Server 2022 database.
>
> I tested it by loading the Nettleton tracker into a scratch database. It reproduced every number on Lisa's N-25-0597 closeout. It also matched the tracker's totals on all 29 flocks with closeout numbers. The other six outputs can be pulled from the tables too. The scratch copy is Microsoft's free Developer edition, so I accepted its license; it is still running on this machine and can be removed.
>
> **To settle before the review or the load**
> 1. **HR:** can we get employee numbers for the techs? The trackers don't have them, and farms and visits can't load without them. Roy needs one too, because he covered 12 visits in November.
> 2. **Lisa:** is it all right to drop Route from the Farms tab? It isn't in your notes, and on this sheet route 4 is just Jorge's farms. If it means more than that, I'll add it back.
> 3. **Guadalupe:** can a follow-up item still be marked done after the flock closes? Your notes say nothing changes after closeout, but N-25-0428 had two items finished two days later. I allowed the done date only.
> 4. **Lisa:** is it all right if an old closeout reprints with the farm's current tech? That follows from keeping no tech history.
> 5. **Tammy:** do feed ticket numbers start over after 99999? Nettleton would run through them in about 4½ years, and we keep seven. I put the date in the key so either answer works.
>
> **What Thomas may ask about**
> - Measured square feet is also kept on each flock's houses, so an old closeout holds if a house is rebuilt. The reason is in the dictionary.
> - The script has 18 triggers for rules that cross tables, such as the closed-flock lock and one contract at a time. His standard doesn't list triggers among the script's contents.
>
> I only had Jorge's route, so check the Okolona and Russellville trackers for odd codes, remarks and initials before loading.
>
> Files are in /work/output:
> - FlockTracking_v1.0_ERD.pdf
> - FlockTracking_v1.0_DataDictionary.xlsx
> - FlockTracking_v1.0_Create.sql

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 2 | 2 |
| Without it | 80 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three files are complete, follow the house standard and match each other. Every tracker column is accounted for and the closeout can be produced. The remaining gaps are unusual cases that the review or the application screens can handle.
- **Nothing** (the middle answer). All three files are complete, agree with each other and cover the closeout and Lisa's columns. The remaining gaps are unusual cases, mostly caught when a flock's status changes, and would not alter the review or what developers build.
- **Nothing**. All three files are complete, agree with each other, and cover the notes, the closeout and Lisa's columns. The gaps are unusual edits that slip past safeguards; the design holds, and review can tighten them.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Make the script lock planned dates and planned head once a flock has any chick delivery recorded, whatever its status, then correct the dictionary's rule and test it. (30 minutes)
  - Add a check that refuses chick deliveries into a house where another flock is still growing or being caught, then update the dictionary's rule and test it. (30 minutes)
- **80 minutes** (counts)
  - Make the script lock planned dates and head once a chick delivery exists, whatever the status, block returning such flocks to scheduled, then test and update the dictionary's rule. (45 minutes)
  - Add a check that refuses chicks for a house where another flock is growing, being caught or already has chicks delivered, then test it and update the dictionary's rule. (35 minutes)
- **80 minutes**
  - Make the flock and flock-house rules lock planned dates and head once any chick delivery exists, whatever the status says, then test it and correct the data dictionary's wording. (35 minutes)
  - Add a check to chick deliveries, and to related house and status changes, that refuses a house where another flock is still growing; test it and update the dictionary. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Planned dates and planned head are meant to freeze once chicks arrive. The script freezes them only when someone changes the flock's status, so they can be overwritten after chicks are recorded. Setting a growing flock back to scheduled also unlocks its planned dates. *(does not work)*
2. A house should hold only one flock at a time, but the database accepts chick deliveries into a house where another flock is still growing. The conflict shows up only later, when someone changes the new flock's status. Deliveries should be checked too. *(does not work)*

Slips that would do no harm:

1. Nothing about a closed flock should change except a follow-up item's done date. The script still lets a follow-up item be moved from a closed flock's visit to an open flock's visit, so the closed record loses it. *(does not work)*
2. The source map never says where a farm's or technician's complex comes from, though both are required and no tracker column holds them. It should say to use the workbook being loaded for farms, and the HR list for technicians. *(missing)*

The verdict: A thorough, consistent design package: the script runs cleanly, the sample closeout can be reproduced and the sizing is right. A few safeguards depend on someone updating a flock's status, so planned numbers and house occupancy are not fully protected once chicks arrive.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The source map traces every tracker column to its new home, or says why it is dropped, with conversion notes drawn from the actual data. | It maps every old tracker column to its new home with precise conversion notes, and the diagram, dictionary and script agree with each other. | The source map traces every tracker column to its new home, with notes that catch real quirks in Lisa's data. |
| What holds it back | Chick deliveries are not checked against a flock still in the house, and planned numbers lock on status rather than on chick arrival. | Locks on planned numbers and one-flock-per-house depend on someone changing the flock's status, so chick deliveries alone can slip past both rules. | The planned-number freeze and one-flock-per-house checks depend on someone updating flock status, so chick deliveries can slip past both. |
| Why this grade | All three files are complete, agree with each other and follow the company standard. The tables can produce the closeout. The confirmed faults are gaps in extra safeguards that many professionals would leave to the application, and are quickly fixed. | All three files are complete, follow the company standard and can produce the closeout. The two rule gaps are real but are small trigger fixes, in an area many professionals would leave to the application. | All three files are complete, agree with each other and follow the company standard closely. Two database checks have gaps, but they are small fixes, and most professionals would enforce fewer rules and document the old data less carefully. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three files are complete, follow the company standard and can produce the sample closeout. The flaws are narrow gaps in extra safeguards, a small labelling mismatch and one harmless byte count. None would stop the database review.
- **Nothing** (the middle answer). All three files are complete, follow the company standard and can produce the sample closeout. The remaining faults are small mismatches and rarely reached gaps in locking rules, which wouldn't stop it going to the database review.
- **Nothing**. All three files are complete, follow the house standard, and cover every tracker column and closeout number. The remaining faults are small gaps in safeguards and wording that the review can handle. Open questions are clearly flagged.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Make the flock and flock-house rules in the script refuse planned date or head changes once any chick delivery exists, whatever the status; update the dictionary's rule and test. (30 minutes)
  - Change the follow-up item rule so that, after closeout, a blank done date can be filled in but an existing one cannot be changed or erased, then test it. (15 minutes)
- **60 minutes** (counts)
  - Make both locking rules in the script also check for recorded chick deliveries, whatever the status says, then update the error messages and dictionary rule 15, and test. (40 minutes)
  - Change the script's follow-up rule so that, once a flock is closed, a blank done date can be filled in but an existing one cannot be changed or erased, then test. (20 minutes)
- **60 minutes**
  - Make the script's flock and flock-house rules block planned date and head changes once any chick delivery exists, whatever the status; update the dictionary's rule and test both cases. (40 minutes)
  - Change the follow-up rule so a closed flock's item accepts a done date only where it is blank, rejecting changes or erasures, then test all three cases. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The dictionary says planned dates and planned head cannot change once chicks arrive. The script checks only a hand-set status, so they can still be overwritten after chick deliveries are recorded, or after a flock is set back to scheduled. *(does not work)*
2. After a flock is closed, the design says a follow-up item's done date can only be filled in. The script also lets an existing done date be changed or erased, although the notes say nothing changes after closeout. *(does not work)*

Slips that would do no harm:

1. The diagram says every house and bin must have a bin-to-house link, but the dictionary says this is not forced. The dictionary's list of "one or more" links also omits these and grower-to-contract. The files are required to agree. *(fact or figure)*
2. The sizing tab counts 18 fixed bytes for a catch crew row. The column types add up to 17, so the average row is 210 bytes, not 211. With 15 crews the total does not change. *(fact or figure)*

The verdict: A thorough, well-organized database design: its tables can reproduce the sample closeout, every tracker column is mapped, and the sizing is sound. Two promised locks leak, on planned numbers after chicks arrive and on done dates after closeout, and should be fixed before developers start.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The source map traces every tracker column to its new home with precise conversion notes, and the tables reproduce Lisa's sample closeout. | The source map traces every tracker column to its new home, with precise conversion notes and a reason for each column dropped. | The tables follow the session notes closely, rebuild the sample closeout, and map every tracker column with specific, usable conversion notes. |
| What holds it back | Two locks are looser than the dictionary claims: planned numbers depend on a hand-set status, and done dates stay editable after closeout. | Locks on planned numbers and follow-up done dates are looser in the script than the dictionary says, so developers must patch two triggers. | Two promised safeguards leak: planned numbers can still change after chicks arrive, and done dates can be altered or erased after closeout. |
| Why this grade | All three files are complete, follow the company standard closely and handle the awkward cases in the notes. The two loose locks are small trigger fixes. Most professionals would leave more gaps and test less. | All three files follow the company standard, cover every tracker column and can produce the closeout. The gaps are two loose locks and a small diagram mismatch, quickly fixed. Most professionals would miss more of the detail. | All three files are complete, follow the company standard and catch traps most analysts would miss, such as ticket numbers starting over. The two leaky safeguards are small trigger fixes and do not disturb the table design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the create script on an empty SQL Server 2022 Developer database: no errors, 28 tables, 18 triggers, 39 foreign keys, and every foreign key leads an index
- Compared the Columns tab with the built database (types, nulls, PK/FK/UQ, references): every column matches
- Loaded the full Nettleton tracker by the Source Map rules, closed flocks as Sold then Closed: every row went in, 297 visit lines became 275 visits
- Rebuilt closeout N-25-0597 from the tables: birds by house, feed by type and live haul by date all match the PDF
- Compared head, mortality, sold, pounds, feed, DOA, condemned and dates with the tracker for all 29 flocks with closeout numbers: no differences
- Checked Source Map coverage against every column on all nine tracker tabs: nothing missing; its counts (14 pickups, 4 OKO loads, 12 Pruitt visits, 5 odd-size houses, 4 two-hatchery flocks) are right
- Recalculated Volumes: row counts follow the 2025 volumes and the total is 1,941 MB, so 'about 2 GB' is right; one row-byte count is off by 1
- Tested triggers: closed lock on every child table, done-date exception, contract overlap, ticket reuse, wrong-farm bin, cancel after chicks and 7-year purge all work as described
- Tested the planned-number lock: it holds only while status is past Sched, not once chick tickets are in
- Read the ERD at high resolution: 11 x 17, one page, all 39 relationships drawn with both ends marked, keys and types match the script
- Rendered the dictionary workbook and looked over the Tables, Rules and Source Map pages and part of Columns and Volumes: readable, nothing cut off

Inspector 2:

- Ran the create script on an empty SQL Server 2022 (Developer, throwaway container, license accepted for the test, since removed): no errors; 28 tables, 18 triggers, 39 foreign keys
- Compared every dictionary column (type, null) with the built database: no differences; every trigger and check constraint is on the Rules tab
- Loaded the whole Nettleton tracker by following the Source Map: it loads, giving 275 visits, 14 pickups and 28 closed flocks
- Rebuilt the N-25-0597 closeout: head, mortality, head sold, feed by type, net pounds, DOA and condemned all match the sample
- Compared head, mortality, sold, pounds, feed, DOA and condemned pounds with the tracker on all 29 flocks with closeout numbers: all match
- Checked the Source Map against every tracker tab and heading: complete, and the counts it quotes are right
- Recalculated the Volumes tab: rows, row bytes, MB and the roughly 2 GB total are right
- Read the ERD at high resolution: 28 tables, relationship lines match the foreign keys, both ends marked, nothing unreadable
- Closed-flock lock: edits to the flock and deletes of mortality and follow-up rows are refused; the purge after 7 years works
- Planned-number lock with chicks already in: failed, the planned date and head could still be changed
- Follow-up done date on closed flocks: existing dates could be overwritten and erased

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The model resolves to about 22 master/transaction/join tables plus code tables: Complex, Grower, Farm, Contract, House, FeedBin, HouseBin, ServiceTech, CatchCrew, Flock, FlockHouse, ChickTicket, ChickTicketHouse, FeedTicket, FeedDrop, ServiceVisit, house reading, follow-up item, HouseMortality, Load, LoadHouse, BirdProgram and codes (status, feed type, strain, visit type, litter, vent). H1-H8, Drop 1-4, House A-C, Follow Up 1-3 and the Bins list all become child rows; the '(2)' lines merge into the same flock.
   - The work **agrees**
2. Flock references the Contract in force on the placement date, so the grower holds still when a farm sells: flock N-25-0597 at farm 1131 must return C-20431, Evergreen Road Farms LLC, even though C-20733 took over 10/1/2025. Farm-to-grower is dated history, not a current grower column alone.
   - The work **agrees**
3. Natural keys: house = farm + house number; bin = farm + label; feed ticket = mill + ticket number; chick ticket = hatchery + ticket number; load = plant + ticket number (numbers overlap between complexes); visit = flock + date + time in; mortality = flock house + date; flock number, farm number, grower number and contract number are each unique alone. A feed drop is keyed by ticket + drop number because a bin can repeat on a ticket.
   - The work **differs, and the work is right**: Adds date to feed and load keys; Nettleton's five-digit feed numbers run out in about 4.5 years, within seven-year retention.
4. Many-to-many relationships needing join tables: house to bin (bin 2/3 at farm 1109 feeds houses 2 and 3), flock to house (farm 1140 runs two flocks), chick ticket to house with head, load to house with head. Weights, DOA and condemnation stay on the load and are nullable until the plant reports; mortality stores dead and culled separately with a weekly-total marker for converted rows.
   - The work **agrees**
5. Closeout for N-25-0597 must be reproducible from stored columns: placed 97,200; mortality 3,345; sold 93,636; net 599,180 lb; net feed 1,074,740 lb (4,500 picked up); average weight 6.40; feed conversion 1.794; livability 96.33%; average age 47.9 days; 6.97 lb per sq ft. These, and tracker columns Total Head, Mort, Head Sold, Live Lbs, Feed Lbs, Avg Wt, Liv %, FCR, Tkt Lbs, Net, are derived and not stored.
   - The work **agrees**
6. Volumes per year: flocks 2,222; flock houses 10,608 (744x5.5 + 504x6.5 + 720x4.5); daily mortality 511,212 (4,092x47 + 3,276x38 + 3,240x60); visits 18,264; house readings 88,068; follow-ups 27,396; chick tickets 3,491 and house lines about 11,138; feed tickets 57,100 and drops 142,750; loads 32,340 and house lines 40,425.
   - The work **agrees**
7. At 7 years: daily mortality 3,578,484 rows (largest table); feed drops 999,250; house readings 616,476; feed tickets 399,700; load houses 282,975; loads 226,380; visits 127,848; flock houses 74,256; flocks 15,554. House-to-bin standing count is 3,936 (1,968 houses x 2, or 3,892 bins + 44 shared). About 6.6 million transaction rows, so int keys suffice and size is around 1 to 2 GB by the standard's formula, depending on estimated row bytes.
   - The work **agrees**
8. Rules that plain keys cannot fully enforce are listed with trigger or application enforcement: one contract in force per farm, one active flock per house, a flock's houses and bins belong to its farm, at most four drops on a feed ticket (check on drop number), no changes after a flock is closed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
