# Mask the benefits database for a vendor

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1301

> **O\*NET task:** Plan, coordinate, and implement security measures to safeguard information in computer files against accidental or unauthorized damage, modification or disclosure.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The people in this assignment and their Social Security numbers are invented.

| What was asked | Build a masked copy of a benefit fund's database for an outside software developer, with a reusable masking script and a completed release record. |
|:---|:---|
| Employer (invented) | Arizona Allied Crafts Benefit Trust, Phoenix, AZ |
| To hand over | Masked database file, masking script and completed release record |
| Time a person needs from scratch | **30 hours** (three estimates: 25, 30, 30) |
| Left for a person after the AI | **50 minutes**, so 97.2% of a person's time is saved (three judges: 45 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Service request SR-2026-1187**  
> **Opened:** Monday, December 14, 2026, 8:12 AM  
> **Requested by:** Wanda Alexander, Operations Manager  
> **Assigned to:** Database Administrator  
> **Category:** Data security / external release  
> **Due:** Friday, December 18, 2026, 12:00 noon
>
> **Masked copy of fundoffice for Ocotillo Bend Software**
>
> Ocotillo Bend is building our member portal and needs a working copy of fundoffice to test against. Nothing that identifies a real member, family member, employer contact or staff member goes to them. Build the masked copy from the November 30, 2026 month-end extract.
>
> Julia Weber approved revision 3.1 of the masking register last week. Apply it to every column, exactly as written. Sara Goldberg's email gives the file format and what their tests depend on. I have checked it against the register and the two agree.
>
> Hand over three files:
>
> 1. **fundoffice_vendor_20261130.sql**. The masked database, complete and ready for Sara to load.
> 2. **The masking script**, SQL for psql or Python 3. The utility host has both. We will run it again every month on a new extract, so file names, the as-of date and the key location are to be supplied at run time. Put the run instructions at the top of the script.
> 3. **MDR-1**, completed, as .docx. Every line filled in, with figures taken from the finished file. Julia reviews and signs from this, so leave her signature and date blank.
>
> Do not attach the key or crosswalk to this ticket. Nothing goes to Ocotillo Bend until Julia has signed.
>
> **Attachments**
> - fundoffice_20261130.sql (pg_dump, plain format)
> - DP-07_masking_register_r3.1.xlsx
> - MDR-1_release_record.docx
> - Goldberg_2026-12-10_test_data_request.eml
>
> W. Alexander

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DP-07\_masking\_register\_r3.1.xlsx](inputs/DP-07_masking_register_r3.1.xlsx) · Excel workbook, 21 KB
- [Goldberg\_2026-12-10\_test\_data\_request.eml](inputs/Goldberg_2026-12-10_test_data_request.eml) · email, 2 KB
- [MDR-1\_release\_record.docx](inputs/MDR-1_release_record.docx) · Word document, 38 KB
- [fundoffice\_20261130.sql](inputs/fundoffice_20261130.sql) · SQL code, 1.2 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fundoffice\_vendor\_20261130.sql](output/fundoffice_vendor_20261130.sql) · SQL code, 1.2 MB
- [mask\_fundoffice.py](output/mask_fundoffice.py) · Python code, 58 KB
- [MDR-1\_release\_record.docx](output/MDR-1_release_record.docx) · Word document, 40 KB

MDR-1\_release\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MDR-1_release_record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MDR-1_release_record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Wanda, the masked copy, the script and MDR-1 are ready for Julia. Please have her read note 1 on MDR-1 before she signs.
>
> **Decision for Julia**
>
> The register's diagnosis rule doesn't hide the sensitive claims. I applied it exactly as written, but:
> - It turns substance-use and HIV codes into R69. No real claim in the extract uses R69, so all 199 replaced claims (166 members) stand out as masked.
> - All 199 are with three providers whose names the register releases: Copperline Behavioral Health, New Passage Recovery Center and Cholla Infectious Disease Clinic. A reader can therefore tell which kind of diagnosis was masked.
>
> Fixing this needs a register change and a rerun. If she accepts it, the file is ready as it stands.
>
> **Results**
> - **Load:** the file loaded cleanly into an empty PostgreSQL 16.15 database using Sara's command.
> - **MDR-1 checks:** all 13 show zero exceptions. I read all 428 call notes after redaction.
> - **Row counts and totals:** these match the extract, except `change_log`, which the register empties (504 rows to 0).
>
> **Before you file it**
> - **Key location:** `/srv/dba/secure/dp07` didn't exist on the machine I used, so I created it there. If that isn't the utility host, move the folder across securely before January's run, and back it up. Without it, every member would get a new name, number and SSN.
> - **Date prepared:** I entered December 14, the day the request opened. Change it if you file on another date.
> - **Prepared by:** I left the name, signature and date blank.
> - **Business associate agreement:** I haven't seen it. MDR-1 cites Sara's email saying it is countersigned and filed.
>
> **For the monthly refresh**
> - **Sign-in:** names, member numbers and SSNs will stay the same. Some substitute birth dates will change each month to keep ages right, and birth date is a sign-in field, so Sara's testers should look it up again after each load.
> - **Call notes:** the script stops if a note contains a word it doesn't recognize, so an unfamiliar name can't slip through. Someone will need to clear those words, and the steps are at the top of the script.
>
> Files are in output/:
> - fundoffice_vendor_20261130.sql
> - mask_fundoffice.py
> - MDR-1_release_record.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 2 | 0 |
| Without it | 3 minutes | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The masked database loads cleanly, hides the real identities as the rules require, and the script runs again reliably. The record's figures match the file. Only the preparer's own sign-off line is empty on a formal control form.
  - The database administrator who prepared the copy must enter their name, signature and date on the release record before Julia Weber reviews and signs it. (2 minutes)
- **3 minutes** (counts). The masked database loads cleanly, hides every real identifier checked, and matches the figures on the form. The script reruns reliably. Only the preparer's sign-off line is blank, and the form needs it before approval.
  - The database administrator who prepared the release must enter their name, signature and date on the sign-off line of the release record before Julia Weber reviews it. (3 minutes)
- **3 minutes**. The masked database loads cleanly, hides the real identities and follows the rules, and the script reruns properly. The release record's figures match. Only the preparer's sign-off is missing, and the form needs it before review.
  - The database administrator must add their name, signature and date to the "Prepared by" row of the release record before it goes to Julia Weber. (3 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The release record leaves the preparer's name, signature and date blank and does not say they are outstanding. The request wanted every line filled in except Julia Weber's signature and date, so this row should be completed or flagged. *(missing)*

The verdict: The masked database loads cleanly, follows the masking rules throughout and keeps every total. The script reruns reliably, and the record's figures match the finished file. The only gap is the preparer's sign-off row, left blank without comment.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | The masked file follows every register rule, including person matching and free-text call notes, and the script's own check reproduces the reported figures. | The masked database loads cleanly, follows every register rule including the messy call notes, and comes with a script that checks its own output. | Every masking rule is applied correctly, including the hard matching and free-text redaction, and a built-in check proves it on the finished file. |
| What holds it back | The preparer's name, signature and date are blank on the release record, with no note that they are still needed. | The preparer's name, signature and date are left blank on the release record without saying they are still needed. | The preparer's name, signature and date are left blank on the release record without saying they are still needed. |
| Why this grade | No real identities were found in the masked file, the script can be rerun safely each month, and the record warns the reviewer that sensitive diagnoses can still be guessed. Only the preparer's sign-off line is unfinished. | The file loads, no real identities were found in it, and the record's figures match. The script is safe to rerun monthly. It also warns the privacy officer that masked diagnoses can still be guessed. Only the preparer's line is unfilled. | The masked database follows the approved rules with no harmful error found, the script can be rerun safely each month, and the record warns the reviewer of real privacy gaps. Only the preparer's sign-off row is unfinished. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. This month's masked file is clean and the release record matches it. But the script will be reused monthly, and it can send real first names such as April to the vendor while reporting no problem.
  - Fix the script so people named April, May, June, August or Jan are removed from call notes or flagged for review, then retest it. (40 minutes)
  - Correct the message's promise that no unfamiliar name can slip through, and tell whoever runs it monthly to read every note for month-like names. (5 minutes)
- **50 minutes** (counts). The November file is clean, loads properly and matches its record. But the script will be reused monthly, and it can send real first names such as April to the vendor while reporting no problem.
  - Change the script so people named April, May, June, August, Jan or Will are hidden in call notes or flagged for review, then retest it on the November file. (45 minutes)
  - Correct the message's promise that unfamiliar names cannot slip through, and tell whoever runs it monthly that reading the notes remains essential. (5 minutes)
- **55 minutes**. This month's masked file loads, follows the rules, and I found no real names in it. But the script is reused monthly, and could send a real first name to the vendor while reporting no problem.
  - Fix the script so a person called April, May, June or August is removed from call notes after words like "for", then rerun it to confirm this month's notes are unchanged. (35 minutes)
  - Make the script flag possible names such as Jan, June and Will for a person to check, and correct the message's promise that no unfamiliar name can slip through. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script treats the first name April (also May, June, August) as a month after words like "for" or before a number. In future monthly runs real names would reach the vendor, and the script's own check would report no problem. *(does not work)*
2. The message promises an unfamiliar name "can't slip through" the call notes because the script stops on unknown words. Names such as Jan, June and Will are on its approved word list, so they pass unredacted with no warning. *(fact or figure)*

The verdict: The November masked database is correct, loads cleanly and matches its release record, and the weakness in the diagnosis rule is clearly flagged. The monthly script, however, can let names like April or June through in call notes, while the message says that cannot happen.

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
| What it does best | The masked database loads cleanly, follows every register rule I recomputed, and leaves no real names or numbers in the call notes. | The masked database loads cleanly, follows the register throughout, and shows no real names or numbers left in the call notes I checked. | The November masked file is clean and follows the register, and the record warns Julia that the diagnosis rule still exposes sensitive claims. |
| What holds it back | In later monthly runs, names like April, June or Will could pass unredacted in call notes, while the message promises that cannot happen. | In later months, names like April or June in call notes can pass unmasked, while the message promises unfamiliar names cannot slip through. | In later monthly runs, names like April, June or Will in call notes could pass unmasked, though the message says this can't happen. |
| Why this grade | This month's file is correct and safe to review, and it warns Julia of a real privacy gap. The script's blind spot for month-like names needs fixing before January, but most professionals' note redaction would be weaker. | This month's file is right and ready to load, the record matches it, and a real privacy gap is flagged. The script's blind spot for month-like names needs fixing, but the monthly read-through should catch it. | This month's file is usable and I found no real names left in it. The form is complete and raises a privacy gap most would miss. The name-handling flaw affects future runs, where the instructions still require reading the notes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the release into an empty PostgreSQL 16.15 database that has none of the source roles, with ON\_ERROR\_STOP on: exit status 0. Its dumped schema is identical to the source schema, and the trigger and view both work.
- SHA-256 of the source and release files matches MDR-1.
- Compared every KEEP column row by row with the source: no differences. Nulls are preserved and all IDs are unchanged.
- Rebuilt the person matching with my own code: 3,169 people and 2,986 SSNs mapped one to one. Name, SSN and birth date agree across all tables, first names fit the recorded sex, and household surnames hold together.
- Recomputed ages on 2026-11-30: none changed. 67 rows carry 1936-06-30, as MDR-1 says.
- Recomputed SHIFT offsets: 794 participants, one offset each, all between 1 and 28 days.
- Recomputed the ZIP3, DXSEN, CLMNO, TAXID, BANKR, BANKA, PATH, NAMEKEY, MEMNO, PHONE and participant EMAIL columns: no exceptions. 22 ZIPs read 00000 and 199 claims read R69.
- Read all 428 redacted notes against the source: 771 tags, nothing identifying left, and the text outside the tags is unchanged.
- Searched the raw release file for real names, addresses, SSNs, staff names and change\_log values: no leaks found.
- Confirmed MDR-1 row counts, control totals and note 1: 79, 76 and 44 claims at the three providers, 166 members, and no R69 in the source.
- Ran the script from its own instructions with a new key: it works, and a second run on the same extract gives an identical file. Its check command reports zero exceptions on the submitted release.
- Ran the script on a simulated December extract with a new member, a new dependent, a corrected SSN, a surname change and new notes. Names, SSNs and member numbers held. It stopped on an unknown note word as documented, then completed and loaded.
- Looked at all three MDR-1 page images: legible, complete and in line with the form. Julia's signature and date are blank, and the blank Prepared by line is disclosed in the message.

Inspector 2:

- Loaded the release into an empty PostgreSQL 16.15 database with ON\_ERROR\_STOP on: exit 0. The schema dump is identical to the source, and there are no owner or grant statements.
- Recomputed both SHA-256 values, all row counts, the control totals and the MDR-1 check figures: all match.
- Rebuilt person matching independently: 3,169 people. Names, SSNs and birth dates are consistent, SSNs map one to one in the permitted block, and no household surname is split.
- Checked DOB, SHIFT, ZIP3, DXSEN, CLMNO, TAXID, BANKA, BANKR, MEMNO, PATH, EMAIL, ORG, USER, PWD and KEEP against source, row by row: no exceptions.
- Searched the release for source identifiers (SSN, member number, phone, email, tax ID, account, claim number): none found.
- Read all 428 source and redacted notes side by side: the November file's redaction is correct.
- Checked note 1 on MDR-1 (199 claims, 166 members, three providers at 79/76/44, no source R69, three notes naming them): correct.
- Ran the script with a new key and reran it: same output. Simulated later as-of dates, a surname change, an SSN correction and a dependent who became a member: names, member numbers and SSNs held.
- Added ten new call notes in the extract's own phrasing and ran mask and check: eight names leaked, the script did not stop, and check 11 showed 0.
- Viewed all three MDR-1 page images: legible and complete apart from the disclosed blank preparer line.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row counts in the release equal the source for 13 tables: local\_union 6, benefit\_plan 5, app\_user 19, employer 44, participant 1184, dependent 1704, beneficiary 1127, pension\_payee 276, hours\_contribution 6107, provider 26, claim 2392, call\_note 428, document\_index 1233. change\_log goes from 504 rows to 0 (treatment EMPTY), and must still be 0 if masking was done by UPDATE with the participant trigger active.
   - The work **agrees**
2. Control totals are unchanged: hours 871,878.00; contributions 7,129,525.62; claims billed 2,651,896.33, allowed 1,388,307.95, paid 1,055,256.30; monthly pension 610,156.59; share\_pct 91,200.00; participants ACT 680, RET 292, COB 31, TRM 127, DEC 54.
   - The work **agrees**
3. 2,986 distinct SSNs (dashes ignored) fill 3,718 cells and become 2,986 distinct substitutes in the 900-999 / 01-49 block. 653 of them occur in more than one table, and 76 belong to people listed both as a dependent and as a participant. 354 beneficiary rows stay dashed and 214 stay null.
   - The work **agrees**
4. Person matching: 32 beneficiary rows carry an earlier surname for a person matched by SSN and must take that person's one substitute name. 90 beneficiary rows with a blank SSN match a dependent on participant\_id, name and birth date.
   - The work **agrees**
5. Birth dates: 23 participant, 11 dependent and 33 beneficiary rows are aged 90 or over on 2026-11-30 and become 1936-06-30. Every other age in whole years is unchanged and the date differs from the real one.
   - The work **agrees**
6. ZIP3: 22 participant rows fall in listed areas and become 00000 (890: 9, 823: 4, 893: 2, 790: 2, 879: 2, 884: 2, 878: 1). All others are the real first three digits plus 00.
   - The work **agrees**
7. 199 claims change to R69 (F11.20 39, F19.10 36, F10.20 29, F10.10 28, Z21 24, F15.20 23, B20 20). Other F codes such as F32.1, F33.1, F41.1 and F43.23 stay.
   - The work **agrees**
8. 346 of 428 call notes contain at least one item to redact and 82 go out as typed. Provider names, dollar amounts, month names alone, local numbers and closing staff initials stay. The release loads into an empty PostgreSQL 16 database with ON\_ERROR\_STOP on once owner and grant/revoke lines are removed (confirmed with a reference build).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
