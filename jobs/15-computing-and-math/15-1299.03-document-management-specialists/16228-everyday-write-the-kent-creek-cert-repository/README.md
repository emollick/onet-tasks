# Write the Kent Creek cert repository specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16228

> **O\*NET task:** Document technical functions and specifications for new or proposed content management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the functional and technical specification for a fastener distributor's new cloud repository of lot certificates, ready for the client to sign and a colleague to build from. |
|:---|:---|
| Employer (invented) | Sinnissippi Records & Imaging, Rockford, IL |
| To hand over | Functional and technical specification (Word document) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **85 minutes**, so 95.6% of a person's time is saved (three judges: 75 minutes, 85 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ebony Hamilton <ehamilton@sinnissippirecords.com>  
> **To:** Marcus Schmidt <mschmidt@sinnissippirecords.com>  
> **Date:** Wednesday, December 9, 2026, 8:20 AM  
> **Subject:** Kent Creek Fastener: functional and technical spec
>
> Marcus,
>
> Kent Creek Fastener Supply said yes to the cert repository on Fileholt Cloud 7.4. I need the functional and technical specification for it. Albert Barnes and Jorge Reid at Kent Creek will sign it, and Oscar Daniels will build from it starting January 4.
>
> Attached:
>
> - Daniel Webb's notes from his two site visits
> - Emails from Jorge and from Duane Fuller, their IT contractor, answering the questions Daniel left open
> - Duane's workbook with the BinLine export layouts
> - The index of everything already scanned on their share, as of November 30
> - A scan of the paper for one lot
> - The Fileholt configuration reference
> - Our spec template
>
> Use the template. Spec number is S-26-17, Rev A. The job number is in Daniel's notes.
>
> Jorge has to be able to read it and recognize his own shop. Oscar has to be able to set up every field, rule, role and import from it without coming back to you. Include the mapping and file counts for the old scans, and work out the edition and the storage they need for five years. If they asked for something Fileholt won't do, say so and put down what they get instead. If you have to settle a small point yourself, list it with the assumptions so Jorge can confirm it.
>
> Leave out pricing, I'm doing the quote separately. No test plan or user instructions either, those come after the build.
>
> Send me one Word file by end of day Wednesday the 16th. Daniel and I are going through it with Kent Creek on Thursday the 17th.
>
> Thanks,  
> Ebony

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-03 Duane Fuller - RE Kent Creek questions 9-11.eml](inputs/2026-12-03%20Duane%20Fuller%20-%20RE%20Kent%20Creek%20questions%209-11.eml) · email, 3 KB
- [2026-12-07 Jorge Reid - RE Kent Creek questions 1-8.eml](inputs/2026-12-07%20Jorge%20Reid%20-%20RE%20Kent%20Creek%20questions%201-8.eml) · email, 7 KB
- [BinLine\_export\_layouts.xlsx](inputs/BinLine_export_layouts.xlsx) · Excel workbook, 13 KB
- [Fileholt 7.4 configuration reference.pdf](inputs/Fileholt%207.4%20configuration%20reference.pdf) · PDF, 15 KB
- [KCFS\_cert\_index\_2026-11-30.csv](inputs/KCFS_cert_index_2026-11-30.csv) · CSV table, 1.4 MB
- [Kent Creek discovery notes.docx](inputs/Kent%20Creek%20discovery%20notes.docx) · Word document, 39 KB
- [SRI functional-technical spec template.docx](inputs/SRI%20functional-technical%20spec%20template.docx) · Word document, 39 KB
- [Sample lot paper K26-00612.pdf](inputs/Sample%20lot%20paper%20K26-00612.pdf) · PDF, 843 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [S-26-17 Rev A Kent Creek cert repository spec.docx](output/S-26-17%20Rev%20A%20Kent%20Creek%20cert%20repository%20spec.docx) · Word document, 180 KB

S-26-17 Rev A Kent Creek cert repository spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="S-26-17 Rev A Kent Creek cert repository spec.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="S-26-17 Rev A Kent Creek cert repository spec.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ebony,
>
> The Kent Creek spec, S-26-17 Rev A, is ready. It runs 24 pages on our template.
>
> **For your quote**
> - **Edition:** Professional. They have 12 named users including Duane, and Team stops at 10. Team also lacks packets, retention and single sign-on.
> - **Storage:** 34.5 GB after five years, so 50 GB: the 25 GB included plus one added block. The block isn't needed until about mid-2030.
> - **Type cards:** I assumed we make two sets of the laminated cards.
>
> **Old scans, as of November 30**
>
> | | Files |
> |---|---|
> | On the index | 19,259 |
> | Safety data sheets, left behind | 27 |
> | To load | 19,232 |
> | – into lot folders | 19,194 |
> | – lot number unreadable, held for Jorge's tech | 38 |
>
> Expect about 770 more by January 29. I worked from the index and have not seen the share itself.
>
> **What they asked for and won't get** (14.1 lists all six, with what they get instead)
> - Packets can't send themselves. A user sends each one.
> - Fileholt can't read heat numbers off mill certs. They are keyed, with a warning if they don't match BinLine.
> - Sales can't find an order by customer PO on the day it ships, because BinLine sends shipments at 9:30 pm. That day they work by lot.
>
> **To raise on Thursday**
> 1. Jorge said to load everything on the share as Released. That would also release lots that arrive in late January and haven't been inspected. We need a list of those from him by January 29.
> 2. 62 old lots have no C of C on the share. They will load as Released, and their packets would go out without one.
> 3. I settled 20 small points myself (14.3). The main one is that an open NCR puts a lot on Hold even after release. Jorge asked only that it block release.
>
> **Before Oscar starts**
> - Duane needs to give us the local path of the export folder by January 4.
> - Oscar should try four things first that the Fileholt reference doesn't spell out. Each has a fallback (14.4, O9).
>
> **For you to fill in:** "Prepared by" and the "By" box in the revision table are blank. I dated Rev A December 11, so change that if you issue it on another day. I removed the spare third signature line, since only Albert and Jorge are signing.
>
> The file is `output/S-26-17 Rev A Kent Creek cert repository spec.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 85 minutes | 4 | 2 |
| Without it | 72 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **67 minutes**. The document is thorough and nearly ready to build from. But three of its rules do not do what the text promises, so customers could get incomplete or bad certificates and the buyer could miss a rejection.
  - Give Jorge a working way to put a lot on hold after removing its only copy of a needed certificate, including released lots, and make the system count that paper as missing. (30 minutes)
  - Change the filing setting for certificates so a better copy replaces the bad one, as the text promises, instead of both going to customers. (15 minutes)
  - Change the hold rules so the buyer is told about a rejected inspection even when the lot is already on hold for another reason. (20 minutes)
  - Fill in the two empty name boxes on page 1 showing who prepared the document. (2 minutes)
- **72 minutes** (counts). The specification is thorough, and its settings, counts and sizing can be built from. But a few workflow rules contradict what it promises, and could let incomplete or bad certificates reach customers, so they need fixing before signature.
  - Rewrite what happens when Jorge removes the only copy of a needed certificate, because released lots have no Hold button and the system still counts the paper as complete. (30 minutes)
  - Make the filing setting for better copies match the promise that they replace the old one, so customers are not sent both the bad and good certificate. (20 minutes)
  - Change the rules so the buyer is told of a failed inspection even when the lot is already on hold for another reason. (20 minutes)
  - Fill in the empty "Prepared by" and "By" boxes on the first page before the client sees it. (2 minutes)
- **77 minutes**. The specification is thorough and nearly ready, with counts, storage and settings worked out. But a few workflow rules don't do what the text promises, and the client could sign, and the builder build, something that sends customers incomplete or bad certificates.
  - Give Jorge a working way to pull back a released lot after removing its only copy of a certificate, and make the system then count that paper as missing. (35 minutes)
  - Change the rules so the buyer is always told when an inspection fails, even if the lot is already on hold for another reason. (15 minutes)
  - Correct the filing setting or steps so a better copy of a certificate replaces the bad one, instead of both going to customers. (15 minutes)
  - Make the three-day missing-paper notice count from receipt despite holds, or tell Jorge plainly that a hold restarts the clock. (10 minutes)
  - Fill in the author's name in the two empty boxes on the first page. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The spec tells Jorge to press Hold after removing the only copy of a needed cert. Released lots have no Hold button, so sales could send an incomplete packet. On lots in review, the system still counts the paper as complete, so Release can come back on. *(does not work)*
2. The spec promises the buyer a task and email whenever an inspection says Reject. If the lot is already on Hold for an open nonconformance report or a BinLine hold, the rules send nothing and the old hold reason stays. *(does not work)*
3. The spec says a better copy of a cert replaces the old one as a new version. The setting given for certs files it as a second document instead, so both the bad and good copies would go into customer packets. *(does not work)*
4. The buyer should hear about missing paper 3 working days after receipt. The rules stop that clock while a lot is on Hold and restart it from zero afterwards, so the notice comes late or never. The spec does not tell Jorge this. *(does not work)*

Slips that would do no harm:

1. The "Prepared by" box and the "By" box in the revision table on page 1 are empty. The template asks for both, and the client will be signing this document. *(missing)*
2. The edition table says the plating cert and nonconformance report have the most fields, at 7. The inspection report also has 7 and is left out. The maximum and the conclusion are still right. *(fact or figure)*

The verdict: A thorough, readable spec whose file counts, storage, edition, retention and import details are right. Four workflow and filing settings do not deliver what the text promises on rejects, missing paper, removed certs and replacement certs, and need fixing before anyone signs or builds.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives the builder nearly every field, rule, right and import setting, with reconciled counts for the old scans and storage working shown. | File counts, code mapping, lot clean-up and storage working tie out to the source index, and every field, rule, role and import is set out for building. | Gives the builder nearly every field, rule, role, import and file count, with sound storage math and honest lists of limits and assumptions. |
| What holds it back | Some hold and replacement-cert rules do not do what the text promises, so a bad or incomplete packet could reach a customer. | Several hold and replacement rules fail in edge cases, so a bad or missing cert could reach a customer or the buyer might not be told. | Several hold and replacement-cert rules do not do what the text promises, so a bad or incomplete packet could reach a customer. |
| Why this grade | It covers everything asked, in language the shop will recognize, and is honest about what the software cannot do. The rule faults are real but sit in less common cases and can be fixed before signing. | The spec is complete, readable and buildable, its counts check out, and it is honest about what the software cannot do. The faults are a few workflow edge cases, fixable in the review meeting or early build. | File counts and sizes match the index, and it covers everything asked in language the shop would recognize. A few workflow rules need fixing before signing, but most professionals would leave more gaps in a spec this detailed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The specification is thorough, and its file counts, storage and imports are sound. But the builder would follow it exactly, and a few hold and replacement rules would leave lots stuck or let incomplete certificates reach customers.
  - Give the quality manager a working way to put an already released lot on hold, and correct the removal instruction, button table, rules and status diagram to match. (25 minutes)
  - Rework the hold rules so a failed inspection on a lot already on hold still alerts the buyer, and lots leave hold properly once every cause is cleared. (30 minutes)
  - Add a safe step for removing a nonconformance report filed to the wrong lot, such as entering a closed date first, so the lot does not get stuck. (10 minutes)
  - State how quality staff file a better copy as a replacement, since the settings table would add it beside the bad one and send both to customers. (10 minutes)
- **85 minutes** (counts). The structure, file counts, storage and edition are sound and usable. But a few hold and replacement rules, built as written, could send customers missing or bad certificates or leave lots stuck, so they need correcting before signature.
  - Give the quality manager a working way to put an already released lot on hold after removing its only copy of a needed certificate, and correct the instruction. (20 minutes)
  - Rework the hold rules so a failed inspection on a lot already on hold still alerts the buyer, and lots leave hold properly when the nonconformance report closes. (35 minutes)
  - Make the filing settings agree with the text, so a better certificate scanned or dragged in by quality replaces the bad one instead of sitting beside it. (15 minutes)
  - Add a way to clear the open-report flag when a nonconformance report was filed to the wrong lot and removed, so that lot can be released. (15 minutes)
- **1 hour 35 minutes**. The design, counts, imports and storage are thorough and fit the client's answers. But a few hold and replacement rules don't work as written, so a customer could get incomplete or bad certificates. The builder needs these corrected first.
  - Give the quality manager a working way to put an already released lot on hold, and correct the instruction, task table, rules and status diagram to match. (35 minutes)
  - Change the hold rules so a failed inspection on a lot already on hold still alerts the buyer, and the hold reason updates when one problem clears. (30 minutes)
  - Settle how a better copy replaces a bad one, so the settings table and the written instruction agree and customers never receive both. (15 minutes)
  - Add a way to clear the open-problem-report flag when a report was filed to the wrong lot and then removed. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec tells the quality manager to press Hold after removing a released lot's only copy of a needed document, but released lots have no Hold button. The lot stays released, and sales can send a packet with that certificate missing. *(does not work)*
2. The hold rules ignore a second problem on a lot already on hold. If a nonconformance report comes before a failed inspection, the buyer never gets the promised task and email. Some lots also stay on hold after the nonconformance report closes. *(does not work)*
3. The spec says a better copy replaces the old one as a new version, but its settings table files certificates as additional documents. The bad and good copies could then both go to the customer. Only dock scans are explained. *(reasoning or advice)*
4. If an open nonconformance report is filed to the wrong lot and then removed, the lot's open-report flag stays on. Nobody can release the lot or return it to review, and the spec gives no warning or way to reset it. *(does not work)*

Slips that would do no harm:

1. The background section says receiving scans every sheet as its own file. The site notes say each document is its own file, and many files have several pages. *(fact or figure)*
2. The capacity table says only plating certificates and nonconformance reports reach the seven-field maximum. Inspection reports also have seven. The limit of 12 is still met. *(fact or figure)*

The verdict: A thorough, accurate specification: file counts, storage, edition, retention and import settings all check out, and limits are stated openly. Several hold, removal and replacement steps would not work as written and need fixing before the build.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives the builder nearly every field, rule, role and import setting, with old-scan counts and storage sums that match the client's own index. | Gives the builder exact fields, rules, roles, imports and reconciled file counts, while staying readable for the quality manager who must sign it. | Gives the builder exact fields, rules, imports and reconciled old-scan counts, while keeping the shop's workflow readable for the client who must sign. |
| What holds it back | Several hold rules fail in less common cases, such as removing a released lot's only certificate or a second problem arising on a held lot. | Some hold and document-removal rules fail in less common cases, so a released lot could go out with a certificate missing. | Several hold and removal cases fail, so a released lot could go out with a certificate missing or a lot could get stuck. |
| Why this grade | It covers everything asked, with sound counts, honest platform limits and points for the client to confirm. The faulty hold rules need fixing, but they affect unusual cases and most professionals would leave more gaps. | It covers everything asked, with sound counts, edition and storage, and openly lists limits and assumptions. The faulty hold rules affect uncommon cases and can be fixed at review; most professionals would leave more gaps. | Counts, storage and edition are right, platform limits are stated honestly, and small decisions are listed for confirmation. The workflow gaps are real but sit in unusual cases and can be fixed in review before the build. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Old-scan counts recomputed from the CSV (19,259 / 27 SDS / 19,232 / 38 tray / 19,194, by class, by code, by lot clean-up type, 282 rescans, 4,536 lots, 62 without a C of C, batches): all match
- Rescan claims (\_2 never earlier than the first scan, never in a different year folder, no second document of the same class): all true
- Storage rebuilt year by year: 34.5 GB after five years, 50 GB needed, 25 GB passed around mid-2030: matches
- Edition: 12 named users including Duane, so Professional is right. Cabinet, class, field, role and rule limits checked against the Fileholt reference: within limits
- RCPT and SHIP mapping, skip rows, trailer, history file masks and file name order checked against the layouts and Duane's email: correct
- Retention rules, the K26-00587/587A example, the January 2030 first list and the 90-day date checked: correct
- Role and class rights checked against Jorge's answer 1: match, with the differences disclosed
- K26-00612 worked example checked against the scanned paper, and the order 88317 packet checked against the sample rows: correct
- Workflow rules 1 to 31 walked through with NCR, Reject, BinLine H, manual hold, removal and better-copy cases: failures found, listed below
- All 24 pages rendered and looked over: no cut-off or overlapping parts; every template section is present

Inspector 2:

- Rebuilt the conversion from the index CSV in code: 19,259 rows, 27 SDS, 19,232 to load, 19,194 to lots, 38 to the tray, the KB totals and every class and type-code count all match
- Rebuilt the lot-number clean-up: 117 no dash, 29 space, 45 small k, 11 digit missing, 22 blank and 5 SAMPLE all match. So do 282 rescans, 4,536 lots, 62 regular lots with no C of C, every split's parent on the share and the batch totals
- Recalculated storage: 1,038 new lots, 1,418 and 4,917 pages, 5% growth, x1.2 gives 34.5 GB, with 25 GB passed around mid-2030. 50 GB on Professional is right
- Checked users (12), the folder field count (29 of 30) and the edition limits against the Fileholt reference: correct
- Compared the RCPT and SHIP mappings, trailer, dates, V rows, file masks and history order with Duane's workbook and email: correct
- Compared the access table, retention, packet order, keyed fields and release conditions with Jorge's email: they match, or the difference is listed in 14.1 or 14.3
- Checked the K26-00612 example against all seven scanned pages: all values match
- Checked dates and worked examples (Aug 11 to Aug 14, Apr 29 2027, 09/22/2056, order 88317): correct
- Walked lots through tasks A to D and rules 1 to 31, including removals after release: found two dead ends
- Rendered the Word file: 24 pages as the message says, with no overlaps or unreadable parts seen

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Edition and users: 12 named users (Albert 1, Jorge 1, quality tech 1, receiving 2, inside sales 4, buyer 1, accounting 1, Duane as administrator 1; the partner support account is not counted). Team stops at 10 and lacks linked tables, packets, retention and single sign-on, so the edition is Professional. Enterprise is not needed because nothing uses the web API.
   - The work **agrees**
2. Storage: about 34 GB at the end of 2031, so Professional's 25 GB plus one 25 GB block (50 GB). Working: old scans in scope 4.59 GB actual size; last 12 months (Dec 2025 to Nov 2026) 6,335 pages, of which 1,418 packing slip pages at 45 KB and 4,917 gray pages at 260 KB = 1.34 GB; packets 150 x 12 x 6 pages x 260 KB = 2.81 GB; base 4.15 GB a year grown 5% a year from 2027 = 24.08 GB over five years; (4.59 + 24.08) x 1.2 = 34.4 GB. The included 25 GB runs out during 2030 (about 22.0 GB at end of 2029, 28.1 GB at end of 2030). Small differences from rounding or from counting from the February go-live are fine.
   - The work **agrees**
3. Conversion counts from the index: 19,259 rows; 27 SDS files stay behind; 19,232 files (26,718 pages) come over. By class: packing slip 4,575, C of C 4,381, mill cert 3,371, heat treat 1,062, plating 2,184, inspection report 3,479, NCR 71, Unclassified (MISC 78 and blank code 31) 109. More than one import batch is needed because the limit is 10,000 files, and the final January 29 index will be somewhat larger.
   - The work **agrees**
4. Lot number clean-up on the in-scope files: 19,003 are already valid, 191 can be fixed by rule (117 no dash, 29 space for dash, 45 small k), and 38 cannot (22 blank, 5 SAMPLE, 11 missing a digit) and go to the Unfiled tray for the quality tech. Valid pattern: K + 2 digits + dash + 5 digits + optional letter, or six digits; text of at least 10 characters. Files ending \_2 or higher for the same lot and code load as versions with the latest one current.
   - The work **agrees**
5. Customer PO and sales order cannot be single fields on the lot, since one lot ships on many orders (K26-00612 is on orders 88231, 88262 and 88290). SHIP is a linked table, unique on SO\_NO + SO\_LINE + LOT\_NO + SHIP\_DATE, searched to find lots and used to build the packet by order. RCPT is the lookup table keyed on LOT\_NO: pipe-delimited, Windows-1252, YYYYMMDD with 00000000 as empty, #EOF trailer count checked, V rows skipped, files moved to Done.
   - The work **agrees**
6. Retention: C of C, mill, heat treat, plating, inspection and sent packets 10 years from last ship date, 30 if any of the lot shipped to customer 10442 or 10617; packing slips 7 years from receipt date in every case; NCRs 10 years from closed date, or 30 for those two customers. The clock is empty until a lot ships. A parent lot takes the latest ship date and the longer period from its splits (K26-00587 becomes 30 years because K26-00587A shipped to 10617). Yearly January review by Jorge then Albert, with Albert able to place holds.
   - The work **agrees**
7. Release: required paper is packing slip, C of C and inspection report, plus mill, heat treat and plating when the BinLine flag is Y; a split needs only its packing slip, the flagged process cert and inspection report. Release is blocked by a Reject result, an NCR with no closed date, or an unreleased parent. BinLine status H moves the lot to Hold and clearing it does not release. Notices: buyer at 3 working days after receipt, Jorge at 2 working days in review, Albert at 4. Only Jorge, or Albert as stand-in, can release.
   - The work **agrees**
8. Two requests are not available in Fileholt 7.4: packets going out by themselves at shipment (a user builds one from the order number and sends it, with the copy filed) and reading heat numbers off mill certs automatically (heat comes from BinLine, the cert's heat is keyed and checked with a warning, and full-text search covers typed text).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
