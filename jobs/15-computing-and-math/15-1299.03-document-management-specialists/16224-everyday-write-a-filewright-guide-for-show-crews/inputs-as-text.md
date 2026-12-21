# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Filewright\_config\_Show\_Files.xlsx

[Open the file](inputs/Filewright_config_Show_Files.xlsx) · Excel workbook, 16 KB

**Sheet: Document Types**

| Filewright 8.2 configuration export   \|   Tenant: Red Mesa   \|   Cabinet: Show Files   \|   Exported 12/10/2026 by OCRUZ |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Code | Document Type | Use for | New versions kept | File formats | Sent automatically to | Share Link allowed | Kept after show closes |
| EOF | Exhibitor Order Form | Any signed order: carpet, furnishings, labor, cleaning, graphics etc. One document per form. | No | PDF, JPG, PNG | None | Yes | 4 yrs |
| EAC | EAC Authorization | Exhibitor's notice naming an Exhibitor Appointed Contractor for its booth. | No | PDF, JPG, PNG | None | Yes | 4 yrs |
| COI | Certificate of Insurance | Insurance certificate from an EAC. One per EAC per show, not one per booth. | No | PDF, JPG, PNG | COI Review (desk lead) | No | 7 yrs |
| MHA | Material Handling Agreement | Outbound shipping release. Version 1 = turned in by exhibitor. Next version = driver-signed copy. | Yes | PDF, JPG, PNG | None | Yes | 4 yrs |
| RCV | Freight Receiving Report | Inbound freight checked in at the dock. | No | PDF, JPG, PNG | None | Yes | 4 yrs |
| WTK | Weight Ticket | Certified scale ticket for a truck. | No | PDF, JPG, PNG | None | Yes | 4 yrs |
| LBR | Labor Work Ticket | Install, dismantle or forklift labor ticket signed by the exhibitor. | No | PDF, JPG, PNG | None | Yes | 4 yrs |
| DMG | Damage or Incident Report | Damaged freight, property damage or injury. Photos go in the same document. | No | PDF, JPG, PNG | Claims Review (Operations) | No | 7 yrs |
| PHO | Show Site Photo | Condition, layout and signage photos that are not damage. | No | PDF, JPG, PNG | None | Yes | 2 yrs |
| FPL | Floor Plan | Hall floor plan. Operations files version 1 of every hall. | Yes | PDF, DWG | None | Yes | 7 yrs |
| RIG | Hanging Sign Plan | Rigging drawing for a hanging sign. | Yes | PDF, JPG, PNG | Rigging Review (Operations) | Yes | 7 yrs |
| COR | Exhibitor Correspondence | Letters, emails and signed change requests. | No | PDF, JPG, PNG | None | Yes | 4 yrs |

**Sheet: Fields by Type**

| R = required (red star on screen, File stays grey until filled).  opt = shown, not required.  Blank = not on the form. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Code | Document Type | Show Code | Booth No. | Exhibitor Name | Order Category | EAC Company | Policy Expiration | Carrier | Date Received | Weight (lb) | Ticket No. | Work Date | Hall | Incident Date | Plan Status |
| EOF | Exhibitor Order Form | R | R | R | R |   |   |   |   |   |   |   |   |   |   |
| EAC | EAC Authorization | R | R | R |   | R |   |   |   |   |   |   |   |   |   |
| COI | Certificate of Insurance | R |   |   |   | R | R |   |   |   |   |   |   |   |   |
| MHA | Material Handling Agreement | R | R | R |   |   |   | R |   |   |   |   |   |   |   |
| RCV | Freight Receiving Report | R | R | R |   |   |   | R | R | R |   |   |   |   |   |
| WTK | Weight Ticket | R |   |   |   |   |   | R |   | R | R |   |   |   |   |
| LBR | Labor Work Ticket | R | R | R |   |   |   |   |   |   |   | R |   |   |   |
| DMG | Damage or Incident Report | R | opt | opt |   |   |   |   |   |   |   |   | R | R |   |
| PHO | Show Site Photo | R | opt | opt |   |   |   |   |   |   |   |   | R |   |   |
| FPL | Floor Plan | R |   |   |   |   |   |   |   |   |   |   | R |   | R |
| RIG | Hanging Sign Plan | R | R | R |   |   |   |   |   |   |   |   |   |   |   |
| COR | Exhibitor Correspondence | R | R | R |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Field Rules**

| Field | Kind | Rule / help text |
|---|---|---|
| Show Code | Set by system | Comes from the show picker at the top of the screen. Cannot be typed. |
| Booth No. | Text, 3-6 characters | Letters and numbers only. No #, spaces or dashes. Examples: 1402, N210, 1715A. If one form covers several booths, enter the lowest booth number and list the others in Comments. |
| Exhibitor Name | Filled by system | Fills in from the show's exhibitor list when Booth No. is valid. If it stays blank the booth is not on the list: type the name, and tell the administrator. |
| Order Category | Pick list | See Pick Lists. One category per form. |
| EAC Company | Pick list, can add | Start typing. If the company is not on the list, type the full company name as printed on the form. |
| Policy Expiration | Date MM/DD/YYYY | If the certificate lists several policies, enter the earliest expiration date. |
| Carrier | Pick list, can add | Start typing. Trucking company name, not the driver. |
| Date Received | Date MM/DD/YYYY | Date the freight came off the truck. |
| Weight (lb) | Whole number | Total pounds. No comma, no decimals. |
| Ticket No. | Text | Number printed on the scale ticket. |
| Work Date | Date MM/DD/YYYY | Date the work was done, not the date filed. |
| Hall | Pick list | See Pick Lists. |
| Incident Date | Date MM/DD/YYYY |   |
| Plan Status | Pick list | See Pick Lists. Floor uses only Field Change - Pending. Operations sets the other three. |
| Comments | Text, 250 characters |   |

**Sheet: Permissions**

| View = search, open, download.  File = add a new document.  New version = Check Out / Check In.  Buttons a group does not have are hidden or grey. No group has Delete. Administrators have everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Code | Document Type | Show Desk: View | Show Desk: File | Show Desk: New version | Show Desk: Share Link | Dock: View | Dock: File | Dock: New version | Dock: Share Link | Floor: View | Floor: File | Floor: New version | Floor: Share Link | Operations: View | Operations: File |
| EOF | Exhibitor Order Form | Yes | Yes | - | Yes | Yes | - | - | - | Yes | - | - | - | Yes | Yes |
| EAC | EAC Authorization | Yes | Yes | - | Yes | - | - | - | - | Yes | - | - | - | Yes | Yes |
| COI | Certificate of Insurance | Yes | Yes | - | - | - | - | - | - | Yes | - | - | - | Yes | Yes |
| MHA | Material Handling Agreement | Yes | Yes | Yes | Yes | Yes | - | Yes | - | Yes | - | - | - | Yes | Yes |
| RCV | Freight Receiving Report | Yes | - | - | Yes | Yes | Yes | - | - | - | - | - | - | Yes | Yes |
| WTK | Weight Ticket | Yes | - | - | Yes | Yes | Yes | - | - | - | - | - | - | Yes | Yes |
| LBR | Labor Work Ticket | Yes | - | - | Yes | - | - | - | - | Yes | Yes | - | - | Yes | Yes |
| DMG | Damage or Incident Report | - | - | - | - | Yes | Yes | - | - | Yes | Yes | - | - | Yes | Yes |
| PHO | Show Site Photo | Yes | Yes | - | Yes | Yes | Yes | - | - | Yes | Yes | - | - | Yes | Yes |
| FPL | Floor Plan | Yes | - | - | Yes | Yes | - | - | - | Yes | - | Yes | - | Yes | Yes |
| RIG | Hanging Sign Plan | Yes | Yes | Yes | Yes | - | - | - | - | Yes | - | - | - | Yes | Yes |
| COR | Exhibitor Correspondence | Yes | Yes | - | Yes | - | - | - | - | - | - | - | - | Yes | Yes |

… (more columns in the original file)

**Sheet: Shows**

| Show Code | Show | Halls | Move-in starts | Show days | Status |
|---|---|---|---|---|---|
| TRN27 | Training Show (practice only) | n/a | n/a | n/a | Open |
| WPS27 | Western Pool &amp; Spa Supply Expo | LVCC North, Central | 01/09/2027 | 01/12 - 01/14/2027 | Open |
| DFE27 | Desert Foodservice Equipment Expo | LVCC South | 01/16/2027 | 01/19 - 01/21/2027 | Open |
| NTM27 | Nevada Tile &amp; Masonry Dealers Market | LVCC West | 01/23/2027 | 01/26 - 01/28/2027 | Open |
| BHD27 | Backcountry &amp; Hunt Dealers Congress | LVCC Central, Outdoor Lot | 02/06/2027 | 02/09 - 02/11/2027 | Open |
| GLS26 | Glass &amp; Storefront Trades Expo | LVCC North | 11/28/2026 | 12/01 - 12/03/2026 | Closing |
| MTA26 | Mobile Tool &amp; Auto Dealers Show | LVCC South | 10/31/2026 | 11/03 - 11/05/2026 | Closed (read only) |
| CPX26 | Contract Packaging Exchange | LVCC West | 10/10/2026 | 10/13 - 10/15/2026 | Closed (read only) |
| HVR26 | High Desert RV Dealers Week | LVCC Central, Outdoor Lot | 09/19/2026 | 09/22 - 09/24/2026 | Closed (read only) |

**Sheet: Pick Lists**

| Hall | Order Category | Plan Status |
|---|---|---|
| North | Carpet | Draft |
| Central | Furnishings | Submitted to Fire Marshal |
| South | Labor | Fire Marshal Approved |
| West | Material Handling | Field Change - Pending |
| Meeting Rooms | Hanging Sign |   |
| Outdoor Lot | Cleaning |   |
| Marshalling Yard | Graphics |   |

**Sheet: Settings**

| Setting | Value | Applies to / note |
|---|---|---|
| Web address | https://redmesa.filewright.app | Desk and dock computers |
| Tablet app | Filewright Capture | Installed on show tablets only. Personal phones are not set up for it. |
| Username | First initial + last name, no @ | Not the email address |
| Sign-in code | 6 digits by text message | Every sign-in |
| Temporary password good for | 72 hours | From the time it is sent. Must be changed at first sign-in: 12 characters or more. |
| Wrong passwords before lockout | 5 | Unlocks by itself after 15 minutes |
| Idle sign-out | 20 minutes | Anything typed in an unfinished form is lost. Scans in My Inbox are not. |
| Largest file | 50 MB | All types |
| File formats | By type | Copier scans, Capture and Take a photo all save as PDF, so they work for every type. Camera photos in Show Site Photo save as JPG. HEIC is not accepted. |
| My Inbox keeps scans for | 7 days | Then cleared. Not recoverable. |
| Time before a new document shows in search | About 5 minutes |   |
| Search covers | Show in the picker only | Tick Search all shows to look in every show |
| Edit Fields | Your own documents, 24 hours from filing | Every field except Document Type and Show Code. After that, Request a Fix. |
| Check-out released automatically after | 12 hours | Changes not checked in are not saved. Administrator can release sooner. |
| Share Link expiry | 7 days default; choices 1, 3, 7, 14 | 14 days is the longest |
| Share Link recipients | One address per link | Opens only for that address. Turn a link off on the Links tab. |
| Delete | Off for all groups | Use Request a Fix |

**Sheet: TRN27 Exhibitors**

| Exhibitor list loaded for the Training Show |   |
|---|---|
| Booth No. | Exhibitor Name |
| 1218 | Copper Kettle Roasters |
| 1224 | Alder &amp; Finch Lighting |
| 1316 | Truckee Blade Works |
| 1402 | Sunline Awning Co. |
| 1410 | Pine Nut Trading Post |
| 1523 | Bristlecone Outdoor Furniture |
| 1608 | Ruby Valley Saddlery |
| 1715A | Meadowlark Textiles |
| N210 | Halcyon Fixture Group |
| N214 | Great Basin Tile Supply |

## Filewright\_screens.docx

[Open the file](inputs/Filewright_screens.docx) · Word document, 980 KB

#### Filewright 8.2 screens for the guide

Oscar Cruz, 12/10/2026. Taken in the Training Show (TRN27), so no real exhibitor data. The test login has every button. People only see or can use the buttons their group has (Permissions tab in the config export).

##### Screen 1: Sign in

(picture)

- Desk and dock computers: open the web address. Show tablets: tap Filewright Capture. Same username and password for both.

- Type username and password, then the 6-digit code from the text message, then Sign In.

- Forgot password? texts a reset link to the phone on file. If the phone number is wrong, I have to fix it.

- Sign out: round button with your initials, top right, then Sign Out. The same menu shows your 4-digit scan PIN.

##### Screen 2: Home

(picture)

- Show picker is at the top left. It opens on the last show that person used, so check it every time.

- The search box is on every page.

##### Screen 3: Search results

(picture)

- Click in the search box, type a booth number, exhibitor, company or word, press Enter. It looks at the fields and the words in the document.

- Put \* at the end for part of a word: Alder\*

- Filters on the left narrow the list. Click a column heading to sort. Click the document name to open it.

##### Screen 4: File a Document

(picture)

- Two ways in: File next to a scan in My Inbox, or File a Document in the left menu to pick a file from the computer.

- Pick Document Type first. The fields change with the type. Types your group can't file are not in the list.

- Red star = required. File stays grey until every red-star field is good. This picture shows what a bad booth number looks like.

- Filewright names the document by itself: show, type, booth or hall, date, number.

##### Screen 5: Open document

(picture)

- Always opens on the latest version. Click an older one on the Versions tab to see it.

- A padlock and a user ID next to the name means someone has it checked out. You can still open and download it.

- Edit Fields opens the same fields as filing. Change, then Save.

##### Screen 6: Check In

(picture)

- On the open document click Check Out. The button changes to Check In. Click it when you have the new copy, and this box opens.

- Add the new copy, fill in What changed?, click Check In. Plan Status only shows for floor plans.

- Undo Check Out puts it back with no change.

- Checked Out by Me in the left menu lists anything you still have out.

##### Screen 7: Share Link

(picture)

- Open the document, click Share Link, type one address, pick the days, Send Link. Filewright sends the email.

- Links tab on the document lists live links. Turn Off kills one.

##### Screen 8: My Inbox

(picture)

- At the desk or dock copier: tap Filewright, enter your own 4-digit scan PIN, pick One document per sheet (a stack of single-page forms) or All pages one document (one form with several pages), press Start.

- Scan shows in your My Inbox in about a minute. It is not in the show, and nobody else can see it, until you click File.

- Discard throws the scan away.

##### Screen 9: Filewright Capture on the tablet

(picture)

- Pick the show, tap Take Photo, add pages if needed, pick the type, fill in the fields, tap File.

- Works without Wi-Fi. Filed items wait in the queue and send when Wi-Fi is back. If you sign out with items in the queue they wait on that tablet until you sign back in on it.

- Search, open, Check Out and Check In work on the tablet too, but need Wi-Fi.

##### Screen 10: Request a Fix

(picture)

- On the open document click Request a Fix, pick a reason, say what it should be, Send Request. Comes to me. I do them the same day on move-in, show and move-out days, next business day otherwise.

- Card or personal data: send the request AND call me right away.

## RedMesa\_logo.png

[Open the file](inputs/RedMesa_logo.png) · picture, 31 KB

Picture, 1520 x 400 pixels (31 KB).

## ShowFiles\_cheat\_sheet\_2024\_OLD.pdf

[Open the file](inputs/ShowFiles_cheat_sheet_2024_OLD.pdf) · PDF, 83 KB

```
SHOW FILES CHEAT SHEET
Filewright 7  |  rev. 03/2024
1. SIGN IN
1. Open Filewright on the desktop
2. Email address + password
3. Pick Shows cabinet, then the show
folder
Forgot password? Call the help desk
2. ADD A DOCUMENT
1. Scan to the S: drive, SCANS folder
2. Rename it: SHOW-BOOTH-FORM
(example RVW24-#1140-ORDER)
3. Drag it into the show folder
4. Type the booth number, with the #
5. Click Save
3. FIND A DOCUMENT
1. Open the show folder
2. Open the folder for the form type
3. Sort by name
Or use Find, it looks in every show
4. NEW FLOOR PLAN
1. Add it like any document
2. Put REV and the number at the end of
the name
3. Move the old one to OLD PLANS
5. SEND TO AN EXHIBITOR
1. Right click, Email as attachment
2. Type the address, click Send
Over 10 MB? Ask the desk lead
6. OOPS
Wrong folder: drag it to the right one
Wrong file: right click, Delete
Stuck? Help desk 702-555-0178
```

## Show\_floor\_notes\_12-09.docx

[Open the file](inputs/Show_floor_notes_12-09.docx) · Word document, 38 KB

#### Show floor notes for the Filewright guide

Martha Mejia, from my call on Wednesday 12/9 with Ruth Andrews (desk), Marvin Green (dock), Charlotte Boudreaux (floor), Olga Vandenberg (operations) and Oscar.

##### Show Desk (Ruth)

- Orders, EAC forms, insurance certificates, hanging sign drawings and exhibitor letters come in over the counter or by email. File them the same shift. Nothing stays in a drawer overnight.

- Order forms are two pages. Page 2 is the card authorization. NEVER scan page 2. It goes in the lockbox for accounting. We had a scare in November.

- Exhibitor changes an order: file the new form as a new document and put REVISED in Comments. The order desk matches them up.

- New drawing for a hanging sign that is already in there: new version of the same document, not a second one.

- Exhibitor turns in the Material Handling Agreement at the desk. Desk files it. That is version 1.

- Only the desk sends links out to exhibitors and carriers. If dock or floor gets asked for a copy, send the person to the desk.

- Somebody asks for a certificate of insurance: get Ruth. Somebody asks for a damage report: get Charlotte. We don't send either one by link.

##### Dock (Marvin)

- One receiving report per shipment. Scan at the dock copier or take a photo with the dock tablet, before the end of the shift.

- Same for certified scale tickets.

- When the driver signs the Material Handling Agreement, the signed copy goes on top of the one the desk filed, as a new version. Same shift. If you can't find the desk's copy, ask the desk before you do anything else.

- Damaged freight: photos and the report together, as one Damage or Incident Report, before the freight moves.

##### Floor (Charlotte)

- Before you lay out anything, open the floor plan and check it says Fire Marshal Approved. If it says anything else, call Olga.

- If you have to move something on the floor, mark up the plan and check it in as a new version with Field Change - Pending. Olga's team picks it up from there. The approved version is still on the Versions tab.

- Labor tickets: get the exhibitor's signature, file before the end of the shift.

- Injury: call 911 or first aid first, then Charlotte, then do the report. Damage: file it within the hour.

- Ordinary photos are Show Site Photo. Anything broken or anyone hurt is a Damage or Incident Report.

##### What people call the paper

| They say                           | Filewright calls it         |
|------------------------------------|-----------------------------|
| order, carpet form, furniture form | Exhibitor Order Form        |
| EAC letter, contractor form        | EAC Authorization           |
| cert, COI, ACORD                   | Certificate of Insurance    |
| MHA, outbound, pink sheet          | Material Handling Agreement |
| receiver, dock sheet               | Freight Receiving Report    |
| scale ticket                       | Weight Ticket               |
| labor ticket, yellow sheet         | Labor Work Ticket           |
| incident, damage sheet             | Damage or Incident Report   |
| the plan, layout                   | Floor Plan                  |
| sign drawing, rigging plan         | Hanging Sign Plan           |

##### Who to call

| Problem                                                                                                              | Who                                                             | When                                                                              |
|----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------------------------|
| New login, temporary password, wrong phone number, locked document, wrong or duplicate document, card number scanned | Oscar Cruz, 702-555-0142                                        | Mon-Fri 7 am to 4 pm. On site every move-in, show and move-out day.               |
| Filewright will not open, error messages, how do I...                                                                | Basin Ridge help desk, 702-555-0178, support@basinridgedocs.com | Mon-Fri 7 am to 6 pm. Every day 6 am to 10 pm on move-in, show and move-out days. |
| Tablet, copier or Wi-Fi                                                                                              | Red Mesa IT, 702-555-0150                                       | Same hours as Oscar                                                               |

##### Training day, Monday 12/21

- Show Desk 9:00 to 10:00, Dock 10:30 to 11:30, Floor 1:00 to 2:00. Up to 12 people each, two to a computer, so 6 pairs. I have a projector.

- Practice should be the last 20 minutes of each hour. Everything in TRN27. Oscar resets it after each group, so every group starts from the contents list in this folder.

- The practice packet has the paper. Desk gets sheets 1, 2 and 3. Dock gets 4 and 5. Floor gets 6 and 7. Every pair gets its own set.

- Two pairs can't check out the same document, so split them up like this:

| Pair | Dock: booth for the signed MHA | Floor: hall for the marked-up plan |
|------|--------------------------------|------------------------------------|
| 1    | 1218                           | North                              |
| 2    | 1224                           | Central                            |
| 3    | 1402                           | South                              |
| 4    | 1410                           | West                               |
| 5    | 1523                           | Meeting Rooms                      |
| 6    | 1608                           | Outdoor Lot                        |

##### Look and feel

- Logo is in the folder. Our rust is A63D2F and the charcoal is 2E3338. Calibri is fine.

- I print guides on the office copier in black and white, so nothing should depend on color. The quick sheet goes to the print shop in color and gets laminated.

## TRN27\_contents.csv

[Open the file](inputs/TRN27_contents.csv) · CSV table, 6 KB

| Doc ID | Document | Document Type | Booth No. | Exhibitor Name | Hall | Order Category | EAC Company | Policy Expiration | Carrier | Weight (lb) | Ticket No. | Date Received | Work Date | Incident Date | Plan Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 900101 | TRN27\_FPL\_North\_20261102\_01 | Floor Plan |   |   | North |   |   |   |   |   |   |   |   |   | Fire Marshal Approved |
| 900102 | TRN27\_FPL\_Central\_20261102\_01 | Floor Plan |   |   | Central |   |   |   |   |   |   |   |   |   | Fire Marshal Approved |
| 900103 | TRN27\_FPL\_South\_20261102\_01 | Floor Plan |   |   | South |   |   |   |   |   |   |   |   |   | Submitted to Fire Marshal |
| 900104 | TRN27\_FPL\_West\_20261103\_01 | Floor Plan |   |   | West |   |   |   |   |   |   |   |   |   | Fire Marshal Approved |
| 900105 | TRN27\_FPL\_MeetingRooms\_20261103\_01 | Floor Plan |   |   | Meeting Rooms |   |   |   |   |   |   |   |   |   | Draft |
| 900106 | TRN27\_FPL\_OutdoorLot\_20261103\_01 | Floor Plan |   |   | Outdoor Lot |   |   |   |   |   |   |   |   |   | Fire Marshal Approved |
| 900107 | TRN27\_EOF\_1218\_20261104\_01 | Exhibitor Order Form | 1218 | Copper Kettle Roasters |   | Carpet |   |   |   |   |   |   |   |   |   |
| 900108 | TRN27\_EOF\_1218\_20261104\_02 | Exhibitor Order Form | 1218 | Copper Kettle Roasters |   | Furnishings |   |   |   |   |   |   |   |   |   |
| 900109 | TRN27\_EOF\_1402\_20261104\_01 | Exhibitor Order Form | 1402 | Sunline Awning Co. |   | Furnishings |   |   |   |   |   |   |   |   |   |
| 900110 | TRN27\_EOF\_1523\_20261105\_01 | Exhibitor Order Form | 1523 | Bristlecone Outdoor Furniture |   | Carpet |   |   |   |   |   |   |   |   |   |
| 900111 | TRN27\_EOF\_1523\_20261105\_02 | Exhibitor Order Form | 1523 | Bristlecone Outdoor Furniture |   | Labor |   |   |   |   |   |   |   |   |   |
| 900112 | TRN27\_EOF\_N210\_20261105\_01 | Exhibitor Order Form | N210 | Halcyon Fixture Group |   | Hanging Sign |   |   |   |   |   |   |   |   |   |
| 900113 | TRN27\_EOF\_1224\_20261106\_01 | Exhibitor Order Form | 1224 | Alder &amp; Finch Lighting |   | Carpet |   |   |   |   |   |   |   |   |   |
| 900114 | TRN27\_EOF\_1715A\_20261106\_01 | Exhibitor Order Form | 1715A | Meadowlark Textiles |   | Graphics |   |   |   |   |   |   |   |   |   |
| 900115 | TRN27\_EOF\_1402\_20261109\_01 | Exhibitor Order Form | 1402 | Sunline Awning Co. |   | Cleaning |   |   |   |   |   |   |   |   |   |
| 900116 | TRN27\_EOF\_1218\_20261110\_01 | Exhibitor Order Form | 1218 | Copper Kettle Roasters |   | Cleaning |   |   |   |   |   |   |   |   |   |
| 900117 | TRN27\_EAC\_1402\_20261105\_01 | EAC Authorization | 1402 | Sunline Awning Co. |   |   | Tri-County Display Labor Inc. |   |   |   |   |   |   |   |   |
| 900118 | TRN27\_EAC\_1523\_20261106\_01 | EAC Authorization | 1523 | Bristlecone Outdoor Furniture |   |   | Silver Sage I&amp;D Services |   |   |   |   |   |   |   |   |
| 900119 | TRN27\_EAC\_N210\_20261109\_01 | EAC Authorization | N210 | Halcyon Fixture Group |   |   | Lowline Exhibit Labor LLC |   |   |   |   |   |   |   |   |
| 900120 | TRN27\_COI\_NB\_20261105\_01 | Certificate of Insurance |   |   |   |   | Tri-County Display Labor Inc. | 12/31/2026 |   |   |   |   |   |   |   |
| 900121 | TRN27\_COI\_NB\_20261109\_01 | Certificate of Insurance |   |   |   |   | Silver Sage I&amp;D Services | 08/15/2027 |   |   |   |   |   |   |   |
| 900122 | TRN27\_COI\_NB\_20261109\_02 | Certificate of Insurance |   |   |   |   | Lowline Exhibit Labor LLC | 10/01/2027 |   |   |   |   |   |   |   |
| 900123 | TRN27\_RIG\_N210\_20261109\_01 | Hanging Sign Plan | N210 | Halcyon Fixture Group |   |   |   |   |   |   |   |   |   |   |   |
| 900124 | TRN27\_RIG\_N214\_20261110\_01 | Hanging Sign Plan | N214 | Great Basin Tile Supply |   |   |   |   |   |   |   |   |   |   |   |
| 900125 | TRN27\_COR\_1218\_20261110\_01 | Exhibitor Correspondence | 1218 | Copper Kettle Roasters |   |   |   |   |   |   |   |   |   |   |   |
| 900126 | TRN27\_COR\_N214\_20261111\_01 | Exhibitor Correspondence | N214 | Great Basin Tile Supply |   |   |   |   |   |   |   |   |   |   |   |
| 900127 | TRN27\_RCV\_1218\_20261112\_01 | Freight Receiving Report | 1218 | Copper Kettle Roasters |   |   |   |   | Overland Pass Freight | 2260 |   | 11/12/2026 |   |   |   |
| 900128 | TRN27\_RCV\_1402\_20261112\_01 | Freight Receiving Report | 1402 | Sunline Awning Co. |   |   |   |   | Basalt Motor Express | 945 |   | 11/12/2026 |   |   |   |
| 900129 | TRN27\_RCV\_1523\_20261112\_01 | Freight Receiving Report | 1523 | Bristlecone Outdoor Furniture |   |   |   |   | Juniper Van Lines | 5310 |   | 11/12/2026 |   |   |   |
| 900130 | TRN27\_RCV\_N210\_20261113\_01 | Freight Receiving Report | N210 | Halcyon Fixture Group |   |   |   |   | Overland Pass Freight | 3875 |   | 11/13/2026 |   |   |   |
| 900131 | TRN27\_RCV\_1608\_20261113\_01 | Freight Receiving Report | 1608 | Ruby Valley Saddlery |   |   |   |   | Basalt Motor Express | 610 |   | 11/13/2026 |   |   |   |
| 900132 | TRN27\_WTK\_NB\_20261113\_01 | Weight Ticket |   |   |   |   |   |   | Juniper Van Lines | 38640 | 448120 |   |   |   |   |
| 900133 | TRN27\_WTK\_NB\_20261113\_02 | Weight Ticket |   |   |   |   |   |   | Overland Pass Freight | 41220 | 448137 |   |   |   |   |
| 900134 | TRN27\_LBR\_1523\_20261113\_01 | Labor Work Ticket | 1523 | Bristlecone Outdoor Furniture |   |   |   |   |   |   |   |   | 11/13/2026 |   |   |
| 900135 | TRN27\_LBR\_1402\_20261114\_01 | Labor Work Ticket | 1402 | Sunline Awning Co. |   |   |   |   |   |   |   |   | 11/14/2026 |   |   |
| 900136 | TRN27\_LBR\_1218\_20261114\_01 | Labor Work Ticket | 1218 | Copper Kettle Roasters |   |   |   |   |   |   |   |   | 11/14/2026 |   |   |
| 900137 | TRN27\_DMG\_North\_20261114\_01 | Damage or Incident Report | N210 | Halcyon Fixture Group | North |   |   |   |   |   |   |   |   | 11/14/2026 |   |
| 900138 | TRN27\_PHO\_1218\_20261114\_01 | Show Site Photo | 1218 | Copper Kettle Roasters | Central |   |   |   |   |   |   |   |   |   |   |
| 900139 | TRN27\_PHO\_1523\_20261114\_01 | Show Site Photo | 1523 | Bristlecone Outdoor Furniture | Central |   |   |   |   |   |   |   |   |   |   |
| 900140 | TRN27\_PHO\_North\_20261114\_01 | Show Site Photo |   |   | North |   |   |   |   |   |   |   |   |   |   |
| 900141 | TRN27\_MHA\_1218\_20261118\_01 | Material Handling Agreement | 1218 | Copper Kettle Roasters |   |   |   |   | Overland Pass Freight |   |   |   |   |   |   |
| 900142 | TRN27\_MHA\_1224\_20261118\_01 | Material Handling Agreement | 1224 | Alder &amp; Finch Lighting |   |   |   |   | Juniper Van Lines |   |   |   |   |   |   |
| 900143 | TRN27\_MHA\_1402\_20261118\_01 | Material Handling Agreement | 1402 | Sunline Awning Co. |   |   |   |   | Basalt Motor Express |   |   |   |   |   |   |
| 900144 | TRN27\_MHA\_1410\_20261118\_01 | Material Handling Agreement | 1410 | Pine Nut Trading Post |   |   |   |   | Overland Pass Freight |   |   |   |   |   |   |
| 900145 | TRN27\_MHA\_1523\_20261118\_01 | Material Handling Agreement | 1523 | Bristlecone Outdoor Furniture |   |   |   |   | Juniper Van Lines |   |   |   |   |   |   |
| 900146 | TRN27\_MHA\_1608\_20261118\_01 | Material Handling Agreement | 1608 | Ruby Valley Saddlery |   |   |   |   | Basalt Motor Express |   |   |   |   |   |   |

… (more columns in the original file)

## TRN27\_practice\_packet.pdf

[Open the file](inputs/TRN27_practice_packet.pdf) · PDF, 181 KB

```
--- page 1 of 7 ---
Exhibitor Order Form: Furnishings
Training Show (TRN27)
Exhibitor
Alder & Finch Lighting 
Booth #
1224 
Booth size
10 x 20 
Date
12/18/2026 
Code
Item
Qty
Advance rate
Amount
F110
Draped table, 6 ft, black
2
$148.00
296.00
F204
Upholstered side chair
4
$86.50
346.00
F230
Counter stool
2
$112.00
224.00
F305
Wastebasket
1
$22.00
22.00
Subtotal
888.00
Orders received after the discount deadline are charged at the standard rate. Cancellations after move-in begins are
charged at 100%.
Authorized signature   P. Sample
SAMPLE - TRAINING ONLY
Form EOF-F, page 1 of 2
Practice sheet 1 of 7

--- page 2 of 7 ---
Payment Authorization
Goes with Exhibitor Order Form. All orders need a card on file.
Exhibitor
Alder & Finch Lighting 
Booth #
1224 
Card number
0000 0000 0000 0000 
Expires
00/00 
Name on card
P. Sample 
Billing ZIP
00000 
I authorize Red Mesa Exposition Services to charge this card for orders, material handling and labor
for the show named on page 1.
Cardholder signature   P. Sample
ACCOUNTING COPY. DO NOT SCAN. Place in lockbox at service desk.
SAMPLE - TRAINING ONLY
Form EOF-F, page 2 of 2
Practice sheet 2 of 7

--- page 3 of 7 ---
Certificate of Liability Insurance
Producer
Sample Insurance Agency
Las Vegas, NV
Date issued
12/14/2026
Insured
Crosscut Exhibit Installers LLC
North Las Vegas, NV
Certificate no.
TR-00318
Type of insurance
Policy no.
Effective
Expires
Limits
Commercial general
liability
GL-
000000
06/30/2026
06/30/2027
$1,000,000 each
occurrence
$2,000,000 aggregate
Automobile liability
CA-
000000
06/30/2026
06/30/2027
$1,000,000 combined
single limit
Workers compensation
WC-
000000
03/31/2026
03/31/2027
$1,000,000 each accident
Description of operations
Installation and dismantle of exhibits at Training Show (TRN27), booths 1224 and 1410. Red Mesa
Exposition Services is additional insured as respects general liability.
Certificate holder
Red Mesa Exposition Services, Las Vegas, NV
Authorized representative   A. Sample
SAMPLE - TRAINING ONLY
Certificate TR-00318
Practice sheet 3 of 7

--- page 4 of 7 ---
Freight Receiving Report
Training Show (TRN27)    Report no. RR-0412
Exhibitor
Truckee Blade Works 
Booth #
1316 / 1318 
Carrier
Basalt Motor Express 
Pro no.
77-204518 
Date received
12/18/2026 
Time in / out
7:40 / 8:15 
Pieces
Type
Condition
Weight (lb)
3
Crates
OK
1,420
1
Skid
OK
420
Total weight
1,840
Received by   Dock, door 6
Driver   R. Sample
SAMPLE - TRAINING ONLY
Form RCV-1
Practice sheet 4 of 7

--- page 5 of 7 ---
Material Handling Agreement: Driver-Signed Copy
Training Show (TRN27)    Outbound shipment
Pair no.
 
Booth # (write in your pair's booth)
 
Exhibitor (write in)
 
Carrier (write in)
 
Pieces
Description
Est. weight (lb)
2
Crates
980
1
Fiber case
110
Exhibitor signature
P. Sample 
Date
12/18/2026 
Driver signature
R. Sample 
Pickup date / time
12/18/2026   4:25 pm 
Trailer no.
5318 
Pieces loaded
3 
SAMPLE - TRAINING ONLY
Form MHA-2
Practice sheet 5 of 7

--- page 6 of 7 ---
Labor Work Ticket
Training Show (TRN27)    Ticket no. LT-2207
Exhibitor
Ruby Valley Saddlery 
Booth #
1608 
Work date
12/18/2026 
Type of work
Install 
Worker
Start
Stop
ST hrs
OT hrs
Worker 1
8:00
12:00
4.0
0
Worker 2
8:00
12:00
4.0
0
Total
8.0
0
Work done: Set 10 x 20 pop-up wall, 2 showcases
Exhibitor signature   P. Sample
SAMPLE - TRAINING ONLY
Form LBR-3
Practice sheet 6 of 7

--- page 7 of 7 ---
Marked-Up Floor Plan
Training Show (TRN27)
Pair no.
 
Hall (write in your pair's hall)
 
Date
12/18/2026 
A1
A2
A3
A4
A5
A6
B1
B2
B3
B4
B5
B6
C1
C2
C3
C4
C5
C6
D1
D2
D3
D4
D5
D6
B3 moved 2 ft for column
Aisles 10 ft typical. Keep exits and fire equipment clear.
SAMPLE - TRAINING ONLY
Field markup
Practice sheet 7 of 7
```

## helpdesk\_tickets\_Sep-Dec\_2026.csv

[Open the file](inputs/helpdesk_tickets_Sep-Dec_2026.csv) · CSV table, 13 KB

| Ticket | Opened | Client | User ID | Group | Current Show | Category | Subject | Description | Resolution | Minutes | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BR-26424 | 09/18/2026 09:11 | Red Mesa | FL-09 | Floor | HVR26 | Access | forgot password |   | Forgot password link, text code, done | 5 | Closed |
| BR-26427 | 09/18/2026 15:48 | Red Mesa | FL-08 | Floor | HVR26 | Access | no text code | Code not coming | Old phone number on file. Client admin updated. | 9 | Closed |
| BR-26442 | 09/19/2026 06:03 | Red Mesa | ES-13 | Show Desk | HVR26 | Search | MHA not in system | Carrier waiting, can't find the MHA | Wrong show selected. Walked user through picker at top left. | 8 | Closed |
| BR-26459 | 09/19/2026 07:05 | Red Mesa | ES-01 | Show Desk | HVR26 | Other | lost everything I typed | Went to help exhibitor, came back to sign-in page | 20 min idle sign-out. Form is not saved. | 6 | Closed |
| BR-26463 | 09/19/2026 08:15 | Red Mesa | ES-07 | Show Desk | HVR26 | Upload | Used to take # | Old version took the # sign, new one doesn't | Yes, changed with the September upgrade. No #. | 4 | Closed |
| BR-26470 | 09/19/2026 12:21 | Red Mesa | ES-09 | Show Desk | HVR26 | Other | can't share COI | Show manager wants COIs, Share Link is grey | COI can't be shared by link, by design. Referred to desk lead. | 9 | Closed |
| BR-26476 | 09/20/2026 09:28 | Red Mesa | ES-08 | Show Desk | HVR26 | Other | link expired again | Same exhibitor, third time | 14 day max. New link. | 6 | Closed |
| BR-26492 | 09/20/2026 15:41 | Red Mesa | FL-08 | Floor | HVR26 | Upload | greyed out | cant press File | Booth entered with # and space | 20 | Closed |
| BR-26496 | 09/21/2026 10:00 | Red Mesa | ES-13 | Show Desk | HVR26 | Other | New user | Two temps starting Monday | Sent to client admin. | 6 | Closed |
| BR-26512 | 09/21/2026 11:21 | Red Mesa | OP-03 | Operations | HVR26 | Other | report of all FPL | Wants list of plans by show | Exported from search. | 15 | Closed |
| BR-26519 | 09/22/2026 06:49 | Red Mesa | ES-09 | Show Desk | HVR26 | Other | kicked out | Logged out in middle of form | Idle timeout, 20 min. | 15 | Closed |
| BR-26529 | 09/22/2026 12:56 | Red Mesa | DK-05 | Dock | HVR26 | Upload | photo of report missing | Photo from dock tablet not in search | Signed out before queue hit 0. Signed back in, queue sent. | 10 | Closed |
| BR-26537 | 09/23/2026 12:24 | Red Mesa | FL-05 | Floor | HVR26 | Search | labor tickets | looking for labor tickets from Sunday | Wrong show in picker, fixed on phone | 6 | Closed |
| BR-26547 | 09/23/2026 13:39 | Red Mesa | ES-10 | Show Desk | HVR26 | Upload | Scanner not sending | Scan done, nothing under show | Was in My Inbox, never filed. | 12 | Closed |
| BR-26555 | 09/24/2026 08:02 | Red Mesa | DK-07 | Dock | HVR26 | Upload | RCV wont file | Red message under booth | Entered 2301-2305. Used lowest booth, rest in Comments. | 15 | Closed |
| BR-26560 | 09/24/2026 08:25 | Red Mesa | ES-09 | Show Desk | HVR26 | Upload | File button grey | Filled everything in, File button won't light up | Booth typed as #1140. Removed #. | 4 | Closed |
| BR-26574 | 09/24/2026 09:00 | Red Mesa | ES-01 | Show Desk | HVR26 | Upload | scan never showed up | Scanned 10 pages at desk copier, not in system | In My Inbox. Scans have to be filed from there. | 15 | Closed |
| BR-26577 | 09/25/2026 08:37 | Red Mesa | FL-09 | Floor | HVR26 | Upload | iPhone photo rejected | HEIC file emailed from own phone | JPG, PNG or PDF only. Use show tablet. | 10 | Closed |
| BR-26582 | 09/25/2026 17:11 | Red Mesa | ES-08 | Show Desk | HVR26 | Other | need doc removed | Scanned page 2 with card number | URGENT. Client admin removed within 10 min. Request a Fix, reason Card or personal data, and call. | 5 | Closed |
| BR-26589 | 09/26/2026 09:28 | Red Mesa | ES-02 | Show Desk | HVR26 | Upload | exhibitor name won't fill in | Name stays blank | Booth had a dash (S-410). Entered S410 and name filled. | 15 | Closed |
| BR-26605 | 09/26/2026 09:46 | Red Mesa | ES-07 | Show Desk | HVR26 | Upload | Booth number rejected | Says booth isn't valid but it is on the form | Typed 'Booth 815'. Numbers only, 815. | 10 | Closed |
| BR-26615 | 10/10/2026 08:02 | Red Mesa | ES-04 | Show Desk | CPX26 | Upload | order form | Will not file, booth field red | S-118 to S118 | 12 | Closed |
| BR-26632 | 10/10/2026 11:13 | Red Mesa | DK-03 | Dock | CPX26 | Other | system lost my docs | Filed 6, sees none | Picker on HVR26, user filed to CPX26. Nothing lost. | 9 | Closed |
| BR-26647 | 10/10/2026 15:03 | Red Mesa | ES-14 | Show Desk | CPX26 | Access | locked out | 5 wrong passwords | Waits 15 min or client admin. Waited. | 12 | Closed |
| BR-26659 | 10/11/2026 07:08 | Red Mesa | ES-02 | Show Desk | CPX26 | Upload | revised hanging sign plan | Exhibitor sent rev B, filed it new, Ops still looking at rev A | Checked in rev B as version 2 on the original. | 6 | Closed |
| BR-26674 | 10/11/2026 12:23 | Red Mesa | DK-10 | Dock | CPX26 | Access | temp password doesn't work | New hire, password from last week | Temp expired (72 hrs). Client admin reissued. | 4 | Closed |
| BR-26684 | 10/11/2026 12:58 | Red Mesa | DK-03 | Dock | CPX26 | Search | receiving reports missing | All my RCVs from yesterday are gone | On TRN27 from training. Switched show, all there. | 4 | Closed |
| BR-26687 | 10/12/2026 06:04 | Red Mesa | DK-04 | Dock | CPX26 | Upload | file button not working | grey button | # in front of booth number | 6 | Closed |
| BR-26696 | 10/12/2026 07:02 | Red Mesa | ES-01 | Show Desk | CPX26 | Upload | can't save | Form won't save the order | Booth No. had a space (N 212). Removed space. | 8 | Closed |
| BR-26708 | 10/12/2026 09:47 | Red Mesa | ES-12 | Show Desk | CPX26 | Search | Can't see booth 2214 orders | 3 orders filed, list is empty | Show picker on old show | 9 | Closed |
| BR-26717 | 10/12/2026 10:46 | Red Mesa | DK-10 | Dock | CPX26 | Access | can't log in | First day | Temp password expired. Reissued by client admin. | 12 | Closed |
| BR-26722 | 10/12/2026 17:35 | Red Mesa | ES-08 | Show Desk | CPX26 | Upload | Scans disappeared | Order forms scanned last week, gone | Purged at 7 days. Rescanned, 14 forms. | 20 | Closed |
| BR-26727 | 10/13/2026 15:28 | Red Mesa | DK-14 | Dock | CPX26 | Other | edit weight | typo in weight, filed an hour ago | Edit Fields, own doc under 24 hrs. Fixed. | 15 | Closed |
| BR-26737 | 10/14/2026 08:57 | Red Mesa | DK-12 | Dock | CPX26 | Other | wrong type | Filed weight ticket as receiving report | Type can't be changed after filing. Request a Fix. | 6 | Closed |
| BR-26752 | 10/15/2026 09:40 | Red Mesa | ES-01 | Show Desk | CPX26 | Other | delete button? | Filed to wrong show, how to delete | No delete. Request a Fix, reason Wrong show or booth. | 10 | Closed |
| BR-26767 | 10/15/2026 11:26 | Red Mesa | DK-14 | Dock | CPX26 | Upload | where do scans go | Scanned receiving reports, can't search them | My Inbox &gt; File. 9 waiting. | 15 | Closed |
| BR-26774 | 10/15/2026 17:38 | Red Mesa | DK-09 | Dock | CPX26 | Access | checked out by mistake | Only wanted to look at it | Undo Check Out. Told user just open it to read. | 6 | Closed |
| BR-26782 | 10/16/2026 08:55 | Red Mesa | FL-09 | Floor | CPX26 | Upload | Floor Plan not in my list | Wants to upload marked-up plan | Open existing plan, Check Out, Check In with status Field Change - Pending. | 6 | Closed |
| BR-26788 | 10/16/2026 12:33 | Red Mesa | ES-04 | Show Desk | CPX26 | Search | Where are last show's COIs | Wants the COI from previous show for same EAC | Ticked Search all shows. Found. | 9 | Closed |
| BR-26795 | 10/17/2026 08:05 | Red Mesa | ES-06 | Show Desk | CPX26 | Search | cant find order form | Exhibitor at desk, order form filed this morning, search shows nothing | Show picker was on HVR26. Switched to CPX26, found it. | 20 | Closed |
| BR-26807 | 10/17/2026 09:43 | Red Mesa | ES-04 | Show Desk | CPX26 | Search | cannot find exhibitor | Exhibitor did both shows, only one show comes up | Explained Search all shows tick box. | 6 | Closed |
| BR-26815 | 10/17/2026 11:15 | Red Mesa | ES-02 | Show Desk | CPX26 | Upload | missing scan | Scan from last week not in inbox | Over 7 days, inbox cleared it. Rescanned from paper. | 6 | Closed |
| BR-26824 | 10/30/2026 06:30 | Red Mesa | ES-03 | Show Desk | MTA26 | Search | search returns 0 | Types booth number, 0 results. Says doc exists. | Picker still on last show. Changed show. | 5 | Closed |
| BR-26834 | 10/30/2026 07:05 | Red Mesa | ES-07 | Show Desk | MTA26 | Access | padlock? | what does the padlock mean | Somebody has it checked out. Can still open and read it. | 5 | Closed |
| BR-26849 | 10/30/2026 07:30 | Red Mesa | DK-14 | Dock | MTA26 | Other | no share button | Carrier wants copy of weight ticket | Dock does not have Share Link. Ask the desk. | 10 | Closed |
| BR-26855 | 10/30/2026 08:50 | Red Mesa | ES-04 | Show Desk | MTA26 | Other | Exhibitor can't open link | Forwarded to her boss, boss can't open | Link only opens for address it was made for. New link for boss. | 10 | Closed |
| BR-26857 | 10/31/2026 08:16 | Red Mesa | DK-02 | Dock | MTA26 | Upload | signed MHA | Filed driver-signed MHA, now there are 2 | Should be Check Out / Check In on first one. Sent to client admin to merge. | 6 | Closed |
| BR-26870 | 10/31/2026 12:20 | Red Mesa | FL-14 | Floor | MTA26 | Access | Locked | account locked | Auto unlock 15 min | 9 | Closed |
| BR-26875 | 11/01/2026 07:04 | Red Mesa | DK-12 | Dock | MTA26 | Upload | all in one file | 25 receiving reports came in as one document | Needs 'One document per sheet' on copier. Rescanned. | 15 | Closed |
| BR-26887 | 11/04/2026 12:02 | Red Mesa | DK-09 | Dock | MTA26 | Upload | check out button grey | MHA for 1931 | User had it checked out himself on another tablet. Checked in. | 6 | Closed |
| BR-26891 | 11/04/2026 13:05 | Red Mesa | ES-08 | Show Desk | MTA26 | Other | keeps signing me out |   | 20 min idle. Security setting, can't change. | 5 | Closed |
| BR-26893 | 11/05/2026 06:55 | Red Mesa | ES-01 | Show Desk | MTA26 | Other | link dead | Exhibitor says link expired | 7-day default. Made new link, 14 days. | 15 | Closed |
| BR-26910 | 11/05/2026 13:24 | Red Mesa | FL-03 | Floor | MTA26 | Search | Floor plan wrong hall numbers | Plan on tablet doesn't match the floor | Was looking at last month's show. Changed show picker. | 6 | Closed |
| BR-26917 | 11/05/2026 14:37 | Red Mesa | DK-02 | Dock | MTA26 | Other | have to start over | Form cleared | Timed out. Scan was still in My Inbox, refiled. | 6 | Closed |
| BR-26924 | 11/06/2026 06:39 | Red Mesa | FL-14 | Floor | MTA26 | Other | fix booth no. | Wrong booth on yesterday's ticket | Past 24 hrs, Edit Fields gone. Request a Fix. | 6 | Closed |
| BR-26935 | 11/06/2026 07:55 | Red Mesa | DK-11 | Dock | MTA26 | Upload | no MHA in type list | MHA not in my list when I file | By design. Dock adds the signed copy with Check Out, then Check In. Talked through steps. | 5 | Closed |
| BR-26938 | 11/06/2026 13:42 | Red Mesa | FL-03 | Floor | MTA26 | Search | no floor plan | Says no floor plan for South hall | Was in CPX26. Picked MTA26, plan is there. | 12 | Closed |
| BR-26942 | 11/06/2026 13:47 | Red Mesa | ES-13 | Show Desk | MTA26 | Other | duplicate | Filed same form twice | Request a Fix, Duplicate. | 5 | Closed |
| BR-26954 | 11/06/2026 16:29 | Red Mesa | FL-07 | Floor | MTA26 | Access | Locked floor plan | Need to mark up, locked | Waits for check in, or releases itself at 12 hrs. Client admin released. | 12 | Closed |

… (21 more rows in the original file)
