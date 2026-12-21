# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DA-04\_Quarterly\_Fixity\_Audit.docx

[Open the file](inputs/DA-04_Quarterly_Fixity_Audit.docx) · Word document, 39 KB

Garnet Range Power Company, Corporate Archives. Revision 5, effective January 5, 2026. Owner: Joyce Simpson, Corporate Archives Manager.

#### 1. Copies

| **Copy** | **Where**                                                     | **Root**                  | **Checked**                      |
|----------|---------------------------------------------------------------|---------------------------|----------------------------------|
| A        | Missoula, working copy                                        | \\mso-arch01\digarch\\    | Every quarter                    |
| B        | Butte, replica of Copy A                                      | /srv/digarch-replica/     | Every quarter, the night after A |
| C        | LTO tape, offline. Written each June and December from Copy A | digarch/ on the named set | Manifest verified when written   |

Copy B is updated from Copy A on Sunday nights. The register path is the part after the root.

#### 2. Post the changes first

Bring the register up to date from the change log before comparing any scan. Register values for new files come from the DROID export, which is run in the ingest workspace before files go to storage.

| **Log action** | **Register**                                                                                                                        | **Event type**  |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| INGEST         | New AIP row. New object rows, Active.                                                                                               | ingestion       |
| REPLACE        | New object row with the new checksum. Old row kept and set to Superseded. Each row points to the other (supersedes, superseded by). | modification    |
| MIGRATE        | New object row, "derived from" the original. Original stays Active and is marked "source of".                                       | migration       |
| RELOCATE       | Path changed on the existing row. Object ID and checksum stay.                                                                      | filename change |
| WITHDRAW       | Row kept and set to Withdrawn.                                                                                                      | deaccession     |
| RESTORE        | No change to object rows. The audit shows whether it worked.                                                                        | recovery        |

- New object IDs run on from the last one used, in change-log order and then path order.

- ingest_date for a new row is the date of the change. Put the change number in notes on every row the change touches.

- One event per log entry per AIP, dated as in the log.

- format_level comes from the Formats sheet. Use R when DROID gives no PUID, when it flags an extension mismatch, or when the PUID is not in Formats. Add a PUID that is not in Formats to that sheet at level R.

#### 3. Compare

Test each copy on its own against the registered SHA-256. The two copies agreeing with each other proves nothing. The registered checksum and size are never edited.

#### 4. Results

Every Active object gets one result for each copy:

| **Result** | **Meaning**                                                                                                   |
|------------|---------------------------------------------------------------------------------------------------------------|
| PASS       | File is at its registered path and the checksum matches.                                                      |
| FAIL       | File is at its registered path and the checksum does not match.                                               |
| MISPLACED  | Not at its registered path, but the same checksum is found on that copy at a path the register does not know. |
| MISSING    | Not at its registered path and not found elsewhere on that copy.                                              |
| PENDING    | Copy B only. Object was added after the last completed replication and is not there yet.                      |

Superseded and Withdrawn rows are set to N/A, or to RESIDUAL where a withdrawn file is still on that copy. Their dates are left as they were. For Active rows, enter the scan date as the checked date. Leave it blank for PENDING. last_clean_date moves to the Copy B scan date only when both copies PASS.

Files found at a path that is not an Active registered path and that are not MISPLACED objects are classed in this order:

| **Class**    | **Meaning**                                                                | **Request action** |
|--------------|----------------------------------------------------------------------------|--------------------|
| Residual     | At the old path of an object that was relocated or withdrawn.              | DELETE             |
| Stray        | Same checksum as an Active object that passes on that copy. An extra copy. | DELETE             |
| System       | Thumbs.db, .DS_Store, desktop.ini, and Office owner files (\~\$).           | DELETE             |
| Unregistered | Anything else. Not registered until it is accessioned.                     | QUARANTINE         |

#### 5. Storage request

- RESTORE for FAIL and MISSING. Read from the other disk copy if it passes there. If it does not, read from tape if the tape manifest shows the registered checksum. If neither does, no request line: the originating department has to resupply.

- MOVE for MISPLACED, back to the registered path.

- DELETE only where the object it duplicates passes at its registered path. System files are exempt from that test.

- QUARANTINE goes to the quarantine folder at the root of the same copy: \\mso-arch01\digarch\\quarantine\\ or /srv/digarch-replica/\_quarantine/. Keep the path below it.

- Order the lines RESTORE, MOVE, DELETE, QUARANTINE, then by copy and path. Paths are written in full, as the host writes them. Tape paths are written as set name, colon, path in the manifest.

#### 6. Events and open items

- One fixity check event per AIP per copy, dated with the scan. Outcome is pass when every object tested passes. PENDING objects are not tested.

- One more fixity check event for each object that is FAIL, MISSING or MISPLACED, for each copy.

- One open item per AIP for each kind of problem: FAIL, MISSING, MISPLACED, unregistered file, and each cause of level R. A file outside any AIP gets its own item. If an object already has an open item for the same problem, carry that item on.

- Close an item only on evidence in this audit. Date new and closed items with the Copy B scan date. DELETE lines need no item. They are checked at the next audit.

#### 7. Close the quarter

Update objects_active, bytes_active, last_audit and audit_result on AIPs. An AIP is Exceptions if any Active object is FAIL, MISSING or MISPLACED on either copy, Pending if the only results short of PASS are PENDING, and otherwise Clean. Add the Audits row last. Save the register under the new quarter. The old file is kept as it was.

## DA\_Register\_2026Q3.xlsx

[Open the file](inputs/DA_Register_2026Q3.xlsx) · Excel workbook, 171 KB

**Sheet: Objects**

| object\_id | aip\_id | file\_path | size\_bytes | sha256 | puid | format\_name | format\_version | format\_level | ingest\_date | object\_status | relationship | related\_object\_id | copy\_a\_status | copy\_a\_checked | copy\_b\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DA-000001 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1997\_02.doc | 54072 | 4b575ed218d723b86958512fd9589d2767a752392d84dfba3d57600f3b950bec | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000002 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1997\_05.doc | 49777 | 243085406b640f56a08f886e146795aaea9756a26f19d5daac0fd3b20914d11b | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000003 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1997\_09.doc | 266336 | 77ea01a378720b66cce54cb3326bda9a3a66c0db897619e13ccefaa84c5d54c8 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000004 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1998\_02.doc | 254320 | df6ceeb66195dbd4d88e23fbd23eda7fbf4e3ab77e4677bb2886b5208e9396c4 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000005 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1998\_05.doc | 174865 | 9d006ed18f5d842b6fdb4c17d8a79756bdcb3cf93813b465b0cfff58cd2cdc9b | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000006 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1998\_09.doc | 58869 | 99deeed764385869b756e46db3db9e5d0f5a2e705e0d2eb62e21776d72b52e3d | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000007 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1999\_02.doc | 223597 | e744f1619af66a53088900b547b1fbeb37974372c8a80df5db45ecffd57cf0d9 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000008 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1999\_05.doc | 117956 | efa5bfcddd2616e83ccc7a2aada1242bef115c232728d25fa3cc3b973606ae5c | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000009 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_1999\_09.doc | 182542 | d416663c33b250d98981dc47f2ceaed84902a0798f41be21c63cb37ee125ca6a | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000010 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_2000\_02.doc | 221008 | e9c948b6351b53eb584950b2237a42e93b73db002d8870ab7fcb492b91a3ed09 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000011 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_2000\_05.doc | 145075 | 6901f015eea51bf717e5e59c783149986cb32622bdb11025840e8f08c35f1bb9 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000012 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_2000\_09.doc | 94445 | 68f7658914fc0b988e02e5fd78d256b97ecbab09da3e765804080a3c44162123 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000013 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_2001\_02.doc | 128716 | 31d4fa86ffaf655a6bd2a095424a3f9cf937eb9a864c58371fac8be021754fa2 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000014 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_2001\_05.doc | 77359 | df445ca823665684c35cc2057003402f244f12b861aed66a7274de65e26b2150 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000015 | DA-2009-001 | DA-2009-001/objects/minutes/word/BD\_2001\_09.doc | 252020 | 524e628228e96c14bf049baef5d7f98db2476b666b1a9393ab91214f3b3ad565 | fmt/40 | Microsoft Word Document | 97-2003 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000016 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD8902.wpd | 17231 | b1309b7ffe004c65054f3eaac6ff01aba7854596c838e9f4fb6f2996ce2e52b9 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000017 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD8905.wpd | 38721 | d3b8cd192e6faaea912d8c6fe478606691fad34649e81de414ae1a123e2bcf40 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000018 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD8909.wpd | 48152 | 7ba6cea2651602a242271db98a91ca5349dba64c2e98d6f01687eaa487f36f95 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000019 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9002.wpd | 20356 | c0b9700645f273fe26dc2a52837bb4d2df8b7ba684fcf0847e995cb0053ed970 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000020 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9005.wpd | 59669 | e13d260e004b2ebb3c009a456e15e2f446fb0389e733aae9b74deeea9b7e501c | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000021 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9009.wpd | 51174 | 43a8a99db09d889b461a6b331e7e7fb5bd7f4c1421c928cb130da66ff1f8266a | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000022 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9102.wpd | 49712 | 2297e82ee71ffd394f8be71fa3ea5954f2865206d5f1fef2944b770ee63564a8 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000023 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9105.wpd | 50729 | c6af78a107a070daf81b460ac0e88259ff76cb84a9e272f00aee01558f3a748f | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000024 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9109.wpd | 52765 | 8d806e3c9171e9f8386f892c8f3e6acfed02e9ca8ac4014c48f9e2789cb77761 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000025 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9202.wpd | 23427 | f45fd0587d175eff0d60805ced9ed5695bc80637689eafcae17df2132a89e527 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000026 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9205.wpd | 16769 | 1e1181445cf11702a3df10425d4b38a39d86159af65e6a15d855393197e94aa0 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000027 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9209.wpd | 53081 | 0fd4e3da9a875ad0cd8b5598c134ec4111e8b81fbb9ecf1873dd5692ec632b0f | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000028 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9302.wpd | 38223 | 5159e961a559d051a4e3ae3e66551a48ac0f0c196ab0ed1edbf8d342d51d0b33 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000029 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9305.wpd | 26756 | 03c2ee7617f9f696e00b66e66b13d39c205e2ad1b7dbe71548c6327c5bf51067 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000030 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9309.wpd | 49758 | cab7e0a2a3c44fa152a074144f20815f78518fdbd299b096a590108bd2c9ce97 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000031 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9402.wpd | 50643 | 5c81b6cce744300660a19042b063a1f04b4391b1962787578793d47c8d62291c | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000032 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9405.wpd | 10474 | cb809d5c27a8fb3b0bcb1b7b35d9d120a619b91ede03405000691608d521ea3b | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000033 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9409.wpd | 9244 | 25e98a3cdff7ca64c5612c8801595fab6fa90a38cf26929f00ddfacdc561567c | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000034 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9502.wpd | 57327 | 7dd4e074113a4dede76ceba2e5c740664a30c87e6169377efaa2a5adb9bca81b | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000035 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9505.wpd | 63529 | c44f5746510182cb15017f4a8aae8260e0426485a1449f9b85f4a247063aad54 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000036 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9509.wpd | 59761 | ab86c6e36bc622fce88b391d872956bbb859e1ad62108aa04d8f5cd9b3fca5f7 | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000037 | DA-2009-001 | DA-2009-001/objects/minutes/wp/BD9602.wpd | 40499 | 2bcc963b1d64a2c4a0d665bf0e8aaf3fcb324ea54618d233eab90b98df9c5ecc | x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | 2009-04-21 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000038 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1912.pdf | 12551170 | f0f633394cbe0105a40caf08e21ee8660c4220b4f8e04fe543aba788eceb6435 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000039 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1913.pdf | 23513029 | a9bbda4d2eedb6e51782d2b80fea34f02e2c201f2c5fb924a7516ea9c67e3297 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000040 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1914.pdf | 16292296 | a22ce17d0b11edd28a263abecc00c2e03dfb07409cfec426ab64308eea5793c1 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000041 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1915.pdf | 16617642 | 5a6a193a6b24c8f355c8ca9a1b715aae9dce63a3bf33aa86a664e022ad39d45e | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000042 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1916.pdf | 19340657 | 935f17ec5b78d93ba125c0b346daddf5e39921c396f5ec4649edbee7621218c5 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000043 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1917.pdf | 18988376 | b16f929bbc06e2dfdd2ec96afb10e89fd83c96eeefcbff652b369bd870d1e7e8 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000044 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1919.pdf | 23093051 | 063ad57e2a03db31226506a26e1d20d2a3a4b9887bfc268dd1ce38e3a94ea73c | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000045 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1920.pdf | 12829831 | 185ce9b4c163d87c2b7d5ff54001051f0d24ab3b9e492f3e4f0baec4522f4563 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000046 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1921.pdf | 4974161 | 5e52b7e6979059175b0d9ed99ea3adeb56b10d4b3418114f2fc6bc7e013ae6cd | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000047 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1922.pdf | 12886933 | 0ee45e0db28896f94b847a54b6bd5dd9a33b531fceb9b5a059497ebe88ac7a46 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000048 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1923.pdf | 10494095 | a53adfbbe86616e273b7a80d24c2d55702a0d8f97241331ba9ac28113a368c68 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000049 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1924.pdf | 1671962 | 6416e40f23e2600e77d02a3d0ef990908015d2f172a900cd244934f35b93a214 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000050 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1925.pdf | 14205075 | f9010be013a3c418426bc2969b86a69a39508ac9e9c178b864da585695e2512b | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000051 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1926.pdf | 18179990 | 5a761f51b1e1b461ecdbb2e588bc0c7dabd925d0d4057e3a7d47962032fcd7ee | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000052 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1927.pdf | 13632310 | 505b21b39f00f8ca94c5d54a8cc95e18a9169013d1c77c6437389ffa7d47a9be | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000053 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1928.pdf | 622782 | cd79148c3ded3c95689e40fa69aca46c396da2105a1779b0325e4581bdccdeae | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000054 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1929.pdf | 8686163 | 92050b0252deb05966fd0bcf1835d098e4f6cf7dbd7bfb6527bd0e277df569ac | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000055 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1930.pdf | 23393349 | 133c602757dacdefb34a87fd18675c35ee920bec0489a4f7163168471026feb8 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000056 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1931.pdf | 394723 | 026209a9f8c4c4e54eb300db0820143710110daac619096ff1a417197746b4c0 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000057 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1932.pdf | 12501389 | c12f2ba0a514e0954ca1e808a2f07918de45b5f988302921f08ed788560a7454 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000058 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1934.pdf | 19987142 | 5f8d80c4f1b97cd26cc0bf6f7014e13945e0474018c3b8e554684b74ca0fabc0 | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |
| DA-000059 | DA-2009-003 | DA-2009-003/objects/reports/AR\_1935.pdf | 14715976 | ad88b8cdd1c0ebfe4885de58b1c6072d08d4980472011391970d69165f6afeed | fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | 2009-11-03 | Active |   |   | PASS | 2026-08-04 | PASS |

… (1,099 more rows and more columns in the original file)

**Sheet: AIPs**

| aip\_id | title | originating\_dept | dept\_contact | accession\_no | ingest\_date | objects\_active | bytes\_active | last\_audit | audit\_result |
|---|---|---|---|---|---|---|---|---|---|
| DA-2009-001 | Board of Directors minutes and secretary's files, 1989-2001 | Corporate Secretary | H. Mason | 2009-006 | 2009-04-21 | 37 | 3188957 | 2026Q3 | Clean |
| DA-2009-003 | Annual reports to shareholders, 1912-2008 | Corporate Secretary | H. Mason | 2009-014 | 2009-11-03 | 94 | 1181989711 | 2026Q3 | Clean |
| DA-2010-002 | Cinnabar Dam construction photographs, 1926-1929 | Hydro Engineering | N. Edwards | 1974-031 | 2010-06-15 | 86 | 5467250893 | 2026Q3 | Clean |
| DA-2011-001 | Right-of-way easement register scans, 1909-1958 | Land Services | Land Services desk | 1988-012 | 2011-03-08 | 88 | 5456512340 | 2026Q3 | Clean |
| DA-2012-004 | Transmission line plan and profile sheets, 69 kV and 100 kV | Transmission Engineering | N. Edwards | 1996-040 | 2012-09-18 | 61 | 4255500824 | 2026Q3 | Clean |
| DA-2013-005 | Substation one-line and general arrangement drawings | Transmission Engineering | N. Edwards | 1996-041 | 2013-05-14 | 45 | 3054177189 | 2026Q3 | Clean |
| DA-2014-003 | The Live Wire (employee magazine), 1947-1982 | Corporate Communications | C. Cruz | 2001-009 | 2014-10-07 | 72 | 862459606 | 2026Q3 | Exceptions |
| DA-2015-002 | Line crew and construction photographs, 1931-1967 | Line Operations | Line Operations desk | 2015-003 | 2015-07-28 | 63 | 4062360813 | 2026Q3 | Clean |
| DA-2016-004 | Petty Rapids powerhouse drawings, 1938-1962 | Hydro Engineering | N. Edwards | 1979-022 | 2016-02-23 | 46 | 2640755985 | 2026Q3 | Clean |
| DA-2017-001 | Safety and training films, transfers from 16 mm | Safety and Training | Safety and Training desk | 2016-018 | 2017-08-09 | 10 | 9574310453 | 2026Q3 | Clean |
| DA-2018-002 | Retiree oral histories, first series | Corporate Archives | J. Simpson | 2018-001 | 2018-11-13 | 42 | 27496559324 | 2026Q3 | Exceptions |
| DA-2019-002 | Centennial project event photographs, 2012 | Corporate Communications | C. Cruz | 2019-004 | 2019-04-30 | 75 | 413919078 | 2026Q3 | Clean |
| DA-2020-001 | Cinnabar Project license application, as filed | Hydro Compliance | S. Fuller | 2020-002 | 2020-03-10 | 31 | 349938747 | 2026Q3 | Clean |
| DA-2021-003 | Cinnabar Dam instrumentation data, 1984-2020 | Dam Safety | R. Castillo | 2021-005 | 2021-06-22 | 37 | 32489484 | 2026Q3 | Clean |
| DA-2022-001 | Distribution standards CAD drawings, 2003-2009 | Distribution Engineering | N. Edwards | 2021-013 | 2022-01-18 | 58 | 116516988 | 2026Q3 | Clean |
| DA-2022-004 | General rate case exhibits, 1998-2016 | Regulatory Affairs | Regulatory Affairs desk | 2022-007 | 2022-10-04 | 48 | 554783817 | 2026Q3 | Clean |
| DA-2023-002 | Municipal franchise ordinances and agreements | Legal | A. Armstrong | 2023-001 | 2023-05-16 | 24 | 309994935 | 2026Q3 | Clean |
| DA-2024-001 | Wildfire mitigation plans and patrol records, 2018-2023 | Line Operations | Line Operations desk | 2024-002 | 2024-02-27 | 30 | 108947916 | 2026Q3 | Clean |
| DA-2024-003 | Water rights stipulations and settlement agreements | Legal | A. Armstrong | 2024-009 | 2024-09-24 | 31 | 369371118 | 2026Q3 | Clean |
| DA-2025-001 | Cinnabar Dam independent consultant inspection, 2024 | Dam Safety | R. Castillo | 2025-001 | 2025-03-04 | 44 | 233223083 | 2026Q3 | Clean |
| DA-2025-004 | Corporate newsletters, born digital, 2009-2024 | Corporate Communications | C. Cruz | 2025-006 | 2025-10-14 | 64 | 822837914 | 2026Q3 | Clean |
| DA-2026-002 | Board packets, 2022-2025 | Corporate Secretary | H. Mason | 2026-001 | 2026-02-24 | 20 | 280123210 | 2026Q3 | Clean |
| DA-2026-005 | Photographs of W. Teague, lineman, 1952-1984 (gift) | Corporate Archives | J. Simpson | 2026-003 | 2026-04-28 | 37 | 2222342577 | 2026Q3 | Clean |
| DA-2026-007 | Cinnabar relicensing community meetings, 2025 | External Affairs | C. Cruz | 2026-006 | 2026-07-14 | 12 | 2805322058 | 2026Q3 | Clean |

**Sheet: Events**

| event\_id | event\_date | event\_type | aip\_id | object\_id | outcome | detail | agent |
|---|---|---|---|---|---|---|---|
| EV-04821 | 2026-02-03 | fixity check | DA-2009-001 |   | pass | 2026Q1 Copy A: 37 of 37 objects pass | E. Rahman |
| EV-04822 | 2026-02-03 | fixity check | DA-2009-003 |   | pass | 2026Q1 Copy A: 94 of 94 objects pass | E. Rahman |
| EV-04823 | 2026-02-03 | fixity check | DA-2010-002 |   | pass | 2026Q1 Copy A: 86 of 86 objects pass | E. Rahman |
| EV-04824 | 2026-02-03 | fixity check | DA-2011-001 |   | pass | 2026Q1 Copy A: 88 of 88 objects pass | E. Rahman |
| EV-04825 | 2026-02-03 | fixity check | DA-2012-004 |   | pass | 2026Q1 Copy A: 61 of 61 objects pass | E. Rahman |
| EV-04826 | 2026-02-03 | fixity check | DA-2013-005 |   | pass | 2026Q1 Copy A: 45 of 45 objects pass | E. Rahman |
| EV-04827 | 2026-02-03 | fixity check | DA-2014-003 |   | pass | 2026Q1 Copy A: 72 of 72 objects pass | E. Rahman |
| EV-04828 | 2026-02-03 | fixity check | DA-2015-002 |   | pass | 2026Q1 Copy A: 63 of 63 objects pass | E. Rahman |
| EV-04829 | 2026-02-03 | fixity check | DA-2016-004 |   | pass | 2026Q1 Copy A: 46 of 46 objects pass | E. Rahman |
| EV-04830 | 2026-02-03 | fixity check | DA-2017-001 |   | pass | 2026Q1 Copy A: 10 of 10 objects pass | E. Rahman |
| EV-04831 | 2026-02-03 | fixity check | DA-2018-002 |   | pass | 2026Q1 Copy A: 42 of 42 objects pass | E. Rahman |
| EV-04832 | 2026-02-03 | fixity check | DA-2019-002 |   | pass | 2026Q1 Copy A: 75 of 75 objects pass | E. Rahman |
| EV-04833 | 2026-02-03 | fixity check | DA-2020-001 |   | pass | 2026Q1 Copy A: 31 of 31 objects pass | E. Rahman |
| EV-04834 | 2026-02-03 | fixity check | DA-2021-003 |   | pass | 2026Q1 Copy A: 37 of 37 objects pass | E. Rahman |
| EV-04835 | 2026-02-03 | fixity check | DA-2022-001 |   | pass | 2026Q1 Copy A: 58 of 58 objects pass | E. Rahman |
| EV-04836 | 2026-02-03 | fixity check | DA-2022-004 |   | pass | 2026Q1 Copy A: 48 of 48 objects pass | E. Rahman |
| EV-04837 | 2026-02-03 | fixity check | DA-2023-002 |   | pass | 2026Q1 Copy A: 24 of 24 objects pass | E. Rahman |
| EV-04838 | 2026-02-03 | fixity check | DA-2024-001 |   | pass | 2026Q1 Copy A: 30 of 30 objects pass | E. Rahman |
| EV-04839 | 2026-02-03 | fixity check | DA-2024-003 |   | pass | 2026Q1 Copy A: 31 of 31 objects pass | E. Rahman |
| EV-04840 | 2026-02-03 | fixity check | DA-2025-001 |   | pass | 2026Q1 Copy A: 44 of 44 objects pass | E. Rahman |
| EV-04841 | 2026-02-03 | fixity check | DA-2025-004 |   | pass | 2026Q1 Copy A: 64 of 64 objects pass | E. Rahman |
| EV-04842 | 2026-02-04 | fixity check | DA-2009-001 |   | pass | 2026Q1 Copy B: 37 of 37 objects pass | E. Rahman |
| EV-04843 | 2026-02-04 | fixity check | DA-2009-003 |   | pass | 2026Q1 Copy B: 94 of 94 objects pass | E. Rahman |
| EV-04844 | 2026-02-04 | fixity check | DA-2010-002 |   | pass | 2026Q1 Copy B: 86 of 86 objects pass | E. Rahman |
| EV-04845 | 2026-02-04 | fixity check | DA-2011-001 |   | pass | 2026Q1 Copy B: 88 of 88 objects pass | E. Rahman |
| EV-04846 | 2026-02-04 | fixity check | DA-2012-004 |   | fail | 2026Q1 Copy B: 60 of 61 objects pass | E. Rahman |
| EV-04847 | 2026-02-04 | fixity check | DA-2012-004 | DA-000311 | fail | 2026Q1 Copy B: FAIL | E. Rahman |
| EV-04848 | 2026-02-04 | fixity check | DA-2013-005 |   | pass | 2026Q1 Copy B: 45 of 45 objects pass | E. Rahman |
| EV-04849 | 2026-02-04 | fixity check | DA-2014-003 |   | fail | 2026Q1 Copy B: 71 of 72 objects pass | E. Rahman |
| EV-04850 | 2026-02-04 | fixity check | DA-2014-003 | DA-000443 | fail | 2026Q1 Copy B: MISSING | E. Rahman |
| EV-04851 | 2026-02-04 | fixity check | DA-2015-002 |   | pass | 2026Q1 Copy B: 63 of 63 objects pass | E. Rahman |
| EV-04852 | 2026-02-04 | fixity check | DA-2016-004 |   | pass | 2026Q1 Copy B: 46 of 46 objects pass | E. Rahman |
| EV-04853 | 2026-02-04 | fixity check | DA-2017-001 |   | pass | 2026Q1 Copy B: 10 of 10 objects pass | E. Rahman |
| EV-04854 | 2026-02-04 | fixity check | DA-2018-002 |   | pass | 2026Q1 Copy B: 42 of 42 objects pass | E. Rahman |
| EV-04855 | 2026-02-04 | fixity check | DA-2019-002 |   | pass | 2026Q1 Copy B: 75 of 75 objects pass | E. Rahman |
| EV-04856 | 2026-02-04 | fixity check | DA-2020-001 |   | pass | 2026Q1 Copy B: 31 of 31 objects pass | E. Rahman |
| EV-04857 | 2026-02-04 | fixity check | DA-2021-003 |   | pass | 2026Q1 Copy B: 37 of 37 objects pass | E. Rahman |
| EV-04858 | 2026-02-04 | fixity check | DA-2022-001 |   | pass | 2026Q1 Copy B: 58 of 58 objects pass | E. Rahman |
| EV-04859 | 2026-02-04 | fixity check | DA-2022-004 |   | pass | 2026Q1 Copy B: 48 of 48 objects pass | E. Rahman |
| EV-04860 | 2026-02-04 | fixity check | DA-2023-002 |   | pass | 2026Q1 Copy B: 24 of 24 objects pass | E. Rahman |
| EV-04861 | 2026-02-04 | fixity check | DA-2024-001 |   | pass | 2026Q1 Copy B: 30 of 30 objects pass | E. Rahman |
| EV-04862 | 2026-02-04 | fixity check | DA-2024-003 |   | pass | 2026Q1 Copy B: 31 of 31 objects pass | E. Rahman |
| EV-04863 | 2026-02-04 | fixity check | DA-2025-001 |   | pass | 2026Q1 Copy B: 44 of 44 objects pass | E. Rahman |
| EV-04864 | 2026-02-04 | fixity check | DA-2025-004 |   | pass | 2026Q1 Copy B: 64 of 64 objects pass | E. Rahman |
| EV-04865 | 2026-02-17 | recovery | DA-2012-004 |   | success | CL-2026-004: RR-2026-01 line 1 reported complete by IT Storage | E. Rahman |
| EV-04866 | 2026-02-17 | recovery | DA-2014-003 |   | success | CL-2026-004: RR-2026-01 line 2 reported complete by IT Storage | E. Rahman |
| EV-04867 | 2026-02-24 | ingestion | DA-2026-002 |   | success | CL-2026-006: 20 objects | E. Rahman |
| EV-04868 | 2026-04-28 | ingestion | DA-2026-005 |   | success | CL-2026-015: 37 objects | E. Rahman |
| EV-04869 | 2026-05-05 | fixity check | DA-2009-001 |   | pass | 2026Q2 Copy A: 37 of 37 objects pass | E. Rahman |
| EV-04870 | 2026-05-05 | fixity check | DA-2009-003 |   | pass | 2026Q2 Copy A: 94 of 94 objects pass | E. Rahman |
| EV-04871 | 2026-05-05 | fixity check | DA-2010-002 |   | fail | 2026Q2 Copy A: 85 of 86 objects pass | E. Rahman |
| EV-04872 | 2026-05-05 | fixity check | DA-2010-002 | DA-000206 | fail | 2026Q2 Copy A: FAIL | E. Rahman |
| EV-04873 | 2026-05-05 | fixity check | DA-2011-001 |   | pass | 2026Q2 Copy A: 88 of 88 objects pass | E. Rahman |
| EV-04874 | 2026-05-05 | fixity check | DA-2012-004 |   | pass | 2026Q2 Copy A: 61 of 61 objects pass | E. Rahman |
| EV-04875 | 2026-05-05 | fixity check | DA-2013-005 |   | pass | 2026Q2 Copy A: 45 of 45 objects pass | E. Rahman |
| EV-04876 | 2026-05-05 | fixity check | DA-2014-003 |   | pass | 2026Q2 Copy A: 72 of 72 objects pass | E. Rahman |
| EV-04877 | 2026-05-05 | fixity check | DA-2015-002 |   | fail | 2026Q2 Copy A: 62 of 63 objects pass | E. Rahman |
| EV-04878 | 2026-05-05 | fixity check | DA-2015-002 | DA-000494 | fail | 2026Q2 Copy A: FAIL | E. Rahman |
| EV-04879 | 2026-05-05 | fixity check | DA-2016-004 |   | pass | 2026Q2 Copy A: 46 of 46 objects pass | E. Rahman |

… (93 more rows in the original file)

**Sheet: Open Items**

| item\_no | opened | aip\_id | object\_or\_path | issue | owner | action\_needed | status | closed | resolution |
|---|---|---|---|---|---|---|---|---|---|
| OI-2026-001 | 2026-02-04 | DA-2014-003 | /objects/1962/LiveWire\_1962\_spring.pdf | MISSING at Copy B. | IT Storage | Restore from Copy A (RR-2026-01). | Closed | 2026-05-06 | Passes at Copy B in 2026Q2. |
| OI-2026-002 | 2026-02-04 | DA-2022-004 | /objects/2016/Ex\_B-2 draft.docx | Unregistered file at both copies. | Regulatory Affairs | Confirm whether record or working draft. | Closed | 2026-03-10 | Regulatory Affairs confirmed working draft. Removed from quarantine and destroyed. |
| OI-2026-003 | 2026-02-04 | DA-2022-001 | 5 DWG files, DS-431 to DS-435 | Format not identified by DROID. | Corporate Archives | Rerun with current signature file. | Closed | 2026-04-14 | Signature file updated. All five identified as fmt/36, level set to 3. |
| OI-2026-004 | 2026-02-04 | DA-2012-004 | /objects/line\_114/T-114-06.tif | FAIL at Copy B. | IT Storage | Restore from Copy A (RR-2026-01). | Closed | 2026-05-06 | Passes at Copy B in 2026Q2. |
| OI-2026-005 | 2026-05-06 | DA-2010-002 | /objects/album\_3/CD\_3\_014.tif | FAIL at Copy A. | IT Storage | Restore from Copy B (RR-2026-02). | Closed | 2026-08-05 | Passes at Copy A in 2026Q3. |
| OI-2026-006 | 2026-05-06 | DA-2015-002 | /objects/photographs/equipment/EQ\_011.tif | FAIL at Copy A. | IT Storage | Restore from Copy B (RR-2026-02). | Closed | 2026-08-05 | Passes at Copy A in 2026Q3. |
| OI-2026-007 | 2026-05-06 | DA-2017-001 | DA-000593, DA-000594: /objects/capture/reels\_01-04.vtproj and reels\_05-07.vtproj | Two project files from the film transfer vendor have no PUID. Format level is R. | Safety and Training | Safety and Training to ask the vendor what software wrote them and whether they are needed alongside the MP4 files. | Open |   |   |
| OI-2026-008 | 2026-05-06 | DA-2009-003 | /objects/reports/AR\_1951.pdf, AR\_1952.pdf | MISSING at Copy B. | IT Storage | Restore from Copy A (RR-2026-02). | Closed | 2026-08-05 | Both pass at Copy B in 2026Q3. |
| OI-2026-009 | 2026-05-06 | DA-2024-003 | DA-000964: /objects/agreements/WR-47.pdf | PDF opens only with a password. Content cannot be rendered or migrated. | Legal (A. Armstrong) | Legal to supply an unprotected copy of WR-47. | Open |   |   |
| OI-2026-010 | 2026-07-08 | DA-2026-007 | /objects/signin/Alberton\_signin.pdf | Extension mismatch in the pre-ingest check. File was a JPEG named .pdf. | External Affairs (C. Cruz) | Supply PDF or confirm JPEG is the original. | Closed | 2026-07-13 | C. Cruz sent the PDF original. Swapped in before ingest. |
| OI-2026-011 | 2026-08-05 | DA-2014-003 | DA-000434: /objects/1958/LiveWire\_1958\_fall.pdf | FAIL at Copy A. | IT Storage | Restore from Copy B (RR-2026-03, line 1). | Open |   |   |
| OI-2026-012 | 2026-08-05 | DA-2018-002 | DA-000620: /objects/audio/OH1\_09\_b.wav | FAIL at Copy B. File is shorter than registered. | IT Storage | Restore from Copy A (RR-2026-03, line 2). | Open |   |   |

**Sheet: Audits**

| audit | copy\_a\_scan | copy\_b\_scan | objects\_active | a\_pass | a\_fail | a\_missing | a\_misplaced | b\_pass | b\_fail | b\_missing | b\_misplaced | b\_pending | residual\_files | stray\_files | unregistered\_files |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025Q1 | 2025-02-04 | 2025-02-05 | 978 | 978 | 0 | 0 | 0 | 977 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025Q2 | 2025-05-06 | 2025-05-07 | 1022 | 1022 | 0 | 0 | 0 | 1022 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025Q3 | 2025-08-05 | 2025-08-06 | 1022 | 1019 | 1 | 2 | 0 | 1022 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025Q4 | 2025-11-04 | 2025-11-05 | 1086 | 1086 | 0 | 0 | 0 | 1086 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026Q1 | 2026-02-03 | 2026-02-04 | 1086 | 1086 | 0 | 0 | 0 | 1084 | 1 | 1 | 0 | 0 | 0 | 0 | 2 |
| 2026Q2 | 2026-05-05 | 2026-05-06 | 1143 | 1141 | 2 | 0 | 0 | 1141 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026Q3 | 2026-08-04 | 2026-08-05 | 1155 | 1154 | 1 | 0 | 0 | 1154 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: Formats**

| puid | format\_name | version | level | level\_meaning |
|---|---|---|---|---|
| fmt/11 | Portable Network Graphics | 1.0 | 1 | Preferred. Keep as received. |
| fmt/141 | Waveform Audio (PCMWAVEFORMAT) |   | 1 | Preferred. Keep as received. |
| fmt/2 | Broadcast WAVE | 1 Generic | 1 | Preferred. Keep as received. |
| fmt/353 | Tagged Image File Format |   | 1 | Preferred. Keep as received. |
| fmt/354 | Acrobat PDF/A - Portable Document Format | 1b | 1 | Preferred. Keep as received. |
| fmt/43 | JPEG File Interchange Format | 1.01 | 1 | Preferred. Keep as received. |
| fmt/477 | Acrobat PDF/A - Portable Document Format | 2b | 1 | Preferred. Keep as received. |
| fmt/645 | Exchangeable Image File Format (Compressed) | 2.2.1 | 1 | Preferred. Keep as received. |
| x-fmt/111 | Plain Text File |   | 1 | Preferred. Keep as received. |
| x-fmt/18 | Comma Separated Values |   | 1 | Preferred. Keep as received. |
| x-fmt/391 | Exchangeable Image File Format (Compressed) | 2.2 | 1 | Preferred. Keep as received. |
| fmt/18 | Acrobat PDF 1.4 - Portable Document Format | 1.4 | 2 | Accepted. Keep and watch. |
| fmt/19 | Acrobat PDF 1.5 - Portable Document Format | 1.5 | 2 | Accepted. Keep and watch. |
| fmt/199 | MPEG-4 Media File |   | 2 | Accepted. Keep and watch. |
| fmt/20 | Acrobat PDF 1.6 - Portable Document Format | 1.6 | 2 | Accepted. Keep and watch. |
| fmt/214 | Microsoft Excel for Windows | 2007 onwards | 2 | Accepted. Keep and watch. |
| fmt/276 | Acrobat PDF 1.7 - Portable Document Format | 1.7 | 2 | Accepted. Keep and watch. |
| fmt/412 | Microsoft Word for Windows | 2007 onwards | 2 | Accepted. Keep and watch. |
| fmt/36 | AutoCAD Drawing | 2004-2005 | 3 | At risk. Keep original and migrate. |
| fmt/40 | Microsoft Word Document | 97-2003 | 3 | At risk. Keep original and migrate. |
| fmt/61 | Microsoft Excel 97 Workbook (xls) | 8 | 3 | At risk. Keep original and migrate. |
| x-fmt/394 | WordPerfect for MS-DOS/Windows Document | 5.1 | 3 | At risk. Keep original and migrate. |

**Sheet: Fields**

| sheet | field | meaning |
|---|---|---|
| Objects | object\_id | DA- and six digits. Never reused. |
| Objects | file\_path | Path below the storage root, forward slashes. Same for every copy. |
| Objects | size\_bytes, sha256 | Values registered at ingest. Not edited afterwards. |
| Objects | format\_level | 1, 2 or 3 from Formats. R = under review. |
| Objects | object\_status | Active, Superseded or Withdrawn. |
| Objects | relationship | supersedes / superseded by / derived from / source of. Points to related\_object\_id. |
| Objects | copy\_a\_status, copy\_b\_status | PASS, FAIL, MISSING, MISPLACED, PENDING, RESIDUAL or N/A. See DA-04 section 4. |
| Objects | copy\_c\_set | LTO set that holds the object. Blank until it is written to tape. |
| Objects | last\_clean\_date | Copy B scan date of the latest audit in which both copies passed. |
| AIPs | objects\_active, bytes\_active | Count and sum of registered size\_bytes for Active objects. |
| AIPs | audit\_result | Clean, Exceptions or Pending. |
| Events | event\_type | PREMIS event type terms. |
| Audits | a\_ and b\_ columns | Active objects by result. Each copy adds up to objects\_active. |
| Audits | residual, stray, unregistered, system | Files found, both copies together. |
| Audits | open\_items\_at\_close | Open Items with status Open when the audit closes. |

## ITS-27\_storage\_request\_form.xlsx

[Open the file](inputs/ITS-27_storage_request_form.xlsx) · Excel workbook, 6 KB

**Sheet: Request**

| IT Storage: Archive Storage Request |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Form ITS-27, rev. 3. Return to storage-requests@garnetrangepower.com |   |   |   |   |   |   |   |   |   |
| Request no. |   |   |   | Copy A scan date |   |   |   |   |   |
| Date |   |   |   | Copy B scan date |   |   |   |   |   |
| Requested by |   |   |   | Last replication |   |   |   |   |   |
| Audit |   |   |   | Total lines |   |   |   |   |   |
| Actions: RESTORE, MOVE, DELETE, QUARANTINE. One line per file per copy. Lines are run in the order given. |   |   |   |   |   |   |   |   |   |
| Source is needed for RESTORE (copy to read from), and for MOVE and QUARANTINE (where the file is now). SHA-256 and bytes are what the target must show when the line is done. For DELETE, give what the file shows now. |   |   |   |   |   |   |   |   |   |
| Line | Action | Target copy | Target path (full) | Source copy | Source path (full) | SHA-256 | Bytes | Reason / reference | IT: done (date, initials) |

## LTO-2026-06\_manifest.sha256

[Open the file](inputs/LTO-2026-06_manifest.sha256) · SHA256 file, 133 KB

```
# LTO-2026-06  barcode GRP041L8  written 2026-06-30 from copy A, verified 2026-07-01  1143 files
4b575ed218d723b86958512fd9589d2767a752392d84dfba3d57600f3b950bec *digarch/DA-2009-001/objects/minutes/word/BD_1997_02.doc
243085406b640f56a08f886e146795aaea9756a26f19d5daac0fd3b20914d11b *digarch/DA-2009-001/objects/minutes/word/BD_1997_05.doc
77ea01a378720b66cce54cb3326bda9a3a66c0db897619e13ccefaa84c5d54c8 *digarch/DA-2009-001/objects/minutes/word/BD_1997_09.doc
df6ceeb66195dbd4d88e23fbd23eda7fbf4e3ab77e4677bb2886b5208e9396c4 *digarch/DA-2009-001/objects/minutes/word/BD_1998_02.doc
9d006ed18f5d842b6fdb4c17d8a79756bdcb3cf93813b465b0cfff58cd2cdc9b *digarch/DA-2009-001/objects/minutes/word/BD_1998_05.doc
99deeed764385869b756e46db3db9e5d0f5a2e705e0d2eb62e21776d72b52e3d *digarch/DA-2009-001/objects/minutes/word/BD_1998_09.doc
e744f1619af66a53088900b547b1fbeb37974372c8a80df5db45ecffd57cf0d9 *digarch/DA-2009-001/objects/minutes/word/BD_1999_02.doc
efa5bfcddd2616e83ccc7a2aada1242bef115c232728d25fa3cc3b973606ae5c *digarch/DA-2009-001/objects/minutes/word/BD_1999_05.doc
d416663c33b250d98981dc47f2ceaed84902a0798f41be21c63cb37ee125ca6a *digarch/DA-2009-001/objects/minutes/word/BD_1999_09.doc
e9c948b6351b53eb584950b2237a42e93b73db002d8870ab7fcb492b91a3ed09 *digarch/DA-2009-001/objects/minutes/word/BD_2000_02.doc
6901f015eea51bf717e5e59c783149986cb32622bdb11025840e8f08c35f1bb9 *digarch/DA-2009-001/objects/minutes/word/BD_2000_05.doc
68f7658914fc0b988e02e5fd78d256b97ecbab09da3e765804080a3c44162123 *digarch/DA-2009-001/objects/minutes/word/BD_2000_09.doc
31d4fa86ffaf655a6bd2a095424a3f9cf937eb9a864c58371fac8be021754fa2 *digarch/DA-2009-001/objects/minutes/word/BD_2001_02.doc
df445ca823665684c35cc2057003402f244f12b861aed66a7274de65e26b2150 *digarch/DA-2009-001/objects/minutes/word/BD_2001_05.doc
524e628228e96c14bf049baef5d7f98db2476b666b1a9393ab91214f3b3ad565 *digarch/DA-2009-001/objects/minutes/word/BD_2001_09.doc
b1309b7ffe004c65054f3eaac6ff01aba7854596c838e9f4fb6f2996ce2e52b9 *digarch/DA-2009-001/objects/minutes/wp/BD8902.wpd
d3b8cd192e6faaea912d8c6fe478606691fad34649e81de414ae1a123e2bcf40 *digarch/DA-2009-001/objects/minutes/wp/BD8905.wpd
7ba6cea2651602a242271db98a91ca5349dba64c2e98d6f01687eaa487f36f95 *digarch/DA-2009-001/objects/minutes/wp/BD8909.wpd
c0b9700645f273fe26dc2a52837bb4d2df8b7ba684fcf0847e995cb0053ed970 *digarch/DA-2009-001/objects/minutes/wp/BD9002.wpd
e13d260e004b2ebb3c009a456e15e2f446fb0389e733aae9b74deeea9b7e501c *digarch/DA-2009-001/objects/minutes/wp/BD9005.wpd
43a8a99db09d889b461a6b331e7e7fb5bd7f4c1421c928cb130da66ff1f8266a *digarch/DA-2009-001/objects/minutes/wp/BD9009.wpd
2297e82ee71ffd394f8be71fa3ea5954f2865206d5f1fef2944b770ee63564a8 *digarch/DA-2009-001/objects/minutes/wp/BD9102.wpd
c6af78a107a070daf81b460ac0e88259ff76cb84a9e272f00aee01558f3a748f *digarch/DA-2009-001/objects/minutes/wp/BD9105.wpd
8d806e3c9171e9f8386f892c8f3e6acfed02e9ca8ac4014c48f9e2789cb77761 *digarch/DA-2009-001/objects/minutes/wp/BD9109.wpd
f45fd0587d175eff0d60805ced9ed5695bc80637689eafcae17df2132a89e527 *digarch/DA-2009-001/objects/minutes/wp/BD9202.wpd
1e1181445cf11702a3df10425d4b38a39d86159af65e6a15d855393197e94aa0 *digarch/DA-2009-001/objects/minutes/wp/BD9205.wpd
0fd4e3da9a875ad0cd8b5598c134ec4111e8b81fbb9ecf1873dd5692ec632b0f *digarch/DA-2009-001/objects/minutes/wp/BD9209.wpd
5159e961a559d051a4e3ae3e66551a48ac0f0c196ab0ed1edbf8d342d51d0b33 *digarch/DA-2009-001/objects/minutes/wp/BD9302.wpd
03c2ee7617f9f696e00b66e66b13d39c205e2ad1b7dbe71548c6327c5bf51067 *digarch/DA-2009-001/objects/minutes/wp/BD9305.wpd
cab7e0a2a3c44fa152a074144f20815f78518fdbd299b096a590108bd2c9ce97 *digarch/DA-2009-001/objects/minutes/wp/BD9309.wpd
5c81b6cce744300660a19042b063a1f04b4391b1962787578793d47c8d62291c *digarch/DA-2009-001/objects/minutes/wp/BD9402.wpd
cb809d5c27a8fb3b0bcb1b7b35d9d120a619b91ede03405000691608d521ea3b *digarch/DA-2009-001/objects/minutes/wp/BD9405.wpd
25e98a3cdff7ca64c5612c8801595fab6fa90a38cf26929f00ddfacdc561567c *digarch/DA-2009-001/objects/minutes/wp/BD9409.wpd
7dd4e074113a4dede76ceba2e5c740664a30c87e6169377efaa2a5adb9bca81b *digarch/DA-2009-001/objects/minutes/wp/BD9502.wpd
c44f5746510182cb15017f4a8aae8260e0426485a1449f9b85f4a247063aad54 *digarch/DA-2009-001/objects/minutes/wp/BD9505.wpd
ab86c6e36bc622fce88b391d872956bbb859e1ad62108aa04d8f5cd9b3fca5f7 *digarch/DA-2009-001/objects/minutes/wp/BD9509.wpd
2bcc963b1d64a2c4a0d665bf0e8aaf3fcb324ea54618d233eab90b98df9c5ecc *digarch/DA-2009-001/objects/minutes/wp/BD9602.wpd
f0f633394cbe0105a40caf08e21ee8660c4220b4f8e04fe543aba788eceb6435 *digarch/DA-2009-003/objects/reports/AR_1912.pdf
a9bbda4d2eedb6e51782d2b80fea34f02e2c201f2c5fb924a7516ea9c67e3297 *digarch/DA-2009-003/objects/reports/AR_1913.pdf
a22ce17d0b11edd28a263abecc00c2e03dfb07409cfec426ab64308eea5793c1 *digarch/DA-2009-003/objects/reports/AR_1914.pdf
5a6a193a6b24c8f355c8ca9a1b715aae9dce63a3bf33aa86a664e022ad39d45e *digarch/DA-2009-003/objects/reports/AR_1915.pdf
935f17ec5b78d93ba125c0b346daddf5e39921c396f5ec4649edbee7621218c5 *digarch/DA-2009-003/objects/reports/AR_1916.pdf
b16f929bbc06e2dfdd2ec96afb10e89fd83c96eeefcbff652b369bd870d1e7e8 *digarch/DA-2009-003/objects/reports/AR_1917.pdf
063ad57e2a03db31226506a26e1d20d2a3a4b9887bfc268dd1ce38e3a94ea73c *digarch/DA-2009-003/objects/reports/AR_1919.pdf
185ce9b4c163d87c2b7d5ff54001051f0d24ab3b9e492f3e4f0baec4522f4563 *digarch/DA-2009-003/objects/reports/AR_1920.pdf
5e52b7e6979059175b0d9ed99ea3adeb56b10d4b3418114f2fc6bc7e013ae6cd *digarch/DA-2009-003/objects/reports/AR_1921.pdf
0ee45e0db28896f94b847a54b6bd5dd9a33b531fceb9b5a059497ebe88ac7a46 *digarch/DA-2009-003/objects/reports/AR_1922.pdf
a53adfbbe86616e273b7a80d24c2d55702a0d8f97241331ba9ac28113a368c68 *digarch/DA-2009-003/objects/reports/AR_1923.pdf
6416e40f23e2600e77d02a3d0ef990908015d2f172a900cd244934f35b93a214 *digarch/DA-2009-003/objects/reports/AR_1924.pdf
f9010be013a3c418426bc2969b86a69a39508ac9e9c178b864da585695e2512b *digarch/DA-2009-003/objects/reports/AR_1925.pdf
5a761f51b1e1b461ecdbb2e588bc0c7dabd925d0d4057e3a7d47962032fcd7ee *digarch/DA-2009-003/objects/reports/AR_1926.pdf
505b21b39f00f8ca94c5d54a8cc95e18a9169013d1c77c6437389ffa7d47a9be *digarch/DA-2009-003/objects/reports/AR_1927.pdf
cd79148c3ded3c95689e40fa69aca46c396da2105a1779b0325e4581bdccdeae *digarch/DA-2009-003/objects/reports/AR_1928.pdf
92050b0252deb05966fd0bcf1835d098e4f6cf7dbd7bfb6527bd0e277df569ac *digarch/DA-2009-003/objects/reports/AR_1929.pdf
133c602757dacdefb34a87fd18675c35ee920bec0489a4f7163168471026feb8 *digarch/DA-2009-003/objects/reports/AR_1930.pdf
026209a9f8c4c4e54eb300db0820143710110daac619096ff1a417197746b4c0 *digarch/DA-2009-003/objects/reports/AR_1931.pdf
c12f2ba0a514e0954ca1e808a2f07918de45b5f988302921f08ed788560a7454 *digarch/DA-2009-003/objects/reports/AR_1932.pdf
5f8d80c4f1b97cd26cc0bf6f7014e13945e0474018c3b8e554684b74ca0fabc0 *digarch/DA-2009-003/objects/reports/AR_1934.pdf
ad88b8cdd1c0ebfe4885de58b1c6072d08d4980472011391970d69165f6afeed *digarch/DA-2009-003/objects/reports/AR_1935.pdf
098c95d31224169a35be4f6717733b40b0043614caca5daeb0a7b90f5be2dfed *digarch/DA-2009-003/objects/reports/AR_1936.pdf
7877e1c9059e8f1d1741feb907ce4e1cef16a609ee73d79b653fa9b9a85a7398 *digarch/DA-2009-003/objects/reports/AR_1937.pdf
8ba6afde777ad9b6755bd719b12b15ea32fa1860ce6b74020da11a28bbcb7cf8 *digarch/DA-2009-003/objects/reports/AR_1938.pdf
60873eb6af78aa2d3fb170ef45a53edbe3bc3e68add85c217a9d983a3373ca21 *digarch/DA-2009-003/objects/reports/AR_1939.pdf
82c9baa909d2a8decce570dd50393df783a0eb351063d5b2a6f2fa8a5d9450f2 *digarch/DA-2009-003/objects/reports/AR_1940.pdf
b39169501bb540b59fbf97e57f251f91501411c2aaef31d51ba49dc4277fca05 *digarch/DA-2009-003/objects/reports/AR_1941.pdf
1e47b482d17fa1e646c0a3d0a9ddd145098401339ab4a9e89ab18310dfa84633 *digarch/DA-2009-003/objects/reports/AR_1942.pdf
704fcc40c25550ae1c4546c2fd8c52ad0f651b5a1dc5ae0f25aee924f92a9947 *digarch/DA-2009-003/objects/reports/AR_1943.pdf
6a4a6959531846bbc0a572f52665431668289b7108711d86afdadb47ca87f80a *digarch/DA-2009-003/objects/reports/AR_1945.pdf
51ad495296541ad62ba4027711c3b37de4d8e9a50fd97d3fe29748ad54508473 *digarch/DA-2009-003/objects/reports/AR_1946.pdf
a1ce2901e84aeb7649a33c86c53a4b17d375f4b158134f0fceb4ee2337dffbca *digarch/DA-2009-003/objects/reports/AR_1947.pdf
63c713babe864611ca4f1d577ae58bb8d9d69f84b4b2acd3bf57f572849e4d0b *digarch/DA-2009-003/objects/reports/AR_1948.pdf
9cbb456c985b7d370e3730ca39fa075e4f8e3fdd9616cf9470b397d0778a0f10 *digarch/DA-2009-003/objects/reports/AR_1949.pdf
400f973a3fe0f8616531178ec94e5cd960c9737b64fa7273fd9c3cdfc258fea2 *digarch/DA-2009-003/objects/reports/AR_1950.pdf
ae9964a4abe0b764411397ca4b5483c5b1f3a91f09f905d3623d4fec99c3bc36 *digarch/DA-2009-003/objects/reports/AR_1951.pdf
818abc23e6e9deac60520149014e9ede974b71213c18aab9c257001e012547a0 *digarch/DA-2009-003/objects/reports/AR_1952.pdf
c3df2234efbb7dc158d3bd7b6c3294557834e361de25f711feae83406682ec05 *digarch/DA-2009-003/objects/reports/AR_1953.pdf
3e11b779f35626ad2ce5a1219a46fee325d82884819676d755307dca6e1b045b *digarch/DA-2009-003/objects/reports/AR_1954.pdf
e570e3059c73fdefcf2805e76df7d5bde72261837b9b324ec8b89d571b4cb07f *digarch/DA-2009-003/objects/reports/AR_1955.pdf
14d6e409d098f7bfe111050cb3dc9e5da0221d145a78f8c94e87dda5097407c8 *digarch/DA-2009-003/objects/reports/AR_1956.pdf
eec466ff293c2925ee1371be87c508f4572aa2cb7234893ee5ba35c63c09e288 *digarch/DA-2009-003/objects/reports/AR_1957.pdf
9004a29bf444cb0694bb1e2c598399dd9cb0e4fda1de41d84b082d4e32aee187 *digarch/DA-2009-003/objects/reports/AR_1958.pdf
30138b2372c8d3764d136050b518572f7fecbf09a7f1cde2e302cd8fcc709edc *digarch/DA-2009-003/objects/reports/AR_1959.pdf
91829fb62b5484b93227a4e319c29f8eb0cf391237594246e3e4b5f754ef4f53 *digarch/DA-2009-003/objects/reports/AR_1960.pdf
c7e979a530740e434f8c1143aec83a27284c1cfebe7c47a99b5e9d36cb06c755 *digarch/DA-2009-003/objects/reports/AR_1961.pdf
9cf64c0c199d52f22b407a0d92640168c1049c7253a70a6e308994fd6b1bb64a *digarch/DA-2009-003/objects/reports/AR_1962.pdf
4752d8a5f4777fccf6ec719d56ec9b7df1b646be06127ae75603390460ca037a *digarch/DA-2009-003/objects/reports/AR_1963.pdf
7bd0f3f6d07ebc69031b02364e0d10741ce1fdbc58a50f5206c7acd436fe905b *digarch/DA-2009-003/objects/reports/AR_1964.pdf
1bb00fd079677e063335b09217ef9f060e8fe8ed25c4ca3ea455b6f8beb33bbf *digarch/DA-2009-003/objects/reports/AR_1965.pdf
1d04581e6e6fc58a466ed5e6783fcd10cf99f6d368241301193436a2be6013c6 *digarch/DA-2009-003/objects/reports/AR_1966.pdf
7000c2154bdac70365f0d663b395f431e2d26e4bf69f4790489b64a990010316 *digarch/DA-2009-003/objects/reports/AR_1967.pdf
a6afb14b4f75fbf15ca84bf06268880e1e3ad17dd6d4b69cc910fecc2102fc36 *digarch/DA-2009-003/objects/reports/AR_1968.pdf
d0bbb26281550a6bc696ad76a90c65382520fe3ace1c884e16ce44983ab63eb3 *digarch/DA-2009-003/objects/reports/AR_1969.pdf
d2aac40c68c3bcffbe0cc79a132edf0ba293ff3c74dcb6ebfa4fa2b02f5778a6 *digarch/DA-2009-003/objects/reports/AR_1970.pdf
99e902b8e4c715c53016e152a2ffe42c21db6741cb819d5f6ea228c56f8818ba *digarch/DA-2009-003/objects/reports/AR_1971.pdf
02785a75fff889b94027754ca085a858473652c03b9076673d6f6bc0274d0e04 *digarch/DA-2009-003/objects/reports/AR_1972.pdf
62735d5a2e62a81d05fa81cd88a30fc7886363826081d9f8160f8f75e1081f58 *digarch/DA-2009-003/objects/reports/AR_1973.pdf
1f78d772735a7ad110077263d50f07bd12230030abcf5b4841f84ff78cf6a2c7 *digarch/DA-2009-003/objects/reports/AR_1974.pdf
55a133e79ecf676260c2e35ab9beae3bd57a63011ce8e9e88eaf16510acd6569 *digarch/DA-2009-003/objects/reports/AR_1975.pdf
4742a755f73ab74c92af1553bfae54b8fd465c245b702bca9c0de62a831f86d2 *digarch/DA-2009-003/objects/reports/AR_1976.pdf
e87884c3c1dbebc1acd6ba93bd8cd15dbd9e71a2395511255fa4834034b30c3a *digarch/DA-2009-003/objects/reports/AR_1977.pdf
b8ddf046ac9c64ddf33ba7cda4a56b5f54945912d6980877d7ca06dbf3b6aa84 *digarch/DA-2009-003/objects/reports/AR_1978.pdf
29aa71d6e9b31f01fd9b169ee4767d3fc209c871ad345f0efbb0aa7ec747309c *digarch/DA-2009-003/objects/reports/AR_1979.pdf
edf06d5c1b65d655ec6fd4d1ac266dfb0b995088b94f108b60f1ec6e4db80378 *digarch/DA-2009-003/objects/reports/AR_1980.pdf
4bdbf7d319bdbf220ffc1bdc73d6ff62c08b908ccc4c22ddc62af406bfe61687 *digarch/DA-2009-003/objects/reports/AR_1981.pdf
8defd477d884663de3ce08d0c8adcc39c7ede64199e8294dc0a64640be1071dd *digarch/DA-2009-003/objects/reports/AR_1982.pdf
302ac2757759c91a8a12adc67f32fa53428ab11e3ba690e381d0641abdb35152 *digarch/DA-2009-003/objects/reports/AR_1983.pdf
e2e1edcb02934da0f10032bbe72eabeae6974cad7c2fcf12a6fb6a11809ccf22 *digarch/DA-2009-003/objects/reports/AR_1984.pdf
734774035f3a8d1cc3d54e6aae9ee4b84b42d338c2fb168a826b20c1ff7e5e1c *digarch/DA-2009-003/objects/reports/AR_1985.pdf
4cf8481daef4730bc25e889297af8d68491a41f7ed8b39882f6c4d38d75f6056 *digarch/DA-2009-003/objects/reports/AR_1986.pdf
9745b72f32439e37d729b5b7d6026db7f6d38994c2927e0340da2210c4f9c9fc *digarch/DA-2009-003/objects/reports/AR_1987.pdf
e25d64e358c9667a436618ee9b28d19220eba1e90c902572e97b6a9323eb96bf *digarch/DA-2009-003/objects/reports/AR_1988.pdf
e43c59a74eb3b86111b0155b976209804c5a5d27d8c5be26b201893dd5af7f93 *digarch/DA-2009-003/objects/reports/AR_1989.pdf
d6d1b5e01104685e4264bd3226d5850dc9ed12a42c8f0ddcdcb16bd4a8722b8b *digarch/DA-2009-003/objects/reports/AR_1990.pdf
c6365b54cb5e9aa54c5470068e4417c3c7ebd69074ff16758415f6a6c1018725 *digarch/DA-2009-003/objects/reports/AR_1991.pdf
21a223ac02326a206e7ac7bb87999c2f0d1c9e442fc509a07eeb2f598b3a2103 *digarch/DA-2009-003/objects/reports/AR_1992.pdf
8d1ea600565444414b0afeb4a7f2e620551b933d100ab262a28224e65d28d36f *digarch/DA-2009-003/objects/reports/AR_1993.pdf
40aa5075449f716ad0016b2bc2b1d1ab0e538ddebed566c1f9022c16d7cc5ce3 *digarch/DA-2009-003/objects/reports/AR_1994.pdf
8b2042b18d099603ce3dcd0c433a67fa4d16f65011b44267e92bd4fa19dd8051 *digarch/DA-2009-003/objects/reports/AR_1995.pdf
236c62e1c1a13ae015471dece3e08b085603b56f23eeeca2ee3b64def5986883 *digarch/DA-2009-003/objects/reports/AR_1996.pdf
13abbcee98f63da4dcb6b39fb123dd823627bd072f2850d6811f1d5c44a66ea7 *digarch/DA-2009-003/objects/reports/AR_1997.pdf
1fd47679fe75241784078cfe4fb1fb1195f034dd810765cc565123f0b9810222 *digarch/DA-2009-003/objects/reports/AR_1998.pdf
0cd00047ba546a624184bf3f095f2de83178a6fe1b92896a0f78a75b4f3bca85 *digarch/DA-2009-003/objects/reports/AR_1999.pdf
f6108b11a6e39431484a89652767f01de2928ed71a89a1a6649bed7863369eab *digarch/DA-2009-003/objects/reports/AR_2000.pdf
edafc24c027012efa0910870d04dc3ba060a64da770045294a6467f2e05b0800 *digarch/DA-2009-003/objects/reports/AR_2001.pdf
106adcb63ddc416a28d4fba0698bc5fa1eb540f8766bf6aef488155ba7147d8a *digarch/DA-2009-003/objects/reports/AR_2002.pdf
d6843d43e6775d078e1c8e7d4f00d4aff5c1e9611749b959e58b44544ea16e04 *digarch/DA-2009-003/objects/reports/AR_2003.pdf
d0b2d17b2dcf2f13d89978d129578d64a04752d89509daa7327ff43c98f5c102 *digarch/DA-2009-003/objects/reports/AR_2004.pdf
0a2c0e82e6c7932ee5bf7294ed8dd1d13574d1c94459ac10b435f6a9595082c5 *digarch/DA-2009-003/objects/reports/AR_2005.pdf
4c3a63b73718fc67323ba1394f841b453767e32901a5eb34baa8e12dcb799956 *digarch/DA-2009-003/objects/reports/AR_2006.pdf
1d815773ccd18f8157dcd7d1cb59feef954d2d8e262b4be328a111cb69263c0e *digarch/DA-2009-003/objects/reports/AR_2007.pdf
ff31f03a09ee03533c9b159bd609bfa7600ea9ae56c17c1a4cf638a3ecfe0785 *digarch/DA-2009-003/objects/reports/AR_2008.pdf
6c23395a1eb2e495fb3d689acc3333539849c7a9e61916ffaecb58af37ad9ce4 *digarch/DA-2010-002/objects/album_1/CD_1_001.tif
13d3d87a94654649b834dc30e37e805cc3ef273e6e323e225cb321b35836540a *digarch/DA-2010-002/objects/album_1/CD_1_002.tif
4fd4aec5feb35c24fb36fa064c7e0b3a7cd7a7235fd059e37f687c006bce78da *digarch/DA-2010-002/objects/album_1/CD_1_003.tif
be24b6a6c888b6b3540bafabb36e70eb65efe8fe8ba3b92dda3ae065a7e11872 *digarch/DA-2010-002/objects/album_1/CD_1_004.tif
6c37aca25692d6ad642dab373440bbd88d1d0d442211d3c4498fba21b473d5ce *digarch/DA-2010-002/objects/album_1/CD_1_005.tif
87202f838df02a4bab46f57972e71bae69ce419dc9d6c21f6ca02bf43d055fe1 *digarch/DA-2010-002/objects/album_1/CD_1_006.tif
41bc30e352c1ee17d954a13aefcc4e086579c72d6f823a9993af38a52bf551b0 *digarch/DA-2010-002/objects/album_1/CD_1_007.tif
2704935cc79a77715417e72d14624f2d5e251890b1b8b7257950ca7ad346ccd1 *digarch/DA-2010-002/objects/album_1/CD_1_008.tif
df5f81f1eed3f7212ef90cfd3a60f3356a6f41fc457b898443016f622d647397 *digarch/DA-2010-002/objects/album_1/CD_1_009.tif
e14b156f8df1ec983889f863607bbf93d6d2313c26feafd918c28fc04f1a1a93 *digarch/DA-2010-002/objects/album_1/CD_1_010.tif
cce3046541c5a568d1809d6852cdf5a62613de95c2b4512b34dc23cfa1c3d2d1 *digarch/DA-2010-002/objects/album_1/CD_1_011.tif
5c42eab84d2d8122f7d5e6a8159db93250273afbdf84342f0139e631826226b1 *digarch/DA-2010-002/objects/album_1/CD_1_012.tif
de685f5809d963261805f82465944a2830bc805be3ee98c884a6b5bef1e68792 *digarch/DA-2010-002/objects/album_1/CD_1_013.tif
99472c02200b74a3f0a8b5e10554d000837a0ab8e98409b000390ee77f7e6755 *digarch/DA-2010-002/objects/album_1/CD_1_014.tif
40f0fff477eaf9db14336fc31e62d58ab7a7951b66925708c0dbe9903e78b1a2 *digarch/DA-2010-002/objects/album_1/CD_1_015.tif
171992db55372a30e29dbc63d0b35d2ae9d2999e4b579e85fd0954521ff15564 *digarch/DA-2010-002/objects/album_1/CD_1_016.tif
7a25a7221cb074ea8ef491f7f5c897b965f719d826295be3afbdba3472c441a4 *digarch/DA-2010-002/objects/album_1/CD_1_017.tif
3a60478311dce4a167008c00eb8cf0921442a006b4025b5b303b34523233e88e *digarch/DA-2010-002/objects/album_1/CD_1_018.tif
1b248a8f8b48f0ada1baacfeedb325a3daa743b653bb1744f4f5f82e1a84fe06 *digarch/DA-2010-002/objects/album_1/CD_1_019.tif
6ea97a008a07e0df5247e6811d7b6dee5e7b4509761e517e569bc3d3838fec2c *digarch/DA-2010-002/objects/album_1/CD_1_020.tif
da7c65076f1671b487a4bca8df31b65b0065c6bf264f464931af2a89d6aee76b *digarch/DA-2010-002/objects/album_1/CD_1_021.tif
bd761cc81e8ddfd3aa48a1ce7197ceb8dbf128cb293dd8dac391efe7127a776a *digarch/DA-2010-002/objects/album_1/CD_1_022.tif
2a30984d7a9a91ddf9a54810ea0b4986aa04da72fade56c72d73ac4a45e5bf78 *digarch/DA-2010-002/objects/album_1/CD_1_023.tif
6b98a7274d7999d4262ebbb39a67d7097d99ae844275d011f7e84e2a13e638bb *digarch/DA-2010-002/objects/album_1/CD_1_024.tif
b4b3ea75f924879f0793cc4fd34de335d8545407157998a8aaad1ec92afaf626 *digarch/DA-2010-002/objects/album_1/CD_1_025.tif
3ceb17863e3206e967368bd59999bf1f91a79b57f40eb86dbb8829f6c0f68439 *digarch/DA-2010-002/objects/album_1/CD_1_026.tif
3a06d1b26e10a0b9f0cd7f15c970186f34c16d9937bdd158d650303b56beb363 *digarch/DA-2010-002/objects/album_1/CD_1_027.tif
ab410221579694a84fe1755438916d25439284409f113cff85b1035ebb100105 *digarch/DA-2010-002/objects/album_1/CD_1_028.tif
3cd889bd78f58df3dc55b38c35642528e20922a628481861cf0922b3ab48d616 *digarch/DA-2010-002/objects/album_1/CD_1_029.tif
6eb145c49ec0f6da74b7fb6cdf856ba414b58fcc31121f261ec6bff57e6eaf80 *digarch/DA-2010-002/objects/album_1/CD_1_030.tif
d2d11dee32ea8bd6224db98fa6ac2628bcb50710d4b15c23a3b60a62233df8b4 *digarch/DA-2010-002/objects/album_1/CD_1_031.tif
6f75686ff215103e27c1e39a3cb6c527a82cad15cbd04d8aa5549232247c59ec *digarch/DA-2010-002/objects/album_1/CD_1_032.tif
8acffef84e6ad6321826b8c3d178c300c49b93f1f2d0df7e6bf6c58edba5a295 *digarch/DA-2010-002/objects/album_1/CD_1_033.tif
d0d2d7dd63e49907b4db5258b9e98de11328a9713b12f9ea9c6b2690c230bb42 *digarch/DA-2010-002/objects/album_2/CD_2_001.tif
a23134c695e02b02ef4446f6d514ee628d412de9389d7a33b82d1548a504fe65 *digarch/DA-2010-002/objects/album_2/CD_2_002.tif
69dc5799a91f580e9f5eb620b6642bd4548abb1f111d34523cde001e35257c02 *digarch/DA-2010-002/objects/album_2/CD_2_003.tif
c119faaf0f9b030258906056493e5a4b3ba2a11eefc82d9b12c9df0f0c8ea4c9 *digarch/DA-2010-002/objects/album_2/CD_2_004.tif
1729809d680cb58d49b7e0c2969cedae01818d3187f622fb4de5c3bf844ffa93 *digarch/DA-2010-002/objects/album_2/CD_2_005.tif
91c69108986fe663ac0c3ea490c3ec6bfb6b89e70c5863a0a9180e7825b92106 *digarch/DA-2010-002/objects/album_2/CD_2_006.tif
5fc0e4a07eb6f2aa05f1c4fdd9f2ef9e16e64f1a312e28fc8ea84cd6e7387327 *digarch/DA-2010-002/objects/album_2/CD_2_007.tif
dd6705d3f85b9ee73d4f77849a9291cc2d933e4fe22b3e20bfd4275904e79af6 *digarch/DA-2010-002/objects/album_2/CD_2_008.tif

… (the rest is in the original file)
```

## change\_log\_2026-08-06\_to\_11-02.xlsx

[Open the file](inputs/change_log_2026-08-06_to_11-02.xlsx) · Excel workbook, 9 KB

**Sheet: Log**

| change\_no | date | action | aip\_id | files | detail | done\_by |
|---|---|---|---|---|---|---|
| CL-2026-031 | 2026-08-12 | INGEST | DA-2026-008 | 40 | New AIP. Title: Petty Rapids Dam independent consultant inspection, 2026. Originating dept: Dam Safety (R. Castillo). Accession 2026-008. | E. Rahman |
| CL-2026-032 | 2026-08-19 | RESTORE | DA-2014-003; DA-2018-002 | 2 | RR-2026-03 lines 1 and 2 reported complete by M. Carr. | M. Carr |
| CL-2026-033 | 2026-09-03 | RELOCATE | DA-2015-002 | 18 | Folder "photos misc" moved to photographs/line\_crews and files renamed to match finding aid numbers. Bytes not touched. | E. Rahman |
| CL-2026-034 | 2026-09-15 | REPLACE | DA-2016-004 | 3 | PR-1112, PR-1187 and PR-1188 rescanned. Title block was cut off in the 2016 scans. | E. Rahman |
| CL-2026-035 | 2026-09-24 | MIGRATE | DA-2009-001 | 22 | WordPerfect 5.1 minutes converted to PDF/A-2b and checked page by page against print. Originals kept. | E. Rahman |
| CL-2026-036 | 2026-10-07 | REPLACE | DA-2024-003 | 1 | Unprotected WR-47 received from A. Armstrong, checked against the signed paper original. Replaces password-protected file. | E. Rahman |
| CL-2026-037 | 2026-10-14 | WITHDRAW | DA-2013-005 | 14 | Line 127 sheets are duplicates of DA-2012-004. Deaccession form DF-2026-05 signed by J. Simpson 2026-10-13. | E. Rahman |
| CL-2026-038 | 2026-10-20 | INGEST | DA-2026-009 | 27 | New AIP. Title: Retiree oral histories, second series. Originating dept: Corporate Archives (J. Simpson). Accession 2026-009. | E. Rahman |
| CL-2026-039 | 2026-11-02 | INGEST | DA-2026-010 | 41 | New AIP. Title: September 2026 windstorm response, photographs and outage data. Originating dept: Line Operations (Line Operations desk). Accession 2026-011. | E. Rahman |

**Sheet: File detail**

| change\_no | object\_id | path\_before | path\_after |
|---|---|---|---|
| CL-2026-033 | DA-000529 | DA-2015-002/objects/photos misc/lc001.tif | DA-2015-002/objects/photographs/line\_crews/LC\_001.tif |
| CL-2026-033 | DA-000530 | DA-2015-002/objects/photos misc/lc002.tif | DA-2015-002/objects/photographs/line\_crews/LC\_002.tif |
| CL-2026-033 | DA-000531 | DA-2015-002/objects/photos misc/lc003.tif | DA-2015-002/objects/photographs/line\_crews/LC\_003.tif |
| CL-2026-033 | DA-000532 | DA-2015-002/objects/photos misc/lc004.tif | DA-2015-002/objects/photographs/line\_crews/LC\_004.tif |
| CL-2026-033 | DA-000533 | DA-2015-002/objects/photos misc/lc005.tif | DA-2015-002/objects/photographs/line\_crews/LC\_005.tif |
| CL-2026-033 | DA-000534 | DA-2015-002/objects/photos misc/lc006.tif | DA-2015-002/objects/photographs/line\_crews/LC\_006.tif |
| CL-2026-033 | DA-000535 | DA-2015-002/objects/photos misc/lc007.tif | DA-2015-002/objects/photographs/line\_crews/LC\_007.tif |
| CL-2026-033 | DA-000536 | DA-2015-002/objects/photos misc/lc008.tif | DA-2015-002/objects/photographs/line\_crews/LC\_008.tif |
| CL-2026-033 | DA-000537 | DA-2015-002/objects/photos misc/lc009.tif | DA-2015-002/objects/photographs/line\_crews/LC\_009.tif |
| CL-2026-033 | DA-000538 | DA-2015-002/objects/photos misc/lc010.tif | DA-2015-002/objects/photographs/line\_crews/LC\_010.tif |
| CL-2026-033 | DA-000539 | DA-2015-002/objects/photos misc/lc011.tif | DA-2015-002/objects/photographs/line\_crews/LC\_011.tif |
| CL-2026-033 | DA-000540 | DA-2015-002/objects/photos misc/lc012.tif | DA-2015-002/objects/photographs/line\_crews/LC\_012.tif |
| CL-2026-033 | DA-000541 | DA-2015-002/objects/photos misc/lc013.tif | DA-2015-002/objects/photographs/line\_crews/LC\_013.tif |
| CL-2026-033 | DA-000542 | DA-2015-002/objects/photos misc/lc014.tif | DA-2015-002/objects/photographs/line\_crews/LC\_014.tif |
| CL-2026-033 | DA-000543 | DA-2015-002/objects/photos misc/lc015.tif | DA-2015-002/objects/photographs/line\_crews/LC\_015.tif |
| CL-2026-033 | DA-000544 | DA-2015-002/objects/photos misc/lc016.tif | DA-2015-002/objects/photographs/line\_crews/LC\_016.tif |
| CL-2026-033 | DA-000545 | DA-2015-002/objects/photos misc/lc017.tif | DA-2015-002/objects/photographs/line\_crews/LC\_017.tif |
| CL-2026-033 | DA-000546 | DA-2015-002/objects/photos misc/lc018.tif | DA-2015-002/objects/photographs/line\_crews/LC\_018.tif |
| CL-2026-034 | DA-000558 | DA-2016-004/objects/drawings/PR-1112.tif | DA-2016-004/objects/drawings/PR-1112.tif |
| CL-2026-034 | DA-000584 | DA-2016-004/objects/drawings/PR-1187.tif | DA-2016-004/objects/drawings/PR-1187.tif |
| CL-2026-034 | DA-000585 | DA-2016-004/objects/drawings/PR-1188.tif | DA-2016-004/objects/drawings/PR-1188.tif |
| CL-2026-035 | DA-000016 | DA-2009-001/objects/minutes/wp/BD8902.wpd | DA-2009-001/objects/minutes/pdfa/BD8902.pdf |
| CL-2026-035 | DA-000017 | DA-2009-001/objects/minutes/wp/BD8905.wpd | DA-2009-001/objects/minutes/pdfa/BD8905.pdf |
| CL-2026-035 | DA-000018 | DA-2009-001/objects/minutes/wp/BD8909.wpd | DA-2009-001/objects/minutes/pdfa/BD8909.pdf |
| CL-2026-035 | DA-000019 | DA-2009-001/objects/minutes/wp/BD9002.wpd | DA-2009-001/objects/minutes/pdfa/BD9002.pdf |
| CL-2026-035 | DA-000020 | DA-2009-001/objects/minutes/wp/BD9005.wpd | DA-2009-001/objects/minutes/pdfa/BD9005.pdf |
| CL-2026-035 | DA-000021 | DA-2009-001/objects/minutes/wp/BD9009.wpd | DA-2009-001/objects/minutes/pdfa/BD9009.pdf |
| CL-2026-035 | DA-000022 | DA-2009-001/objects/minutes/wp/BD9102.wpd | DA-2009-001/objects/minutes/pdfa/BD9102.pdf |
| CL-2026-035 | DA-000023 | DA-2009-001/objects/minutes/wp/BD9105.wpd | DA-2009-001/objects/minutes/pdfa/BD9105.pdf |
| CL-2026-035 | DA-000024 | DA-2009-001/objects/minutes/wp/BD9109.wpd | DA-2009-001/objects/minutes/pdfa/BD9109.pdf |
| CL-2026-035 | DA-000025 | DA-2009-001/objects/minutes/wp/BD9202.wpd | DA-2009-001/objects/minutes/pdfa/BD9202.pdf |
| CL-2026-035 | DA-000026 | DA-2009-001/objects/minutes/wp/BD9205.wpd | DA-2009-001/objects/minutes/pdfa/BD9205.pdf |
| CL-2026-035 | DA-000027 | DA-2009-001/objects/minutes/wp/BD9209.wpd | DA-2009-001/objects/minutes/pdfa/BD9209.pdf |
| CL-2026-035 | DA-000028 | DA-2009-001/objects/minutes/wp/BD9302.wpd | DA-2009-001/objects/minutes/pdfa/BD9302.pdf |
| CL-2026-035 | DA-000029 | DA-2009-001/objects/minutes/wp/BD9305.wpd | DA-2009-001/objects/minutes/pdfa/BD9305.pdf |
| CL-2026-035 | DA-000030 | DA-2009-001/objects/minutes/wp/BD9309.wpd | DA-2009-001/objects/minutes/pdfa/BD9309.pdf |
| CL-2026-035 | DA-000031 | DA-2009-001/objects/minutes/wp/BD9402.wpd | DA-2009-001/objects/minutes/pdfa/BD9402.pdf |
| CL-2026-035 | DA-000032 | DA-2009-001/objects/minutes/wp/BD9405.wpd | DA-2009-001/objects/minutes/pdfa/BD9405.pdf |
| CL-2026-035 | DA-000033 | DA-2009-001/objects/minutes/wp/BD9409.wpd | DA-2009-001/objects/minutes/pdfa/BD9409.pdf |
| CL-2026-035 | DA-000034 | DA-2009-001/objects/minutes/wp/BD9502.wpd | DA-2009-001/objects/minutes/pdfa/BD9502.pdf |
| CL-2026-035 | DA-000035 | DA-2009-001/objects/minutes/wp/BD9505.wpd | DA-2009-001/objects/minutes/pdfa/BD9505.pdf |
| CL-2026-035 | DA-000036 | DA-2009-001/objects/minutes/wp/BD9509.wpd | DA-2009-001/objects/minutes/pdfa/BD9509.pdf |
| CL-2026-035 | DA-000037 | DA-2009-001/objects/minutes/wp/BD9602.wpd | DA-2009-001/objects/minutes/pdfa/BD9602.pdf |
| CL-2026-036 | DA-000964 | DA-2024-003/objects/agreements/WR-47.pdf | DA-2024-003/objects/agreements/WR-47.pdf |
| CL-2026-037 | DA-000367 | DA-2013-005/objects/line\_127\_copies/T-127-01\_copy.tif |   |
| CL-2026-037 | DA-000368 | DA-2013-005/objects/line\_127\_copies/T-127-02\_copy.tif |   |
| CL-2026-037 | DA-000369 | DA-2013-005/objects/line\_127\_copies/T-127-03\_copy.tif |   |
| CL-2026-037 | DA-000370 | DA-2013-005/objects/line\_127\_copies/T-127-04\_copy.tif |   |
| CL-2026-037 | DA-000371 | DA-2013-005/objects/line\_127\_copies/T-127-05\_copy.tif |   |
| CL-2026-037 | DA-000372 | DA-2013-005/objects/line\_127\_copies/T-127-06\_copy.tif |   |
| CL-2026-037 | DA-000373 | DA-2013-005/objects/line\_127\_copies/T-127-07\_copy.tif |   |
| CL-2026-037 | DA-000374 | DA-2013-005/objects/line\_127\_copies/T-127-08\_copy.tif |   |
| CL-2026-037 | DA-000375 | DA-2013-005/objects/line\_127\_copies/T-127-09\_copy.tif |   |
| CL-2026-037 | DA-000376 | DA-2013-005/objects/line\_127\_copies/T-127-10\_copy.tif |   |
| CL-2026-037 | DA-000377 | DA-2013-005/objects/line\_127\_copies/T-127-11\_copy.tif |   |
| CL-2026-037 | DA-000378 | DA-2013-005/objects/line\_127\_copies/T-127-12\_copy.tif |   |
| CL-2026-037 | DA-000379 | DA-2013-005/objects/line\_127\_copies/T-127-13\_copy.tif |   |
| CL-2026-037 | DA-000380 | DA-2013-005/objects/line\_127\_copies/T-127-14\_copy.tif |   |

## copyA\_scan\_20261103.csv

[Open the file](inputs/copyA_scan_20261103.csv) · CSV table, 211 KB

| FullName | Length | LastWriteTime | SHA256 |
|---|---|---|---|
| \\\\mso-arch01\\digarch\\\_to\_sort\\Cinnabar scans 2.zip | 618475290 | 10/12/2026 4:35:48 PM | AEDF9BB341A61C3E8DFFE9D996354E0EB6983A41F9C578B21AB6A6BCAE0EDBAE |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD8902.pdf | 362739 | 9/23/2026 12:55:43 PM | F46FED7EECE34EFA7658E121F115617F2B0717AE7F6ED86986A3A4FEDBC9FBF9 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD8905.pdf | 308789 | 9/23/2026 3:08:43 PM | F1436C2DA92881769A448CADB8BB256A7F9E8DFC4DBF58D3D8929E7329033FE4 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD8909.pdf | 295596 | 9/23/2026 11:45:59 AM | 413DEB3B6837C4B84A7D7604EBFB1497359E54D686D91E8AB47BB90463DD864B |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9002.pdf | 231968 | 9/23/2026 11:19:52 AM | 2E2561D2880D6C67968909774509CE2D5E3A772AB272ACB096F4063B2CA9BF55 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9005.pdf | 216731 | 9/23/2026 9:25:57 AM | FBFC1BC2ADA399DCF2D8FD69F2D44B1EA6F5E8BC73570DB32CE422409F182B5C |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9009.pdf | 355528 | 9/23/2026 12:21:52 PM | DE88A50EF0CC600111300068036E33B5371F83C4A67F97E769803F96C754ED54 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9102.pdf | 149036 | 9/23/2026 2:41:52 PM | 51D3AC3216E046BA669B2DD783555A3DC9B9572B71D9F42A4BF7595324A5BB5A |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9105.pdf | 232097 | 9/23/2026 1:24:26 PM | 08F42CA63F277102A7F0E683D46430F3A12F7288E22F33541DB40F937CC64529 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9109.pdf | 80357 | 9/23/2026 2:40:53 PM | C423A8F88448AE6CD74D9C33FD466DCFB334B6D5756EF3184C6A4BA71D2255FE |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9202.pdf | 49567 | 9/23/2026 3:04:41 PM | 5D7E2879EEF0F48E107098101677096F5F8D175CAD5E691AE0781F2648420625 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9205.pdf | 179869 | 9/23/2026 12:43:31 PM | 9DF5D7C1A56BF7FD7966B3C4CAD11240A9CF121D0A4C7DCDDBF32891D4B43FB8 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9209.pdf | 111662 | 9/23/2026 11:17:59 AM | FCAE0FE1D077E7B3480440C9CB2AB6C42C60C017F70447F8D309CC42FC803A86 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9302.pdf | 92051 | 9/23/2026 3:12:52 PM | F3F838F730A2EB34B770CF391AAFA41DE0CA5865874347FB72A39844D7292089 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9305.pdf | 114336 | 9/23/2026 11:08:43 AM | 895ECEA88A5B2DAA514D26A8DDF2E66167868249DCFDEE7379E1469B29003726 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9309.pdf | 291226 | 9/23/2026 9:53:04 AM | DE995945C438987DE347CE78FFD2D2C68B8509B6F54C260D1CEC28043AEF43CE |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9402.pdf | 128322 | 9/23/2026 2:22:53 PM | 4B9A8DA079B19042962E314B9B620C61B2814B1657E3E3BAF1F6BF6698F5E367 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9405.pdf | 124920 | 9/23/2026 2:27:45 PM | 9D7C50FF4AA48D57F55FAF06A39DB9B09C0FF18CF5513E514C4BD96639D2006E |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9409.pdf | 305207 | 9/23/2026 1:45:26 PM | 3677DFCFBE11BF1C1ED5502B9F7BB46551A9C769AE7B83EC2A443AC92F7F3E66 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9502.pdf | 299772 | 9/23/2026 11:15:06 AM | 641DA1F0D91D483E76850F35D83668A93308A90FBB420D1B90E688B6F3D52341 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9505.pdf | 329077 | 9/23/2026 12:11:13 PM | ED663D57940679367C4766476AA4A8073E2CD2DDC489D1FE60A894684E4E2D02 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9509.pdf | 376691 | 9/23/2026 3:18:21 PM | 362961F354FCADC55EB20525B1C8759ABEBB9904794FE4065C858E0EBF1CB418 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\pdfa\\BD9602.pdf | 256442 | 9/23/2026 2:23:29 PM | E3A75ABC5F16F3C230FE530E03065EB5CC32283BCF1FB722433208A07528F6C6 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1997\_02.doc | 54072 | 8/20/2008 3:02:00 PM | 4B575ED218D723B86958512FD9589D2767A752392D84DFBA3D57600F3B950BEC |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1997\_05.doc | 49777 | 8/6/2008 7:56:25 AM | 243085406B640F56A08F886E146795AAEA9756A26F19D5DAAC0FD3B20914D11B |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1997\_09.doc | 266336 | 9/12/2008 10:40:37 AM | 77EA01A378720B66CCE54CB3326BDA9A3A66C0DB897619E13CCEFAA84C5D54C8 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1998\_02.doc | 254320 | 2/11/2009 10:55:47 AM | DF6CEEB66195DBD4D88E23FBD23EDA7FBF4E3AB77E4677BB2886B5208E9396C4 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1998\_05.doc | 174865 | 9/30/2008 10:15:08 AM | 9D006ED18F5D842B6FDB4C17D8A79756BDCB3CF93813B465B0CFFF58CD2CDC9B |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1998\_09.doc | 58869 | 10/9/2008 12:26:38 PM | 99DEEED764385869B756E46DB3DB9E5D0F5A2E705E0D2EB62E21776D72B52E3D |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1999\_02.doc | 223597 | 2/16/2009 6:38:56 AM | E744F1619AF66A53088900B547B1FBEB37974372C8A80DF5DB45ECFFD57CF0D9 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1999\_05.doc | 117956 | 9/2/2008 1:53:54 PM | EFA5BFCDDD2616E83CCC7A2AADA1242BEF115C232728D25FA3CC3B973606AE5C |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_1999\_09.doc | 182542 | 10/20/2008 2:11:45 PM | D416663C33B250D98981DC47F2CEAED84902A0798F41BE21C63CB37EE125CA6A |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_2000\_02.doc | 221008 | 3/30/2009 6:25:11 AM | E9C948B6351B53EB584950B2237A42E93B73DB002D8870AB7FCB492B91A3ED09 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_2000\_05.doc | 145075 | 10/16/2008 11:21:03 AM | 6901F015EEA51BF717E5E59C783149986CB32622BDB11025840E8F08C35F1BB9 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_2000\_09.doc | 94445 | 11/26/2008 8:11:41 AM | 68F7658914FC0B988E02E5FD78D256B97ECBAB09DA3E765804080A3C44162123 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_2001\_02.doc | 128716 | 12/8/2008 1:23:17 PM | 31D4FA86FFAF655A6BD2A095424A3F9CF937EB9A864C58371FAC8BE021754FA2 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_2001\_05.doc | 77359 | 1/12/2009 12:48:32 PM | DF445CA823665684C35CC2057003402F244F12B861AED66A7274DE65E26B2150 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\word\\BD\_2001\_09.doc | 252020 | 8/7/2008 2:00:40 PM | 524E628228E96C14BF049BAEF5D7F98DB2476B666B1A9393AB91214F3B3AD565 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD8902.wpd | 17231 | 9/15/2008 1:21:31 PM | B1309B7FFE004C65054F3EAAC6FF01ABA7854596C838E9F4FB6F2996CE2E52B9 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD8905.wpd | 38721 | 4/1/2009 10:42:46 AM | D3B8CD192E6FAAEA912D8C6FE478606691FAD34649E81DE414AE1A123E2BCF40 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD8909.wpd | 48152 | 8/7/2008 6:06:30 AM | 7BA6CEA2651602A242271DB98A91CA5349DBA64C2E98D6F01687EAA487F36F95 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9002.wpd | 20356 | 4/14/2009 2:07:45 PM | C0B9700645F273FE26DC2A52837BB4D2DF8B7BA684FCF0847E995CB0053ED970 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9005.wpd | 59669 | 3/23/2009 3:10:45 PM | E13D260E004B2EBB3C009A456E15E2F446FB0389E733AAE9B74DEEEA9B7E501C |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9009.wpd | 51174 | 11/17/2008 9:55:57 AM | 43A8A99DB09D889B461A6B331E7E7FB5BD7F4C1421C928CB130DA66FF1F8266A |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9102.wpd | 49712 | 9/30/2008 10:11:20 AM | 2297E82EE71FFD394F8BE71FA3EA5954F2865206D5F1FEF2944B770EE63564A8 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9105.wpd | 50729 | 9/25/2008 11:46:27 AM | C6AF78A107A070DAF81B460AC0E88259FF76CB84A9E272F00AEE01558F3A748F |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9109.wpd | 52765 | 8/29/2008 9:03:40 AM | 8D806E3C9171E9F8386F892C8F3E6ACFED02E9CA8AC4014C48F9E2789CB77761 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9202.wpd | 23427 | 2/16/2009 10:41:05 AM | F45FD0587D175EFF0D60805CED9ED5695BC80637689EAFCAE17DF2132A89E527 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9205.wpd | 16769 | 8/8/2008 12:52:54 PM | 1E1181445CF11702A3DF10425D4B38A39D86159AF65E6A15D855393197E94AA0 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9209.wpd | 53081 | 9/26/2008 2:33:43 PM | 0FD4E3DA9A875AD0CD8B5598C134EC4111E8B81FBB9ECF1873DD5692EC632B0F |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9302.wpd | 38223 | 9/8/2008 11:46:29 AM | 5159E961A559D051A4E3AE3E66551A48AC0F0C196AB0ED1EDBF8D342D51D0B33 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9305.wpd | 26756 | 9/5/2008 2:09:19 PM | 03C2EE7617F9F696E00B66E66B13D39C205E2AD1B7DBE71548C6327C5BF51067 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9309.wpd | 49758 | 12/18/2008 9:19:37 AM | CAB7E0A2A3C44FA152A074144F20815F78518FDBD299B096A590108BD2C9CE97 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9402.wpd | 50643 | 3/16/2009 12:49:27 PM | 5C81B6CCE744300660A19042B063A1F04B4391B1962787578793D47C8D62291C |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9405.wpd | 10474 | 8/28/2008 10:15:28 AM | CB809D5C27A8FB3B0BCB1B7B35D9D120A619B91EDE03405000691608D521EA3B |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9409.wpd | 9244 | 1/8/2009 8:13:01 AM | 25E98A3CDFF7CA64C5612C8801595FAB6FA90A38CF26929F00DDFACDC561567C |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9502.wpd | 57327 | 10/8/2008 5:56:34 AM | 7DD4E074113A4DEDE76CEBA2E5C740664A30C87E6169377EFAA2A5ADB9BCA81B |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9505.wpd | 63529 | 9/18/2008 11:56:08 AM | C44F5746510182CB15017F4A8AAE8260E0426485A1449F9B85F4A247063AAD54 |
| \\\\mso-arch01\\digarch\\DA-2009-001\\objects\\minutes\\wp\\BD9509.wpd | 59761 | 1/2/2009 12:24:53 PM | AB86C6E36BC622FCE88B391D872956BBB859E1AD62108AA04D8F5CD9B3FCA5F7 |

… (1,215 more rows in the original file)

## copyB\_scan\_20261104.tsv

[Open the file](inputs/copyB_scan_20261104.tsv) · table, 200 KB

| #host=btm-store02 root=/srv/digarch-replica scan\_start=2026-11-04T04:00:02Z scan\_end=2026-11-04T13:26:48Z |   |   |   |
|---|---|---|---|
| sha256 | bytes | mtime\_utc | path |
| 4b575ed218d723b86958512fd9589d2767a752392d84dfba3d57600f3b950bec | 54072 | 2008-08-20T21:02:00Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1997\_02.doc |
| 243085406b640f56a08f886e146795aaea9756a26f19d5daac0fd3b20914d11b | 49777 | 2008-08-06T13:56:25Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1997\_05.doc |
| 77ea01a378720b66cce54cb3326bda9a3a66c0db897619e13ccefaa84c5d54c8 | 266336 | 2008-09-12T16:40:37Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1997\_09.doc |
| df6ceeb66195dbd4d88e23fbd23eda7fbf4e3ab77e4677bb2886b5208e9396c4 | 254320 | 2009-02-11T17:55:47Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1998\_02.doc |
| 9d006ed18f5d842b6fdb4c17d8a79756bdcb3cf93813b465b0cfff58cd2cdc9b | 174865 | 2008-09-30T16:15:08Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1998\_05.doc |
| 99deeed764385869b756e46db3db9e5d0f5a2e705e0d2eb62e21776d72b52e3d | 58869 | 2008-10-09T18:26:38Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1998\_09.doc |
| e744f1619af66a53088900b547b1fbeb37974372c8a80df5db45ecffd57cf0d9 | 223597 | 2009-02-16T13:38:56Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1999\_02.doc |
| efa5bfcddd2616e83ccc7a2aada1242bef115c232728d25fa3cc3b973606ae5c | 117956 | 2008-09-02T19:53:54Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1999\_05.doc |
| d416663c33b250d98981dc47f2ceaed84902a0798f41be21c63cb37ee125ca6a | 182542 | 2008-10-20T20:11:45Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_1999\_09.doc |
| e9c948b6351b53eb584950b2237a42e93b73db002d8870ab7fcb492b91a3ed09 | 221008 | 2009-03-30T12:25:11Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_2000\_02.doc |
| 6901f015eea51bf717e5e59c783149986cb32622bdb11025840e8f08c35f1bb9 | 145075 | 2008-10-16T17:21:03Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_2000\_05.doc |
| 68f7658914fc0b988e02e5fd78d256b97ecbab09da3e765804080a3c44162123 | 94445 | 2008-11-26T15:11:41Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_2000\_09.doc |
| 31d4fa86ffaf655a6bd2a095424a3f9cf937eb9a864c58371fac8be021754fa2 | 128716 | 2008-12-08T20:23:17Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_2001\_02.doc |
| df445ca823665684c35cc2057003402f244f12b861aed66a7274de65e26b2150 | 77359 | 2009-01-12T19:48:32Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_2001\_05.doc |
| 524e628228e96c14bf049baef5d7f98db2476b666b1a9393ab91214f3b3ad565 | 252020 | 2008-08-07T20:00:40Z | /srv/digarch-replica/DA-2009-001/objects/minutes/word/BD\_2001\_09.doc |
| b1309b7ffe004c65054f3eaac6ff01aba7854596c838e9f4fb6f2996ce2e52b9 | 17231 | 2008-09-15T19:21:31Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD8902.wpd |
| d3b8cd192e6faaea912d8c6fe478606691fad34649e81de414ae1a123e2bcf40 | 38721 | 2009-04-01T16:42:46Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD8905.wpd |
| 7ba6cea2651602a242271db98a91ca5349dba64c2e98d6f01687eaa487f36f95 | 48152 | 2008-08-07T12:06:30Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD8909.wpd |
| c0b9700645f273fe26dc2a52837bb4d2df8b7ba684fcf0847e995cb0053ed970 | 20356 | 2009-04-14T20:07:45Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9002.wpd |
| e13d260e004b2ebb3c009a456e15e2f446fb0389e733aae9b74deeea9b7e501c | 59669 | 2009-03-23T21:10:45Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9005.wpd |
| 43a8a99db09d889b461a6b331e7e7fb5bd7f4c1421c928cb130da66ff1f8266a | 51174 | 2008-11-17T16:55:57Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9009.wpd |
| 2297e82ee71ffd394f8be71fa3ea5954f2865206d5f1fef2944b770ee63564a8 | 49712 | 2008-09-30T16:11:20Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9102.wpd |
| c6af78a107a070daf81b460ac0e88259ff76cb84a9e272f00aee01558f3a748f | 50729 | 2008-09-25T17:46:27Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9105.wpd |
| 8d806e3c9171e9f8386f892c8f3e6acfed02e9ca8ac4014c48f9e2789cb77761 | 52765 | 2008-08-29T15:03:40Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9109.wpd |
| f45fd0587d175eff0d60805ced9ed5695bc80637689eafcae17df2132a89e527 | 23427 | 2009-02-16T17:41:05Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9202.wpd |
| 1e1181445cf11702a3df10425d4b38a39d86159af65e6a15d855393197e94aa0 | 16769 | 2008-08-08T18:52:54Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9205.wpd |
| 0fd4e3da9a875ad0cd8b5598c134ec4111e8b81fbb9ecf1873dd5692ec632b0f | 53081 | 2008-09-26T20:33:43Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9209.wpd |
| 5159e961a559d051a4e3ae3e66551a48ac0f0c196ab0ed1edbf8d342d51d0b33 | 38223 | 2008-09-08T17:46:29Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9302.wpd |
| 03c2ee7617f9f696e00b66e66b13d39c205e2ad1b7dbe71548c6327c5bf51067 | 26756 | 2008-09-05T20:09:19Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9305.wpd |
| cab7e0a2a3c44fa152a074144f20815f78518fdbd299b096a590108bd2c9ce97 | 49758 | 2008-12-18T16:19:37Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9309.wpd |
| 5c81b6cce744300660a19042b063a1f04b4391b1962787578793d47c8d62291c | 50643 | 2009-03-16T18:49:27Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9402.wpd |
| cb809d5c27a8fb3b0bcb1b7b35d9d120a619b91ede03405000691608d521ea3b | 10474 | 2008-08-28T16:15:28Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9405.wpd |
| 25e98a3cdff7ca64c5612c8801595fab6fa90a38cf26929f00ddfacdc561567c | 9244 | 2009-01-08T15:13:01Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9409.wpd |
| 7dd4e074113a4dede76ceba2e5c740664a30c87e6169377efaa2a5adb9bca81b | 57327 | 2008-10-08T11:56:34Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9502.wpd |
| c44f5746510182cb15017f4a8aae8260e0426485a1449f9b85f4a247063aad54 | 63529 | 2008-09-18T17:56:08Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9505.wpd |
| ab86c6e36bc622fce88b391d872956bbb859e1ad62108aa04d8f5cd9b3fca5f7 | 59761 | 2009-01-02T19:24:53Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9509.wpd |
| 2bcc963b1d64a2c4a0d665bf0e8aaf3fcb324ea54618d233eab90b98df9c5ecc | 40499 | 2008-10-03T18:31:02Z | /srv/digarch-replica/DA-2009-001/objects/minutes/wp/BD9602.wpd |
| f46fed7eece34efa7658e121f115617f2b0717ae7f6ed86986a3a4fedbc9fbf9 | 362739 | 2026-09-23T18:55:43Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD8902.pdf |
| f1436c2da92881769a448cadb8bb256a7f9e8dfc4dbf58d3d8929e7329033fe4 | 308789 | 2026-09-23T21:08:43Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD8905.pdf |
| 413deb3b6837c4b84a7d7604ebfb1497359e54d686d91e8ab47bb90463dd864b | 295596 | 2026-09-23T17:45:59Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD8909.pdf |
| 2e2561d2880d6c67968909774509ce2d5e3a772ab272acb096f4063b2ca9bf55 | 231968 | 2026-09-23T17:19:52Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9002.pdf |
| fbfc1bc2ada399dcf2d8fd69f2d44b1ea6f5e8bc73570db32ce422409f182b5c | 216731 | 2026-09-23T15:25:57Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9005.pdf |
| de88a50ef0cc600111300068036e33b5371f83c4a67f97e769803f96c754ed54 | 355528 | 2026-09-23T18:21:52Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9009.pdf |
| 51d3ac3216e046ba669b2dd783555a3dc9b9572b71d9f42a4bf7595324a5bb5a | 149036 | 2026-09-23T20:41:52Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9102.pdf |
| 08f42ca63f277102a7f0e683d46430f3a12f7288e22f33541db40f937cc64529 | 232097 | 2026-09-23T19:24:26Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9105.pdf |
| c423a8f88448ae6cd74d9c33fd466dcfb334b6d5756ef3184c6a4ba71d2255fe | 80357 | 2026-09-23T20:40:53Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9109.pdf |
| 5d7e2879eef0f48e107098101677096f5f8d175cad5e691ae0781f2648420625 | 49567 | 2026-09-23T21:04:41Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9202.pdf |
| 9df5d7c1a56bf7fd7966b3c4cad11240a9cf121d0a4c7dcddbf32891d4b43fb8 | 179869 | 2026-09-23T18:43:31Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9205.pdf |
| fcae0fe1d077e7b3480440c9cb2ab6c42c60c017f70447f8d309cc42fc803a86 | 111662 | 2026-09-23T17:17:59Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9209.pdf |
| f3f838f730a2eb34b770cf391aafa41de0ca5865874347fb72a39844d7292089 | 92051 | 2026-09-23T21:12:52Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9302.pdf |
| 895ecea88a5b2daa514d26a8ddf2e66167868249dcfdee7379e1469b29003726 | 114336 | 2026-09-23T17:08:43Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9305.pdf |
| de995945c438987de347ce78ffd2d2c68b8509b6f54c260d1cec28043aef43ce | 291226 | 2026-09-23T15:53:04Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9309.pdf |
| 4b9a8da079b19042962e314b9b620c61b2814b1657e3e3baf1f6bf6698f5e367 | 128322 | 2026-09-23T20:22:53Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9402.pdf |
| 9d7c50ff4aa48d57f55faf06a39db9b09c0ff18cf5513e514c4bd96639d2006e | 124920 | 2026-09-23T20:27:45Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9405.pdf |
| 3677dfcfbe11bf1c1ed5502b9f7bb46551a9c769ae7b83ec2a443ac92f7f3e66 | 305207 | 2026-09-23T19:45:26Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9409.pdf |
| 641da1f0d91d483e76850f35d83668a93308a90fbb420d1b90e688b6f3d52341 | 299772 | 2026-09-23T17:15:06Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9502.pdf |
| ed663d57940679367c4766476aa4a8073e2cd2ddc489d1fe60a894684e4e2d02 | 329077 | 2026-09-23T18:11:13Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9505.pdf |
| 362961f354fcadc55eb20525b1c8759abebb9904794fe4065c858e0ebf1cb418 | 376691 | 2026-09-23T21:18:21Z | /srv/digarch-replica/DA-2009-001/objects/minutes/pdfa/BD9509.pdf |

… (1,215 more rows in the original file)

## droid\_new\_files\_2026Q4.csv

[Open the file](inputs/droid_new_files_2026Q4.csv) · CSV table, 57 KB

| ID | PARENT\_ID | URI | FILE\_PATH | NAME | METHOD | STATUS | SIZE | TYPE | EXT | LAST\_MODIFIED | EXTENSION\_MISMATCH | SHA256\_HASH | FORMAT\_COUNT | PUID | MIME\_TYPE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 |   | file:/E:/ingest/CL-2026-031/ | E:\\ingest\\CL-2026-031 | CL-2026-031 |   | Done |   | Folder |   | 2026-08-12T08:31:00 | false |   |   |   |   |
| 2 | 1 | file:/E:/ingest/CL-2026-031/DA-2026-008/ | E:\\ingest\\CL-2026-031\\DA-2026-008 | DA-2026-008 |   | Done |   | Folder |   | 2026-08-12T08:32:00 | false |   |   |   |   |
| 3 | 2 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/ | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects | objects |   | Done |   | Folder |   | 2026-08-12T08:33:00 | false |   |   |   |   |
| 4 | 3 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/ | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos | photos |   | Done |   | Folder |   | 2026-08-12T08:34:00 | false |   |   |   |   |
| 5 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_001.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_001.jpg | PR26\_001.jpg | Signature | Done | 3377249 | File | jpg | 2026-07-20T11:21:07 | false | 42f00ebe584a8603378f2dd6598993c15918c820faef391c18044087a354b500 | 1 | fmt/645 | image/jpeg |
| 6 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_002.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_002.jpg | PR26\_002.jpg | Signature | Done | 4817101 | File | jpg | 2026-06-18T07:54:58 | false | 142ba24d18276ad6f34ec3227564ec2f0b1e0888bfd5a1aa78341462f6b1a863 | 1 | fmt/645 | image/jpeg |
| 7 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_003.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_003.jpg | PR26\_003.jpg | Signature | Done | 8208134 | File | jpg | 2026-06-29T12:12:00 | false | 98aecc140479f3a002f3fb0e9eea773e16d600cf1227518bd454e9a805d4f0cc | 1 | fmt/645 | image/jpeg |
| 8 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_004.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_004.jpg | PR26\_004.jpg | Signature | Done | 8417680 | File | jpg | 2026-07-17T09:03:56 | false | 590063f94bb78bda1db55b2346bd41415e59c3a4b9d7596ff5b5cbcc290b6e6c | 1 | fmt/645 | image/jpeg |
| 9 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_005.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_005.jpg | PR26\_005.jpg | Signature | Done | 8064843 | File | jpg | 2026-07-21T17:52:50 | false | f2b82db41028451bcb85d57f0683c01692fd3f2aa79959fa8f6c11ef7495473e | 1 | fmt/645 | image/jpeg |
| 10 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_006.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_006.jpg | PR26\_006.jpg | Signature | Done | 3044788 | File | jpg | 2026-07-21T12:29:47 | false | 107bc92839ac42c2da81162065a18b034d87ee055ea5161cba6714c26ba35d12 | 1 | fmt/645 | image/jpeg |
| 11 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_007.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_007.jpg | PR26\_007.jpg | Signature | Done | 7403877 | File | jpg | 2026-07-07T17:39:00 | false | 96e38c2acc9d4d2bb8addeab5bdbe0a06aa48751bf50c32df1454f82018f41be | 1 | fmt/645 | image/jpeg |
| 12 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_008.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_008.jpg | PR26\_008.jpg | Signature | Done | 5277585 | File | jpg | 2026-06-29T16:52:47 | false | b7c57b15f92b3b4197f28b3fd5309a49a680017afbc1e2795c97fde7959af416 | 1 | fmt/645 | image/jpeg |
| 13 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_009.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_009.jpg | PR26\_009.jpg | Signature | Done | 3203950 | File | jpg | 2026-07-16T17:16:41 | false | e66bd0df76d894bbfd405e1c6d917abc5afb97e7eafb797b9a0f233dcc67e05a | 1 | fmt/645 | image/jpeg |
| 14 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_010.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_010.jpg | PR26\_010.jpg | Signature | Done | 5103522 | File | jpg | 2026-06-26T14:08:07 | false | 80484e7019b99fcdc61e444de70f5f1b3d9d793e569e37467c7caf7e92b7d788 | 1 | fmt/645 | image/jpeg |
| 15 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_011.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_011.jpg | PR26\_011.jpg | Signature | Done | 7946619 | File | jpg | 2026-06-12T15:10:01 | false | 6e0fe6ca3aca1b8ef6e6871b342e8b985838f12d11f062a0f4bfdb46be2ba950 | 1 | fmt/645 | image/jpeg |
| 16 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_012.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_012.jpg | PR26\_012.jpg | Signature | Done | 7437289 | File | jpg | 2026-07-14T13:17:05 | false | 54280912e315e6cbeec4cfbb92ee5690c72364da72b8b556554d9fbe45a7e845 | 1 | fmt/645 | image/jpeg |
| 17 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_013.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_013.jpg | PR26\_013.jpg | Signature | Done | 6473457 | File | jpg | 2026-06-29T07:09:32 | false | ca107e4b077a0a120bf19108aa5a094636d5e2d7b1a7a88a832b1cc3e7030ed4 | 1 | fmt/645 | image/jpeg |
| 18 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_014.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_014.jpg | PR26\_014.jpg | Signature | Done | 7470268 | File | jpg | 2026-07-14T13:13:47 | false | 855d4c7270b96bb512e563ac8c663969540b9eacf5fb56eb1c8362d2847d95ca | 1 | fmt/645 | image/jpeg |
| 19 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_015.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_015.jpg | PR26\_015.jpg | Signature | Done | 3850078 | File | jpg | 2026-06-04T10:33:44 | false | fdb9530b49507b463429d8218d23330673223d826b874727111470ba894390b9 | 1 | fmt/645 | image/jpeg |
| 20 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_016.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_016.jpg | PR26\_016.jpg | Signature | Done | 2100255 | File | jpg | 2026-06-03T07:23:19 | false | 5f68d15772c1cd56d1a93e7435d45973a3236255d080833a5453644a24c9643d | 1 | fmt/645 | image/jpeg |
| 21 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_017.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_017.jpg | PR26\_017.jpg | Signature | Done | 8603445 | File | jpg | 2026-07-23T07:21:25 | false | 66d45255e494a9779ab0f022b7b48be9c46f9f47d7464f8bdbd9cccd06199c10 | 1 | fmt/645 | image/jpeg |
| 22 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_018.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_018.jpg | PR26\_018.jpg | Signature | Done | 8735163 | File | jpg | 2026-07-17T14:46:34 | false | 8bcff167b6cc8b279bbc59a9cd8ea49595f096dfee09c38d710619ccf70d6347 | 1 | fmt/645 | image/jpeg |
| 23 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_019.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_019.jpg | PR26\_019.jpg | Signature | Done | 6953914 | File | jpg | 2026-06-04T10:14:42 | false | f24e7ab5262d4b933ac3687a16fb76133f0c3c2fa61b2edf309c5daaf4b49d6e | 1 | fmt/645 | image/jpeg |
| 24 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_020.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_020.jpg | PR26\_020.jpg | Signature | Done | 8805365 | File | jpg | 2026-07-07T17:15:15 | false | 96a3452c771df34d7263098def8855829cfaa48832990928d5d9faa29fb3dc97 | 1 | fmt/645 | image/jpeg |
| 25 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_021.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_021.jpg | PR26\_021.jpg | Signature | Done | 8081299 | File | jpg | 2026-07-01T09:58:46 | false | a9b07a3ad3fcfe1d4dea8f430139c650596f419fa51dac098f9883dde0940f3f | 1 | fmt/645 | image/jpeg |
| 26 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_022.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_022.jpg | PR26\_022.jpg | Signature | Done | 3832849 | File | jpg | 2026-07-13T16:32:38 | false | 1e80cabc3cc9e022c5c10f6d470d89bfdf37d71848f4a293936ad8d55de0d015 | 1 | fmt/645 | image/jpeg |
| 27 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_023.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_023.jpg | PR26\_023.jpg | Signature | Done | 7735041 | File | jpg | 2026-06-29T17:34:36 | false | c49f2ccaf4e7b645645371b954181b2346df2d1ad97afde1afb56c4994c2d079 | 1 | fmt/645 | image/jpeg |
| 28 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_024.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_024.jpg | PR26\_024.jpg | Signature | Done | 8872470 | File | jpg | 2026-06-15T17:47:15 | false | 8d6d23cc8e581dab75341f500e5d5bedd730045d17bedc3d5c010e48f4d9f3bd | 1 | fmt/645 | image/jpeg |
| 29 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_025.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_025.jpg | PR26\_025.jpg | Signature | Done | 6596074 | File | jpg | 2026-07-16T08:43:18 | false | a26279bb38a33b7e29a8e049fc11efff8b6f9d695a809eeab734042db1e59739 | 1 | fmt/645 | image/jpeg |
| 30 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_026.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_026.jpg | PR26\_026.jpg | Signature | Done | 4486689 | File | jpg | 2026-06-11T10:56:01 | false | b0e25939f7855404e672e4dd6afa8420ca671f3db17259a47d79487366b792f4 | 1 | fmt/645 | image/jpeg |
| 31 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_027.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_027.jpg | PR26\_027.jpg | Signature | Done | 3105184 | File | jpg | 2026-06-18T12:45:10 | false | ec92a00ef4e13592b0311ba5151fa8aadb62499121a653f6ea80adb852965306 | 1 | fmt/645 | image/jpeg |
| 32 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_028.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_028.jpg | PR26\_028.jpg | Signature | Done | 2267557 | File | jpg | 2026-06-08T15:11:28 | false | 701286ad8ad1f60badc14515d0155da094335695b9219728f3c7a54fb7d11c41 | 1 | fmt/645 | image/jpeg |
| 33 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_029.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_029.jpg | PR26\_029.jpg | Signature | Done | 4219841 | File | jpg | 2026-06-26T14:59:39 | false | 59c9a52e8468a06ad57e8617f52849121ec4bc8c4a02de698dc5d88d0d2140ff | 1 | fmt/645 | image/jpeg |
| 34 | 4 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/photos/PR26\_crack\_map.jpg | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\photos\\PR26\_crack\_map.jpg | PR26\_crack\_map.jpg | Signature | Done | 7831441 | File | jpg | 2026-06-29T13:06:51 | true | 378590697d6d9e59899ffc3ab6449e446c528df8dc5415eae651629117314229 | 1 | fmt/11 | image/png |
| 35 | 3 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/readings/ | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\readings | readings |   | Done |   | Folder |   | 2026-08-12T08:34:00 | false |   |   |   |   |
| 36 | 35 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/readings/PR\_piezometers\_2016-2026.xlsx | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\readings\\PR\_piezometers\_2016-2026.xlsx | PR\_piezometers\_2016-2026.xlsx | Container | Done | 254317 | File | xlsx | 2026-06-05T11:51:09 | false | 619e6dac14445147843f0d56420a419de378f12d06aee4a0ba207b078664faf0 | 1 | fmt/214 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |
| 37 | 35 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/readings/PR\_survey\_monuments\_2016-2026.xlsx | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\readings\\PR\_survey\_monuments\_2016-2026.xlsx | PR\_survey\_monuments\_2016-2026.xlsx | Container | Done | 2869850 | File | xlsx | 2026-06-02T17:20:31 | false | 8e1298612dac0a818cddc9c9a80476994751d1813718f95c54d059300d02af3a | 1 | fmt/214 | application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |
| 38 | 35 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/readings/PR\_weir\_flow\_2016-2026.csv | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\readings\\PR\_weir\_flow\_2016-2026.csv | PR\_weir\_flow\_2016-2026.csv | Extension | Done | 370210 | File | csv | 2026-07-09T11:50:35 | false | 4c672b6ea72f78b168108df542b4e048cb33d06103eb74b9abbef7bcf9e965a0 | 1 | x-fmt/18 | text/csv |
| 39 | 3 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/ | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report | report |   | Done |   | Folder |   | 2026-08-12T08:34:00 | false |   |   |   |   |
| 40 | 39 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/01\_inspection\_report.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\01\_inspection\_report.pdf | 01\_inspection\_report.pdf | Signature | Done | 8316936 | File | pdf | 2026-06-15T11:20:24 | false | f58ab0b70c52a566321e9acba3beb70db39c40f229297f2c86fd439c63b46ae2 | 1 | fmt/276 | application/pdf |
| 41 | 39 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/02\_pfma\_update.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\02\_pfma\_update.pdf | 02\_pfma\_update.pdf | Signature | Done | 13237068 | File | pdf | 2026-06-04T08:54:17 | false | 6506c87f35d7a16c61c44a6e2da179b62d74b930d7f4965c87459dfd52d3fb22 | 1 | fmt/276 | application/pdf |
| 42 | 39 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/appendices/ | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\appendices | appendices |   | Done |   | Folder |   | 2026-08-12T08:35:00 | false |   |   |   |   |
| 43 | 42 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/appendices/App\_A\_drawings.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\appendices\\App\_A\_drawings.pdf | App\_A\_drawings.pdf | Signature | Done | 17393679 | File | pdf | 2026-07-10T15:15:46 | false | 6660e0279e02dfc0ee4e53cebd5c663ea2f304c41cfe100e53285ad932b57c25 | 1 | fmt/276 | application/pdf |
| 44 | 42 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/appendices/App\_B\_geology.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\appendices\\App\_B\_geology.pdf | App\_B\_geology.pdf | Signature | Done | 13998295 | File | pdf | 2026-06-15T07:18:01 | false | 1fd6017ec714c41b665ae4146732ffb95f9a08c3e55de7b44c7f64222d6304c4 | 1 | fmt/276 | application/pdf |
| 45 | 42 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/appendices/App\_C\_stability.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\appendices\\App\_C\_stability.pdf | App\_C\_stability.pdf | Signature | Done | 2434068 | File | pdf | 2026-07-23T14:46:55 | false | 362e1c9006a22de6607a41ae06943c07599a5c29abfdd6c897913553e045b8d8 | 1 | fmt/276 | application/pdf |
| 46 | 42 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/appendices/App\_D\_hydrology.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\appendices\\App\_D\_hydrology.pdf | App\_D\_hydrology.pdf | Signature | Done | 15549995 | File | pdf | 2026-06-10T16:54:38 | false | 35fa6ec4bd69b44d517e36697595509d17f59288a2e34744517b664b62ddc01a | 1 | fmt/276 | application/pdf |
| 47 | 42 | file:/E:/ingest/CL-2026-031/DA-2026-008/objects/report/appendices/App\_E\_photo\_log.pdf | E:\\ingest\\CL-2026-031\\DA-2026-008\\objects\\report\\appendices\\App\_E\_photo\_log.pdf | App\_E\_photo\_log.pdf | Signature | Done | 3400637 | File | pdf | 2026-07-03T13:48:48 | false | 7cd3d0ed22b7fdec38e384dd8e342d7c5fc3d7d7479572a4fbe02bfbddb33251 | 1 | fmt/276 | application/pdf |
| 48 |   | file:/E:/ingest/CL-2026-034/ | E:\\ingest\\CL-2026-034 | CL-2026-034 |   | Done |   | Folder |   | 2026-09-15T08:31:00 | false |   |   |   |   |
| 49 | 48 | file:/E:/ingest/CL-2026-034/DA-2016-004/ | E:\\ingest\\CL-2026-034\\DA-2016-004 | DA-2016-004 |   | Done |   | Folder |   | 2026-09-15T08:32:00 | false |   |   |   |   |
| 50 | 49 | file:/E:/ingest/CL-2026-034/DA-2016-004/objects/ | E:\\ingest\\CL-2026-034\\DA-2016-004\\objects | objects |   | Done |   | Folder |   | 2026-09-15T08:33:00 | false |   |   |   |   |
| 51 | 50 | file:/E:/ingest/CL-2026-034/DA-2016-004/objects/drawings/ | E:\\ingest\\CL-2026-034\\DA-2016-004\\objects\\drawings | drawings |   | Done |   | Folder |   | 2026-09-15T08:34:00 | false |   |   |   |   |
| 52 | 51 | file:/E:/ingest/CL-2026-034/DA-2016-004/objects/drawings/PR-1112.tif | E:\\ingest\\CL-2026-034\\DA-2016-004\\objects\\drawings\\PR-1112.tif | PR-1112.tif | Signature | Done | 55965166 | File | tif | 2026-09-14T13:39:46 | false | 2ead40c8b3bb3179e4d9f4e9d8d3a6afb26c1cea5b01d018b113e616510d68e7 | 1 | fmt/353 | image/tiff |
| 53 | 51 | file:/E:/ingest/CL-2026-034/DA-2016-004/objects/drawings/PR-1187.tif | E:\\ingest\\CL-2026-034\\DA-2016-004\\objects\\drawings\\PR-1187.tif | PR-1187.tif | Signature | Done | 83340475 | File | tif | 2026-09-14T11:05:18 | false | 1175ee5dde964885a621d9ad1fcc8bcdffb8b46d667cf38755144124f7da2106 | 1 | fmt/353 | image/tiff |
| 54 | 51 | file:/E:/ingest/CL-2026-034/DA-2016-004/objects/drawings/PR-1188.tif | E:\\ingest\\CL-2026-034\\DA-2016-004\\objects\\drawings\\PR-1188.tif | PR-1188.tif | Signature | Done | 93043325 | File | tif | 2026-09-14T15:08:19 | false | 75725108855ae6ab1a6fc8c4a15ccc336cfabbc49b57487040e0778c31b282cf | 1 | fmt/353 | image/tiff |
| 55 |   | file:/E:/ingest/CL-2026-035/ | E:\\ingest\\CL-2026-035 | CL-2026-035 |   | Done |   | Folder |   | 2026-09-24T08:31:00 | false |   |   |   |   |
| 56 | 55 | file:/E:/ingest/CL-2026-035/DA-2009-001/ | E:\\ingest\\CL-2026-035\\DA-2009-001 | DA-2009-001 |   | Done |   | Folder |   | 2026-09-24T08:32:00 | false |   |   |   |   |
| 57 | 56 | file:/E:/ingest/CL-2026-035/DA-2009-001/objects/ | E:\\ingest\\CL-2026-035\\DA-2009-001\\objects | objects |   | Done |   | Folder |   | 2026-09-24T08:33:00 | false |   |   |   |   |
| 58 | 57 | file:/E:/ingest/CL-2026-035/DA-2009-001/objects/minutes/ | E:\\ingest\\CL-2026-035\\DA-2009-001\\objects\\minutes | minutes |   | Done |   | Folder |   | 2026-09-24T08:34:00 | false |   |   |   |   |
| 59 | 58 | file:/E:/ingest/CL-2026-035/DA-2009-001/objects/minutes/pdfa/ | E:\\ingest\\CL-2026-035\\DA-2009-001\\objects\\minutes\\pdfa | pdfa |   | Done |   | Folder |   | 2026-09-24T08:35:00 | false |   |   |   |   |

… (107 more rows and more columns in the original file)
