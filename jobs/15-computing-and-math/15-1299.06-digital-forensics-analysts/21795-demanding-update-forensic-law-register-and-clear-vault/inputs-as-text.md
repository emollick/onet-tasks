# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-03\_Riley\_NAS-EV2\_shelf\_return.eml

[Open the file](inputs/2026-12-03_Riley_NAS-EV2_shelf_return.eml) · email, 2 KB

```
From: Ngozi Riley <ngozi.riley@caddoridge-trans.com>
To: Glenda Howell <glenda.howell@caddoridge-trans.com>
Cc: Maria Ward <maria.ward@caddoridge-trans.com>
Date: Thu, 03 Dec 2026 14:18:00 -0600
Subject: NAS-EV2 shelf return, need evidence volume down by Dec 31

Glenda,

Following up from Monday. Shelves 2 through 4 of NAS-EV2 are on the lease that ends December 31 and the lessor is collecting them January 4. We are not renewing. What stays is one shelf with 40 TB usable, and I will not run it above 85 percent, so the evidence volume has to be at or under 34.0 TB by close of business December 31.

Today it holds 128.3 TB of evidence files. That is the same count as Maria's inventory, 1 TB = 1,000 GB, snapshots not included.

Two things about deletes:

- Deleting a file does not give the space back by itself. We keep 35 days of daily snapshots on NAS-EV2, and the replica at the Conway DR site keeps 60 days. Deleted evidence sits in both until they age out.
- We can drop snapshots by hand at both sites, file by file. I need the list with item IDs by noon two business days before the delete. For the 18th that is noon Wednesday the 16th.

There is no money for another array before the second quarter. We do have an LTO-9 drive here with hardware encryption and about 20 blank tapes (18 TB native each) that your team can use. I can also lend a pair of encrypted 20 TB drives. I cannot say whether evidence is allowed on either, that is your side.

Ngozi Riley
Enterprise Storage
Caddo Ridge Transportation, Inc.
```

## Evidence\_Inventory\_2026-12-07.xlsx

[Open the file](inputs/Evidence_Inventory_2026-12-07.xlsx) · Excel workbook, 45 KB

**Sheet: Items**

| Digital evidence inventory, Digital Forensics Lab, Little Rock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 2026-12-07 07:42 by M. Ward. 305 items, all matters. Sizes in GB (1 TB = 1,000 GB). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item ID | Matter | Item type | Description | Media / format | Owner | Custodian ID | Unit | Data range | Made from | Location | Size (GB) | Acquired | Acquisition SHA-256 | External ref. | Remarks |
| EV-01210 | DFI-19-003 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-19-003 | 2.2 | 2019-02-12 | d1d7417f9a7f859c8662110f80eb991a76eb544f3331cb49519e580427f6df90 |   |   |
| EV-01212 | DFI-19-003 | Original | Dell Latitude 5490 internal drive, E-20417 | SATA SSD 256 GB | Company | E-20417 |   |   |   | Locker A-03 | 256 | 2019-02-15 |   |   |   |
| EV-01213 | DFI-19-003 | Master image | E01 image of E-20417 laptop drive | Disk image (E01) | Company | E-20417 |   |   | EV-01212 | NAS-EV2 /DFI-19-003 | 188 | 2019-02-15 | 6a6e0d6a78ba28e9be6cffe6ea9166b6b17808f5c18c45ac1df0e8b60c23b57a |   |   |
| EV-01216 | DFI-21-052 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-21-052 | 0.6 | 2021-11-30 | 696416e5127c330145f49e61181f5bba8726bfda3f60e0908a769624af9af57a |   |   |
| EV-01218 | DFI-21-052 | Derived data | Settlement system export and vendor master, 2019-2021 | Data extract | Company | E-25530 |   | 2019-01 to 2021-11 |   | NAS-EV2 /DFI-21-052 | 310.5 | 2021-12-01 | 1fd623fde5e92e4d51ffa7e29a8b2df9b3cae2a4cc6ade7bc326fab68ce2fe3d |   |   |
| EV-01219 | DFI-21-052 | Original | Dell Latitude 7430 internal drive, E-25530 | NVMe SSD 512 GB | Company | E-25530 |   |   |   | Locker B-01 | 512 | 2021-12-02 |   |   |   |
| EV-01220 | DFI-21-052 | Master image | E01 image of E-25530 laptop drive | Disk image (E01) | Company | E-25530 |   |   | EV-01219 | NAS-EV2 /DFI-21-052 | 402 | 2021-12-02 | 4e5cd9cedd0865288d00868f7f7c89f7a03dc7990a2922831b8615b3537bff64 |   |   |
| EV-01221 | DFI-21-052 | Working copy | Working copy, E-25530 laptop image | Disk image (E01) | Company | E-25530 |   |   | EV-01220 | NAS-EV2 /DFI-21-052 | 402 | 2021-12-03 | 4e5cd9cedd0865288d00868f7f7c89f7a03dc7990a2922831b8615b3537bff64 |   |   |
| EV-01222 | DFI-21-052 | Master image | Image of AP file share FIN-AP02 | Logical image (L01) | Company |   |   |   |   | NAS-EV2 /DFI-21-052 | 2870 | 2021-12-05 | 48ce210e1a73b7b3145a1e56b9b720516c42ca277e92e652d048b91c53def372 |   |   |
| EV-01225 | DFI-21-052 | Original | USB flash drive found in desk, E-25530 | USB flash drive 64 GB | Company | E-25530 |   |   |   | Locker C-24 | 64 | 2021-12-07 |   |   |   |
| EV-01226 | DFI-22-007 | Original | Road/driver dash camera card, Unit 61177 | microSD card 256 GB | Company | D-16644 | 61177 | 2022-02 to 2022-03 |   | Locker D-18 | 256 | 2022-02-28 |   |   |   |
| EV-01229 | DFI-22-007 | Master image | Forensic image of camera media, Unit 61177 | Disk image (E01) | Company | D-16644 | 61177 | 2022-02 to 2022-03 | EV-01226 | NAS-EV2 /DFI-22-007 | 206 | 2022-02-28 | c2a3d59483fbb435cab8d956df79e4d52607fa65449da9c8c7ec35c1fe1c862b |   |   |
| EV-01230 | DFI-22-007 | Derived data | ECM download set and ELD/telematics extract, Unit 61177 | Data extract | Company | D-16644 | 61177 | 2022-02 to 2022-03 |   | NAS-EV2 /DFI-22-007 | 2.9 | 2022-03-04 | 6ecb7dda4b23ae7372df970ec4b013602f1aa4a4b197ba07bd2b75124b1860fd |   |   |
| EV-01231 | DFI-22-007 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-22-007 | 2.1 | 2022-03-08 | 2f3900b1951d14f8c6c85f2f93b70e86464c99eabc82ec20a71824e9c45840ba |   |   |
| EV-01234 | DFI-22-018 | Original | Engine control module pulled from Unit 54902 | ECM module | Company | D-18233 | 54902 | 2022-06 |   | Locker D-24 | 0.1 | 2022-06-10 |   |   |   |
| EV-01235 | DFI-22-018 | Original | iPhone 12 handset, D-18233 | Smartphone | Company | D-18233 |   | 2022-05 to 2022-06 |   | Locker B-05 | 128 | 2022-06-10 |   |   |   |
| EV-01236 | DFI-22-018 | Master image | Full file system extraction, D-18233 handset | Mobile extraction (UFDR/ZIP) | Company | D-18233 |   | 2022-05 to 2022-06 | EV-01235 | NAS-EV2 /DFI-22-018 | 96.4 | 2022-06-10 | d6d40640818c6a44a220bb9517e1cdb83a77f19a56d4f88708174eea182c9ec3 |   |   |
| EV-01237 | DFI-22-018 | Working copy | Working copy, D-18233 handset extraction | Mobile extraction (UFDR/ZIP) | Company | D-18233 |   | 2022-05 to 2022-06 | EV-01236 | NAS-EV2 /DFI-22-018 | 96.4 | 2022-06-10 | d6d40640818c6a44a220bb9517e1cdb83a77f19a56d4f88708174eea182c9ec3 |   |   |
| EV-01238 | DFI-22-018 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-22-018 | 0.8 | 2022-06-10 | d7834b4e4abe0944327d139d41064db8b5752618b07f4f07dbdd9c8a18be7c12 |   |   |
| EV-01239 | DFI-22-018 | Original | Road/driver dash camera card, Unit 54902 | microSD card 256 GB | Company | D-18233 | 54902 | 2022-06 |   | Locker A-08 | 256 | 2022-06-14 |   |   |   |
| EV-01242 | DFI-22-018 | Master image | Forensic image of camera media, Unit 54902 | Disk image (E01) | Company | D-18233 | 54902 | 2022-06 | EV-01239 | NAS-EV2 /DFI-22-018 | 214 | 2022-06-14 | 87b3e864c5b2381a3e5185dd73fa8df5ed3a360d0f277b55dc2f3ec986e02c01 |   |   |
| EV-01244 | DFI-22-018 | Working copy | Working copy, camera media image, Unit 54902 | Disk image (E01) | Company | D-18233 | 54902 | 2022-06 | EV-01242 | NAS-EV2 /DFI-22-018 | 214 | 2022-06-16 | 87b3e864c5b2381a3e5185dd73fa8df5ed3a360d0f277b55dc2f3ec986e02c01 |   |   |
| EV-01245 | DFI-22-018 | Derived data | ECM download set and ELD/telematics extract, Unit 54902 | Data extract | Company | D-18233 | 54902 | 2022-06 | EV-01234 | NAS-EV2 /DFI-22-018 | 6.1 | 2022-06-17 | 6fe7d853c0338edf983244ea32ce7f7fa9d771dbe9d5a75005fd4de70c32446e |   |   |
| EV-01246 | DFI-22-021 | Original | Dell Latitude 7430 internal drive, E-31007 | NVMe SSD 512 GB | Company | E-31007 |   | 2021-06 to 2022-06 |   | Locker B-16 | 512 | 2022-06-27 |   |   |   |
| EV-01248 | DFI-22-021 | Master image | E01 image of E-31007 laptop drive | Disk image (E01) | Company | E-31007 |   | 2021-06 to 2022-06 | EV-01246 | NAS-EV2 /DFI-22-021 | 356 | 2022-06-27 | 130c466f80bb95680b1193f1084a3a620193caab08f6e8a1b4155e4534169e59 |   |   |
| EV-01249 | DFI-22-021 | Working copy | Working copy, E-31007 laptop image | Disk image (E01) | Company | E-31007 |   | 2021-06 to 2022-06 | EV-01248 | NAS-EV2 /DFI-22-021 | 356 | 2022-06-28 | 130c466f80bb95680b1193f1084a3a620193caab08f6e8a1b4155e4534169e59 |   |   |
| EV-01250 | DFI-22-021 | Original | Samsung Galaxy S21 handset, E-31007 | Smartphone | Employee (personal) | E-31007 |   | 2021-12 to 2022-06 |   | Locker A-11 | 128 | 2022-06-28 |   |   |   |
| EV-01251 | DFI-22-021 | Master image | Full file system extraction, E-31007 handset | Mobile extraction (UFDR/ZIP) | Company | E-31007 |   | 2021-12 to 2022-06 | EV-01250 | NAS-EV2 /DFI-22-021 | 131.2 | 2022-06-28 | 9b00bc856bc36a0d03d763c642ba21890483d48185a786d6f78f3c6539b23d3e |   |   |
| EV-01252 | DFI-22-021 | Derived data | Shared dispatch mailbox export, E-30118 and E-31007 | PST/EML export | Company | E-30118; E-31007 |   | 2021-06 to 2022-06 |   | NAS-EV2 /DFI-22-021 | 64.8 | 2022-06-28 | c005026c39306120e619a120b8dcb10da5a1bceadb34c73f8c2c9f50b39b8e30 |   |   |
| EV-01253 | DFI-22-021 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-22-021 | 1.5 | 2022-06-29 | b1421f7453ef80aa8d925b1f4143c16e6d001b32b5bbf5de36762a7c6945665c |   |   |
| EV-01254 | DFI-22-021 | Original | Dell Latitude 7430 internal drive, E-30118 | NVMe SSD 512 GB | Company | E-30118 |   | 2021-09 to 2022-06 |   | Locker C-15 | 512 | 2022-06-30 |   |   |   |
| EV-01255 | DFI-22-021 | Master image | E01 image of E-30118 laptop drive | Disk image (E01) | Company | E-30118 |   | 2021-09 to 2022-06 | EV-01254 | NAS-EV2 /DFI-22-021 | 288 | 2022-06-30 | 580ed9ad90692b2152e813baf0ec81fe298a089b01f83eb94fcb9e3f5c7036df |   |   |
| EV-01258 | DFI-22-021 | Working copy | Working copy, E-30118 laptop image | Disk image (E01) | Company | E-30118 |   | 2021-09 to 2022-06 | EV-01255 | NAS-EV2 /DFI-22-021 | 288 | 2022-07-01 | 580ed9ad90692b2152e813baf0ec81fe298a089b01f83eb94fcb9e3f5c7036df |   |   |
| EV-01259 | DFI-22-021 | Original | Dell Latitude 7430 internal drive, E-30442 | NVMe SSD 512 GB | Company | E-30442 |   | 2021-11 to 2022-06 |   | Locker C-22 | 512 | 2022-07-01 |   |   |   |
| EV-01262 | DFI-22-021 | Master image | E01 image of E-30442 laptop drive | Disk image (E01) | Company | E-30442 |   | 2021-11 to 2022-06 | EV-01259 | NAS-EV2 /DFI-22-021 | 241 | 2022-07-01 | 844e37120250fb4555c083c10e305ee7159cb4fc7106ff6a565a898ae9a91a7f |   |   |
| EV-01263 | DFI-22-024 | Derived data | Gate log and TMS trailer movement extract | Data extract | Company |   |   | 2022-05 to 2022-07 |   | NAS-EV2 /DFI-22-024 | 18.3 | 2022-07-21 | 4ce0098e749efb6d5477f18ebef0adb865a3e9f385c80c8f2cd6f7f89466b6fa |   |   |
| EV-01264 | DFI-22-024 | Derived data | Reefer and trailer GPS tracker data, 6 trailers | Data extract | Company |   |   | 2022-07 |   | NAS-EV2 /DFI-22-024 | 7.7 | 2022-07-21 | e357130a1812772089e8185604bef0e81c9f762544a19f01856539d2452d0986 |   |   |
| EV-01265 | DFI-22-024 | Original | Yard DVR drive, West Memphis drop yard | HDD 8 TB (DVR) | Company |   |   | 2022-07 |   | Locker C-20 | 8000 | 2022-07-22 |   |   |   |
| EV-01266 | DFI-22-024 | Master image | Forensic image of yard DVR drive, West Memphis drop yard | Disk image (E01) | Company |   |   | 2022-07 | EV-01265 | NAS-EV2 /DFI-22-024 | 3120 | 2022-07-22 | b7ab78ef54553f1479b93de59872c1a6692bf231ab56d4e6542ed96041ec4c30 |   |   |
| EV-01267 | DFI-22-024 | Working copy | Working copy, yard DVR drive, West Memphis drop yard image | Disk image (E01) | Company |   |   | 2022-07 | EV-01266 | NAS-EV2 /DFI-22-024 | 3120 | 2022-07-22 | b7ab78ef54553f1479b93de59872c1a6692bf231ab56d4e6542ed96041ec4c30 |   |   |
| EV-01270 | DFI-22-024 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-22-024 | 0.1 | 2022-07-26 | cae2cc441a41af2b2785d48e85fd5451fdb0cc0a25aea0b35b3b4b95206e7e13 |   |   |
| EV-01271 | DFI-22-029 | Original | HP EliteDesk 800 internal drive, E-29112 | HDD 1 TB | Company | E-29112 |   |   |   | Locker A-01 | 1000 | 2022-08-17 |   |   |   |
| EV-01272 | DFI-22-029 | Master image | E01 image of E-29112 desktop drive | Disk image (E01) | Company | E-29112 |   |   | EV-01271 | NAS-EV2 /DFI-22-029 | 197 | 2022-08-17 | 812e70b70eb398f630c4c281db118b1c7f0545848972687b6d45e4d310d9c5d5 |   |   |
| EV-01273 | DFI-22-029 | Original | Dell Latitude 7430 internal drive, E-26903 | NVMe SSD 512 GB | Company | E-26903 |   |   |   | Locker A-05 | 512 | 2022-08-19 |   |   |   |
| EV-01274 | DFI-22-029 | Master image | E01 image of E-26903 laptop drive | Disk image (E01) | Company | E-26903 |   |   | EV-01273 | NAS-EV2 /DFI-22-029 | 233 | 2022-08-19 | 96a44980365c30322ed492aeadd437f92884269f393c05fbaf97747ec1814bbd |   |   |
| EV-01275 | DFI-22-029 | Working copy | Working copy, E-26903 laptop image | Disk image (E01) | Company | E-26903 |   |   | EV-01274 | NAS-EV2 /DFI-22-029 | 233 | 2022-08-19 | 96a44980365c30322ed492aeadd437f92884269f393c05fbaf97747ec1814bbd |   |   |
| EV-01276 | DFI-22-029 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-22-029 | 2.1 | 2022-08-19 | c0671a39420acc886a3ef3c8e14cc8968c49462320e0504e1f73c030a0c97db5 |   |   |
| EV-01277 | DFI-22-033 | Derived data | ECM download set and ELD/telematics extract, Unit 57118 | Data extract | Company | D-19027 | 57118 | 2022-09 to 2022-10 | EV-01281 | NAS-EV2 /DFI-22-033 | 4 | 2022-10-05 | 6b9914a5cb83bb3355e02a3ec03a7ea8ab666a6bada03c1ace0921e47fb47d04 |   |   |
| EV-01279 | DFI-22-033 | Master image | Image of safety file share, Units 57000-57999 | Logical image (L01) | Company |   |   | 2020-01 to 2022-10 |   | NAS-EV2 /DFI-22-033 | 1460 | 2022-10-05 | 90a180318bdd5a445a870cf03d02f166b6680db17065a5d5f2e7441d5b1855a0 |   |   |
| EV-01281 | DFI-22-033 | Original | Engine control module pulled from Unit 57118 | ECM module | Company | D-19027 | 57118 | 2022-09 to 2022-10 |   | Locker C-18 | 0.1 | 2022-10-06 |   |   |   |
| EV-01283 | DFI-22-033 | Case file | Case file: exam notes, reports, chain of custody | Documents (PDF/DOCX) | Company |   |   |   |   | NAS-EV2 /DFI-22-033 | 0.4 | 2022-10-06 | 60a9612d2b4c0f09e756c114373f84bde05f546c711dc671c064fc5b41f7644d |   |   |
| EV-01284 | DFI-22-033 | Original | Samsung Galaxy A53 handset, D-19027 | Smartphone | Company | D-19027 |   | 2022-08 to 2022-10 |   | Locker A-21 | 64 | 2022-10-07 |   |   |   |
| EV-01285 | DFI-22-033 | Master image | Full file system extraction, D-19027 handset | Mobile extraction (UFDR/ZIP) | Company | D-19027 |   | 2022-08 to 2022-10 | EV-01284 | NAS-EV2 /DFI-22-033 | 148.6 | 2022-10-07 | 7e6d4fff6e7f394526ea34bfbc7db6d4fc75c789965901bd546162b2b875a300 |   |   |
| EV-01286 | DFI-22-033 | Working copy | Working copy, D-19027 handset extraction | Mobile extraction (UFDR/ZIP) | Company | D-19027 |   | 2022-08 to 2022-10 | EV-01285 | NAS-EV2 /DFI-22-033 | 148.6 | 2022-10-07 | 7e6d4fff6e7f394526ea34bfbc7db6d4fc75c789965901bd546162b2b875a300 |   |   |
| EV-01287 | DFI-22-033 | Working copy | Working copy, safety file share image | Logical image (L01) | Company |   |   | 2020-01 to 2022-10 | EV-01279 | NAS-EV2 /DFI-22-033 | 1460 | 2022-10-07 | 90a180318bdd5a445a870cf03d02f166b6680db17065a5d5f2e7441d5b1855a0 |   |   |
| EV-01289 | DFI-22-033 | Original | Road/driver dash camera card, Unit 57118 | microSD card 256 GB | Company | D-19027 | 57118 | 2022-10 |   | Locker B-02 | 256 | 2022-10-10 |   |   |   |
| EV-01290 | DFI-22-033 | Master image | Forensic image of camera media, Unit 57118 | Disk image (E01) | Company | D-19027 | 57118 | 2022-10 | EV-01289 | NAS-EV2 /DFI-22-033 | 228 | 2022-10-10 | eb17d5b31ae7de43b51527c11a51eec6f79729c081ee8305e50141cae76e1677 |   |   |

… (248 more rows in the original file)

**Sheet: Matters**

| Matter | Title | RS-14 series | Opened | Lab work closed | Accident date | State | Unit | Risk file | Closing note |
|---|---|---|---|---|---|---|---|---|---|
| DFI-19-003 | Fuel card misuse, West Memphis terminal | DF-210 | 2019-02-11 | 2019-10-18 |   |   |   |   | Two separations. Recovery by payroll deduction completed 2019. |
| DFI-21-052 | Accounts payable fraud, duplicate carrier settlements | DF-210 | 2021-11-29 | 2022-06-17 |   |   |   |   | One separation. Loss recovered in full by repayment agreement, paid off December 2022. No referral, no claim. |
| DFI-22-007 | Suspected ELD tampering, Unit 61177 | DF-200 | 2022-02-28 | 2022-05-13 |   |   | 61177 |   | Not substantiated. Sensor fault repaired. |
| DFI-22-018 | Collision, I-40 MP 161 near Galloway | DF-100 | 2022-06-10 | 2022-07-29 | 2022-06-09 | AR | 54902 | RF-22-0417 | Adult driver claim settled. |
| DFI-22-021 | Solicitation of dispatchers by former manager | DF-210 | 2022-06-27 | 2022-08-30 |   |   |   |   | Three custodians. Civil action followed. |
| DFI-22-024 | Trailer thefts, West Memphis drop yard | DF-300 | 2022-07-18 | 2022-12-05 |   |   |   |   | Incident report CR-22-1187. Loads stolen by outside crew. Copies of footage given to federal agents 2022. |
| DFI-22-029 | Pay detention falsification, Memphis dispatch | DF-210 | 2022-08-15 | 2022-12-16 |   |   |   |   | Two written warnings, one separation. |
| DFI-22-033 | Collision, I-30 at Geyer Springs Rd | DF-100 | 2022-10-04 | 2023-01-20 | 2022-10-04 | AR | 57118 | RF-22-0688 | In suit, federal court. |
| DFI-22-039 | Payroll vendor mailbox compromise | DF-400 | 2022-10-31 | 2022-12-02 |   |   |   |   | Company concluded no reasonable likelihood of harm, determination signed 2022-11-30. 2,318 Arkansas residents in the mailbox. No notices sent. |
| DFI-22-040 | Electronics load theft, Laredo interchange | DF-300 | 2022-11-07 | 2023-03-10 |   |   |   |   | No arrests. Local agency closed its file 2023. |
| DFI-22-045 | Collision, US-67 at Jacksonville | DF-100 | 2022-12-01 | 2023-02-10 | 2022-12-01 | AR | 55340 | RF-22-0811 | Claims handled by Risk. |
| DFI-23-005 | Unauthorized remote access tool, Fort Smith shop | DF-210 | 2023-02-01 | 2023-05-26 |   |   |   |   | One separation. |
| DFI-23-009 | Collision, I-10 near Marianna | DF-100 | 2023-02-13 | 2023-04-07 | 2023-02-11 | FL | 58466 | RF-23-0093 | No claim presented. |
| DFI-23-013 | Pharmaceutical load diversion, Texarkana | DF-300 | 2023-03-27 | 2023-10-20 |   |   |   |   | Broker impersonation. Customer claim paid by insurer 2023. |
| DFI-23-018 | Misdirected benefit plan enrollment file | DF-200 | 2023-05-02 | 2023-06-23 |   |   |   |   | Self-funded health plan data sent to wrong vendor contact, file recalled and deletion attested. Plan privacy office decided low probability of compromise. No discipline. |
| DFI-23-021 | Pilferage ring, North Little Rock dock | DF-300 | 2023-05-15 | 2023-07-28 |   |   |   |   | Two employees charged. State case. |
| DFI-23-026 | Collision, I-35 at Norman | DF-100 | 2023-06-01 | 2023-08-18 | 2023-05-30 | OK | 60011 | RF-23-0302 | Claims handled by Risk. |
| DFI-23-031 | Cargo shortage inquiry, Conway cross-dock | DF-200 | 2023-08-28 | 2023-11-17 |   |   |   |   | Not substantiated. Count error at shipper. |
| DFI-23-036 | Driver fatigue camera pilot, accuracy review | DF-500 | 2023-09-05 | 2024-05-10 |   |   |   |   | Pilot ended, vendor dropped, findings reported May 2024. All 31 pilot drivers live in Illinois and ran out of the Joliet terminal. No claims or complaints received. |
| DFI-23-044 | Collision, I-55 near Blytheville | DF-100 | 2023-09-13 | 2023-11-09 | 2023-09-12 | AR | 59208 | RF-23-0519 | No claim presented. |
| DFI-23-047 | Collision, I-430 at Cantrell Rd | DF-100 | 2023-09-28 | 2023-12-01 | 2023-09-27 | AR | 60377 | RF-23-0547 | No claim presented. |
| DFI-23-052 | Altered dispatch notes, Fort Smith | DF-200 | 2023-10-23 | 2024-02-16 |   |   |   |   | Not substantiated. |
| DFI-24-005 | Collision, I-20 at Tyler | DF-100 | 2024-01-17 | 2024-03-22 | 2024-01-16 | TX | 61840 | RF-24-0031 | Claims handled by Risk. |
| DFI-24-006 | Policy violation, data copied to personal cloud | DF-210 | 2024-01-29 | 2024-03-29 |   |   |   |   | One separation. EEOC charge 493-2024-01886 followed. |
| DFI-24-011 | Harassing messages between drivers | DF-210 | 2024-03-04 | 2024-06-21 |   |   |   |   | One separation. No charge filed. |
| DFI-24-014 | Collision, I-12 near Hammond | DF-100 | 2024-05-08 | 2024-06-28 | 2024-05-07 | LA | 62233 | RF-24-0240 | No claim presented. |
| DFI-24-017 | Customer rate sheet leak | DF-200 | 2024-05-13 | 2025-02-07 |   |   |   |   | Source not identified. |
| DFI-24-019 | Fictitious pickup, Dallas | DF-300 | 2024-05-28 | 2024-10-11 |   |   |   |   | Insurer paid. Local agency file inactive. |
| DFI-24-022 | Collision, I-95 at St. Augustine | DF-100 | 2024-06-19 | 2024-08-16 | 2024-06-18 | FL | 62518 | RF-24-0322 | No claim presented. |
| DFI-24-026 | Time clock manipulation, Little Rock shop | DF-210 | 2024-07-08 | 2025-01-17 |   |   |   |   | Three written warnings. |
| DFI-24-029 | Collision, I-30 at Royse City | DF-100 | 2024-07-22 | 2024-09-20 | 2024-07-22 | TX | 63071 | RF-24-0389 | Claims handled by Risk. |
| DFI-24-033 | Missing tablets, Springdale terminal | DF-200 | 2024-08-12 | 2024-12-13 |   |   |   |   | Located. Inventory error. |
| DFI-24-037 | Collision, I-40 near Sallisaw | DF-100 | 2024-09-11 | 2024-11-08 | 2024-09-10 | OK | 60243 | RF-24-0476 | No claim presented. |
| DFI-24-038 | Load board credentials shared outside company | DF-200 | 2024-09-16 | 2025-08-22 |   |   |   |   | Password reuse. Retrained, no discipline. |
| DFI-24-041 | Collision, I-20 at Monroe | DF-100 | 2024-09-30 | 2024-11-22 | 2024-09-30 | LA | 63318 | RF-24-0502 | No claim presented. |
| DFI-24-050 | Collision, US-49 near Hattiesburg | DF-100 | 2024-11-20 | 2025-01-31 | 2024-11-19 | MS | 61702 | RF-24-0590 | No claim presented. |
| DFI-25-003 | Collision, I-40 at Jackson | DF-100 | 2025-01-22 | 2025-03-14 | 2025-01-21 | TN | 63544 | RF-25-0038 | No claim presented. No citations to any driver. |
| DFI-25-008 | Anonymous hotline report, fuel kickbacks | DF-200 | 2025-02-18 | 2025-06-30 |   |   |   |   | Not substantiated. |
| DFI-25-011 | Collision, I-40 at Forrest City | DF-100 | 2025-03-12 | 2025-06-20 | 2025-03-11 | AR | 61177 | RF-25-0129 | In suit, St. Francis County. |
| DFI-25-016 | Expense report fraud, sales | DF-210 | 2025-04-21 | 2025-09-12 |   |   |   |   | One separation. |
| DFI-25-022 | Collision, I-24 at Murfreesboro | DF-100 | 2025-06-04 | 2025-08-01 | 2025-06-03 | TN | 64120 | RF-25-0287 | No claim presented. No citations to any driver. |
| DFI-25-027 | Collision, I-44 at Tulsa | DF-100 | 2025-07-15 | 2025-09-26 | 2025-07-15 | OK | 64385 | RF-25-0351 | No claim presented. |
| DFI-25-031 | Deleted safety training records | DF-200 | 2025-08-18 | 2025-12-19 |   |   |   |   | Records restored from backup. No discipline. |
| DFI-25-036 | Credential phishing, customer portal team | DF-400 | 2025-09-15 | 2025-11-21 |   |   |   |   | No personal information exposed. |
| DFI-25-040 | Collision, I-65 near Franklin | DF-100 | 2025-10-07 | 2025-12-05 | 2025-10-06 | TN | 64701 | RF-25-0498 | No claim presented. No citations to any driver. |
| DFI-26-005 | Driver recruiting kickbacks | DF-210 | 2026-02-02 |   |   |   |   |   | Open. |
| DFI-26-009 | Collision, I-530 at Pine Bluff | DF-100 | 2026-02-25 | 2026-04-30 | 2026-02-24 | AR | 64913 | RF-26-0088 | Claims handled by Risk. |
| DFI-26-012 | Attempted ransomware, terminal services hosts | DF-400 | 2026-03-16 | 2026-06-12 |   |   |   |   | Contained before encryption. No data left the network. |
| DFI-26-019 | Deleted customer emails, Memphis sales | DF-200 | 2026-05-11 | 2026-08-14 |   |   |   |   | Retention setting error. |
| DFI-26-024 | Collision, I-45 at Huntsville | DF-100 | 2026-06-17 |   | 2026-06-16 | TX | 65218 | RF-26-0301 | Open. Claims handled by Risk. |
| DFI-26-027 | Copper load theft, Shreveport | DF-300 | 2026-07-27 |   |   |   |   |   | Open. |
| DFI-26-031 | Intrusion, military freight servers | DF-400 | 2026-09-17 | 2026-10-09 |   |   |   |   | Discovered 2026-09-17. DFARS cyber incident report filed. Rebuilt from clean media. |
| DFI-26-036 | Web shell on customer quote site | DF-400 | 2026-10-12 | 2026-10-30 |   |   |   |   | No personal information on host. |
| DFI-26-038 | Compromised VPN account, owner-operator | DF-400 | 2026-10-19 | 2026-11-06 |   |   |   |   | Single host. |
| DFI-26-041 | Employee tip, inflated lumper receipts | DF-210 | 2026-11-16 |   |   |   |   |   | Open. |

## Image\_Verification\_Log.csv

[Open the file](inputs/Image_Verification_Log.csv) · CSV table, 28 KB

| row | run\_date | item\_id | sha256\_computed | compared\_to | result | operator |
|---|---|---|---|---|---|---|
| 1 | 2024-11-18 | EV-01213 | 6a6e0d6a78ba28e9be6cffe6ea9166b6b17808f5c18c45ac1df0e8b60c23b57a | acquisition | PASS | RB |
| 2 | 2024-11-18 | EV-01220 | 4e5cd9cedd0865288d00868f7f7c89f7a03dc7990a2922831b8615b3537bff64 | acquisition | PASS | RB |
| 3 | 2024-11-18 | EV-01221 | 4e5cd9cedd0865288d00868f7f7c89f7a03dc7990a2922831b8615b3537bff64 | acquisition | PASS | RB |
| 4 | 2024-11-18 | EV-01222 | 48ce210e1a73b7b3145a1e56b9b720516c42ca277e92e652d048b91c53def372 | acquisition | PASS | RB |
| 5 | 2024-11-18 | EV-01229 | c2a3d59483fbb435cab8d956df79e4d52607fa65449da9c8c7ec35c1fe1c862b | acquisition | PASS | RB |
| 6 | 2024-11-18 | EV-01236 | d6d40640818c6a44a220bb9517e1cdb83a77f19a56d4f88708174eea182c9ec3 | acquisition | PASS | RB |
| 7 | 2024-11-18 | EV-01237 | d6d40640818c6a44a220bb9517e1cdb83a77f19a56d4f88708174eea182c9ec3 | acquisition | PASS | RB |
| 8 | 2024-11-18 | EV-01242 | 87b3e864c5b2381a3e5185dd73fa8df5ed3a360d0f277b55dc2f3ec986e02c01 | acquisition | PASS | RB |
| 9 | 2024-11-18 | EV-01244 | 87b3e864c5b2381a3e5185dd73fa8df5ed3a360d0f277b55dc2f3ec986e02c01 | acquisition | PASS | RB |
| 10 | 2024-11-18 | EV-01248 | 130c466f80bb95680b1193f1084a3a620193caab08f6e8a1b4155e4534169e59 | acquisition | PASS | RB |
| 11 | 2024-11-18 | EV-01249 | 130c466f80bb95680b1193f1084a3a620193caab08f6e8a1b4155e4534169e59 | acquisition | PASS | RB |
| 12 | 2024-11-18 | EV-01251 | 9b00bc856bc36a0d03d763c642ba21890483d48185a786d6f78f3c6539b23d3e | acquisition | PASS | RB |
| 13 | 2024-11-18 | EV-01255 | 580ed9ad90692b2152e813baf0ec81fe298a089b01f83eb94fcb9e3f5c7036df | acquisition | PASS | RB |
| 14 | 2024-11-18 | EV-01258 | 580ed9ad90692b2152e813baf0ec81fe298a089b01f83eb94fcb9e3f5c7036df | acquisition | PASS | RB |
| 15 | 2024-11-18 | EV-01262 | 844e37120250fb4555c083c10e305ee7159cb4fc7106ff6a565a898ae9a91a7f | acquisition | PASS | RB |
| 16 | 2024-11-18 | EV-01266 | b7ab78ef54553f1479b93de59872c1a6692bf231ab56d4e6542ed96041ec4c30 | acquisition | PASS | RB |
| 17 | 2024-11-18 | EV-01267 | b7ab78ef54553f1479b93de59872c1a6692bf231ab56d4e6542ed96041ec4c30 | acquisition | PASS | RB |
| 18 | 2024-11-18 | EV-01272 | 812e70b70eb398f630c4c281db118b1c7f0545848972687b6d45e4d310d9c5d5 | acquisition | PASS | RB |
| 19 | 2024-11-18 | EV-01274 | 96a44980365c30322ed492aeadd437f92884269f393c05fbaf97747ec1814bbd | acquisition | PASS | RB |
| 20 | 2024-11-18 | EV-01275 | 96a44980365c30322ed492aeadd437f92884269f393c05fbaf97747ec1814bbd | acquisition | PASS | RB |
| 21 | 2024-11-18 | EV-01279 | 90a180318bdd5a445a870cf03d02f166b6680db17065a5d5f2e7441d5b1855a0 | acquisition | PASS | RB |
| 22 | 2024-11-18 | EV-01285 | 7e6d4fff6e7f394526ea34bfbc7db6d4fc75c789965901bd546162b2b875a300 | acquisition | PASS | RB |
| 23 | 2024-11-18 | EV-01286 | 7e6d4fff6e7f394526ea34bfbc7db6d4fc75c789965901bd546162b2b875a300 | acquisition | PASS | RB |
| 24 | 2024-11-18 | EV-01287 | 90a180318bdd5a445a870cf03d02f166b6680db17065a5d5f2e7441d5b1855a0 | acquisition | PASS | RB |
| 25 | 2024-11-18 | EV-01290 | eb17d5b31ae7de43b51527c11a51eec6f79729c081ee8305e50141cae76e1677 | acquisition | PASS | RB |
| 26 | 2024-11-18 | EV-01291 | eb17d5b31ae7de43b51527c11a51eec6f79729c081ee8305e50141cae76e1677 | acquisition | PASS | RB |
| 27 | 2024-11-18 | EV-01292 | 265cf8ae877b97067a4dc82cc8a73370b4109c7d7a969904d347387bedfd72f1 | acquisition | PASS | RB |
| 28 | 2024-11-18 | EV-01297 | aa3ff6b1a3a45eeeacc9912280422de3e493965d72b41afc8aef35ba8b31a39d | acquisition | PASS | RB |
| 29 | 2024-11-18 | EV-01300 | 4dedcda89a49f098226648a8c09f83d92a16a784574a811a26aeec14953c739c | acquisition | PASS | RB |
| 30 | 2024-11-18 | EV-01309 | 8bfc8a4554601df498038d53ab85c0a1709df3383ebfb2a8d3e0f9d1c2c68348 | acquisition | PASS | RB |
| 31 | 2024-11-18 | EV-01311 | 8bfc8a4554601df498038d53ab85c0a1709df3383ebfb2a8d3e0f9d1c2c68348 | acquisition | PASS | RB |
| 32 | 2024-11-18 | EV-01315 | 7a8ede8c4499fa49fda352d4d3ca9124a906527a54a44e3805b6c30d96236242 | acquisition | PASS | RB |
| 33 | 2024-11-18 | EV-01318 | 7a8ede8c4499fa49fda352d4d3ca9124a906527a54a44e3805b6c30d96236242 | acquisition | PASS | RB |
| 34 | 2024-11-18 | EV-01321 | f92c5afb726f5b3d886b1c102f8f43ae14cf79c2c18020ab76ee29d3ac8ff0e8 | acquisition | PASS | RB |
| 35 | 2024-11-18 | EV-01327 | 738dd70220cecda71a653483a3d8eb80c077f3de2f85a600ad112128c87ee47e | acquisition | PASS | RB |
| 36 | 2024-11-18 | EV-01328 | 738dd70220cecda71a653483a3d8eb80c077f3de2f85a600ad112128c87ee47e | acquisition | PASS | RB |
| 37 | 2024-11-18 | EV-01334 | 3f3b5f2541d580952b0c4ce70764656c816562da52168a5d50710b9134990a1a | acquisition | PASS | RB |
| 38 | 2024-11-18 | EV-01336 | de907ca785e3a7ade826429d6287bb0ea14df7a5b47a70c6d40c1c2491ffff13 | acquisition | PASS | RB |
| 39 | 2024-11-18 | EV-01338 | de907ca785e3a7ade826429d6287bb0ea14df7a5b47a70c6d40c1c2491ffff13 | acquisition | PASS | RB |
| 40 | 2024-11-18 | EV-01340 | b528aa811c56a0bbc6372696d615a2bd67a8601906308543afb095563da6a668 | acquisition | PASS | RB |
| 41 | 2024-11-18 | EV-01343 | b528aa811c56a0bbc6372696d615a2bd67a8601906308543afb095563da6a668 | acquisition | PASS | RB |
| 42 | 2024-11-18 | EV-01350 | 886a8d29c3b5ee14aae4d9762c8347b4856c9d2d6f0b457b5809078f5070e837 | acquisition | PASS | RB |
| 43 | 2024-11-18 | EV-01353 | 34a0b7236b6ac2b47529dda2ec227e6dea0f02ce6f12d89681e1baa11f93b087 | acquisition | PASS | RB |
| 44 | 2024-11-18 | EV-01355 | ffd389db04508d435755907cf13a25bed1eb4104c9943afe386499834844d47d | acquisition | PASS | RB |
| 45 | 2024-11-18 | EV-01356 | ffd389db04508d435755907cf13a25bed1eb4104c9943afe386499834844d47d | acquisition | PASS | RB |
| 46 | 2024-11-18 | EV-01360 | e01dc9c6e2a30f1c143d93551c866353b94a7d777d546b25f9e6a69ceabee8e5 | acquisition | PASS | RB |
| 47 | 2024-11-18 | EV-01363 | f3effa9e00a45a0ccb4576331c44eaa4cf30936bfd025875404876dbd6799733 | acquisition | PASS | RB |
| 48 | 2024-11-18 | EV-01367 | f3effa9e00a45a0ccb4576331c44eaa4cf30936bfd025875404876dbd6799733 | acquisition | PASS | RB |
| 49 | 2024-11-18 | EV-01368 | 6c771d96a8d7fd337d7e2cc5784504ca15c170b0956513fc5ed3ee5966123a0b | acquisition | PASS | RB |
| 50 | 2024-11-18 | EV-01373 | c74602395b4df6075e5086be1a941a873447a24c5c9f65cb670fc41a81fa3e42 | acquisition | PASS | RB |
| 51 | 2024-11-18 | EV-01376 | c74602395b4df6075e5086be1a941a873447a24c5c9f65cb670fc41a81fa3e42 | acquisition | PASS | RB |
| 52 | 2024-11-18 | EV-01386 | 0c1e046b1837ad2a1bf0c91745f044e52d9435dfd75c4cf589f6c0131ad1fa5e | acquisition | PASS | RB |
| 53 | 2024-11-18 | EV-01387 | 0c1e046b1837ad2a1bf0c91745f044e52d9435dfd75c4cf589f6c0131ad1fa5e | acquisition | PASS | RB |
| 54 | 2024-11-18 | EV-01392 | f03ec18986bd1a783b45a2210f2105d23b1d8fddc652e6fc0c4857ccc78e9e59 | acquisition | PASS | RB |
| 55 | 2024-11-18 | EV-01398 | 34ddf728e7ccca46a2d18865d1c7a579b1015bf65a6698b050bafb419a7fdbdb | acquisition | PASS | RB |
| 56 | 2024-11-18 | EV-01400 | 34ddf728e7ccca46a2d18865d1c7a579b1015bf65a6698b050bafb419a7fdbdb | acquisition | PASS | RB |
| 57 | 2024-11-18 | EV-01402 | 3259010350ac87d34cdbe9b0cf67880475a9fc4f2c5716bf814b743de1691883 | acquisition | PASS | RB |
| 58 | 2024-11-18 | EV-01406 | 2907bc79f5479afddbe8dbc5a4670a9d04afa43fa0581a4f4e30e260b2950191 | acquisition | PASS | RB |
| 59 | 2024-11-18 | EV-01407 | 2907bc79f5479afddbe8dbc5a4670a9d04afa43fa0581a4f4e30e260b2950191 | acquisition | PASS | RB |

… (208 more rows in the original file)

## Lab\_Correspondence\_2026.pdf

[Open the file](inputs/Lab_Correspondence_2026.pdf) · PDF, 10 KB

```
--- page 1 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 1
RECEIVED DIGITAL FORENSICS LAB MAR 18 2026
U.S. Department of Justice
Federal Bureau of Investigation
Little Rock Field Office
March 16, 2026
Caddo Ridge Transportation, Inc.
Attn: Records Custodian, Digital Forensics Lab
Little Rock, Arkansas
Re: Request to preserve records, interstate shipment theft. Your incident report CR-22-1187
This letter requests under 18 U.S.C. 2703(f) that you preserve, pending the issuance of legal process, all
records in your possession relating to the theft of loaded trailers from your West Memphis drop yard in
July 2022. This includes yard video in any form, gate records, tracking data for the trailers, and any
forensic images or extractions made from them.
Please preserve these records for 90 days from the date of this letter. You are asked not to disclose this
request.
Special Agent, Squad C-4 (name withheld on lab copy)

--- page 2 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 2
RECEIVED DIGITAL FORENSICS LAB JUN 12 2026
U.S. Department of Justice
Federal Bureau of Investigation
Little Rock Field Office
June 12, 2026
Re: Renewal of request to preserve records. Incident report CR-22-1187
On March 16, 2026 we asked you to preserve records of the July 2022 trailer thefts at West Memphis.
We renew that request for an additional 90 days from June 14, 2026. The matter has been presented to
the United States Attorney's Office for the Eastern District of Arkansas, and process for the original
video recorder and the forensic images is in preparation.
Thank you for your continued cooperation.
Special Agent, Squad C-4 (name withheld on lab copy)
Lab note, M. Ward, 2026-09-14: renewal ran out September 12. Nothing further received. Diary item closed.

--- page 3 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 3
RECEIVED DIGITAL FORENSICS LAB SEP 21 2026
From: DIBNet notifications
To: Incident Response, Caddo Ridge Transportation
Sent: Sunday, September 20, 2026 4:52 PM
Subject: Cyber incident report received
Your Incident Collection Format was received on September 20, 2026 at 4:47 PM Central. An incident
report number has been assigned and is shown in your portal account.
Date of discovery entered: September 17, 2026. Systems entered as affected: TMS-MIL-01,
TMS-MIL-02, EDI-MIL-01, SQL-MIL-01.
The Department has not requested media or access at this time. You will be told if it does.
This is an automated message. Do not reply.

--- page 4 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 4
RECEIVED DIGITAL FORENSICS LAB OCT 20 2026
OFFICE OF THE PROSECUTING ATTORNEY
Sixth Judicial District of Arkansas
Pulaski and Perry Counties
October 19, 2026
Caddo Ridge Transportation, Inc.
Attn: Digital Forensics Lab
Re: State v. (two defendants), North Little Rock dock thefts. Exhibits held at your facility
One defendant has entered a plea and been sentenced, and the time for appeal has passed. This office
has no further need of the following Sheriff's exhibits held by you, and you may dispose of them as you
see fit: S-1, S-3 and S-4. Exhibit S-6 is the property of the Pulaski County Sheriff's Office and should
go back to its evidence section.
The case against the second defendant is set for jury trial in February 2027. Please continue to hold S-2
and S-5 until you hear from us in writing.
Deputy Prosecuting Attorney (signature on file)

--- page 5 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 5
RECEIVED DIGITAL FORENSICS LAB OCT 29 2026
From: Cheyenne Wagner, Employee Relations
To: Pamela Chavez; Digital Forensics Lab
Sent: Wednesday, October 28, 2026 3:26 PM
Subject: FW: EEOC 493-2024-01886 dismissal
Closed out, finally. The notice came through the EEOC portal about an hour ago, and her attorney
shows as having opened it today as well. No cause finding. Pasting the part that matters.
The EEOC is closing this charge because it is unable to conclude that the information obtained
establishes a violation of the statutes. This is your Notice of Right to Sue. Your lawsuit must be filed
within 90 days of your receipt of this notice.
I am marking our file closed. Lab, you had her laptop.
Cheyenne

--- page 6 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 6
RECEIVED DIGITAL FORENSICS LAB NOV 24 2026
RED FORK INJURY LAW, PLLC
Tulsa, Oklahoma
November 19, 2026
Caddo Ridge Transportation, Inc.
Attn: Video and Electronic Data
Little Rock, Arkansas
Re: Our client v. Caddo Ridge Transportation, Inc. Sequoyah County District Court, CJ-2026-214.
Crash of September 10, 2024, Interstate 40, Unit 60243
This firm represents the driver of the other vehicle. Suit was filed on September 4, 2026. Your
registered agent will be served shortly.
Please confirm that you have kept the truck's engine data, the driver's electronic logs, all camera
footage, and the contents of the driver's cell phone for the thirty days before the crash. We will ask for
each of these in our first requests.
Attorney for Plaintiff
Mailroom note: no department on envelope beyond the attention line, sent to the lab. Not copied to anyone else.

--- page 7 of 7 ---
Digital Forensics Lab correspondence file, March to December 2026
Page 7
RECEIVED DIGITAL FORENSICS LAB DEC 2 2026
From: Kimberly Gardner, Risk Management
To: Digital Forensics Lab
Sent: Wednesday, December 2, 2026 9:10 AM
Subject: claims extract for your vault review
The extract you have is from November 2 and covers third parties only. Our own drivers go through
workers' compensation and are not in it. Nothing has closed or reopened since then on the files you
listed. We only know about a claim once someone sends it to us.
Kimberly
```

## Legal\_Authorities\_Register\_v3.1.xlsx

[Open the file](inputs/Legal_Authorities_Register_v3.1.xlsx) · Excel workbook, 11 KB

**Sheet: Register**

| Legal Authorities Register, Digital Forensics Lab |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Version 3.1. Supports RS-14 Digital Evidence Retention Schedule. |   |   |   |   |   |   |   |
| No. | Area | Authority | What it requires | What it means for the lab | RS-14 series | Last checked | By |
| LA-01 | Evidence | Fed. R. Civ. P. 37(e) | Electronically stored information that should have been preserved in anticipation or conduct of litigation must be kept by reasonable steps. If it is lost and cannot be restored or replaced, the court may cure prejudice. Adverse inference, dismissal or default require intent to deprive. | Duty starts when litigation is reasonably anticipated. Document what was kept and why. | All | 2019-02-20 | R. Bishop |
| LA-02 | Evidence | Fed. R. Evid. 702 | A qualified expert may testify if (a) specialized knowledge will help the trier of fact, (b) testimony is based on sufficient facts or data, (c) it is the product of reliable principles and methods, and (d) the expert has reliably applied the principles and methods to the facts. | Examiner declarations track (a) to (d). Challenges to how a method was applied go to weight, for the jury. | DF-900 | 2019-02-21 | R. Bishop |
| LA-03 | Evidence | Fed. R. Evid. 901(a), 901(b)(9) | Proponent must produce evidence sufficient to support a finding that the item is what it is claimed to be. May be met by evidence describing a process or system and showing it gives an accurate result. | Chain of custody and tool validation records support this. | DF-900 | 2019-02-22 | R. Bishop |
| LA-04 | Evidence | Fed. R. Evid. 902(13), 902(14) | Records generated by an electronic process, and data copied from a device and identified by hash value, are self-authenticating on written certification of a qualified person, with notice to the other side. In force since December 1, 2017. | Acquisition hash and certification avoid a live foundation witness. | DF-900 | 2019-02-19 | R. Bishop |
| LA-05 | Evidence | Fed. R. Evid. 1001(e), 1003 | A duplicate is admissible to the same extent as the original unless a genuine question is raised about the original's authenticity or it would be unfair to admit the duplicate. | Verified master images may stand in for originals. | All | 2019-02-20 | R. Bishop |
| LA-06 | Preservation | 18 U.S.C. 1519 | Crime to destroy, alter or falsify a record or tangible object with intent to impede a federal investigation. Applies once a subpoena has been served or a proceeding has been opened. | Before service of process the normal schedule applies. | DF-300 | 2019-02-21 | R. Bishop |
| LA-07 | Preservation | 18 U.S.C. 2703(f) | Provider of electronic communication service must preserve records in its possession on government request, pending process, for 90 days, extended a further 90 days on renewed request. | Diary the expiry. If it lapses with no process served, items go back to the schedule. | DF-300 | 2019-02-22 | R. Bishop |
| LA-08 | Access | Stored Communications Act, 18 U.S.C. 2701, 2702 | Unauthorized access to communications in electronic storage is a crime. The entity providing the service is excepted for its own systems (2701(c)(1)). | Company mailboxes may be searched. Do not open personal webmail or cloud accounts with credentials found on a device. | All | 2019-02-19 | R. Bishop |
| LA-09 | Access | Wiretap Act, 18 U.S.C. 2511(2)(d); Ark. Code 5-60-120 | Interception of a live communication is lawful with consent of one party, unless for a criminal or tortious purpose. Arkansas is also a one-party state. | In-cab audio from other states needs a check. Florida, California, Pennsylvania and Washington require all-party consent. | DF-100 | 2019-02-20 | R. Bishop |
| LA-10 | Access | Computer Fraud and Abuse Act, 18 U.S.C. 1030(a)(2) | Access without authorization, or exceeding authorized access. An employee exceeds authorized access by using a system he may enter for a purpose the employer forbids. | Policy misuse of valid credentials may be written up as a potential CFAA violation. | DF-210 | 2019-02-21 | R. Bishop |
| LA-11 | Access | Riley v. California, 573 U.S. 373 (2014); Carpenter v. United States, 585 U.S. 296 (2018) | Police generally need a warrant to search a cell phone incident to arrest, and to obtain historical cell-site location records. | Binds government. Reaches the company if it searches at government request, as its agent. | DF-300 | 2019-02-22 | R. Bishop |
| LA-12 | Employment | 29 CFR 1602.14 | Personnel records kept one year from making or from the personnel action. When a charge is filed, all relevant records kept until final disposition. Final disposition is the date EEOC closes its file. | Release on EEOC closure notice. | DF-210 | 2019-02-19 | R. Bishop |
| LA-13 | Employment | Ark. Code 11-2-124 | Employer may not require or request an employee's social media username or password. Exception where account activity is reasonably believed relevant to a formal investigation of a violation of law or written policy. | Route any credential request through counsel. | DF-200 | 2019-02-20 | R. Bishop |
| LA-14 | Health plan | HIPAA, 45 CFR 164.316(b)(2)(i), 164.530(j) | Six-year retention of protected health information. | Any image or extract containing plan PHI is kept six years from closure. | DF-200, DF-410 | 2019-02-21 | R. Bishop |
| LA-15 | Health plan | HIPAA Breach Notification Rule, 45 CFR 164.404 to 164.408 | Individuals notified without unreasonable delay and within 60 days of discovery. HHS at the same time for 500 or more, otherwise within 60 days after year end. Media notice for more than 500 residents of a state. | Applies to the self-funded employee health plan. | DF-410 | 2019-02-22 | R. Bishop |
| LA-16 | Financial | Sarbanes-Oxley 802, 18 U.S.C. 1520; 17 CFR 210.2-06 | Seven-year retention of records relating to accounting matters of an issuer. | Keep all accounting and payment fraud media seven years from closure. | DF-210 | 2019-02-19 | R. Bishop |
| LA-17 | Government | DFARS 252.204-7012(c) to (e) | Report a cyber incident affecting covered defense information within 72 hours of discovery. Preserve images of affected systems and relevant capture data for 90 days from discovery. | Release images 90 days after discovery date if DoD has not asked for them. | DF-400 | 2019-02-20 | R. Bishop |
| LA-18 | Biometric | Illinois BIPA, 740 ILCS 14/15, 14/20 | Written policy and release before collection. Templates kept until the purpose is satisfied or three years after last interaction, whichever is later. \$1,000 or \$5,000 for each violation. | DF-500 period satisfies the Act. | DF-500 | 2019-02-21 | R. Bishop |
| LA-19 | Breach | Arkansas Personal Information Protection Act, Ark. Code 4-110-103, -105 | Notice to affected residents in the most expedient time possible. No notice if no reasonable likelihood of harm. Personal information is name plus SSN, driver license, account number with access code, or medical information. No notice to the Attorney General. | No separate record requirement for a no-harm decision. | DF-410 | 2019-02-22 | R. Bishop |
| LA-20 | Disposal | Ark. Code 4-110-104 | Reasonable steps to destroy customer records containing personal information when no longer retained, by shredding, erasing or making unreadable. | Applies to media leaving the vault. | All | 2019-02-19 | R. Bishop |
| LA-21 | Breach | Texas, Bus. &amp; Com. Code 521.053 | Notice to affected individuals as quickly as possible. No notice to the Attorney General. | Counsel handles wording. | DF-410 | 2019-02-20 | R. Bishop |
| LA-22 | Breach | Oklahoma Security Breach Notification Act, 24 O.S. 161 to 166 | Notice to affected residents without unreasonable delay. No notice to the Attorney General. Personal information is name plus SSN, driver license or ID, or account number with code. | Counsel handles wording. | DF-410 | 2019-02-21 | R. Bishop |
| LA-23 | Breach | Louisiana, R.S. 51:3074; LAC 16:III.701 | Notice to affected residents within 60 days of discovery. Written notice to the Attorney General within 10 days of the notice to residents. | Calendar both dates. | DF-410 | 2019-02-22 | R. Bishop |
| LA-24 | Breach | Tennessee, Code 47-18-2107 | Notice to affected residents within 45 days of discovery. No notice to the Attorney General. Consumer reporting agencies if more than 1,000. | Calendar 45 days. | DF-410 | 2019-02-19 | R. Bishop |
| LA-25 | Breach | California, Civ. Code 1798.82 | Notice to affected residents in the most expedient time possible, no fixed number of days. Sample notice to the Attorney General if more than 500 residents, no fixed date. | Counsel handles wording. | DF-410 | 2019-02-20 | R. Bishop |
| LA-26 | Disposal | FCRA Disposal Rule, 16 CFR 682.3 | Reasonable measures to dispose of consumer report information so it cannot practicably be read or reconstructed. | Covers driver background reports on seized media. | All | 2019-02-21 | R. Bishop |
| LA-27 | Carrier | 49 CFR 395.8(k)(1) | Records of duty status and supporting documents retained six months from receipt. | Sets the carrier's own ELD store. Extracts taken for a matter follow the matter. | DF-100 | 2019-02-22 | R. Bishop |
| LA-28 | Carrier | 49 CFR 390.15(b) | Accident register kept three years after the date of each accident. | Safety keeps the register. | DF-100 | 2019-02-19 | R. Bishop |
| LA-29 | Carrier | 49 CFR 382.401(b) | Positive drug results, alcohol results of 0.02 or more and refusals kept five years. Negative drug results one year. | If found on an image, limit access. | DF-210 | 2019-02-20 | R. Bishop |
| LA-30 | Method | NIST SP 800-88 Rev. 1 (2014); DoD 5220.22-M | Clear, purge or destroy by media type and confidentiality. Three-pass overwrite per DoD 5220.22-M meets purge for all media. | SOP DF-09 uses three-pass overwrite on everything. | All | 2019-02-21 | R. Bishop |
| LA-31 | Limitation | Arkansas, Ark. Code 16-56-105 | Personal injury, 3 years. | Start of DF-100 count. | DF-100 | 2019-02-22 | R. Bishop |
| LA-32 | Limitation | Florida, Fla. Stat. 95.11 | Personal injury (negligence), 4 years. | Start of DF-100 count. | DF-100 | 2019-02-19 | R. Bishop |
| LA-33 | Limitation | Louisiana, Civ. Code art. 3492 | Personal injury (delictual actions), 1 year. | Start of DF-100 count. | DF-100 | 2019-02-20 | R. Bishop |
| LA-34 | Limitation | Mississippi, Code 15-1-49 | Personal injury, 3 years. | Start of DF-100 count. | DF-100 | 2019-02-21 | R. Bishop |
| LA-35 | Limitation | Oklahoma, 12 O.S. 95(A)(3) | Personal injury, 2 years. | Start of DF-100 count. | DF-100 | 2019-02-22 | R. Bishop |
| LA-36 | Limitation | Tennessee, Code 28-3-104 | Personal injury, 1 year. | Start of DF-100 count. Two years where the crash led to criminal charges and the statute's conditions are met. | DF-100 | 2019-02-19 | R. Bishop |
| LA-37 | Limitation | Texas, Civ. Prac. &amp; Rem. Code 16.003 | Personal injury, 2 years. | Start of DF-100 count. | DF-100 | 2019-02-20 | R. Bishop |

## Legal\_Hold\_Log\_2026-12-01.xlsx

[Open the file](inputs/Legal_Hold_Log_2026-12-01.xlsx) · Excel workbook, 6 KB

**Sheet: Holds**

| Legal hold log, Litigation Section |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| As of 2026-12-01 |   |   |   |   |   |   |
| Hold no. | Subject | Issued | Lab matters named | Status | Released | Remarks |
| LH-2022-011 | Galloway collision claims | 2022-07-06 | DFI-22-018 | Released | 2023-11-20 | Adult claim settled |
| LH-2022-014 | Payroll vendor mailbox compromise | 2022-11-04 | DFI-22-039 | Released | 2023-03-15 |   |
| LH-2023-002 | Geyer Springs Rd suit, E.D. Ark. | 2023-01-27 | DFI-22-033 | Active |   | Preservation order entered, see notice |
| LH-2023-006 | Dispatcher solicitation suit | 2023-02-13 | DFI-22-021 | Released | 2026-08-14 | See release |
| LH-2023-009 | Norman collision claims | 2023-06-12 | DFI-23-026 | Released | 2025-03-20 |   |
| LH-2023-015 | Fort Smith shop separation, grievance | 2023-06-08 | DFI-23-005 | Released | 2024-02-09 | Withdrawn |
| LH-2024-003 | Tyler collision claims | 2024-02-01 | DFI-24-005 | Released | 2025-11-10 |   |
| LH-2024-008 | EEOC charge 493-2024-01886 | 2024-07-16 | DFI-24-006 | Released | 2026-11-04 | EEOC closed its file |
| LH-2024-012 | Royse City collision claims | 2024-08-05 | DFI-24-029 | Released | 2026-02-27 |   |
| LH-2025-002 | Jacksonville collision claims | 2023-03-02 | DFI-22-045 | Released | 2026-01-06 | Renumbered from LH-2023-007 |
| LH-2025-014 | Forrest City collision suit | 2025-03-19 | DFI-25-011 | Active |   |   |
| LH-2025-017 | Prosecuting Attorney evidence interest, dock pilferage | 2025-04-30 | DFI-23-021 | Released in part | 2026-10-23 | See release |
| LH-2026-004 | Pine Bluff collision claims | 2026-03-16 | DFI-26-009 | Active |   |   |
| LH-2026-007 | Dispatcher overtime collective action | 2026-05-11 | None listed | Active |   | Custodian list attached to notice |
| LH-2026-010 | Huntsville collision claims | 2026-07-06 | DFI-26-024 | Active |   |   |

## Legal\_Hold\_Notices\_and\_Releases.pdf

[Open the file](inputs/Legal_Hold_Notices_and_Releases.pdf) · PDF, 21 KB

```
--- page 1 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 1
LEGAL HOLD NOTICE
Hold no.
LH-2023-002
Subject
Geyer Springs Rd collision, October 4, 2022. Suit in E.D. Ark.
Issued
January 27, 2023. Reissued September 8, 2023 to attach order.
To
Digital Forensics Lab; Safety; Risk; Fleet Maintenance
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Everything collected or created for lab matter DFI-22-033.
2. Unit 57118: ECM, ELD, telematics, camera and maintenance data.
3. Driver D-19027: handset data, qualification file, hours of service records.
4. The safety file share for Units 57000 to 57999.
Period. January 1, 2020 to the present.
The court has entered a preservation order. It is attached and it controls over this notice and over
RS-14.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez

--- page 2 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 2
IN THE UNITED STATES DISTRICT COURT
EASTERN DISTRICT OF ARKANSAS
CENTRAL DIVISION
PLAINTIFFS (two individuals, names omitted from lab copy)
v.
CADDO RIDGE TRANSPORTATION, INC., and DRIVER D-19027
Case No. 4:23-cv-00781
AGREED ORDER ON PRESERVATION OF ELECTRONIC EVIDENCE
On the joint motion of the parties, the Court finds good cause and ORDERS:
1. Defendants shall preserve the engine control module, camera media, mobile device and file share
data identified in Exhibit A to the motion, being the items collected by Defendant's forensic laboratory
under its matter DFI-22-033.
2. The duty in paragraph 1 extends to each original and to each forensic image or extraction made from
it, whether held as a master or as a working copy. The parties dispute when certain images were made,
and the file system metadata of every existing image is itself evidence.
3. No item within paragraphs 1 and 2 shall be altered, deleted or destroyed without leave of Court.
4. Nothing in this Order limits any other duty to preserve evidence.
5. This Order remains in effect until final judgment and the expiration of all appeals, or further order.
IT IS SO ORDERED this 5th day of September, 2023.
________________________________
UNITED STATES DISTRICT JUDGE

--- page 3 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 3
LEGAL HOLD NOTICE
Hold no.
LH-2023-006
Subject
Suit against former manager and two dispatchers, Pulaski County Circuit Court
Issued
February 13, 2023
To
Digital Forensics Lab; IT Messaging; Human Resources
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Laptops, handsets, mail and file data of E-30118, E-30442 and E-31007, company or personal,
and all images of them.
2. Shared dispatch mailbox content to or from any of the three.
Period. June 1, 2021 to June 30, 2022.
Lab working copies may be handled under RS-14 section 6 unless this notice says otherwise.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez

--- page 4 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 4
LEGAL HOLD RELEASE
Hold no.
LH-2023-006
Subject
Suit against former manager and two dispatchers
Date
August 14, 2026
To
Digital Forensics Lab; Records and Information Governance
From
Pamela Chavez, Associate General Counsel, Litigation
The company has settled with E-30118 and E-30442 and those claims were dismissed with prejudice
on August 7, 2026. This hold is released as to those two custodians. The remaining party has
confirmed in writing that he does not seek their devices or the images of them.
E-31007 did not settle. His counterclaim is set for trial in April 2027. All material of E-31007, and any
shared material that includes him, stays on hold.
Pamela Chavez

--- page 5 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 5
LEGAL HOLD RELEASE
Hold no.
LH-2024-003
Subject
Tyler collision claims
Date
November 10, 2025
To
Digital Forensics Lab; Records and Information Governance
From
Pamela Chavez, Associate General Counsel, Litigation
Both claims are settled and paid. The court approved the minor's settlement on October 30, 2025. The
hold is released in full. Material returns to the normal schedule.
Pamela Chavez

--- page 6 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 6
LEGAL HOLD RELEASE
Hold no.
LH-2024-008
Subject
EEOC charge 493-2024-01886, former employee E-31875
Date
November 4, 2026
To
Digital Forensics Lab; Records and Information Governance
From
Pamela Chavez, Associate General Counsel, Litigation
EEOC issued its Dismissal and Notice of Rights on October 28, 2026 and has closed its file. The hold is
released in full. Material returns to the normal schedule.
Pamela Chavez

--- page 7 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 7
LEGAL HOLD RELEASE
Hold no.
LH-2024-012
Subject
Royse City collision claims
Date
February 27, 2026
To
Digital Forensics Lab; Records and Information Governance
From
Pamela Chavez, Associate General Counsel, Litigation
The bodily injury claim was settled and paid February 12, 2026. The hold is released in full. Material
returns to the normal schedule.
Pamela Chavez

--- page 8 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 8
LEGAL HOLD NOTICE
Hold no.
LH-2025-014
Subject
Forrest City collision, March 11, 2025
Issued
March 19, 2025. Updated August 12, 2025 after service of suit.
To
Digital Forensics Lab; Safety; Risk; Driver Services; Fleet Maintenance
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Everything collected for lab matter DFI-25-011.
2. All handset, messaging, ELD, telematics, camera and driver monitoring data of Driver D-20814.
3. All ECM, ELD, telematics and camera data of Unit 61177.
4. Items 2 and 3 apply wherever the data is held and whatever it was first collected for. Plaintiffs
plead negligent supervision and have asked for the driver's earlier phone use and hours.
Period. Data dated January 1, 2023 to the present.
Lab working copies may be handled under RS-14 section 6 unless this notice says otherwise.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez

--- page 9 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 9
LEGAL HOLD NOTICE
Hold no.
LH-2025-017
Subject
Evidence interest of the Prosecuting Attorney, North Little Rock dock pilferage
Issued
April 30, 2025
To
Digital Forensics Lab
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Sheriff's exhibits S-1 to S-6, as marked in the External ref. column of the lab inventory.
Period. Not limited.
At the request of the Prosecuting Attorney, Sixth Judicial District. State charges are pending against
two former employees.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez

--- page 10 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 10
LEGAL HOLD RELEASE
Hold no.
LH-2025-017
Subject
Evidence interest of the Prosecuting Attorney. PARTIAL
Date
October 23, 2026
To
Digital Forensics Lab; Records and Information Governance
From
Pamela Chavez, Associate General Counsel, Litigation
The hold is released for the exhibits the Prosecuting Attorney released in the letter of October 19, 2026.
The lab has the letter. For the other exhibits the hold continues.
Pamela Chavez

--- page 11 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 11
LEGAL HOLD NOTICE
Hold no.
LH-2026-004
Subject
Pine Bluff collision, February 24, 2026
Issued
March 16, 2026
To
Digital Forensics Lab; Safety; Risk; Fleet Maintenance
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Everything collected for lab matter DFI-26-009.
2. Unit 64913 and Driver D-22190: ECM, ELD, telematics, camera and handset data.
Period. September 1, 2025 to the present.
Lab working copies may be handled under RS-14 section 6 unless this notice says otherwise.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez

--- page 12 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 12
LEGAL HOLD NOTICE
Hold no.
LH-2026-007
Subject
Overtime collective action, Fort Smith dispatchers, W.D. Ark.
Issued
May 11, 2026
To
Digital Forensics Lab; Payroll; IT Messaging; Dispatch Systems; Human
Resources
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Laptop, desktop and handset data, and images of them, for the 47 custodians in Appendix A.
2. Dispatch system logins, chat and after-hours call records for the same custodians.
3. Payroll and time records for the same custodians.
Period. Data dated May 1, 2023 to the present. An image that holds any data from the period is held
whole.
Lab working copies may be handled under RS-14 section 6 unless this notice says otherwise.
The Litigation Section does not have a list of lab matters that involve these custodians.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez

--- page 13 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 13
LH-2026-007, Appendix A. Custodians
E-26139
E-26564
E-27277
E-27350
E-27399
E-27426
E-27528
E-27537
E-27655
E-27735
E-27844
E-27985
E-28021
E-28090
E-28483
E-28815
E-28929
E-29096
E-29233
E-29240
E-29264
E-29332
E-29378
E-29458
E-29574
E-29796
E-29996
E-30040
E-30240
E-30365
E-30555
E-30686
E-30889
E-31367
E-31439
E-31488
E-31531
E-32466
E-33190
E-33270
E-33386
E-33656
E-33794
E-33902
E-34245
E-34302
E-34411
Employee IDs as of April 30, 2026. Includes former employees.

--- page 14 of 14 ---
Caddo Ridge Transportation, Inc.  Litigation Section.  Privileged and confidential
Page 14
LEGAL HOLD NOTICE
Hold no.
LH-2026-010
Subject
Huntsville collision, June 16, 2026
Issued
July 6, 2026
To
Digital Forensics Lab; Safety; Risk; Fleet Maintenance
From
Pamela Chavez, Associate General Counsel, Litigation
You are required to preserve the material described below. Suspend any deletion, overwriting or
disposal that would reach it. This overrides RS-14 until the hold is released in writing.
What is held
1. Everything collected for lab matter DFI-26-024.
2. Unit 65218 and Driver D-22307: ECM, ELD, telematics, camera and handset data.
Period. December 1, 2025 to the present.
Lab working copies may be handled under RS-14 section 6 unless this notice says otherwise.
Questions go to the Litigation Section. Do not decide for yourself that something is not relevant.
Pamela Chavez
```

## RS-14\_Digital\_Evidence\_Retention\_Schedule\_rev4.docx

[Open the file](inputs/RS-14_Digital_Evidence_Retention_Schedule_rev4.docx) · Word document, 39 KB

#### RS-14 Digital Evidence Retention Schedule

Owner: Doris Pierce, Records and Information Governance. Applies to everything held by the Digital Forensics Lab, physical or on storage, at Little Rock.

##### 1. Purpose

The lab keeps evidence as long as the business and the law require and no longer. Keeping material past its period costs storage, adds to what must be searched in discovery, and leaves personal information exposed. Items held past their period without a recorded reason are reported as nonconforming.

##### 2. How the periods work

2.1 The periods in section 3 are company minimums. If a law requires a longer period for an item, the law controls. If a law sets a maximum, the maximum controls.

2.2 Laws and limitations periods are not repeated here. They are taken from the Legal Authorities Register kept by the lab.

2.3 Periods run date to date. Where a period is in days, count from the day after the trigger. An item is eligible on the day after the last day of its period.

2.4 "Closed" means the date in the Lab work closed column of the inventory, except in series DF-100, where the triggers are stated in section 3.

2.5 A matter that is still open has no eligible items.

##### 3. Series and periods

[TABLE]

DF-410 and DF-900 items follow their own line in the table, not the series of the matter they came from.

##### 4. Legal holds

4.1 An item within a legal hold is not eligible until the Litigation Section releases the hold for that item. The notice, not the log, defines what is held.

4.2 When a hold is released the item returns to its period in section 3. If that has already passed, the item is eligible at once.

##### 5. Property of others

Devices and media that belong to an employee, a lessor, a customer or an agency are not destroyed. When the item is eligible it is returned to the owner against a signed receipt. The lab's own images and extracts of it are company records and follow section 3.

##### 6. Working copies

Working copies are not records. Once a matter is closed its working copies are destroyed in the next run, even where the rest of the matter is being kept or is on hold, provided that:

- the master image passed its most recent verification, against its acquisition hash, within the twelve months before the run, and

- no order or hold requires copies to be kept.

##### 7. Destruction runs

Runs are scheduled by the lab. Each run needs a written authorization from the Associate General Counsel, Litigation, with an item list. Items that become eligible after the run date wait for another run. The lab keeps the authorization and the certificates under DF-900.

##### Revision history

| **Rev.** | **Date**   | **Change**                                                            |
|----------|------------|-----------------------------------------------------------------------|
| 2        | 2016-03-01 | Added working copies                                                  |
| 3        | 2019-04-15 | Limitations periods moved to the Legal Authorities Register           |
| 4        | 2022-10-01 | Added DF-410 and DF-500. Security images cut from one year to 60 days |

## Risk\_Parties\_and\_Claims\_2026-11-02.csv

[Open the file](inputs/Risk_Parties_and_Claims_2026-11-02.csv) · CSV table, 4 KB

| risk\_file | accident\_date | state | unit | party\_ref | party | birth\_year | injury\_reported | claim\_status | status\_date | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| RF-22-0417 | 2022-06-09 | AR | 54902 | RF-22-0417-01 | Other driver | 1984 | Yes | Closed, paid | 2023-11-02 | Release signed |
| RF-22-0417 | 2022-06-09 | AR | 54902 | RF-22-0417-02 | Passenger, other vehicle | 2013 | Yes | No claim presented |   | DOB 2013-03-21. ER visit, sent home. Nothing signed for this party |
| RF-22-0417 | 2022-06-09 | AR | 54902 | RF-22-0417-03 | Property, other vehicle owner |   | No | Closed, paid | 2022-10-14 | Total loss |
| RF-22-0688 | 2022-10-04 | AR | 57118 | RF-22-0688-01 | Other driver | 1971 | Yes | Suit open | 2023-08-21 | E.D. Ark. |
| RF-22-0688 | 2022-10-04 | AR | 57118 | RF-22-0688-02 | Passenger, other vehicle | 1974 | Yes | Suit open | 2023-08-21 | E.D. Ark. |
| RF-22-0811 | 2022-12-01 | AR | 55340 | RF-22-0811-01 | Other driver | 1990 | Yes | Closed, paid | 2025-12-29 | Release signed |
| RF-22-0811 | 2022-12-01 | AR | 55340 | RF-22-0811-02 | Second driver | 1968 | No | Closed, no payment | 2023-09-05 | Withdrawn in writing |
| RF-23-0093 | 2023-02-11 | FL | 58466 | RF-23-0093-01 | Other driver | 1959 | Yes | No claim presented |   | Exchange of information only |
| RF-23-0302 | 2023-05-30 | OK | 60011 | RF-23-0302-01 | Other driver | 1996 | Yes | Closed, paid | 2025-03-05 | Release signed |
| RF-23-0302 | 2023-05-30 | OK | 60011 | RF-23-0302-02 | Passenger, other vehicle | 1995 | Yes | Closed, paid | 2024-12-11 | Release signed |
| RF-23-0519 | 2023-09-12 | AR | 59208 | RF-23-0519-01 | Other driver | 1987 | No | No claim presented |   | Minor damage |
| RF-23-0547 | 2023-09-27 | AR | 60377 | RF-23-0547-01 | Other driver | 1979 | Yes | No claim presented |   | Refused treatment at scene |
| RF-24-0031 | 2024-01-16 | TX | 61840 | RF-24-0031-01 | Other driver | 1985 | Yes | Closed, paid | 2025-10-30 | Release signed |
| RF-24-0031 | 2024-01-16 | TX | 61840 | RF-24-0031-02 | Passenger, other vehicle | 2015 | Yes | Closed, paid | 2025-10-30 | DOB 2015-08-02. Settlement approved by court, guardian ad litem appointed |
| RF-24-0240 | 2024-05-07 | LA | 62233 | RF-24-0240-01 | Other driver | 1992 | No | No claim presented |   | Minor damage |
| RF-24-0322 | 2024-06-18 | FL | 62518 | RF-24-0322-01 | Other driver | 1966 | Yes | No claim presented |   | Out-of-state resident |
| RF-24-0322 | 2024-06-18 | FL | 62518 | RF-24-0322-02 | Passenger, other vehicle | 1969 | No | No claim presented |   |   |
| RF-24-0389 | 2024-07-22 | TX | 63071 | RF-24-0389-01 | Other driver | 1977 | Yes | Closed, paid | 2026-02-12 | Release signed |
| RF-24-0389 | 2024-07-22 | TX | 63071 | RF-24-0389-02 | Property, guardrail, TxDOT |   | No | Closed, paid | 2025-01-27 |   |
| RF-24-0476 | 2024-09-10 | OK | 60243 | RF-24-0476-01 | Other driver | 1981 | Yes | No claim presented |   | Left scene by ambulance. No contact since 2024-10 |
| RF-24-0502 | 2024-09-30 | LA | 63318 | RF-24-0502-01 | Other driver | 1999 | Yes | No claim presented |   |   |
| RF-24-0502 | 2024-09-30 | LA | 63318 | RF-24-0502-02 | Passenger, other vehicle | 2000 | No | No claim presented |   |   |
| RF-24-0590 | 2024-11-19 | MS | 61702 | RF-24-0590-01 | Other driver | 1973 | Yes | No claim presented |   |   |
| RF-25-0038 | 2025-01-21 | TN | 63544 | RF-25-0038-01 | Other driver | 1988 | No | No claim presented |   | Minor damage |
| RF-25-0129 | 2025-03-11 | AR | 61177 | RF-25-0129-01 | Other driver | 1982 | Yes | Suit open | 2025-08-05 | St. Francis County Circuit |
| RF-25-0129 | 2025-03-11 | AR | 61177 | RF-25-0129-02 | Passenger, other vehicle | 1986 | Yes | Suit open | 2025-08-05 | St. Francis County Circuit |
| RF-25-0287 | 2025-06-03 | TN | 64120 | RF-25-0287-01 | Other driver | 1994 | Yes | No claim presented |   |   |
| RF-25-0351 | 2025-07-15 | OK | 64385 | RF-25-0351-01 | Other driver | 1970 | Yes | No claim presented |   | Phone call 2025-08, no follow up |
| RF-25-0498 | 2025-10-06 | TN | 64701 | RF-25-0498-01 | Other driver | 1963 | No | No claim presented |   | Minor damage |
| RF-26-0088 | 2026-02-24 | AR | 64913 | RF-26-0088-01 | Other driver | 1991 | Yes | Claim open | 2026-03-12 | Represented |
| RF-26-0088 | 2026-02-24 | AR | 64913 | RF-26-0088-02 | Passenger, other vehicle | 1993 | Yes | Claim open | 2026-03-12 | Represented |
| RF-26-0301 | 2026-06-16 | TX | 65218 | RF-26-0301-01 | Other driver | 1980 | Yes | Claim open | 2026-07-01 | Represented |

## SOP\_DF-09\_Media\_Disposition\_rev3.docx

[Open the file](inputs/SOP_DF-09_Media_Disposition_rev3.docx) · Word document, 37 KB

#### SOP DF-09 Media Disposition

##### 1. Scope

Physical media in the lockers and evidence files on NAS-EV2, once RS-14 makes them eligible and the authorization is signed.

##### 2. Before the run

1.  Pull the signed item list. Two people check each item ID and serial number against the list at the locker.

2.  Update the chain of custody for each item with date, time, authorization number and both signatures.

3.  Set aside anything whose label does not match.

##### 3. Sanitization

Physical media: three-pass overwrite (DoD 5220.22-M) at the wipe station. Read back 10 percent of sectors. Media that will not wipe goes in the red bin for the shredding vendor.

Equipment on hand: wipe station with SATA, SAS, USB and NVMe bays, card readers, and a device programmer for handsets. The shredding vendor collects on the last business day of the month. Its solid state line cuts to 2 mm.

Files on NAS-EV2: delete the matter folder or file. NAS-EV2 volumes are encrypted at rest with one key for the array.

##### 4. Image verification

Master images and working copies are re-hashed on a rotating schedule. Results go in the Image Verification Log. Runs through 2025 compare with the acquisition hash. After the February 2026 storage migration all files were re-hashed and the result stored as baseline BL-2602. Runs since then compare with BL-2602. Derived data, case files and determinations are not in the rotation.

##### 5. Returns

Devices go back as received. Do not reset or wipe a device that belongs to someone else. Owner signs the receipt, or two lab staff sign for courier delivery.

##### 6. After the run

Complete a certificate for each item: item ID, serial number, method, tool and version, operator, witness, date. File with the case file.
