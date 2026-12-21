# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DD-04\_Digital\_Delivery\_Standard.pdf

[Open the file](inputs/DD-04_Digital_Delivery_Standard.pdf) · PDF, 27 KB

```
--- page 1 of 3 ---
DD-04 Institutional Digital Delivery Standard, Rev. 7
Page 1
DD-04 Institutional Digital Delivery Standard
Revision 7, effective January 5, 2026. Owner: Kayla Esposito, Director of Digital Operations. Applies to every file
delivery made under a Digital Site License.
1. The weekly run
Institutional deliveries go out every Tuesday at 7:00 AM Pacific. Each run consists of one transfer job file (CSV,
Appendix A) and one delivery manifest (PDF, Section 7) for each order in the run. The loader reads the job file,
copies each asset from the vault under its delivered name, places the manifest at the top of the order folder, and
sends the delivery notice to the notify address. Manifests are not listed in the job file.
2. Which order lines go in the run
Code
Product
Handled by
DSL1, DSL3, DSL5
Digital Site License, 1, 3 or 5 years
This run
DSLP
Digital Site License in perpetuity (life of the file format)
This run
STR1, STR3
Hosted streaming, 1 or 3 years
Streaming portal, provisioned
automatically overnight
DVD
Disc
Warehouse
Only orders with status Released are delivered. One set of files is sent per order, whatever the number of sites
licensed; the number of sites is stated on the manifest.
3. Files supplied for each title
Send only assets with vault status Current. Guides and MARC records are not reissued with a new version of the
film, so they keep their original version number. For every part of the title, send:
Vault kind
What to send
FEATURE
One MP4 for each part: the highest resolution in the vault that is within both the maximum resolution
and the maximum file size on the customer's profile. 1 GB = 1,000,000,000 bytes. A blank maximum
file size means no limit. Older titles exist only at 480p.
FEATURE-AD
Audio-described version, where the profile shows Audio Desc. = Y and one exists. Sent in addition to
the feature, at the same resolution, or at the highest resolution held if the feature goes at 2160p.
CAPTION
Every language held, in the caption format on the profile. Where the vault holds only one caption
format for a title, send that one.
TRANSCRIPT, GUIDE
Always, where they exist.
MARC
Where the profile shows MARC = Y.
MEZZ, TRAILER
Never. Mezzanine masters do not leave the vault; trailers are storefront assets.
A written instruction on the order takes precedence over the profile for that order only.
4. Delivered names and folders
Each order has one folder named with its order number, containing one folder for each title code. Vault names are
never shown to customers. A caption file carries the same base name as the feature it belongs to, followed by the
language code, so that players attach it automatically.

--- page 2 of 3 ---
DD-04 Institutional Digital Delivery Standard, Rev. 7
Page 2
File
Delivered name
Example
Feature
{title}_{res}.mp4
AQ-1160_1080p.mp4
Feature, multi-part
{title}_P{n}_{res}.mp4
AQ-1290_P2_720p.mp4
Audio-described
feature name + _AD
AQ-1221_1080p_AD.mp4
Caption
feature name + .{lang}.{srt or vtt}
AQ-1290_P2_720p.es.vtt
Transcript
{title}_transcript.pdf
AQ-1160_transcript.pdf
Guide
{title}_guide.pdf
AQ-1221_guide.pdf
MARC record
{title}.mrc
AQ-1160.mrc
5. Routes and packages
SFTP. The whole order is one package, pushed to the destination on the profile. There is no expiry date or
download limit.
LINK. The order is delivered as an expiring link through get.alderquaymedia.com, and the destination is entered as
PORTAL. Links expire 14 calendar days after the run date, or 30 calendar days for K-12 accounts. Each file may be
downloaded 5 times, or 10 times for K-12 accounts.
A LINK package may not exceed 25,000,000,000 bytes. Where an order is larger, divide it by title, never within a
title: take the titles in title code order and begin a new package when the next title would carry the current package
over the limit. Package IDs are the order number with a letter: SO-26-0123-A, SO-26-0123-B. An order with one
package uses -A.
6. License terms and renewals
A new license begins on the run date, unless the order requests a later start. Files still go in the current run where
the start is later, so that the customer can ingest and catalog them in advance. The term ends on the day before the
anniversary of its start. Perpetual licenses have no end date.
A renewal runs on without a gap: the new term begins on the day after the current term ends in the delivery log,
even if that day has passed. The most recent log entry for the account and title is the one that counts. On a renewal,
files are sent only if the Current feature version is newer than the version the customer holds; the customer then
receives the complete set for the title. Otherwise nothing is transferred, and the line appears on the manifest with its
new dates and the remark "Renewed; files already held (vn)".
7. Delivery manifest
The manifest is the customer's record of what was supplied and on what terms. It is named {order
number}_manifest.pdf, on US Letter, with the company logo, and gives:
•
order number, customer PO number, licensee, account number and delivery date;
•
the route and destination and, for links, the expiry date and download limit;
•
a license table: title code, title, license, new or renewal, sites, term start, term end, and any remark (only lines
handled in this run are shown);
•
a file table, by title: delivered name, description (for example "Captions, Spanish" or "Feature, part 2, 1080p"),
size and MD5 checksum, with the number of files and total size. Where there is more than one package, show
which files are in each;
•
the license statement or statements below that apply, and the contact line.
Term license (DSL1, DSL3, DSL5):
"For the term shown, the licensee may store these files on a closed, password-protected server and make
them available to its own students, staff, faculty and registered patrons at the licensed sites. The files may

--- page 3 of 3 ---
DD-04 Institutional Digital Delivery Standard, Rev. 7
Page 3
not be placed on the open web, resold, broadcast or passed to a third party. At the end of the term all copies
must be deleted unless the license has been renewed."
Perpetual license (DSLP):
"The licensee may store these files on a closed, password-protected server and make them available to its
own students, staff, faculty and registered patrons at the licensed sites for the life of the file format. The files
may not be placed on the open web, resold, broadcast or passed to a third party. Conversion to a later
format requires our written consent."
Contact line: Alder Quay Media Digital Fulfillment, delivery@alderquaymedia.com, 206-555-0142. Please check
the files against the MD5 values above and report any fault within 30 days.
8. License changes
Order lines other than those in Section 2, and any change of licensee or site count after delivery, go to Institutional
Sales before anything is sent.
Appendix A. Transfer job file
File name transfer_job_{run date}.csv. UTF-8, comma-separated, one header row, one row for each file transferred.
Rows are in order number, then title code, then asset ID. Dates are YYYY-MM-DD. Sizes are whole bytes without
separators. Leave a field empty where it does not apply.
Column
Content
run_date
Date of the run
order_no
Order number
package_id
Order number and package letter
route
SFTP or LINK
destination
SFTP address from the profile, or PORTAL
notify_email
Address for the delivery notice: the profile address unless the order or Institutional Sales gives
another
asset_id
Vault asset ID
vault_path
Full path from the vault index
delivered_path
{order number}/{title code}/{delivered name}
size_bytes
From the vault index
md5
From the vault index
link_expires
LINK only
max_downloads
LINK only
Revision history
Rev.
Date
Change
By
7
01/05/2026
LINK package limit lowered from 40 GB to 25 GB. Perpetual statement
reworded.
K. Esposito
6
06/17/2024
Audio-described versions added to the standard set where requested.
K. Esposito
5
09/12/2022
Caption files named to match the feature.
T. Okafor
```

## aqm\_logo.png

[Open the file](inputs/aqm_logo.png) · picture, 16 KB

Picture, 900 x 220 pixels (16 KB).

## customer\_delivery\_profiles.xlsx

[Open the file](inputs/customer_delivery_profiles.xlsx) · Excel workbook, 8 KB

**Sheet: Profiles**

| Institutional delivery profiles |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 03/16/2026. Maintained by Digital Fulfillment. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account No | Licensee | City | Account Type | Route | Destination | Notify E-mail | Max Resolution | Max File (GB) | Caption Format | MARC | Audio Desc. | Sales Rep | Remarks |
| C-2041 | Tolmie State University Libraries | Olympia, WA | Higher ed | SFTP | sftp://ingest.tolmiestate.edu/incoming/aqm/ | mediacollections@tolmiestate.edu | 1080p |   | SRT | Y | N | William Warren | Key auth; key renewed 10/2025 |
| C-2058 | Lake Wenas College | Yakima, WA | Higher ed | LINK | PORTAL | library.media@lakewenas.edu | 1080p |   | SRT | Y | N | Aaron Price |   |
| C-2077 | Skagit Flats Community College | Mount Vernon, WA | Higher ed | LINK | PORTAL | elearning@skagitflats.edu | 1080p | 4 | VTT | Y | Y | William Warren | LMS refuses uploads over 4 GB |
| C-2090 | Methow Valley Library District | Winthrop, WA | Public library | LINK | PORTAL | digital@methowlibraries.org | 720p |   | SRT | Y | N | Zachary Garza |   |
| C-2103 | Port Gardner Public Library | Everett, WA | Public library | LINK | PORTAL | collections@portgardnerlibrary.org | 720p |   | SRT | Y | N | Zachary Garza |   |
| C-2118 | Rainier Foothills School District | Enumclaw, WA | K-12 | LINK | PORTAL | edtech@rainierfoothills.k12.wa.us | 720p | 4 | VTT | N | Y | Aaron Price | Firewall allows get.alderquaymedia.com only |
| C-2139 | Blue Heron Hospice Network | Bellingham, WA | Health care | LINK | PORTAL | education@blueheronhospice.org | 1080p |   | SRT | N | N | Aaron Price |   |
| C-2166 | Harbor Point Health System | Tacoma, WA | Health care | SFTP | sftp://xfer.harborpointhealth.org/vendors/alderquay/ | learning.systems@harborpointhealth.org | 1080p |   | SRT | N | Y | Aaron Price | Allow-listed from our fixed IP |
| C-2190 | Willamette Crossing University | Salem, OR | Higher ed | SFTP | sftp://media-in.wcrossing.edu/aqm/ | av.archive@wcrossing.edu | 2160p |   | SRT | Y | Y | William Warren |   |
| C-2204 | Olympic Crest College | Port Angeles, WA | Higher ed | LINK | PORTAL | mediaservices@olympiccrest.edu | 1080p |   | SRT | Y | N | William Warren |   |
| C-2217 | Deschutes Rim School District | Redmond, OR | K-12 | LINK | PORTAL | library.services@deschutesrim.k12.or.us | 720p |   | SRT | N | N | Zachary Garza |   |
| C-2231 | Palouse Ridge University | Pullman, WA | Higher ed | SFTP | sftp://libstore.palouseridge.edu/vendor-drop/aqm/ | streaming.reserves@palouseridge.edu | 1080p |   | VTT | Y | N | William Warren |   |
| C-2250 | Kootenai Valley School District | Bonners Ferry, ID | K-12 | LINK | PORTAL | techsupport@kootenaivalleysd.org | 1080p |   | SRT | N | N | Zachary Garza |   |
| C-2263 | Columbia Gorge Library Consortium | Hood River, OR | Public library | LINK | PORTAL | eresources@gorgelibraries.org | 1080p |   | SRT | Y | Y | Zachary Garza | 5 member libraries, one shared server |
| C-2271 | Snoqualmie Trades Institute | North Bend, WA | Higher ed | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | 720p |   | VTT | N | N | Aaron Price |   |
| C-2288 | Cedar Narrows Behavioral Health | Bremerton, WA | Health care | LINK | PORTAL | staffdev@cedarnarrows.org | 1080p |   | VTT | N | N | Aaron Price |   |
| C-2302 | Bitterroot Valley College | Hamilton, MT | Higher ed | SFTP | sftp://drop.bitterrootvalley.edu/media/aqm/ | library@bitterrootvalley.edu | 720p |   | VTT | Y | N | William Warren |   |
| C-2315 | Elliott Point Maritime Training Center | Seattle, WA | Vocational | LINK | PORTAL | courseware@elliottpoint.org | 1080p |   | SRT | N | N | Aaron Price |   |
| C-2324 | Grays Harbor Technical Academy | Aberdeen, WA | Vocational | LINK | PORTAL | instruction@ghtechacademy.org | 1080p | 4 | SRT | N | N | Zachary Garza |   |

## delivery\_log\_2020-2026.csv

[Open the file](inputs/delivery_log_2020-2026.csv) · CSV table, 12 KB

| run\_date | order\_no | account\_no | licensee | title\_code | license | action | feature\_version\_held | term\_start | term\_end |
|---|---|---|---|---|---|---|---|---|---|
| 2020-09-01 | SO-20-0967 | C-2324 | Grays Harbor Technical Academy | AQ-1019 | DSL5 | DELIVERED | v1 | 2020-09-01 | 2025-08-31 |
| 2020-09-01 | SO-20-0969 | C-2041 | Tolmie State University Libraries | AQ-1133 | DSL5 | DELIVERED | v1 | 2020-09-01 | 2025-08-31 |
| 2020-10-13 | SO-20-1137 | C-2090 | Methow Valley Library District | AQ-1019 | DSL3 | DELIVERED | v1 | 2020-10-13 | 2023-10-12 |
| 2020-11-03 | SO-20-1220 | C-2217 | Deschutes Rim School District | AQ-1221 | DSL3 | DELIVERED | v1 | 2020-11-03 | 2023-11-02 |
| 2020-11-10 | SO-20-1247 | C-2271 | Snoqualmie Trades Institute | AQ-1188 | DSL3 | DELIVERED | v1 | 2020-11-10 | 2023-11-09 |
| 2020-11-10 | SO-20-1247 | C-2271 | Snoqualmie Trades Institute | AQ-1204 | DSLP | DELIVERED | v1 | 2020-11-10 | PERPETUAL |
| 2021-03-30 | SO-21-0348 | C-2139 | Blue Heron Hospice Network | AQ-1247 | DSL1 | DELIVERED | v1 | 2021-03-30 | 2022-03-29 |
| 2021-03-30 | SO-21-0352 | C-2041 | Tolmie State University Libraries | AQ-1247 | DSL3 | DELIVERED | v1 | 2021-03-30 | 2024-03-29 |
| 2021-04-27 | SO-21-0463 | C-2231 | Palouse Ridge University | AQ-1160 | DSL3 | DELIVERED | v1 | 2021-04-27 | 2024-04-26 |
| 2021-05-04 | SO-21-0492 | C-2324 | Grays Harbor Technical Academy | AQ-1133 | DSLP | DELIVERED | v1 | 2021-05-04 | PERPETUAL |
| 2021-05-11 | SO-21-0514 | C-2271 | Snoqualmie Trades Institute | AQ-0387 | DSL5 | DELIVERED | v1 | 2021-05-11 | 2026-05-10 |
| 2021-05-11 | SO-21-0514 | C-2271 | Snoqualmie Trades Institute | AQ-1263 | DSL3 | DELIVERED | v1 | 2021-05-11 | 2024-05-10 |
| 2021-05-18 | SO-21-0543 | C-2139 | Blue Heron Hospice Network | AQ-1188 | DSL3 | DELIVERED | v1 | 2021-05-18 | 2024-05-17 |
| 2021-05-18 | SO-21-0549 | C-2288 | Cedar Narrows Behavioral Health | AQ-1107 | DSL3 | DELIVERED | v1 | 2021-05-18 | 2024-05-17 |
| 2021-05-18 | SO-21-0549 | C-2288 | Cedar Narrows Behavioral Health | AQ-1247 | DSL3 | DELIVERED | v1 | 2021-05-18 | 2024-05-17 |
| 2021-07-27 | SO-21-0819 | C-2103 | Port Gardner Public Library | AQ-1042 | DSL3 | DELIVERED | v1 | 2021-07-27 | 2024-07-26 |
| 2021-07-27 | SO-21-0819 | C-2103 | Port Gardner Public Library | AQ-1204 | DSLP | DELIVERED | v1 | 2021-07-27 | PERPETUAL |
| 2021-07-27 | SO-21-0819 | C-2103 | Port Gardner Public Library | AQ-1263 | DSL3 | DELIVERED | v1 | 2021-07-27 | 2024-07-26 |
| 2021-07-27 | SO-21-0825 | C-2118 | Rainier Foothills School District | AQ-0512 | DSL1 | DELIVERED | v1 | 2021-07-27 | 2022-07-26 |
| 2021-07-27 | SO-21-0825 | C-2118 | Rainier Foothills School District | AQ-0866 | DSL1 | DELIVERED | v1 | 2021-07-27 | 2022-07-26 |
| 2021-09-07 | SO-21-0989 | C-2190 | Willamette Crossing University | AQ-0866 | DSL3 | DELIVERED | v1 | 2021-09-07 | 2024-09-06 |
| 2021-09-07 | SO-21-0989 | C-2190 | Willamette Crossing University | AQ-1042 | DSL3 | DELIVERED | v1 | 2021-09-07 | 2024-09-06 |
| 2021-09-28 | SO-21-1073 | C-2302 | Bitterroot Valley College | AQ-1107 | DSL3 | DELIVERED | v1 | 2021-09-28 | 2024-09-27 |
| 2021-09-28 | SO-21-1073 | C-2302 | Bitterroot Valley College | AQ-1133 | DSL3 | DELIVERED | v1 | 2021-09-28 | 2024-09-27 |
| 2021-09-28 | SO-21-1073 | C-2302 | Bitterroot Valley College | AQ-1290 | DSL3 | DELIVERED | v1 | 2021-09-28 | 2024-09-27 |
| 2022-03-15 | SO-22-0290 | C-2324 | Grays Harbor Technical Academy | AQ-1188 | DSL1 | DELIVERED | v1 | 2022-03-15 | 2023-03-14 |
| 2022-03-15 | SO-22-0290 | C-2324 | Grays Harbor Technical Academy | AQ-1204 | DSL5 | DELIVERED | v1 | 2022-03-15 | 2027-03-14 |
| 2022-03-15 | SO-22-0290 | C-2324 | Grays Harbor Technical Academy | AQ-1221 | DSL1 | DELIVERED | v1 | 2022-03-15 | 2023-03-14 |
| 2022-03-22 | SO-22-0317 | C-2302 | Bitterroot Valley College | AQ-0387 | DSL5 | DELIVERED | v1 | 2022-03-22 | 2027-03-21 |
| 2022-03-22 | SO-22-0317 | C-2302 | Bitterroot Valley College | AQ-1160 | DSL1 | DELIVERED | v1 | 2022-03-22 | 2023-03-21 |
| 2022-03-22 | SO-22-0317 | C-2302 | Bitterroot Valley College | AQ-1221 | DSL5 | DELIVERED | v1 | 2022-03-22 | 2027-03-21 |
| 2022-03-29 | SO-22-0347 | C-2118 | Rainier Foothills School District | AQ-1302 | DSLP | DELIVERED | v1 | 2022-03-29 | PERPETUAL |
| 2022-04-26 | SO-22-0461 | C-2204 | Olympic Crest College | AQ-1133 | DSL5 | DELIVERED | v1 | 2022-04-26 | 2027-04-25 |
| 2022-04-26 | SO-22-0461 | C-2204 | Olympic Crest College | AQ-1188 | DSL3 | DELIVERED | v1 | 2022-04-26 | 2025-04-25 |
| 2022-04-26 | SO-22-0461 | C-2204 | Olympic Crest College | AQ-1290 | DSL5 | DELIVERED | v1 | 2022-04-26 | 2027-04-25 |
| 2022-05-03 | SO-22-0489 | C-2204 | Olympic Crest College | AQ-0512 | DSL3 | DELIVERED | v1 | 2022-05-03 | 2025-05-02 |
| 2022-05-31 | SO-22-0599 | C-2118 | Rainier Foothills School District | AQ-1019 | DSLP | DELIVERED | v1 | 2022-05-31 | PERPETUAL |
| 2022-05-31 | SO-22-0599 | C-2118 | Rainier Foothills School District | AQ-1133 | DSL3 | DELIVERED | v1 | 2022-05-31 | 2025-05-30 |
| 2022-05-31 | SO-22-0599 | C-2118 | Rainier Foothills School District | AQ-1204 | DSL3 | DELIVERED | v1 | 2022-05-31 | 2025-05-30 |
| 2022-07-26 | SO-22-0821 | C-2058 | Lake Wenas College | AQ-1290 | DSL1 | DELIVERED | v1 | 2022-07-26 | 2023-07-25 |
| 2022-08-02 | SO-22-0847 | C-2302 | Bitterroot Valley College | AQ-1247 | DSLP | DELIVERED | v1 | 2022-08-02 | PERPETUAL |
| 2022-09-13 | SO-22-1015 | C-2118 | Rainier Foothills School District | AQ-0387 | DSL5 | DELIVERED | v1 | 2022-09-13 | 2027-09-12 |
| 2022-09-13 | SO-22-1015 | C-2118 | Rainier Foothills School District | AQ-1160 | DSL3 | DELIVERED | v1 | 2022-09-13 | 2025-09-12 |
| 2022-09-13 | SO-22-1015 | C-2118 | Rainier Foothills School District | AQ-1290 | DSL3 | DELIVERED | v1 | 2022-09-13 | 2025-09-12 |
| 2022-10-04 | SO-22-1096 | C-2090 | Methow Valley Library District | AQ-0512 | DSL3 | DELIVERED | v1 | 2022-10-04 | 2025-10-03 |
| 2022-11-15 | SO-22-1262 | C-2103 | Port Gardner Public Library | AQ-1160 | DSL5 | DELIVERED | v1 | 2022-11-15 | 2027-11-14 |
| 2022-11-15 | SO-22-1262 | C-2103 | Port Gardner Public Library | AQ-1318 | DSL3 | DELIVERED | v1 | 2022-11-15 | 2025-11-14 |
| 2022-11-29 | SO-22-1314 | C-2231 | Palouse Ridge University | AQ-1247 | DSL3 | DELIVERED | v1 | 2022-11-29 | 2025-11-28 |
| 2022-12-13 | SO-22-1375 | C-2139 | Blue Heron Hospice Network | AQ-1107 | DSLP | DELIVERED | v1 | 2022-12-13 | PERPETUAL |
| 2023-01-03 | SO-23-0012 | C-2090 | Methow Valley Library District | AQ-1263 | DSL1 | DELIVERED | v1 | 2023-01-03 | 2024-01-02 |
| 2023-01-03 | SO-23-0013 | C-2315 | Elliott Point Maritime Training Center | AQ-1107 | DSL1 | DELIVERED | v1 | 2023-01-03 | 2024-01-02 |
| 2023-01-17 | SO-23-0067 | C-2217 | Deschutes Rim School District | AQ-0512 | DSL3 | DELIVERED | v1 | 2023-01-17 | 2026-01-16 |
| 2023-01-17 | SO-23-0067 | C-2217 | Deschutes Rim School District | AQ-1160 | DSL3 | DELIVERED | v1 | 2023-01-17 | 2026-01-16 |
| 2023-03-07 | SO-23-0266 | C-2103 | Port Gardner Public Library | AQ-1133 | DSL3 | DELIVERED | v1 | 2023-03-07 | 2026-03-06 |
| 2023-03-28 | SO-23-0341 | C-2041 | Tolmie State University Libraries | AQ-1019 | DSL3 | DELIVERED | v1 | 2023-03-28 | 2026-03-27 |
| 2023-03-28 | SO-23-0341 | C-2041 | Tolmie State University Libraries | AQ-1160 | DSL3 | DELIVERED | v1 | 2023-03-28 | 2026-03-27 |
| 2023-04-04 | SO-23-0358 | C-2231 | Palouse Ridge University | AQ-1204 | DSL3 | DELIVERED | v1 | 2023-04-04 | 2026-04-03 |
| 2023-05-09 | SO-23-0507 | C-2190 | Willamette Crossing University | AQ-1188 | DSLP | DELIVERED | v1 | 2023-05-09 | PERPETUAL |
| 2023-05-16 | SO-23-0541 | C-2302 | Bitterroot Valley College | AQ-0866 | DSL1 | DELIVERED | v2 | 2023-05-16 | 2024-05-15 |

… (56 more rows in the original file)

## order\_queue\_2026-03-16.xlsx

[Open the file](inputs/order_queue_2026-03-16.xlsx) · Excel workbook, 10 KB

**Sheet: Queue**

| Institutional order queue |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 03/16/2026 3:12 PM by K. Li. All open orders, all formats. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order No | Order Date | Status | Account No | Licensee | PO No | Line | Title Code | Title | License / Format | New / Renewal | Sites | Requested Start | Line Total (USD) | Sales Rep | Order Notes |
| SO-26-0288 | 2026-03-09 | Released | C-2041 | Tolmie State University Libraries | TSU-L26-00714 | 1 | AQ-1019 | After the Slide: Living with Unstable Ground | DSL3 | Renewal | 1 |   | 345 | William Warren |   |
| SO-26-0288 | 2026-03-09 | Released | C-2041 | Tolmie State University Libraries | TSU-L26-00714 | 2 | AQ-1160 | Ferry Workers | DSL3 | Renewal | 1 |   | 345 | William Warren |   |
| SO-26-0288 | 2026-03-09 | Released | C-2041 | Tolmie State University Libraries | TSU-L26-00714 | 3 | AQ-1394 | Basalt: A Geology of the Columbia Plateau | DSL3 | New | 1 |   | 345 | William Warren |   |
| SO-26-0288 | 2026-03-09 | Released | C-2041 | Tolmie State University Libraries | TSU-L26-00714 | 4 | AQ-1188 | De-escalation at the Front Desk | STR1 | New | 1 |   | 160 | William Warren |   |
| SO-26-0291 | 2026-03-09 | Released | C-2077 | Skagit Flats Community College | P0048821 | 1 | AQ-1133 | Understory: A Year in an Old-Growth Forest | DSL3 | New | 1 |   | 345 | William Warren |   |
| SO-26-0291 | 2026-03-09 | Released | C-2077 | Skagit Flats Community College | P0048821 | 2 | AQ-1188 | De-escalation at the Front Desk | DSL1 | New | 1 |   | 175 | William Warren |   |
| SO-26-0291 | 2026-03-09 | Released | C-2077 | Skagit Flats Community College | P0048821 | 3 | AQ-1290 | Statistics at Work | DSL3 | New | 1 |   | 345 | William Warren |   |
| SO-26-0293 | 2026-03-10 | Released | C-2103 | Port Gardner Public Library | 26-1107 | 1 | AQ-0387 | Gillnetters of the Lower Columbia | DSLP | New | 1 |   | 695 | Zachary Garza |   |
| SO-26-0293 | 2026-03-10 | Released | C-2103 | Port Gardner Public Library | 26-1107 | 2 | AQ-1133 | Understory: A Year in an Old-Growth Forest | DSL3 | Renewal | 1 |   | 345 | Zachary Garza |   |
| SO-26-0293 | 2026-03-10 | Released | C-2103 | Port Gardner Public Library | 26-1107 | 3 | AQ-1221 | Letters from the Fairgrounds | DSL3 | New | 1 |   | 345 | Zachary Garza |   |
| SO-26-0294 | 2026-03-10 | Released | C-2118 | Rainier Foothills School District | RF-260388 | 1 | AQ-1042 | Salmon in the Classroom | DSL3 | New | 6 |   | 1863 | Aaron Price | 6 buildings |
| SO-26-0294 | 2026-03-10 | Released | C-2118 | Rainier Foothills School District | RF-260388 | 2 | AQ-1318 | First Snow: Teaching Avalanche Awareness | DSL3 | New | 6 |   | 1863 | Aaron Price |   |
| SO-26-0296 | 2026-03-10 | Released | C-2166 | Harbor Point Health System | HP4500119362 | 1 | AQ-1107 | Hand Hygiene and the Chain of Infection | DSL1 | Renewal | 4 |   | 630 | Aaron Price | Cost center 4471. DVD set ships to Education, Tacoma campus. |
| SO-26-0296 | 2026-03-10 | Released | C-2166 | Harbor Point Health System | HP4500119362 | 2 | AQ-1247 | Safe Patient Handling: Lifts and Transfers | DSL3 | New | 4 |   | 1242 | Aaron Price |   |
| SO-26-0296 | 2026-03-10 | Released | C-2166 | Harbor Point Health System | HP4500119362 | 3 | AQ-1335 | The Quiet Ward: Nursing at Night | DSL3 | New | 4 |   | 1242 | Aaron Price |   |
| SO-26-0296 | 2026-03-10 | Released | C-2166 | Harbor Point Health System | HP4500119362 | 4 | AQ-1188 | De-escalation at the Front Desk | DVD | New | 4 |   | 320.4 | Aaron Price |   |
| SO-26-0297 | 2026-03-11 | Released | C-2190 | Willamette Crossing University | WCU-88203 | 1 | AQ-1341 | Orca Census | DSLP | New | 1 |   | 695 | William Warren | Customer asks for VTT captions on this order (new player). |
| SO-26-0297 | 2026-03-11 | Released | C-2190 | Willamette Crossing University | WCU-88203 | 2 | AQ-1388 | Lineworkers | DSLP | New | 1 |   | 695 | William Warren |   |
| SO-26-0297 | 2026-03-11 | Released | C-2190 | Willamette Crossing University | WCU-88203 | 3 | AQ-1394 | Basalt: A Geology of the Columbia Plateau | DSLP | New | 1 |   | 695 | William Warren |   |
| SO-26-0298 | 2026-03-11 | Credit hold | C-2324 | Grays Harbor Technical Academy | GH-0226 | 1 | AQ-1302 | Cold Water: Survival and Rescue at Sea | DSL3 | New | 1 |   | 345 | Zachary Garza | With Accounts Receivable |
| SO-26-0298 | 2026-03-11 | Credit hold | C-2324 | Grays Harbor Technical Academy | GH-0226 | 2 | AQ-1247 | Safe Patient Handling: Lifts and Transfers | DSL1 | New | 1 |   | 175 | Zachary Garza |   |
| SO-26-0299 | 2026-03-11 | Released | C-2204 | Olympic Crest College | OCC-14470 | 1 | AQ-1160 | Ferry Workers | DSL1 | New | 1 |   | 175 | William Warren |   |
| SO-26-0299 | 2026-03-11 | Released | C-2204 | Olympic Crest College | OCC-14470 | 2 | AQ-1221 | Letters from the Fairgrounds | DSL3 | New | 1 |   | 345 | William Warren |   |
| SO-26-0300 | 2026-03-12 | Released | C-2231 | Palouse Ridge University | PRU-LIB-20931 | 1 | AQ-0512 | Shake, Mill, Town | DSLP | New | 1 |   | 695 | William Warren |   |
| SO-26-0300 | 2026-03-12 | Released | C-2231 | Palouse Ridge University | PRU-LIB-20931 | 2 | AQ-1204 | Tideline: Field Methods in Intertidal Ecology | DSL3 | Renewal | 1 |   | 345 | William Warren |   |
| SO-26-0300 | 2026-03-12 | Released | C-2231 | Palouse Ridge University | PRU-LIB-20931 | 3 | AQ-1263 | Wheat Country | DSLP | New | 1 |   | 695 | William Warren |   |
| SO-26-0302 | 2026-03-12 | Released | C-2250 | Kootenai Valley School District | 2026-0419 | 1 | AQ-1042 | Salmon in the Classroom | DSL3 | Renewal | 3 |   | 1035 | Zachary Garza | 3 buildings |
| SO-26-0302 | 2026-03-12 | Released | C-2250 | Kootenai Valley School District | 2026-0419 | 2 | AQ-1204 | Tideline: Field Methods in Intertidal Ecology | DSL1 | New | 3 |   | 525 | Zachary Garza |   |
| SO-26-0303 | 2026-03-12 | Released | C-2139 | Blue Heron Hospice Network | BHH-5512 | 1 | AQ-1356 | Listening to Trauma: An Introduction for Clinicians | STR1 | New | 1 |   | 160 | Aaron Price |   |
| SO-26-0303 | 2026-03-12 | Released | C-2139 | Blue Heron Hospice Network | BHH-5512 | 2 | AQ-1335 | The Quiet Ward: Nursing at Night | DVD | New | 2 |   | 178 | Aaron Price |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 1 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | DSL3 | New | 5 |   | 1552.5 | Zachary Garza | Opening collection, shared server |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 2 | AQ-1042 | Salmon in the Classroom | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 3 | AQ-1133 | Understory: A Year in an Old-Growth Forest | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 4 | AQ-1160 | Ferry Workers | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 5 | AQ-1221 | Letters from the Fairgrounds | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 6 | AQ-1263 | Wheat Country | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 7 | AQ-1341 | Orca Census | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0304 | 2026-03-12 | Released | C-2263 | Columbia Gorge Library Consortium | CGLC-FY26-31 | 8 | AQ-1372 | Street Trees | DSL3 | New | 5 |   | 1552.5 | Zachary Garza |   |
| SO-26-0305 | 2026-03-13 | Released | C-2288 | Cedar Narrows Behavioral Health | CN-30417 | 1 | AQ-1188 | De-escalation at the Front Desk | DSL3 | New | 2 |   | 690 | Aaron Price |   |
| SO-26-0305 | 2026-03-13 | Released | C-2288 | Cedar Narrows Behavioral Health | CN-30417 | 2 | AQ-1335 | The Quiet Ward: Nursing at Night | STR1 | New | 2 |   | 320 | Aaron Price |   |
| SO-26-0305 | 2026-03-13 | Released | C-2288 | Cedar Narrows Behavioral Health | CN-30417 | 3 | AQ-1356 | Listening to Trauma: An Introduction for Clinicians | DSL3 | New | 2 |   | 690 | Aaron Price |   |
| SO-26-0306 | 2026-03-13 | Awaiting PO | C-2217 | Deschutes Rim School District |   | 1 | AQ-1318 | First Snow: Teaching Avalanche Awareness | DSL3 | New | 4 |   | 1242 | Zachary Garza | Verbal only; PO to follow |
| SO-26-0306 | 2026-03-13 | Awaiting PO | C-2217 | Deschutes Rim School District |   | 2 | AQ-1042 | Salmon in the Classroom | DSL3 | New | 4 |   | 1242 | Zachary Garza |   |
| SO-26-0307 | 2026-03-13 | Released | C-2302 | Bitterroot Valley College | BVC-2207 | 1 | AQ-1318 | First Snow: Teaching Avalanche Awareness | DSL3 | New | 1 | 2026-07-01 | 345 | William Warren | FY27 funds; term to begin 07/01/2026 per PO. |
| SO-26-0307 | 2026-03-13 | Released | C-2302 | Bitterroot Valley College | BVC-2207 | 2 | AQ-1372 | Street Trees | DSL3 | New | 1 | 2026-07-01 | 345 | William Warren |   |
| SO-26-0308 | 2026-03-16 | Released | C-2315 | Elliott Point Maritime Training Center | EP-0993 | 1 | AQ-1302 | Cold Water: Survival and Rescue at Sea | DSL5 | New | 1 |   | 495 | Aaron Price |   |
| SO-26-0309 | 2026-03-16 | Released | C-2041 | Tolmie State University Libraries | TSU-L26-00731 | 1 | AQ-1204 | Tideline: Field Methods in Intertidal Ecology | DSL3 | New | 1 |   | 345 | William Warren | Biology reserve |

## transfer\_job\_2026-03-10.csv

[Open the file](inputs/transfer_job_2026-03-10.csv) · CSV table, 5 KB

| run\_date | order\_no | package\_id | route | destination | notify\_email | asset\_id | vault\_path | delivered\_path | size\_bytes | md5 | link\_expires | max\_downloads |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-10 | SO-26-0279 | SO-26-0279-A | LINK | PORTAL | library.media@lakewenas.edu | A0018666 | /vault/AQ-1388/v1/AQ-1388\_v1\_1080.mp4 | SO-26-0279/AQ-1388/AQ-1388\_1080p.mp4 | 4133990487 | 2b36e5fc1eb494119c1885e17bcc57cc | 2026-03-24 | 5 |
| 2026-03-10 | SO-26-0279 | SO-26-0279-A | LINK | PORTAL | library.media@lakewenas.edu | A0018672 | /vault/AQ-1388/v1/AQ-1388\_v1\_en.srt | SO-26-0279/AQ-1388/AQ-1388\_1080p.en.srt | 77617 | efb25749e62e2f8f360e40bfad1b99d1 | 2026-03-24 | 5 |
| 2026-03-10 | SO-26-0279 | SO-26-0279-A | LINK | PORTAL | library.media@lakewenas.edu | A0018675 | /vault/AQ-1388/v1/AQ-1388\_v1\_es.srt | SO-26-0279/AQ-1388/AQ-1388\_1080p.es.srt | 72769 | a3911c30e979191155aada960a41284e | 2026-03-24 | 5 |
| 2026-03-10 | SO-26-0279 | SO-26-0279-A | LINK | PORTAL | library.media@lakewenas.edu | A0018677 | /vault/AQ-1388/v1/AQ-1388\_v1\_transcript.pdf | SO-26-0279/AQ-1388/AQ-1388\_transcript.pdf | 362915 | 208eece5526f91439e7a548a4a20d25a | 2026-03-24 | 5 |
| 2026-03-10 | SO-26-0279 | SO-26-0279-A | LINK | PORTAL | library.media@lakewenas.edu | A0018678 | /vault/AQ-1388/v1/AQ-1388\_v1.mrc | SO-26-0279/AQ-1388/AQ-1388.mrc | 2549 | bbbb04e559dbff959124fae4109fdba5 | 2026-03-24 | 5 |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018391 | /vault/AQ-1247/v1/AQ-1247\_v1\_720.mp4 | SO-26-0282/AQ-1247/AQ-1247\_720p.mp4 | 1196076048 | 854a095d4f89d179d1fec9cfecf056e7 |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018396 | /vault/AQ-1247/v1/AQ-1247\_v1\_en.vtt | SO-26-0282/AQ-1247/AQ-1247\_720p.en.vtt | 38588 | ab240fa7433d5c34c8a096501d1b0fc2 |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018399 | /vault/AQ-1247/v1/AQ-1247\_v1\_es.vtt | SO-26-0282/AQ-1247/AQ-1247\_720p.es.vtt | 39629 | 3234febdabc56abb37a8e8322d1a2357 |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018400 | /vault/AQ-1247/v1/AQ-1247\_v1\_transcript.pdf | SO-26-0282/AQ-1247/AQ-1247\_transcript.pdf | 186622 | 68d6fdedf3bdd9955c0e93a5173781ae |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018474 | /vault/AQ-1302/v1/AQ-1302\_v1\_720.mp4 | SO-26-0282/AQ-1302/AQ-1302\_720p.mp4 | 1591154893 | 88e02a7438548cd455f9f05e777011e6 |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018480 | /vault/AQ-1302/v1/AQ-1302\_v1\_en.vtt | SO-26-0282/AQ-1302/AQ-1302\_720p.en.vtt | 57325 | 7b23faf393c00c7227a0028ea6dbae33 |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018484 | /vault/AQ-1302/v1/AQ-1302\_v1\_es.vtt | SO-26-0282/AQ-1302/AQ-1302\_720p.es.vtt | 54412 | c74c69118ced1e1a423960d53ba3f1db |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018486 | /vault/AQ-1302/v1/AQ-1302\_v1\_transcript.pdf | SO-26-0282/AQ-1302/AQ-1302\_transcript.pdf | 208180 | 1044bcd88006de5ca7e7f04c2747bc04 |   |   |
| 2026-03-10 | SO-26-0282 | SO-26-0282-A | SFTP | sftp://files.snotrades.edu/aqm/ | lms.admin@snotrades.edu | A0018487 | /vault/AQ-1302/v1/AQ-1302\_v1\_guide.pdf | SO-26-0282/AQ-1302/AQ-1302\_guide.pdf | 3897356 | 33cba390f2441f59ad4273c77b24bc80 |   |   |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018369 | /vault/AQ-1204/v1/AQ-1204\_v1\_guide.pdf | SO-26-0285/AQ-1204/AQ-1204\_guide.pdf | 4261876 | f82a02cff477fc98f32657e8cd2685db | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018570 | /vault/AQ-1204/v2/AQ-1204\_v2\_P1\_720.mp4 | SO-26-0285/AQ-1204/AQ-1204\_P1\_720p.mp4 | 981859386 | 364550eacfcbab24fc5103fc20ec75ca | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018571 | /vault/AQ-1204/v2/AQ-1204\_v2\_P1\_en.srt | SO-26-0285/AQ-1204/AQ-1204\_P1\_720p.en.srt | 34133 | 73a1f1699a75000b0afc7d1722320748 | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018578 | /vault/AQ-1204/v2/AQ-1204\_v2\_P2\_720.mp4 | SO-26-0285/AQ-1204/AQ-1204\_P2\_720p.mp4 | 1115800101 | 5c801b0937cfe6b1fe6ec7935b2915f3 | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018579 | /vault/AQ-1204/v2/AQ-1204\_v2\_P2\_en.srt | SO-26-0285/AQ-1204/AQ-1204\_P2\_720p.en.srt | 40403 | 3b871133289c445b27e4e84b18ee5deb | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018585 | /vault/AQ-1204/v2/AQ-1204\_v2\_P3\_720.mp4 | SO-26-0285/AQ-1204/AQ-1204\_P3\_720p.mp4 | 943995994 | 8452e4a5d28bacd07ea09c159d6dd9ba | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018587 | /vault/AQ-1204/v2/AQ-1204\_v2\_P3\_en.srt | SO-26-0285/AQ-1204/AQ-1204\_P3\_720p.en.srt | 31997 | 8853237ed674d41e4ab3894381286d75 | 2026-04-09 | 10 |
| 2026-03-10 | SO-26-0285 | SO-26-0285-A | LINK | PORTAL | library.services@deschutesrim.k12.or.us | A0018591 | /vault/AQ-1204/v2/AQ-1204\_v2\_transcript.pdf | SO-26-0285/AQ-1204/AQ-1204\_transcript.pdf | 136309 | 2775876e3f829a93887b7aaf26913f9d | 2026-04-09 | 10 |

## vault\_index\_2026-03-16.csv

[Open the file](inputs/vault_index_2026-03-16.csv) · CSV table, 67 KB

| asset\_id | ingest\_date | title\_code | title | part | kind | resolution | language | format | codec | version | status | duration | size\_bytes | md5 | vault\_path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A0018201 | 2016-05-12 | AQ-0387 | Gillnetters of the Lower Columbia |   | MEZZ | 480p |   | mov | ProRes 422 | v1 | Current | 00:56:46 | 18090563590 | 52a1f35c4aba6146687c492426b89205 | /vault/AQ-0387/v1/AQ-0387\_v1\_mezz.mov |
| A0018202 | 2016-05-12 | AQ-0387 | Gillnetters of the Lower Columbia |   | FEATURE | 480p |   | mp4 | H.264/AAC | v1 | Current | 00:56:46 | 947264327 | 5b5d371d06a3398aa9f07caed6c12212 | /vault/AQ-0387/v1/AQ-0387\_v1\_480.mp4 |
| A0018205 | 2016-05-12 | AQ-0387 | Gillnetters of the Lower Columbia |   | CAPTION |   | en | srt |   | v1 | Current | 00:56:46 | 62863 | fc0b782509ef2015c132dd1491945056 | /vault/AQ-0387/v1/AQ-0387\_v1\_en.srt |
| A0018207 | 2016-05-12 | AQ-0387 | Gillnetters of the Lower Columbia |   | TRANSCRIPT |   | en | pdf |   | v1 | Current |   | 170271 | f16f12e06d1dd9b7aa84dc75c05782a8 | /vault/AQ-0387/v1/AQ-0387\_v1\_transcript.pdf |
| A0018210 | 2016-05-12 | AQ-0387 | Gillnetters of the Lower Columbia |   | MARC |   |   | mrc |   | v1 | Current |   | 1961 | 96bfb0f0ffd2023eb4203d23442a23e8 | /vault/AQ-0387/v1/AQ-0387\_v1.mrc |
| A0018213 | 2016-08-03 | AQ-0512 | Shake, Mill, Town |   | MEZZ | 480p |   | mov | ProRes 422 | v1 | Current | 00:52:21 | 16131599282 | c51f4c15bdbe4dfb281d7ac241cfe04b | /vault/AQ-0512/v1/AQ-0512\_v1\_mezz.mov |
| A0018215 | 2016-08-03 | AQ-0512 | Shake, Mill, Town |   | FEATURE | 480p |   | mp4 | H.264/AAC | v1 | Current | 00:52:21 | 876997230 | 4d9f77298ac69798eeba6118e4da2a2d | /vault/AQ-0512/v1/AQ-0512\_v1\_480.mp4 |
| A0018216 | 2016-08-03 | AQ-0512 | Shake, Mill, Town |   | CAPTION |   | en | srt |   | v1 | Current | 00:52:21 | 63883 | 16927dc71d7446542cb7b2f7e56a99d3 | /vault/AQ-0512/v1/AQ-0512\_v1\_en.srt |
| A0018217 | 2016-08-03 | AQ-0512 | Shake, Mill, Town |   | TRANSCRIPT |   | en | pdf |   | v1 | Current |   | 402265 | 191471673b29731bd8ac88bc8949b815 | /vault/AQ-0512/v1/AQ-0512\_v1\_transcript.pdf |
| A0018219 | 2016-08-03 | AQ-0512 | Shake, Mill, Town |   | MARC |   |   | mrc |   | v1 | Current |   | 2776 | bdf03ac104942d0fe82be19948525797 | /vault/AQ-0512/v1/AQ-0512\_v1.mrc |
| A0018220 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 1 | MEZZ | 1080p |   | mov | ProRes 422 HQ | v1 | Superseded | 00:44:13 | 48148313382 | b3e3e3a19e2a31ef867248ea20768940 | /vault/AQ-0866/v1/AQ-0866\_v1\_P1\_mezz.mov |
| A0018221 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 1 | FEATURE | 1080p |   | mp4 | H.264/AAC | v1 | Superseded | 00:44:13 | 2710508053 | 6aba860f4608d4ab0cefef03201ecb5b | /vault/AQ-0866/v1/AQ-0866\_v1\_P1\_1080.mp4 |
| A0018222 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 1 | FEATURE | 720p |   | mp4 | H.264/AAC | v1 | Superseded | 00:44:13 | 1548881699 | 9c4f248e51714d76a35a866c791c274a | /vault/AQ-0866/v1/AQ-0866\_v1\_P1\_720.mp4 |
| A0018223 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 1 | CAPTION |   | en | srt |   | v1 | Superseded | 00:44:13 | 51707 | 6a0c8d59d5e1bc1500e06179b80737bc | /vault/AQ-0866/v1/AQ-0866\_v1\_P1\_en.srt |
| A0018226 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 1 | CAPTION |   | en | vtt |   | v1 | Superseded | 00:44:13 | 51271 | af940dc77443a7c9a99b791dbb1c5040 | /vault/AQ-0866/v1/AQ-0866\_v1\_P1\_en.vtt |
| A0018229 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 2 | MEZZ | 1080p |   | mov | ProRes 422 HQ | v1 | Superseded | 00:40:57 | 43940876615 | 62c627a64af0f2cf286a537ba5fe5a41 | /vault/AQ-0866/v1/AQ-0866\_v1\_P2\_mezz.mov |
| A0018232 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 2 | FEATURE | 1080p |   | mp4 | H.264/AAC | v1 | Superseded | 00:40:57 | 2444522816 | ce7e2b167913762437aea283e004b788 | /vault/AQ-0866/v1/AQ-0866\_v1\_P2\_1080.mp4 |
| A0018233 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 2 | FEATURE | 720p |   | mp4 | H.264/AAC | v1 | Superseded | 00:40:57 | 1412758847 | 1cc4fe3b6f8fb13478f0b494d5b93c3a | /vault/AQ-0866/v1/AQ-0866\_v1\_P2\_720.mp4 |
| A0018234 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 2 | CAPTION |   | en | srt |   | v1 | Superseded | 00:40:57 | 45589 | 8b53ada7b57dff6540a07483e8753120 | /vault/AQ-0866/v1/AQ-0866\_v1\_P2\_en.srt |
| A0018235 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians | 2 | CAPTION |   | en | vtt |   | v1 | Superseded | 00:40:57 | 44770 | 43e9b5a7917eed8634b6859f7700305f | /vault/AQ-0866/v1/AQ-0866\_v1\_P2\_en.vtt |
| A0018236 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians |   | TRANSCRIPT |   | en | pdf |   | v1 | Superseded |   | 413413 | d3a288dc1efb77b15380d00bbcd0137d | /vault/AQ-0866/v1/AQ-0866\_v1\_transcript.pdf |
| A0018237 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians |   | GUIDE |   | en | pdf |   | v1 | Current |   | 3575451 | 3e0ffaae942decab9268fdfe9cadc321 | /vault/AQ-0866/v1/AQ-0866\_v1\_guide.pdf |
| A0018238 | 2017-02-09 | AQ-0866 | The Reading Hour: Storytime Methods for Librarians |   | MARC |   |   | mrc |   | v1 | Current |   | 2082 | f3b7aa283d8313d43e4c9d5f424ef97f | /vault/AQ-0866/v1/AQ-0866\_v1.mrc |
| A0018240 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | MEZZ | 1080p |   | mov | ProRes 422 HQ | v1 | Superseded | 00:53:55 | 58155241113 | ac37c93286cd62a02ea9d4bb9b3aae0a | /vault/AQ-1019/v1/AQ-1019\_v1\_mezz.mov |
| A0018241 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | FEATURE | 1080p |   | mp4 | H.264/AAC | v1 | Superseded | 00:53:55 | 3428163936 | df286f3a0bdb69379c3c2deab3b5778b | /vault/AQ-1019/v1/AQ-1019\_v1\_1080.mp4 |
| A0018242 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | FEATURE-AD | 1080p | en | mp4 | H.264/AAC | v1 | Superseded | 00:53:55 | 3282917001 | e94b29c5e1ab251782b4d8e1ac6e1f63 | /vault/AQ-1019/v1/AQ-1019\_v1\_1080\_AD.mp4 |
| A0018245 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | FEATURE | 720p |   | mp4 | H.264/AAC | v1 | Superseded | 00:53:55 | 1911935945 | 4ce201a13c0bd5977a8bcd5320bd952a | /vault/AQ-1019/v1/AQ-1019\_v1\_720.mp4 |
| A0018246 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | FEATURE-AD | 720p | en | mp4 | H.264/AAC | v1 | Superseded | 00:53:55 | 1868672674 | 91891ba35014a8d2aea01afe4149b739 | /vault/AQ-1019/v1/AQ-1019\_v1\_720\_AD.mp4 |
| A0018247 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | CAPTION |   | en | srt |   | v1 | Superseded | 00:53:55 | 65618 | 2620813040ac425fbc004c0e96d6576a | /vault/AQ-1019/v1/AQ-1019\_v1\_en.srt |
| A0018248 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | CAPTION |   | en | vtt |   | v1 | Superseded | 00:53:55 | 64825 | e04ed9dced733ae07439589ae476995a | /vault/AQ-1019/v1/AQ-1019\_v1\_en.vtt |
| A0018249 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | CAPTION |   | es | srt |   | v1 | Superseded | 00:53:55 | 64095 | 69fb79bfc79b68cb22aa263c688a4bba | /vault/AQ-1019/v1/AQ-1019\_v1\_es.srt |
| A0018250 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | CAPTION |   | es | vtt |   | v1 | Superseded | 00:53:55 | 63652 | 00e65fc5fd426938ccf92e916b7df977 | /vault/AQ-1019/v1/AQ-1019\_v1\_es.vtt |
| A0018251 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | TRANSCRIPT |   | en | pdf |   | v1 | Superseded |   | 154784 | 00150e284dfc658b3387b858683df71a | /vault/AQ-1019/v1/AQ-1019\_v1\_transcript.pdf |
| A0018252 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | GUIDE |   | en | pdf |   | v1 | Current |   | 4989238 | c15f6512826a8faf1234c73a86804248 | /vault/AQ-1019/v1/AQ-1019\_v1\_guide.pdf |
| A0018253 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | MARC |   |   | mrc |   | v1 | Current |   | 2078 | e1e9ebabd45db71224c9012c1bd6832a | /vault/AQ-1019/v1/AQ-1019\_v1.mrc |
| A0018254 | 2018-01-23 | AQ-1019 | After the Slide: Living with Unstable Ground |   | TRAILER | 1080p |   | mp4 | H.264/AAC | v1 | Current | 00:01:26 | 79251808 | ac9812f2d86bfd31d00972fc1982790b | /vault/AQ-1019/v1/AQ-1019\_v1\_trailer.mp4 |
| A0018255 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | MEZZ | 1080p |   | mov | ProRes 422 HQ | v1 | Current | 00:38:28 | 41346035911 | 8e4e6d6f1a418c8e653794537a9e67c9 | /vault/AQ-1042/v1/AQ-1042\_v1\_mezz.mov |
| A0018256 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | FEATURE | 1080p |   | mp4 | H.264/AAC | v1 | Current | 00:38:28 | 2353941443 | 530ee9b812d99d102d3c86397c1612d4 | /vault/AQ-1042/v1/AQ-1042\_v1\_1080.mp4 |
| A0018257 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | FEATURE-AD | 1080p | en | mp4 | H.264/AAC | v1 | Current | 00:38:28 | 2418772240 | 2965c918554ec56f2f79ddefeca38bc2 | /vault/AQ-1042/v1/AQ-1042\_v1\_1080\_AD.mp4 |
| A0018258 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | FEATURE | 720p |   | mp4 | H.264/AAC | v1 | Current | 00:38:28 | 1301171283 | 9004a3c55d7ee7a9ec37dd7f60361046 | /vault/AQ-1042/v1/AQ-1042\_v1\_720.mp4 |
| A0018260 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | FEATURE-AD | 720p | en | mp4 | H.264/AAC | v1 | Current | 00:38:28 | 1275740060 | c268ad9b2387cc6d8ffe862725c8ddad | /vault/AQ-1042/v1/AQ-1042\_v1\_720\_AD.mp4 |
| A0018261 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | CAPTION |   | en | srt |   | v1 | Current | 00:38:28 | 45943 | 38a83fcf8450aff0b11f4306cac0611f | /vault/AQ-1042/v1/AQ-1042\_v1\_en.srt |
| A0018262 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | CAPTION |   | en | vtt |   | v1 | Current | 00:38:28 | 45577 | d50c128b60f7ce8caea3595dcb6e8746 | /vault/AQ-1042/v1/AQ-1042\_v1\_en.vtt |
| A0018263 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | CAPTION |   | es | srt |   | v1 | Current | 00:38:28 | 43833 | d63409dcad3ac8b35968c4a4a66c322f | /vault/AQ-1042/v1/AQ-1042\_v1\_es.srt |
| A0018265 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | CAPTION |   | es | vtt |   | v1 | Current | 00:38:28 | 43296 | 52eb5d17a44875921ccff1648e648a3b | /vault/AQ-1042/v1/AQ-1042\_v1\_es.vtt |
| A0018268 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | TRANSCRIPT |   | en | pdf |   | v1 | Current |   | 394620 | cd3b8fd22cdf62bd8d0feb524f776f07 | /vault/AQ-1042/v1/AQ-1042\_v1\_transcript.pdf |
| A0018270 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | GUIDE |   | en | pdf |   | v1 | Current |   | 2516385 | 8a3336054cee0826fee372998ed66a76 | /vault/AQ-1042/v1/AQ-1042\_v1\_guide.pdf |
| A0018271 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | MARC |   |   | mrc |   | v1 | Current |   | 2253 | 42f5523c87336704ff0b535cb6c14dd6 | /vault/AQ-1042/v1/AQ-1042\_v1.mrc |
| A0018272 | 2018-03-06 | AQ-1042 | Salmon in the Classroom |   | TRAILER | 1080p |   | mp4 | H.264/AAC | v1 | Current | 00:02:05 | 119167648 | b65ee84d37f62c9b6bbe943ca98f5d2e | /vault/AQ-1042/v1/AQ-1042\_v1\_trailer.mp4 |
| A0018274 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | MEZZ | 1080p |   | mov | ProRes 422 HQ | v1 | Superseded | 00:23:48 | 26592411814 | 21145375d3951ef39d6f8804fac641b9 | /vault/AQ-1107/v1/AQ-1107\_v1\_mezz.mov |
| A0018275 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | FEATURE | 1080p |   | mp4 | H.264/AAC | v1 | Superseded | 00:23:48 | 1450509945 | 56f34d6b14fd227eee3f903741bf6534 | /vault/AQ-1107/v1/AQ-1107\_v1\_1080.mp4 |
| A0018278 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | FEATURE-AD | 1080p | en | mp4 | H.264/AAC | v1 | Superseded | 00:23:48 | 1510730765 | 22fbfb8a2e6ea8cf70ee433f4856fd03 | /vault/AQ-1107/v1/AQ-1107\_v1\_1080\_AD.mp4 |
| A0018279 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | FEATURE | 720p |   | mp4 | H.264/AAC | v1 | Superseded | 00:23:48 | 835222635 | 93eb41f1bba95453c7b643e96c51cad1 | /vault/AQ-1107/v1/AQ-1107\_v1\_720.mp4 |
| A0018280 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | FEATURE-AD | 720p | en | mp4 | H.264/AAC | v1 | Superseded | 00:23:48 | 835802971 | a2201f9bf0476105a6772ef5b81196cd | /vault/AQ-1107/v1/AQ-1107\_v1\_720\_AD.mp4 |
| A0018281 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | CAPTION |   | en | srt |   | v1 | Superseded | 00:23:48 | 27490 | 7811b92ee260ac1e8ae00e2eb6e6792d | /vault/AQ-1107/v1/AQ-1107\_v1\_en.srt |
| A0018284 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | CAPTION |   | en | vtt |   | v1 | Superseded | 00:23:48 | 27037 | 44cbf8d2682d530295a2fd4c4cdca714 | /vault/AQ-1107/v1/AQ-1107\_v1\_en.vtt |
| A0018287 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | CAPTION |   | es | srt |   | v1 | Superseded | 00:23:48 | 28697 | 0efc798743c7cb19fb9fb99e559e80a7 | /vault/AQ-1107/v1/AQ-1107\_v1\_es.srt |
| A0018289 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | CAPTION |   | es | vtt |   | v1 | Superseded | 00:23:48 | 27871 | c89335ba075b6110fbb8e130da371d1d | /vault/AQ-1107/v1/AQ-1107\_v1\_es.vtt |
| A0018291 | 2018-10-02 | AQ-1107 | Hand Hygiene and the Chain of Infection |   | CAPTION |   | vi | srt |   | v1 | Superseded | 00:23:48 | 29694 | 03b9ff5fc5feda24fb6f7d121293c572 | /vault/AQ-1107/v1/AQ-1107\_v1\_vi.srt |

… (311 more rows in the original file)
