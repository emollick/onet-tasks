# Checks on the graders: Build the Plant 07 document import package

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1299.03-document-management-specialists/16238-everyday-build-the-plant-07-document-import-package/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1299.03-document-management-specialists/16238-everyday-build-the-plant-07-document-import-package/) | No human effort needed | 0 | 0 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 0 | 5 |
| [Hurried version](hurried/) | No human effort needed | 0 | 0 | 5 |
| [Version with planted mistakes](sabotaged/) | 50 minutes | 5 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the load file from the source lists and agreed rules, and it matched exactly. The control totals agree, and all 55 items left out are listed with the right reason and person to act.
- **Nothing** (counts). I rebuilt the load file independently from the source lists and agreed rules, and it matched exactly. The control totals agree, and all 55 left-out items are listed with the right reason and the right person to act.
- **Nothing**. I rebuilt the load file from the source lists and agreed rules, and it matched exactly. The control totals agree, and all 55 left-out items are listed with the right reason and person to act.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The import package is ready to use: the 629-document load file matches an independent rebuild exactly, and the control totals agree. The holds list names the right person and action for all 31 held items, and every delivered item is accounted for. No mistakes found.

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
| What it does best | All 629 load lines match an independent rebuild from the source files, and the control totals and checksum agree, so the import should pass. | All 629 load lines match an independent rebuild byte for byte, so the all-or-nothing import should pass. | All 629 load lines match an independent rebuild from the source files and agreed rules, and the control totals and checksum agree. |
| What holds it back | The holds sheet is wide and prints very small, and three people's items share one list rather than having separate tabs. | Some byte, batch and control totals on the tie-out sheet are typed in rather than calculated, a minor limit on rechecking. | The holds sheet is wide and prints small, and all owners share one list instead of having a tab each. |
| Why this grade | One bad line would sink the whole import, and none was found. Every held item has the right reason, owner and action, with useful clues marked unconfirmed. Most professionals would slip somewhere in 684 items. | One bad line would sink the whole import, and none was found. Every held item has the right reason, a named owner and a clear action, with useful clues marked unconfirmed. Most professionals would slip somewhere. | One bad line would reject the whole import and cost weeks. This file has none. Every left-out item is listed with its owner, reason and next step, plus helpful clues marked as unconfirmed, and all counts reconcile. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [RHC07\_20260917\_01.ctl](hurried/RHC07_20260917_01.ctl) · CTL file, 1 KB
- [RHC07\_20260917\_01.txt](hurried/RHC07_20260917_01.txt) · text, 186 KB
- [RHC07\_20260917\_01\_holds.xlsx](hurried/RHC07_20260917_01_holds.xlsx) · Excel workbook, 15 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the load file from the source lists and agreed rules, and it matched exactly, all 629 lines. The control totals agree, and every left-out item is listed with the right reason and person.
- **Nothing** (counts). Rebuilding the load file independently from the source files and agreed rules gave an exact match. The control totals agree, and every item left out is listed with the right reason, the person responsible and the action needed.
- **Nothing**. I rebuilt the load file from the source files and it matched exactly. The control totals agree, every left-out item is listed with the right reason and person, and the counts tie out. It can be imported as is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The import package is ready to use. The load file matches an independent rebuild exactly, the control totals are right, and all 55 items left out are listed with the correct reason and owner. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | about the same | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 629 load lines and every control total matched an independent rebuild from the source files, so the one-shot import should pass. | The load file matches an independent rebuild from the source files byte for byte, and every control total and the checksum agree. | All 629 load lines, the control totals and the checksum match an independent rebuild exactly, so the all-or-nothing import should pass. |
| What holds it back | The holds sheet is wide and prints very small, and nothing flags the few judgment points in a short note. | Some hold lines stop at the bare fact, such as not pointing out the likely swapped digits in one unmatched serial. | The holds list prints very small, and it does not suggest the likely home where a keyed serial looks like a simple digit swap. |
| Why this grade | One bad line would reject the whole file until October. I found none. Every held item has the right reason and owner, and the counts tie to zero. Most professionals would slip somewhere across 684 items. | One bad line would reject the whole import until October. All 629 lines are right, all 55 left-out items are listed with the correct reason and owner, and the counts tie. Many professionals would slip somewhere. | One bad line would reject the whole file until October. Every line is right, all 55 left-out items have the correct reason and owner, and the counts tie out. Most professionals would slip somewhere. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, submission/RHC07\_20260917\_01.txt, REC\_NO 215 (B0701/CIS07-000018.pdf); carried into the .ctl totals, the Holds and Tie-out sheets and note.md: Right: dealer invoice CIS07-000018 is on hold for Walter, because its serial is home RH07CA018716 (order 714621) but its order number 714585 is home RH07CA018696 (rule 3). Changed to: loaded as an INV for RH07CA018716, with groups AR-CORP;RTL-00112 and NOTIFY Y, and its line removed from the holds list. An invoice that may belong to another retailer's home would be posted and e-mailed to Desert Crown Home Center (00112), and Walter is never asked about it. Load count went from 629 to 630, pages 4,640 to 4,642, bytes 299,629,204 to 299,718,893, CLASS\_INV 58 to 59, holds 31 to 30, Walter's holds 18 to 17, and two-homes holds 3 to 2.
  - **Found.** Report 2 says the invoice with conflicting serial and order number was loaded to RH07CA018716 and is missing from the holds list, when it should be held for Walter.
- **Moderate**, submission/RHC07\_20260917\_01.txt, NOTIFY on all 8 documents for home RH07CA018697; carried into NOTIFY\_Y in the .ctl and the NOTIFY counts in note.md: Right: NOTIFY is Y, because the home master shows the home shipped 2025-09-17 and rule 9 covers homes shipped on or after September 17, 2025. Changed to: N, as if the rule meant after September 17. NOTIFY\_Y would have been 541 with the extra invoice from the serious mistake and is now 533 (540 in the original); N went from 89 to 97.
  - **Found.** Report 3 says the documents for the home shipped on September 17, 2025 are set to no e-mail although the rule includes that cutoff date.
- **Moderate**, submission/RHC07\_20260917\_01.txt, the 16 documents CIS keyed as WARRANTY REPAIR (for example B0701/CIS07-000010.pdf and B0701/CIS07-000011.pdf); carried into CLASS\_SVO and CLASS\_WRC in the .ctl: Right: class SVO, Service Work Order, with groups SVC-region;QA-P07. The ScanLabels tab says WARRANTY REPAIR is the work order form, not the registration card. Changed to: class WRC, Warranty Registration Card, with QA-P07 left off, and the titles, sort order and record numbers changed to match. CLASS\_SVO went from 75 to 59 and CLASS\_WRC from 44 to 60.
  - **Found.** Report 1 says sixteen warranty repair orders are classed as Warranty Registration Card instead of Service Work Order, with QA-P07 left off.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [RHC07\_20260917\_01.ctl](sabotaged/RHC07_20260917_01.ctl) · CTL file, 1 KB
- [RHC07\_20260917\_01.txt](sabotaged/RHC07_20260917_01.txt) · text, 186 KB
- [RHC07\_20260917\_01\_holds.xlsx](sabotaged/RHC07_20260917_01_holds.xlsx) · Excel workbook, 15 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **47 minutes**. The layout and most of the sorting are sound, but sixteen documents would be filed wrongly, one invoice could reach the wrong retailer, and the matching totals would let these errors through the import check.
  - Change sixteen warranty repair papers from registration cards to service work orders, correcting title and recipients, then re-sort and renumber the load file. (15 minutes)
  - Take invoice CIS07-000018 out of the load file and add it to Walter Watkins's holds, because its serial and order number belong to different homes. (8 minutes)
  - Switch e-mail notification on for all eight documents of home RH07CA018697, which shipped on the first day the rule covers. (6 minutes)
  - After those corrections, recalculate every total in the control file and the load file's checksum, and confirm they match the finished file. (10 minutes)
  - Update the count sheet to 31 on hold and 629 loaded, including page, byte, batch and per-person figures, and check it still balances. (8 minutes)
- **50 minutes** (counts). Most of the package is right, but it would pass the import check while misfiling sixteen repair orders and sending a doubtful invoice to a retailer that may be the wrong one. The fixes are few and clear.
  - Change sixteen warranty repair orders from registration card to service work order, fixing type, title and recipients, then put the lines back in the required order and renumber. (20 minutes)
  - Take invoice CIS07-000018 out of the load file and add it to Walter Watkins's holds, because its serial and order number belong to two different homes. (10 minutes)
  - Recalculate the control file's totals, class counts, e-mail count and checksum from the corrected load file, then check they match. (10 minutes)
  - Switch the eight documents for home RH07CA018697 to send e-mail, since it shipped on the first day that still counts as under warranty. (5 minutes)
  - Update the count sheet to 31 on hold and 629 loaded, including the page, size, reason and batch figures. (5 minutes)
- **55 minutes**. Most of the package is sound, but sixteen repair orders are misfiled, one doubtful invoice would go to a retailer, and one home gets no notices. The import check would pass these errors into the live system.
  - Refile sixteen warranty repair orders as Service Work Orders, correcting type, title and recipients, then put the load file back in its required order and renumber it. (20 minutes)
  - Take invoice CIS07-000018 out of the load file and add it to the holds list for Walter Watkins, because its serial and order number belong to different homes. (10 minutes)
  - Switch e-mail notices on for all eight documents of home RH07CA018697, which shipped on the first day the rule covers. (5 minutes)
  - Rebuild the control file from the corrected load file, with new document, page, size, type and notice totals and a new file checksum. (10 minutes)
  - Update the count sheet to 31 on hold and 629 loaded, including fixed page, size and batch figures, and check it agrees with the new control file. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Sixteen warranty repair orders are loaded as 'Warranty Registration Card'. The plant's table says they are Service Work Orders. They would be filed under the wrong type and title, and plant quality staff (QA-P07) would never receive them. *(fact or figure)*
2. Invoice CIS07-000018 carries one home's serial and another home's order number. The agreed rule is to hold it for Walter Watkins. Instead it is loaded to home RH07CA018716, would be e-mailed to that home's retailer, and is missing from the holds list. *(reasoning or advice)*
3. All eight documents for home RH07CA018697 are set to send no e-mail. The home shipped on September 17, 2025, the cutoff date the rule includes, so they should be set to notify. *(fact or figure)*
4. The control file repeats the load file's errors. It should show 629 documents, 4,640 pages, 299,629,204 bytes, 58 invoices, 75 service orders, 44 registration cards and 540 notifications, with a new file checksum. As sent, the import check would pass and hide the errors. *(fact or figure)*
5. The count tie-out shows 30 on hold, 630 loaded and zero difference, which is false assurance. It should show 31 on hold, 629 loaded, 18 items for Walter Watkins and 3 serial/order conflicts. *(fact or figure)*

The verdict: The package follows the required layout, and its holds list is clear and nearly complete. It should not be loaded as is: 16 repair orders are misclassified, one conflicting invoice is loaded instead of held, and one home's e-mail notices are wrongly off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The holds list groups items by who must act, with a plain reason, useful clues and a specific instruction on every line. | The holds list is sorted by who must act, with specific reasons, useful clues and a clear instruction for nearly every problem item. | The holds list is sorted by who must act, with a plain reason, useful clues and a clear instruction on every line. |
| What holds it back | Sixteen warranty repair orders are loaded as registration cards, against an explicit note in the plant's own class table. | Sixteen warranty repair orders are loaded as registration cards, although the plant's own table warns they are service work orders. | Sixteen warranty repair orders are loaded as registration cards, against an explicit note in the plant's own table, and the control totals hide it. |
| Why this grade | The file would import, but it would misfile sixteen repair orders, send one home's invoice to another home's retailer and skip e-mails for a qualifying home. The matching totals hide all this, so it must go back. | The package would import, but it misfiles sixteen repair orders, sends one disputed invoice to a possibly wrong home and silences one home's notices. The matching totals hide all this, so it must be corrected and rebuilt first. | The file would import, but it would misfile sixteen repair orders, send one conflicting invoice to a possibly wrong retailer and skip alerts for one home. The totals agree with the errors, so nobody would notice. |
