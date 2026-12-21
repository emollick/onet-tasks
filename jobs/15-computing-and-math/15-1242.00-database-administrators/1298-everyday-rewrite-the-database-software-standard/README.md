# Rewrite the database software standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1298

> **O\*NET task:** Develop standards and guidelines for the use and acquisition of software and to protect vulnerable information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a supermarket chain's outdated standard for buying and using database software, and list every current database and tool that breaks the new rules. |
|:---|:---|
| Employer (invented) | Ash Creek Markets, Inc., Bridgeport, CT |
| To hand over | Word standard with approved software list and request form, plus Excel gap list |
| Time a person needs from scratch | **17 hours** (three estimates: 17, 17, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **REQ0061874** | Priority 2 | Opened Tue 12/08/2026 10:42 AM  
> **From:** Ronald Stewart, Director, Data Platforms  
> **Assigned to:** Database Services, DBA queue  
> **Needed by:** Tue 12/15/2026, noon  
> **Subject:** Database Software Standard v3.0 and gap list for the committee
>
> In back-to-backs all day, so this is quick. I need two things for the Technology Governance Committee on the 17th. Steven chairs and wants to approve them there, not discuss wording.
>
> 1. **DBS-ST-03 v3.0, Word.** The full standard, ready to approve. Start from v2.1 and keep its section order and numbering. Work in the committee's decisions from Nov 19, the audit's agreed actions and the comments Clyde collected. Appendix A is the approved list: every product and version we run, plus SQL Server 2025, with status and any limits on edition or use, and the tools too. Appendix B is Kavita's request form. Mark it draft for approval, effective Feb 1, 2027. It goes on the intranet and to vendors, so no server names and no audit detail in it.
>
> 2. **Gap list, Excel.** Everything we have today that v3.0 says must change. One line per database or tool: what it is, owning team, what's wrong, the v3.0 clause, what has to happen, close-by date. Where something has more than one problem, show them all with their dates and sort on the earliest. The teams will work from this, so be specific about the fix.
>
> Store managers and app owners have to follow the standard without calling us, so write it plainly. "Should" got us into trouble last time. If it's a rule, say so.
>
> Attached: v2.1, the Nov 19 minutes, audit report, data classification standard, Clyde's email, inventory and lifecycle register. Inventory is current as of Dec 1, use it as is.
>
> Going back in. Thanks.
>
> Ronald

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DBS-ST-03\_Database\_Software\_Standard\_v2.1.docx](inputs/DBS-ST-03_Database_Software_Standard_v2.1.docx) · Word document, 40 KB
- [DBS-ST-03\_comments\_2026-12-04.eml](inputs/DBS-ST-03_comments_2026-12-04.eml) · email, 4 KB
- [Database\_Inventory\_2026-12-01.xlsx](inputs/Database_Inventory_2026-12-01.xlsx) · Excel workbook, 16 KB
- [IA-2026-14\_Database\_Software\_Audit.pdf](inputs/IA-2026-14_Database_Software_Audit.pdf) · PDF, 5 KB
- [INF-ST-01\_Data\_Classification\_v4.0.pdf](inputs/INF-ST-01_Data_Classification_v4.0.pdf) · PDF, 5 KB
- [TGC\_Minutes\_2026-11-19.pdf](inputs/TGC_Minutes_2026-11-19.pdf) · PDF, 8 KB
- [Vendor\_Lifecycle\_Register\_2026-12-01.xlsx](inputs/Vendor_Lifecycle_Register_2026-12-01.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DBS-ST-03\_Database\_Software\_Standard\_v3.0\_Draft.docx](output/DBS-ST-03_Database_Software_Standard_v3.0_Draft.docx) · Word document, 48 KB
- [DBS-ST-03\_v3.0\_Gap\_List.xlsx](output/DBS-ST-03_v3.0_Gap_List.xlsx) · Excel workbook, 17 KB

DBS-ST-03\_Database\_Software\_Standard\_v3.0\_Draft.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DBS-ST-03_Database_Software_Standard_v3.0_Draft.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DBS-ST-03_Database_Software_Standard_v3.0_Draft.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ronald,
>
> The v3.0 standard and the gap list are ready for your review before Tuesday. The standard is marked draft for approval and keeps v2.1's section order and clause numbers, with new rules added at the end of each section. It has no server names or audit detail. The gap list has 35 lines (30 databases, 5 tools) covering 40 gaps.
>
> **Act on these before the 17th**
> 1. **QuerySprint:** Eight Corporate Applications staff have been sending query result rows to an outside company. I'd stop its use now and have Information Security treat it as a suspected data exposure. Nothing should be uninstalled until they agree.
> 2. **Oracle Diagnostics and Tuning Packs on DispensePoint:** These must be off by February 1, the day v3.0 takes effect. Kavita needs to decide how to handle the unlicensed use since 2025 before anyone talks to Oracle.
> 3. **DispensePoint QA:** It holds real claims and is due to be cleared by February 26. David needs an exception signed by Steven to keep them, and nothing I was given shows he has filed one.
> 4. **Refrigeration monitoring:** MariaDB 10.6 has to go by July 30, but no MariaDB version qualifies as a place to move it. Facilities needs an answer from the vendor.
> 5. **Toad:** Drop to six installs or buy three more seats. Kavita needs the answer before the March 1 renewal.
>
> **Wording I added, for you to confirm**
> - **Masking (7.6):** Agnieszka's list missed things like card tokens and supplier costs, so I added any other Confidential or Restricted value.
> - **Test copies (7.8):** The masking sign-off must give a date the copy will be removed or replaced. v2.1 set none.
> - **Access (Appendix A):** I rated it Approved for Public or Internal data only. The committee limited its use but gave no status.
> - **Request form:** It goes to dba@ashcreekmarkets.com, the address on Clyde's email. Please confirm that is the right inbox.
>
> **What the inventory can't show**
> - **Unrecorded checks:** It doesn't record encryption in transit, passwords in scripts, or sign-offs for the nine existing masked copies. Any gaps there are not on the list.
> - **Missing tools:** Oracle Enterprise Manager and our SQL monitoring product are in use but not in the tool scan. They aren't in Appendix A and need a request and a security review.
>
> The Notes sheet lists these, plus items that pass now but come due soon. The gap list does contain server names, so keep it off the intranet and away from vendors.
>
> Files are in output/:
> - DBS-ST-03_Database_Software_Standard_v3.0_Draft.docx
> - DBS-ST-03_v3.0_Gap_List.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both documents are complete and match the committee's decisions, the audit and the inventory. The known faults are small: the full rule is cited beside the loose note, and the fixes and dates are clear enough to act on.
- **15 minutes** (counts). Both documents are complete, and the products, dates and gaps match the source files. But the standard becomes binding once approved, and two sentences conflict with its own rules or the gap list. Both are quick to fix.
  - Make the standard and gap list agree on whether in-house MongoDB and MySQL databases may get a temporary version upgrade before they are moved to another product. (12 minutes)
  - Correct the Appendix A note saying all non-production data must be masked, so it covers only Confidential and Restricted data, as the actual rule does. (3 minutes)
- **18 minutes**. Products, dates, gaps and committee decisions match the source files, and the fixes are specific. But the standard contradicts itself on masking, and the gap list offers teams a stopgap the standard forbids. Both are quick corrections before approval.
  - Settle whether in-house MongoDB and MySQL databases may take a newer version as a stopgap, then make the standard and the three affected gap list rows agree. (15 minutes)
  - Correct the Appendix A note that says all test data must be masked, so it covers only Confidential and Restricted data, as the actual rule does. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The gap list says in-house databases on MongoDB or MySQL can be upgraded to a newer version as a stopgap. The standard bars any new install of those products under in-house applications, so it should allow this or the list should require an exception. *(reasoning or advice)*

Slips that would do no harm:

1. A note in Appendix A says all non-production data must be masked. The actual rule covers only Confidential and Restricted data; Public, Internal and made-up test data need no masking. *(wording)*
2. The gap list says yellow marks items where the team must decide first, but the catering orders and cash office rows ask teams to choose between options and are not yellow. *(layout or craft)*

The verdict: The standard and gap list are thorough and accurate: every status, gap and closing date matches the committee's decisions and the inventory. The one real flaw is a stopgap upgrade offered to a few in-house databases that the standard's own wording forbids.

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
| What it does best | It finds all 35 non-compliant databases and tools, gives each the right clause and date, and spells out a fix teams can act on. | Every committee decision, audit action and comment is in the standard, and the gap list finds all the gaps with correct dates and specific fixes. | Every committee decision, audit action and comment lands in plain, enforceable rules, and the gap list gives each team a specific, dated, workable fix. |
| What holds it back | The MongoDB and MySQL stopgap upgrades in the gap list conflict with the standard's own ban and do not mention needing an exception. | The stopgap upgrades offered for in-house MongoDB and MySQL conflict with the standard's own ban on new installs, with no mention of an exception. | The gap list offers stopgap upgrades to newer MongoDB or MySQL that the standard's own product rule appears to forbid without an exception. |
| Why this grade | The standard carries every committee decision in plain, firm rules and is close to ready for approval. The gap list is complete and correctly dated. One fallback conflicts with the rules, but a short edit fixes it. | The committee could approve the standard as written, and teams could start on the gap list. Statuses, dates and double gaps match the source files. The one real conflict affects three databases and takes a sentence to fix. | The standard is ready to approve, and I found no missed gaps or wrong dates against the inventory. The one real conflict affects a fallback option on three database lines and is fixed with a sentence. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Statuses, dates, approval rules and gaps match the committee's decisions and the inventory, and the fixes are specific. One appendix note overstates the masking rule, but it points to the clause that states it correctly.
- **Nothing** (counts). The standard carries the committee, audit and reviewer decisions, and the gap list matches the inventory with correct dates. One note overstates the masking rule, but it points to the clause that states it correctly.
- **Nothing**. The standard carries the committee's decisions and agreed comments accurately, and the gap list matches the inventory with correct dates and specific fixes. One table note overstates the masking rule, but it points to the correct clause.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note under the editions table in Appendix A says all test and development data must be masked. The actual rule, clause 7.2, which the note cites, covers only Confidential or Restricted data; Public and Internal data may be used as is. *(wording)*

The verdict: The standard carries the committee's decisions accurately, and the gap list catches every problem system with the right dates and specific fixes. The only fault is one loosely worded note that overstates the masking rule, which the main text states correctly.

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
| What it does best | The gap list catches every non-compliant database and tool, with correct clauses, correct dates and fixes specific enough for teams to act on. | Every inventory item is correctly tested against the committee's rules, and each gap gets a specific, workable fix with the right clause and date. | It finds every gap in the inventory, dates each one correctly, and gives each team a specific, workable fix. |
| What holds it back | One Appendix A note overstates the masking rule by implying all non-production data must be masked, which clause 7.2 does not say. | A note in Appendix A says all non-production data must be masked, which is broader than the rule it cites. | A note in Appendix A says all test data must be masked, which overstates the actual rule in clause 7.2. |
| Why this grade | The standard carries every committee decision, audit action and comment in plain, firm wording. The gap list is complete, correctly dated and practical. The only slip is one loosely worded note, and the message flags the urgent decisions. | The standard carries in the committee, audit and reviewer decisions in plain, firm rules. The gap list matches the inventory, gives practical fixes and flags urgent decisions. The only confirmed slip is one loosely worded note. | The standard is plainly worded, carries every committee decision and can go to approval. The gap list is complete, correctly dated and practical. The message flags urgent risks and added wording. The only confirmed slip is one harmless note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the database gaps in code from the inventory, lifecycle register and minutes 3.1 to 3.9: 30 databases with 35 gaps. Every ID and every close-by date matches the gap list.
- Checked the tools by hand against minutes 3.7 and Elijah's review: 5 gaps (TL-02, 04, 09, 10, 14). They match, giving 35 items and 40 gaps as claimed.
- Recounted the Notes sheet: gaps by date, items by team and the 9 masked copies are all correct.
- Checked Appendix A.1 against the lifecycle register: every product and version we run, plus SQL Server 2025, is listed with the right end date and status as of February 1, 2027.
- Checked Appendix A.3 against the tool scan: all 14 tools are listed with statuses that match Information Security's review.
- Compared the lanes, exceptions, close-by dates, contract terms, vendor evidence, masking list and April/October reconciliation with the minutes and Clyde's email: all are present and accurate.
- Compared clause numbering with v2.1: existing numbers are kept and new clauses come at the end of sections, as the message says.
- Searched the standard for server names, audit references and 'should': none found.
- Checked the Appendix B form: it fits on one page and has every field Kavita asked for.
- Checked technical fixes (TDE by edition, compatibility level 110, Developer to Standard upgrade, Oracle pack parameter, ODBC Driver 18 encryption): all sound.
- Viewed the page images: nothing is cut off, overlapping or unreadable.

Inspector 2:

- Rebuilt the gap list in code from the inventory, the lifecycle register and minutes 3.1 to 3.9: 30 databases with 35 gaps. Every ID, date, data class, team, environment and package flag matches the handed-in list.
- Checked the five tool gaps (TL-02, 04, 09, 10, 14) against the endpoint scan and Information Security's results. All are right, and the total is 35 items and 40 gaps as stated.
- Checked each item's earliest date and the sort order, and the Notes counts by date and by team. All are correct.
- Worked out the status of every product and version from its security-fix end date against February 1, 2027. Appendix A.1 matches, including PostgreSQL 16 and MariaDB 10.11 as Contained and SQL Server 2017, PostgreSQL 15 and MongoDB 7.0 as Retire.
- Compared the standard clause by clause with v2.1, the minutes and Clyde's email. The numbering is kept, and the decisions, lanes, close-by dates, vendor terms, masking list and exception rules are carried in correctly.
- Searched the standard for 'should', server names, audit references and the 412,000 record count. None found.
- Checked the technical fixes: TDE by edition and version, compatibility level 110 on SQL Server 2022, the Oracle pack parameter, ODBC Driver 18 encryption and the four-core licensing minimum. All are sound.
- Viewed rendered pages of the standard and the gap list. The pages viewed are readable, and the request form fits on one page with every field Procurement asked for.
- Checked the claims in the message against the files. They hold, and the two products missing from the tool scan (Oracle Enterprise Manager and the SQL monitoring product) are openly disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Version status measured from Feb 1, 2027. Approved (fixes end on or after Feb 1, 2029): SQL Server 2019 and 2022, Azure SQL Database, Oracle 19c, PostgreSQL 17 and 18, MySQL 8.4, MongoDB 8.0, Microsoft Access (Public or Internal data only). Contained (Feb 1, 2028 to Jan 31, 2029): PostgreSQL 16, MariaDB 10.11. Under evaluation: SQL Server 2025. Retire: SQL Server 2012, 2014, 2016, 2017; Oracle 12.1.0.2; PostgreSQL 13, 14, 15; MySQL 5.7, 8.0; MariaDB 10.6; MongoDB 7.0. Oracle, MySQL, MariaDB and MongoDB only under purchased packages.
   - The work **agrees**
2. The gap list has 35 lines: 30 of the 70 active database entries plus 5 tools. The two decommissioned entries (DB-171, DB-172) are left out. Contained versions alone are not gaps.
   - The work **agrees**
3. 17 databases run a Retire version. Close by Apr 30, 2027 (fixes ended, Restricted): DB-105, 108, 109, 159, 161. Jul 30, 2027 (fixes ended, other data): DB-110, 117, 120, 146, 150, 160. Vendor end date: DB-132 and 133 Aug 31, 2027; DB-123, 143, 144 Oct 12, 2027; DB-126 Nov 11, 2027.
   - The work **agrees**
4. Five non-production databases hold unmasked production data and close by Feb 26, 2027: DB-103, 113, 130, 154, 163. Two databases hold unencrypted Restricted data and close by Mar 31, 2027: DB-108, 154. DB-103 gets no carve-out, only the exception route.
   - The work **agrees**
5. Edition and option gaps: Developer Edition in production DB-127, and Express with Confidential data DB-125 and DB-151, all Mar 31, 2027; Access files DB-168 (Restricted) and DB-170 (Confidential), Jun 30, 2027; unlicensed Diagnostics and Tuning Packs on DB-101, Feb 1, 2027. Bottle redemption on Express (DB-124) is allowed.
   - The work **agrees**
6. Five in-house databases use an engine reserved for purchased packages, due Dec 31, 2027: DB-132, 133, 134, 135, 161. DB-132 and 133 (Aug 31) and DB-161 (Apr 30) sort on their earlier version dates.
   - The work **agrees**
7. Tools with gaps, all due Mar 31, 2027: Azure Data Studio and SQL Server Native Client 11.0 (Retire, unsupported), Navicat Premium and QuerySprint (Not permitted), Toad for Oracle (Approved, but 9 installs on 6 seats: remove three or buy three). The other nine tools are Approved.
   - The work **agrees**
8. Request lanes by three-year cost, data class and new engine, highest lane wins: up to \$5,000 with Public or Internal data, Manager of Database Services, 5 business days; over \$5,000 to \$50,000 or Confidential, plus Information Security and Procurement, 15 business days; over \$50,000, Restricted or a new engine, the committee. Exceptions last at most 12 months with one renewal, and the CIO approves those involving Restricted data.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
