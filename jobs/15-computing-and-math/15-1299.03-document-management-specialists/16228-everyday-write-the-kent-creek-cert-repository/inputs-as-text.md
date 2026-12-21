# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-03 Duane Fuller - RE Kent Creek questions 9-11.eml

[Open the file](inputs/2026-12-03%20Duane%20Fuller%20-%20RE%20Kent%20Creek%20questions%209-11.eml) · email, 3 KB

```
From: Duane Fuller <dfuller@kentcreekfastener.com>
To: Daniel Webb <dwebb@sinnissippirecords.com>
Cc: Jorge Reid <jreid@kentcreekfastener.com>
Date: Thu, 03 Dec 2026 16:42:00 -0600
Subject: RE: Cert repository - questions 9 to 11 for you

Daniel,

Answers below. You already have the layout workbook from me, that's current.

9. How often can BinLine put files out
RCPT every 30 minutes, 6:00 am to 6:00 pm, Monday to Friday. Only lots added or changed since the last run. SHIP once a night at 9:30 pm, Monday to Friday, that day's shipments. If nothing changed you still get a file with a header and a trailer with zero.
Before you go live I'll run both one time for everything back to January 2015, which is when BinLine went in. Same layouts. The history files will be RCPT_HIST.txt and SHIP_HIST.txt.
When you've read a file move it to a Done folder under the export folder and I'll clear that out myself. Don't delete them.
Skip the V rows. That's receiving hitting enter too soon, there is no paper behind them.
BinLine can't take anything back in. If Jorge wants a lot off hold in BinLine he still does that by hand.

10. Server and network
Put your agent on KCFS-SRV2. Windows Server 2022, 16 GB memory, about 400 GB free, on a UPS. It's the same box the export folder is on. I'll make a service account, KCFS\svc-fileholt, with modify rights on the export folder and read on \\KCFS-SRV2\Certs, nothing else. Outbound 443 is open. I won't open anything inbound.
Internet is 300 up and down. PCs are all Windows 11 with Edge.
If an import fails, email me and your support desk (support@sinnissippirecords.com).

11. Sign-in
Use their Microsoft 365 accounts. Everybody has one and MFA is already on. No separate passwords please. Tell me the group names you want and I'll make them in Entra, one per role.
I need to be able to get at settings and users. I don't need to see the certs.

Scanners: receiving has the fi-7160 and quality gets the second fi-7160, the one accounting quit using. Both on USB, TWAIN drivers are loaded. The barcode on the traveller is Code 128, just the lot number, no prefix, suffix letter included if there is one.

Duane


From: Daniel Webb
Sent: Tuesday, December 1, 2026 10:15 AM
To: Duane Fuller
Cc: Jorge Reid
Subject: Cert repository - questions 9 to 11 for you

Duane,

Three left for you from my visit list:
 9. How often can BinLine put out the receipt and shipment files, and can we get history?
10. What server can our import agent sit on, and what do we need to know about the network?
11. How do you want people to sign in?

Thanks,
Daniel
```

## 2026-12-07 Jorge Reid - RE Kent Creek questions 1-8.eml

[Open the file](inputs/2026-12-07%20Jorge%20Reid%20-%20RE%20Kent%20Creek%20questions%201-8.eml) · email, 7 KB

```
From: Jorge Reid <jreid@kentcreekfastener.com>
To: Daniel Webb <dwebb@sinnissippirecords.com>
Cc: Albert Barnes <abarnes@kentcreekfastener.com>
Date: Mon, 07 Dec 2026 11:26:00 -0600
Subject: RE: Cert repository - questions 1 to 8

Daniel,

Went through these with Albert this morning. He agrees with all of it.

1. Who sees what
- Receiving: add and view everything except NCRs. They can fix index fields on what they scan. No emailing out, no removing.
- My tech: everything including NCRs, can add, fix index fields and put in a better copy. Can't release a lot and can't remove.
- Me: all of it, including releasing and removing a bad scan.
- Sales: released lots only. On those they get C of C, mill certs, heat treat, plating, our inspection report and packets already sent. No packing slips, some have our cost on them. No NCRs. On a lot that isn't released I do want them to see the lot number and its status so they quit calling me.
- Buyer: view everything including NCRs. No changes.
- Accounting: packing slips only, whatever the status.
- Albert: view everything and send packets if he has to.
Only me, my tech, sales and Albert should be able to send a packet.

2. How long we keep it
- C of C, mill certs, heat treat, plating, inspection reports and sent packets: 10 years from the last time we shipped any of that lot.
- If any of the lot went to Machesney Aero (10442) or Pecatonica Flight (10617), 30 years from last ship. That's in their terms.
- Packing slips: 7 years from the receipt date, whoever it went to.
- NCRs: 10 years from the date closed, 30 if the lot went to either of those two.
- A lot that hasn't shipped, the clock hasn't started.
- If a lot has been split, the parent's paper has to last as long as the longest of its splits, since the split's packet needs it.
Nothing gets deleted on its own. Once a year in January I get the list, then Albert OKs it. Albert can put a stop on any lot.

3. Scanning
300 dpi. Gray for everything, the heat stamps on some mill certs drop out in black and white. Packing slips can be black and white. No color.

4. What's in a customer packet
Cover page, then C of C, mill cert, heat treat, plating, in that order. Our inspection report only if the customer asks. Never the packing slip, never an NCR. For a split, the parent's certs and then the split's own. If an order has more than one lot it's one packet, lots in order line order. If one of the lots isn't released the packet doesn't go, I don't want partials.
Cover page: customer, their PO, our order number, then for each lot the part number, description, lot and heat.

5. What we key in that BinLine doesn't have
- C of C: manufacturer's own lot number and cert date. Both required.
- Mill cert: heat number off the cert, required, and cert date. Warn us if the heat isn't one of the heats BinLine has for the lot.
- Heat treat: who did it, cert date.
- Plating: who did it, spec on the cert (like F1941 Fe/Zn 5C), cert date.
- Inspection report: date, inspector, Accept or Reject. All required.
- NCR: our NCR number (N26-014 style, starts over every year), date opened, date closed. Number and opened date required.
- Packing slip: nothing.

6. The old codes on the share
COC, C OF C, COFC and CONF are all C of C. MTR, MILL and MTL CERT are mill certs. HT and HEAT TREAT. PLT, PLATING and ZINC are plating. PS, PACK SLIP and PKG are packing slips. IIR and INSP are our inspection report. NCR is NCR. MISC and the blank ones, bring over as Unclassified where only my tech and I see them, we'll sort them out. SDS are safety data sheets, they don't belong there, leave them behind.
If the lot number was typed sloppy (no dash, space for the dash, small k) fix it on the way in. The ones that are missing a digit, blank or say SAMPLE, don't guess. Put them somewhere my tech can look them up.
A _2 on the end is a rescan of the same paper. Latest one is the good one, keep the older one behind it.

7. Status for what's already on the share
Released, all of it, we've been shipping off it. Except a lot that BinLine has on H comes in as Hold. Old scans won't have the item 5 fields, leave those empty, don't make us key them. For old NCRs use the scan date as the closed date, we only ever scanned them after closing.

8. Release
A lot is ready for me when the paper it needs is all there: packing slip, C of C and our inspection report always, mill cert, heat treat and plating when BinLine says Y. A split only needs the processor's packing slip, whichever cert it went out for, and our inspection report.
I look it over and either release it or put it on hold with a reason: wrong heat or lot, illegible, missing page or value, out of spec, other. Hold goes to the buyer to get better paper. When that comes in it goes back to me.
- Don't let a lot be released if our inspection says Reject (that goes right to hold) or there's an NCR with no closed date. Don't let a split be released before its parent is.
- If I put a lot on H in BinLine it should go to Hold in yours and sales loses it. Taking the H off doesn't release it, I do that.
- Paper still missing 3 working days after the receipt date: tell the buyer what's missing.
- Sitting with me 2 working days, remind me. 4 working days, tell Albert. Albert can release when I'm out. My tech can't.
We work 7 to 4:30 Monday to Friday.

Paper in the drawers from before March 2022 stays there. When somebody needs one we'll scan it the same way as new. Don't hold those up for missing paper, I'll just look and release it.

Jorge Reid
Quality Manager
Kent Creek Fastener Supply


From: Daniel Webb
Sent: Tuesday, December 1, 2026 10:09 AM
To: Jorge Reid
Cc: Albert Barnes
Subject: Cert repository - questions 1 to 8

Jorge,

The ones we left open when I was out:
1. Who gets to see and do what?
2. How long do you keep each kind of document, and from what date?
3. Scan settings: resolution, gray or color?
4. What goes in a customer packet and in what order?
5. What do you want to key off the certs that isn't in BinLine?
6. What do the old type codes on the share mean, and what do we do with the odd ones?
7. What status should the old scans come in with?
8. Who releases a lot, what has to be there first, and what happens when it sits?

Thanks,
Daniel
```

## BinLine\_export\_layouts.xlsx

[Open the file](inputs/BinLine_export_layouts.xlsx) · Excel workbook, 13 KB

**Sheet: Read me**

- BinLine ERP v11 – outbound text exports, Kent Creek Fastener Supply
- Prepared by Duane Fuller, 11/23/2026
- Two exports: RCPT (one row per lot received) and SHIP (one row per order line per lot shipped).
- Pipe-delimited text, header row first, one record per line. Encoding Windows-1252 (a couple of vendor names have accents).
- Fields are right-trimmed on the way out. No quotes around text. BinLine will not let anyone type a pipe in these fields.
- Dates are YYYYMMDD. An empty date comes out as 00000000.
- Last line of every file is the trailer: #EOF\|nnnnn where nnnnn is the number of data rows (header and trailer not counted).
- Folder: \\\\KCFS-SRV2\\Exports\\BinLine    Names: RCPT\_yyyymmdd\_hhmm.txt and SHIP\_yyyymmdd.txt
- RCPT rows are added or changed lots since the last run, whole row each time. Match on LOT\_NO.
- SHIP rows are new shipments only. One lot can go out on many orders, and one order line can be filled from more than one lot.
- Nothing in BinLine can be updated from outside. Exports are one way.

**Sheet: RCPT layout**

| RCPT – lots received |   |   |   |   |   |
|---|---|---|---|---|---|
| Pos | Field | Type | Len | Always filled | What it is |
| 1 | LOT\_NO | char | 10 | Y | Lot number. Knn-nnnnn since Jan 2019 (nn = year received). Six digits, no letter, before that. One suffix letter A–Z for a split. |
| 2 | PARENT\_LOT | char | 10 | N | Filled only on splits: the lot the split came out of. No split of a split. |
| 3 | PART\_NO | char | 25 | Y | Kent Creek part number |
| 4 | PART\_DESC | char | 40 | Y | Description |
| 5 | VEND\_NO | char | 6 | Y | Vendor paid for this receipt. On a split this is the outside processor. |
| 6 | VEND\_NAME | char | 30 | Y |   |
| 7 | MFR\_NAME | char | 30 | N | Manufacturer, when it is not the vendor |
| 8 | PO\_NO | char | 8 | Y | Kent Creek purchase order |
| 9 | RCPT\_NO | char | 8 | Y | Receiver number |
| 10 | RCPT\_DATE | date | 8 | Y | Date received. On a split, the date it came back. |
| 11 | QTY\_RCVD | num | 9 | Y | Whole number, no commas |
| 12 | UOM | char | 2 | Y | EA, C (hundred), M (thousand), LB |
| 13 | HEAT\_NO | char | 60 | N | Heat number as receiving keyed it from the paper. More than one heat: separated by semicolon, up to four. |
| 14 | COO | char | 2 | N | Country of origin, ISO 2-letter |
| 15 | MTR\_REQ | char | 1 | Y | Y/N – mill test report needed for this part. Always N on a split. |
| 16 | HT\_REQ | char | 1 | Y | Y/N – heat treat cert needed. On a split, Y only if that is what it went out for. |
| 17 | COAT\_REQ | char | 1 | Y | Y/N – plating/coating cert needed. On a split, Y only if that is what it went out for. |
| 18 | STATUS | char | 1 | Y | A = active, H = on hold, C = closed (zero balance), V = voided receipt. Lot numbers are never reused. |

**Sheet: SHIP layout**

| SHIP – lots shipped |   |   |   |   |   |
|---|---|---|---|---|---|
| Pos | Field | Type | Len | Always filled | What it is |
| 1 | SO\_NO | char | 8 | Y | Sales order |
| 2 | SO\_LINE | num | 3 | Y | Order line |
| 3 | LOT\_NO | char | 10 | Y | Lot shipped. SO\_NO + SO\_LINE + LOT\_NO + SHIP\_DATE is unique. |
| 4 | CUST\_NO | char | 5 | Y | Customer number |
| 5 | CUST\_NAME | char | 35 | Y |   |
| 6 | CUST\_PO | char | 22 | N | Customer's purchase order as they gave it. Letters, dashes, slashes, spaces all turn up. |
| 7 | PART\_NO | char | 25 | Y |   |
| 8 | SHIP\_DATE | date | 8 | Y |   |
| 9 | QTY\_SHIP | num | 9 | Y | Whole number |
| 10 | UOM | char | 2 | Y | Same codes as RCPT |

**Sheet: RCPT sample**

| RCPT – sample rows, as they come out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOT\_NO | PARENT\_LOT | PART\_NO | PART\_DESC | VEND\_NO | VEND\_NAME | MFR\_NAME | PO\_NO | RCPT\_NO | RCPT\_DATE | QTY\_RCVD | UOM | HEAT\_NO | COO | MTR\_REQ | HT\_REQ |
| 118402 |   | FW-0500-HDG | 1/2 SAE FLAT WASHER HDG | V0155 | Cass County Washer |   | 41877 | R18806 | 20180312 | 40000 | EA |   | US | N | N |
| K26-00586 |   | LW-0375-ZN | 3/8 REG SPLIT LOCKWASHER ZINC | V0155 | Cass County Washer |   | 62019 | R30711 | 20260730 | 60 | M |   | US | N | N |
| K26-00587 |   | HN-0625-G8-PL | 5/8-11 GRADE 8 HEX NUT PLAIN | V0152 | Ridgefield Nut Co |   | 62004 | R30712 | 20260731 | 15000 | EA | 7L4418 | US | Y | N |
| K26-00588 |   | SB-0750-0400-B7 | 3/4-10 X 4 STUD BOLT B7 | V0166 | Penrose Alloy Fastener |   | 61988 | R30713 | 20260731 | 600 | EA | M88213;M88240 | US | Y | Y |
| K26-00599 |   | HS-M10-030-109 | M10-1.5 X 30 HEX CAP SCREW 10.9 | V0219 | Mälarö Skruv AB |   | 61870 | R30726 | 20260805 | 24000 | EA | SE20471 | SE | Y | Y |
| K26-00605 |   | TB-0250-0100 | 1/4-20 X 1 TAP BOLT GR 5 ZINC | V0211 | Yuh Fong Screw Ind |   | 61790 | R30733 | 20260806 | 120 | M | Y5K201;Y5K207;Y5K222 | TW | Y | N |
| K26-00609 |   | HS-0375-0150-G5 | 3/8-16 X 1-1/2 HCS GRADE 5 ZINC | V0114 | Winnebago Cold Form |   | 62041 | R30737 | 20260810 | 30000 | EA | 31190A | US | Y | N |
| K26-00612 |   | HS-0500-0200-G8 | 1/2-13 X 2 HCS GRADE 8 ZINC | V0122 | Tri-Rivers Bolt Works |   | 62038 | R30741 | 20260811 | 12000 | EA | T60913 | US | Y | Y |
| K26-00613 |   | HN-0500-G8-ZN | 1/2-13 GRADE 8 HEX NUT ZINC | V0152 | Ridgefield Nut Co |   | 62040 | R30742 | 20260811 | 12000 | EA | 7L4431 | US | Y | N |
| K26-00615 |   | FS-M08-020-ZF | M8-1.25 X 20 FLANGE SCREW ZN FLAKE | V0208 | Dae Sung Fastech |   | 61802 | R30744 | 20260811 | 50 | M | DK-77120;DK-77125 | KR | Y | N |
| K26-00616 |   | SB-0500-0300-B7 | 1/2-13 X 3 STUD BOLT B7 | V0166 | Penrose Alloy Fastener |   | 62044 | R30745 | 20260811 | 1500 | EA | M88240 | US | Y | Y |
| K26-00625 |   | FW-0500-SAE | 1/2 SAE FLAT WASHER PLAIN | V0155 | Cass County Washer |   | 62052 | R30756 | 20260817 | 850 | LB |   | US | N | N |
| K26-00587A | K26-00587 | HN-0625-G8-ZN | 5/8-11 GRADE 8 HEX NUT ZINC | V0304 | Belvidere Zinc &amp; Finish | Ridgefield Nut Co | 62077 | R30802 | 20260824 | 9000 | EA | 7L4418 | US | N | N |

… (more columns in the original file)

**Sheet: SHIP sample**

| SHIP – sample rows, as they come out |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SO\_NO | SO\_LINE | LOT\_NO | CUST\_NO | CUST\_NAME | CUST\_PO | PART\_NO | SHIP\_DATE | QTY\_SHIP | UOM |
| 88214 | 1 | 118402 | 10210 | Durand Equipment Mfg | 4500-77812 | FW-0500-HDG | 20260811 | 5000 | EA |
| 88231 | 1 | K26-00612 | 10187 | Stateline Ag Implement | PO 33914 | HS-0500-0200-G8 | 20260814 | 2000 | EA |
| 88231 | 2 | K26-00613 | 10187 | Stateline Ag Implement | PO 33914 | HN-0500-G8-ZN | 20260814 | 2000 | EA |
| 88240 | 1 | K26-00588 | 10356 | Byron Valve &amp; Pipe | BV-2026/0871 | SB-0750-0400-B7 | 20260814 | 600 | EA |
| 88262 | 1 | K26-00612 | 10442 | Machesney Aero Components | A118-004471 REV 2 | HS-0500-0200-G8 | 20260819 | 4000 | EA |
| 88275 | 1 | K26-00599 | 10356 | Byron Valve &amp; Pipe | BV-2026/0902 | HS-M10-030-109 | 20260821 | 8000 | EA |
| 88290 | 3 | K26-00612 | 10210 | Durand Equipment Mfg | 4500-78040 | HS-0500-0200-G8 | 20260825 | 6000 | EA |
| 88317 | 1 | K26-00587A | 10617 | Pecatonica Flight Products | PFP71120 | HN-0625-G8-ZN | 20260901 | 2500 | EA |
| 88317 | 2 | K26-00616 | 10617 | Pecatonica Flight Products | PFP71120 | SB-0500-0300-B7 | 20260901 | 300 | EA |
| 88344 | 1 | K26-00587 | 10187 | Stateline Ag Implement | PO 34102 | HN-0625-G8-PL | 20260909 | 4000 | EA |
| 88351 | 2 | K26-00609 | 10210 | Durand Equipment Mfg | 4500-78377 | HS-0375-0150-G5 | 20260910 | 7500 | EA |
| 88351 | 2 | K26-00571 | 10210 | Durand Equipment Mfg | 4500-78377 | HS-0375-0150-G5 | 20260910 | 2500 | EA |
| 88402 | 1 | K26-00587A | 10210 | Durand Equipment Mfg | 4500-78590 | HN-0625-G8-ZN | 20260922 | 3000 | EA |

## Fileholt 7.4 configuration reference.pdf

[Open the file](inputs/Fileholt%207.4%20configuration%20reference.pdf) · PDF, 15 KB

```
--- page 1 of 5 ---
Fileholt Cloud 7.4 – Configuration reference – FH-74-CR
Page 1
Fileholt Cloud 7.4
Configuration reference for partners
Document FH-74-CR, September 2026. Covers what can be set up without programming, the limits on each item,
hosting and editions.
1 How content is organized
1.1  A site holds cabinets. A cabinet holds folders, each made from a folder template. A folder holds documents,
each belonging to one document class. Folder fields describe the whole folder and can be searched and used in rules
for every document in it. Document fields belong to one class.
1.2  Each folder template has one key field. Its value is unique in the cabinet. Keys can be text up to 40 characters
with an input pattern (regular expression).
1.3  A folder field can be set as a parent link. It holds the key of another folder in the same cabinet. Parent links go
one level.
1.4  Every cabinet has an Unfiled tray for documents that have no folder yet. Access to the tray is given by role.
Item
Limit
Document classes per cabinet
40
Fields per folder template
30
Fields per document class
12
Class ID
Up to 8 characters, A–Z and 0–9
Field ID
Up to 16 characters, A–Z, 0–9 and underscore. Cannot be changed after the first
document is filed.
Field label
Up to 40 characters. Can be changed at any time.
2 Fields
Type
Setting and limit
Text
1 to 255 characters. Optional input pattern, optional force to upper case.
Multi-text
Up to 10 values of 60 characters. A lookup column can be split into values on a chosen character.
Whole number
Up to 12 digits
Date
Shown in the site format. Time is kept separately for system stamps.
Date and time
Set by a rule or the system only
Yes/No
Accepts Y/N, 1/0, True/False on import
Pick list
Up to 200 entries of 40 characters
2.1  A field gets its value in one of three ways: keyed by a user, lookup from an imported table, or rule. Lookup and
rule fields are read-only on screen.
2.2  A keyed field can be required. The document cannot leave the index screen until it is filled. Bulk import can waive
required fields (section 9).
2.3  A keyed field can be checked against another field. The check either warns or blocks.

--- page 2 of 5 ---
Fileholt Cloud 7.4 – Configuration reference – FH-74-CR
Page 2
3 Capture
3.1  The Fileholt Capture client runs on Windows 10 or 11 with any TWAIN scanner. Each station has a scan profile:
resolution (200, 300 or 400 dpi), duplex, blank page drop, default cabinet.
3.2  Batch separation. Code 39, Code 128 and QR barcodes are read on every page. A barcode that fits the key field
pattern starts a new folder. A barcode that starts with a chosen prefix starts a new document, and the text after the
prefix is the class ID (example: DT-INV starts a document of class INV). Either kind of separator page can be kept or
discarded.
3.3  Image mode by class. Black and white, gray or color is set per document class. The station scans in the highest
mode needed and each document is converted after separation.
3.4  Single documents can be scanned or dragged in. The user picks the class and keys or picks the folder key.
3.5  Key not found. If the folder key is not in the cabinet yet, the document waits in the station queue and is tried
again after every lookup import. After a set time (1 to 72 hours) it is flagged and an email can be sent.
3.6  Same class already in the folder. For each class choose: add as another document, add as a new version, or
ask the user.
3.7  Scans, and TIFF, JPG and PNG files, are stored as PDF/A-2b. Other files are stored as they are. Maximum 200
MB per file. Full-text reading (English) runs on everything stored and needs no setup.
3.8  The phone app (iOS and Android) takes photos and files them to a folder and class the user has Add rights on.
4 Imported tables and the Relay agent
4.1  Relay is a Windows service that reads text files from a local folder and sends them to the site. It needs Windows
Server 2019 or later, 4 GB of memory, and outbound HTTPS on port 443. No inbound port is used.
4.2  A folder template can have one lookup table, matched on the key field. New rows are added, existing rows are
replaced. Each mapped field is set to keep in step (changes follow) or copy once. Folders can be created for every
new row, or only when the first document arrives.
4.3  A cabinet can have up to four linked tables. A linked table can have many rows for one folder. Its columns can be
searched and the search returns the folders. New rows are added, and a row with the same unique columns is
replaced. Up to five columns can make up the unique set.
4.4  A folder field can be a roll-up of a linked table column: latest date, earliest date, count or sum, with one optional
filter on a column (equals, or is in a list). A roll-up can include the rows of child folders.
File setting
Choices
Format
Delimited text with a header row. Any single character as delimiter.
Encoding
UTF-8 or Windows-1252
Dates
Any mask, for example YYYYMMDD. One value can be set to mean empty.
Trailer
Optional mask with a row count. If the count does not match, the whole file is refused and an alert is
sent.
Skip rows
One column equals one value
Check for files
Every 5 minutes or longer. File name mask with wildcards. Files are read in name order.
After reading
Leave, move to a subfolder, or delete. Refused files go to a Failed subfolder.
Alerts
Up to 5 email addresses per import. Can also alert when no file has arrived by a set time.

--- page 3 of 5 ---
Fileholt Cloud 7.4 – Configuration reference – FH-74-CR
Page 3
5 Rules and tasks
5.1  A rule starts when a document is filed or versioned, a field or lookup value changes, a task is finished, or a timer
runs out. One rule can have up to 10 conditions, grouped with AND and OR.
5.2  Conditions can test folder fields, document fields, imported values, whether the folder holds a document of a given
class, and any folder field of the parent folder.
5.3  Actions: set a field, stamp user and date/time, open or close a task, start or stop a timer, send an email. A rule can
also be run on the parent folder or on all child folders. Email text can include folder fields and the list of missing
classes.
5.4  A task goes to a person or a role. It has up to five buttons. A button can require a reason from a pick list and a
comment. A task can have a stand-in who sees it from the start or only after a timer. A button can be switched off until
conditions are met.
5.5  Timers count working hours or working days from the site calendar. There is one calendar per site.
6 Access and audit
6.1  Access is given to roles, up to 20 per site. For each role and document class, switch on any of: View (includes
print and download), Add, Edit fields, New version, Remove, Send.
6.2  A role can have one folder condition, a test on one folder field. When a folder does not meet it, the role sees
either nothing or the folder header only (chosen folder fields, no documents). Class rights and the folder condition
must both be met.
6.3  Releasing, approving and similar decisions are task buttons. Only people the task is assigned to can press them.
6.4  The site administrator right can be given with or without access to content.
6.5  Removed documents stay in the recycle bin for 30 days. Every view, print, send, field change, version, task
decision and removal is logged with user and time. The log is kept 7 years and can be exported to CSV.
7 Search and packets
7.1  Users search on folder fields, document fields, linked table columns and full text, alone or together. Searches can
be saved and given to roles. A search shows up to 500 results.
7.2  A packet template builds one PDF from several documents. For each class choose always, ask, or never, and
set the class order. Documents of a parent folder can be put before those of the child. Never-classes cannot be added
by the user.
7.3  A packet starts from one folder, or from a value in a linked table, such as an order number, in which case it takes
every folder linked to that value, in the order of a chosen column. A template can have a folder test, such as a status,
which applies to every user and also covers a parent folder whose documents are used. If any folder fails the test, the
template either leaves it out or blocks the packet and names it.
7.4  A cover page can show up to 12 fields, plus one line for each folder with up to 6 folder fields.
7.5  A packet is sent by the user from their own Microsoft 365 mailbox, or saved. Up to 20 MB it goes as an
attachment. Above that it goes as a link that expires after 1 to 30 days.
7.6  The sent PDF can be filed as a document of a chosen class, with the address, date and time sent and the linked
value filled in. It is stored once, in the first folder, and shown by link in the others.

--- page 4 of 5 ---
Fileholt Cloud 7.4 – Configuration reference – FH-74-CR
Page 4
8 Retention
8.1  Each document class can have a retention rule: a number of years and a start date taken from a folder or
document date field. The number of years can differ by the value of one folder pick list. If the start date is empty the
document never comes due.
8.2  A document shown by link in more than one folder comes due on the latest of the dates worked out for those
folders.
8.3  A hold on a folder stops disposal of everything in it until it is lifted. The right to place holds is given by person or
role.
8.4  Documents that come due go to a disposal review, monthly, quarterly or once a year in a chosen month. The
review has one or two approval steps. Nothing is deleted without approval. A certificate of disposal listing every item is
kept permanently.
9 Bulk import of existing files
9.1  A control file (CSV, UTF-8) lists one row per file: FILE_PATH, CLASS_ID, FOLDER_KEY, DOC_NO,
VERSION_NO, then any folder or document fields by field ID. Rows with the same FOLDER_KEY, CLASS_ID and
DOC_NO become versions of one document. The highest VERSION_NO is the current one. Rows with an empty
FOLDER_KEY go to the Unfiled tray.
9.2  Up to 10,000 files per batch, about 4,000 files an hour. Rules can be switched off during import. Required fields
can be waived per batch. Values that would be set by a rule, such as a status, can be given in the control file. Every
batch produces a result file with one line per row.
9.3  Imported files keep their size. TIFF files are converted to PDF/A with no real change in size. Full-text reading of a
large import finishes over the following few days.
10 Hosting, sign-in and editions
10.1  Hosted in two U.S. data centers. Encrypted at rest (AES-256) and in transit (TLS 1.2 or later). Backups every
night, kept 35 days. Monthly availability target 99.5%. On request the full content and index can be exported as files
plus CSV.
10.2  Users work in a current version of Edge, Chrome or Safari.
10.3  Sign-in is by Fileholt password, or single sign-on through SAML 2.0, including Microsoft Entra ID. With single
sign-on, directory groups are matched to roles, one group per role, and the identity provider handles MFA.
10.4  Every person who signs in is a named user and counts toward the edition limit, administrators included. The
partner support account does not count.

--- page 5 of 5 ---
Fileholt Cloud 7.4 – Configuration reference – FH-74-CR
Page 5
Team
Professional
Enterprise
Named users
10
25
No limit
Cabinets
2
10
No limit
Storage included
25 GB
25 GB
250 GB
Added storage
25 GB blocks
25 GB blocks
100 GB blocks
Lookup table
Yes
Yes
Yes
Linked tables, packets
No
Yes
Yes
Retention
No
Yes
Yes
Single sign-on
No
Yes
Yes
Web API
No
No
Yes
11 Working out storage
11.1  Use these averages for pages scanned in Fileholt Capture. For imported files use their actual size. Packets copy
the pages they contain, so count packet pages too. Use 1 GB = 1,000,000 KB.
300 dpi letter page
KB per page
Black and white
45
Gray
260
Color
480
11.2  Multiply the total by 1.2 for the text index, previews and log. Compare the result at the end of the planning period
with the storage included in the edition and add blocks as needed. Blocks can be added at any time and take effect
the same day.
12 Not available in 7.4
•  Sending packets on a schedule or when something happens. A user has to send each one.
•  Picking index values off a page, for example a number on a vendor’s form. Full-text search will find typed text on
the page, but fields have to be keyed or looked up. Planned for release 8.0.
•  Writing to another system without the web API.
•  Outside users signing in to a customer portal.
•  Capture while offline.
```

## KCFS\_cert\_index\_2026-11-30.csv

[Open the file](inputs/KCFS_cert_index_2026-11-30.csv) · CSV table, 1.4 MB

| YEAR\_FOLDER | FILE\_NAME | LOT | DOCTYPE | VENDOR | SCAN\_DATE | PAGES | SIZE\_KB | SCANNED\_BY |
|---|---|---|---|---|---|---|---|---|
| 2022 | K22-00169\_PS.tif | K22-00169 | PS | Tri-Rivers Bolt Works | 2022-03-01 | 1 | 159 | RB |
| 2022 | K22-00169\_COC.pdf | K22-00169 | COC | Tri-Rivers Bolt Works | 2022-03-01 | 1 | 152 | RB |
| 2022 | K22-00170\_PKG.tif | K22-00170 | PKG | Ohlsen Socket Products | 2022-03-01 | 1 | 192 | RB |
| 2022 | K22-00170\_C OF C.pdf | K22-00170 | C OF C | Ohlsen Socket Products | 2022-03-01 | 1 | 112 | RB |
| 2022 | K22-00170\_MTL CERT.tif | K22-00170 | MTL CERT | Ohlsen Socket Products | 2022-03-01 | 1 | 143 | RB |
| 2022 | K22-00170\_ZINC.tif | K22-00170 | ZINC | Ohlsen Socket Products | 2022-03-01 | 1 | 130 | RB |
| 2022 | K22-00171\_PACK SLIP.tif | K22-00171 | PACK SLIP | Winnebago Cold Form | 2022-03-01 | 3 | 571 | RB |
| 2022 | K22-00171\_C OF C.tif | K22-00171 | C OF C | Winnebago Cold Form | 2022-03-01 | 1 | 153 | RB |
| 2022 | K22-00171\_MTR.pdf | K22-00171 | MTR | Winnebago Cold Form | 2022-03-01 | 3 | 511 | RB |
| 2022 | K22-00171\_PLT.tif | K22-00171 | PLT | Winnebago Cold Form | 2022-03-01 | 1 | 149 | RB |
| 2022 | \_COC.tif |   | COC | Ohlsen Socket Products | 2022-03-01 | 1 | 231 | KW |
| 2022 | K22-00172\_PS.tif | K22-00172 | PS | Lakemoor Stud &amp; Rod | 2022-03-02 | 1 | 159 | KW |
| 2022 | K22-00172\_COC.tif | K22-00172 | COC | Lakemoor Stud &amp; Rod | 2022-03-02 | 1 | 106 | KW |
| 2022 | K22-00172\_MTL CERT.tif | K22-00172 | MTL CERT | Lakemoor Stud &amp; Rod | 2022-03-02 | 3 | 372 | KW |
| 2022 | K22-00172\_PLT.pdf | K22-00172 | PLT | Lakemoor Stud &amp; Rod | 2022-03-02 | 1 | 167 | KW |
| 2022 | K22-00173\_PS.tif | K22-00173 | PS | Ridgefield Nut Co | 2022-03-02 | 1 | 198 | KW |
| 2022 | K22-00173\_COC.tif | K22-00173 | COC | Ridgefield Nut Co | 2022-03-02 | 1 | 162 | KW |
| 2022 | K22-00173\_MTR.pdf | K22-00173 | MTR | Ridgefield Nut Co | 2022-03-02 | 4 | 911 | KW |
| 2022 | K22-00173\_HEAT TREAT.tif | K22-00173 | HEAT TREAT | Ridgefield Nut Co | 2022-03-02 | 1 | 138 | KW |
| 2022 | K22-00174\_PS.tif | K22-00174 | PS | Yuh Fong Screw Ind | 2022-03-02 | 2 | 351 | KW |
| 2022 | K22-00174\_C OF C.pdf | K22-00174 | C OF C | Yuh Fong Screw Ind | 2022-03-02 | 1 | 211 | KW |
| 2022 | K22-00174\_MTR.pdf | K22-00174 | MTR | Yuh Fong Screw Ind | 2022-03-02 | 1 | 157 | KW |
| 2022 | K22-00175\_PACK SLIP.tif | K22-00175 | PACK SLIP | Yuh Fong Screw Ind | 2022-03-02 | 1 | 161 | KW |
| 2022 | K22-00175\_COC.pdf | K22-00175 | COC | Yuh Fong Screw Ind | 2022-03-02 | 1 | 208 | KW |
| 2022 | K22-00175\_HT.pdf | K22-00175 | HT | Yuh Fong Screw Ind | 2022-03-02 | 1 | 231 | KW |
| 2022 | K22-00176\_PACK SLIP.tif | K22-00176 | PACK SLIP | Harbison Fastener Mfg | 2022-03-02 | 1 | 216 | KW |
| 2022 | K22-00176\_C OF C.pdf | K22-00176 | C OF C | Harbison Fastener Mfg | 2022-03-02 | 1 | 145 | KW |
| 2022 | K22-00176\_MTR.pdf | K22-00176 | MTR | Harbison Fastener Mfg | 2022-03-02 | 4 | 589 | KW |
| 2022 | K22-00176\_ZINC.pdf | K22-00176 | ZINC | Harbison Fastener Mfg | 2022-03-02 | 1 | 128 | KW |
| 2022 | K22-00177\_PKG.pdf | K22-00177 | PKG | Delavan Pin &amp; Rivet | 2022-03-02 | 3 | 476 | RB |
| 2022 | K22-00177\_COFC.tif | K22-00177 | COFC | Delavan Pin &amp; Rivet | 2022-03-02 | 2 | 409 | RB |
| 2022 | K22-00177\_PLT.pdf | K22-00177 | PLT | Delavan Pin &amp; Rivet | 2022-03-02 | 1 | 179 | RB |
| 2022 | K22-00178\_PKG.tif | K22-00178 | PKG | Yuh Fong Screw Ind | 2022-03-03 | 1 | 143 | RB |
| 2022 | K22-00178\_COFC.tif | K22-00178 | COFC | Yuh Fong Screw Ind | 2022-03-03 | 1 | 151 | RB |
| 2022 | K22-00178\_HEAT TREAT.pdf | K22-00178 | HEAT TREAT | Yuh Fong Screw Ind | 2022-03-03 | 1 | 120 | RB |
| 2022 | K22-00177\_PLT\_2.pdf | K22-00177 | PLT | Delavan Pin &amp; Rivet | 2022-03-04 | 1 | 202 | RB |
| 2022 | K22-00179\_PACK SLIP.pdf | K22-00179 | PACK SLIP | Harbison Fastener Mfg | 2022-03-04 | 1 | 123 | RB |
| 2022 | K22-00179\_COC.tif | K22-00179 | COC | Harbison Fastener Mfg | 2022-03-04 | 1 | 163 | RB |
| 2022 | K22-00179\_MILL.pdf | K22-00179 | MILL | Harbison Fastener Mfg | 2022-03-04 | 1 | 212 | RB |
| 2022 | K22-00180\_PS.tif | K22-00180 | PS | Ridgefield Nut Co | 2022-03-07 | 1 | 198 | RB |
| 2022 | K22-00180\_COC.pdf | K22-00180 | COC | Ridgefield Nut Co | 2022-03-07 | 1 | 202 | RB |
| 2022 | K22-00180\_MTR.tif | K22-00180 | MTR | Ridgefield Nut Co | 2022-03-07 | 1 | 158 | RB |
| 2022 | K22-00181\_PS.pdf | K22-00181 | PS | Penrose Alloy Fastener | 2022-03-07 | 1 | 160 | KW |
| 2022 | K22-00181\_COC.pdf | K22-00181 | COC | Penrose Alloy Fastener | 2022-03-07 | 1 | 166 | KW |
| 2022 | K22-00182\_PS.tif | K22-00182 | PS | Delavan Pin &amp; Rivet | 2022-03-07 | 1 | 235 | RB |
| 2022 | K22-00182\_COFC.tif | K22-00182 | COFC | Delavan Pin &amp; Rivet | 2022-03-07 | 1 | 192 | RB |
| 2022 | K22-00182\_MTR.pdf | K22-00182 | MTR | Delavan Pin &amp; Rivet | 2022-03-07 | 1 | 168 | RB |
| 2022 | K22-00182\_HT.tif | K22-00182 | HT | Delavan Pin &amp; Rivet | 2022-03-07 | 1 | 202 | RB |
| 2022 | K2200183\_PS.tif | K2200183 | PS | Yuh Fong Screw Ind | 2022-03-08 | 1 | 175 | RB |
| 2022 | K22-00183\_COC.pdf | K22-00183 | COC | Yuh Fong Screw Ind | 2022-03-08 | 2 | 301 | RB |
| 2022 | K22-00184\_PS.tif | K22-00184 | PS | Cass County Washer | 2022-03-08 | 1 | 143 | RB |
| 2022 | K22-00184\_COC.pdf | K22-00184 | COC | Cass County Washer | 2022-03-08 | 1 | 190 | RB |
| 2022 | K22-00184\_MILL.tif | K22-00184 | MILL | Cass County Washer | 2022-03-08 | 3 | 635 | RB |
| 2022 | K22-00184\_PLT.pdf | K22-00184 | PLT | Cass County Washer | 2022-03-08 | 1 | 222 | RB |
| 2022 | K22-00185\_PS.pdf | K22-00185 | PS | Penrose Alloy Fastener | 2022-03-08 | 2 | 256 | KW |
| 2022 | K22-00185\_COC.pdf | K22-00185 | COC | Penrose Alloy Fastener | 2022-03-08 | 1 | 237 | KW |
| 2022 | K22-00185\_MTR.tif | K22-00185 | MTR | Penrose Alloy Fastener | 2022-03-08 | 2 | 358 | KW |
| 2022 | K22-00185\_PLT.tif | K22-00185 | PLT | Penrose Alloy Fastener | 2022-03-08 | 2 | 369 | KW |
| 2022 | K22-00186\_PS.pdf | K22-00186 | PS | Harbison Fastener Mfg | 2022-03-09 | 1 | 168 | RB |

… (19,200 more rows in the original file)

## Kent Creek discovery notes.docx

[Open the file](inputs/Kent%20Creek%20discovery%20notes.docx) · Word document, 39 KB

#### Kent Creek Fastener Supply – discovery notes

Daniel Webb, Sinnissippi Records & Imaging. Job 26-118.  
Visit 1: Tue Nov 17, 2026, 9:00–11:30, Albert Barnes and Jorge Reid.  
Visit 2: Thu Nov 19, 2026, 1:00–3:30, Kwame Wallace, Lars Pierce, Jorge for the last half hour.

##### Who they are

Fastener distributor, Loves Park. 14 people. About 85 lots received a month, mostly ag and industrial customers, two aerospace accounts. They don’t make anything. Every lot has paper that proves what it is, and customers ask for it with the shipment or months later.

##### Who will use it

| **Who**                                     | **How many** | **What they do with certs**                                 |
|---------------------------------------------|--------------|-------------------------------------------------------------|
| Albert Barnes, general manager              | 1            | Signs off, rarely looks anything up                         |
| Jorge Reid, quality manager                 | 1            | Reviews paper, decides if the lot can ship                  |
| Quality tech (initials DH)                  | 1            | Incoming inspection, writes and scans the inspection report |
| Receiving: Kwame Wallace and one clerk (TL) | 2            | Scans vendor paper at the dock                              |
| Inside sales: Lars Pierce and three others  | 4            | Finds certs and emails them to customers                    |
| Buyer                                       | 1            | Chases vendors for missing or wrong certs                   |
| Accounting                                  | 1            | Matches packing slips to vendor invoices                    |
| Duane Fuller, outside IT contractor         | 1            | Runs BinLine (their ERP) and the server                     |

##### The paper

- Packing slip – comes with every receipt.

- C of C (certificate of conformance) – from the manufacturer, every lot.

- Mill test report, they say “mill cert” – chemistry and mechanicals for the heat. Most parts, not washers and such.

- Heat treat cert – when the part calls for it.

- Plating or coating cert – when the part is coated.

- Incoming inspection report – their own one or two page form. Quality only started scanning these in June 2023.

- NCR (nonconformance report) – when something is wrong with the lot. Few, 15 or so a year.

BinLine knows per part whether a mill, heat treat or plating cert is needed. Comes out in the receipt file as Y/N.

##### How it works today

- Truck comes in, Kwame receives it in BinLine, BinLine assigns the lot number and prints a receiving traveller with the lot barcode.

- Kwame or TL scans each document as its own file on an fi-7160, color, 200 dpi, to \\KCFS-SRV2\Certs\\year\>. They name the file by hand: lot, underscore, type code. Then type a row in the index spreadsheet. About 4 minutes a lot.

- The type codes are whatever the person typed. Several for the same thing.

- Quality inspects, scans the inspection report the same way from a shared PC.

- Jorge looks at the paper when he gets to it. There’s no record that he did. Sales asks him out loud if a lot is OK.

- Sales looks in the year folder, opens each file, prints to one PDF, emails it. Lars says 10 to 25 minutes per request, worse if the customer only gives their PO number, because then somebody has to find the lot in BinLine first.

- NCRs sit in the same share as everything else. Jorge doesn’t like that.

- Scanning started March 1, 2022. Before that is paper in 14 lateral drawers, by lot number. The share and the index spreadsheet are all that’s electronic.

I took a copy of the index as of Nov 30 (KCFS_cert_index_2026-11-30.csv). One row per file. SIZE_KB is the actual file size. Also got a full set of paper for one lot, K26-00612, traveller on top, to see what Kwame gets.

##### Lot numbers

- K, two-digit year, dash, five digits: K26-00612. In use since January 2019.

- Before that, plain six digits: 118402. Some of that stock is still on the shelf and still ships.

- Splits: when they send part of a lot out for plating or heat treat, the part that comes back gets a letter: K26-00587A. It gets its own traveller when it comes back. The C of C and mill cert are still the parent’s.

##### What they want

- Kwame: scan the whole stack in one go. Open to separator sheets. He liked the idea of laminated type cards he can reuse, one per document type, instead of printing a sheet each time. Traveller goes on top and gets thrown out after. The traveller doesn’t need to be kept.

- Quality scans the inspection report by itself later, at their own desk. No traveller by then, so they key the lot number or pick it.

- Jorge: nothing ships on a lot until he’s released it, and a record of who released it and when.

- Jorge: would like the system to read the heat number off the mill certs by itself. I said I’d check.

- Lars: find a lot by customer PO, our order number, part number, heat number, manufacturer’s lot number or lot number. Cert packet out in under 2 minutes with the customer on the phone.

- Lars: would love packets to go out by themselves when the order ships. I said I’d check that too. Most customers want it as an attachment, a couple of big ones won’t open links.

- Lars: keep a copy of what was sent, to whom and when. They send about 150 packets a month, 6 pages on average.

- Accounting: look at packing slips without walking to the dock.

- Albert: cloud, not another server. Plan for five years. Business is growing about 5% a year, use that.

##### Dates

- Oscar starts the build Monday, January 4.

- Go-live Monday, February 1, 2027. Everything received from that day goes in Fileholt.

- Share goes read-only end of day Friday, January 29. Duane gives us a final copy of the index then, and the old scans get loaded that weekend.

- Duane keeps the share read-only for 90 days after that and then archives it.

##### Left open

Sent by email December 1: 1 to 8 to Jorge (access, retention, scan settings, packet contents, index fields, old codes, old status, release), 9 to 11 to Duane (export timing, server, sign-in).

##### Not part of this job

- Scanning the paper in the 14 drawers.

- Anything else on the server: purchase orders, drawings, customer contracts.

- Changes to BinLine.

## SRI functional-technical spec template.docx

[Open the file](inputs/SRI%20functional-technical%20spec%20template.docx) · Word document, 39 KB

Functional and technical specification

| **Client**      |                         |
|-----------------|-------------------------|
| **Spec no.**    |                         |
| **SRI job no.** |                         |
| **Platform**    |                         |
| **Prepared by** |                         |
| **Status**      | Draft for client review |

| **Rev** | **Date** | **By** | **What changed** |
|---------|----------|--------|------------------|
|         |          |        |                  |

Grey notes are for the writer. Delete them before the document goes out. Number functional requirements FR-1, FR-2 and so on, technical ones TR-1, TR-2, straight through the document, so people can point to them. Drop a section only if it does not apply, and say so.

#### 1. Purpose and scope

What the system is for, what is in, what is out.

#### 2. How it works today

Half a page at most. Only what the reader needs to see why the design is the way it is.

#### 3. Users and roles

Roles, who is in them, how many named users.

#### 4. Repository structure

Cabinets, folders, document classes, with IDs.

#### 5. Index fields

One table per folder template and per class. ID, label, type, length, required or not, where the value comes from, any check on it.

#### 6. Capture

Each way documents get in, scan settings, separation, what happens when something does not match.

#### 7. Workflow

Statuses, what moves a folder from one to the next, tasks, timers and notices.

#### 8. Search and output

Searches, packets or other output, delivery.

#### 9. Security

Role by class table, conditions, administration, audit.

#### 10. Retention and disposal

Per class: how long, from what date, exceptions, holds, approval.

#### 11. Interfaces

Each file or connection: direction, format, schedule, field mapping, errors.

#### 12. Conversion of existing content

What comes over, how it is mapped and cleaned, how it is loaded, counts.

#### 13. Technical environment and sizing

Hosting, edition, client-side requirements, sign-in, storage with the working shown.

#### 14. Assumptions, limits and open items

What we relied on. What the client asked for that the platform does not do, and what they get instead. Anything still to be settled and by whom.

#### 15. Acceptance

Signing below confirms that this specification describes the system to be built. Changes after signature are made by a new revision.

| **Name** | **Title** | **Signature** | **Date** |
|----------|-----------|---------------|----------|
|          |           |               |          |
|          |           |               |          |
|          |           |               |          |

## Sample lot paper K26-00612.pdf

[Open the file](inputs/Sample%20lot%20paper%20K26-00612.pdf) · PDF, 843 KB

7 drawn or scanned pages (843 KB).
