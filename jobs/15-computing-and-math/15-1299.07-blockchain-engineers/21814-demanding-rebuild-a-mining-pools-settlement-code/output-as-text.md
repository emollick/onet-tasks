# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## note\_to\_thomas.docx

[Open the file](output/note_to_thomas.docx) · Word document, 40 KB

#### March settlement and the new settlement code

To: Thomas Carpenter, General Manager, Washita Basin Miners Cooperative  
From: Linh Jimenez, Deep Fork Ledger Works  
Date: April 2026

March is worked out in all three coins and is ready to pay once you have settled items 1 to 3 below. The new code gives January and February back exactly, to the byte.

##### What March pays

|                            | **Bitcoin**    | **Litecoin**    | **Dogecoin**  |
|----------------------------|----------------|-----------------|---------------|
| Blocks credited            | 3              | 2               | 6             |
| Block rewards              | 9.52178060     | 12.60980691     | 60,214.64     |
| Carried in from February   | 0.00215250     | \-              | \-            |
| Pool fee kept by the co-op | 0.15506774     | 0.27034617      | 1,292.31      |
| Held, no usable address    | \-             | \-              | 16,304.20     |
| Carried, under the minimum | \-             | 0.31842560      | \-            |
| **To pay now**             | **9.36886536** | **12.02103514** | **42,618.13** |

##### Before payments go out

1.  **The March 19 Dogecoin block is good. Please have Gloria reverse the write-off.** The Litecoin block from that share was orphaned and pays nothing. The Dogecoin block is on the Dogecoin chain, with more than 19,000 blocks on top of it. The two chains judge a block separately. It is worth 10,011.36 DOGE and is in the figures above.

2.  **Two members cannot be paid their Dogecoin yet.** Two Forks Digital (9,297.04 DOGE) gave us its Litecoin address in place of a Dogecoin one. Verden Wellsite Power (7,007.16 DOGE) gave none. I marked both HOLD, as Section 5.5 says. Please ask each for a Dogecoin address. If one arrives before you pay, Noah can add it and run March again. If not, the balance waits for April. Do not try the Litecoin address.

3.  **Gloria should check her wallet import first.** This is the first file with three coins in it. Each payout row names its coin, and the import has to keep them apart. Only the Bitcoin total posts to the clearing account by itself. The Litecoin and Dogecoin totals are hers to book, and so is March Bitcoin, because the automatic run was off on April 2.

##### For the board

- **Hosts have been paid slightly too much, and members too little.** Section 4.5 takes the Host Share after the Pool Fee. The old settle.py took it before. In the three closed files I have, December to February, that moved 0.0248 BTC from eight members to the five hosts. Earlier months are probably the same, back to when hosts were added in November 2023. March follows the Agreement, so hosts will see a little less per block. The closed months are final unless the board votes to reopen them (Amendment 2, C.2). I changed nothing in them. I suggest the board puts its decision in the minutes either way.

- **The founding members’ half fee ends December 31, 2026** (Section 6.2). The code stops it for blocks found after that day. If the board wants to extend it, Noah changes one date.

##### Good to know

- **Two blocks found on March 31 wait for April:** one Bitcoin (3.1351 BTC, 96 of the 100 confirmations it needs) and one Dogecoin (10,034.30 DOGE, 151 of 240).

- **Site S-011 changed hands on March 12.** Shares stay with whoever held the site, so the Bitcoin block of March 22 is split: Hydro Flats gets 0.2195 BTC and Red Slough 0.1266 BTC for that site.

- **The Bitcoin block found late on February 28** is paid in March at the old window and old fee (Amendment 2, A.3).

- **Nobody should run the old settle.py for March.** It would pay 12.40 BTC, not 9.37. It closes the month an hour late now that we are on daylight time, which lets in the March 31 block, and it gives all of S-011 to Red Slough. The member portal runs on a copy of it, so its March page may be wrong until Sandstone Web copies the new folder, including the new “pool” folder inside it. The portal will still show Bitcoin only.

##### How the code is laid out

Noah still runs settle.py with the same commands, and the portal and Gary’s fee script work unchanged. settle.py is now a short front door to a folder called pool:

| **Part**           | **What it does**                                                                                                 |
|--------------------|------------------------------------------------------------------------------------------------------------------|
| config.py          | Every fee, window, minimum and chain rule, with the date each one starts. A fourth coin is one more entry here.  |
| plans.py, month.py | Which blocks count, then balances and payouts. Full pay-per-share would be a second plan beside the present one. |
| agreement.py       | Divides a block as the Agreement is written, in whole base units.                                                |
| rules2023.py       | The old arithmetic, frozen, used only for months that closed before March 31.                                    |
| The rest           | Reading the files, site holders by date, address checks, time, printing.                                         |

“python3 -m unittest” runs all the tests. CODE.txt tells Noah how to install the code, change a fee, add a coin and add a pay plan. I built neither of the last two. Before pay-per-share can be written, the board has to set its rate and say how the co-op keeps its side of the blocks.

##### What I assumed

Amendment 2 is in force as adopted (my copy has blank signature lines). A Dogecoin reward can be spent after 240 confirmations, a Bitcoin or Litecoin one after 100. The stratum server counts Scrypt difficulty in units 65,536 times smaller than the nodes do; I checked this against the nameplate of every Scrypt site. Host percentages come after the fee, as Section 4.5 says; I have not seen the surface agreements.

##### March by payee

| **Payee**                                  | **BTC**    | **LTC**            | **DOGE**      |
|--------------------------------------------|------------|--------------------|---------------|
| M-001 Cogar Ridge Operating LLC            | 0.99028373 | \-                 | \-            |
| M-002 Sugar Creek Gas Gathering LLC        | 0.52929450 | 3.54701716         | 16,831.60     |
| M-003 Lookeba Compression Inc.             | 0.37841062 | \-                 | \-            |
| M-004 Binger Field Services LLC            | 0.69008954 | \-                 | \-            |
| M-005 Two Forks Digital LLC                | 0.57322014 | 1.91497226         | 9,297.04 held |
| M-006 Gracemont Energy Partners LP         | 0.93506396 | \-                 | \-            |
| M-007 Hydro Flats Resources LLC            | 1.30164410 | 0.95085833         | 4,584.94      |
| M-008 Fort Cobb Hash LLC                   | 0.98882797 | \-                 | \-            |
| M-009 Permian Edge Capital LLC             | 1.11301226 | 3.08275231         | 14,817.25     |
| M-010 Anadarko Basin Compute Co.           | 1.03820699 | \-                 | \-            |
| M-011 Cement Field Operating LLC           | 0.20561693 | 1.07828161         | 4,841.90      |
| M-012 Red Slough Infrastructure Fund II LP | 0.12663967 | \-                 | \-            |
| M-013 Verden Wellsite Power LLC            | 0.01610811 | 1.44715347         | 7,007.16 held |
| H-01 Caddo Flat Land LP                    | 0.06777552 | \-                 | \-            |
| H-02 Section 14 Surface Owners             | 0.10580697 | 0.21277468 carried | 1,033.00      |
| H-03 Willow View Ranch LLC                 | 0.17875255 | \-                 | \-            |
| H-04 Pond Creek Land & Cattle Co.          | 0.11698734 | 0.10565092 carried | 509.44        |
| H-05 Boggy Creek School Land Lease         | 0.01312446 | \-                 | \-            |

## settlement\_2026-03.json

[Open the file](output/settlement_2026-03.json) · JSON data, 26 KB

```
{
 "period": "2026-03",
 "closed_at_utc": "2026-04-01T05:00:00Z",
 "blocks": [
  {
   "coin": "BTC",
   "height": 938903,
   "hash": "0000000000000000000266737692d21b1d8f0a59236bb66bb14c8ca79f697e2d",
   "status": "credited"
  },
  {
   "coin": "BTC",
   "height": 940414,
   "hash": "0000000000000000000eea6183a93c6728edc0a921de47aee7a1acd681f2a02f",
   "status": "credited"
  },
  {
   "coin": "BTC",
   "height": 942083,
   "hash": "0000000000000000000ab73be4e2ed992876fd7651d174113ecf54c5c194fd43",
   "status": "credited"
  },
  {
   "coin": "BTC",
   "height": 943295,
   "hash": "0000000000000000000c5fa538e21423cd4367d49ff6533c39305a415a997d7c",
   "status": "pending"
  },
  {
   "coin": "LTC",
   "height": 3071608,
   "hash": "c52824ba36a0852ae7124c15d62514b32e689721559a52df4978e76f769dd457",
   "status": "credited"
  },
  {
   "coin": "LTC",
   "height": 3075717,
   "hash": "8ef21888cc7a2ce9144c9594f21155ba1d177d24f003870be38462c2f4740fc5",
   "status": "orphan"
  },
  {
   "coin": "LTC",
   "height": 3080376,
   "hash": "dc3a7dd447d95a4a888d6d29dfaf36639d33d095183c729a0ab3f3f7706b5298",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6125120,
   "hash": "a8e3bce5a9278599c9fbdbc5c245f6afbba4a51625ce40cabe70162e6715e27f",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6129662,
   "hash": "07baf5a9fa9d5f1916e58b7310dde388e254d2b4a0c9990c92ab5e87e494f1d5",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6135559,
   "hash": "3710b3b4c89ddc6afc91fad74bc1ced32401682dd504d279a3976d2ff167b591",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6144683,
   "hash": "d6f6794aad2c68d39d6e1244babd0fdbebfaf7c2b478ee68942758d1e06db08f",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6148325,
   "hash": "60da9ea1d2c8a682788b7912dec73025dab4779ee33b84142212ec00145b86e9",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6156794,
   "hash": "9b962c87167157229924397d87c18d623fdb76070cdd11ca1ef83fbc5e05ceae",
   "status": "credited"
  },
  {
   "coin": "DOGE",
   "height": 6161665,
   "hash": "100d96736da734a6725db79b0b40c882935f638f9a7db74e701d2a51b5f47733",
   "status": "pending"
  }
 ],
 "lines": [
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-001",
   "member": "M-001",
   "gross": 19919052,
   "fee": 199190,
   "host": 0,
   "net": 19719862
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-002",
   "member": "M-001",
   "gross": 14708708,
   "fee": 147087,
   "host": 1164929,
   "net": 13396692
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-003",
   "member": "M-002",
   "gross": 17857495,
   "fee": 178574,
   "host": 0,
   "net": 17678921
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-004",
   "member": "M-003",
   "gross": 13943458,
   "fee": 139434,
   "host": 1104321,
   "net": 12699703
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-005",
   "member": "M-004",
   "gross": 17088680,
   "fee": 341773,
   "host": 1674690,
   "net": 15072217
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-006",
   "member": "M-004",
   "gross": 8067118,
   "fee": 161342,
   "host": 0,
   "net": 7905776
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-007",
   "member": "M-005",
   "gross": 19617290,
   "fee": 392345,
   "host": 0,
   "net": 19224945
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-008",
   "member": "M-006",
   "gross": 26974376,
   "fee": 539487,
   "host": 3304361,
   "net": 23130528
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-009",
   "member": "M-006",
   "gross": 6183560,
   "fee": 123671,
   "host": 0,
   "net": 6059889
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-010",
   "member": "M-007",
   "gross": 12533356,
   "fee": 250667,
   "host": 0,
   "net": 12282689
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-011",
   "member": "M-007",
   "gross": 40172184,
   "fee": 803443,
   "host": 3936874,
   "net": 35431867
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-012",
   "member": "M-008",
   "gross": 16739451,
   "fee": 334789,
   "host": 0,
   "net": 16404662
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-013",
   "member": "M-009",
   "gross": 39231995,
   "fee": 1176959,
   "host": 0,
   "net": 38055036
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-014",
   "member": "M-010",
   "gross": 21594577,
   "fee": 431891,
   "host": 2645335,
   "net": 18517351
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-015",
   "member": "M-010",
   "gross": 16401318,
   "fee": 328026,
   "host": 0,
   "net": 16073292
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-016",
   "member": "M-011",
   "gross": 7410915,
   "fee": 148218,
   "host": 435761,
   "net": 6826936
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-017",
   "member": "M-008",
   "gross": 18919108,
   "fee": 378382,
   "host": 1854072,
   "net": 16686654
  },
  {
   "coin": "BTC",
   "height": 938903,
   "site": "S-018",
   "member": "M-013",
   "gross": 445582,
   "fee": 8911,
   "host": 0,
   "net": 436671
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-001",
   "member": "M-001",
   "gross": 20273973,
   "fee": 152054,
   "host": 0,
   "net": 20121919
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-002",
   "member": "M-001",
   "gross": 14552656,
   "fee": 109144,
   "host": 1155480,
   "net": 13288032
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-003",
   "member": "M-002",
   "gross": 17672269,
   "fee": 132542,
   "host": 0,
   "net": 17539727
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-004",
   "member": "M-003",
   "gross": 13933995,
   "fee": 104504,
   "host": 1106359,
   "net": 12723132
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-005",
   "member": "M-004",
   "gross": 17211369,
   "fee": 258170,
   "host": 1695319,
   "net": 15257880
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-006",
   "member": "M-004",
   "gross": 7980644,
   "fee": 119709,
   "host": 0,
   "net": 7860935
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-007",
   "member": "M-005",
   "gross": 19244865,
   "fee": 288672,
   "host": 0,
   "net": 18956193
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-008",
   "member": "M-006",
   "gross": 26686582,
   "fee": 400298,
   "host": 3285785,
   "net": 23000499
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-009",
   "member": "M-006",
   "gross": 7738735,
   "fee": 116081,
   "host": 0,
   "net": 7622654
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-010",
   "member": "M-007",
   "gross": 12582334,
   "fee": 188735,
   "host": 0,
   "net": 12393599
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-011",
   "member": "M-007",
   "gross": 39752199,
   "fee": 596282,
   "host": 3915591,
   "net": 35240326
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-012",
   "member": "M-008",
   "gross": 16570237,
   "fee": 248553,
   "host": 0,
   "net": 16321684
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-013",
   "member": "M-009",
   "gross": 37406765,
   "fee": 935169,
   "host": 0,
   "net": 36471596
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-014",
   "member": "M-010",
   "gross": 21525870,
   "fee": 322888,
   "host": 2650372,
   "net": 18552610
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-015",
   "member": "M-010",
   "gross": 16338740,
   "fee": 245081,
   "host": 0,
   "net": 16093659
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-016",
   "member": "M-011",
   "gross": 7357982,
   "fee": 110369,
   "host": 434856,
   "net": 6812757
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-017",
   "member": "M-008",
   "gross": 18566561,
   "fee": 278498,
   "host": 1828806,
   "net": 16459257
  },
  {
   "coin": "BTC",
   "height": 940414,
   "site": "S-018",
   "member": "M-013",
   "gross": 470238,
   "fee": 7053,
   "host": 0,
   "net": 463185
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-001",
   "member": "M-001",
   "gross": 19229983,
   "fee": 144224,
   "host": 0,
   "net": 19085759
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-002",
   "member": "M-001",
   "gross": 14692923,
   "fee": 110196,
   "host": 1166618,
   "net": 13416109
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-003",
   "member": "M-002",
   "gross": 17844636,
   "fee": 133834,
   "host": 0,
   "net": 17710802
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-004",
   "member": "M-003",
   "gross": 13600072,
   "fee": 102000,
   "host": 1079845,
   "net": 12418227
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-005",
   "member": "M-004",
   "gross": 16895700,
   "fee": 253435,
   "host": 1664226,
   "net": 14978039
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-006",
   "member": "M-004",
   "gross": 8054930,
   "fee": 120823,
   "host": 0,
   "net": 7934107
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-007",
   "member": "M-005",
   "gross": 19432361,
   "fee": 291485,
   "host": 0,
   "net": 19140876
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-008",
   "member": "M-006",
   "gross": 26929960,
   "fee": 403949,
   "host": 3315751,
   "net": 23210260
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-009",
   "member": "M-006",
   "gross": 10642198,
   "fee": 159632,
   "host": 0,
   "net": 10482566
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-010",
   "member": "M-007",
   "gross": 13059355,
   "fee": 195890,
   "host": 0,
   "net": 12863465
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-011",
   "member": "M-007",
   "gross": 24763072,
   "fee": 371446,
   "host": 2439162,
   "net": 21952464
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-011",
   "member": "M-012",
   "gross": 14431870,
   "fee": 360796,
   "host": 1407107,
   "net": 12663967
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-012",
   "member": "M-008",
   "gross": 16485564,
   "fee": 247283,
   "host": 0,
   "net": 16238281
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-013",
   "member": "M-009",
   "gross": 37717532,
   "fee": 942938,
   "host": 0,
   "net": 36774594
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-014",
   "member": "M-010",
   "gross": 21714933,
   "fee": 325723,
   "host": 2673651,
   "net": 18715559
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-015",
   "member": "M-010",
   "gross": 16109876,
   "fee": 241648,
   "host": 0,
   "net": 15868228
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-016",
   "member": "M-011",
   "gross": 7475968,
   "fee": 112139,
   "host": 441829,
   "net": 6922000
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-017",
   "member": "M-008",
   "gross": 18919637,
   "fee": 283794,
   "host": 1863584,
   "net": 16772259
  },
  {
   "coin": "BTC",
   "height": 942083,
   "site": "S-018",
   "member": "M-013",
   "gross": 503253,
   "fee": 7548,
   "host": 0,
   "net": 495705
  },
  {
   "coin": "LTC",
   "height": 3071608,
   "site": "S-021",
   "member": "M-002",
   "gross": 190588544,
   "fee": 2382356,
   "host": 0,
   "net": 188206188
  },
  {
   "coin": "LTC",
   "height": 3071608,
   "site": "S-022",
   "member": "M-005",
   "gross": 114466438,
   "fee": 2861660,
   "host": 11160477,
   "net": 100444301
  },
  {
   "coin": "LTC",
   "height": 3071608,
   "site": "S-023",
   "member": "M-009",
   "gross": 171450309,
   "fee": 4286257,
   "host": 0,
   "net": 167164052
  },
  {
   "coin": "LTC",
   "height": 3071608,
   "site": "S-024",
   "member": "M-011",
   "gross": 20301143,
   "fee": 507528,
   "host": 0,
   "net": 19793615
  },
  {
   "coin": "LTC",

… (the rest is in the original file)
```

## washita\_settlement.zip

[Open the file](output/washita_settlement.zip) · ZIP archive, 1.3 MB

```
washita_settlement/fee_scenarios.py  (602 bytes)
washita_settlement/settlement_2026-02.json  (9,950 bytes)
washita_settlement/portal_export.py  (1,400 bytes)
washita_settlement/settle.py  (2,404 bytes)
washita_settlement/README.txt  (3,207 bytes)
washita_settlement/node_export.json  (179,956 bytes)
washita_settlement/CODE.txt  (6,446 bytes)
washita_settlement/settlement_2025-12.json  (8,746 bytes)
washita_settlement/shares.csv  (2,543,792 bytes)
washita_settlement/settlement_2026-01.json  (14,651 bytes)
washita_settlement/roster.json  (9,404 bytes)
washita_settlement/tests/test_outside.py  (3,679 bytes)
washita_settlement/tests/test_agreement.py  (5,145 bytes)
washita_settlement/tests/test_room_to_grow.py  (2,442 bytes)
washita_settlement/tests/__init__.py  (0 bytes)
washita_settlement/tests/helpers.py  (3,415 bytes)
washita_settlement/tests/test_inputs.py  (5,599 bytes)
washita_settlement/tests/test_closed_months.py  (1,043 bytes)
washita_settlement/tests/test_march.py  (3,608 bytes)
washita_settlement/tests/data/settlement_2026-02.json  (9,950 bytes)
washita_settlement/tests/data/node_export.json  (179,956 bytes)
washita_settlement/tests/data/settlement_2025-12.json  (8,746 bytes)
washita_settlement/tests/data/shares.csv  (2,543,792 bytes)
washita_settlement/tests/data/settlement_2026-01.json  (14,651 bytes)
washita_settlement/tests/data/roster.json  (9,404 bytes)
washita_settlement/tests/data/settlement_2026-03.json  (26,529 bytes)
washita_settlement/pool/agreement.py  (2,141 bytes)
washita_settlement/pool/clock.py  (2,057 bytes)
washita_settlement/pool/report.py  (2,963 bytes)
washita_settlement/pool/month.py  (2,661 bytes)
washita_settlement/pool/roster.py  (2,315 bytes)
washita_settlement/pool/config.py  (3,866 bytes)
washita_settlement/pool/__init__.py  (179 bytes)
washita_settlement/pool/shares.py  (3,168 bytes)
washita_settlement/pool/rules2023.py  (2,018 bytes)
washita_settlement/pool/books.py  (2,482 bytes)
washita_settlement/pool/plans.py  (3,603 bytes)
washita_settlement/pool/addresses.py  (2,314 bytes)
```
