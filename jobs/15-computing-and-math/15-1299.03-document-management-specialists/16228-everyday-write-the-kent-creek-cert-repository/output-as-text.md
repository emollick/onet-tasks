# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## S-26-17 Rev A Kent Creek cert repository spec.docx

[Open the file](output/S-26-17%20Rev%20A%20Kent%20Creek%20cert%20repository%20spec.docx) · Word document, 180 KB

Functional and technical specification

| **Client**      | Kent Creek Fastener Supply, Loves Park   |
|-----------------|------------------------------------------|
| **Spec no.**    | S-26-17, Rev A                           |
| **SRI job no.** | 26-118                                   |
| **Platform**    | Fileholt Cloud 7.4, Professional edition |
| **Prepared by** |                                          |
| **Status**      | Draft for client review                  |

| **Rev** | **Date**          | **By** | **What changed**               |
|---------|-------------------|--------|--------------------------------|
| A       | December 11, 2026 |        | First issue, for client review |

**Where to look.** Sections 1 to 3, 6 to 10 and 14 describe how the shop will work and are the ones to read closely before signing. Sections 4, 5, 11, 12 and 13 hold the settings, imports and counts for the build, as do 7.5 and 7.6. Table 38 lists points we settled ourselves; please confirm or correct each one.

Functional requirements are numbered FR, technical ones TR. Names in capitals, such as LOT_STATUS, are Fileholt IDs and are to be typed exactly as shown.

#### 1. Purpose and scope

Every lot Kent Creek receives comes with paper that proves what it is. This system will hold that paper by lot number, show whether the lot has been released and by whom, and let sales send a customer a complete cert packet while the customer is on the phone.

**In scope**

- Scanning and indexing of packing slips, C of Cs, mill certs, heat treat certs, plating certs, incoming inspection reports and NCRs for every lot received from Monday, February 1, 2027.

- Review and release of each lot by the quality manager, with holds, reminders and a lasting record.

- Searching, customer cert packets, and a copy of each packet sent.

- Two one-way imports from BinLine: lots received and lots shipped, with history back to January 2015.

- Loading the scans now on \\KCFS-SRV2\Certs: 19,232 files as of November 30, 2026, plus what is added up to January 29, 2027.

- Retention and yearly disposal review.

**Out of scope**

- Scanning the 14 drawers of paper from before March 2022 as a project. Single lots are scanned when somebody needs them (FR-8).

- Anything else on the server: purchase orders, drawings, customer contracts.

- Any change to BinLine, and any update of BinLine from Fileholt.

- Safety data sheets found on the cert share. They stay behind.

- Test plan and user instructions, which follow the build.

#### 2. How it works today

About 85 lots arrive a month. Kwame receives each one in BinLine, which assigns the lot number and prints a traveller with the lot barcode. He or TL then scans every sheet as its own file, types the file name by hand, and types a row in the index spreadsheet: about 4 minutes a lot. The type codes are whatever was typed, so a C of C can be COC, C OF C, COFC or CONF. Quality scans the inspection report later, from a shared PC.

Jorge looks at the paper when he gets to it and nothing records that he did, so sales asks him out loud. When a customer wants certs, Lars or one of the others opens the year folder, opens each file, prints them to one PDF and emails it. That takes 10 to 25 minutes, more if the customer gives only a PO number, because somebody must first find the lot in BinLine. NCRs and packing slips showing Kent Creek’s cost sit in the same share as everything else.

Four things follow for the design: file by lot, take from BinLine whatever BinLine already knows, put a release step between the paper and sales, and build the packet from the customer’s order.

#### 3. Users and roles

**FR-1** The system has 12 named users in eight roles. Each person has one role. Everyone who signs in counts as a named user, including Duane. Sinnissippi’s support account does not count.

**Table 1.** Roles and people. Total 12.

| **Role in Fileholt** | **People**                   | **No.** | **Main work in Fileholt**                                              | **Entra group**         |
|----------------------|------------------------------|---------|------------------------------------------------------------------------|-------------------------|
| Receiving            | Kwame Wallace, TL            | 2       | Scan and index vendor paper                                            | Fileholt-Receiving      |
| Quality Tech         | DH                           | 1       | Scan inspection reports and NCRs, replace bad scans, sort out old ones | Fileholt-QualityTech    |
| Quality Manager      | Jorge Reid                   | 1       | Review, release, hold, remove a bad scan                               | Fileholt-QualityManager |
| Sales                | Lars Pierce and three others | 4       | Find certs, send packets                                               | Fileholt-Sales          |
| Buyer                | Buyer                        | 1       | Chase missing and wrong paper                                          | Fileholt-Buyer          |
| Accounting           | Accounting                   | 1       | Look at packing slips                                                  | Fileholt-Accounting     |
| General Manager      | Albert Barnes                | 1       | Stand in for Jorge, approve disposal, place disposal stops             | Fileholt-GM             |
| System Admin         | Duane Fuller                 | 1       | Settings and users, no access to certs                                 | Fileholt-Admin          |

#### 4. Repository structure

**TR-1** Build one cabinet, ID CERTS, label “Certs”. It holds one folder template, ID LOT, label “Lot”. Every lot gets its own folder, and so does every split.

**TR-2** The key field is LOT_NO. Input pattern: **^(K\[0-9\]{2}-\[0-9\]{5}\|\[0-9\]{6})\[A-Z\]?\$** This accepts K26-00612, older six-digit lots such as 118402, and a split letter on either.

**TR-3** PARENT_LOT is set as the parent link. K26-00587A is a folder of its own that points to K26-00587. BinLine never splits a split, so the one level Fileholt allows is enough.

**TR-4** Folders are created for every new BinLine receipt row, not when the first document arrives. Otherwise a lot with no paper at all would never show as missing.

**Table 2.** Document classes in cabinet CERTS

| **Class ID** | **Label**         | **What it is**                                                             |
|--------------|-------------------|----------------------------------------------------------------------------|
| PS           | Packing slip      | Vendor’s or processor’s slip that came with the receipt                    |
| COC          | C of C            | Manufacturer’s certificate of conformance                                  |
| MTR          | Mill cert         | Mill test report: chemistry and mechanicals for the heat                   |
| HTC          | Heat treat cert   | When the part, or the split, calls for it                                  |
| PLC          | Plating cert      | Plating or coating, when the part or the split calls for it                |
| IIR          | Inspection report | Kent Creek Form Q-07, one or two pages                                     |
| NCR          | NCR               | Nonconformance report                                                      |
| PKT          | Sent packet       | Copy of what a customer was sent. Filed by the system                      |
| UNC          | Unclassified      | Old scans with type MISC or no type. Conversion only, nobody can add to it |

**TR-5** The cabinet’s Unfiled tray holds documents whose lot is not known. Only Quality Tech and Quality Manager can open it.

#### 5. Index fields

“BinLine” as a source means the value comes from the receipt file (Table 25) and is read-only on screen. “Rule” means a rule in Table 18 sets it, also read-only. “Roll-up” is worked out from the shipment rows. “Keyed” means a person types it. “System” means Fileholt fills it when the packet is filed. “Conversion” means only the old-scan load fills it.

##### 5.1 Lot folder (template LOT)

**Table 3.** Folder fields. 29 of the 30 Fileholt allows. “Filled” means always filled.

| **Field ID** | **Label**                   | **Type and length**        | **Filled** | **Source**      | **Check or values**                                                                                                |
|--------------|-----------------------------|----------------------------|------------|-----------------|--------------------------------------------------------------------------------------------------------------------|
| LOT_NO       | Lot number                  | Text 10, upper case        | Yes        | BinLine         | Key, unique. Pattern in TR-2                                                                                       |
| PARENT_LOT   | Split from lot              | Text 10, parent link       | No         | BinLine         | Filled only on splits                                                                                              |
| PART_NO      | Part number                 | Text 25                    | Yes        | BinLine         |                                                                                                                    |
| PART_DESC    | Description                 | Text 40                    | Yes        | BinLine         |                                                                                                                    |
| VEND_NO      | Vendor number               | Text 6                     | Yes        | BinLine         |                                                                                                                    |
| VEND_NAME    | Vendor                      | Text 30                    | Yes        | BinLine         | On a split, the outside processor                                                                                  |
| MFR_NAME     | Manufacturer                | Text 30                    | No         | BinLine         | Empty when the vendor made it                                                                                      |
| PO_NO        | Our PO                      | Text 8                     | Yes        | BinLine         |                                                                                                                    |
| RCPT_NO      | Receiver number             | Text 8                     | Yes        | BinLine         |                                                                                                                    |
| RCPT_DATE    | Date received               | Date                       | Yes        | BinLine         | On a split, the date it came back                                                                                  |
| QTY_RCVD     | Quantity received           | Whole number 9             | Yes        | BinLine         |                                                                                                                    |
| UOM          | Unit                        | Text 2                     | Yes        | BinLine         | EA, C, M or LB                                                                                                     |
| HEAT_NO      | Heat number(s)              | Multi-text, 4 values of 60 | No         | BinLine         | Split on semicolon                                                                                                 |
| COO          | Country of origin           | Text 2                     | No         | BinLine         |                                                                                                                    |
| MTR_REQ      | Mill cert needed            | Yes/No                     | Yes        | BinLine         | Always N on a split                                                                                                |
| HT_REQ       | Heat treat cert needed      | Yes/No                     | Yes        | BinLine         |                                                                                                                    |
| COAT_REQ     | Plating cert needed         | Yes/No                     | Yes        | BinLine         |                                                                                                                    |
| BL_STATUS    | BinLine status              | Text 1                     | Yes        | BinLine         | A, H or C                                                                                                          |
| LAST_SHIP    | Last shipped                | Date                       | No         | Roll-up of SHIP | Latest SHIP_DATE, this lot and its splits                                                                          |
| RESTR_SHIPS  | Aerospace shipments         | Whole number 6             | No         | Roll-up of SHIP | Count where CUST_NO is 10442 or 10617, this lot and its splits                                                     |
| RET_GROUP    | Keep for                    | Pick list                  | Yes        | Rule            | 10 years; 30 years                                                                                                 |
| LOT_STATUS   | Status                      | Pick list                  | Yes        | Rule            | Not Scanned; Awaiting Paper; In Review; Hold; Released; Voided                                                     |
| HOLD_REASON  | Hold reason                 | Pick list                  | No         | Rule            | Wrong heat or lot; Illegible; Missing page or value; Out of spec; Other; BinLine hold; Inspection reject; Open NCR |
| RELEASED_BY  | Last released by            | Text 60                    | No         | Rule            | Stamped by the Release button                                                                                      |
| RELEASED_AT  | Last released on            | Date and time              | No         | Rule            | Stamped by the Release button                                                                                      |
| PAPER_OK     | Needed paper complete       | Yes/No                     | Yes        | Rule            |                                                                                                                    |
| INSP_RESULT  | Inspection result           | Pick list                  | No         | Rule            | Accept; Reject. Copied from the inspection report                                                                  |
| NCR_OPEN     | Open NCR                    | Yes/No                     | Yes        | Rule            | Y while any NCR has no closed date                                                                                 |
| PRE_SYSTEM   | Old lot, paper check waived | Yes/No                     | Yes        | Rule            | Y for drawer lots and converted lots                                                                               |

One spare folder field is left, so any later addition has to be weighed. Field IDs cannot be changed once the first document is filed.

##### 5.2 Document fields by class

**Packing slip (PS)** has nothing to key. Everything accounting needs comes from the lot folder.

**Table 4.** C of C (COC)

| **Field ID** | **Label**              | **Type and length** | **Required** | **Source** | **Check** |
|--------------|------------------------|---------------------|--------------|------------|-----------|
| MFR_LOT      | Manufacturer’s lot no. | Text 40, upper case | Yes          | Keyed      |           |
| CERT_DATE    | Cert date              | Date                | Yes          | Keyed      |           |

**Table 5.** Mill cert (MTR)

| **Field ID** | **Label**           | **Type and length** | **Required** | **Source** | **Check**                                    |
|--------------|---------------------|---------------------|--------------|------------|----------------------------------------------|
| CERT_HEAT    | Heat number on cert | Text 60, upper case | Yes          | Keyed      | Warns if not one of the lot’s HEAT_NO values |
| CERT_DATE    | Cert date           | Date                | No           | Keyed      |                                              |

**Table 6.** Heat treat cert (HTC)

| **Field ID** | **Label**       | **Type and length** | **Required** | **Source** | **Check** |
|--------------|-----------------|---------------------|--------------|------------|-----------|
| PROCESSOR    | Heat treated by | Text 40             | No           | Keyed      |           |
| CERT_DATE    | Cert date       | Date                | No           | Keyed      |           |

**Table 7.** Plating cert (PLC)

| **Field ID** | **Label**    | **Type and length** | **Required** | **Source** | **Check**               |
|--------------|--------------|---------------------|--------------|------------|-------------------------|
| PROCESSOR    | Plated by    | Text 40             | No           | Keyed      |                         |
| PLATE_SPEC   | Spec on cert | Text 60             | No           | Keyed      | Example: F1941 Fe/Zn 5C |
| CERT_DATE    | Cert date    | Date                | No           | Keyed      |                         |

**Table 8.** Inspection report (IIR)

| **Field ID** | **Label**       | **Type and length** | **Required** | **Source** | **Check**      |
|--------------|-----------------|---------------------|--------------|------------|----------------|
| INSP_DATE    | Inspection date | Date                | Yes          | Keyed      |                |
| INSPECTOR    | Inspector       | Text 30             | Yes          | Keyed      |                |
| RESULT       | Result          | Pick list           | Yes          | Keyed      | Accept; Reject |

**Table 9.** NCR (NCR)

| **Field ID** | **Label**   | **Type and length** | **Required** | **Source** | **Check**                                   |
|--------------|-------------|---------------------|--------------|------------|---------------------------------------------|
| NCR_NO       | NCR number  | Text 7, upper case  | Yes          | Keyed      | Pattern ^N\[0-9\]{2}-\[0-9\]{3}\$ (N26-014) |
| DATE_OPENED  | Date opened | Date                | Yes          | Keyed      |                                             |
| DATE_CLOSED  | Date closed | Date                | No           | Keyed      | Empty means the NCR is open                 |

**Table 10.** Sent packet (PKT)

| **Field ID** | **Label**        | **Type and length** | **Required** | **Source** | **Check**                   |
|--------------|------------------|---------------------|--------------|------------|-----------------------------|
| SO_NO        | Our order number | Text 8              | No           | System     | Empty if started from a lot |
| SENT_TO      | Sent to          | Text 255            | Yes          | System     | Email address               |
| SENT_AT      | Sent on          | Date and time       | Yes          | System     |                             |
| SENT_BY      | Sent by          | Text 60             | Yes          | Rule       | User stamp                  |

**Table 11.** Old-scan fields, added to PS, COC, MTR, HTC, PLC, IIR, NCR and UNC. UNC has no others.

| **Field ID**  | **Label**           | **Type and length** | **Required** | **Source** | **Check** |
|---------------|---------------------|---------------------|--------------|------------|-----------|
| OLD_PATH      | Old file path       | Text 255            | No           | Conversion |           |
| OLD_LOT       | Lot as typed        | Text 20             | No           | Conversion |           |
| OLD_VENDOR    | Vendor in old index | Text 30             | No           | Conversion |           |
| OLD_SCAN_DATE | Old scan date       | Date                | No           | Conversion |           |

**TR-6** Set the old-scan fields up as keyed, not required, and last on the screen. The control file fills them. They stay empty on new scans. They are how the quality tech works out what an unfiled scan is.

#### 6. Capture

##### 6.1 At the dock

**FR-2** Kwame or TL scans the whole stack for a lot in one go. The traveller goes on top. Its barcode opens the lot. A laminated type card goes in front of each document and tells the system what comes next. Travellers and cards are dropped and not stored.

**FR-3** There are five laminated cards with Code 128 barcodes: DT-PS, DT-COC, DT-MTR, DT-HTC and DT-PLC. The cards are reused. Two mill certs in one stack, for two heats, need the mill cert card in front of each one, so each is filed and indexed by its own heat.

**FR-4** Several lots can go through in one batch. Each traveller starts the next lot.

**FR-5** After the scan the index screen asks only for what BinLine does not have (Section 5.2). A document cannot be filed until its required fields are filled. If the C of C does not show a manufacturer’s lot or a date, the sheet goes to quality.

**Table 12.** Lot K26-00612, if it had come in under the new system

| **Sheet**                                          | **Keyed at the station**                                     | **Filed as** |
|----------------------------------------------------|--------------------------------------------------------------|--------------|
| Traveller K26-00612                                | Nothing. Barcode opens the lot                               | Dropped      |
| Card DT-PS, then Tri-Rivers packing slip 114873    | Nothing                                                      | PS           |
| Card DT-COC, then Tri-Rivers C of C                | Manufacturer’s lot TR-26-1184, date 08/06/2026               | COC          |
| Card DT-MTR, then Calumet Bar & Rod test report    | Heat T60913, date 05/14/2026. Matches BinLine, so no warning | MTR          |
| Card DT-HTC, then Morgan Street Heat Treating cert | Morgan Street Heat Treating, 07/22/2026                      | HTC          |
| Card DT-PLC, then Keith Creek Plating cert         | Keith Creek Plating, ASTM F1941 Fe/Zn 5C, 07/30/2026         | PLC          |
| Later, at quality: inspection report               | 08/13/2026, DH, Accept                                       | IIR          |

##### 6.2 At quality

**FR-6** The quality tech scans an inspection report or NCR by itself at their own desk, picks the type, and keys the lot number or picks it from the list.

**FR-7** A better copy of something already on file goes in as a new version of that document. The earlier one stays behind it. Only the quality tech and Jorge can do this. PDFs the buyer gets by email go to the quality tech, who drags them in the same way.

**FR-8** When somebody needs a lot from the drawers, it is scanned the same way as new. If BinLine can reprint the traveller, use it. If not, scan each document singly and key the lot number. The lot goes straight to Jorge with no check for missing paper. This applies to lots received before March 1, 2022.

##### 6.3 When something does not match

**FR-9** BinLine sends new lots every 30 minutes, so paper is often scanned before Fileholt knows the lot. It waits in the station queue and files itself after the next import. If it is still waiting after 4 hours it is flagged and the quality tech and Receiving get an email. The usual cause is a wrong lot number or a voided receipt.

**FR-10** A barcode printed by a vendor can look like one of Kent Creek’s old six-digit lot numbers. Fileholt reads every page and would start a new lot there. (The slip for K26-00612 is numbered 114873. It has no barcode, but another vendor’s might.) That page and the rest of the stack then wait in the queue as an unknown lot, or land in an old one. It shows up because the right lot is reported as missing paper. Where a vendor’s paper does this, cover the barcode or scan that document singly.

##### 6.4 Scan settings

**Table 13.** Station setup

| **Setting**        | **Receiving station**                               | **Quality station**                          |
|--------------------|-----------------------------------------------------|----------------------------------------------|
| Scanner            | fi-7160, USB, TWAIN                                 | Second fi-7160 (from accounting), USB, TWAIN |
| Software           | Fileholt Capture on Windows 11                      | Fileholt Capture on Windows 11               |
| Resolution         | 300 dpi                                             | 300 dpi                                      |
| Sides              | Duplex, blank pages dropped                         | Duplex, blank pages dropped                  |
| Default cabinet    | CERTS                                               | CERTS                                        |
| Lot separator      | Barcode matching the LOT_NO pattern, page discarded | Same                                         |
| Document separator | Barcode with prefix DT-, page discarded             | Same                                         |
| Key not found      | Wait, retry after each import, flag at 4 hours      | Same                                         |

**Table 14.** Settings by class. Nothing is kept in color.

| **Class**          | **Image mode**  | **If the lot already has one** |
|--------------------|-----------------|--------------------------------|
| PS                 | Black and white | Add as another document        |
| COC, MTR, HTC, PLC | Gray            | Add as another document        |
| NCR                | Gray            | Add as another document        |
| IIR                | Gray            | Add as a new version           |
| PKT                | Not scanned     | Add as another document        |
| UNC                | Conversion only | Add as another document        |

**TR-7** Dock scans are added as another document, never as a new version, because a lot with three heats has three mill certs and Receiving has no right to replace anything. If better paper does come over the dock, Jorge removes the bad copy so it does not go out in a packet.

#### 7. Workflow

##### 7.1 Statuses

(picture: Status flow. A new receipt starts at Awaiting Paper, goes to In Review when the needed paper is there, and to Released when Jorge or Albert presses Release. In Review can go to Hold and back. A Released lot goes to Hold on BinLine H, inspection Reject or an open NCR. Old lots start at Not Scanned and go to In Review when drawer paper is scanned. Awaiting Paper can go to Voided.)

Figure 1. How a lot moves

**Table 15.** Lot statuses

| **Status**     | **What it means**                           | **Can sales see the certs?** |
|----------------|---------------------------------------------|------------------------------|
| Not Scanned    | Old lot. Its paper is in a drawer           | No, number and status only   |
| Awaiting Paper | Received, something needed is not in yet    | No, number and status only   |
| In Review      | Paper is all there, waiting for Jorge       | No, number and status only   |
| Hold           | Something is wrong. See the hold reason     | No, number and status only   |
| Released       | OK to ship                                  | Yes                          |
| Voided         | Receipt was cancelled after BinLine sent it | No, number and status only   |

##### 7.2 What has to be there

**Table 16.** Paper needed before a lot goes to Jorge

| **Paper**         | **Regular lot**     | **Split (K26-00587A)**            | **Drawer lot** |
|-------------------|---------------------|-----------------------------------|----------------|
| Packing slip      | Always              | Always, the processor’s           | Not checked    |
| C of C            | Always              | No, it is with the parent         | Not checked    |
| Mill cert         | When BinLine says Y | No, it is with the parent         | Not checked    |
| Heat treat cert   | When BinLine says Y | When that is what it went out for | Not checked    |
| Plating cert      | When BinLine says Y | When that is what it went out for | Not checked    |
| Inspection report | Always              | Always                            | Not checked    |

##### 7.3 Review and release

**FR-11** When the last needed paper is filed, the lot moves to In Review and appears in Jorge’s task list by itself.

**FR-12** Jorge opens the lot, looks at the paper, and presses Release or Hold. Release stamps his name, the date and the time on the lot. The stamp stays as long as the lot does. Hold asks for one of five reasons (wrong heat or lot, illegible, missing page or value, out of spec, other) and a comment.

**FR-13** The Release button stays off while any of these is true: needed paper is missing (except old lots), the inspection report says Reject, an NCR has no closed date, BinLine has the lot on H, or, for a split, the parent is not Released.

**FR-14** Only Jorge and Albert can release. Albert sees the same task from the start, so he can act whenever Jorge is out. The quality tech cannot release.

**FR-15** If a lot sits in review 2 working days, Jorge gets a reminder. At 4 working days Albert gets an email.

##### 7.4 Holds

**FR-16** When Jorge puts a lot on hold, or the inspection report says Reject, the buyer gets a task and an email naming the lot and the reason. When better paper is filed the buyer’s task closes and the lot goes back to Jorge. After a Reject that takes a new inspection report that says Accept. Jorge can also pull a lot he put on hold back to review himself.

**FR-17** Three things put a lot on Hold without anyone pressing a button, even if it was already released: inspection Reject, an NCR with no closed date, and H in BinLine. Sales loses sight of the certs at that moment. A BinLine H arrives with the next receipt file, so allow up to about 35 minutes, 6:00 am to 6:00 pm on weekdays.

**FR-18** Taking the H off in BinLine, closing the NCR or filing an inspection report that says Accept sends the lot back to In Review (or Awaiting Paper if something is missing). It never releases it. Taking a lot off H in BinLine is still done by hand in BinLine.

**FR-19** If paper is still missing 3 working days after the receipt date, the buyer gets an email listing what is missing. The quality tech is copied, because the missing item may be the inspection report. For K26-00612, received Tuesday, August 11, that would have been Friday, August 14.

##### 7.5 Tasks

**Table 17.** Tasks

| **Task**            | **Goes to**                                                | **Buttons**                                  | **Opens**                                               | **Closes**                                         |
|---------------------|------------------------------------------------------------|----------------------------------------------|---------------------------------------------------------|----------------------------------------------------|
| A. Review lot       | Quality Manager. Stand-in: General Manager, from the start | Release; Hold (reason and comment required)  | LOT_STATUS becomes In Review                            | A button is pressed, or status changes             |
| B. Get better paper | Buyer                                                      | None                                         | LOT_STATUS becomes Hold by the Hold button or by Reject | Status leaves Hold                                 |
| C. Lot on hold      | Quality Manager. Stand-in: General Manager, from the start | Back to review                               | LOT_STATUS becomes Hold, any reason                     | Button is pressed, or status leaves Hold           |
| D. Missing paper    | Buyer                                                      | Receipt voided in BinLine (comment required) | 3 working days in Awaiting Paper                        | Button is pressed, or status leaves Awaiting Paper |

**TR-8** Switch the Release button on only when all of these hold: BL_STATUS is not H; INSP_RESULT is not Reject; NCR_OPEN is N; PAPER_OK is Y or PRE_SYSTEM is Y; PARENT_LOT is empty or the parent’s LOT_STATUS is Released. Switch Back to review on only when the first three hold.

##### 7.6 Rules to build

**TR-9** Build the rules in Table 18. None needs more than the 10 conditions Fileholt allows; rule 6 uses all 10. “Active” means LOT_STATUS is Awaiting Paper, In Review or Released. Where a rule sets HOLD_REASON and LOT_STATUS, set the reason first.

**Table 18.** Rules

| **No.** | **Rule**                      | **Starts when**                                                              | **Conditions**                                                                                                                | **Action**                                                                                                                     |
|---------|-------------------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| 1       | New lot                       | Receipt row creates the folder                                               | LOT_STATUS empty; RCPT_DATE on or after 02/01/2027                                                                            | LOT_STATUS = Awaiting Paper; PAPER_OK, NCR_OPEN, PRE_SYSTEM = N; RET_GROUP = 10 years                                          |
| 2       | Drawer lot                    | Same                                                                         | LOT_STATUS empty; RCPT_DATE before 03/01/2022                                                                                 | LOT_STATUS = Not Scanned; PRE_SYSTEM = Y; PAPER_OK, NCR_OPEN = N; RET_GROUP = 10 years                                         |
| 3       | Other lot from before go-live | Same                                                                         | LOT_STATUS empty; RCPT_DATE 03/01/2022 to 01/31/2027                                                                          | LOT_STATUS = Not Scanned; PRE_SYSTEM, PAPER_OK, NCR_OPEN = N; RET_GROUP = 10 years                                             |
| 4       | Drawer paper scanned          | Document filed, any class but PKT                                            | LOT_STATUS = Not Scanned; PRE_SYSTEM = Y                                                                                      | LOT_STATUS = In Review                                                                                                         |
| 5       | Late paper scanned            | Same                                                                         | LOT_STATUS = Not Scanned; PRE_SYSTEM = N                                                                                      | LOT_STATUS = Awaiting Paper                                                                                                    |
| 6       | Paper complete                | Document filed or versioned; MTR_REQ, HT_REQ, COAT_REQ or PARENT_LOT changes | Has PS; has IIR; (PARENT_LOT filled or has COC); (MTR_REQ = N or has MTR); (HT_REQ = N or has HTC); (COAT_REQ = N or has PLC) | PAPER_OK = Y                                                                                                                   |
| 7       | Paper no longer complete      | MTR_REQ, HT_REQ or COAT_REQ changes                                          | (MTR_REQ = Y and no MTR) or (HT_REQ = Y and no HTC) or (COAT_REQ = Y and no PLC)                                              | PAPER_OK = N                                                                                                                   |
| 8       | Ready for review              | PAPER_OK or LOT_STATUS changes                                               | LOT_STATUS = Awaiting Paper; PAPER_OK = Y; INSP_RESULT not Reject; NCR_OPEN = N; BL_STATUS not H                              | LOT_STATUS = In Review                                                                                                         |
| 9       | Inspection result             | IIR filed or versioned, or RESULT changes                                    | None. Build as two rules, Accept and Reject                                                                                   | INSP_RESULT = RESULT                                                                                                           |
| 10      | NCR open                      | NCR filed or versioned, or DATE_CLOSED changes                               | Any NCR in the folder has DATE_CLOSED empty                                                                                   | NCR_OPEN = Y                                                                                                                   |
| 11      | NCR closed                    | Same                                                                         | No NCR in the folder has DATE_CLOSED empty                                                                                    | NCR_OPEN = N                                                                                                                   |
| 12      | BinLine hold                  | BL_STATUS or LOT_STATUS changes                                              | BL_STATUS = H; lot is active                                                                                                  | HOLD_REASON = BinLine hold; LOT_STATUS = Hold                                                                                  |
| 13      | Inspection reject             | INSP_RESULT or LOT_STATUS changes                                            | INSP_RESULT = Reject; lot is active                                                                                           | HOLD_REASON = Inspection reject; LOT_STATUS = Hold                                                                             |
| 14      | Open NCR                      | NCR_OPEN or LOT_STATUS changes                                               | NCR_OPEN = Y; lot is active                                                                                                   | HOLD_REASON = Open NCR; LOT_STATUS = Hold                                                                                      |
| 15      | Into Hold                     | LOT_STATUS becomes Hold                                                      | None                                                                                                                          | Close tasks A and D; stop timers; open task C                                                                                  |
| 16      | Tell the buyer                | LOT_STATUS becomes Hold                                                      | HOLD_REASON is not BinLine hold and not Open NCR                                                                              | Open task B; email Buyer with LOT_NO, PART_NO, VEND_NAME, PO_NO, HOLD_REASON                                                   |
| 17      | Better paper in               | Document filed or versioned, any class but PKT and NCR                       | LOT_STATUS = Hold; BL_STATUS not H; INSP_RESULT not Reject; NCR_OPEN = N; (PAPER_OK = Y or PRE_SYSTEM = Y)                    | LOT_STATUS = In Review                                                                                                         |

… (the rest is in the original file)
