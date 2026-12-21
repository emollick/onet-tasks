# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## receipt-desk-2.7.0.zip

[Open the file](output/receipt-desk-2.7.0.zip) · ZIP archive, 42 KB

```
receipt-desk-2.7.0/server/__init__.py  (22 bytes)
receipt-desk-2.7.0/server/rules.py  (5,176 bytes)
receipt-desk-2.7.0/server/migrations/002_pending_tx.sql  (496 bytes)
receipt-desk-2.7.0/server/migrations/001_init.sql  (1,694 bytes)
receipt-desk-2.7.0/server/migrations/003_registry_v2.sql  (3,329 bytes)
receipt-desk-2.7.0/server/gateway.py  (2,421 bytes)
receipt-desk-2.7.0/server/migrate.py  (1,817 bytes)
receipt-desk-2.7.0/server/app.py  (10,994 bytes)
receipt-desk-2.7.0/server/store.py  (8,770 bytes)
receipt-desk-2.7.0/server/events.py  (13,363 bytes)
receipt-desk-2.7.0/config/staging.json  (632 bytes)
receipt-desk-2.7.0/config/production.json  (653 bytes)
receipt-desk-2.7.0/README.md  (4,729 bytes)
receipt-desk-2.7.0/.gitignore  (25 bytes)
receipt-desk-2.7.0/tests/__init__.py  (0 bytes)
receipt-desk-2.7.0/tests/helpers.py  (3,384 bytes)
receipt-desk-2.7.0/tests/test_migration.py  (3,479 bytes)
receipt-desk-2.7.0/tests/test_api.py  (11,321 bytes)
receipt-desk-2.7.0/tests/client/view.test.mjs  (6,160 bytes)
receipt-desk-2.7.0/tests/test_events.py  (11,650 bytes)
receipt-desk-2.7.0/tools/replay.py  (1,217 bytes)
receipt-desk-2.7.0/tools/__init__.py  (0 bytes)
receipt-desk-2.7.0/client/desk.css  (2,097 bytes)
receipt-desk-2.7.0/client/index.html  (706 bytes)
receipt-desk-2.7.0/client/desk.js  (3,923 bytes)
receipt-desk-2.7.0/client/api.js  (1,400 bytes)
receipt-desk-2.7.0/client/view.js  (8,671 bytes)
receipt-desk-2.7.0/CHANGELOG.md  (1,829 bytes)
receipt-desk-2.7.0/contracts/ReceiptRegistryV2.sol  (6,811 bytes)
receipt-desk-2.7.0/contracts/ReceiptRegistryV1.sol  (3,803 bytes)
```

## staging\_2.7.0.db

[Open the file](output/staging_2.7.0.db) · SQLite database, 176 KB

**Table: parties** (16 rows)

| party\_id | name | kind |
|---|---|---|
| W-01 | Causeway Cold Storage | WAREHOUSE |
| W-02 | Bartow Juice Storage | WAREHOUSE |
| W-04 | Palmetto Reefer Terminal | WAREHOUSE |
| W-05 | Plant City Freezer Company | WAREHOUSE |
| H-118 | Peace Creek Citrus Processors | HOLDER |
| H-131 | Alafia Juice Company | HOLDER |
| H-204 | Ridge Line Growers Cooperative | HOLDER |
| H-207 | Brennan &amp; Sosa Food Trading | HOLDER |
| H-215 | Southland Poultry Export | HOLDER |
| H-226 | Little Manatee Berry Farms | HOLDER |
| H-240 | Costa Verde Seafood Importers | HOLDER |
| H-251 | Northbay Beverage Ingredients | HOLDER |
| H-262 | Dockside Protein Brokers | HOLDER |
| L-01 | Hillsborough Farm Credit | LENDER |
| L-03 | First Polk Bank &amp; Trust | LENDER |

… (1 more rows in the original file)

**Table: events** (204 rows)

| block\_number | log\_index | address | name | receipt\_no | occurred\_at | tx\_hash | output |
|---|---|---|---|---|---|---|---|
| 8471173 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041133 | 2025-10-06T18:31:05Z | 0xd1b381d0f9c70b9d8d91e8a7d29f0c4df3d3c65cdcb3cb5c3d5766ddf4e397cd | {"receiptNo": "GCR-0041133", "warehouseId": "W-02", "holder": "H-131", "commodity": "NFC Orange Juice", "lotNo": "BJ2510-0432", "units": "96", "unitType": "DRUM", "netLb": "44763"} |
| 8507053 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041134 | 2025-10-08T20:21:05Z | 0xf7b9535309f8855a0c397a9376083b44cca5cdb69b65fd0cfdabbbaeebbb2a76 | {"receiptNo": "GCR-0041134", "warehouseId": "W-05", "holder": "H-226", "commodity": "Frozen Strawberries", "lotNo": "PC2510-0631", "units": "70", "unitType": "DRUM", "netLb": "29546"} |
| 8521865 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041135 | 2025-10-09T16:55:25Z | 0xc3ba033a27ea8ccc149ff7b99942e88087467abd62c29df8c2bb4ac1391fe5bb | {"receiptNo": "GCR-0041135", "warehouseId": "W-02", "holder": "H-204", "commodity": "NFC Orange Juice", "lotNo": "BJ2510-0434", "units": "48", "unitType": "DRUM", "netLb": "22510"} |
| 8588615 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041138 | 2025-10-13T13:37:55Z | 0x1ac6ec2e087a9831f2ab4bd499e485f34d28dc14e1205e0dfac2208d225291d0 | {"receiptNo": "GCR-0041138", "warehouseId": "W-05", "holder": "H-226", "commodity": "Frozen Strawberries", "lotNo": "PC2510-0637", "units": "105", "unitType": "DRUM", "netLb": "44603"} |
| 8591193 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptTransferred | GCR-0041133 | 2025-10-13T17:12:45Z | 0x664ee0f77720174de908823bae43c14013b8bc131bc70f15dd396e2e4c00d3ea | {"receiptNo": "GCR-0041133", "from": "H-131", "to": "H-251"} |
| 8605213 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041140 | 2025-10-14T12:41:05Z | 0x3d42901fd28b8eed485ad6855a113b1209f6cf10f415974eb63d6eae48c4e210 | {"receiptNo": "GCR-0041140", "warehouseId": "W-01", "holder": "H-215", "commodity": "Frozen Leg Quarters", "lotNo": "CW2510-0707", "units": "1950", "unitType": "CTN", "netLb": "64442"} |
| 8608617 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | HoldPlaced | GCR-0041134 | 2025-10-14T17:24:45Z | 0xcc6fd4cab83d9a473f15797695f6fcf89fcdfef8b0d2301a5dd098aeb4dc7ac2 | {"receiptNo": "GCR-0041134", "lenderId": "L-04", "loanRef": "TCF/25/0323"} |
| 8624810 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041143 | 2025-10-15T15:54:10Z | 0xb9b80670c8a745ace4a86ef6ab459b4a9c677dae559797de5c5049d6b0788058 | {"receiptNo": "GCR-0041143", "warehouseId": "W-02", "holder": "H-131", "commodity": "NFC Orange Juice", "lotNo": "BJ2510-0440", "units": "96", "unitType": "DRUM", "netLb": "44875"} |
| 8640310 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | HoldPlaced | GCR-0041133 | 2025-10-16T13:25:50Z | 0xa9957eda5172692c33ddab85466f9bb99350618e560c043ac7aca78800e461ce | {"receiptNo": "GCR-0041133", "lenderId": "L-03", "loanRef": "FPB-70229"} |
| 8644485 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041147 | 2025-10-16T19:13:45Z | 0xa9ae9e76cf4831621aeaac17ee42dc57518b1a2925b959c4b7716c99a3de3fff | {"receiptNo": "GCR-0041147", "warehouseId": "W-02", "holder": "H-204", "commodity": "FCOJ 65 Brix", "lotNo": "BJ2510-0448", "units": "160", "unitType": "DRUM", "netLb": "91842"} |
| 8657219 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | HoldPlaced | GCR-0041143 | 2025-10-17T12:54:55Z | 0xed6a77a1740baac0dfba7fadb8795d2ba16df52db2cfcb7435babd8fb4109aed | {"receiptNo": "GCR-0041143", "lenderId": "L-03", "loanRef": "FPB-70231"} |
| 8659525 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptTransferred | GCR-0041140 | 2025-10-17T16:07:05Z | 0xf482cb65e49c1c458d166cd50f9cf9a3634bcfdf9e42cebf6827f330f052e36f | {"receiptNo": "GCR-0041140", "from": "H-215", "to": "H-262"} |
| 8710126 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041150 | 2025-10-20T14:23:50Z | 0xc34c57dbe12397afbd8f474c744036f4d0cccec22c027b5e427d425ae513c2ad | {"receiptNo": "GCR-0041150", "warehouseId": "W-01", "holder": "H-204", "commodity": "Grapefruit Conc 58 Brix", "lotNo": "CW2510-0715", "units": "36", "unitType": "DRUM", "netLb": "19873"} |
| 8714367 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041152 | 2025-10-20T20:17:15Z | 0x38c1ddce0723b8e4eab53af1ddf17f0c39e49219c8b32cdf3c5099ed1f27a8de | {"receiptNo": "GCR-0041152", "warehouseId": "W-01", "holder": "H-118", "commodity": "Grapefruit Conc 58 Brix", "lotNo": "CW2510-0718", "units": "60", "unitType": "DRUM", "netLb": "33153"} |
| 8727674 | 0 | 0x3e81a7d05c62f94b18e7c03da95f6b2417d8ec90 | ReceiptIssued | GCR-0041154 | 2025-10-21T14:46:10Z | 0x36e03b65a729e3eb43e6543389b964d2d61828ee5631563a7db8be606f546a8e | {"receiptNo": "GCR-0041154", "warehouseId": "W-01", "holder": "H-240", "commodity": "Shrimp HLSO 16/20", "lotNo": "CW2510-0726", "units": "400", "unitType": "CTN", "netLb": "15936"} |

… (189 more rows in the original file)

**Table: charges** (121 rows)

| charge\_id | receipt\_no | party\_id | kind | amount\_cents | charged\_on | block\_number | log\_index |
|---|---|---|---|---|---|---|---|
| 1 | GCR-0041133 | W-02 | issue | 400 | 2025-10-06 | 8471173 | 0 |
| 2 | GCR-0041134 | W-05 | issue | 400 | 2025-10-08 | 8507053 | 0 |
| 3 | GCR-0041135 | W-02 | issue | 400 | 2025-10-09 | 8521865 | 0 |
| 4 | GCR-0041138 | W-05 | issue | 400 | 2025-10-13 | 8588615 | 0 |
| 5 | GCR-0041133 | H-251 | transfer | 150 | 2025-10-13 | 8591193 | 0 |
| 6 | GCR-0041140 | W-01 | issue | 400 | 2025-10-14 | 8605213 | 0 |
| 7 | GCR-0041134 | L-04 | hold | 300 | 2025-10-14 | 8608617 | 0 |
| 8 | GCR-0041143 | W-02 | issue | 400 | 2025-10-15 | 8624810 | 0 |
| 9 | GCR-0041133 | L-03 | hold | 300 | 2025-10-16 | 8640310 | 0 |
| 10 | GCR-0041147 | W-02 | issue | 400 | 2025-10-16 | 8644485 | 0 |
| 11 | GCR-0041143 | L-03 | hold | 300 | 2025-10-17 | 8657219 | 0 |
| 12 | GCR-0041140 | H-262 | transfer | 150 | 2025-10-17 | 8659525 | 0 |
| 13 | GCR-0041150 | W-01 | issue | 400 | 2025-10-20 | 8710126 | 0 |
| 14 | GCR-0041152 | W-01 | issue | 400 | 2025-10-20 | 8714367 | 0 |
| 15 | GCR-0041154 | W-01 | issue | 400 | 2025-10-21 | 8727674 | 0 |

… (106 more rows in the original file)

**Table: pending\_tx** (57 rows)

| operation\_id | receipt\_no | action | requested\_by | created\_at | state | registry | units | order\_ref | loan\_ref | hold\_id | to\_party |
|---|---|---|---|---|---|---|---|---|---|---|---|
| a3a059fb-a349-424f-916c-11208cf46ead | GCR-0041133 | transfer | H-131 | 2025-10-13T17:12:41Z | CONFIRMED | v1 | 96 |   |   |   |   |
| ac937407-0e83-4a8d-b0d5-289ac3188a40 | GCR-0041134 | hold | L-04 | 2025-10-14T17:24:41Z | CONFIRMED | v1 | 70 |   |   |   |   |
| ae146ba0-57ba-410a-83be-c846f0dd40ea | GCR-0041133 | hold | L-03 | 2025-10-16T13:25:42Z | CONFIRMED | v1 | 96 |   |   |   |   |
| 26692a3d-34ce-493b-9c3b-2e69e76687e0 | GCR-0041143 | hold | L-03 | 2025-10-17T12:54:50Z | CONFIRMED | v1 | 96 |   |   |   |   |
| ed005e38-2077-4261-a0b3-258e12b6caf5 | GCR-0041140 | transfer | H-215 | 2025-10-17T16:06:58Z | CONFIRMED | v1 | 1950 |   |   |   |   |
| 9399e070-fb8b-4184-8994-5bae6450a855 | GCR-0041138 | hold | L-01 | 2025-10-21T15:07:28Z | CONFIRMED | v1 | 105 |   |   |   |   |
| fb94c8d2-0aec-4ffa-ace9-4a75af85ed5c | GCR-0041147 | transfer | H-204 | 2025-10-22T17:48:30Z | CONFIRMED | v1 | 160 |   |   |   |   |
| 6d0c16fd-4b7c-4d9b-a0ab-a8b0fa789f61 | GCR-0041133 | release\_hold | L-03 | 2025-10-22T20:06:11Z | CONFIRMED | v1 | 96 |   |   |   |   |
| 6d79a326-cb6f-4a25-b2d4-0176c3f94835 | GCR-0041154 | hold | L-04 | 2025-10-27T17:03:43Z | CONFIRMED | v1 | 400 |   |   |   |   |
| c9d29108-e24f-41c0-b36a-c146e785848b | GCR-0041150 | hold | L-04 | 2025-10-30T13:02:08Z | CONFIRMED | v1 | 36 |   |   |   |   |
| 842648ff-46cb-4196-80e7-3c3f4a7a8a1d | GCR-0041147 | hold | L-03 | 2025-11-04T17:59:56Z | CONFIRMED | v1 | 160 |   |   |   |   |
| d884a13a-0c51-46bf-84c3-a285447e8527 | GCR-0041163 | cancel | H-226 | 2025-11-06T14:11:32Z | CONFIRMED | v1 | 105 |   |   |   |   |
| ac7b7f58-54bf-4b85-ab65-57d00a97e273 | GCR-0041188 | hold | L-03 | 2025-11-07T18:52:38Z | CONFIRMED | v1 | 120 |   |   |   |   |
| 1fe9db4d-2326-4306-bb33-4496410fa640 | GCR-0041168 | transfer | H-240 | 2025-11-11T16:28:12Z | CONFIRMED | v1 | 800 |   |   |   |   |
| 4c1f0b56-a4a1-4f09-9096-ebf832bbcf60 | GCR-0041184 | hold | L-03 | 2025-11-11T17:19:49Z | CONFIRMED | v1 | 36 |   |   |   |   |

… (42 more rows in the original file)

**Table: holds** (25 rows)

| id | hold\_id | receipt\_no | lender\_id | loan\_ref | units | placed\_at | updated\_at |
|---|---|---|---|---|---|---|---|
| 1 | 1 | GCR-0041134 | L-04 | TCF/25/0323 | 47 | 2025-10-14T17:24:45Z | 2026-01-13T13:41:45Z |
| 2 | 2 | GCR-0041135 | L-03 | FPB-70253 | 0 | 2025-12-02T19:25:05Z | 2026-01-13T15:12:00Z |
| 3 | 3 | GCR-0041143 | L-03 | FPB-70231 | 48 | 2025-10-17T12:54:55Z | 2026-01-13T16:04:45Z |
| 4 | 4 | GCR-0041147 | L-03 | FPB-70244 | 160 | 2025-11-04T18:00:05Z | 2026-01-13T00:04:20Z |
| 5 | 5 | GCR-0041150 | L-04 | TCF/25/0350 | 36 | 2025-10-30T13:02:15Z | 2026-01-13T00:04:20Z |
| 6 | 6 | GCR-0041154 | L-04 | TCF/25/0337 | 400 | 2025-10-27T17:03:50Z | 2026-01-13T00:04:20Z |
| 7 | 7 | GCR-0041158 | L-03 | FPB-70258 | 35 | 2025-12-09T21:06:15Z | 2026-01-13T00:04:20Z |
| 8 | 8 | GCR-0041166 | L-03 | FPB-70263 | 40 | 2025-12-31T13:49:55Z | 2026-01-13T00:04:30Z |
| 9 | 10 | GCR-0041170 | L-01 | HFC-25-4431 | 800 | 2025-12-03T21:51:00Z | 2026-01-13T00:04:30Z |
| 10 | 11 | GCR-0041174 | L-01 | HFC-25-4460 | 1950 | 2026-01-09T14:29:40Z | 2026-01-13T00:04:30Z |
| 11 | 12 | GCR-0041184 | L-03 | FPB-70251 | 36 | 2025-11-11T17:19:55Z | 2026-01-13T00:04:40Z |
| 12 | 13 | GCR-0041188 | L-04 | TCF/25/0397 | 120 | 2025-12-15T14:31:30Z | 2026-01-13T00:04:40Z |
| 13 | 14 | GCR-0041195 | L-04 | TCF/25/0369 | 120 | 2025-11-26T14:52:50Z | 2026-01-13T00:04:40Z |
| 14 | 15 | GCR-0041197 | L-04 | TCF/25/0352 | 70 | 2025-11-18T18:42:30Z | 2026-01-13T00:04:50Z |
| 15 | 16 | GCR-0041204 | L-04 | TCF/25/0381 | 160 | 2025-12-03T15:01:20Z | 2026-01-13T00:04:50Z |

… (10 more rows in the original file)

**Table: releases** (24 rows)

| receipt\_no | release\_seq | order\_ref | units | net\_centi\_lb | released\_by | released\_at |
|---|---|---|---|---|---|---|
| GCR-0041133 | 1 | SO-8838 | 24 | 1119075 | H-131 | 2026-01-13T13:18:40Z |
| GCR-0041202 | 1 | BKG-8845R | 220 | 726733 | H-215 | 2026-01-13T13:30:25Z |
| GCR-0041133 | 2 | SO-8850 | 11 | 512909 | H-131 | 2026-01-13T13:34:40Z |
| GCR-0041134 | 1 | SO-8856 | 11 | 464294 | H-226 | 2026-01-13T13:48:25Z |
| GCR-0041138 | 1 | SO-8858 | 7 | 297353 | H-226 | 2026-01-13T13:53:35Z |
| GCR-0041133 | 3 | SO-8859 | 61 | 2844316 | H-131 | 2026-01-13T14:09:40Z |
| GCR-0041202 | 2 | BKG-8866R | 130 | 429433 | H-215 | 2026-01-13T14:19:05Z |
| GCR-0041202 | 3 | BKG-8872R | 75 | 247750 | H-215 | 2026-01-13T14:19:05Z |
| GCR-0041161 | 1 | SO-8879 | 13 | 608671 | H-207 | 2026-01-13T14:35:10Z |
| GCR-0041138 | 2 | SO-8883 | 9 | 382311 | H-226 | 2026-01-13T14:57:25Z |
| GCR-0041179 | 1 | SO-8889 | 35 | 1492200 | H-207 | 2026-01-13T15:03:00Z |
| GCR-0041135 | 1 | SO-8894 | 17 | 797229 | H-204 | 2026-01-13T15:20:20Z |
| GCR-0041161 | 2 | SO-8898 | 11 | 515029 | H-207 | 2026-01-13T15:53:20Z |
| GCR-0041210 | 1 | DO8904 | 266 | 1058447 | H-240 | 2026-01-13T15:58:50Z |
| GCR-0041143 | 1 | SO-8912 | 24 | 1121875 | H-131 | 2026-01-13T16:16:50Z |

… (9 more rows in the original file)

**Table: receipts** (63 rows)

| receipt\_no | warehouse\_id | holder | commodity | lot\_no | unit\_type | units\_issued | units\_remaining | net\_centi\_lb\_issued | net\_centi\_lb\_remaining | status | issued\_at | closed\_at | updated\_at |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GCR-0041133 | W-02 | H-131 | NFC Orange Juice | BJ2510-0432 | DRUM | 96 | 0 | 4476300 | 0 | CLOSED | 2025-10-06T18:31:05Z | 2026-01-13T14:09:40Z | 2026-01-13T14:09:40Z |
| GCR-0041134 | W-05 | H-226 | Frozen Strawberries | PC2510-0631 | DRUM | 70 | 54 | 2954600 | 2279263 | PARTIAL | 2025-10-08T20:21:05Z |   | 2026-01-13T16:49:25Z |
| GCR-0041135 | W-02 | H-204 | NFC Orange Juice | BJ2510-0434 | DRUM | 48 | 31 | 2251000 | 1453771 | PARTIAL | 2025-10-09T16:55:25Z |   | 2026-01-13T15:32:10Z |
| GCR-0041138 | W-05 | H-226 | Frozen Strawberries | PC2510-0637 | DRUM | 105 | 89 | 4460300 | 3780636 | PARTIAL | 2025-10-13T13:37:55Z |   | 2026-01-13T14:57:25Z |
| GCR-0041140 | W-01 | H-262 | Frozen Leg Quarters | CW2510-0707 | CTN | 1950 | 0 | 6444200 | 0 | CLOSED | 2025-10-14T12:41:05Z | 2025-11-14T19:03:55Z | 2025-11-14T19:03:55Z |
| GCR-0041143 | W-02 | H-131 | NFC Orange Juice | BJ2510-0440 | DRUM | 96 | 69 | 4487500 | 3225391 | PARTIAL | 2025-10-15T15:54:10Z |   | 2026-01-13T17:42:05Z |
| GCR-0041147 | W-02 | H-251 | FCOJ 65 Brix | BJ2510-0448 | DRUM | 160 | 160 | 9184200 | 9184200 | OPEN | 2025-10-16T19:13:45Z |   | 2026-01-13T00:04:20Z |
| GCR-0041150 | W-01 | H-204 | Grapefruit Conc 58 Brix | CW2510-0715 | DRUM | 36 | 36 | 1987300 | 1987300 | OPEN | 2025-10-20T14:23:50Z |   | 2026-01-13T00:04:20Z |
| GCR-0041152 | W-01 | H-251 | Grapefruit Conc 58 Brix | CW2510-0718 | DRUM | 60 | 0 | 3315300 | 0 | CLOSED | 2025-10-20T20:17:15Z | 2025-12-30T19:06:20Z | 2025-12-30T19:06:20Z |
| GCR-0041154 | W-01 | H-240 | Shrimp HLSO 16/20 | CW2510-0726 | CTN | 400 | 400 | 1593600 | 1593600 | OPEN | 2025-10-21T14:46:10Z |   | 2026-01-13T00:04:20Z |
| GCR-0041158 | W-05 | H-226 | Frozen Strawberries | PC2510-0645 | DRUM | 35 | 35 | 1492500 | 1492500 | OPEN | 2025-10-22T20:20:15Z |   | 2026-01-13T00:04:20Z |
| GCR-0041161 | W-02 | H-131 | NFC Orange Juice | BJ2510-0451 | DRUM | 48 | 13 | 2247400 | 608671 | PARTIAL | 2025-10-23T17:06:15Z |   | 2026-01-13T17:30:55Z |
| GCR-0041163 | W-05 | H-226 | Frozen Strawberries | PC2510-0648 | DRUM | 105 | 0 | 4472900 | 0 | CLOSED | 2025-10-23T17:29:45Z | 2025-11-06T14:11:35Z | 2025-11-06T14:11:35Z |
| GCR-0041166 | W-01 | H-251 | FCOJ 65 Brix | CW2510-0731 | DRUM | 40 | 40 | 2279400 | 2279400 | OPEN | 2025-10-27T17:15:30Z |   | 2026-01-13T00:04:30Z |
| GCR-0041168 | W-04 | H-207 | Shrimp HLSO 16/20 | PR2510-0516 | CTN | 800 | 0 | 3193200 | 0 | CLOSED | 2025-10-28T13:21:15Z | 2025-12-05T21:07:40Z | 2025-12-05T21:07:40Z |

… (48 more rows in the original file)
