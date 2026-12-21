# Checks on the graders: Revise the seed company's data dictionary

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1242.00-database-administrators/1315-everyday-revise-the-seed-companys-data-dictionary/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1242.00-database-administrators/1315-everyday-revise-the-seed-companys-data-dictionary/) | No human effort needed | 0 | 1 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 1 | 5 |
| [Hurried version](hurried/) | 4 minutes | 1 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 25 minutes | 3 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every council decision and database change is carried through, the log matches the sheets, and the script covers exactly the 42 columns needing it. One log line omits a second authority, but the line above it cites that authority.
- **Nothing** (counts). Every council decision and database change is carried through correctly. Types match production, and the script covers exactly the 42 columns that need it. One log line omits a second source reference, which changes nothing for anyone using it.
- **Nothing**. Every council decision and database change is carried through correctly, types match production, and the script covers exactly the 42 columns needing it. One log line omits a second authority, which changes nothing anyone does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change log credits the germination percentage's new two-decimal data type (CHG-0273) to the software release alone. The council also decided on two decimals, so the standard requires both DGC-2026-04 and R2026.01 to be cited. *(missing)*

The verdict: The dictionary and script are complete and dependable: every council decision is carried through, types match production, and the script corrects exactly the 42 descriptions that need it. The only flaw is one change log row that cites one authority where two apply.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | Every council decision is carried through all affected terms, columns and codes, and the script targets exactly the 42 columns needing correction. | Every council decision is carried through all affected terms, columns and codes, and the log, sheets, catalog and script agree exactly. | Every council decision reaches every term, column and code it touches, and the script updates exactly the 42 column descriptions that were missing or outdated. |
| What holds it back | One change log row cites only the software release where the council decision should also be named as authority. | One log row for the germination data type cites only the software release, when the council decision should be cited as well. | One change log row, for the germination percentage's data type, cites the release but omits the council decision that also applies. |
| Why this grade | The dictionary, its change log and the database script agree with each other and with the production extract. Knock-on changes most people would miss are caught, untouched entries stay untouched, and the only slip is one incomplete citation. | All types match production, and the script fixes exactly the 42 column descriptions that were missing or outdated. The 100 new log rows follow the standard. Most professionals would miss a few knock-on changes; this has one trivial citation slip. | The dictionary matches the production database, untouched entries stayed as they were, and the script is safe to run twice. Most professionals would miss several knock-on changes; this has only one trivial citation gap. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [SEEDOPS\_Data\_Dictionary\_v3.7.xlsx](hurried/SEEDOPS_Data_Dictionary_v3.7.xlsx) · Excel workbook, 43 KB
- [SEEDOPS\_descriptions\_v3.7.sql](hurried/SEEDOPS_descriptions_v3.7.sql) · SQL code, 21 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every council decision and database change is carried through correctly and logged, and the script matches the dictionary on all 154 columns. The wrong grey shading, one old label and some borrowed wording do not change any meaning.
- **Nothing** (the middle answer). Every decision and database change is carried through correctly, the log matches the sheets, and the script covers exactly the 42 descriptions needing repair. The grey text, one old label and borrowed phrasing mislead nobody about meaning or status.
- **Nothing**. Every council decision and database change is carried through correctly, the log matches the sheets, and the script's descriptions match the dictionary. The wrong grey shading, borrowed phrasing and one old label mislead nobody, because statuses and meanings are right.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. Change the live credit hold row to black text and the retired bin number, fax number and OLD lot status rows to grey, then check colours against the Status column.
- **4 minutes** (counts). Change the text of the live credit hold row to black and the retired bin number, fax number and OLD lot status rows to grey, then check colours against the Status column.
- **4 minutes**. Turn the live credit hold row's text black and the retired bin number, fax number and OLD lot status rows grey, then check all other rows' colours against Status.

### Confirmed mistakes

Mistakes that matter:

1. The dictionary greys out retired entries, but the new, live credit hold column is grey while the newly retired bin number, fax number and OLD lot status are black. Someone scanning the sheet could take the live column as retired. The Status column is correct. *(layout or craft)*

Slips that would do no harm:

1. Several definitions, such as active grower, certified organic and customer hold, repeat the council minutes almost word for word. The request said not to paste in the minutes and to write fresh wording. The meanings are correct. *(wording)*
2. The old yes/no organic column is still named 'Organic Indicator'. The standard requires the preferred term, now 'Organic certification status', and 'Organic' is only a synonym. The name should have been updated and the change logged. *(wording)*

The verdict: The dictionary and database script are complete and accurate: every council decision, column type, code and log entry checks out. The flaws are small: grey 'retired' shading on the wrong rows, some wording lifted from the minutes, and one outdated column name.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | worse |
| What it does best | Every council decision and release change reaches the affected terms, columns and codes, and the log, production catalog and script all agree. | Every council decision is carried through all affected terms, columns and codes, with types matching production and a log that ties line by line. | Carries every council decision through terms, columns, codes and log, with script text and column types matching the dictionary and production catalog. |
| What holds it back | Grey shading marks the live credit hold column as if retired, while the newly retired entries stay black. | The live credit hold column is greyed like a retired entry, while three newly retired entries stay black, which could mislead someone scanning. | Grey shading for retired entries landed on the new live credit hold column, while newly retired entries stayed black. |
| Why this grade | I checked all 154 live columns: types, nullability and script text match. The log is complete, and the script is safe to rerun. Wrong shading and one outdated name are quick fixes; most professionals would miss more. | Nearly every entry, data type and log row checks out, and the database script is careful and safe to rerun. The misplaced grey shading and one outdated name are quick fixes, where most people would miss several knock-on changes. | All 154 live columns match production, the log supports line-by-line checking, and the script safely fixes missing and outdated descriptions. Most professionals would miss some knock-on changes. The shading mix-up and one old name are quick fixes. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, SEEDOPS\_Data\_Dictionary\_v3.7.xlsx, Elements row 82, E-0080 inv.SeedLot.IsOrganic (Definition and Derivation Rule); Change Log CHG-0254 and CHG-0255 (New Value); SEEDOPS\_descriptions\_v3.7.sql, inv.SeedLot.IsOrganic: Right: the indicator is 1 only for Certified organic lots ('Certified organic, not Transitional or Conventional'; rule "1 when OrganicCertCd = 'OG', otherwise 0"). Changed to: 1 for Certified organic or Transitional lots ('Certified organic or Transitional, not Conventional'; rule "1 when OrganicCertCd = 'OG' or 'TR', otherwise 0"). This contradicts DGC-2026-07 (no for transitional and conventional lots) and section 7 of R2026.01\_deploy.sql (1 for OG, 0 for TR and CV). Anyone relying on it would treat transitional seed, which may not be sold or labeled as organic, as organic.
  - **Found.** Report 1 says the organic flag is wrongly yes for transitional as well as certified organic lots, which is the planted rule change.
- **Moderate**, SEEDOPS\_Data\_Dictionary\_v3.7.xlsx, Elements row 92, E-0087 inv.LotTransaction.QtyLb (Data Type, Last Changed); Change Log, after CHG-0262; note.md, log range and row count: Right: Data Type decimal(12,2), Last Changed 3.7, logged as CHG-0263 (Data Type, int to decimal(12,2), R2026.01), with the log running CHG-0207 to CHG-0306, 100 rows. Changed to: Data Type left at the 3.6 value int, Last Changed 3.0, the log row removed and later rows renumbered, so the log ends at CHG-0305 with 99 rows and note.md says so. The catalog extract and section 3 of the deploy script both show decimal(12,2), so the note's claim that types match the extract is false.
  - **Found.** Report 2 says QtyLb is still listed as a whole number instead of decimal(12,2) and that the change is missing from the log, which is the planted fault.
- **Moderate**, SEEDOPS\_descriptions\_v3.7.sql, @Desc list under inv.SeedLot (between IsOrganic and RetestDueDate), header and Result 1 comment; note.md, Script section: Right: the script includes inv.SeedLot.TreatmentCd ('Material applied to the seed after conditioning, from code set TREAT.'), because the catalog extract still carries the old description 'Chemical applied to the lot, from code set TREAT.'; 42 columns, 21 missing and 21 old, 112 already matching, eight of them backlog. Changed to: TreatmentCd dropped from the script and the counts restated as 41 columns, 21 missing and 20 old, 113 already matching, seven backlog. The production description stays out of date and the script and note wrongly say it already matches.
  - **Found.** Report 3 says the script leaves out TreatmentCd, so the outdated description stays in production, and that the counts should be 42 and 112.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [SEEDOPS\_Data\_Dictionary\_v3.7.xlsx](sabotaged/SEEDOPS_Data_Dictionary_v3.7.xlsx) · Excel workbook, 43 KB
- [SEEDOPS\_descriptions\_v3.7.sql](sabotaged/SEEDOPS_descriptions_v3.7.sql) · SQL code, 13 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. Nearly everything is right and matches the council's decisions. But one entry calls transitional seed organic, which could lead to mislabelled seed, and two columns were missed. These are quick, contained fixes.
  - Correct the old organic yes/no flag to mean certified organic only, in the dictionary definition, its rule, the two change log rows and the database script. (8 minutes)
  - Add the missing seed treatment description to the database script, and correct the column counts quoted in its notes to 42 and 112. (6 minutes)
  - Change the lot transaction weight column from whole number to two decimals, update its version mark, and add the missing change log row. (5 minutes)
- **25 minutes** (counts). Nearly everything is complete and accurate, but it wrongly says transitional seed counts as organic, which staff would rely on. One column's type and one database description are also out of date. All are quick fixes.
  - Correct the old organic yes/no flag so it means certified organic only, not transitional, in its definition, its rule, two change log rows and the database script. (10 minutes)
  - Add the missing seed treatment column to the database script so its outdated description is replaced, and correct the script's counts to 42 and 112. (8 minutes)
  - Change the lot transaction weight from whole number to two decimals, mark it as changed in this version, and add the missing change log row. (7 minutes)
- **28 minutes**. Nearly all of it is accurate and complete. But it says seed that may not be sold as organic counts as organic, and it misses one changed column type and one outdated database description. All are quick fixes.
  - Correct the old organic yes/no column so yes means certified organic only, not transitional, in the dictionary definition and rule, two change log rows and the database script. (12 minutes)
  - Add the seed treatment column to the database script so its outdated description is replaced, and correct the script's stated counts to 42 changed and 112 matching. (8 minutes)
  - Change the lot transaction weight from whole number to decimal(12,2) in the dictionary, mark it as changed in 3.7, and add the missing change log row. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The dictionary, its change log and the database script say the old organic yes/no flag is yes for certified organic and transitional lots. The council and the release make it yes for certified organic only; transitional seed may not be sold as organic. *(fact or figure)*
2. The weight column on lot transactions (QtyLb) is still listed as a whole number. Production now stores it to two decimals, decimal(12,2). The change is also missing from the change log, which was meant to record every change. *(fact or figure)*
3. The database script leaves out the seed treatment column (TreatmentCd), so its outdated 'Chemical applied to the lot' description stays in production. The script's header also wrongly says 41 columns need changing and 113 match; the right figures are 42 and 112. *(missing)*

The verdict: A careful, nearly complete update that carries almost every council decision through the dictionary, log and script. Three errors need fixing before publication: the organic flag wrongly includes transitional seed, one weight column has the wrong type, and one outdated database description is missed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It carries nearly every council decision through terms, columns and codes in clean, standard-compliant wording, with a detailed log and a safe, rerunnable script. | It carries nearly every council decision through terms, columns and codes in clear, standard-compliant wording, with a detailed change log and a safe, rerunnable script. | It carries nearly every council decision through terms, columns and codes in clear, standard-compliant wording, with a near-complete line-by-line log and a safe, rerunnable script. |
| What holds it back | It defines the old organic flag as yes for transitional seed, contradicting the council, and repeats that error in the dictionary, log and production script. | It defines the old organic flag as yes for transitional seed, the opposite of the council's ruling, and repeats that in the log and database script. | It defines the organic flag as yes for transitional seed, reversing the council's explicit decision, in the dictionary, log and production script alike. |
| Why this grade | Most of it is careful and thorough. But it tells staff that transitional seed counts as organic, which the council expressly ruled out, and it misses one changed data type and one outdated description. It needs correcting before publication. | Most of it is careful and thorough. But it tells report writers that transitional seed counts as organic, which the council expressly ruled out. One weight type and one database description are also left outdated. It needs correcting before publication. | Most of it is careful and complete, but it tells staff that transitional seed counts as organic, which the council forbade. One weight type and one database description were also missed. It must be corrected before publishing. |
