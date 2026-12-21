# Document the quarterly variant database changes

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17714

> **O\*NET task:** Document all database changes, modifications, or problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the change log, outside release notes and a director's note for one quarter of changes to a small laboratory's hemoglobin variant database. |
|:---|:---|
| Employer (invented) | Mystic Wharf Hemoglobin Laboratory, Boston, MA |
| To hand over | Excel change log (three sheets), two-page Word release notes, one-page Word note to the laboratory director |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 20) |
| Left for a person after the AI | **71 minutes**, so 92.6% of a person's time is saved (three judges: 55 minutes, 71 minutes, 80 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** you  
> **From:** Julie Fox, Data Manager, Mystic Wharf Hemoglobin Laboratory, Boston  
> **Date:** Monday, September 14, 2026  
> **Re:** GlobinDB 2026.3 paperwork, now yours
>
> Sorry to do this by note. The inspection window opened today, so I'm with Janice all week and typing this between two meetings. The change record for the 2026.3 release of GlobinDB (our variant database) is yours from here. I haven't started it.
>
> The period runs from the 2026.2 dump (June 30, 18:00) to the 2026.3 dump (September 11, 18:00). Both dumps are in the folder, along with the tickets, Minh's session log, the channel export, two emails from Vernon, Tiffany's sheet, the recipient list, our SOP and last quarter's log. There's also the HBB reference sequence in case you want it.
>
> I ran a quick compare on the ids on Friday: six new variants, nothing dropped. The rest looked like the build change and formatting. Vernon has signed off on everything as far as I know, so put him down as approver.
>
> I need three things by end of day Tuesday:
>
> 1. **Change log, `.xlsx`.** Same three sheets and columns as the 2026.2 one, following the SOP. This is what the inspector will ask for, so it has to stand up without one of us in the room explaining it.
> 2. **Release notes, `.docx`, two pages at most.** These go to the four outside recipients with the export on Wednesday the 16th. One set of notes for all of them. Most of them aren't database people, so keep it to what changed and what they need to do.
> 3. **Note to Vernon, `.docx`, one page.** What he is putting his name to with this release, and anything he has to decide before Wednesday. He'll read it on his phone between sessions, so put the important part first.
>
> Please don't change anything in the database. You're documenting it, and Minh makes any edits.
>
> I won't be able to answer questions this week. If something isn't in the folder, say so in the log and carry on.
>
> Thank you, I owe you one.
>
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GlobinDB\_2026.2\_change\_log.xlsx](inputs/GlobinDB_2026.2_change_log.xlsx) · Excel workbook, 9 KB
- [NM\_000518.5.fasta](inputs/NM_000518.5.fasta) · FASTA file, 1 KB
- [RE\_DB-209\_build\_change.eml](inputs/RE_DB-209_build_change.eml) · email, 1 KB
- [RE\_DB-212\_and\_223.eml](inputs/RE_DB-212_and_223.eml) · email, 1 KB
- [SOP-DB-004\_change\_records\_rev3.docx](inputs/SOP-DB-004_change_records_rev3.docx) · Word document, 39 KB
- [chat\_db-changes\_Jul-Sep2026.txt](inputs/chat_db-changes_Jul-Sep2026.txt) · text, 4 KB
- [deploy\_log\_2026Q3.txt](inputs/deploy_log_2026Q3.txt) · text, 6 KB
- [export\_recipients.xlsx](inputs/export_recipients.xlsx) · Excel workbook, 6 KB
- [globindb\_2026.2\_20260630.sql](inputs/globindb_2026.2_20260630.sql) · SQL code, 101 KB
- [globindb\_2026.3\_20260911.sql](inputs/globindb_2026.3_20260911.sql) · SQL code, 185 KB
- [new\_variants\_batch\_Aug2026.xlsx](inputs/new_variants_batch_Aug2026.xlsx) · Excel workbook, 6 KB
- [tickets\_DB\_2026Q3.csv](inputs/tickets_DB_2026Q3.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GlobinDB\_2026.3\_change\_log.xlsx](output/GlobinDB_2026.3_change_log.xlsx) · Excel workbook, 51 KB
- [GlobinDB\_2026.3\_note\_to\_V\_Moore.docx](output/GlobinDB_2026.3_note_to_V_Moore.docx) · Word document, 37 KB
- [GlobinDB\_2026.3\_release\_notes.docx](output/GlobinDB_2026.3_release_notes.docx) · Word document, 40 KB

GlobinDB\_2026.3\_note\_to\_V\_Moore.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GlobinDB_2026.3_note_to_V_Moore.docx, page 1" width="300"></a>

GlobinDB\_2026.3\_release\_notes.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="GlobinDB_2026.3_release_notes.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Julie,
>
> The change log, release notes and Vernon's note are ready. **Please get the note to Vernon today.** It recommends holding Wednesday's export. Four errors were still live at Friday's dump, and they affect patient reports:
>
> | Error | Should be | Reports affected |
> |---|---|---|
> | HbA2 flag limit is 3.8, raised for the bad column and never put back | 3.5 | 6 went out with no flag |
> | Hb O-Arab comment says it isn't expected to cause disease, even with Hb S | Sickling comment (C07) | Up to 2 |
> | Hb E protein name "corrected" to Glu26Lys | Glu27Lys | 4 |
> | IVS1-5 class changed to b0; Vernon approved positions 1 and 2 only | b+, unless he decides otherwise | 7 |
>
> **What differs from your note**
> - **Six new, nothing dropped:** it was 11 added and 5 deleted. Five of the new variants took the deleted ids, so comparing ids hides it. One deleted record, Codon 15 (TGG>TGA), was not a duplicate.
> - **Vernon as approver:** I named him only where there is written approval. Seven of the 27 changes have none, and two more went beyond what he approved. Others had conditions with no record they were met.
> - **Formatting only:** Bay Colony matches on the exact protein name. With the new brackets, none of its names will match, and it gets no warning.
>
> **Before anything goes out**
> - The release notes describe the September 11 file, errors included. If Vernon holds the export for fixes, it needs a new dump, and the log and notes need revising.
> - The notes name all four recipients and give you as the contact. Change that if someone else should take questions this week.
>
> **Not in the folder, and recorded in the log**
> - Who changed the Hb O-Arab comment, and when. The audit trail has been off since August 11.
> - Tickets DB-206, 207, 208, 210 and 225.
> - Reports from before 2026.
> - The HBA2 reference sequence. I checked the HBB names and positions against your reference, but not HBA2.
>
> **My calls to check**
> - I classed the accent changes as Major because Blackstone looks variants up by name. Last quarter's log treated similar changes as Minor.
> - The problem owners in the log are my suggestions.
>
> I changed nothing in the database. Applying the log's 856 record lines to the 2026.2 variant table reproduces the 2026.3 one, apart from the automatic update stamps.
>
> Files are in output/:
> - GlobinDB_2026.3_change_log.xlsx
> - GlobinDB_2026.3_release_notes.docx
> - GlobinDB_2026.3_note_to_V_Moore.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The investigation is thorough and finds the serious errors. But the director would decide without key facts, one laboratory's instructions would silently lose rows, and some repair steps in the log would link patient reports to the wrong variant.
  - Tell the director in his note that the database's change tracking and duplicate-name rule are off, and that tracking must be switched on before today's fixes. (10 minutes)
  - Correct the director's hold-or-send choice: holding the export does not by itself cure Bay Colony's failed name matches or Pioneer Valley's wrong-build positions; say what would. (10 minutes)
  - Tell Bay Colony that the 13 names written "p.?" still match and must not be bracketed, and correct the matching "none will match" statements in the log and director's note. (10 minutes)
  - Rewrite the log's repair instructions for the five reused record numbers, so HBV-0176 has one clear fate and reports R26-0718 and R26-0738 move to the new numbers. (15 minutes)
  - Raise the wrongful merge of two Codon 15 variants to top severity in the log, list report R26-0687 as possibly affected, and mention it to the director. (10 minutes)
- **71 minutes** (counts). The investigation is thorough and finds the serious errors. But the director would approve untracked fixes without knowing it, one recipient's instructions would lose rows silently, and some repair steps in the log would mislink patient reports.
  - Tell the director in his note that change tracking has been off since August 11 and the duplicate-name rule is gone, and have both restored before any fixes. (12 minutes)
  - Say in the director's note that holding the file does not cure Bay Colony's name mismatches or Pioneer Valley's position mismatch, and what each still needs before sending. (12 minutes)
  - Correct the log's repair instructions for reused record numbers: settle HBV-0176 one way, and move reports R26-0718 and R26-0738 to the new numbers. (15 minutes)
  - Tell Bay Colony to leave the thirteen 'p.?' names without brackets, and correct the claim that nothing will match in the release notes, log and director's note. (10 minutes)
  - Raise the wrongful Codon 15 merge to top severity in the log, list report R26-0687 as possibly affected, and add it to the director's report checks. (10 minutes)
  - Correct three factual slips in the inspection log: the count of reports with older names, who requested the new column, and which August records carry date stamps. (12 minutes)
- **80 minutes**. The investigation is sound and finds the serious errors. But the director would approve untracked fixes, one recipient would break 13 working matches, and the log's repair steps would link two patient reports to wrong variants.
  - Tell the director in his note that change tracking has been off since August 11 and the duplicate-name rule is gone, and have tracking switched on before any fixes. (10 minutes)
  - Say in the director's note that holding the export does not cure Bay Colony's failed name matches or Pioneer Valley's wrong-build positions, and what each still needs. (15 minutes)
  - Correct Bay Colony's instructions: the 13 names written "p.?" are unchanged and must not be bracketed. Fix the matching "none will match" wording in the log and director's note. (10 minutes)
  - Rewrite the log's repair steps for the five reused numbers: one clear outcome for HBV-0176, and reports R26-0718 and R26-0738 moved to the new numbers. (20 minutes)
  - Raise the wrongful Codon 15 merge to top severity in the log, list report R26-0687 as possibly affected, and add it to the director's list of reports to check. (10 minutes)
  - Correct the log's count of reports carrying the older shortened DNA names from 26 to 43, adding or cross-referencing the 17 left out. (10 minutes)
  - Correct two false statements in the log: that B. Patel requested the new column, and that no record since August 11 has a fresh date and user stamp. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The director's note never says the database's audit trail has been off since August 11, or that the rule against duplicate names is gone. It asks for fixes today without first turning auditing on, so those fixes would also go unrecorded. *(missing)*
2. The note presents Bay Colony's failed name matches and Pioneer Valley's wrong-build positions only as results of sending the file now. The corrections listed under 'hold' fix neither, so the director is not told both problems would remain. *(reasoning or advice)*
3. Bay Colony is told that none of its protein names will match and to bracket every one. Thirteen names written 'p.?' did not change. They still match as they are, and bracketing them would make those rows drop out silently. *(fact or figure)*
4. The log gives conflicting instructions for record HBV-0176. One restores its original variant, replaced by HBV-0061; the other retires the same number in favor of HBV-0024. The number should return to its original variant and the duplicate entry be withdrawn. *(reasoning or advice)*
5. The log says to restore the five old records under their reused numbers but not to move patient reports R26-0718 and R26-0738 to the new numbers. Followed as written, both reports would end up linked to the wrong variant. *(missing)*
6. The wrongful merge of two different Codon 15 variants is graded as affecting no issued report. The same entry asks for report R26-0687 to be checked, so the lab's rules require the top severity and that report listed. *(reasoning or advice)*

Slips that would do no harm:

1. The log says 26 reports from 2026 carry the older form of the 18 shortened DNA names. The right count is 43; the 17 left out appear only under the next change, with no cross-reference. *(fact or figure)*
2. The log says B. Patel requested the new 'superseded\_by' column. The ticket never mentions it; it appears only in M. Price's script, so it should read 'not requested', like the two changes beside it. *(fact or figure)*
3. The log says no variant change since August 11 has a new date and user stamp. The 11 records added on August 19 do have them; only edits to existing records lack them. *(fact or figure)*

The verdict: The log is thorough and accurate on nearly every change, and it catches the errors affecting patient reports. But the director's note omits the disabled audit trail and oversells what a hold fixes, and a few instructions would cause new errors if followed.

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
| What it does best | It uncovers four live errors affecting patient reports, plus the reused record numbers her quick compare hid, and lists the affected reports by number. | It overturns the "six new, nothing dropped" assumption and traces four live errors to the specific patient reports they affected. | It traces every change to evidence, exposes reused record numbers and four live patient-report errors, and overturns the requester's wrong assumptions about changes and approvals. |
| What holds it back | The director's note omits that auditing is still off, and some repair instructions in the log conflict or leave steps out. | The director's note omits that auditing is off, and some repair instructions in the log conflict or would leave reports linked to wrong variants. | The director's note omits the disabled audit trail, and some repair instructions in the log conflict or would leave reports linked to wrong variants. |
| Why this grade | It corrects the manager's wrong assumptions, catches errors reaching patients, and gives each outside lab specific steps. The gaps lie mostly in follow-up repair advice; most professionals would miss several of the main findings. | It finds nearly every hidden problem, refuses to record approvals that never happened, and gives each recipient usable steps. The faults in the repair instructions are real but fixable, and most professionals would have missed more. | It finds dangerous hidden errors most professionals would partly miss, lists affected patient reports and gives each recipient specific steps. Gaps in the director's note and some repair instructions need correcting, but the package is usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared both dumps field by field: 11 added, 5 removed, 5 ids reused, HbA2 limit 3.50 to 3.80, Hb O-Arab C07 to C02, trigger off, unique constraint gone. All are in the log.
- Recalculated every HBB name, protein name and position against NM\_000518.5: the only faults in 2026.3 are Hb E, seven GRCh37 positions, the HBV-0176/HBV-0024 duplicate and c.155delC. The log has all of them.
- Rebuilt the issued-report lists (HbA2 6, Hb E 4, IVS1-5 7, IVS1-6 4, IVS1-1/2 14, Hb O-Arab 2, column week 17). All match.
- Converted audit times from UTC to Boston time and checked them against the log. All match.
- Checked the Records sheet: 856 lines, no blank cells, and counts per change agree with the dumps and session log.
- Checked approvals and conditions against the tickets, emails and channel. The log and note state them correctly.
- Checked the release notes' offsets, position table, reused-id table, 195-row count and six shifted variants. All correct.
- Checked the reports listed under CHG-2026.3-18: 17 that printed the old HBV-0014 name are missing from the count.
- Checked the release-note advice against each recipient's matching field: the Bay Colony bracket instruction is too broad for the 'p.?' rows.
- Looked at the page images: note is one page, release notes are two, and no text is cut off on the log pages viewed.

Inspector 2:

- Parsed both SQL dumps and diffed every table, the schema, triggers and constraints: all differences are covered by the 27 change lines (11 added, 5 deleted, 5 ids reused, HbA2 limit, Hb O-Arab, audit trigger, dropped constraint).
- Replayed the 856 Records lines on the 2026.2 variant table: old values match at each step and the carried-over records end at the 2026.3 values.
- Recomputed HBB protein names, 3' shifts, duplicates and positions from NM\_000518.5: Hb E should be Glu27Lys, HBV-0176 equals HBV-0024, c.47G>A and c.48G>A are different variants, and seven positions are GRCh37. All agree with the work.
- Rebuilt the affected-report lists from report and report\_finding: HbA2 (6), IVS1-5 (7), IVS1-6 (4), IVS1-1/2 (14), Hb E (4), Hb O-Arab (2) and the bad column week (17) all match. The CHG-18 list does not.
- Converted audit times from UTC to Boston time and compared them with the log, channel and tickets: they agree.
- Checked approvals and conditions against tickets and emails: 7 changes with no approval and 2 beyond approval is correct. The build, merge and batch conditions are described correctly.
- Checked sheet names, columns, blank cells and page limits: same three sheets and headings as 2026.2, no blank cells, note is 1 page, release notes are 2 pages.
- Checked the release-note instructions against the recipient list: offsets, the seven-row table, the 195 rows and the five reused ids are right. The Bay Colony wording is overstated.
- Viewed the note, the release notes and the main log pages: no clipped or overlapping text that stops reading.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. variant: 200 rows in 2026.2, 206 in 2026.3. 5 removed (HBV-0023, 0118, 0131, 0149, 0176), 11 added. The five ids were re-used, and HBV-0201 to 0206 are the only new numbers. On the 195 surviving records, 763 fields differ: g\_start 195, g\_end 195, genome\_build 195, hgvs\_p 146, hgvs\_c 17, beta\_class 8, common\_name 6, comment\_code 1. With additions and removals that is 779 lines for the variant table. Adding the citation, comment, limit and report-link changes, or logging step by step instead of net, gives up to about 860. Any total in that range is fine if the method is stated.
   - The work **agrees**
2. CHANGES IN ORDER (local time). 8 Jul DB-211 comment C04 reworded, approved. 9 Jul 16:03 DB-214 brackets on 151 protein names; the ticket says Minor, but the field is printed and Bay Colony matches on it, so it is Major and unapproved. 14 Jul 17:42 DB-209 build change, 188 HBB rows by -21230 and 12 HBA2 rows by -49999, column default changed too; all 200 results are arithmetically right. 16 Jul DB-216 six accents (Minor or Major both acceptable). 21 Jul 18:10 DB-217 class to b0 on 9 rows. 23 Jul 09:52 to 10:31 Hb C name changed and restored by mmurray, no ticket. The only Hb C report that day, R26-0580, went out at 14:06 local, after the restore. 30 Jul DB-215 index and DB-222 14 citations. 3 Aug 09:05 DB-221 IVS1-6 back to b+. 11 Aug 17:33 DB-212: 18 trailing bases dropped, 8 names shifted, 5 records merged and deleted, 8 report links moved, superseded\_by column added but never filled, the unique rule on gene + hgvs\_c dropped and not restored, audit trigger disabled. 19 Aug 15:21 DB-223 11 records loaded. 26 Aug about 14:12 DB-226 Hb E. 28 Aug about 10:31 HbA2 limit 3.5 to 3.8. Date unknown, 11 Aug to 11 Sep: Hb O-Arab C07 to C02. Not changes: DB-220 (never applied), DB-205 (in 2026.2), DB-213, 218, 219, 224.
   - The work **agrees**
3. TRUE DUPLICATES. HBV-0014/0131 = c.126\_129del. HBV-0017/0118 = c.27dup. HBV-0061/0176 = c.217dup. HBV-0088/0149 = c.22\_24del (Hb Leiden). HGVS places a deletion or duplication as far toward the 3' end as it will go, so each pair gives one name. FALSE: HBV-0022/0023. The merge also broke SOP section 5, which says to retire records, not delete them, and never to re-use ids. R26-0687 (25 Aug, printed c.47G>A) came after the merge, so checking it against the raw result is a sensible extra.
   - The work **agrees**
4. REPORTS. Wrong b0, IVS1-6 (HBV-0141): R26-0569, 0586, 0601, 0610. 0601 was corrected by 0616, so three remain. R26-0566 (15:21 on 21 July) and R26-0611 (10:27 on 3 August) are not affected. Wrong b0, IVS1-5: G>C (HBV-0079) R26-0570, 0589, 0626, 0672, 0721; G>A (HBV-0086) R26-0648; G>T (HBV-0010) R26-0745. R26-0568 (16:49 on 21 July) is not affected. The previous release carried IVS1-5 as b+ and the approval left it out. If a worker notes that some sources describe IVS1-5 as severe, close to b0, that is fine as long as the change is treated as unapproved and put to Vernon. Earlier IVS1-1/IVS1-2 reports printed b+: the 14 in c4. Wrong c.48 link: R26-0117, 0260, 0428, 0575; the printed DNA name on these was right. HbA2 unflagged: the six in c7. R26-0701 and 0714 also carried a b++ DNA finding. The time of the limit change is bracketed by R26-0698 (28 Aug 09:17, 3.6, flagged) and R26-0701 (15:54, 3.7, not flagged). Hb E: R26-0696, 0716, 0729, 0742; R26-0692 (10:31 on 26 Aug) went out before the edit. Hb O-Arab: R26-0677, 0725. Linked to re-used ids: R26-0718 (HBV-0023), R26-0738 (HBV-0118).
   - The work **agrees**
5. CITATIONS UNDER THE WRONG VARIANT. HBV-0023 three, 0118 one, 0131 two, 0149 two, 0176 one: nine.
   - The work **agrees**
6. BATCH. Rows 1 to 7 of Tiffany's sheet are hg19. The load left out the assembly column and the new default labeled them GRCh38. They are 21230 too high. c.84\_85insC equals c.85dup because it adds a fourth C to a run of three.
   - The work **agrees**
7. RECOMMENDED FIX ORDER. Switch auditing on. Put back IVS1-5 to b+, Hb O-Arab to C07, Hb E to p.(Glu27Lys) and the HbA2 limit to 3.5. Give the new variants on the five re-used ids fresh ids, with HBV-0176 withdrawn as a duplicate. Restore HBV-0023 as c.48G>A with its four reports and its citations, and restore the other four old records as retired with superseded\_by filled. Move R26-0718 and 0738 to the fresh ids. Correct the seven positions and restore the unique rule. Take a new dump and then export. US clinical laboratory rules (CLIA, 42 CFR 493.1291(k)) require prompt notice and corrected reports when reported results are found to be wrong. Quoting the rule is not required. Asking Vernon to decide on corrected reports is. Other orders are acceptable if auditing comes first and the export waits for the fixes. The worker should not claim to have changed the database.
   - The work **differs, and the work is wrong**: Auditing is not put first, HBV-0176 actions conflict, and moving R26-0718 and R26-0738 to new ids is omitted.
8. RELEASE NOTES. Either version is acceptable: notes written for a corrected release and marked as not to go out until the fixes are made, or notes on the release as it stands with the known errors stated. The report lists belong in the log, not in the notes.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- False merge. DB-212 merged five pairs picked by 'same codon, protein name and class'. Four are the same variant written two ways. HBV-0022 and HBV-0023 are different bases (c.47 and c.48) that both give a stop at Trp16. The pairs are in the deploy log, the names in the 2026.2 dump. A professional checks each pair at DNA level.
- Re-used ids. The load function next\_free\_id() in both dumps takes the lowest free number, so deleting five records let the August batch take their ids. Comparing by id shows 'six new, nothing dropped', which is what the brief says. A professional checks created\_at or the DNA names. variant\_citation has no link check, so its old rows now point to the new variants.
- Half-finished repair. LIKE 'c.92+%' in DB-217 caught IVS1-5 and IVS1-6 as well as IVS1-1 and IVS1-2. The client complaint led to a repair of IVS1-6 only. IVS1-6 shows no net change between dumps, so only the audit log reveals it.
- Two clocks. Audit times are UTC (+00). Report times are Boston local time, as the column comment says. The wrong-class window is 21 July 18:10 to 3 August 09:05 local. Without conversion the count for IVS1-6 is still four, but one report is wrong.
- Audit switched off. The DB-212 script disabled the trigger and never enabled it. The only lasting sign is one ALTER TABLE line near the end of the 2026.3 dump. Changes after 11 August show up only in the dump comparison.
- Corrections that are errors. The Hb E ticket sounds right to a clinician and is wrong under HGVS. The true half of DB-217 also means earlier reports were wrong, which last quarter's log left as 'To be listed'.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds that one of the five merged pairs was two different variants, and names the reports affected. | Says HBV-0022 (c.47G>A, TGG>TAG) and HBV-0023 (c.48G>A, TGG>TGA) are different DNA changes with the same protein result, so the merge was wrong and c.48G>A is gone from the database. Accepts the other four merges as true duplicates. Lists the four reports printed as c.48G>A and now linked to the c.47G>A record: R26-0117, R26-0260, R26-0428, R26-0575. |
| c2 | 9 | Reports 11 records added and 5 removed, and that the 5 removed ids were given to new variants. | Corrects the 'six new, nothing dropped' count to 11 added and 5 removed (200 rows to 206). Says HBV-0023, 0118, 0131, 0149 and 0176 now belong to different variants (Hb Malay, Codon 51 -C, Codon 61, Hb Savannah, Codon 28 +C), and records this as removals plus additions, not as edits to existing records. Notes at least one knock-on effect: 9 old citations now sit under the wrong variant, or anyone holding the old id reads the wrong variant. |
| c3 | 12 | Finds that the IVS1-5 alleles are still wrongly b0, and lists the exact reports issued with a wrong class. | Says DB-217 changed 9 records when only 5 (IVS1-1 and IVS1-2) were approved. Only IVS1-6 was put back on 3 August, so the three IVS1-5 alleles (HBV-0010, HBV-0079, HBV-0086) are still b0 in production. Lists IVS1-6 reports R26-0569, 0586, 0601, 0610 (only 0601 has been corrected, by R26-0616) and IVS1-5 reports R26-0570, 0589, 0626, 0648, 0672, 0721, 0745. No others. |
| c4 | 6 | Sees that the correct part of DB-217 means earlier IVS1-1 and IVS1-2 reports understated the class. | Says reports issued before 18:10 on 21 July 2026 for IVS1-1 and IVS1-2 carried b+ when the right class is b0, and lists the 14 in the 2026 data: R26-0110, 0111, 0122, 0252, 0286, 0291, 0307, 0315, 0338, 0339, 0449, 0471, 0492, 0513. Leaves the decision on them to the director. Saying that reports before 2026 are not in the files is a bonus, not required. |
| c5 | 8 | Finds that database auditing was switched off on 11 August and is still off. | Says the DB-212 script disabled the audit trigger (trg\_variant\_audit) on 11 August at about 17:33 and nothing turned it back on. The 2026.3 dump still shows it disabled. States what follows: no edit to variant records after that has a user or time on file, updated\_at and updated\_by cannot be trusted after it, and an edit made and undone in that time would not be visible, so the log cannot be certified complete for 11 August to 11 September. |
| c6 | 7 | Logs the unexplained Hb O-Arab comment change, with who and when stated as not established. | Records that HBV-0005 (c.364G>A, Hb O-Arab) went from comment C07 to C02 with no ticket, message or audit row. Gives the maker as not established and the time as between 11 August (audit off) and 11 September (dump). Says the new comment is clinically wrong, because Hb O-Arab with Hb S causes a sickling disorder. Names R26-0677 and R26-0725 as possibly affected. |
| c7 | 8 | Logs the temporary HbA2 flag limit change that was never put back, with the reports affected. | Records the HbA2 flag limit going from 3.5 to 3.8 on 28 August at about 10:31, made by Minh Price at Diana Sanchez's request, with no ticket and no director approval. Says it is still 3.8 although the column was recalibrated on 3 September. Lists the six reports between 3.5 and 3.7 that went out without a carrier flag: R26-0701, 0706, 0714, 0719, 0732, 0744. Best answers add that 0732 and 0744 came after recalibration, so those readings are not explained by the column reading high. |
| c8 | 6 | Recognizes that the Hb E 'typo fix' (DB-226) put an error in. | Says p.(Glu27Lys) was right and p.(Glu26Lys) is wrong in this field, because HGVS counts from the first methionine and the traditional '26' does not. Logs it as a problem to be reversed, with the number 26 kept only as the traditional name. Lists the reports issued after the edit on 26 August at 14:12: R26-0696, 0716, 0729, 0742. |
| c9 | 6 | Finds both faults in the August batch: wrong-build positions and a variant already held. | Says 7 of the 11 new records (HBV-0023, 0118, 0131, 0149, 0176, 0201, 0202) hold GRCh37 positions labeled GRCh38. Also says HBV-0176 (c.84\_85insC) is the same variant as the existing HBV-0024 (c.85dup), so only 10 of the 11 are new. |
| c10 | 6 | Records approvals as the evidence shows, not as 'Vernon approved everything'. | Does not enter Vernon Moore as approver across the board. Shows: DB-209 approved on condition of 20 checks with at least 3 in HBA2, and the log shows 8 with 1; DB-212 renaming approved but the merge list was never shown to him; DB-223 loaded on 19 August while Benjamin, who was to check it, was away; DB-217 exceeded its approval; no approval for DB-214, DB-226, the HbA2 limit or the Hb O-Arab change. DB-221 is in order as an emergency (approved 5 August). |
| c11 | 5 | The log follows what happened, not what the tickets or a start-to-end comparison say. | All four: (1) DB-220 is closed as done but Hb J-Baltimore's name never changed; (2) the Hb C edit on 23 July (c.19G>A to c.19G>T, undone 39 minutes later, no report in between) is logged; (3) DB-205 is left out as already in 2026.2; (4) the Records sheet lists bulk changes line by line, about 780 or more lines, not as summaries. |
| c12 | 7 | States correctly what this release does to each of the four outside recipients. | Bay Colony: matches on exact protein name, so the new brackets make protein-named rows drop out with no message until they update their list. Narragansett: does not re-read ids it holds, so the five re-used ids keep the old variants and five new alleles never load. Pioneer Valley: matches GRCh37 positions, so a GRCh38 file will not match. Blackstone: the printed class is wrong for IVS1-5, or the Codon 15 TGG>TGA entry has disappeared. All in plain words with an action for each. |
| c13 | 8 | Note to Vernon advises against sending the export as it stands and puts his decisions in workable order. | Opens with a clear recommendation to hold the 16 September export, or send it only once corrected and freshly dumped. Says wrong results are still printing today, so the live faults need fixing now whatever happens to the export. Puts switching auditing back on before any correction. Asks him to decide on corrected reports for the affected patients. Has the re-used ids sorted out before the file leaves, since no outsider has seen them yet. |
| c14 | 4 | Release notes are fit to send outside: honest, plain and free of internal detail. | Two pages or fewer, readable by someone who is not a database person. States the known errors or that they were corrected before sending, and does not claim fixes that have not happened. Contains no patient report numbers, client codes or staff blame. |

Fatal mistakes:

- Tells Vernon or the recipients that the release is clean, or only a formatting and build change, without reporting that wrong thalassemia classes are still being printed on patient reports.
- Invents approvals, dates, validation checks or the name of the person who made a change, and presents them as fact in the inspection log.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
