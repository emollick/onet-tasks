# Write version 3.0 of the database architecture document

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16115

> **O\*NET task:** Develop and document database architectures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a trucking company's database architecture document up to date from a server inventory, and add the design for a new telemetry history database. |
|:---|:---|
| Employer (invented) | Gypsum Creek Refrigerated Lines, Inc., Salina, KS |
| To hand over | Word architecture document with diagram |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: 20 minutes, 20 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Thomas <pthomas@gypsumcreeklines.com>  
> **To:** Bryan Burke <bburke@gypsumcreeklines.com>  
> **Date:** Wednesday, October 14, 2026, 8:52 AM  
> **Subject:** Database architecture document, version 3.0
>
> Good morning Bryan,
>
> Thank you for steering the telemetry meeting last week. Carmen told me it was the first IT meeting she'd left with no questions.
>
> It's time to bring the database architecture document up to date. The last issue, 2.2, is from May 2024, and a lot has moved since then. Could you write version 3.0 for me? I'd like it as a Word document with the same sections as 2.2 and a new diagram.
>
> It should do two things:
>
> - Describe production as it stands today. Sharon pulled a full inventory on Monday. Where it and the old document disagree, go with the inventory. The change log will tell you when and why things moved.
> - Add the design for TelemetryHist. Please give it a section of its own covering where it lives, how it's loaded, how it's laid out and cleared down, who can see what, and how legal holds work. Then carry it through the rest of the document (catalogue, flows, capacity, security, retention, decisions), marked as planned for January 4. I don't need table scripts yet.
>
> Two people will lean on particular parts. Tamika will order disk straight from the capacity section, so please cover all three production servers. Sharon will work from the deviations list, so please check the inventory against our standards, close what's been fixed and add whatever is new, with a suggested fix for each.
>
> The auditors get a copy in November as well, so it needs to make sense to someone who has never seen our servers.
>
> Could I have it by end of day Wednesday the 21st? The review group meets Thursday morning and I'd love to approve it there.
>
> I've attached version 2.2, the standards, Janet's notes from the 7th, the inventory and the change log.
>
> Thanks so much, Bryan. I really appreciate the care you put into this.
>
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-1470\_Telemetry\_History\_Requirements\_Notes.docx](inputs/CHG-1470_Telemetry_History_Requirements_Notes.docx) · Word document, 38 KB
- [DB-ARCH-001\_Database\_Architecture\_v2.2.docx](inputs/DB-ARCH-001_Database_Architecture_v2.2.docx) · Word document, 219 KB
- [DB-STD-004\_Database\_Platform\_Standards\_rev5.pdf](inputs/DB-STD-004_Database_Platform_Standards_rev5.pdf) · PDF, 6 KB
- [DB\_Change\_Log\_2024-05\_to\_2026-10.csv](inputs/DB_Change_Log_2024-05_to_2026-10.csv) · CSV table, 4 KB
- [SQL\_Inventory\_2026-10-12.xlsx](inputs/SQL_Inventory_2026-10-12.xlsx) · Excel workbook, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DB-ARCH-001\_Database\_Architecture\_v3.0.docx](output/DB-ARCH-001_Database_Architecture_v3.0.docx) · Word document, 534 KB

DB-ARCH-001\_Database\_Architecture\_v3.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DB-ARCH-001_Database_Architecture_v3.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DB-ARCH-001_Database_Architecture_v3.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Patricia,
>
> Version 3.0 of the database architecture document is ready for Thursday's review, with your approval shown as pending. Sections 1 to 11 keep their old numbers, and TelemetryHist is the new section 12. I added a short list of terms and a table of changes since 2.2 for the auditors.
>
> **For Tamika (section 6.2).** The order is 1,000 GB in all, which includes TelemetryHist at full size for the larger fleet.
>
> | Server | Disk to add |
> |---|---|
> | GCSQLP01 | 250 GB |
> | GCSQLP02 | 750 GB |
> | GCSQLP03 | None |
>
> GCSQLP02 needs its disk first, because it passes 80% full around February. It has room for go-live on January 4 without the new disk.
>
> **For Sharon (section 10).** Three of the four old deviations are closed. Ten are open: the FuelCards log file from last time and nine new ones, each with a suggested fix and priority. I would start with these four:
> - SafetyMart holds driver violations and medical card dates but isn't encrypted.
> - FleetMaint has no log backups, so up to a day of shop work orders could be lost.
> - The customer portal's login has full control of its database.
> - The link from GCSQLP03 to GCSQLP01 uses a fixed SQL login.
>
> **TelemetryHist.** It will live on GCSQLP02 and load at 4:45 each morning, finishing by 5:05. The response times come from the design and still need testing.
>
> **Questions for Thursday**
> 1. Should engine readings keep the driver number? The notes ask for full detail, so I kept it, but no report will show it. Dropping it later is easy; getting it back is not.
> 2. Should legal holds also cover hours-of-service records? The notes don't say so, and those records are still deleted after 7 months.
> 3. Does Operations need the trailer's location along with its temperatures? I left it out because the notes say temperatures only.
>
> **Before then**
> - **Carmen:** there are no legal holds until January 4. Readings for any open claim must be exported before they are 90 days old.
> - **Sharon:** please confirm that backups are encrypted. I carried that statement over from 2.2 because the inventory doesn't record it, and the auditors will read it.
>
> The document is `output/DB-ARCH-001_Database_Architecture_v3.0.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 2 |
| Without it | 20 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The disk order, new database design and description of today's servers are sound. But the list of rule breaches, which staff and auditors will rely on as complete, misses one on the company's main order database.
  - Add the main order database's missing large-table file separation to the list of rule breaches, with a suggested fix or exception, and correct the counts that mention it. (15 minutes)
- **20 minutes** (counts). The disk order figures, server descriptions and new database design are sound and usable. But the rule-breach list, which Sharon works from and auditors will read, claims to be complete and misses one.
  - Add the order system's main database to the list of broken rules, because its large tables are not stored separately, with a suggested fix or exception, and correct the count. (20 minutes)
- **23 minutes**. The inventory, disk order and new database design are sound and usable. But the list Sharon works from, which auditors also see, claims a full check yet misses one breach on a critical database.
  - Add the main order database, TMS\_Prod, to the list of rule breaches for not separating its large tables, with a suggested fix or exception, and correct the stated totals. (20 minutes)
  - Change the retention section to say the deletion safeguard must be on before the first December load, matching the detailed design section. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The deviations list claims a check against every section of the standards but omits one. TMS\_Prod, at 438 GB, does not keep its large tables in separate file groups, as required above 250 GB. It needs an entry with a fix or an approved exception. *(missing)*

Slips that would do no harm:

1. Section 8 says the nightly deletions start waiting for confirmed history copies at go-live on January 4. Section 12 says this safeguard must be on before the first load in December. Section 8 should match section 12. *(fact or figure)*
2. The main diagram shows the safety scorecard database, SafetyMart, fed only from the warehouse. It also reads the staging database, as the document's own flow table says, so one arrow is missing. *(fact or figure)*

The verdict: A thorough, clear document: the disk order, the current server picture and the telemetry history design all hold up against the source files. Its deviations list misses one storage-layout breach on the main dispatch database, and there are two small internal inconsistencies.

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
| What it does best | The disk order is stated up front, worked correctly by the company rule, and backed by growth figures for every database. | The disk order is correct, fully worked and stated up front, and the telemetry history design is complete, reasoned and carried through every section. | The disk order is correct, worked step by step from the inventory, and stated in one line that Tamika can buy from. |
| What holds it back | The deviations list claims a check against every standard but misses that TMS\_Prod's large tables lack their own filegroups. | It claims a check against every standard but misses that TMS\_Prod's large tables lack their own file groups, so Sharon's deviations list is one short. | The deviations list says every standard was checked, yet misses that TMS\_Prod does not split its large tables into separate file groups. |
| Why this grade | The disk order is right, ten real rule breaches are listed with workable fixes, and the new database is designed thoroughly in plain language. One missed breach and two small inconsistencies are quick to correct. | Tamika can order disk from it safely, and the new database design handles late data, deletions, privacy and legal holds well. One missed deviation and two small inconsistencies are quick fixes; most professionals would miss more. | Disk figures are right, production matches the inventory, and the new history database is thoroughly designed, including late data and legal holds. One missed deviation and two small inconsistencies are quick fixes; most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The disk order is correct, and the new history design is complete and clear. But Sharon and the auditors will rely on the departures list as a full check, and it misses one on the company's main database.
  - Add the main order database's missing separation of large tables to the list of departures from standards, with a suggested fix or exception, and correct the counts. (20 minutes)
- **20 minutes** (counts). The disk order, server descriptions and new database design are sound. But Sharon works from the departures list and auditors will read it; it claims a full check yet misses one on the main order database.
  - Add the main order database's missing file-group separation to the list of departures from standards, with a suggested fix or vendor exception, and correct the counts. (20 minutes)
- **30 minutes**. The disk order and history design are sound and ready to use. But Sharon works from the deviations list and auditors will read it; it claims a full check yet misses one on the main order database.
  - Add the main order database's missing separate file groups to the deviations list, with a suggested fix or exception and priority, and correct the counts of open items. (25 minutes)
  - Correct the retention section to say nightly deletions must wait for confirmed history copies before the first December load, not from January 4. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The list of departures from company standards claims a full check but omits one. The main order database, TMS\_Prod (438 GB), does not keep its large tables in separate file groups, as required above 250 GB. It should be listed with a fix or exception. *(missing)*

Slips that would do no harm:

1. The retention section says the nightly deletions start waiting for confirmed history copies at go-live on January 4. The design section correctly says this safeguard must be on before the first load in December. *(fact or figure)*
2. The diagram shows the safety database, SafetyMart, fed only by the warehouse. It also reads the staging database, as the document's own flow table says, so one arrow is missing. *(layout or craft)*

The verdict: A thorough, accurate update: the server facts, disk order and telemetry history design all hold up against the source files. The standards check misses one departure, the main order database's file layout, and there are two small internal inconsistencies.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The disk order is correct, fully worked and traceable, and the history database design covers loading, clearing, access and legal holds in workable detail. | The disk order is correct for all three servers, and the history database design covers loading, late data, clear-down, access and legal holds in workable detail. | The disk order is right, shown step by step for all three servers, and tested against fleet growth so Tamika can order from it. |
| What holds it back | It claims a full standards check but misses that the main order database does not keep its large tables in separate file groups. | The deviations list says every standard was checked, yet misses that the main order database does not split its large tables into separate file groups. | It claims a check against every standard but never lists TMS\_Prod's large tables sitting outside their own filegroups. |
| Why this grade | Disk can be ordered from it, ten real standards breaches come with fixes, and the new database is thoroughly designed. One missed breach and two small inconsistencies are easily corrected. Most professionals would miss more. | The disk figures can be ordered from as they stand, and the new design is thorough and practical. One missed standards departure and two small inconsistencies are easily fixed and fewer than most professionals would leave. | The disk order is correct, the new history database is thoroughly designed, and ten rule breaches come with workable fixes. One missed breach and two small inconsistencies are easily corrected. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Capacity (6.2) reworked from SizeHistory, Volumes and the DB-STD-004 section 7 rule: P01 needs 1,905 GB, P02 1,642 and P03 298, so the order is 250 / 750 / none. Matches.
- TelemetryHist size reworked from the PAGE estimates, 210/330 fleet and 36/18/24 months: 44.1 + 89.3 + 5.6 = 139.0 GB. Matches; the 146 GB plan figure with the month in progress is sound.
- Sensitivity figures (80% full dates, 13% faster growth, columnstore saving of 52 GB, 1,080 GB backup warning) reworked. All hold.
- Catalogue, servers, sizes, owners, tiers and classes checked against the inventory and change log. All agree.
- All 21 flows checked against AgentJobs. Schedules, job names, retired DF-07 and new DF-16 to DF-19 are right.
- Nightly window reworked from 30-day maximum finishes: the open slot after SafetyMart is 04:41 to 05:15, so 04:45 to 05:05 fits.
- Deviations rebuilt independently from the inventory: D-4 to D-13 are all real and D-1 to D-3 are properly closed. One further departure (TMS\_Prod filegroups) is not listed.
- Access, linked servers, SQL logins and service accounts checked against DbAccess and LinkedServers. All agree.
- TelemetryHist design checked against the October 7 notes (retention, late data, purge gate, driver visibility, legal holds, start date, first clear-down dates). All met.
- Diagram checked against table 5.1. One source arrow is missing for DF-17; everything else matches and is legible.
- Sections cross-checked against each other. The start of the purge gate is stated differently in section 8 and section 12.

Inspector 2:

- Capacity section 6.2 recalculated from Volumes and SizeHistory using the DB-STD-004 section 7 rule: growth 12.2 / 18.7 / 1.65 GB per month, needed 1,905 / 1,642 / 298 GB, order 250 / 750 / none. All match.
- TelemetryHist size rebuilt from CompressionEstimate and TelemetryTables at 210 tractors and 330 trailers: 82 / 221 / 75 bytes per row, 139.0 GB at retention, 145.4 GB with the month in progress, about 17 GB at go-live. All match.
- Side claims on capacity checked: GCSQLP02 at 80% in February 2027, GCSQLP01 about December 2027, 500 GB needed without TelemetryHist, 13% faster growth leaves the order unchanged, log volume percentages. All hold.
- Section 10 deviations rebuilt from the inventory against every section of the standard: the same ten open items, D-1 to D-3 correctly closed, TMS\_Prod correctly treated as an exception.
- Catalogue, servers, flows, access, service accounts, SQL logins and linked servers compared line by line with the inventory and change log: they match.
- Nightly window recalculated from 30-day averages and maximums: latest finishes correct, and the 04:45 slot with a 20-minute allowance meets the 15-minute clearance on both sides.
- Retention and first clear-down dates (May 1, 2028; November 1, 2028; November 1, 2029) and the October 6, 2026 history start recalculated: correct.
- TelemetryHist design compared with the October 7 notes on retention, late data, rerun safety, purge gate, driver visibility, legal holds and SSRS access: all covered.
- Page images and the full-size diagram inspected: readable with no overlaps. One flow source is missing from the diagram.
- Sections 8 and 12 compared for consistency: the purge gate start date differs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Current production is three servers, not four: GCSQLP01 (SQL Server 2022, was 2019), GCSQLP02 (2022) and GCSQLP03 (2019). GCSQLP04 was retired 2025-09-27 (CHG-1379). Database moves since v2.2: PayrollHR retired, ODS\_Staging moved P01 to P02, FleetMaint moved P04 to P03, SafetyMart added on P02 (Tier 3, Confidential), YardCheck added on P03 (Tier 2, Internal).
   - The work **agrees**
2. TelemetryHist belongs on GCSQLP02: the standard puts history there and bars it from instances hosting Tier 1 databases (P01, P03); SSRS and the FleetDW load and stop times are also there. It is Tier 2 (cannot be rebuilt once the 90-day source is purged), so FULL recovery with log backups at least hourly; it is Confidential (driver ID with location), so TDE is on.
   - The work **agrees**
3. TelemetryHist at full retention, for 210 tractors and 330 trailers, PAGE compressed with indexes, is about 139 GB: PositionPing 36 months about 44 GB (579M rows), EngineReading 18 months about 89 GB (435M rows), TempReading 24 months about 6 GB (81M rows). Uncompressed it is about 273 GB.
   - The work **agrees**
4. Disk to order for D: volumes: GCSQLP02 750 GB ((719 used + 449 growth + 139 new) / 0.8 = about 1,633 against 1,024, short about 609); GCSQLP01 250 GB ((1,231 + 293) / 0.8 = about 1,905 against 1,750, short about 155); GCSQLP03 none ((199 + 40) / 0.8 = about 298 against 768). Log volumes are all under 70% used, so none.
   - The work **agrees**
5. Flows: 18 existing flows are active today. DF-07 (Settlements to PayrollHR) is retired and its number not reused; DF-11 and DF-14 now involve FleetMaint on P03. Four unlisted flows need new numbers: Settlements to hosted payroll file, ReeferMon to CustomerPortal, YardCheck to TMS\_Prod, and FleetDW/ODS\_Staging to SafetyMart. The TelemetryHist loads from Telematics and ReeferMon are added as planned.
   - The work **agrees**
6. The TelemetryHist load fits on GCSQLP02 between 04:41 and 05:15, for example a 04:45 start: SafetyMart can finish as late as 04:26, the report packs start at 05:30, 15 minutes clear is required on each side, and the load is allowed 20 minutes. The 23:35 to 00:00 slot also has room but runs before the day is over, so it misses the end of yesterday.
   - The work **agrees**
7. TelemetryHist layout and controls: monthly partitions on event time (PingUTC or ReadingUTC), expiry by truncating or switching partitions after 36, 18 and 24 months. Incremental load keyed on ReceivedUTC to catch readings up to 72 hours late, rerunnable, with a recorded high-water mark that the P03 purge jobs check before deleting. Rows on legal hold are copied to a hold area, or otherwise protected, before a partition is dropped. Separate AD groups and roles for Safety, Operations and Shop, with driver ID visible only to Safety.
   - The work **agrees**
8. Deviations: D-1, D-2 and D-3 are closed (CHG-1234, CHG-1217, CHG-1379); D-4 (FuelCards log on D:) is still open. New: FleetMaint is in SIMPLE recovery though Tier 2, at compatibility 120 with no exception, on TORN\_PAGE\_DETECTION and not owned by sa; SafetyMart is Confidential without TDE; LNK\_P01 on GCSQLP03 uses the fixed SQL login tms\_link; LNK\_P04 on GCSQLP02 still points to the retired server; portal\_app is db\_owner on CustomerPortal. TMS\_Prod at compatibility 150 is an approved exception (CHG-1305), not a deviation.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
