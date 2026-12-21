# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DMS-STD-02\_Configuration\_Standards\_r5.docx

[Open the file](inputs/DMS-STD-02_Configuration_Standards_r5.docx) · Word document, 38 KB

*DMS-STD-02, revision 5, 2 March 2026. Owner: Tammy Perez, Document Systems. Applies to every document type at Gratiot Provision Co.*

#### 1. Codes and numbers

- Document type codes are three or four letters. Records are numbered {TYPE}-{SEQ:5}.

- Workflow codes are WF\_ and the type code. View codes start with the type code and an underscore. The default view is always the one that shows what is in use.

- Titles are built from fields, never typed.

#### 2. Forms

- The first section is Identification. Keep the number of sections small and group fields by who fills them in.

- If a field already exists on another type, use the same code, label, type and length.

- Use a shared list where there is one. Do not make a local copy.

- Labels are in sentence case. Add help text wherever a person could fairly ask what goes in the box.

- Index anything people search on or see in a view.

- List values are sorted the way people will look for them: alphabetical for names, by sense for the rest.

#### 3. States

Use these names where they fit: DRAFT Draft, INREVIEW In review, SIGNOFF Final sign-off, INUSE In use, SUPERSEDED Superseded, CANCELLED Cancelled. Add a state only where a different group has to act or different people may see the record. Content is locked in every state except Draft.

#### 4. Workflow

- The final sign-off is an electronic signature, by a group that did not write the document.

- Every return, pull-back, cancel and retire asks for a comment.

- Reminders go out 1 working day before the due date. Escalation is 2 working days after it, to the process owner's group. Use other settings only where the process owner asks for them.

#### 5. Access

- Give access to groups, never to people. Give the least that lets the group do its part.

- DMS-ADM has View, Download and Edit fields in every state, and Delete in Draft. No other group gets Delete.

- AUDIT-RO gets View only, in In use and Superseded.

- OPS-FLOOR gets View only, in In use. The terminals are shared logins on the plant floor.

- ALL-EMP is not used on any type that holds formulas, customer names or unreleased products.

#### 6. Notices

Subjects start with the type code in square brackets and the record number, for example \[SPEC\] {DOCNO}. Bodies are two or three short lines and end with {LINK}. Say what the reader has to do.

#### 7. Libraries and retention

| **Records**                         | **Library** | **Retention code** | **Keep for**                |
|-------------------------------------|-------------|--------------------|-----------------------------|
| Procedures and work instructions    | QUAL        | QA-01              | 7 years after superseded    |
| Product specifications              | QUAL        | QA-02              | 7 years after superseded    |
| Batch and production records        | OPER        | OPS-04             | 3 years after the batch     |
| Label artwork and approvals         | PACK        | PKG-03             | 5 years after superseded    |
| Supplier approvals and certificates | PURC        | PUR-02             | 3 years after supplier ends |

#### 8. Process owner sign-off

Before a new type or a workflow change is imported, the process owner signs a workflow map. It is one landscape page in plain words, without codes or expressions. It shows every state, who acts in it and for how long, every way out including the returns, and the conditions on each path. It has the document type, version and date, and a line for the owner's signature. The signed map is filed with the import workbook.

#### 9. Change log

Every workbook carries a ChangeLog sheet. Enter the date, your name, the sheet and what changed. Also note there any choice you made that the process owner did not spell out.

## Groups\_export\_2026-10-14.csv

[Open the file](inputs/Groups_export_2026-10-14.csv) · CSV table, 1 KB

| GroupCode | GroupName | Lead | Members | Type | Status | LastReviewed |
|---|---|---|---|---|---|---|
| ALL-EMP | All employees | Tammy Perez | 268 | Internal | Active | 2026-07-08 |
| AUDIT-RO | Outside auditors (SQF, customer audits) | Ravi Russell | 3 | Guest | Active | 2026-09-02 |
| DMS-ADM | Document Systems administrators | Tammy Perez | 2 | Internal | Active | 2026-07-08 |
| DMS-LOAD | Bulk load service account | Tammy Perez | 1 | Service | Active | 2026-07-08 |
| EXT-PRINT | Printers - guest upload | Robert Bennett | 0 | Guest | Inactive | 2025-12-19 |
| FIN-AP | Accounts Payable | Tammy Perez | 5 | Internal | Active | 2026-07-08 |
| OPS-FLOOR | Floor terminals (6 kiosks, shared login) | Wayne Andrews | 6 | Kiosk | Active | 2026-07-09 |
| OPS-MAINT | Maintenance | Wayne Andrews | 14 | Internal | Active | 2026-07-09 |
| OPS-SUP | Production supervisors | Wayne Andrews | 9 | Internal | Active | 2026-07-09 |
| PKG-EDIT | Packaging &amp; Artwork | Malia Hart | 4 | Internal | Active | 2026-07-08 |
| PUR-STD | Purchasing | Robert Bennett | 4 | Internal | Active | 2026-07-08 |
| QAR-APPR | QA final approvers | Ravi Russell | 2 | Internal | Active | 2026-09-02 |
| QAR-LAB | QA lab | Ravi Russell | 7 | Internal | Active | 2026-09-02 |
| QAR-REG | Regulatory &amp; Labeling | Minh Boyd | 3 | Internal | Active | 2026-09-02 |
| REG-OLD | Regulatory (before 2024 move into QA) | Ravi Russell | 0 | Internal | Inactive | 2024-03-29 |
| RND-REV | R&amp;D reviewers | Yasmin Sanders | 5 | Internal | Active | 2026-07-10 |
| SAL-ALL | Sales - everyone | Stephen Mitchell | 21 | Internal | Active | 2026-07-10 |
| SAL-BRAND | Sales &amp; Marketing - our own brands | Stephen Mitchell | 4 | Internal | Active | 2026-07-10 |
| SAL-KEY | Private-label accounts | Stephen Mitchell | 3 | Internal | Active | 2026-07-10 |

## LBL\_import\_template.xlsx

[Open the file](inputs/LBL_import_template.xlsx) · Excel workbook, 11 KB

**Sheet: DocType**

| TypeCode | TypeName | Description | Library | NumberMask | SeqStart | TitleFormula | WorkflowCode | RetentionCode | DefaultView |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: Fields**

| Seq | FieldCode | Label | Type | Length | ListCode | Section | Required | RequiredWhen | ShowWhen | Default | Formula | Validation | ValidationMsg | Indexed | HelpText |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Picklists**

| ListCode | ListName | Scope | Value | Display | Sort | Active |
|---|---|---|---|---|---|---|

**Sheet: States**

| Seq | StateCode | StateName | StateType | ReviewClose | ReviewRestart | ContentLock | Description |
|---|---|---|---|---|---|---|---|

**Sheet: Tasks**

| StateCode | TaskCode | TaskName | AssignTo | TaskWhen | DueDays | RemindBefore | EscalateAfter | EscalateTo | Instructions |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: Transitions**

| Seq | FromState | Action | ToState | Trigger | ByGroup | When | RequiredFields | CommentReq | ESign | Effects |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Access**

| StateCode | GroupCode | View | Download | Comment | EditFields | EditContent | Delete | FieldLimit | RowWhen |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: Notices**

| NoticeCode | Event | Ref | When | ToGroup | Subject | Body |
|---|---|---|---|---|---|---|

**Sheet: Views**

| ViewCode | ViewName | Groups | Filter | Columns | SortBy | GroupBy |
|---|---|---|---|---|---|---|

**Sheet: ChangeLog**

| Date | ChangedBy | Sheet | Note |
|---|---|---|---|

## Label\_approval\_session\_notes\_2026-10-13.docx

[Open the file](inputs/Label_approval_session_notes_2026-10-13.docx) · Word document, 40 KB

*Notes from the working session, Tuesday 13 October 2026. Written up by Tammy Perez. In the room: Malia Hart (Packaging, process owner), Ravi Russell and Minh Boyd (QA and Regulatory), Yasmin Sanders (R&D), Robert Bennett (Purchasing), Wayne Andrews (Operations), Stephen Mitchell (Sales). Everyone has read these and agreed them.*

#### What we are putting in

Label artwork becomes a document type in Ledgerstone and the PKG-014 paper slip goes away. One record is one label: one item, one component, one revision. A front and a back are two records. A straight reprint with no change does not get a record.

New records are numbered from 2001, well clear of the L-numbers in the log. Loading the old log is a separate job in January. Until that is done, the label being replaced may exist only as an L-number, so there has to be somewhere to type it as well as a way to link to a Ledgerstone record.

#### Filling in the form

Only Malia's team starts a record. Everything on the paper slip comes across, apart from the plate charge and the fax question, which nobody uses. The label number, date received and packaging contact come from the system. The sign-off lines become tasks. Packaging fills in sections 1 to 3 of the slip before submitting, with these points:

- Our brand or private label decides the next box. For our brand, pick the brand. For private label, pick the customer.

- Type of change stays tick-all-that-apply.

- If it is not a new item, we need to know what it replaces, as a link or as an old L-number, and what happens to the old stock. A new item replaces nothing, so it should not be asked.

- Old stock is used up, stickered over or destroyed. If it is to be destroyed we need a date. If the allergen statement changed, using it up must not be possible (Minh).

- The die number is only a must for a new item or a die or material change.

- Claims is tick-all-that-apply and needs a "No claims" choice, so that a blank means nobody looked.

- UPC gets keyed wrong about once a month. Have the form check it.

Take the choices for component, brand, customer and printer from the log, because the log will be loaded into the same lists. It was typed by hand, so the same name turns up several ways. Case and Shipper are the same thing. Two names need to stay valid for the old records but should not be offered on new ones: Tri-County Label, which shut last fall, and Harvest Row, which left us in February.

#### Review

All the reviewers work at the same time. Today every department signs every slip, one after another, and it takes about four weeks. From now on only the people who have something to check are asked:

| **Type of change**       | **R&D** | **Regulatory** | **Purchasing** | **Operations** | **Brand sales** |
|--------------------------|---------|----------------|----------------|----------------|-----------------|
| New item                 | X       | X              | X              | X              | X               |
| Formula                  | X       | X              |                |                |                 |
| Claim or nutrition facts | X       | X              |                |                | X               |
| Graphics                 |         | X              |                |                | X               |
| Die or material          |         | X              | X              | X              |                 |
| UPC or code date         |         | X              |                | X              |                 |
| Correction               |         | X              |                |                |                 |

- If more than one type is ticked, everyone who has an X for any of them gets it.

- Brand sales reviews our own brands only. On private label the customer's approval does that job.

- R&D and Regulatory get 3 working days. The others get 2.

- Malia wants all the comments in one go, so a label goes back to Packaging after everyone has answered, not at the first no.

- When it comes round again, everyone who applies reviews it again, including those who said yes (Ravi).

- If Packaging spots its own mistake during review, it can pull the label back to Draft.

#### Customer approval (private label only)

After our own review, Stephen's private-label team sends the proof to the customer and waits for a signed approval. Customers do not get logins. The team records who approved it and the date, and attaches the signed page. All three are needed before it moves on. The customer has 10 working days. Remind the team when 5 are left, and tell Stephen the day after it runs over. If the customer wants changes it goes back to Draft.

#### USDA approval

This comes after the customer, since there is no point sending USDA a label the customer is about to change. Minh's rule: a label goes to USDA when it is a USDA item, it carries one of the claims marked Yes below, and the change is a new item, a formula change, or a claim or nutrition facts change. Anything else on a USDA item is fine without. FDA items never go. The system should work this out, not the person filling in the form.

| **Claim**                  | **Goes to USDA?** |
|----------------------------|-------------------|
| Natural                    | Yes               |
| Raised without antibiotics | Yes               |
| Grass fed                  | Yes               |
| Gluten free                | No                |
| No MSG                     | No                |
| Kosher                     | No                |

Minh's team submits it and records the approval number and date, and both are needed to move on. Allow 15 working days. If it runs late, tell Ravi and not Malia. If USDA sends it back it goes to Draft.

#### Final sign-off and after

- Every label ends with a QA final approver, who approves it for print or returns it. 2 working days.

- Approved for print: Purchasing sends the file to the printer. The old label is still running at this point.

- On the first run, a production supervisor enters the first-run date and puts the label in use. That is the moment the old label is superseded.

- If something is found after approval and before the first run, Minh's team can pull it back to Draft.

- If an item is dropped, Packaging retires its label.

- Packaging can cancel a Draft.

- Any trip back to Draft starts the whole thing over, customer and USDA included. Old approval details must not still be sitting there the second time round.

#### Who sees and does what

- Packaging sees every label at every stage and can always download. It can change the form and the file only in Draft.

- Draft and Cancelled are for Packaging only.

- From In review until a label stops being used, these can look: R&D, Regulatory, the QA final approvers, Purchasing and the production supervisors. Brand sales can too for our brands, and the private-label team for private label.

- Private-label labels must not be visible to the rest of Sales. Two of the customers have it in their contracts.

- Nobody outside Packaging downloads a label before it is approved for print. In May a printer plated a proof that was still in review. Two exceptions: the private-label team while a label is with the customer, and Minh's team while it is with USDA, because they have to send the file.

- Once approved for print, anyone who can see a label can download it, apart from the floor terminals and the outside auditors.

- Everyone in Sales can see our own brands once they are in use, and not before.

- Floor terminals show labels in use and nothing else, ever (Wayne).

- Superseded labels stay visible to Packaging, R&D, Regulatory, the QA final approvers, the private-label team (private label only) and the auditors. It is look only for all but Packaging. Purchasing and the supervisors lose them, so nobody reorders or runs one.

- After Draft, the only things anyone fills in are the customer approval details (private-label team), the USDA number and date (Minh's team) and the first-run date (supervisors), each at its own stage.

#### Emails

Besides the task emails, people want these and no others:

- Packaging: whenever a label is returned or pulled back by somebody else, with the comment, and when a label goes in use.

- Purchasing and production supervisors: when a label is approved for print.

- Private-label team: when a private-label label is approved for print.

- Purchasing: if an approved label is pulled back, so they can stop the printer.

- Purchasing and production supervisors: when a label goes in use and the old stock is to be destroyed, with the date.

#### Screens

- Labels in use, for everyone, and what the floor terminals open on: item, description, component, UPC, first-run date, in item order.

- Where is everything (Malia): all labels not yet approved for print, grouped by stage, longest wait first. Item, description, component, brand or customer, target date, days waiting.

- Approved, not run yet (Robert and Wayne): item, description, component, printer, target date, soonest first.

- Out with customers (Stephen's private-label team): customer, item, description, component, days waiting, longest first.

- At USDA (Minh): item, description, claims, days waiting, target date, longest first.

## Label\_log\_2025-2026.xlsx

[Open the file](inputs/Label_log_2025-2026.xlsx) · Excel workbook, 19 KB

**Sheet: Label log**

| Gratiot Provision Co. - Label log, January 2025 to date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Packaging &amp; Artwork. One line per label. Last line added 9 Oct 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Label no. | Rec'd | Item | Description | Comp. | Brand / customer | PL | Change | Agency | Claims | UPC | Printer | Die no. | Old label | Approved | Remarks |
| L-1195 | 2025-01-07 | 30135 | Hot Dog Relish 12 oz | BK | Old Poletown |   | Formula | FDA | Gluten free | 074216301350 | Huron L&amp;T | B-3380 | L-678 | 2025-02-12 | soy oil out |
| L-1196 | 2025-01-15 | 64405 | Antibiotic-Free Turkey Franks 12 oz | Film | Savoy Street Market | Y | New | USDA | Raised w/o antibiotics | 088120644052 | Downriver Flexo | M-3625 |   | 2025-03-19 | launch |
| L-1197 | 2025-01-15 | 64405 | Antibiotic-Free Turkey Franks 12 oz | Sleeve | Savoy St. Mkt | Y | New | USDA | Raised w/o antibiotics | 088120644052 | Saginaw Carton | S-3632 |   | 2025-03-03 | launch |
| L-1198 | 2025-01-17 | 63305 | Hot Dog Chili 10 oz | Back | Mid Mitten Co-op | Y | Die/material | USDA | No MSG | 071934633053 | Tri-County Label | B-3590 | L-648 | 2025-03-12 | thinner stock |
| L-1199 | 2025-01-21 | 62215 | Beef Franks 8:1 10 lb | Case | Penobscot Foodservice | Y | Graphics | USDA |   | 088120622159 | Rouge Corr. | C-3576 | L-1143 | 2025-03-12 |   |
| L-1200 | 2025-01-24 | 40210 | Yellow Mustard 14 oz | Back | Motor Row |   | Claim/NFP | FDA | Gluten free | 074216402101 | Huron Label &amp; Tape | B-3408 | L-689 | 2025-02-14 | added claim |
| L-1201 | 2025-01-27 | 64405 | Antibiotic-Free Turkey Franks 12 oz | Film | Savoy St. Mkt | Y | Graphics | USDA | Raised w/o antibiotics | 088120644052 | Downriver Flexo | M-3625 | L-1196 | 2025-03-10 | logo refresh |
| L-1202 | 2025-02-06 | 30115 | Half Sours 32 oz | Back | Old Poletown |   | Claim/NFP | FDA | Kosher | 074216301152 | Huron Label &amp; Tape | B-3331 | L-1135 | 2025-03-20 | NFP update |
| L-1203 | 2025-02-11 | 30135 | Hot Dog Relish 12 oz | Front | Old Poletown |   | Correction | FDA | Gluten free | 074216301350 | Huron Label &amp; Tape | F-3373 | L-976 | 2025-02-25 | net wt type size |
| L-1204 | 2025-02-18 | 40230 | Beer Mustard 9 oz | FRT | Motor Row |   | Die/material | FDA |   | 074216402309 | Huron Label &amp; Tape | F-3450 | L-660 | 2025-03-20 | thinner stock |
| L-1205 | 2025-02-21 | 20520 | All-Natural Beef Franks 10 oz | Film | Gratiot |   | Claim/NFP | USDA | Natural | 074216205207 | Downriver Flexo | M-3212 | L-710 | 2025-03-18 | NFP update |
| L-1206 | 2025-02-25 | 61125 | Natural Beef Franks 12 oz | Printed film | Lakeshore | Y | New | USDA | Natural | 088120611252 | Downriver Flexo | M-3534 |   | 2025-04-09 | launch |
| L-1207 | 2025-02-25 | 61125 | Natural Beef Franks 12 oz | Case | Lakeshore Fresh Markets | Y | New | USDA | Natural | 088120611252 | Rouge Corrugated | C-3541 |   | 2025-04-03 | launch |
| L-1208 | 2025-02-28 | 63315 | Polish Sausage 14 oz | Film | Mid-Mitten Grocers Co-op | Y | Graphics | USDA |   | 071934633152 | DR Flexo | M-3611 | L-720 | 2025-05-05 | holiday art |
| L-1209 | 2025-02-28 | 63315 | Polish Sausage 14 oz | Case | Mid-Mitten | Y | Graphics | USDA |   | 071934633152 | Rouge Corr. | C-3618 | L-799 | 2025-04-24 | logo refresh |
| L-1210 | 2025-03-06 | 20540 | Smoked Kielbasa 14 oz | Case | Gratiot |   | Correction | USDA | Gluten free | 074216205405 | Rouge Corrugated | C-3247 | L-871 | 2025-04-18 |   |
| L-1211 | 2025-03-06 | 20540 | Smoked Kielbasa 14 oz | Film | Gratiot |   | Correction | USDA | Gluten free | 074216205405 | Downriver Flexo Inc | M-3240 | L-1030 | 2025-04-14 | ingredient typo |
| L-1212 | 2025-03-11 | 62215 | Beef Franks 8:1 10 lb | Printed film | Penobscot Foodservice | Y | Correction | USDA |   | 088120622159 | Downriver Flexo | M-3569 | L-842 | 2025-04-21 | barcode too light |
| L-1213 | 2025-03-18 | 62210 | Dill Chips 5 gal | Wrap | Penobscot Foodservice | Y | Formula, Claim/NFP | FDA |   | 088120622104 | Huron L&amp;T | W-3562 | L-1087 | 2025-04-28 | sodium down, new NFP |
| L-1214 | 2025-03-20 | 61105 | Dill Pickle Chips 16 oz | Back | Lakeshore Fresh Markets | Y | Claim/NFP | FDA | Kosher | 088120611054 | Tri-County Label | B-3492 | L-771 | 2025-05-02 |   |
| L-1215 | 2025-03-28 | 20430 | Turkey Coney Sauce 15 oz | Wrap | Coney Depot |   | New | USDA | Raised w/o antibiotics | 074216204309 | Huron Label &amp; Tape | W-3170 |   | 2025-04-25 | launch |
| L-1216 | 2025-03-28 | 20430 | Turkey Coney Sauce 15 oz | Lid | Coney Depot |   | New | USDA | Raised w/o antibiotics | 074216204309 | Huron Label &amp; Tape | L-3177 |   | 2025-04-24 | launch |
| L-1217 | 2025-03-28 | 30140 | Sauerkraut 32 oz | Back | Old Poletown |   | Die/material | FDA | Kosher | 074216301404 | Tri County Label | B-3394 | L-1052 | 2025-04-28 | thinner stock |
| L-1218 | 2025-03-28 | 30140 | Sauerkraut 32 oz | Front | Old Poletown |   | Die/material | FDA | Kosher | 074216301404 | Tri-County Label | F-3387 | L-1006 | 2025-04-23 | thinner stock |
| L-1219 | 2025-04-03 | 64405 | Antibiotic-Free Turkey Franks 12 oz | Film | Savoy Street Market | Y | Claim/NFP | USDA | Raised w/o antibiotics | 088120644052 | Downriver Flexo | M-3625 | L-1201 | 2025-06-04 |   |
| L-1220 | 2025-04-11 | 20422 | Coney Chili Sauce, Hot 15 oz | wrap | Coney Dpt |   | Correction | USDA | No MSG | 074216204224 | Huron Label | W-3156 | L-817 | 2025-05-22 | net wt type size |
| L-1221 | 2025-04-11 | 20422 | Coney Chili Sauce, Hot 15 oz | Lid / cap | Coney Depot |   | Correction | USDA | No MSG | 074216204224 | Huron Label &amp; Tape | L-3163 | L-1124 | 2025-05-26 | net wt type size |
| L-1222 | 2025-04-14 | 40220 | Horseradish Mustard 9 oz | Back | Motor Row |   | UPC/code | FDA | Gluten free | 074216402200 | Huron Label &amp; Tape | B-3443 | L-833 | 2025-05-28 |   |
| L-1223 | 2025-04-14 | 40220 | Horseradish Mustard 9 oz | Front | Motor Row |   | UPC/code | FDA | Gluten free | 074216402200 | Tri-County Label | F-3436 | L-1140 | 2025-05-23 |   |
| L-1224 | 2025-04-22 | 65510 | Dijon-Style Mustard 8 oz | BK | Harvest Row | Y | Graphics | FDA |   | 060283655106 | Huron Label &amp; Tape | B-3674 | L-1153 | 2025-06-02 |   |
| L-1225 | 2025-04-25 | 65510 | Dijon-Style Mustard 8 oz | BK | Harvest Row | Y | Formula | FDA |   | 060283655106 | Tri-County Label | B-3674 | L-1224 | 2025-05-30 | vinegar supplier |
| L-1226 | 2025-05-02 | 40220 | Horseradish Mustard 9 oz | Back | Motor Row |   | Graphics | FDA | Gluten free | 074216402200 | Huron Label &amp; Tape | B-3443 | L-1222 | 2025-05-19 |   |
| L-1227 | 2025-05-08 | 62210 | Dill Chips 5 gal | Wrap | Penobscot Foodservice | Y | UPC/code | FDA |   | 088120622104 | Huron Label &amp; Tape | W-3562 | L-1213 | 2025-06-24 |   |
| L-1228 | 2025-05-14 | 62210 | Dill Chips 5 gal | Wrap | Penobscot Foodservice | Y | UPC/code | FDA |   | 088120622104 | HURON LBL &amp; TAPE | W-3562 | L-1227 | 2025-06-20 | date code box moved |
| L-1229 | 2025-05-19 | 30115 | Half Sours 32 oz | Front | Old Poletwn |   | Graphics | FDA | Kosher | 074216301152 | Tri-County Label | F-3324 | L-683 | 2025-06-11 | logo refresh |
| L-1230 | 2025-05-19 | 30115 | Half Sours 32 oz | Lid / cap | Old Poletown |   | Graphics | FDA | Kosher | 074216301152 | Tri-County Label | L-3338 | L-711 | 2025-06-02 | logo refresh |
| L-1231 | 2025-05-23 | 30135 | Hot Dog Relish 12 oz | Front | Old Poletown |   | Graphics, Die/material | FDA | Gluten free | 074216301350 | Huron Label &amp; Tape | F-3373 | L-1203 | 2025-06-11 | new bottle |
| L-1232 | 2025-06-02 | 20545 | Smoked Kielbasa, Garlic 14 oz | Film | Gratiot |   | Graphics, Die/material | USDA | Gluten free | 074216205450 | Downriver Flexo | M-3254 | L-1018 | 2025-06-20 | new bottle |
| L-1233 | 2025-06-11 | 20422 | Coney Chili Sauce, Hot 15 oz | Lid | Coney Depot |   | Correction | USDA | No MSG | 074216204224 | Huron Label &amp; Tape | L-3163 | L-1221 | 2025-07-24 | net wt type size |
| L-1234 | 2025-06-11 | 20422 | Coney Chili Sauce, Hot 15 oz | Wrap | Coney Depot |   | Correction | USDA | No MSG | 074216204224 | Huron Label &amp; Tape | W-3156 | L-1220 | 2025-07-11 | net wt type size |
| L-1235 | 2025-06-13 | 62210 | Dill Chips 5 gal | Wrap | Penobscot Foodservice | Y | Formula, Claim/NFP | FDA |   | 088120622104 | Huron Label &amp; Tape | W-3562 | L-1228 | 2025-07-30 | sodium down, new NFP |
| L-1236 | 2025-06-17 | 30120 | Garlic Dill Halves 1 gal | Wrap | Old Poletown |   | Claim/NFP | FDA |   | 074216301206 | Huron Label &amp; Tape | W-3345 | L-708 | 2025-07-01 |   |
| L-1237 | 2025-06-25 | 63315 | Polish Sausage 14 oz | Film | Mid-Mitten | Y | Formula, Claim/NFP | USDA |   | 071934633152 | Downriver Flexo Inc | M-3611 | L-1208 | 2025-07-31 | sodium down, new NFP |
| L-1238 | 2025-07-04 | 20520 | All-Natural Beef Franks 10 oz | Film | Gratiot |   | Die/material | USDA | Natural | 074216205207 | Downriver Flexo | M-3212 | L-1205 | 2025-08-05 | new applicator |
| L-1239 | 2025-07-04 | 20520 | All-Natural Beef Franks 10 oz | Sleeve | Gratiot |   | Die/material | USDA | Natural | 074216205207 | Saginaw Carton | S-3219 | L-1133 | 2025-08-15 | new applicator |
| L-1240 | 2025-07-11 | 30120 | Garlic Dill Halves 1 gal | Wrap | Old Poletown |   | Die/material | FDA |   | 074216301206 | Huron Label | W-3345 | L-1236 | 2025-07-25 |   |
| L-1241 | 2025-07-22 | 40240 | Onion Coney Topping 12 oz | Wrap | Motor Row |   | New | FDA |   | 074216402408 | Huron Label &amp; Tape | W-3471 |   | 2025-08-22 | launch |
| L-1242 | 2025-07-22 | 40240 | Onion Coney Topping 12 oz | Lid | Motor Row |   | New | FDA |   | 074216402408 | HURON LBL &amp; TAPE | L-3478 |   | 2025-08-13 | launch |
| L-1243 | 2025-07-28 | 63310 | Sweet Relish 10 oz | Back | Mid-Mitten Grocers Co-op | Y | Claim/NFP | FDA |   | 071934633107 | Tri-County Label | B-3604 | L-640 | 2025-09-19 |   |
| L-1244 | 2025-08-05 | 30120 | Garlic Dill Halves 1 gal | Wrap | Old Poletown |   | UPC/code | FDA |   | 074216301206 | Huron Label &amp; Tape | W-3345 | L-1240 | 2025-09-16 | date code box moved |
| L-1245 | 2025-08-05 | 30120 | Garlic Dill Halves 1 gal | Case | Old Poletown |   | UPC/code | FDA |   | 074216301206 | Rouge Corrugated | C-3352 | L-1072 | 2025-09-11 | date code box moved |
| L-1246 | 2025-08-15 | 20410 | Coney Chili Sauce 10 oz | Case | Coney Depot |   | UPC/code | USDA | No MSG | 074216204101 | Rouge Corrugated | C-3114 | L-831 | 2025-08-29 |   |
| L-1247 | 2025-08-15 | 20520 | All-Natural Beef Franks 10 oz | Film | Gratiot |   | UPC/code | USDA | Natural | 074216205207 | Downriver Flexo | M-3212 | L-1238 | 2025-08-28 | date code box moved |
| L-1248 | 2025-08-15 | 20520 | All-Natural Beef Franks 10 oz | Sleeve | Gratiot |   | UPC/code | USDA | Natural | 074216205207 | Saginaw Ctn | S-3219 | L-1239 | 2025-09-29 |   |
| L-1249 | 2025-08-21 | 64410 | Bread &amp; Butter Pickles 16 oz | back | Savoy Street Market | Y | Correction | FDA |   | 088120644106 | Huron L&amp;T | B-3646 | L-874 | 2025-10-17 | net wt type size |
| L-1250 | 2025-08-28 | 20545 | Smoked Kielbasa, Garlic 14 oz | Film | Gratiot |   | Formula, Claim/NFP | USDA | Gluten free | 074216205450 | Downriver Flexo | M-3254 | L-1232 | 2025-09-29 | sodium down, new NFP |
| L-1251 | 2025-09-05 | 40210 | Yellow Mustard 14 oz | Front | Motor Row |   | UPC/code | FDA | Gluten free | 074216402101 | Huron Label &amp; Tape | F-3401 | L-876 | 2025-09-30 |   |

… (91 more rows in the original file)

## Ledgerstone\_8.2\_Ch14\_Configuration\_Import.pdf

[Open the file](inputs/Ledgerstone_8.2_Ch14_Configuration_Import.pdf) · PDF, 13 KB

```
--- page 1 of 4 ---
Ledgerstone Document Manager 8.2
Administrator Reference
Configuration import
14-1
Chapter 14. Configuration import
One document type, with its entry form, lists, workflow, access, notices and views, can be loaded from a single Excel
workbook. Open Admin console > Document types > Import. Exporting a live document type produces a workbook in
the same layout.
14.1 The workbook
The workbook has ten sheets. Keep the sheet names, the column headings and their order. Data starts in row 2. Leave
a cell empty when a setting does not apply. The import is all or nothing: if one row fails, nothing is loaded and the error
report names the sheet and row. A few rules hold on every sheet:
•  Codes you create use capital letters, digits and underscores, with no spaces. Field codes run to 16 characters and
all other codes to 12.
•  Groups must already exist and be active. The import does not create groups.
•  Where a cell takes several codes, separate them with semicolons.
•  Yes/no settings take Y or an empty cell. All day counts are business days, Monday to Friday.
14.2 DocType
Column
What goes in it
TypeCode
Short code for the document type.
TypeName /
Description
Shown in the New menu.
Library
Code of the library the records live in.
NumberMask
{TYPE} is the type code. {SEQ:n} is a running number padded to n digits.
SeqStart
First running number to issue.
TitleFormula
Builds the record title from fields. Join with &. List fields give their display text.
WorkflowCode
Name for the workflow on the States and Transitions sheets.
RetentionCode
Retention schedule code. The clock starts when a record enters an End state.
DefaultView
View that opens first for everyone.
14.3 Fields
Each row is one field on the entry form. The form shows sections in the order they first appear, and fields by Seq.
Column
What goes in it
Seq / FieldCode / Label
Order, code, and the wording on the form.
Type
Text, LongText, Number, Date, YesNo (values Y and N), Picklist, MultiPick, DocLink (a link to another
record), or File (an attachment kept with the record).
Length
Text fields only. Maximum characters.
ListCode
For Picklist and MultiPick, the list. For DocLink, the document type it links to.
Section
Heading the field sits under.
Required
Y if the field must be filled before a record can leave its Start state.
RequiredWhen
Expression. The field is required on leaving the Start state when it is true.
ShowWhen
Expression. The field is hidden when it is false. A hidden field is never required.
Default
Starting value.
Formula
Makes the field calculated. Nobody can type in it, and it is worked out again at every save.
Validation /
ValidationMsg
Expression that must be true when the field is filled, and the message shown when it is not.

--- page 2 of 4 ---
Ledgerstone Document Manager 8.2
Administrator Reference
Configuration import
14-2
Column
What goes in it
Indexed
Y if the field is to be searched on or used in a view.
HelpText
Shown under the field. Up to 150 characters.
A field that is only filled later in the workflow should not be Required here. Put it in RequiredFields on the transition that
needs it (14.7).
14.4 Picklists
Column
What goes in it
ListCode / ListName
Code and name, repeated on every row of the list.
Scope
Local (this document type only) or Shared.
Value / Display
Stored code, and the wording people see.
Sort
Display order.
Active
Y to offer the value on the form. N keeps it valid for records that already carry it, and for bulk loads, but
stops people picking it.
A Shared list that is already in the system can be named in the Fields sheet without being listed again. If its rows are
included, they replace the list for every document type that uses it.
14.5 States
Column
What goes in it
Seq / StateCode /
StateName
Order, code and name.
StateType
Start: where records are created; exactly one. Review: one or more people approve or reject in parallel.
Work: one group acts by using a transition. Published: shown in general search to anyone with View.
End: no way out.
ReviewClose
Review states only. FIRSTREJECT closes the review at the first rejection and withdraws the other tasks.
ALL waits for every task to be answered.
ReviewRestart
Review states only. When a record comes back for another round, REJECTED sends tasks only to those
who rejected it. ALL sends them to everyone whose task applies.
ContentLock
Y to stop the content file being replaced in this state, whatever the Access sheet says.
Description
One line shown to users when they point at the state.
A record cannot leave the Start state without a content file.
14.6 Tasks
Tasks put work in people's inboxes and run the clock. They can be used in Review and Work states. In a Review state
each task is answered Approve or Reject, and Reject always asks for a comment. In a Work state the task closes when
somebody uses a transition out of the state.
Column
What goes in it
StateCode / TaskCode /
TaskName
State the task belongs to, its code and its name.
AssignTo
One group. Any one member can complete the task.
TaskWhen
Expression, tested as the record enters the state. Empty means always. At least one task must apply
each time a record enters a Review state.
DueDays
Days allowed.
RemindBefore
Days before the due date to send one reminder.
EscalateAfter /
EscalateTo
Days past due before the escalation mail goes out, and the group it goes to. Only the group's lead
receives it.

--- page 3 of 4 ---
Ledgerstone Document Manager 8.2
Administrator Reference
Configuration import
14-3
Column
What goes in it
Instructions
Shown at the top of the task.
Assignment, reminder and escalation mail is sent from this sheet automatically. It needs no row on the Notices sheet.
14.7 Transitions
Column
What goes in it
Seq
Identifies the row. Auto transitions are tested in this order and the first one that is true is taken.
FromState / Action /
ToState
Where from, the wording on the button, and where to.
Trigger
User (somebody presses the button) or Auto (taken by the system when a review closes).
ByGroup
Group allowed to press the button. Empty for Auto.
When
Expression. The button is hidden, or the Auto row skipped, when it is false.
RequiredFields
Fields that must be filled before the button works.
CommentReq
Y to ask for a comment.
ESign
Y to ask for the user's password and stamp an electronic signature.
Effects
What else happens. Separate several with semicolons. See below.
Effect
Result
PUBLISH
Gives the record its next whole version number (1.0, 2.0). Versions in the Start state count up by 0.1.
SUPERSEDE(field)
Moves the record linked in that field to SUPERSEDED. Does nothing if the field is empty.
CLEAR(field; field)
Empties the named fields. Earlier values stay in the audit trail.
Field values otherwise stay with the record wherever it moves. Every state except an End state needs a way out. A User
transition out of a Review state withdraws any tasks still open. The Auto rows leaving a Review state must between
them cover every possible result, or records will stick there.
14.8 Access
One row per state and group. No row means no access: the record does not show in search, views or links. A person in
several groups has the rights of all of them added together.
Column
What goes in it
StateCode /
GroupCode
The state and the group.
View
Open the record and see the file on screen.
Download
Save or print the file.
Comment
Add comments. Needed by any group that has a task or a button that asks for one.
EditFields
Change field values.
EditContent
Check out and replace the file.
Delete
Delete the record.
FieldLimit
With EditFields, the only fields the group may change. Empty means all.
RowWhen
Expression. The row only counts for records where it is true.
A group with a task or a button in a state needs at least View there.

--- page 4 of 4 ---
Ledgerstone Document Manager 8.2
Administrator Reference
Configuration import
14-4
14.9 Notices
Column
What goes in it
NoticeCode
Code for the notice.
Event
ENTER (a record arrives in a state, by any route) or ACTION (one particular transition is used).
Ref
For ENTER, the state code. For ACTION, the Seq of the transition.
When
Expression. Empty means always.
ToGroup
One group. Everyone in it gets the mail.
Subject / Body
Text. {DOCNO}, {TITLE}, {STATE}, {COMMENT}, {LINK} and any field code in braces are filled in.
14.10 Views
Column
What goes in it
ViewCode / ViewName
Code, and the name in the side menu.
Groups
Groups that see the view in their menu. Empty means everyone. A view never shows a record the person
cannot View.
Filter
Expression.
Columns
Fields in order, left to right.
SortBy / GroupBy
One field each. Add DESC after the field to sort from high to low.
Everyone already has a built-in My Tasks inbox.
14.11 ChangeLog
Not read by the import. Use it for dates, names and notes about the configuration.
14.12 Expressions
Write
Meaning
FIELD = 'VALUE'   FIELD <> 'VALUE'
Compare with a list value or text. >, <, >= and <= work on numbers and dates.
AND   OR   NOT   ( )
Combine tests.
HASANY(FIELD,'A','B')
True if a Picklist or MultiPick field holds any of the values. Always use this with
MultiPick.
EMPTY(FIELD)   NOTEMPTY(FIELD)
Tests whether a field is filled.
IF(test,'A','B')
Gives A when the test is true, otherwise B. For formulas.
TODAY()
Today's date.
UPCOK(FIELD)
True for a 12-digit UPC-A with a correct check digit.
REVIEW = 'APPROVED'   REVIEW =
'REJECTED'
Result of a closed review. REJECTED if any task was rejected. Only on Auto
transitions.
These system fields can be used in expressions, columns and sorting: DOCNO, TITLE, STATE, VERSION,
DAYSINSTATE, CREATED, AUTHOR. Use list values, not display text. For example:
NOT (MICRO='Y' AND HASANY(CHGKIND,'COR'))
```

## PKG-014\_Routing\_Slip\_L-1306.pdf

[Open the file](inputs/PKG-014_Routing_Slip_L-1306.pdf) · PDF, 5 KB

```
GRATIOT PROVISION CO.
Label Approval Routing Slip
PKG-014  Rev F  (03/2021)
Staple proof behind this slip. Return to Packaging.
1. LABEL
Label no.
L-1306
Date received
4/17/26
Packaging contact
Malia Hart
Item no.
20415
Item description
Coney Chili Sauce 15 oz
Net weight or count
15 oz (425 g)
UPC
074216204156
Brand (or customer if private label)
Coney Depot
Product specification no.
SPEC-00187
Component
Front
Back
Wrap
Lid
Sleeve
Film
Case
Whose label
Our brand
Private label
2. CHANGE
Type of change (tick all that apply)
New
Formula
Claim/NFP
Graphics
Die/material
UPC/code
Correction
Reason for change
Salt cut in the formula. New nutrition facts panel, 590 mg down to 480 mg.
Old label being replaced
L-845
Target in-plant date
5/29/26
What to do with old label stock
Use up
Sticker over
Destroy by date
Destroy by
6/8/26
Has the allergen statement changed?
No
3. PRODUCT AND PRINTING
Agency
USDA
FDA
Claims on label
No MSG
Allergens on label
Wheat, soy
Printer
Huron Label
Die no.
W-3121
Plate charge
$ 340
Fax proof to printer? Y/N
N
4. SIGN-OFF (every department, in this order)
Department
Signed
Yasmin Sanders
Date
4/22/26
R&D
Department
Signed
Minh Boyd
Date
4/27/26
Regulatory
Department
Signed
Robert Bennett
Date
4/28/26
Purchasing
Department
Signed
Wayne Andrews
Date
5/5/26
Operations
Department
Signed
Stephen Mitchell
Date
5/8/26
Sales
Department
Signed
Ravi Russell
Date
5/14/26
QA final
5. IF NEEDED
Customer approved by (private label)
Date
USDA approval no.
Date
First-run date
6/1/26
5 working days on Wayne's desk, he was in Toledo. MH
```

## SPEC\_config\_export\_2026-10-14.xlsx

[Open the file](inputs/SPEC_config_export_2026-10-14.xlsx) · Excel workbook, 16 KB

**Sheet: DocType**

| TypeCode | TypeName | Description | Library | NumberMask | SeqStart | TitleFormula | WorkflowCode | RetentionCode | DefaultView |
|---|---|---|---|---|---|---|---|---|---|
| SPEC | Product specification | Formula, finished-product limits and pack details for one item | QUAL | {TYPE}-{SEQ:5} | 1 | ITEMNO &amp; ' ' &amp; ITEMDESC | WF\_SPEC | QA-02 | SPEC\_INUSE |

**Sheet: Fields**

| Seq | FieldCode | Label | Type | Length | ListCode | Section | Required | RequiredWhen | ShowWhen | Default | Formula | Validation | ValidationMsg | Indexed | HelpText |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | ITEMNO | Item number | Text | 5 |   | Identification | Y |   |   |   |   |   |   | Y | Five digits, from the item master. |
| 20 | ITEMDESC | Item description | Text | 80 |   | Identification | Y |   |   |   |   |   |   | Y |   |
| 30 | PRODFAM | Product family | Picklist |   | PRODFAM | Identification | Y |   |   |   |   |   |   | Y |   |
| 40 | NETWT | Net weight or count | Text | 20 |   | Identification | Y |   |   |   |   |   |   |   | As it will read on the label, for example 15 oz (425 g). |
| 50 | JURISD | Agency | Picklist |   | JURISD | Product | Y |   |   |   |   |   |   | Y | USDA for anything with 2% or more cooked meat or poultry. If unsure, ask Regulatory. |
| 60 | ALLERGENS | Allergens in product | MultiPick |   | ALLERGEN | Product | Y |   |   |   |   |   |   | Y | Pick None if there are none. Do not leave blank. |
| 70 | SHELFLIFE | Shelf life (days) | Number |   |   | Product | Y |   |   |   |   | SHELFLIFE &gt; 0 | Shelf life must be more than zero. |   |   |
| 90 | CHGKIND | Kind of change | Picklist |   | SPECCHG | Change | Y |   |   |   |   |   |   | Y |   |
| 95 | REPLACES | Replaces | DocLink |   | SPEC | Change |   | NOT CHGKIND='NEW' | NOT CHGKIND='NEW' |   |   |   |   | Y | Link the specification this one takes over from. |
| 100 | CHGREASON | Reason for change | LongText |   |   | Change | Y |   |   |   |   |   |   |   | What is different and why, in a sentence or two. |
| 110 | MICRO | New micro limits | YesNo |   |   | Change | Y |   |   | N |   |   |   |   | Yes sends the specification to the QA lab as well. |
| 120 | EFFDATE | Effective date | Date |   |   | Release |   |   | STATE='SIGNOFF' OR STATE='INUSE' OR STATE='SUPERSEDED' |   |   |   |   | Y |   |

**Sheet: Picklists**

| ListCode | ListName | Scope | Value | Display | Sort | Active |
|---|---|---|---|---|---|---|
| ALLERGEN | Allergens | Shared | MILK | Milk | 10 | Y |
| ALLERGEN | Allergens | Shared | EGG | Egg | 20 | Y |
| ALLERGEN | Allergens | Shared | FISH | Fish | 30 | Y |
| ALLERGEN | Allergens | Shared | SHELLFISH | Crustacean shellfish | 40 | Y |
| ALLERGEN | Allergens | Shared | TREENUT | Tree nuts | 50 | Y |
| ALLERGEN | Allergens | Shared | PEANUT | Peanuts | 60 | Y |
| ALLERGEN | Allergens | Shared | WHEAT | Wheat | 70 | Y |
| ALLERGEN | Allergens | Shared | SOY | Soy | 80 | Y |
| ALLERGEN | Allergens | Shared | SESAME | Sesame | 90 | Y |
| ALLERGEN | Allergens | Shared | NONE | None | 100 | Y |
| JURISD | Agency | Shared | USDA | USDA | 10 | Y |
| JURISD | Agency | Shared | FDA | FDA | 20 | Y |
| PRODFAM | Product family | Local | CHILI | Coney and chili sauces | 10 | Y |
| PRODFAM | Product family | Local | SAUSAGE | Franks and sausage | 20 | Y |
| PRODFAM | Product family | Local | PICKLE | Pickles and relish | 30 | Y |
| PRODFAM | Product family | Local | MUSTARD | Mustards and condiments | 40 | Y |
| PRODFAM | Product family | Local | SOUP | Soups (dropped 2024) | 50 | N |
| SPECCHG | Kind of specification change | Local | NEW | New item | 10 | Y |
| SPECCHG | Kind of specification change | Local | FRM | Formula change | 20 | Y |
| SPECCHG | Kind of specification change | Local | PROC | Process change | 30 | Y |
| SPECCHG | Kind of specification change | Local | COR | Correction | 40 | Y |

**Sheet: States**

| Seq | StateCode | StateName | StateType | ReviewClose | ReviewRestart | ContentLock | Description |
|---|---|---|---|---|---|---|---|
| 10 | DRAFT | Draft | Start |   |   |   | R&amp;D is writing or correcting the specification. |
| 20 | INREVIEW | In review | Review | FIRSTREJECT | REJECTED | Y | Reviewers check the specification at the same time. |
| 30 | SIGNOFF | Final sign-off | Work |   |   | Y | QA final approver signs. |
| 40 | INUSE | In use | Published |   |   | Y | The specification the plant makes to. |
| 50 | SUPERSEDED | Superseded | End |   |   | Y | Replaced by a later specification, or item discontinued. |
| 60 | CANCELLED | Cancelled | End |   |   | Y | Dropped before it was approved. |

**Sheet: Tasks**

| StateCode | TaskCode | TaskName | AssignTo | TaskWhen | DueDays | RemindBefore | EscalateAfter | EscalateTo | Instructions |
|---|---|---|---|---|---|---|---|---|---|
| INREVIEW | REV\_REG | Regulatory review | QAR-REG |   | 3 | 1 | 2 | RND-REV | Check agency, allergens and ingredient statement. |
| INREVIEW | REV\_OPS | Production review | OPS-SUP | HASANY(CHGKIND,'NEW','PROC') | 3 | 1 | 2 | RND-REV | Can the line run it as written? |
| INREVIEW | REV\_LAB | QA lab review | QAR-LAB | MICRO='Y' | 5 | 1 | 2 | RND-REV | Check micro limits and sampling plan. |
| SIGNOFF | SIGN\_QA | QA final sign-off | QAR-APPR |   | 2 | 1 | 2 | RND-REV | Set the effective date, then sign or return. |

**Sheet: Transitions**

| Seq | FromState | Action | ToState | Trigger | ByGroup | When | RequiredFields | CommentReq | ESign | Effects |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | DRAFT | Submit for review | INREVIEW | User | RND-REV |   |   |   |   |   |
| 20 | DRAFT | Cancel | CANCELLED | User | RND-REV |   |   | Y |   |   |
| 30 | INREVIEW | Returned by reviewer | DRAFT | Auto |   | REVIEW='REJECTED' |   |   |   |   |
| 40 | INREVIEW | Reviews complete | SIGNOFF | Auto |   | REVIEW='APPROVED' |   |   |   |   |
| 50 | SIGNOFF | Approve | INUSE | User | QAR-APPR |   | EFFDATE |   | Y | PUBLISH; SUPERSEDE(REPLACES) |
| 60 | SIGNOFF | Return to R&amp;D | DRAFT | User | QAR-APPR |   |   | Y |   | CLEAR(EFFDATE) |
| 70 | INUSE | Retire | SUPERSEDED | User | RND-REV |   |   | Y |   |   |

**Sheet: Access**

| StateCode | GroupCode | View | Download | Comment | EditFields | EditContent | Delete | FieldLimit | RowWhen |
|---|---|---|---|---|---|---|---|---|---|
| DRAFT | RND-REV | Y | Y | Y | Y | Y |   |   |   |
| DRAFT | DMS-ADM | Y | Y |   | Y |   | Y |   |   |
| INREVIEW | RND-REV | Y | Y |   |   |   |   |   |   |
| INREVIEW | QAR-REG | Y |   | Y |   |   |   |   |   |
| INREVIEW | OPS-SUP | Y |   | Y |   |   |   |   |   |
| INREVIEW | QAR-LAB | Y |   | Y |   |   |   |   |   |
| INREVIEW | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| SIGNOFF | RND-REV | Y | Y |   |   |   |   |   |   |
| SIGNOFF | QAR-APPR | Y |   | Y | Y |   |   | EFFDATE |   |
| SIGNOFF | QAR-REG | Y |   |   |   |   |   |   |   |
| SIGNOFF | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| INUSE | RND-REV | Y | Y | Y |   |   |   |   |   |
| INUSE | QAR-REG | Y | Y |   |   |   |   |   |   |
| INUSE | QAR-APPR | Y | Y |   |   |   |   |   |   |
| INUSE | QAR-LAB | Y | Y |   |   |   |   |   |   |
| INUSE | OPS-SUP | Y |   |   |   |   |   |   |   |
| INUSE | OPS-FLOOR | Y |   |   |   |   |   |   |   |
| INUSE | PKG-EDIT | Y |   |   |   |   |   |   |   |
| INUSE | AUDIT-RO | Y |   |   |   |   |   |   |   |
| INUSE | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| SUPERSEDED | RND-REV | Y | Y |   |   |   |   |   |   |
| SUPERSEDED | QAR-REG | Y | Y |   |   |   |   |   |   |
| SUPERSEDED | QAR-APPR | Y | Y |   |   |   |   |   |   |
| SUPERSEDED | AUDIT-RO | Y |   |   |   |   |   |   |   |
| SUPERSEDED | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| CANCELLED | RND-REV | Y |   |   |   |   |   |   |   |
| CANCELLED | DMS-ADM | Y | Y |   | Y |   |   |   |   |

**Sheet: Notices**

| NoticeCode | Event | Ref | When | ToGroup | Subject | Body |
|---|---|---|---|---|---|---|
| SPEC\_RET1 | ACTION | 30 |   | RND-REV | \[SPEC\] {DOCNO} returned by a reviewer | {TITLE} is back in Draft. Comment: {COMMENT}<br>{LINK} |
| SPEC\_RET2 | ACTION | 60 |   | RND-REV | \[SPEC\] {DOCNO} returned at sign-off | {TITLE} is back in Draft. Comment: {COMMENT}<br>{LINK} |
| SPEC\_LIVE | ENTER | INUSE |   | OPS-SUP | \[SPEC\] {DOCNO} in use from {EFFDATE} | {TITLE} is now the specification to run to.<br>{LINK} |
| SPEC\_LIVEPKG | ENTER | INUSE | HASANY(CHGKIND,'NEW','FRM') | PKG-EDIT | \[SPEC\] {DOCNO} check labels | {TITLE} is in use and is a new item or a new formula. Check whether the label has to change.<br>{LINK} |

**Sheet: Views**

| ViewCode | ViewName | Groups | Filter | Columns | SortBy | GroupBy |
|---|---|---|---|---|---|---|
| SPEC\_INUSE | Specifications in use |   | STATE='INUSE' | ITEMNO; ITEMDESC; PRODFAM; EFFDATE | ITEMNO |   |
| SPEC\_OPEN | Specifications in progress | RND-REV; QAR-REG; QAR-APPR | STATE='DRAFT' OR STATE='INREVIEW' OR STATE='SIGNOFF' | DOCNO; ITEMNO; ITEMDESC; CHGKIND; DAYSINSTATE | DAYSINSTATE DESC | STATE |

**Sheet: ChangeLog**

| Date | ChangedBy | Sheet | Note |
|---|---|---|---|
| 2025-02-24 | Liam Carter | All | First import. Process owner Yasmin Sanders, map signed 2025-02-21. |
| 2025-06-09 | Liam Carter | Tasks | Added QA lab review when micro limits are new (request from Ravi Russell). |
| 2026-03-16 | Tammy Perez | Notices | Added SPEC\_LIVEPKG so Packaging hears about formula changes. |
