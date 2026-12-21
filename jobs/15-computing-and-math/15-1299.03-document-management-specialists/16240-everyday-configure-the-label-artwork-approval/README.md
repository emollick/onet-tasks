# Configure the label artwork approval workflow

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16240

> **O\*NET task:** Develop or configure document management system features, such as user interfaces, access profiles, and document workflow procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set up a new label artwork document type in a food maker's document system, with its form, routing, access and screens, plus a workflow map to sign. |
|:---|:---|
| Employer (invented) | Gratiot Provision Co., Detroit, MI |
| To hand over | Excel configuration import workbook and one-page PDF workflow map |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **12 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Perez <tperez@gratiotprovision.com>  
> **To:** Liam Carter <lcarter@gratiotprovision.com>  
> **Date:** Thursday, October 15, 2026, 8:52 AM  
> **Subject:** Label artwork in Ledgerstone
>
> Good morning Liam,
>
> I hope you're feeling better. We missed you on Tuesday, but the label session went really well. Everyone turned up and, for once, everyone agreed. Label artwork is going into Ledgerstone and the paper slip is retiring.
>
> Could you build the configuration for it, please? I need two things by end of day Wednesday the 21st:
>
> 1. The import workbook for the new LBL document type (.xlsx), filled in on the attached template and ready for me to load. That means the entry form, lists, workflow, access, notices and views.
> 2. The one-page workflow map (PDF) for Malia to sign. I'm seeing her Thursday morning. She'll be reading it without either of us there to explain it, so keep it in her language.
>
> If it all looks good I'll import it on Friday, and we go live Monday, November 2.
>
> Everything you need is attached:
>
> - my notes from the session, which everyone has agreed
> - a filled-in PKG-014 slip, so you can see what's on the form now
> - Malia's label log, for the lists
> - our configuration standards
> - the import chapter from the Ledgerstone manual
> - the blank import template
> - yesterday's export of the product specification setup, which you built in this same layout last year
> - yesterday's export of the groups. We have all the groups we need, so please don't plan on new ones.
>
> If you have to make a small call on something the notes don't cover, go ahead and make it, and put a line in the ChangeLog sheet so I can see it.
>
> Thank you, Liam. Malia has wanted this for two years, and I'm so glad it's you doing it.
>
> Tammy
>
> Tammy Perez  
> Document Systems Manager  
> Gratiot Provision Co., Detroit

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DMS-STD-02\_Configuration\_Standards\_r5.docx](inputs/DMS-STD-02_Configuration_Standards_r5.docx) · Word document, 38 KB
- [Groups\_export\_2026-10-14.csv](inputs/Groups_export_2026-10-14.csv) · CSV table, 1 KB
- [LBL\_import\_template.xlsx](inputs/LBL_import_template.xlsx) · Excel workbook, 11 KB
- [Label\_approval\_session\_notes\_2026-10-13.docx](inputs/Label_approval_session_notes_2026-10-13.docx) · Word document, 40 KB
- [Label\_log\_2025-2026.xlsx](inputs/Label_log_2025-2026.xlsx) · Excel workbook, 19 KB
- [Ledgerstone\_8.2\_Ch14\_Configuration\_Import.pdf](inputs/Ledgerstone_8.2_Ch14_Configuration_Import.pdf) · PDF, 13 KB
- [PKG-014\_Routing\_Slip\_L-1306.pdf](inputs/PKG-014_Routing_Slip_L-1306.pdf) · PDF, 5 KB
- [SPEC\_config\_export\_2026-10-14.xlsx](inputs/SPEC_config_export_2026-10-14.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LBL\_config\_import.xlsx](output/LBL_config_import.xlsx) · Excel workbook, 27 KB
- [LBL\_workflow\_map\_v1.pdf](output/LBL_workflow_map_v1.pdf) · PDF, 39 KB

LBL\_workflow\_map\_v1.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LBL_workflow_map_v1.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Hi Tammy,
>
> The LBL import workbook and Malia's one-page workflow map are ready.
>
> I checked the workbook against chapter 14, the configuration standards and the groups export. I also ran about 3,500 combinations of change type, brand or private label, agency and claim through the rules. Each one went to the right reviewers, and to the customer and USDA only when it should. I haven't run it through Ledgerstone's own importer, so Friday will be its first real load.
>
> **Two things to decide before Friday**
> 1. **Should outside auditors see private label?** The notes and our standards let them see labels that are In use or Superseded, and I followed that. The same group covers customer audits, so one customer's auditor could see another customer's labels. Two of our customers have privacy terms in their contracts, so please check with Stephen. If the answer is no, put `OWNER='OWN'` in RowWhen on the two AUDIT-RO rows of the Access sheet.
> 2. **Should the product specification be required?** I made it required, as on the slip. Packaging can only see specifications that are In use, so a new item's label can't be submitted until its specification is. If Malia starts labels earlier than that, clear Required on SPECREF in the Fields sheet.
>
> **Good to know**
> - **Old L-numbers:** putting a new label in use supersedes the old one only if it is linked. If someone types an L-number instead, Malia marks it replaced in her log. The January load then needs to turn those L-numbers into links.
> - **Version number:** it is issued at approval for print, not at first run, so the printer's file is already 1.0.
> - **Waiting for the first run:** this stage has no deadline or reminder because the notes don't give one. Supervisors get the approval email and the "Approved, not run yet" view.
> - **Document Systems administrators:** they keep their standard rights at every stage, including Draft and Cancelled.
>
> My other small calls are in the ChangeLog sheet, along with how I merged the different spellings in Malia's log. After she signs on Thursday, please fill in the signed date on the first ChangeLog line and file the map with the workbook.
>
> Liam
>
> Files are in output/:
> - LBL_config_import.xlsx
> - LBL_workflow_map_v1.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The setup file matches the agreed notes, standards and import rules, and the one-page map is clear enough to sign. The stop-the-printer email omits the printer's name, but Purchasing sent that printer the file and knows who it is.
- **Nothing** (the middle answer). The setup follows the agreed notes and the import rules, and the map is ready to sign. The stop-the-printer email omits the printer's name, but Purchasing placed the job themselves and the email identifies the label.
- **Nothing**. The setup follows the agreed notes and import rules, and the map is clear enough to sign. The stop-the-printer email omits the printer's name, but Purchasing sent the file themselves and can look that up.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. In the Notices sheet, add the printer field to the text of the "pulled back - stop the printer" email (LBL\_PULL\_PUR), so it names the printer to call.
- **4 minutes** (counts). On the Notices sheet, add the form's printer field, {PRINTER}, to the text of Purchasing's pulled-back email (LBL\_PULL\_PUR), so it names which printer to stop.
- **5 minutes**. On the Notices sheet, add the printer field to the pull-back email to Purchasing, so it reads "Tell {PRINTER} to stop now" and the system fills in the printer's name.

**Confirmed mistakes**

Mistakes that matter:

1. The email telling Purchasing to stop the printer does not say which of the four active printers has the label. Purchasing can no longer open the record to find out, yet the change log says the email carries what they need. It should name the printer. *(missing)*

The verdict: The import workbook and one-page map follow the agreed routing, reviewers, deadlines, access rules and cleaned lists, and judgement calls are logged. One fix is needed before loading: the urgent \"stop the printer\" email does not name the printer.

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
| What it does best | It turns nearly every agreed rule on routing, access and clearing old approvals into working setup, and flags the real risks for Tammy. | It turns nearly every agreed rule on reviewers, USDA routing, access and emails into settings that should load, and explains its own choices in the log. | The workflow, access and form rules match the agreed notes almost line for line, including the traps around private label, USDA routing and returns to Draft. |
| What holds it back | The stop-the-printer email does not name the printer, and Purchasing can no longer open the record to find out. | The stop-the-printer email does not name the printer, though Purchasing can no longer open the label to look it up. | The stop-the-printer email does not name the printer, though Purchasing can no longer open the record to look it up. |
| Why this grade | The workbook looks ready to load and follows the notes, manual and standards closely. The one-page map is plain enough for Malia to sign unaided. The missing printer name is a one-line fix in an otherwise unusually careful build. | The workbook follows the template and carries the agreed rules, including traps most people would miss. The one-page map is plain enough for Malia to sign unaided. The missing printer name is a one-line fix. | The workbook looks ready to load and follows the agreed rules closely, and the one-page map is plain enough to sign. The one real gap, a missing printer name in an email, is a quick fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The workbook follows the agreed notes, standards and import manual, and the map is clear enough to sign. Its one loose phrase about old labels changes nothing, because Malia's "in use" email tells her what to mark.
- **Nothing** (the middle answer). The workbook follows the template, agreed notes and standards, and the map is clear enough to sign. Its gap about old labels known only by number is covered by the cover message and an automatic email to Malia.
- **Nothing**. The workbook follows the agreed notes, company standards and import manual, and the map is clear enough to sign. Its one loose phrase about old labels is covered by the cover message and the system's own email to Malia.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. On the map, say the old label moves to Superseded only if linked; if only an L-number was typed, Malia marks it replaced in her log. Re-export the one-page PDF.
- **12 minutes** (counts). Reword the first-run note on the map: only a linked old label moves automatically; if just an L-number was typed, Malia marks it replaced in her log. Re-export the one-page PDF.
- **15 minutes**. On the map, say the old label moves to Superseded only if linked; if only an old L-number was typed, Malia marks it replaced in her log. Re-export the page.

### Confirmed mistakes

Mistakes that matter:

1. The map says the first run moves the old label to Superseded. That happens only if the old label is linked in Ledgerstone. If only an old L-number was typed, nothing moves and Malia must mark it replaced in her log. *(missing)*

The verdict: The import workbook follows the agreed notes, standards and manual throughout, and the one-page map is clear. The map's one fault is leaving out that old labels known only by an L-number are not retired automatically, so Malia must mark them herself.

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
| What it does best | The import workbook turns nearly every agreed rule on routing, access, emails and lists into settings that follow the manual and company standards. | The workbook turns nearly every agreed rule on reviewers, USDA routing, downloads and private-label privacy into settings that follow the manual and standards. | The import workbook turns nearly every agreed rule into working settings, including stale approvals, private-label privacy and download limits, and looks ready to load. |
| What holds it back | Malia's map says the first run always moves the old label to Superseded, which fails when only an old L-number was typed. | The map Malia signs says the first run always retires the old label, which is untrue when only an old L-number was typed. | The map tells Malia the first run always moves the old label to Superseded, which is untrue when only an old L-number was typed. |
| Why this grade | The workbook looks ready to load and handles traps most people would miss. The map is clear and signable. Its one overstatement about old labels is explained to Tammy in the message and change log. | The workbook looks ready to load and catches traps most specialists would miss. The map is one clear page in plain words. Its one overstatement is corrected in the message and change log, though Malia won't see those. | The setup follows the agreed notes, the manual and company standards closely, and catches traps many would miss. The map is clear and signable; its one overstatement is explained correctly in the message and change log. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Workbook layout against the template: same ten sheets in the same order, with identical column headings
- Codes, HelpText length and Indexed flags against chapter 14: all within limits, and every form field used in a view is indexed
- Groups against the export: every group used is active, and the escalation leads come out as Malia, Stephen and Ravi as the notes ask
- Picklists against all 148 log rows: every component, brand, customer and printer spelling maps to a list value; Harvest Row and Tri-County Label are inactive
- UPC check: all 148 log UPCs pass the check-digit rule, so the form check will not block good numbers
- Reviewer routing: the TaskWhen expressions and the map table both match the notes for all seven change types, and Brand sales is asked on our own brands only
- Customer and USDA routing: the order, USDA formula, required fields and day counts match the notes
- Returns: all six routes back to Draft clear the customer, USDA and first-run fields, and review restarts for everyone
- Access rows state by state: view, download and edit rights match the notes and DMS-STD-02, including private-label limits, floor terminals and auditors
- Notices and views: every requested email and all five screens are present, with the right trigger, recipients, columns and sort order
- Map: one landscape page, readable, with all nine states, the return paths, version, date and signature line; one condition is missing from the supersede step

Inspector 2:

- Ran all 32,512 valid combinations of change type, claim, owner and agency through the Tasks, USDAREQ and Transitions rules: reviewers and path to sign-off matched the notes every time (0 wrong)
- Sheet names, order and headings match the blank template exactly
- Code lengths and characters, help text length (150 or under), and field names and brackets in expressions all meet chapter 14
- Every group used exists and is Active in the groups export; escalation leads are Malia, Stephen and Ravi as the notes ask
- Picklists against the label log: every component, brand, customer and printer spelling is covered; Harvest Row and Tri-County are Active N
- Fields against the PKG-014 slip and SPEC export: all slip items are there except plate charge and fax; shared fields keep the same code, label, type and length
- All 12-digit UPCs in the log pass the check-digit rule the form will apply
- Access sheet read state by state against the notes and DMS-STD-02: view, download and edit rights are correct, including private-label limits and no early downloads
- All six returns to Draft clear the customer, USDA and first-run fields; returns, pull-backs, cancel and retire ask for a comment
- Notices and views checked against the notes: recipients, conditions, columns, sort and grouping are correct
- Map page viewed: one landscape page, readable, no overlaps; states, times, review table, USDA rule and reminders match the workbook, apart from the point on old labels

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Main path: Draft > In review > Customer approval (private label only) > USDA approval (only when required) > Final sign-off > Approved for print > In use > Superseded, plus Cancelled from Draft. That is nine states. The exits from In review must cover rejected, private label, our brand to USDA, and our brand straight to sign-off; Customer approval splits again on USDA yes/no. Customer comes before USDA (session notes). A check of all 3,556 combinations of change types, brand type, agency and single claim gave exactly one route each.
   - The work **agrees**
2. USDA approval is worked out by the system (a calculated field), true only when agency is USDA AND claims include Natural, Raised without antibiotics or Grass fed AND change type includes New item, Formula, or Claim/nutrition facts. Example: a private-label USDA item with a Natural claim and a UPC change skips USDA; the same item with a claim change goes to the customer and then USDA.
   - The work **agrees**
3. Review tasks: Regulatory always (3 days); R&D on New, Formula, Claim (3); Purchasing on New, Die/material (2); Operations supervisors on New, Die/material, UPC/code (2); SAL-BRAND on New, Claim, Graphics and only for our brands (2). Several ticks add up, so conditions need HASANY. ReviewClose is ALL and ReviewRestart is ALL.
   - The work **agrees**
4. Other clocks: customer 10 days, remind 5 before, escalate 1 day late to SAL-KEY (lead Stephen Mitchell); USDA 15 days, remind 1 before, escalate 2 late to QAR-APPR (lead Ravi Russell); final sign-off 2 days. All others use the house default: remind 1 before, escalate 2 late to PKG-EDIT (lead Malia Hart).
   - The work **agrees**
5. Transition effects: sign-off by QAR-APPR is e-signed and publishes; the old label is superseded when OPS-SUP puts the new one in use (first-run date required), not at approval. Returns from customer, USDA, sign-off and approved-for-print clear the customer and USDA approval fields. Every return, pull-back, cancel and retire requires a comment. Customer approval needs name, date and file; USDA needs number and date.
   - The work **agrees**
6. Access: no download outside PKG-EDIT and DMS-ADM before Approved for print, except SAL-KEY in Customer approval and QAR-REG in USDA approval. OPS-FLOOR is view only, In use only. AUDIT-RO is view only, In use and Superseded. SAL-BRAND and SAL-ALL rows are limited to our brands (SAL-ALL in In use only), SAL-KEY to private label. PUR-STD and OPS-SUP have no row in Superseded. Delete only for DMS-ADM in Draft. The reference build has 67 access rows.
   - The work **agrees**
7. Lists cleaned from the 148-line log: 7 components (Front, Back, Wrap, Lid, Sleeve, Film, Case; Shipper = Case), 4 brands (Coney Depot, Gratiot, Motor Row, Old Poletown), 5 customers (Lakeshore Fresh Markets, Mid-Mitten Grocers Co-op, Penobscot Foodservice, Savoy Street Market, and Harvest Row inactive), 5 printers (Huron Label & Tape, Downriver Flexo, Rouge Corrugated, Saginaw Carton, and Tri-County Label inactive). Claims has 7 values including No claims. ALLERGEN and JURISD are shared lists, referenced and not relisted.
   - The work **agrees**
8. Document type and form settings: LBL, library PACK, mask {TYPE}-{SEQ:5}, first number 2001, workflow WF\_LBL, retention PKG-03, default view is labels in use. Use up is blocked when the allergen statement changed; a destroy-by date is required for Destroy; die number is required for New or Die/material; UPC uses UPCOK; plate charge and fax are dropped; ITEMNO, ITEMDESC, NETWT, JURISD, ALLERGENS, REPLACES and CHGREASON reuse the SPEC codes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
