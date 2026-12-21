# Checks on the graders: Link HR, training and shop systems

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1211.00-computer-systems-analysts/3468-everyday-link-hr-training-and-shop-systems/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1211.00-computer-systems-analysts/3468-everyday-link-hr-training-and-shop-systems/) | 5 minutes | 1 | 1 | 5 |
| The same work, graded again by fresh graders | 15 minutes | 1 | 0 | 5 |
| [Hurried version](hurried/) | 60 minutes | 2 | 1 | 5 |
| [Version with planted mistakes](sabotaged/) | 65 minutes | 8 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The first load file and workbook are sound and can go now. The nightly script needs one small fix first, because one person with lapsed training finishing a new course would block everyone's updates.
  - Change the nightly script's final check so an authorization that expired before it took effect is sent as lapsed instead of stopping the whole file, then rerun to test it. (15 minutes)
- **15 minutes** (counts). The first load file and workbook are sound and can go as they are. The nightly script needs one small correction, because an ordinary training event would otherwise stop everyone's updates.
  - Remove the nightly script's check that blocks the whole file when someone with lapsed training finishes a new course, then rerun it to confirm it writes correctly. (15 minutes)
- **15 minutes**. The first load file follows the spec, the script reproduces it exactly, and the workbook is thorough. But one wrong check in the script could someday block everyone's nightly update, so fix it before scheduling.
  - Change the nightly script's final check so a newly completed authorization that has already lapsed is sent as lapsed instead of stopping the whole file, then test it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The nightly script refuses to write any file if someone with lapsed training finishes a new course, because that authorization expires before it starts. The rules allow this as a lapsed record. One such person would block everyone's updates until fixed. *(does not work)*

The verdict: The first load file is correct and follows the specification, and the workbook explains the matches and follow-ups clearly. The nightly script has one real fault: a valid but unusual lapsed training record makes it stop and send nothing for anyone.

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
| What it does best | The first load file follows the spec and reproduces exactly from the script, with rehires, changed names, lapsed training and leftover logins handled correctly. | The load file looks clean and ready to import, with rehires, changed names, lost badges and lapsed training all handled as the notes and matrix require. | The first load file is clean, and the script rebuilds it exactly, handling rehires, name changes, lost badges and lapsed training correctly. |
| What holds it back | The nightly script blocks the whole file when someone with lapsed training finishes a new course, a normal case the rules allow. | The nightly script wrongly stops the whole file when someone with lapsed training finishes a new qualifying course, so everyone's updates wait for a code fix. | The nightly script wrongly refuses the whole file if someone with lapsed training completes a new course, blocking everyone's update until it is fixed. |
| Why this grade | Friday's file should load cleanly, and the workbook tells Quality who needs attention before go-live. The script has one real flaw that could halt a nightly run, but it stops with a clear message and is easily fixed. | Friday's file should load as is, the script reproduces it exactly, and the workbook gives Donna a ranked action list. One over-strict check could halt a future night, but it does so with a message, not bad data. | Friday's file should load cleanly, and the workbook gives Donna a prioritised action list beyond what most would supply. The script's flaw is real but does not affect this file, and it stops rather than sending bad data. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [build\_pai\_file.py](hurried/build_pai_file.py) · Python code, 18 KB
- [PAI\_MIA1\_20260213.txt](hurried/PAI_MIA1_20260213.txt) · text, 24 KB
- [PAI\_MIA1\_Mapping\_20260213.xlsx](hurried/PAI_MIA1_Mapping_20260213.xlsx) · Excel workbook, 32 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The first load file and mapping workbook are sound and can go to Friday's test. The nightly script, however, can report success on incomplete exports, wiping people's authorizations, though the request said it must stop when something is wrong.
  - Make the nightly script stop when the training export is cut short, and name any training logins that match nobody in HR, apart from known agency staff. (35 minutes)
  - Make the nightly script stop when the Benchline user list is cut short, so people who already have logins are not sent as new users. (20 minutes)
- **60 minutes** (counts). The first load file and workbook are sound and can go Friday. But the nightly script reports success on half a training export, dropping people's authorizations, and the request said it must stop when something is wrong.
  - Make the nightly script stop with a clear message when the training or Benchline user export arrives cut short, for example by comparing sizes with the last good run, and test it. (45 minutes)
  - Make the script name every training login that matches nobody in HR, and stop when there are more than the known agency technicians. (15 minutes)
- **60 minutes**. The load file and mapping workbook are sound and can go to Friday's test. The nightly script can report success on incomplete data, which could leave qualified people unable to stamp work, so it needs safeguards before scheduling.
  - Make the nightly script stop when the training or Benchline user export is cut short, for example by checking its size against the last good run, and test it. (35 minutes)
  - Make the script stop on or name training logins that match nobody in HR, setting aside the six known agency technicians, instead of dropping them silently. (15 minutes)
  - When a badge matches but the name is spelled differently, use the HR name and print a note, as agreed at kickoff, instead of stopping the whole run. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The nightly script silently drops training records whose login matches nobody in HR, and accepts a cut-short training export. It then reports success on a file missing people's authorizations, even all of them. It should stop or name the unmatched logins. *(does not work)*
2. The script does not notice a cut-short Benchline user export. With only the first 99 users present, it reported success and marked 70 people as new instead of 9, including people who already have logins. It should stop. *(does not work)*

Slips that would do no harm:

1. If a badge matches but the name is spelled differently, the script stops the whole run and says to correct the badge. The kickoff notes say to match on the badge and use the HR name. The February 13 data does not trigger this. *(reasoning or advice)*

The verdict: The first load file is correct and follows the spec, and the mapping workbook is complete and useful. The nightly script needs a fix before it is scheduled: incomplete or unmatched data can produce a bad file that it reports as a success.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The load file follows the spec and the tricky matching, rehire and expiry rules, and the script reproduces it byte for byte. | The load file follows the spec, handles rehires, name changes and lost badges correctly, and is reproduced exactly by the script. | The February 13 load file follows the spec, handles rehires, changed names, lost badges and old course codes correctly, and the script reproduces it exactly. |
| What holds it back | The nightly script reports success on cut-short training or user exports, so people's authorizations could silently vanish from a later file. | The nightly script reports success when the training or Benchline export is cut short, so people's authorizations could vanish without warning. | The nightly script reports success when training or user exports arrive cut short, and never names training logins it could not match. |
| Why this grade | Friday's file should load cleanly, and the workbook gives Donna a specific, prioritized list. The script stops on many errors but misses incomplete exports, a gap many professionals would also leave and one that can be fixed before go-live. | Friday's file should load cleanly, and the workbook gives Donna a prioritized action list. The script stops on many errors but misses cut-short exports, a gap many professionals would also leave and one fixable before go-live. | Friday's test file is right and the workbook gives Donna a useful, prioritised list. The script stops on many errors but misses cut-short exports, which needs fixing before nightly use on March 2. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, PAI\_MIA1\_20260213.txt (A records CBETANCOUR RTS and MKING RTS, trailer A\_COUNT); build\_pai.py (authorizations(), read\_matrix(), build()); workbook Summary (A records, Authorizations check), Field map A/AUTH\_CODE, For Donna tab; note.md (file totals and For Donna list): Matrix Rule 9 and the 'FAA certificate = Yes' column say RTS is not issued without an FAA certificate in HR, and the name goes to Quality. Marcus King (100292) and Carlos Betancourt (100423) have the training but no certificate in HR, so they were correctly held back and flagged: 174 A records, 158 current. The certificate rule is now ignored: both are sent with a current RTS (King 20190905 to 20261130, Betancourt 20190531 to 20260831), totals are 176 and 160 current, and the flag to Donna is gone from the script, workbook and note (later For Donna groups renumbered). Two uncertificated people could approve parts for return to service.
  - **Found.** Report 1 says the load file authorizes King and Betancourt for return to service without an FAA certificate in HR, giving 176 records instead of 174.
- **Moderate**, PAI\_MIA1\_20260213.txt (P records FFRANCOIS 101726 and INGUYEN 101733, HIRE\_DATE); build\_pai.py (load\_people(), 'hired'); workbook Field map P/HIRE\_DATE and Summary 'Rehires': PAI spec section 3 field 11 says a rehire takes the latest hire date. It was 20250310 for Félix François and 20250519 for Iván Nguyen. Changed to the original hire dates from their old terminated HR records, 20050929 and 20160513 (max changed to min in the script), with the field map and Summary describing original hire dates.
  - **Found.** Report 4 says François and Nguyen are sent with their original hire dates instead of the latest hire dates the specification requires.
- **Moderate**, Workbook For Donna tab, 'Lapses before March 2' group; note.md 'Lapsing February 28': José Rodríguez (101489, JRODRIGUE2) was flagged because his WHB authorization expires 02/28/2026 (RSM-110), before the March 2 go-live, making four people in that group. His row and name were removed and the note now says three more will lapse. The load file still correctly shows his WHB expiry as 20260228, so he would be refused stamps on March 2 without warning.
  - **Found.** Report 6 says José Rodríguez, whose authorization ends February 28, is missing from the pre-go-live expiry list, which should name four people, not three.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [build\_pai.py](sabotaged/build_pai.py) · Python code, 36 KB
- [PAI\_MIA1\_20260213.txt](sabotaged/PAI_MIA1_20260213.txt) · text, 24 KB
- [PAI\_MIA1\_Mapping\_Workbook.xlsx](sabotaged/PAI_MIA1_Mapping_Workbook.xlsx) · Excel workbook, 41 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **53 minutes**. Matching, layout and most records are sound, but the file lets two uncertified people approve parts for return to service, and the script would repeat that nightly. Two hire dates are also wrong. The fixes are small and contained.
  - Make the nightly script withhold return-to-service approval from anyone without an FAA certificate in HR and report the name, then test it. (20 minutes)
  - Change the script to send the latest hire date for rehired staff, not the earliest. (5 minutes)
  - Rerun the script and confirm the new load file drops King's and Betancourt's return-to-service approvals, shows 174 authorizations, and corrects the two rehire dates. (8 minutes)
  - Add King and Betancourt to Donna's list as trained for return to service but holding no FAA certificate. (6 minutes)
  - Add José Rodríguez to Donna's list of people whose authorization runs out before March 2; his wheel and brake approval ends February 28. (4 minutes)
  - Correct the workbook's summary and field map: authorization counts, rehire dates, the certificate rule and the claims that everything was checked without faults. (10 minutes)
- **65 minutes** (counts). The file would load, but it lets two inspectors without FAA certificates approve parts for return to service, and the script would repeat that nightly. The matching and structure are sound, so the corrections are small.
  - Make the nightly script withhold return-to-service approval from anyone without an FAA certificate in HR records, and print their names in its messages. (25 minutes)
  - Change the script to send the latest hire date for rehired employees, as the specification asks, instead of the earliest. (5 minutes)
  - Run the corrected script again and confirm the new load file drops King's and Betancourt's approvals, totals 174 authorizations, and shows both rehire dates correctly. (10 minutes)
  - Add Marcus King and Carlos Betancourt to Donna's list as trained for return to service but holding no FAA certificate. (8 minutes)
  - Add José Rodríguez (employee 101489) to Donna's list of people whose authorization runs out before March 2; his wheel and brake approval ends February 28. (5 minutes)
  - Correct the workbook's summary and field map: authorization counts, rehire date rule, certificate rule, and the statements that everything was checked with no faults. (12 minutes)
- **78 minutes**. The matching and file layout are sound, but the file lets two uncertified inspectors approve parts for return to service, and the script would repeat that nightly. Rehire dates are also wrong. The fixes are small and contained.
  - Make the nightly script withhold return-to-service approval from anyone without an FAA certificate and report their names, then rebuild the load file without King's and Betancourt's approvals and check it. (35 minutes)
  - Change the script to send a rehired employee's latest hire date, and confirm the rebuilt file shows March 10, 2025 for François and May 19, 2025 for Nguyen. (10 minutes)
  - Add King and Betancourt to Donna's list as having the return-to-service training but no FAA certificate, so Quality can act before March 2. (10 minutes)
  - Add José Rodríguez of the wheel and brake shop to Donna's list of people whose authorization runs out on February 28, after checking nobody else is missing. (8 minutes)
  - Correct the workbook's summary and field map: authorization counts, the hire date rule, the certificate requirement, and the claims that everything was checked without faults. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The load file authorizes Marcus King and Carlos Betancourt to approve parts for return to service, though HR holds no FAA certificate for either. Quality's rules forbid this. Both records should be removed, leaving 174 authorizations, not 176. *(fact or figure)*
2. The nightly script finds the matrix's FAA certificate column but skips it and never checks for a certificate. Every run will authorize uncertified people for return to service without warning; it should withhold the record and report the name. *(does not work)*
3. The list for Donna never says that King and Betancourt have the return-to-service training but no FAA certificate. The rules require those names to go to Quality, and King is not on the list at all. *(missing)*
4. Two rehired employees, Félix François and Iván Nguyen, are sent with their original hire dates (2005 and 2016). The specification asks for the latest hire date: March 10, 2025 and May 19, 2025. *(fact or figure)*
5. The script deliberately picks the earliest hire date for anyone rehired, and the workbook documents that as the rule. The specification says the latest, so every future rehire will also load with the wrong date. *(does not work)*
6. The list of people whose authorization runs out before the March 2 go-live omits José Rodríguez. His wheel and brake authorization ends February 28, so he would be refused stamps without warning. Four people should be listed, not three. *(missing)*
7. The workbook summary says the file was checked against every specification rule with no faults and that all 176 authorizations were confirmed. Two hire dates and two authorizations are wrong, so readers are given false assurance. *(fact or figure)*
8. The field map's rule for creating authorizations mentions only completed courses. It leaves out that return-to-service approval also needs an FAA certificate from HR, so reviewers could not see that the check is missing. *(missing)*

The verdict: People matching, new user IDs, codes and file layout are sound. But the file authorizes two uncertified inspectors to return parts to service and misdates two rehires, the script repeats both errors nightly, and the workbook claims no faults. It should not be loaded as is.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script is robust: it reproduces the submitted file exactly, checks its inputs and format, and stops with clear messages instead of writing a bad file. | All three pieces arrive, the script reruns to the identical file with strong error checks, and the crosswalk of 177 people is clear and traceable. | The script runs, reproduces the file exactly, and stops with clear messages; people matching, ID building and the leftover logins are carefully handled. |
| What holds it back | It ignores the rule requiring an FAA certificate, so two uncertified inspectors are authorized to approve parts for return to service, now and every night. | It ignores the written rule requiring an FAA certificate, so two uncertified inspectors are authorized to return parts to service, every night. | It authorizes two inspectors without FAA certificates to approve parts for return to service, and the nightly script would keep doing so silently. |
| Why this grade | The file would load and the matching is careful. But it lets two people without FAA certificates release aircraft parts, sends wrong rehire dates, and tells readers everything was checked. The file and script must be fixed first. | The file would load, but it gives two people aircraft-part release authority they may not hold, sends two wrong hire dates, and claims everything was checked. The nightly script would repeat these errors, so it must go back. | Well built and would load cleanly, but it breaks a written safety rule by letting two uncertified people release aircraft parts, gets rehire dates backwards, and tells readers everything was checked with no faults. |
