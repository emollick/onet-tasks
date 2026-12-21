# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LBL\_config\_import.xlsx

[Open the file](output/LBL_config_import.xlsx) · Excel workbook, 27 KB

**Sheet: DocType**

| TypeCode | TypeName | Description | Library | NumberMask | SeqStart | TitleFormula | WorkflowCode | RetentionCode | DefaultView |
|---|---|---|---|---|---|---|---|---|---|
| LBL | Label artwork | Artwork, review and approval for one label: one item, one component, one revision | PACK | {TYPE}-{SEQ:5} | 2001 | ITEMNO &amp; ' ' &amp; ITEMDESC &amp; ' - ' &amp; COMPONENT | WF\_LBL | PKG-03 | LBL\_INUSE |

**Sheet: Fields**

| Seq | FieldCode | Label | Type | Length | ListCode | Section | Required | RequiredWhen | ShowWhen | Default | Formula | Validation | ValidationMsg | Indexed | HelpText |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | ITEMNO | Item number | Text | 5 |   | Identification | Y |   |   |   |   |   |   | Y | Five digits, from the item master. |
| 20 | ITEMDESC | Item description | Text | 80 |   | Identification | Y |   |   |   |   |   |   | Y |   |
| 30 | COMPONENT | Component | Picklist |   | COMPONENT | Identification | Y |   |   |   |   |   |   | Y | One record per component. A front and a back are two records. Shippers go under Case. |
| 40 | NETWT | Net weight or count | Text | 20 |   | Identification | Y |   |   |   |   |   |   |   | As it will read on the label, for example 15 oz (425 g). |
| 50 | UPC | UPC | Text | 12 |   | Identification | Y |   |   |   |   | UPCOK(UPC) | This UPC is not right. Key all 12 digits again; the last one is a check digit. | Y | All 12 digits, no spaces or dashes, including the small first and last ones. |
| 60 | OWNER | Whose label | Picklist |   | LBLOWNER | Identification | Y |   |   |   |   | NOT (OWNER='PRIVATE' AND NOTEMPTY(BRAND)) AND NOT (OWNER='OWN' AND NOTEMPTY(CUSTOMER)) | Switch back, clear the brand or customer you picked, then change this. | Y | Decides whether you pick a brand or a customer next, and whether the customer has to approve. |
| 70 | BRAND | Brand | Picklist |   | BRAND | Identification |   | OWNER='OWN' | OWNER='OWN' |   |   |   |   | Y |   |
| 80 | CUSTOMER | Customer | Picklist |   | CUSTOMER | Identification |   | OWNER='PRIVATE' | OWNER='PRIVATE' |   |   |   |   | Y |   |
| 90 | SPECREF | Product specification | DocLink |   | SPEC | Identification | Y |   |   |   |   |   |   | Y | Link the specification for this item. It has to be in use before you can find it. |
| 100 | CHGTYPE | Type of change | MultiPick |   | LBLCHG | Change | Y |   |   |   |   |   |   | Y | Tick all that apply. This decides who reviews the label. |
| 110 | CHGREASON | Reason for change | LongText |   |   | Change | Y |   |   |   |   |   |   |   | What is different and why, in a sentence or two. |
| 120 | REPLACES | Replaces | DocLink |   | LBL | Change |   | EMPTY(OLDLNO) AND NOT HASANY(CHGTYPE,'NEW') | NOT HASANY(CHGTYPE,'NEW') |   |   |   |   | Y | Link the label this one takes over from. If it is only in the old log, leave this empty and use the next box. |
| 130 | OLDLNO | Old L-number replaced | Text | 10 |   | Change |   | EMPTY(REPLACES) AND NOT HASANY(CHGTYPE,'NEW') | NOT HASANY(CHGTYPE,'NEW') |   |   |   |   | Y | Only if the old label is not in Ledgerstone yet. Type it as in the label log, for example L-1306. |
| 140 | ALLERGCHG | Allergen statement changed | YesNo |   |   | Change |   | NOT HASANY(CHGTYPE,'NEW') | NOT HASANY(CHGTYPE,'NEW') |   |   |   |   |   | Compare with the label being replaced. If Yes, the old stock cannot be used up. |
| 150 | OLDSTOCK | Old label stock | Picklist |   | OLDSTOCK | Change |   | NOT HASANY(CHGTYPE,'NEW') | NOT HASANY(CHGTYPE,'NEW') |   |   | NOT (OLDSTOCK='USEUP' AND ALLERGCHG='Y') | The allergen statement changed, so the old stock cannot be used up. Pick sticker over or destroy. | Y | What happens to the labels we still have of the old one. |
| 160 | DESTROYBY | Destroy by | Date |   |   | Change |   | OLDSTOCK='DESTROY' AND NOT HASANY(CHGTYPE,'NEW') | OLDSTOCK='DESTROY' AND NOT HASANY(CHGTYPE,'NEW') |   |   |   |   |   | Last day for the old stock to be gone. Purchasing and the supervisors are sent this date. |
| 170 | TARGETDATE | Target in-plant date | Date |   |   | Change | Y |   |   |   |   |   |   | Y | When the new labels need to be in the plant. |
| 180 | JURISD | Agency | Picklist |   | JURISD | Product and printing | Y |   |   |   |   |   |   | Y | USDA for anything with 2% or more cooked meat or poultry. If unsure, ask Regulatory. |
| 190 | CLAIMS | Claims on label | MultiPick |   | CLAIMS | Product and printing | Y |   |   |   |   | NOT (HASANY(CLAIMS,'NONE') AND HASANY(CLAIMS,'NATURAL','RWA','GRASSFED','GLUTENFREE','NOMSG','KOSHER')) | No claims cannot be ticked together with a claim. | Y | Tick every claim on the artwork. If there are none, tick No claims. Do not leave blank. |
| 200 | ALLERGENS | Allergens in product | MultiPick |   | ALLERGEN | Product and printing | Y |   |   |   |   |   |   | Y | As declared on the label. Pick None if there are none. Do not leave blank. |
| 210 | PRINTER | Printer | Picklist |   | PRINTER | Product and printing | Y |   |   |   |   |   |   | Y |   |
| 220 | DIENO | Die number | Text | 10 |   | Product and printing |   | HASANY(CHGTYPE,'NEW','DIE') |   |   |   |   |   | Y | For example W-3121. Must be filled for a new item or a die or material change. |
| 230 | USDAREQ | USDA approval needed | YesNo |   |   | Product and printing |   |   |   |   | IF(JURISD='USDA' AND HASANY(CLAIMS,'NATURAL','RWA','GRASSFED') AND HASANY(CHGTYPE,'NEW','FRM','CLAIM'),'Y','N') |   |   |   | The system works this out from the agency, the claims and the type of change. |
| 240 | CUSTAPPBY | Customer approved by | Text | 80 |   | Customer approval |   |   | OWNER='PRIVATE' AND (STATE='WITHCUST' OR STATE='ATUSDA' OR STATE='SIGNOFF' OR STATE='APPROVED' OR STATE='INUSE' OR STATE='SUPERSEDED') |   |   |   |   |   | Name of the person at the customer who signed the approval. |
| 250 | CUSTAPPDT | Customer approval date | Date |   |   | Customer approval |   |   | OWNER='PRIVATE' AND (STATE='WITHCUST' OR STATE='ATUSDA' OR STATE='SIGNOFF' OR STATE='APPROVED' OR STATE='INUSE' OR STATE='SUPERSEDED') |   |   | CUSTAPPDT &lt;= TODAY() | The approval date cannot be in the future. |   | Date on the signed approval. |
| 260 | CUSTAPPFILE | Signed customer approval | File |   |   | Customer approval |   |   | OWNER='PRIVATE' AND (STATE='WITHCUST' OR STATE='ATUSDA' OR STATE='SIGNOFF' OR STATE='APPROVED' OR STATE='INUSE' OR STATE='SUPERSEDED') |   |   |   |   |   | Attach the signed page from the customer. |
| 270 | USDANO | USDA approval number | Text | 20 |   | USDA approval |   |   | USDAREQ='Y' AND (STATE='ATUSDA' OR STATE='SIGNOFF' OR STATE='APPROVED' OR STATE='INUSE' OR STATE='SUPERSEDED') |   |   |   |   | Y | As given on the USDA approval. |
| 280 | USDADT | USDA approval date | Date |   |   | USDA approval |   |   | USDAREQ='Y' AND (STATE='ATUSDA' OR STATE='SIGNOFF' OR STATE='APPROVED' OR STATE='INUSE' OR STATE='SUPERSEDED') |   |   | USDADT &lt;= TODAY() | The approval date cannot be in the future. |   |   |
| 290 | FIRSTRUN | First-run date | Date |   |   | First run |   |   | STATE='APPROVED' OR STATE='INUSE' OR STATE='SUPERSEDED' |   |   | FIRSTRUN &lt;= TODAY() | Enter the date of the first run once it has happened, not a planned date. | Y | The day the new label first ran on the line. |

**Sheet: Picklists**

| ListCode | ListName | Scope | Value | Display | Sort | Active |
|---|---|---|---|---|---|---|
| COMPONENT | Label component | Local | FRONT | Front | 10 | Y |
| COMPONENT | Label component | Local | BACK | Back | 20 | Y |
| COMPONENT | Label component | Local | WRAP | Wrap | 30 | Y |
| COMPONENT | Label component | Local | LID | Lid | 40 | Y |
| COMPONENT | Label component | Local | SLEEVE | Sleeve | 50 | Y |
| COMPONENT | Label component | Local | FILM | Film | 60 | Y |
| COMPONENT | Label component | Local | CASE | Case | 70 | Y |
| LBLOWNER | Whose label | Local | OWN | Our brand | 10 | Y |
| LBLOWNER | Whose label | Local | PRIVATE | Private label | 20 | Y |
| BRAND | Our brands | Local | CONEYDEPOT | Coney Depot | 10 | Y |
| BRAND | Our brands | Local | GRATIOT | Gratiot | 20 | Y |
| BRAND | Our brands | Local | MOTORROW | Motor Row | 30 | Y |
| BRAND | Our brands | Local | OLDPOLETOWN | Old Poletown | 40 | Y |
| CUSTOMER | Private-label customers | Local | HARVESTROW | Harvest Row | 10 | N |
| CUSTOMER | Private-label customers | Local | LAKESHORE | Lakeshore Fresh Markets | 20 | Y |
| CUSTOMER | Private-label customers | Local | MIDMITTEN | Mid-Mitten Grocers Co-op | 30 | Y |
| CUSTOMER | Private-label customers | Local | PENOBSCOT | Penobscot Foodservice | 40 | Y |
| CUSTOMER | Private-label customers | Local | SAVOY | Savoy Street Market | 50 | Y |
| LBLCHG | Type of label change | Local | NEW | New item | 10 | Y |
| LBLCHG | Type of label change | Local | FRM | Formula | 20 | Y |
| LBLCHG | Type of label change | Local | CLAIM | Claim or nutrition facts | 30 | Y |
| LBLCHG | Type of label change | Local | GRAPHICS | Graphics | 40 | Y |
| LBLCHG | Type of label change | Local | DIE | Die or material | 50 | Y |
| LBLCHG | Type of label change | Local | UPC | UPC or code date | 60 | Y |
| LBLCHG | Type of label change | Local | COR | Correction | 70 | Y |
| OLDSTOCK | What happens to old stock | Local | USEUP | Use up | 10 | Y |
| OLDSTOCK | What happens to old stock | Local | STICKER | Sticker over | 20 | Y |
| OLDSTOCK | What happens to old stock | Local | DESTROY | Destroy by date | 30 | Y |
| CLAIMS | Label claims | Local | NATURAL | Natural | 10 | Y |
| CLAIMS | Label claims | Local | RWA | Raised without antibiotics | 20 | Y |
| CLAIMS | Label claims | Local | GRASSFED | Grass fed | 30 | Y |
| CLAIMS | Label claims | Local | GLUTENFREE | Gluten free | 40 | Y |
| CLAIMS | Label claims | Local | NOMSG | No MSG | 50 | Y |
| CLAIMS | Label claims | Local | KOSHER | Kosher | 60 | Y |
| CLAIMS | Label claims | Local | NONE | No claims | 70 | Y |
| PRINTER | Label printers | Local | DOWNRIVER | Downriver Flexo | 10 | Y |
| PRINTER | Label printers | Local | HURON | Huron Label &amp; Tape | 20 | Y |
| PRINTER | Label printers | Local | ROUGE | Rouge Corrugated | 30 | Y |
| PRINTER | Label printers | Local | SAGINAW | Saginaw Carton | 40 | Y |
| PRINTER | Label printers | Local | TRICOUNTY | Tri-County Label | 50 | N |

**Sheet: States**

| Seq | StateCode | StateName | StateType | ReviewClose | ReviewRestart | ContentLock | Description |
|---|---|---|---|---|---|---|---|
| 10 | DRAFT | Draft | Start |   |   |   | Packaging is filling in the form or correcting the artwork. |
| 20 | INREVIEW | In review | Review | ALL | ALL | Y | Everyone with something to check is reviewing at the same time. |
| 30 | WITHCUST | With customer | Work |   |   | Y | Private label only. The proof is with the customer for a signed approval. |
| 40 | ATUSDA | At USDA | Work |   |   | Y | Regulatory has the label with USDA for approval. |
| 50 | SIGNOFF | Final sign-off | Work |   |   | Y | A QA final approver approves the label for print or returns it. |
| 60 | APPROVED | Approved for print | Work |   |   | Y | At the printer or waiting for its first run. The old label is still running. |
| 70 | INUSE | In use | Published |   |   | Y | The label the plant runs now. |
| 80 | SUPERSEDED | Superseded | End |   |   | Y | Replaced by a later label, or item dropped. Do not order or run. |
| 90 | CANCELLED | Cancelled | End |   |   | Y | Dropped by Packaging before it was approved. |

**Sheet: Tasks**

| StateCode | TaskCode | TaskName | AssignTo | TaskWhen | DueDays | RemindBefore | EscalateAfter | EscalateTo | Instructions |
|---|---|---|---|---|---|---|---|---|---|
| INREVIEW | REV\_RND | R&amp;D review | RND-REV | HASANY(CHGTYPE,'NEW','FRM','CLAIM') | 3 | 1 | 2 | PKG-EDIT | Check the ingredients, nutrition facts and claims against the formula. If you reject, say what has to change. |
| INREVIEW | REV\_REG | Regulatory review | QAR-REG |   | 3 | 1 | 2 | PKG-EDIT | Check the agency, claims, allergens, net weight and required wording. If you reject, say what has to change. |
| INREVIEW | REV\_PUR | Purchasing review | PUR-STD | HASANY(CHGTYPE,'NEW','DIE') | 2 | 1 | 2 | PKG-EDIT | Check the printer, die and material. If you reject, say what has to change. |
| INREVIEW | REV\_OPS | Operations review | OPS-SUP | HASANY(CHGTYPE,'NEW','DIE','UPC') | 2 | 1 | 2 | PKG-EDIT | Will it run on the line? Check the die, material, UPC and code date box. If you reject, say what has to change. |
| INREVIEW | REV\_BRAND | Brand sales review | SAL-BRAND | OWNER='OWN' AND HASANY(CHGTYPE,'NEW','CLAIM','GRAPHICS') | 2 | 1 | 2 | PKG-EDIT | Check the artwork and claims are right for the brand. If you reject, say what has to change. |
| WITHCUST | CUST\_APPR | Get customer approval | SAL-KEY |   | 10 | 5 | 1 | SAL-KEY | Send the proof to the customer. When the signed page is back, enter who approved it and the date, attach the page, and record the approval. If they want changes, send it back to Draft. |
| ATUSDA | USDA\_APPR | Get USDA approval | QAR-REG |   | 15 | 1 | 2 | QAR-APPR | Submit the label to USDA. When it is approved, enter the approval number and date and record the approval. If USDA sends it back, return it to Draft. |
| SIGNOFF | SIGN\_QA | QA final sign-off | QAR-APPR |   | 2 | 1 | 2 | PKG-EDIT | Check that every approval is there, then approve for print with your password, or return it with a comment. |

**Sheet: Transitions**

| Seq | FromState | Action | ToState | Trigger | ByGroup | When | RequiredFields | CommentReq | ESign | Effects |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | DRAFT | Submit for review | INREVIEW | User | PKG-EDIT | HASANY(CHGTYPE,'NEW') |   |   |   | CLEAR(REPLACES; OLDLNO; ALLERGCHG; OLDSTOCK; DESTROYBY) |
| 20 | DRAFT | Submit for review | INREVIEW | User | PKG-EDIT | NOT HASANY(CHGTYPE,'NEW') |   |   |   |   |
| 30 | DRAFT | Cancel | CANCELLED | User | PKG-EDIT |   |   | Y |   |   |
| 40 | INREVIEW | Pull back to Draft | DRAFT | User | PKG-EDIT |   |   | Y |   | CLEAR(CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE; USDANO; USDADT; FIRSTRUN) |
| 50 | INREVIEW | Returned by reviewer | DRAFT | Auto |   | REVIEW='REJECTED' |   |   |   | CLEAR(CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE; USDANO; USDADT; FIRSTRUN) |
| 60 | INREVIEW | Reviews complete, to customer | WITHCUST | Auto |   | REVIEW='APPROVED' AND OWNER='PRIVATE' |   |   |   |   |
| 70 | INREVIEW | Reviews complete, to USDA | ATUSDA | Auto |   | REVIEW='APPROVED' AND OWNER&lt;&gt;'PRIVATE' AND USDAREQ='Y' |   |   |   |   |
| 80 | INREVIEW | Reviews complete, to sign-off | SIGNOFF | Auto |   | REVIEW='APPROVED' |   |   |   |   |
| 90 | WITHCUST | Record customer approval | ATUSDA | User | SAL-KEY | USDAREQ='Y' | CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE |   |   |   |
| 100 | WITHCUST | Record customer approval | SIGNOFF | User | SAL-KEY | USDAREQ&lt;&gt;'Y' | CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE |   |   |   |
| 110 | WITHCUST | Customer wants changes | DRAFT | User | SAL-KEY |   |   | Y |   | CLEAR(CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE; USDANO; USDADT; FIRSTRUN) |
| 120 | ATUSDA | Record USDA approval | SIGNOFF | User | QAR-REG |   | USDANO; USDADT |   |   |   |
| 130 | ATUSDA | USDA sent it back | DRAFT | User | QAR-REG |   |   | Y |   | CLEAR(CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE; USDANO; USDADT; FIRSTRUN) |
| 140 | SIGNOFF | Approve for print | APPROVED | User | QAR-APPR |   |   |   | Y | PUBLISH |
| 150 | SIGNOFF | Return to Packaging | DRAFT | User | QAR-APPR |   |   | Y |   | CLEAR(CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE; USDANO; USDADT; FIRSTRUN) |
| 160 | APPROVED | Put in use | INUSE | User | OPS-SUP |   | FIRSTRUN |   |   | SUPERSEDE(REPLACES) |
| 170 | APPROVED | Pull back to Draft | DRAFT | User | QAR-REG |   |   | Y |   | CLEAR(CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE; USDANO; USDADT; FIRSTRUN) |
| 180 | INUSE | Retire | SUPERSEDED | User | PKG-EDIT |   |   | Y |   |   |

**Sheet: Access**

| StateCode | GroupCode | View | Download | Comment | EditFields | EditContent | Delete | FieldLimit | RowWhen |
|---|---|---|---|---|---|---|---|---|---|
| DRAFT | PKG-EDIT | Y | Y | Y | Y | Y |   |   |   |
| DRAFT | DMS-ADM | Y | Y |   | Y |   | Y |   |   |
| INREVIEW | PKG-EDIT | Y | Y | Y |   |   |   |   |   |
| INREVIEW | RND-REV | Y |   | Y |   |   |   |   |   |
| INREVIEW | QAR-REG | Y |   | Y |   |   |   |   |   |
| INREVIEW | QAR-APPR | Y |   |   |   |   |   |   |   |
| INREVIEW | PUR-STD | Y |   | Y |   |   |   |   |   |
| INREVIEW | OPS-SUP | Y |   | Y |   |   |   |   |   |
| INREVIEW | SAL-BRAND | Y |   | Y |   |   |   |   | OWNER='OWN' |
| INREVIEW | SAL-KEY | Y |   |   |   |   |   |   | OWNER='PRIVATE' |
| INREVIEW | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| WITHCUST | PKG-EDIT | Y | Y |   |   |   |   |   |   |
| WITHCUST | RND-REV | Y |   |   |   |   |   |   |   |
| WITHCUST | QAR-REG | Y |   |   |   |   |   |   |   |
| WITHCUST | QAR-APPR | Y |   |   |   |   |   |   |   |
| WITHCUST | PUR-STD | Y |   |   |   |   |   |   |   |
| WITHCUST | OPS-SUP | Y |   |   |   |   |   |   |   |
| WITHCUST | SAL-KEY | Y | Y | Y | Y |   |   | CUSTAPPBY; CUSTAPPDT; CUSTAPPFILE | OWNER='PRIVATE' |
| WITHCUST | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| ATUSDA | PKG-EDIT | Y | Y |   |   |   |   |   |   |
| ATUSDA | RND-REV | Y |   |   |   |   |   |   |   |
| ATUSDA | QAR-REG | Y | Y | Y | Y |   |   | USDANO; USDADT |   |
| ATUSDA | QAR-APPR | Y |   |   |   |   |   |   |   |
| ATUSDA | PUR-STD | Y |   |   |   |   |   |   |   |
| ATUSDA | OPS-SUP | Y |   |   |   |   |   |   |   |
| ATUSDA | SAL-BRAND | Y |   |   |   |   |   |   | OWNER='OWN' |
| ATUSDA | SAL-KEY | Y |   |   |   |   |   |   | OWNER='PRIVATE' |
| ATUSDA | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| SIGNOFF | PKG-EDIT | Y | Y |   |   |   |   |   |   |
| SIGNOFF | RND-REV | Y |   |   |   |   |   |   |   |
| SIGNOFF | QAR-REG | Y |   |   |   |   |   |   |   |
| SIGNOFF | QAR-APPR | Y |   | Y |   |   |   |   |   |
| SIGNOFF | PUR-STD | Y |   |   |   |   |   |   |   |
| SIGNOFF | OPS-SUP | Y |   |   |   |   |   |   |   |
| SIGNOFF | SAL-BRAND | Y |   |   |   |   |   |   | OWNER='OWN' |
| SIGNOFF | SAL-KEY | Y |   |   |   |   |   |   | OWNER='PRIVATE' |
| SIGNOFF | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| APPROVED | PKG-EDIT | Y | Y |   |   |   |   |   |   |
| APPROVED | RND-REV | Y | Y |   |   |   |   |   |   |
| APPROVED | QAR-REG | Y | Y | Y |   |   |   |   |   |
| APPROVED | QAR-APPR | Y | Y |   |   |   |   |   |   |
| APPROVED | PUR-STD | Y | Y |   |   |   |   |   |   |
| APPROVED | OPS-SUP | Y | Y |   | Y |   |   | FIRSTRUN |   |
| APPROVED | SAL-BRAND | Y | Y |   |   |   |   |   | OWNER='OWN' |
| APPROVED | SAL-KEY | Y | Y |   |   |   |   |   | OWNER='PRIVATE' |
| APPROVED | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| INUSE | PKG-EDIT | Y | Y | Y |   |   |   |   |   |
| INUSE | RND-REV | Y | Y |   |   |   |   |   |   |
| INUSE | QAR-REG | Y | Y |   |   |   |   |   |   |
| INUSE | QAR-APPR | Y | Y |   |   |   |   |   |   |
| INUSE | PUR-STD | Y | Y |   |   |   |   |   |   |
| INUSE | OPS-SUP | Y | Y |   |   |   |   |   |   |
| INUSE | SAL-BRAND | Y | Y |   |   |   |   |   | OWNER='OWN' |
| INUSE | SAL-KEY | Y | Y |   |   |   |   |   | OWNER='PRIVATE' |
| INUSE | SAL-ALL | Y | Y |   |   |   |   |   | OWNER='OWN' |
| INUSE | OPS-FLOOR | Y |   |   |   |   |   |   |   |
| INUSE | AUDIT-RO | Y |   |   |   |   |   |   |   |
| INUSE | DMS-ADM | Y | Y |   | Y |   |   |   |   |
| SUPERSEDED | PKG-EDIT | Y | Y |   |   |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Notices**

| NoticeCode | Event | Ref | When | ToGroup | Subject | Body |
|---|---|---|---|---|---|---|
| LBL\_RET\_REV | ACTION | 50 |   | PKG-EDIT | \[LBL\] {DOCNO} returned from review | {TITLE} is back in Draft.<br>Comment: {COMMENT}<br>Correct it and submit it again.<br>{LINK} |
| LBL\_RET\_CUST | ACTION | 110 |   | PKG-EDIT | \[LBL\] {DOCNO} customer wants changes | {TITLE} is back in Draft.<br>Comment: {COMMENT}<br>Correct it and submit it again.<br>{LINK} |
| LBL\_RET\_USDA | ACTION | 130 |   | PKG-EDIT | \[LBL\] {DOCNO} sent back by USDA | {TITLE} is back in Draft.<br>Comment: {COMMENT}<br>Correct it and submit it again.<br>{LINK} |
| LBL\_RET\_QA | ACTION | 150 |   | PKG-EDIT | \[LBL\] {DOCNO} returned at final sign-off | {TITLE} is back in Draft.<br>Comment: {COMMENT}<br>Correct it and submit it again.<br>{LINK} |
| LBL\_PULL\_PKG | ACTION | 170 |   | PKG-EDIT | \[LBL\] {DOCNO} pulled back after approval | {TITLE} was pulled back by Regulatory and is in Draft.<br>Comment: {COMMENT}<br>Correct it and submit it again.<br>{LINK} |
| LBL\_PULL\_PUR | ACTION | 170 |   | PUR-STD | \[LBL\] {DOCNO} pulled back - stop the printer | {TITLE} is no longer approved. Tell the printer to stop now. Comment: {COMMENT}<br>You cannot open it again until it has been resubmitted.<br>{LINK} |
| LBL\_PRT\_PUR | ACTION | 140 |   | PUR-STD | \[LBL\] {DOCNO} approved for print | {TITLE} is approved. Download the file and send it to the printer.<br>Target in-plant date: {TARGETDATE}<br>{LINK} |
| LBL\_PRT\_OPS | ACTION | 140 |   | OPS-SUP | \[LBL\] {DOCNO} approved for print | {TITLE} is coming, target in-plant date {TARGETDATE}. Keep running the old label for now.<br>On the first run, enter the first-run date and put this one in use.<br>{LINK} |
| LBL\_PRT\_KEY | ACTION | 140 | OWNER='PRIVATE' | SAL-KEY | \[LBL\] {DOCNO} approved for print | {TITLE} for {CUSTOMER} is approved for print and going to the printer.<br>Nothing to do. You can now download the final file.<br>{LINK} |
| LBL\_USE\_PKG | ACTION | 160 |   | PKG-EDIT | \[LBL\] {DOCNO} in use | {TITLE} went in use on {FIRSTRUN}. Nothing to do in Ledgerstone.<br>Old L-number to mark as replaced in the label log, if any: {OLDLNO}<br>{LINK} |
| LBL\_DES\_PUR | ACTION | 160 | OLDSTOCK='DESTROY' | PUR-STD | \[LBL\] {DOCNO} in use - destroy old stock by {DESTROYBY} | {TITLE} is in use. Do not reorder the old label: {REPLACES} {OLDLNO}.<br>The old stock is to be destroyed by {DESTROYBY}.<br>{LINK} |
| LBL\_DES\_OPS | ACTION | 160 | OLDSTOCK='DESTROY' | OPS-SUP | \[LBL\] {DOCNO} in use - destroy old stock by {DESTROYBY} | {TITLE} is in use. Stop running the old label: {REPLACES} {OLDLNO}.<br>Destroy the stock in the plant by {DESTROYBY}.<br>{LINK} |

**Sheet: Views**

| ViewCode | ViewName | Groups | Filter | Columns | SortBy | GroupBy |
|---|---|---|---|---|---|---|
| LBL\_INUSE | Labels in use |   | STATE='INUSE' | ITEMNO; ITEMDESC; COMPONENT; UPC; FIRSTRUN | ITEMNO |   |
| LBL\_WHERE | Where is everything | PKG-EDIT | STATE='DRAFT' OR STATE='INREVIEW' OR STATE='WITHCUST' OR STATE='ATUSDA' OR STATE='SIGNOFF' | ITEMNO; ITEMDESC; COMPONENT; BRAND; CUSTOMER; TARGETDATE; DAYSINSTATE | DAYSINSTATE DESC | STATE |
| LBL\_NOTRUN | Approved, not run yet | PUR-STD; OPS-SUP | STATE='APPROVED' | ITEMNO; ITEMDESC; COMPONENT; PRINTER; TARGETDATE | TARGETDATE |   |
| LBL\_CUST | Out with customers | SAL-KEY | STATE='WITHCUST' | CUSTOMER; ITEMNO; ITEMDESC; COMPONENT; DAYSINSTATE | DAYSINSTATE DESC |   |
| LBL\_USDA | At USDA | QAR-REG | STATE='ATUSDA' | ITEMNO; ITEMDESC; CLAIMS; DAYSINSTATE; TARGETDATE | DAYSINSTATE DESC |   |

**Sheet: ChangeLog**

| Date | ChangedBy | Sheet | Note |
|---|---|---|---|
| 2026-10-15 | Liam Carter | All | First build, from the session notes of 2026-10-13. Process owner Malia Hart. Workflow map version 1 goes to her on 2026-10-22; do not import until it is signed. Map signed: \_\_\_\_ |
| 2026-10-15 | Liam Carter | Fields | CHECK: Product specification is required, as on the slip. Packaging can only see specifications that are In use, so a label cannot be submitted before its specification is in use. To relax this, clear Required on SPECREF. |
| 2026-10-15 | Liam Carter | Fields | Same code, label, type and length as SPEC: ITEMNO, ITEMDESC, NETWT, JURISD, ALLERGENS, REPLACES, CHGREASON. The slip says "Allergens on label"; the SPEC label is kept, as the standard asks. CHGTYPE is a new code because SPEC CHGKIND takes one value only. |
| 2026-10-15 | Liam Carter | Fields | A new item is not asked what it replaces, about old stock, or whether the allergen statement changed (nothing to compare with). |
| 2026-10-15 | Liam Carter | Fields | Small checks added: No claims cannot go with a claim; customer, USDA and first-run dates cannot be in the future; the brand or customer must be cleared before switching between our brand and private label, so no customer name is left on an own-brand record. |
| 2026-10-15 | Liam Carter | Fields | USDA approval needed is calculated. If Minh changes which claims or changes go to USDA, change the USDAREQ formula. A claim added to the list later also goes into the CLAIMS validation. |
| 2026-10-15 | Liam Carter | Fields | Left off as agreed: plate charge and fax proof. Label number, date received and packaging contact are the system fields DOCNO, CREATED and AUTHOR. |
| 2026-10-15 | Liam Carter | Picklists | ALLERGEN and JURISD are shared lists already in the system. They are named in Fields and not listed here, because listing them would replace them for SPEC too. |
| 2026-10-15 | Liam Carter | Picklists | Log spellings for the January load. Back: BK, back. Front: FRT. Wrap: wrap, Wraparound. Film: Printed film. Lid: Lid / cap. Case: case, Shipper. Coney Depot: Coney Dpt. Old Poletown: Old Poletwn. Lakeshore Fresh Markets: Lakeshore. Mid-Mitten Grocers Co-op: Mid-Mitten, Mid Mitten Co-op. Savoy … |
| 2026-10-15 | Liam Carter | Picklists | Log spellings, printers. Huron Label &amp; Tape: Huron L&amp;T, HURON LBL &amp; TAPE, Huron Label. Downriver Flexo: DR Flexo, Downriver Flexo Inc. Rouge Corrugated: Rouge Corr. Saginaw Carton: Saginaw Ctn. Tri-County Label: Tri County Label. Tri-County Label and Harvest Row are Active N. |
| 2026-10-15 | Liam Carter | States | Three states added to the standard names: With customer, At USDA and Approved for print. In each one a different group acts and download rights change. |
| 2026-10-15 | Liam Carter | Tasks | Reminder and escalation follow the standard (1 day before, 2 days after, to Malia) except: customer, reminder with 5 days left and Stephen told 1 day after; USDA, Ravi told 2 days after (QAR-APPR is used because he is its lead; the lead of QAR-REG is Minh). |
| 2026-10-15 | Liam Carter | Tasks | No task in Approved for print. The notes give no time limit, and the supervisors already get the approved-for-print mail and the Approved, not run yet view. |
| 2026-10-15 | Liam Carter | Transitions | Submit for review is two rows so that a label changed to New item in Draft drops any old-label link and stock answers. Without this, the wrong label could be superseded. Users see one button. |
| 2026-10-15 | Liam Carter | Transitions | The version number is issued at Approve for print (SPEC does it at In use), so the file the printer gets is already 1.0. A label pulled back and approved again becomes 2.0. |
| 2026-10-15 | Liam Carter | Transitions | The old label is superseded at first run only, and only if it is linked in Replaces. If only an L-number was typed, nothing moves in Ledgerstone. The January load should turn those L-numbers into links first, so no replaced label is loaded as In use. |
| 2026-10-15 | Liam Carter | Transitions | All six ways back to Draft clear the customer, USDA and first-run fields. Earlier values and files stay in the audit trail. |
| 2026-10-15 | Liam Carter | Transitions | If an item is dropped between approval and first run, Regulatory pulls the label back and Packaging cancels it. The notes give Packaging no button at that stage. |
| 2026-10-15 | Liam Carter | Access | DMS-ADM has its standard rights in every state, including Draft and Cancelled, which the notes keep for Packaging only, and including download before approval. |
| 2026-10-15 | Liam Carter | Access | CHECK: AUDIT-RO sees In use and Superseded as the standard and the notes say. That includes private label, and the group also covers customer auditors, so one customer's auditor could see another customer's labels. To stop that, put OWNER='OWN' in RowWhen on the two AUDIT-RO rows. |
| 2026-10-15 | Liam Carter | Access | SAL-BRAND has no row in With customer: only private label goes there. |
| 2026-10-15 | Liam Carter | Notices | All notices are tied to a transition (ACTION), not to arriving in a state, so loading old labels in January sends no mail. If a Transitions Seq changes, change the Ref here. Packaging is not mailed about its own pull-back. |
| 2026-10-15 | Liam Carter | Notices | After a pull-back, Purchasing can no longer open the label, so that mail carries what they need in the text. |

## LBL\_workflow\_map\_v1.pdf

[Open the file](output/LBL_workflow_map_v1.pdf) · PDF, 39 KB

```
Label artwork: the path of a label through Ledgerstone
Follow the solid blue arrows forward. The dashed red lines are the ways back to Draft. Days are working days.
Document type: Label artwork
Workflow map version: 1
Date: October 15, 2026
Draft
Packaging fills in the
form, attaches the proof
and submits it.
Time: no limit
In review
Only the teams with
something to check (table
below), all at the same
time.
Time: 3 days for R&D and
Regulatory, 2 days for the
others
With customer
Stephen’s private-label
team sends the proof,
then records who
approved it, the date and
the signed page.
Time: 10 days
At USDA
Regulatory submits it
and records the
approval number and
date.
Time: 15 days
Final sign-off
A QA final approver
approves it for print with
an electronic signature,
or returns it.
Time: 2 days
Private
label?
Goes to
USDA?
Yes
Yes
All
say yes
No, it is our brand: no customer step
No: straight to final sign-off
Approved for print
Purchasing sends the file to the printer. On the
first run, a production supervisor enters the
first-run date and puts it in use. The old label
runs until then.
Time: no limit, until the first run
In use
The label the plant runs. Packaging
can retire it if the item is dropped,
with a comment.
Time: until it is replaced or retired
Superseded
Final stage. Nobody
orders or runs it. Kept
for 5 years.
Cancelled
Final stage. Only
Packaging sees it.
First run,
date entered
This moves the old
label to Superseded
A new label
takes over, or
it is retired
Approved
Cancelled, with a
comment
Someone says no: goes back once all have
answered
Packaging pulls it back itself, at any time
The customer wants changes
USDA sends it back
QA returns it
Regulatory pulls it back
before the first run
Every way back asks for a comment, and the label starts over: everyone who applies
reviews it again, and the customer and USDA steps are repeated. The old approval details
are cleared.
Who is asked to review
Type of change
R&D
Regulatory
Purchasing
Operations
Brand sales*
New item
Formula
Claim or nutrition facts
Graphics
Die or material
UPC or code date
Correction
If several types are ticked, every team with a mark for any of them is asked. Any one person in a team can
answer for it.
* Our brands only. On private label, the customer’s approval does this job.
When does a label go to USDA?
The system works it out. All three have to be true:
1. It is a USDA item.
2. It claims Natural, Raised without antibiotics or Grass fed.
3. The change is a new item, a formula change, or a claim or nutrition facts change.
Reminders, and who is told if it runs late
Reviews and final sign-off: reminder 1 day before it is due. Malia is told when it is 2 days
late.
Customer: reminder when 5 days are left. Stephen is told when it is 1 day late.
USDA: reminder 1 day before it is due. Ravi is told when it is 2 days late.
Process owner approval
Malia Hart, Packaging & Artwork
I approve this workflow for Label artwork, version 1.
Signature
Date
```
