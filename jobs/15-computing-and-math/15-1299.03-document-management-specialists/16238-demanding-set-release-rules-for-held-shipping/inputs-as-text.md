# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Schedule\_C\_document\_delivery.pdf

[Open the file](inputs/Schedule_C_document_delivery.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Agreement CMF-2023-118, Schedule C
Page 1
Schedule C: Electronic Document Delivery
To the Forwarding and Customs Services Agreement CMF-2023-118 between Carrollton Maritime Forwarding, Inc.
("Carrollton") and Marigny Coffee & Commodities, LLC ("Marigny"). Effective July 1, 2026.
C1. Documents and index values
Carrollton receives Marigny's shipping documents, reads the index values below from each one, and delivers the
document image with its index values to the recipients in C4.
Code
Document
Index values
What one document covers
BL
Bill of lading
bl_no, contract_no, container_no
One shipment. Lists every container in the
shipment.
AN
Arrival notice
bl_no, container_no
One shipment. Lists every container in the
shipment.
DO
Delivery order
bl_no, container_no
One shipment. Lists every container in the
shipment.
CI
Commercial invoice
contract_no, bl_no, amount_usd
One shipment.
WN
Weight note
contract_no, container_no, net_kg
One container.
CO
ICO certificate of origin
contract_no, ico_mark
One shipment.
A contract number (MC26-nnnn) covers one shipment and one bill of lading.
C2. Wrong documents
A delivered document is wrong if (a) any index value delivered with it differs from what is printed on the document,
(b) an index value printed on the document is missing from what is delivered, (c) it goes to a recipient not listed for it
in C4, or (d) it is not a Marigny document. A document with several faults counts once.
Wrong documents shall not exceed 5 in every 1,000 documents delivered in a calendar month. The count covers
every document delivered, whether released by rule or cleared by a person. A document delivered to several
recipients counts as one document.
If the limit is passed in any month, that month's document handling fee is waived and Marigny may suspend
automatic release until Carrollton shows what has changed.
C3. Timing
Delivery orders: no later than two business days before the last free day of the earliest container on the order that is
still at the terminal. All other documents: within three business days of receipt. For documents received from July 1,
2026 up to the first automatic delivery, the three days run from the date of that first delivery.
Timing does not excuse a wrong document, and the limit in C2 does not excuse a late one. A document that has not
been released is late, not wrong.

--- page 2 of 2 ---
Agreement CMF-2023-118, Schedule C
Page 2
C4. Recipients
Code
TRD
Marigny traffic desk
ACC
Marigny accounts
LAB
Marigny cupping lab
Warehouse
Trucker
BL
yes
yes
AN
yes
yes
DO
yes
yes
yes
CI
yes
yes
WN
yes
yes
yes
CO
yes
yes
"Warehouse" and "Trucker" mean each warehouse and each trucker assigned in Carrollton's shipment register to a
container on the document. Where a shipment is split, each of them gets a copy. Supplier prices are confidential to
Marigny.
C5. Copies and amendments
Each document is delivered once. Two files are copies of the same document when the document type and all index
values are the same. Where several copies of a document come in, the best image is delivered (PDF first, then SCAN,
PHOTO, FAX) and the others are logged and not delivered. Files whose values differ are treated as different
documents until a person has looked at them.
An amended document is a new document. Both the original and the amended document are delivered.
C6. Documents that are not Marigny's
A document for another importer is delivered to no one under this Schedule. Carrollton's intake desk returns it to the
sender.
C7. Release manifest
Each automatic delivery is driven by a manifest: a comma-separated file, UTF-8, one header row, one row for each
document and recipient.
Column
Content
doc_id
Intake number, as in the hold folder
doc_type
Code from C1
contract_no
Shipment the document is filed to, MC26-nnnn
recipient
TRD, ACC, LAB, or the warehouse or trucker code from the shipment register
deliver_as
contract_no, doc_type and doc_id joined by underscores, plus .pdf. Example:
MC26-0000_AN_260630-0001.pdf
source_file
file_name, as in the hold folder
Signed for Carrollton: Lauren Dubois, Director of Client Services, June 12, 2026
Signed for Marigny: Charlotte Carter, Traffic Manager, June 15, 2026
```

## Washington\_exports\_note.eml

[Open the file](inputs/Washington_exports_note.eml) · email, 3 KB

```
From: Jack Washington <jwashington@carrolltonmaritime.com>
To: Document Systems <docsystems@carrolltonmaritime.com>
Date: Mon, 20 Jul 2026 08:12:00 -0500
Subject: Marigny feed: the exports, and what I can build

Morning,

Charlotte at Marigny will be writing to you today about Thursday's first run. Here are the exports and what you need to know about them.

HOLD FOLDER (hold_folder_reads.csv)
Everything received for Marigny from July 1 through Friday, July 17. One row per value read, so a bill with three containers read has three container_no rows. The images stay on the server. The review desk opens them there; you are working from the reads.

- channel: PDF is a digital PDF attached to an email, and the reader takes the text straight out of the file. SCAN is a scanned page attached to an email. FAX is the fax line. PHOTO is a phone picture sent through the upload page we opened on June 22.
- doc_type is set by hand at intake and I have never had to question it.
- confidence is the reader's own score for the value, 0 to 100.
- file_name is whatever the sender called it, or what the scanner, fax or phone gave it. Senders put rev1 in the name when they amend something.

PILOT (pilot_reads.csv)
Shipping documents from February 2 to May 22. I drew 700 at random from each of the three channels we had then. Judith Long (JL), Emma Crawford (EC) and Vernon Armstrong (VA) verified them between them, one person per document. The screen shows the page next to the value the reader found. The verifier tabs to accept it or types over it, and adds a row for anything on the page the reader did not pick up. verified_value is what they left. On an added row, read_value and confidence are empty. verify_sec is the seconds spent on that value.

REGISTER (shipment_register_2026-07-20.xlsx)
Run at 7:00 this morning. All of Marigny's 2026 shipments, so it covers the pilot too. Bookings are keyed by hand from the carrier's confirmation.

WHAT I CAN BUILD
A rule is set for a document type and a channel. It can test anything that can be worked out from the values read, the confidence scores and the register, with ands and ors. Pass means release. Fail means the document goes to the review desk. Rules never change a value. I need a day to put them in, and they will apply to the daily intake as well once the hold folder is cleared.

Unless you give me something better I will set one rule for everything: release when every value on the document scores 95 or more. In the pilot 3,971 of the 3,996 values that scored 95 or more were right, which is 99.4%. I have not taken it further than that.

THURSDAY
The manifest loads at 9:00 a.m. on Thursday, July 23. I pick up the image and the index values by doc_id, exactly as read. Anything not on the manifest stays in the hold folder. There is a second run on Friday, July 24 at 4:00 p.m. for whatever the review desk has cleared, and one at 4:00 p.m. every business day after that.

If something cannot wait for a run, the dispatch desk can still email it by hand the same day.

Jack Washington
Integration Lead, Carrollton Maritime Forwarding, Inc.
New Orleans, LA
```

## hold\_folder\_reads.csv

[Open the file](inputs/hold_folder_reads.csv) · CSV table, 214 KB

| doc\_id | received | channel | file\_name | doc\_type | pages | field | read\_value | confidence |
|---|---|---|---|---|---|---|---|---|
| 260701-0001 | 2026-07-01 07:05 | PDF | WeightNote-63504.pdf | WN | 1 | contract\_no | MC26-1152 | 99.6 |
| 260701-0001 | 2026-07-01 07:05 | PDF | WeightNote-63504.pdf | WN | 1 | container\_no | DFSU4307257 | 99.2 |
| 260701-0001 | 2026-07-01 07:05 | PDF | WeightNote-63504.pdf | WN | 1 | net\_kg | 17313.5 | 99.6 |
| 260701-0002 | 2026-07-01 07:49 | PDF | WeightNote-43546.pdf | WN | 1 | contract\_no | MC26-1187 | 98.9 |
| 260701-0002 | 2026-07-01 07:49 | PDF | WeightNote-43546.pdf | WN | 1 | container\_no | DFSU2166442 | 99.4 |
| 260701-0002 | 2026-07-01 07:49 | PDF | WeightNote-43546.pdf | WN | 1 | net\_kg | 19182.0 | 100.0 |
| 260701-0003 | 2026-07-01 08:21 | PDF | OBL copy 62122.pdf | BL | 3 | bl\_no | GAXL52451430 | 98.8 |
| 260701-0003 | 2026-07-01 08:21 | PDF | OBL copy 62122.pdf | BL | 3 | contract\_no | MC26-1185 | 100.0 |
| 260701-0003 | 2026-07-01 08:21 | PDF | OBL copy 62122.pdf | BL | 3 | container\_no | TEMU7014383 | 99.8 |
| 260701-0003 | 2026-07-01 08:21 | PDF | OBL copy 62122.pdf | BL | 3 | container\_no | TCLU5881536 | 99.7 |
| 260701-0004 | 2026-07-01 08:22 | PDF | FAT-42480.pdf | CI | 1 | contract\_no | MC26-1145 | 99.8 |
| 260701-0004 | 2026-07-01 08:22 | PDF | FAT-42480.pdf | CI | 1 | bl\_no | OCVB44260249 | 98.9 |
| 260701-0004 | 2026-07-01 08:22 | PDF | FAT-42480.pdf | CI | 1 | amount\_usd | 301520.50 | 99.9 |
| 260701-0005 | 2026-07-01 08:28 | PDF | pesos\_98208.pdf | WN | 1 | contract\_no | MC26-1266 | 99.1 |
| 260701-0005 | 2026-07-01 08:28 | PDF | pesos\_98208.pdf | WN | 1 | container\_no | TCLU3427946 | 99.2 |
| 260701-0005 | 2026-07-01 08:28 | PDF | pesos\_98208.pdf | WN | 1 | net\_kg | 19041.0 | 99.1 |
| 260701-0006 | 2026-07-01 08:32 | FAX | FAX\_20260701\_0001.tif | CO | 2 | contract\_no | MC26-1110 | 92.5 |
| 260701-0006 | 2026-07-01 08:32 | FAX | FAX\_20260701\_0001.tif | CO | 2 | ico\_mark | 002/8498/6042 | 94.2 |
| 260701-0007 | 2026-07-01 08:42 | PDF | bl90262.pdf | BL | 2 | bl\_no | TRNL71999763 | 98.9 |
| 260701-0007 | 2026-07-01 08:42 | PDF | bl90262.pdf | BL | 2 | contract\_no | MC26-1105 | 99.8 |
| 260701-0007 | 2026-07-01 08:42 | PDF | bl90262.pdf | BL | 2 | container\_no | GESU2717309 | 99.8 |
| 260701-0008 | 2026-07-01 08:43 | PDF | DO\_38267.pdf | DO | 1 | bl\_no | OCVB58391698 | 99.5 |
| 260701-0008 | 2026-07-01 08:43 | PDF | DO\_38267.pdf | DO | 1 | container\_no | TGHU8631545 | 99.2 |
| 260701-0009 | 2026-07-01 08:46 | FAX | FAX\_20260701\_0005.tif | BL | 2 | bl\_no | GAXL91394851 | 90.3 |
| 260701-0009 | 2026-07-01 08:46 | FAX | FAX\_20260701\_0005.tif | BL | 2 | contract\_no | MC26-1216 | 77.1 |
| 260701-0009 | 2026-07-01 08:46 | FAX | FAX\_20260701\_0005.tif | BL | 2 | container\_no | GESU3369661 | 97.4 |
| 260701-0009 | 2026-07-01 08:46 | FAX | FAX\_20260701\_0005.tif | BL | 2 | container\_no | TCLU1551161 | 84.2 |
| 260701-0010 | 2026-07-01 08:55 | PDF | AN-70198.pdf | AN | 1 | bl\_no | SMBK78143936 | 99.8 |
| 260701-0010 | 2026-07-01 08:55 | PDF | AN-70198.pdf | AN | 1 | container\_no | CAIU8050102 | 99.5 |
| 260701-0010 | 2026-07-01 08:55 | PDF | AN-70198.pdf | AN | 1 | container\_no | TGHU4988236 | 99.4 |
| 260701-0011 | 2026-07-01 09:07 | SCAN | Scan\_20260701\_001.pdf | CI | 1 | contract\_no | MC26-1165 | 92.7 |
| 260701-0011 | 2026-07-01 09:07 | SCAN | Scan\_20260701\_001.pdf | CI | 1 | bl\_no | GAXL28531480 | 94.5 |
| 260701-0011 | 2026-07-01 09:07 | SCAN | Scan\_20260701\_001.pdf | CI | 1 | amount\_usd | 355731.41 | 74.5 |
| 260701-0012 | 2026-07-01 09:26 | PDF | FAT-21208.pdf | CI | 1 | contract\_no | MC26-1176 | 98.9 |
| 260701-0012 | 2026-07-01 09:26 | PDF | FAT-21208.pdf | CI | 1 | bl\_no | GAXL83357466 | 99.1 |
| 260701-0012 | 2026-07-01 09:26 | PDF | FAT-21208.pdf | CI | 1 | amount\_usd | 121390.62 | 99.1 |
| 260701-0013 | 2026-07-01 09:30 | SCAN | Scan\_20260701\_004.pdf | WN | 1 | contract\_no | MC26-1165 | 93.2 |
| 260701-0013 | 2026-07-01 09:30 | SCAN | Scan\_20260701\_004.pdf | WN | 1 | container\_no | SEGU6246639 | 96.5 |
| 260701-0013 | 2026-07-01 09:30 | SCAN | Scan\_20260701\_004.pdf | WN | 1 | net\_kg | 16485.5 | 93.8 |
| 260701-0014 | 2026-07-01 09:32 | PHOTO | IMG\_3964.jpg | CI | 1 | contract\_no | MC26-1101 | 85.2 |
| 260701-0014 | 2026-07-01 09:32 | PHOTO | IMG\_3964.jpg | CI | 1 | bl\_no | OCVB90508728 | 95.6 |
| 260701-0014 | 2026-07-01 09:32 | PHOTO | IMG\_3964.jpg | CI | 1 | amount\_usd | 117054.56 | 92.7 |
| 260701-0015 | 2026-07-01 09:34 | SCAN | Scan\_20260701\_007.pdf | WN | 1 | contract\_no | MC26-1150 | 97.9 |
| 260701-0015 | 2026-07-01 09:34 | SCAN | Scan\_20260701\_007.pdf | WN | 1 | container\_no | BMOU2580677 | 98.7 |
| 260701-0015 | 2026-07-01 09:34 | SCAN | Scan\_20260701\_007.pdf | WN | 1 | net\_kg | 18980.0 | 98.5 |
| 260701-0016 | 2026-07-01 09:34 | PDF | WeightNote-75975.pdf | WN | 1 | contract\_no | MC26-1256 | 98.9 |
| 260701-0016 | 2026-07-01 09:34 | PDF | WeightNote-75975.pdf | WN | 1 | container\_no | BMOU7607132 | 99.5 |
| 260701-0016 | 2026-07-01 09:34 | PDF | WeightNote-75975.pdf | WN | 1 | net\_kg | 19231.0 | 99.4 |
| 260701-0017 | 2026-07-01 09:37 | FAX | FAX\_20260701\_0009.tif | DO | 2 | bl\_no | OCVB54227357 | 89.9 |
| 260701-0017 | 2026-07-01 09:37 | FAX | FAX\_20260701\_0009.tif | DO | 2 | container\_no | GESU1792458 | 92.5 |
| 260701-0017 | 2026-07-01 09:37 | FAX | FAX\_20260701\_0009.tif | DO | 2 | container\_no | TGHU4503269 | 86.4 |
| 260701-0017 | 2026-07-01 09:37 | FAX | FAX\_20260701\_0009.tif | DO | 2 | container\_no | TEMU7822036 | 91.8 |
| 260701-0018 | 2026-07-01 09:43 | PDF | ICO\_47927.pdf | CO | 1 | contract\_no | MC26-1246 | 99.3 |
| 260701-0018 | 2026-07-01 09:43 | PDF | ICO\_47927.pdf | CO | 1 | ico\_mark | 013/0165/5701 | 99.8 |
| 260701-0019 | 2026-07-01 09:49 | FAX | FAX\_20260701\_0012.tif | CI | 1 | contract\_no | MC26-1180 | 86.2 |
| 260701-0019 | 2026-07-01 09:49 | FAX | FAX\_20260701\_0012.tif | CI | 1 | bl\_no | GAXL44250545 | 89.8 |
| 260701-0019 | 2026-07-01 09:49 | FAX | FAX\_20260701\_0012.tif | CI | 1 | amount\_usd | 325686.80 | 86.7 |
| 260701-0020 | 2026-07-01 09:51 | PHOTO | IMG\_7803.jpg | CI | 2 | contract\_no | MC26-1173 | 89.6 |
| 260701-0020 | 2026-07-01 09:51 | PHOTO | IMG\_7803.jpg | CI | 2 | bl\_no | TRNL62942510 | 79.0 |

… (2,492 more rows in the original file)

## pilot\_reads.csv

[Open the file](inputs/pilot_reads.csv) · CSV table, 524 KB

| doc\_id | received | channel | doc\_type | pages | field | read\_value | confidence | verified\_value | verifier | verify\_sec |
|---|---|---|---|---|---|---|---|---|---|---|
| 260202-0002 | 2026-02-02 07:32 | PDF | CI | 1 | contract\_no | MC26-0108 | 99.7 | MC26-0108 | EC | 17 |
| 260202-0002 | 2026-02-02 07:32 | PDF | CI | 1 | bl\_no | OCVB31451206 | 99.1 | OCVB31451206 | EC | 18 |
| 260202-0002 | 2026-02-02 07:32 | PDF | CI | 1 | amount\_usd | 184544.85 | 98.8 | 184544.85 | EC | 17 |
| 260202-0005 | 2026-02-02 08:00 | FAX | CI | 1 | contract\_no | MC26-0294 | 86.0 | MC26-0294 | EC | 23 |
| 260202-0005 | 2026-02-02 08:00 | FAX | CI | 1 | bl\_no | OCVB41786954 | 92.1 | OCVB41786954 | EC | 17 |
| 260202-0005 | 2026-02-02 08:00 | FAX | CI | 1 | amount\_usd | 299565.35 | 93.5 | 299565.35 | EC | 17 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | bl\_no | OCVB50392209 | 99.1 | OCVB50392209 | JL | 10 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | container\_no | SEGU7217050 | 99.6 | SEGU7217050 | JL | 24 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | container\_no | CAIU1908186 | 98.9 | CAIU1908186 | JL | 22 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | container\_no | TGHU7342070 | 99.2 | TGHU7342070 | JL | 10 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | container\_no | TCLU7229213 | 99.3 | TCLU7229213 | JL | 22 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | container\_no | GESU9375023 | 99.6 | GESU9375023 | JL | 22 |
| 260202-0006 | 2026-02-02 08:02 | PDF | DO | 1 | container\_no | FCIU9694387 | 99.4 | FCIU9694387 | JL | 7 |
| 260202-0009 | 2026-02-02 08:23 | SCAN | BL | 2 | bl\_no | GAXL95970576 | 94.5 | GAXL95970576 | VA | 26 |
| 260202-0009 | 2026-02-02 08:23 | SCAN | BL | 2 | contract\_no | MC26-8284 | 66.6 | MC26-0284 | VA | 29 |
| 260202-0009 | 2026-02-02 08:23 | SCAN | BL | 2 | container\_no | TCNU5823630 | 93.7 | TCNU5823630 | VA | 18 |
| 260202-0009 | 2026-02-02 08:23 | SCAN | BL | 2 | container\_no | FCIU8283653 | 95.0 | FCIU8283653 | VA | 25 |
| 260202-0012 | 2026-02-02 08:28 | FAX | CI | 1 | contract\_no | MC26-0163 | 96.8 | MC26-0163 | EC | 20 |
| 260202-0012 | 2026-02-02 08:28 | FAX | CI | 1 | bl\_no | GAXL76696231 | 87.6 | GAXL76696231 | EC | 30 |
| 260202-0012 | 2026-02-02 08:28 | FAX | CI | 1 | amount\_usd | 135193.10 | 91.4 | 135193.10 | EC | 27 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | bl\_no | TRNL51441573 | 99.2 | TRNL51441573 | JL | 15 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | container\_no | GESU3807979 | 99.0 | GESU3807979 | JL | 16 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | container\_no | TCLU9416297 | 99.2 | TCLU9416297 | JL | 15 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | container\_no | TGHU2014525 | 99.4 | TGHU2014525 | JL | 16 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | container\_no | BMOU5257903 | 99.7 | BMOU5257903 | JL | 18 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | container\_no | CAIU9355702 | 99.4 | CAIU9355702 | JL | 15 |
| 260202-0014 | 2026-02-02 08:41 | PDF | AN | 1 | container\_no | TEMU1362993 | 98.9 | TEMU1362993 | JL | 18 |
| 260202-0016 | 2026-02-02 08:41 | PDF | WN | 1 | contract\_no | MC26-0237 | 99.1 | MC26-0237 | JL | 19 |
| 260202-0016 | 2026-02-02 08:41 | PDF | WN | 1 | container\_no | DFSU4795871 | 99.7 | DFSU4795871 | JL | 16 |
| 260202-0016 | 2026-02-02 08:41 | PDF | WN | 1 | net\_kg | 16778.0 | 99.4 | 16778.0 | JL | 23 |
| 260202-0018 | 2026-02-02 08:49 | SCAN | CI | 1 | contract\_no | MC26-0301 | 99.1 | MC26-0301 | EC | 17 |
| 260202-0018 | 2026-02-02 08:49 | SCAN | CI | 1 | bl\_no | SMBK36284223 | 93.6 | SMBK36284223 | EC | 15 |
| 260202-0018 | 2026-02-02 08:49 | SCAN | CI | 1 | amount\_usd | 283250.61 | 94.2 | 283250.61 | EC | 15 |
| 260202-0020 | 2026-02-02 08:59 | FAX | CI | 1 | contract\_no | MC26-0239 | 88.8 | MC26-0239 | EC | 27 |
| 260202-0020 | 2026-02-02 08:59 | FAX | CI | 1 | bl\_no | TRNL60312218 | 99.3 | TRNL60312218 | EC | 19 |
| 260202-0020 | 2026-02-02 08:59 | FAX | CI | 1 | amount\_usd | 308849.94 | 88.5 | 308849.94 | EC | 25 |
| 260202-0021 | 2026-02-02 09:00 | FAX | DO | 2 | bl\_no | SMBK92562842 | 89.4 | SMBK92562842 | EC | 21 |
| 260202-0021 | 2026-02-02 09:00 | FAX | DO | 2 | container\_no | CAIU8043253 | 91.2 | CAIU8043253 | EC | 27 |
| 260202-0022 | 2026-02-02 09:03 | FAX | WN | 1 | contract\_no | MC26-0170 | 91.4 | MC26-0170 | EC | 22 |
| 260202-0022 | 2026-02-02 09:03 | FAX | WN | 1 | container\_no | TGHU9181458 | 91.5 | TGHU9181458 | EC | 22 |
| 260202-0022 | 2026-02-02 09:03 | FAX | WN | 1 | net\_kg | 19140.5 | 98.9 | 19140.5 | EC | 19 |
| 260202-0024 | 2026-02-02 09:14 | FAX | WN | 1 | contract\_no | MC26-0201 | 91.5 | MC26-0201 | VA | 21 |
| 260202-0024 | 2026-02-02 09:14 | FAX | WN | 1 | container\_no | CAIU3413437 | 92.8 | CAIU3413437 | VA | 25 |
| 260202-0024 | 2026-02-02 09:14 | FAX | WN | 1 | net\_kg | 19262.5 | 92.2 | 19262.5 | VA | 29 |
| 260202-0027 | 2026-02-02 09:21 | PDF | WN | 1 | contract\_no | MC26-0228 | 99.2 | MC26-0228 | EC | 15 |
| 260202-0027 | 2026-02-02 09:21 | PDF | WN | 1 | container\_no | SEGU2496619 | 99.6 | SEGU2496619 | EC | 22 |
| 260202-0027 | 2026-02-02 09:21 | PDF | WN | 1 | net\_kg | 19056.0 | 99.1 | 19056.0 | EC | 12 |
| 260202-0029 | 2026-02-02 09:24 | SCAN | AN | 1 | bl\_no | GAXL89685116 | 97.6 | GAXL89685116 | EC | 14 |
| 260202-0029 | 2026-02-02 09:24 | SCAN | AN | 1 | container\_no | FCIU9714890 | 95.6 | FCIU9714890 | EC | 11 |
| 260202-0030 | 2026-02-02 10:15 | FAX | WN | 1 | contract\_no | MC26-0200 | 79.4 | MC26-0200 | JL | 16 |
| 260202-0030 | 2026-02-02 10:15 | FAX | WN | 1 | container\_no | TCLU1525943 | 96.4 | TCLU1525943 | JL | 20 |
| 260202-0030 | 2026-02-02 10:15 | FAX | WN | 1 | net\_kg | 18952.0 | 90.1 | 18952.0 | JL | 33 |
| 260202-0031 | 2026-02-02 10:33 | PDF | CO | 2 | contract\_no | MC26-0235 | 99.3 | MC26-0235 | EC | 19 |
| 260202-0031 | 2026-02-02 10:33 | PDF | CO | 2 | ico\_mark | 011/0224/7510 | 99.0 | 011/0224/7510 | EC | 20 |
| 260202-0033 | 2026-02-02 10:34 | SCAN | CI | 1 | contract\_no | MC26-0168 | 89.0 | MC26-0168 | EC | 24 |
| 260202-0033 | 2026-02-02 10:34 | SCAN | CI | 1 | bl\_no | GAXL50120961 | 81.3 | GAXL50120961 | EC | 16 |
| 260202-0033 | 2026-02-02 10:34 | SCAN | CI | 1 | amount\_usd | 139686.05 | 99.6 | 139686.05 | EC | 19 |
| 260202-0036 | 2026-02-02 10:37 | FAX | AN | 2 | bl\_no | TRNL68274038 | 90.1 | TRNL68274038 | VA | 17 |
| 260202-0036 | 2026-02-02 10:37 | FAX | AN | 2 | container\_no | CAIU3413437 | 93.6 | CAIU3413437 | VA | 13 |

… (6,389 more rows in the original file)

## review\_desk\_july.xlsx

[Open the file](inputs/review_desk_july.xlsx) · Excel workbook, 9 KB

**Sheet: Hours**

| Review desk hours set aside for the Marigny hold folder (daily intake is staffed separately) |   |   |   |   |   |
|---|---|---|---|---|---|
| date | day | Judith Long | Emma Crawford | total hours | note |
| 2026-07-23 | Thu | 2.5 | 2 | 4.5 | from 9:30, after the first run |
| 2026-07-24 | Fri | 2 | 1.5 | 3.5 | work must be finished by 3:30 for the 4:00 run |
| 2026-07-27 | Mon | 1.5 | 1.5 | 3 |   |
| 2026-07-28 | Tue | 1.5 | 1.5 | 3 | finished by 3:30 |
| 2026-07-29 | Wed | 1 | 1 | 2 | Emma on leave from the 30th |

**Sheet: Minutes per document**

| Average minutes to clear one document, all values, timed June 8 to 26 |   |   |
|---|---|---|
| channel | minutes | documents timed |
| PDF | 3 | 96 |
| SCAN | 4 | 141 |
| PHOTO | 5 | 22 |
| FAX | 6 | 153 |

**Sheet: June recheck**

| Second-person recheck of documents cleared by the desk, June 8 to 26 |   |   |   |
|---|---|---|---|
| documents rechecked | 412 |   |   |
| documents with a value still wrong after clearing | 3 |   |   |
| doc\_id | doc\_type | channel | what was wrong |
| 260611-0034 | WN | FAX | net\_kg 19,316.0 cleared as 19,816.0 |
| 260617-0009 | CI | SCAN | two digits of amount\_usd swapped |
| 260624-0052 | CO | FAX | contract\_no cleared as the next number up |

## shipment\_register\_2026-07-20.xlsx

[Open the file](inputs/shipment_register_2026-07-20.xlsx) · Excel workbook, 200 KB

**Sheet: Shipments**

| contract\_no | bl\_no | vessel\_voyage | eta | origin | supplier | containers | bags | nominal\_net\_kg |
|---|---|---|---|---|---|---|---|---|
| MC26-0001 | TRNL24710660 | Punta Morena 21N | 2026-01-15 | Peru | Cooperativa Valle Tambo | 4 | 1100 | 75900 |
| MC26-0002 | TRNL97031728 | Punta Morena 19N | 2026-01-03 | Vietnam | Dak Hoa Coffee JSC | 1 | 275 | 16500 |
| MC26-0003 | OCVB20268408 | Cape Lorne 39W | 2026-01-03 | Colombia | Cafés del Alto Nare | 3 | 830 | 58100 |
| MC26-0004 | GAXL41013507 | Santa Ysabel 47N | 2026-01-18 | Vietnam | Dak Hoa Coffee JSC | 3 | 915 | 54900 |
| MC26-0005 | TRNL45308410 | Nordic Teal 30N | 2026-01-03 | Brazil | Cooperativa Serra do Mogno | 1 | 320 | 19200 |
| MC26-0006 | GAXL91037021 | Gulf Meridian 47W | 2026-01-08 | Brazil | Exportadora Vale Pardo | 2 | 600 | 36000 |
| MC26-0007 | OCVB57978014 | Ocean Larkspur 19N | 2026-01-09 | Uganda | Lake Crest Coffees Ltd | 1 | 320 | 19200 |
| MC26-0008 | OCVB38104789 | Gulf Meridian 41W | 2026-01-12 | Uganda | Lake Crest Coffees Ltd | 2 | 620 | 37200 |
| MC26-0009 | TRNL82426384 | Punta Morena 33N | 2026-01-03 | Colombia | Cafés del Alto Nare | 3 | 805 | 56350 |
| MC26-0010 | SMBK44068111 | Atlantic Heron 22W | 2026-01-08 | Mexico | Beneficio Cerro Azul | 2 | 525 | 36225 |
| MC26-0011 | SMBK25295055 | Río Magdalena Star 19W | 2026-01-05 | Peru | Cooperativa Valle Tambo | 1 | 275 | 18975 |
| MC26-0012 | TRNL47010365 | Nordic Teal 21N | 2026-01-04 | Vietnam | Dak Hoa Coffee JSC | 2 | 580 | 34800 |
| MC26-0013 | SMBK83530280 | Gulf Meridian 29N | 2026-01-03 | Uganda | Lake Crest Coffees Ltd | 1 | 280 | 16800 |
| MC26-0014 | TRNL88496979 | Gulf Meridian 23N | 2026-01-10 | Guatemala | Beneficio Los Encinos | 1 | 250 | 17250 |
| MC26-0015 | GAXL86629315 | Baltic Wren 36W | 2026-01-15 | Brazil | Cooperativa Serra do Mogno | 1 | 300 | 18000 |
| MC26-0016 | SMBK76475577 | Santa Ysabel 18N | 2026-01-03 | Mexico | Beneficio Cerro Azul | 5 | 1330 | 91770 |
| MC26-0017 | GAXL67244792 | Atlantic Heron 39N | 2026-01-17 | Colombia | Trilladora San Isidro | 1 | 275 | 19250 |
| MC26-0018 | OCVB27183128 | Santa Ysabel 45N | 2026-01-04 | Colombia | Cafés del Alto Nare | 1 | 280 | 19600 |
| MC26-0019 | TRNL88385553 | Cape Lorne 27W | 2026-01-03 | Brazil | Cooperativa Serra do Mogno | 2 | 620 | 37200 |
| MC26-0020 | GAXL31360729 | Santa Ysabel 34W | 2026-01-07 | Brazil | Exportadora Vale Pardo | 1 | 280 | 16800 |
| MC26-0021 | GAXL35731648 | Baltic Wren 44N | 2026-01-03 | Brazil | Cooperativa Serra do Mogno | 3 | 960 | 57600 |
| MC26-0022 | SMBK87067619 | Santa Ysabel 46N | 2026-01-13 | Colombia | Trilladora San Isidro | 1 | 275 | 19250 |
| MC26-0023 | OCVB35765572 | Cape Lorne 41N | 2026-01-24 | Guatemala | Beneficio Los Encinos | 2 | 555 | 38295 |
| MC26-0024 | GAXL45206722 | Gulf Meridian 33W | 2026-01-17 | Peru | Cooperativa Valle Tambo | 1 | 275 | 18975 |
| MC26-0025 | SMBK82814223 | Cape Lorne 22W | 2026-01-11 | Colombia | Trilladora San Isidro | 1 | 250 | 17500 |
| MC26-0026 | OCVB30815028 | Gulf Meridian 37W | 2026-01-26 | Mexico | Beneficio Cerro Azul | 6 | 1630 | 112470 |
| MC26-0027 | TRNL72890494 | Gulf Meridian 32W | 2026-01-09 | Mexico | Beneficio Cerro Azul | 1 | 275 | 18975 |
| MC26-0028 | TRNL96172166 | Río Magdalena Star 45N | 2026-01-13 | Brazil | Exportadora Vale Pardo | 1 | 300 | 18000 |
| MC26-0029 | GAXL47860779 | Gulf Meridian 44W | 2026-01-22 | Uganda | Lake Crest Coffees Ltd | 4 | 1240 | 74400 |
| MC26-0030 | GAXL69989138 | Atlantic Heron 24N | 2026-01-03 | Peru | Cooperativa Valle Tambo | 2 | 550 | 37950 |
| MC26-0031 | GAXL62912724 | Cape Lorne 44W | 2026-01-13 | Brazil | Cooperativa Serra do Mogno | 2 | 620 | 37200 |
| MC26-0032 | OCVB29083999 | Río Magdalena Star 25W | 2026-01-13 | Mexico | Beneficio Cerro Azul | 3 | 835 | 57615 |
| MC26-0033 | TRNL77408033 | Isla Verde 22W | 2026-01-11 | Honduras | Exportadora Río Lindo | 4 | 1075 | 74175 |
| MC26-0034 | OCVB97394640 | Nordic Teal 25W | 2026-01-10 | Guatemala | Beneficio Los Encinos | 3 | 800 | 55200 |
| MC26-0035 | GAXL24695685 | Baltic Wren 27W | 2026-01-21 | Brazil | Cooperativa Serra do Mogno | 1 | 300 | 18000 |
| MC26-0036 | GAXL28298379 | Atlantic Heron 38N | 2026-01-10 | Guatemala | Beneficio Los Encinos | 1 | 250 | 17250 |
| MC26-0037 | SMBK35969201 | Punta Morena 21N | 2026-01-08 | Vietnam | Dak Hoa Coffee JSC | 2 | 640 | 38400 |
| MC26-0038 | OCVB53177714 | Gulf Meridian 41N | 2026-01-03 | Colombia | Trilladora San Isidro | 3 | 775 | 54250 |
| MC26-0039 | GAXL54878662 | Isla Verde 47N | 2026-01-16 | Brazil | Exportadora Vale Pardo | 4 | 1215 | 72900 |
| MC26-0040 | GAXL33706245 | Baltic Wren 28N | 2026-01-15 | Vietnam | Dak Hoa Coffee JSC | 3 | 875 | 52500 |
| MC26-0041 | SMBK76699269 | Isla Verde 39N | 2026-01-03 | Vietnam | Dak Hoa Coffee JSC | 4 | 1200 | 72000 |
| MC26-0042 | GAXL89565098 | Nordic Teal 24W | 2026-01-11 | Guatemala | Beneficio Los Encinos | 6 | 1605 | 110745 |
| MC26-0043 | SMBK72730136 | Baltic Wren 37W | 2026-01-31 | Vietnam | Dak Hoa Coffee JSC | 1 | 300 | 18000 |
| MC26-0044 | GAXL74659226 | Santa Ysabel 47W | 2026-01-26 | Vietnam | Dak Hoa Coffee JSC | 1 | 280 | 16800 |
| MC26-0045 | OCVB87839195 | Atlantic Heron 21W | 2026-01-04 | Uganda | Lake Crest Coffees Ltd | 4 | 1190 | 71400 |
| MC26-0046 | SMBK58791641 | Gulf Meridian 20N | 2026-01-07 | Vietnam | Dak Hoa Coffee JSC | 1 | 320 | 19200 |
| MC26-0047 | TRNL95389497 | Punta Morena 34W | 2026-01-26 | Peru | Cooperativa Valle Tambo | 2 | 555 | 38295 |
| MC26-0048 | TRNL53012582 | Isla Verde 45N | 2026-01-21 | Vietnam | Dak Hoa Coffee JSC | 2 | 600 | 36000 |
| MC26-0049 | GAXL65742166 | Baltic Wren 38W | 2026-01-10 | Brazil | Exportadora Vale Pardo | 1 | 280 | 16800 |
| MC26-0050 | GAXL58560510 | Punta Morena 24W | 2026-01-25 | Colombia | Trilladora San Isidro | 1 | 275 | 19250 |
| MC26-0051 | GAXL93878696 | Baltic Wren 42W | 2026-01-16 | Vietnam | Dak Hoa Coffee JSC | 1 | 300 | 18000 |
| MC26-0052 | SMBK70983746 | Santa Ysabel 33N | 2026-02-01 | Mexico | Beneficio Cerro Azul | 3 | 830 | 57270 |
| MC26-0053 | OCVB48144319 | Nordic Teal 40N | 2026-01-22 | Vietnam | Dak Hoa Coffee JSC | 1 | 300 | 18000 |
| MC26-0054 | SMBK56684998 | Baltic Wren 30W | 2026-01-19 | Brazil | Exportadora Vale Pardo | 1 | 320 | 19200 |
| MC26-0055 | OCVB68510451 | Santa Ysabel 37N | 2026-01-26 | Brazil | Cooperativa Serra do Mogno | 1 | 275 | 16500 |
| MC26-0056 | OCVB34036404 | Baltic Wren 19N | 2026-01-09 | Colombia | Trilladora San Isidro | 1 | 250 | 17500 |
| MC26-0057 | SMBK33309992 | Gulf Meridian 19W | 2026-01-05 | Colombia | Cafés del Alto Nare | 1 | 275 | 19250 |
| MC26-0058 | GAXL54939463 | Atlantic Heron 26W | 2026-01-06 | Guatemala | Beneficio Los Encinos | 1 | 275 | 18975 |
| MC26-0059 | SMBK49240974 | Nordic Teal 39N | 2026-01-17 | Peru | Cooperativa Valle Tambo | 1 | 275 | 18975 |

… (1,271 more rows in the original file)

**Sheet: Containers**

| contract\_no | seq | container\_no | bags | nominal\_net\_kg | warehouse | trucker | last\_free\_day | gate\_out |
|---|---|---|---|---|---|---|---|---|
| MC26-0001 | 1 | TCLU2082639 | 275 | 18975 | PSB | RPC | 2026-01-23 | 2026-01-23 |
| MC26-0001 | 2 | GESU3187883 | 275 | 18975 | PSB | RPC | 2026-01-23 | 2026-01-26 |
| MC26-0001 | 3 | BMOU5481317 | 275 | 18975 | PSB | RPC | 2026-01-23 | 2026-01-23 |
| MC26-0001 | 4 | GESU1854230 | 275 | 18975 | PSB | RPC | 2026-01-23 | 2026-01-26 |
| MC26-0002 | 1 | FCIU8400678 | 275 | 16500 | TDS | CHD | 2026-01-12 | 2026-01-07 |
| MC26-0003 | 1 | TCNU9176505 | 275 | 19250 | TDS | CIH | 2026-01-09 | 2026-01-07 |
| MC26-0003 | 2 | DFSU1543500 | 280 | 19600 | TDS | CIH | 2026-01-09 | 2026-01-07 |
| MC26-0003 | 3 | TCLU2204090 | 275 | 19250 | TDS | CIH | 2026-01-09 | 2026-01-07 |
| MC26-0004 | 1 | DFSU8835360 | 275 | 16500 | ACS | CHD | 2026-01-27 | 2026-01-23 |
| MC26-0004 | 2 | TCLU7944490 | 320 | 19200 | ACS | CHD | 2026-01-27 | 2026-01-26 |
| MC26-0004 | 3 | CAIU3303050 | 320 | 19200 | ACS | CHD | 2026-01-27 | 2026-01-22 |
| MC26-0005 | 1 | TCLU5703051 | 320 | 19200 | PSB | RPC | 2026-01-09 | 2026-01-07 |
| MC26-0006 | 1 | GESU9775760 | 300 | 18000 | PSB | CHD | 2026-01-15 | 2026-01-14 |
| MC26-0006 | 2 | DFSU5920957 | 300 | 18000 | PSB | CHD | 2026-01-15 | 2026-01-13 |
| MC26-0007 | 1 | DFSU1820076 | 320 | 19200 | ACS | CIH | 2026-01-16 | 2026-01-16 |
| MC26-0008 | 1 | BMOU3413648 | 300 | 18000 | TDS | CHD | 2026-01-20 | 2026-01-21 |
| MC26-0008 | 2 | GESU3165992 | 320 | 19200 | TDS | CHD | 2026-01-20 | 2026-01-20 |
| MC26-0009 | 1 | TEMU3592022 | 275 | 19250 | TDS | RPC | 2026-01-09 | 2026-01-14 |
| MC26-0009 | 2 | FCIU6304870 | 280 | 19600 | TDS | RPC | 2026-01-09 | 2026-01-14 |
| MC26-0009 | 3 | TEMU3817108 | 250 | 17500 | TDS | RPC | 2026-01-09 | 2026-01-07 |
| MC26-0010 | 1 | SEGU2986811 | 275 | 18975 | ACS | CIH | 2026-01-16 | 2026-01-13 |
| MC26-0010 | 2 | SEGU8388397 | 250 | 17250 | ACS | CIH | 2026-01-16 | 2026-01-22 |
| MC26-0011 | 1 | TCNU4190033 | 275 | 18975 | TDS | CHD | 2026-01-12 | 2026-01-08 |
| MC26-0012 | 1 | GESU2793700 | 280 | 16800 | PSB | CIH | 2026-01-12 | 2026-01-15 |
| MC26-0012 | 2 | TEMU9741458 | 300 | 18000 | PSB | CIH | 2026-01-12 | 2026-01-15 |
| MC26-0013 | 1 | FCIU3171115 | 280 | 16800 | PSB | CHD | 2026-01-12 | 2026-01-09 |
| MC26-0014 | 1 | FCIU6367312 | 250 | 17250 | ACS | CHD | 2026-01-16 | 2026-01-14 |
| MC26-0015 | 1 | TCNU9719074 | 300 | 18000 | JRW | RPC | 2026-01-26 | 2026-01-21 |
| MC26-0016 | 1 | SEGU8658614 | 280 | 19320 | PSB | CIH | 2026-01-09 | 2026-01-08 |
| MC26-0016 | 2 | TCLU6317310 | 275 | 18975 | PSB | CIH | 2026-01-09 | 2026-01-12 |
| MC26-0016 | 3 | BMOU3756190 | 275 | 18975 | PSB | CIH | 2026-01-09 | 2026-01-08 |
| MC26-0016 | 4 | TCLU8090210 | 250 | 17250 | PSB | CIH | 2026-01-09 | 2026-01-09 |
| MC26-0016 | 5 | TCNU3398655 | 250 | 17250 | PSB | CIH | 2026-01-09 | 2026-01-07 |
| MC26-0017 | 1 | DFSU7660252 | 275 | 19250 | TDS | RPC | 2026-01-26 | 2026-01-22 |
| MC26-0018 | 1 | DFSU6699136 | 280 | 19600 | JRW | CIH | 2026-01-09 | 2026-01-09 |
| MC26-0019 | 1 | SEGU4187096 | 320 | 19200 | ACS | CHD | 2026-01-09 | 2026-01-07 |
| MC26-0019 | 2 | TCLU2622531 | 300 | 18000 | ACS | CHD | 2026-01-09 | 2026-01-07 |
| MC26-0020 | 1 | FCIU1542351 | 280 | 16800 | TDS | RPC | 2026-01-14 | 2026-01-15 |
| MC26-0021 | 1 | SEGU7153844 | 320 | 19200 | PSB | CHD | 2026-01-09 | 2026-01-06 |
| MC26-0021 | 2 | BMOU8540521 | 320 | 19200 | PSB | CHD | 2026-01-09 | 2026-01-06 |
| MC26-0021 | 3 | BMOU6411248 | 320 | 19200 | PSB | CHD | 2026-01-09 | 2026-01-07 |
| MC26-0022 | 1 | FCIU7069966 | 275 | 19250 | PSB | CIH | 2026-01-22 | 2026-01-21 |
| MC26-0023 | 1 | DFSU9720643 | 275 | 18975 | ACS | CHD | 2026-02-02 | 2026-02-02 |
| MC26-0023 | 2 | TEMU6164809 | 280 | 19320 | ACS | CHD | 2026-02-02 | 2026-02-02 |
| MC26-0024 | 1 | TGHU9137141 | 275 | 18975 | ACS | CHD | 2026-01-27 | 2026-01-30 |
| MC26-0025 | 1 | CAIU3139898 | 250 | 17500 | TDS | CHD | 2026-01-16 | 2026-01-14 |
| MC26-0026 | 1 | TGHU2144278 | 275 | 18975 | ACS | RPC | 2026-02-02 | 2026-01-30 |
| MC26-0026 | 2 | TGHU2410763 | 280 | 19320 | ACS | RPC | 2026-02-02 | 2026-01-29 |
| MC26-0026 | 3 | SEGU1307011 | 275 | 18975 | ACS | RPC | 2026-02-02 | 2026-02-02 |
| MC26-0026 | 4 | FCIU4284918 | 250 | 17250 | ACS | RPC | 2026-02-02 | 2026-02-05 |
| MC26-0026 | 5 | TGHU3654846 | 275 | 18975 | ACS | RPC | 2026-02-02 | 2026-02-02 |
| MC26-0026 | 6 | BMOU5415254 | 275 | 18975 | ACS | RPC | 2026-02-02 | 2026-02-03 |
| MC26-0027 | 1 | CAIU1469524 | 275 | 18975 | ACS | CHD | 2026-01-16 | 2026-01-16 |
| MC26-0028 | 1 | TCLU7626442 | 300 | 18000 | PSB | RPC | 2026-01-21 | 2026-01-26 |
| MC26-0029 | 1 | CAIU2591630 | 280 | 16800 | PSB | RPC | 2026-01-29 | 2026-01-26 |
| MC26-0029 | 2 | TCLU4437384 | 320 | 19200 | PSB | RPC | 2026-01-29 | 2026-01-28 |
| MC26-0029 | 3 | DFSU6325497 | 320 | 19200 | PSB | RPC | 2026-01-29 | 2026-01-30 |
| MC26-0029 | 4 | CAIU4998096 | 320 | 19200 | PSB | RPC | 2026-01-29 | 2026-01-26 |
| MC26-0030 | 1 | SEGU6588708 | 275 | 18975 | ACS | CHD | 2026-01-09 | 2026-01-14 |

… (2,812 more rows in the original file)

**Sheet: Codes**

| code | name | kind |
|---|---|---|
| PSB | Press Street Bonded Warehouse | warehouse |
| ACS | Almonaster Coffee Storage | warehouse |
| TDS | Tchoupitoulas Dock Storage | warehouse |
| JRW | Jourdan Road Warehouse | warehouse |
| CHD | Chef Highway Drayage | trucker |
| RPC | River Parish Cartage | trucker |
| CIH | Crescent Intermodal Haulers | trucker |
| TRD | Marigny Coffee traffic desk | client |
| ACC | Marigny Coffee accounts | client |
| LAB | Marigny Coffee cupping lab | client |
| Register export, Marigny Coffee &amp; Commodities only. All 2026 shipments. Run 2026-07-20 07:00. |   |   |
| gate\_out blank = container has not left the terminal as of the export. |   |   |
