# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chippewa\_Bend\_Receipts\_2026-09.pdf

[Open the file](inputs/Chippewa_Bend_Receipts_2026-09.pdf) · PDF, 4 KB

```
Warehouse receipt summary
Chippewa Bend Grain Cooperative
Month ended September 30, 2026 (midnight Central)
Prepared by Millrace Ledger, Minneapolis
1. Open receipts by location, bushels
Location
Receipts
Corn
Soybeans
HRS wheat
Oats
Total
Montevideo
20
536,269.06
71,502.80
72,862.86
-
680,634.72
Granite Falls
23
348,785.94
113,481.75
53,451.42
-
515,719.11
Clara City
25
467,202.84
109,613.28
55,103.00
-
631,919.12
Maynard
5
177,582.02
28,777.04
-
-
206,359.06
Appleton
38
223,565.72
128,955.64
379,935.03
21,532.43
753,988.82
Benson
40
128,738.06
137,769.02
330,441.50
53,397.45
650,346.03
Total
151
1,882,143.64
590,099.53
891,793.81
74,929.88
3,438,966.86
2. Activity in the month, bushels
Corn
Soybeans
HRS wheat
Oats
Total
Open Aug 31
1,758,447.82
279,367.00
775,269.20
41,948.10
2,855,032.12
Issued
703,134.75
326,652.01
413,899.54
46,981.78
1,490,668.08
Loaded out
-463,086.24
-13,260.55
-280,439.71
-14,000.00
-770,786.50
Settled
-115,821.68
-2,658.93
-16,935.22
-
-135,415.83
Corrections, net
-531.01
-
-
-
-531.01
Open Sep 30
1,882,143.64
590,099.53
891,793.81
74,929.88
3,438,966.86
3. Pledged, bushels
Lender
Receipts
Bushels
Prairie Lakes AgCredit
45
2,130,360.58
Commodity Credit Corporation
28
149,898.73
Kandi Valley State Bank
10
42,641.75
Total pledged
83
2,322,901.06
A void and its replacement are shown only under Corrections, not under Issued or Loaded out.
```

## GrainReceipt.abi.json

[Open the file](inputs/GrainReceipt.abi.json) · JSON data, 4 KB

```
{
 "contractName": "GrainReceipt",
 "version": "1.3.0",
 "abi": [
  {
   "type": "event",
   "name": "FacilityRegistered",
   "anonymous": false,
   "inputs": [
    {
     "name": "facilityId",
     "type": "uint16",
     "indexed": true
    },
    {
     "name": "name",
     "type": "string",
     "indexed": false
    }
   ]
  },
  {
   "type": "event",
   "name": "LenderApproved",
   "anonymous": false,
   "inputs": [
    {
     "name": "lender",
     "type": "address",
     "indexed": true
    }
   ]
  },
  {
   "type": "event",
   "name": "Transfer",
   "anonymous": false,
   "inputs": [
    {
     "name": "from",
     "type": "address",
     "indexed": true
    },
    {
     "name": "to",
     "type": "address",
     "indexed": true
    },
    {
     "name": "tokenId",
     "type": "uint256",
     "indexed": true
    }
   ]
  },
  {
   "type": "event",
   "name": "ReceiptIssued",
   "anonymous": false,
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256",
     "indexed": true
    },
    {
     "name": "facilityId",
     "type": "uint16",
     "indexed": true
    },
    {
     "name": "holder",
     "type": "address",
     "indexed": true
    },
    {
     "name": "commodity",
     "type": "uint8",
     "indexed": false
    },
    {
     "name": "bushels",
     "type": "uint256",
     "indexed": false
    },
    {
     "name": "grade",
     "type": "string",
     "indexed": false
    },
    {
     "name": "issueDate",
     "type": "uint32",
     "indexed": false
    }
   ]
  },
  {
   "type": "event",
   "name": "ReceiptPledged",
   "anonymous": false,
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256",
     "indexed": true
    },
    {
     "name": "lender",
     "type": "address",
     "indexed": true
    }
   ]
  },
  {
   "type": "event",
   "name": "PledgeReleased",
   "anonymous": false,
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256",
     "indexed": true
    },
    {
     "name": "lender",
     "type": "address",
     "indexed": true
    }
   ]
  },
  {
   "type": "event",
   "name": "PartialDelivery",
   "anonymous": false,
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256",
     "indexed": true
    },
    {
     "name": "bushels",
     "type": "uint256",
     "indexed": false
    },
    {
     "name": "remaining",
     "type": "uint256",
     "indexed": false
    }
   ]
  },
  {
   "type": "event",
   "name": "ReceiptCancelled",
   "anonymous": false,
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256",
     "indexed": true
    },
    {
     "name": "reason",
     "type": "uint8",
     "indexed": false
    },
    {
     "name": "bushels",
     "type": "uint256",
     "indexed": false
    }
   ]
  },
  {
   "type": "function",
   "name": "totalSupply",
   "stateMutability": "view",
   "inputs": [],
   "outputs": [
    {
     "name": "",
     "type": "uint256"
    }
   ]
  },
  {
   "type": "function",
   "name": "totalBushels",
   "stateMutability": "view",
   "inputs": [],
   "outputs": [
    {
     "name": "",
     "type": "uint256"
    }
   ]
  },
  {
   "type": "function",
   "name": "ownerOf",
   "stateMutability": "view",
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256"
    }
   ],
   "outputs": [
    {
     "name": "",
     "type": "address"
    }
   ]
  },
  {
   "type": "function",
   "name": "pledgeeOf",
   "stateMutability": "view",
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256"
    }
   ],
   "outputs": [
    {
     "name": "",
     "type": "address"
    }
   ]
  },
  {
   "type": "function",
   "name": "bushelsOf",
   "stateMutability": "view",
   "inputs": [
    {
     "name": "tokenId",
     "type": "uint256"
    }
   ],
   "outputs": [
    {
     "name": "",
     "type": "uint256"
    }
   ]
  },
  {
   "type": "function",
   "name": "paused",
   "stateMutability": "view",
   "inputs": [],
   "outputs": [
    {
     "name": "",
     "type": "bool"
    }
   ]
  }
 ]
}
```

## Receipts\_dashboard\_wish\_list.docx

[Open the file](inputs/Receipts_dashboard_wish_list.docx) · Word document, 37 KB

#### Receipts dashboard: what we would like

Chippewa Bend Grain Cooperative  
Debra Andrews, Controller, November 3, 2026

This would replace the monthly PDF. Three of us will use it: me, for month-end; Peggy Fox, our GM, who looks at it for about a minute before the board meeting; and Janet Willis at Prairie Lakes AgCredit, who holds our operating line and wants to see what is pledged to them.

##### What should be on it

1.  **The big numbers.** Open receipts, bushels outstanding, bushels pledged and what percent that is, bushels not pledged. With the change from the prior month-end for each.

2.  **By location.** Bushels outstanding at each elevator, split by commodity, against that elevator’s licensed capacity, with the percent. Count the temporary storage while it is approved. Please be clear that this is receipted grain only. We also have open storage and company grain in the bins that never gets a receipt, so it is not how full the elevator is.

3.  **What moved this month.** Same as section 2 of the PDF: opening, issued, loaded out, settled, corrections, closing, by commodity. Partial load-outs go in loaded out.

4.  **The trend.** Month-end bushels outstanding by commodity, October 2025 through October 2026.

5.  **Pledged, by lender.** Receipts, bushels and dollar value. For value use the posted bid at the location where the grain sits, October 30 close, no haircut. Janet applies her own.

6.  **How old they are.** Open receipts and bushels at 0–30, 31–90, 91–180, 181–365 and over 365 days, counted from the date on the receipt to month-end. List the ones over 365 by number so I can chase them.

7.  **The receipt list.** Every open receipt, one line each: number, location, commodity, grade, bushels, holder, date on the receipt, days open, lender if pledged. I need to search it and sort it.

##### A few other things

- I want to pick a location or a commodity (or both) and have the whole page follow.

- Janet gets the same file we do, so no member names anywhere in it. Member number is fine. Our own receipts can say “Co-op”.

- Our month closes at midnight on the last day, Central time.

- Peggy prints things. Items 1 to 6 should print on letter paper and be readable, two pages at most. The receipt list does not need to print.

- Peggy’s printer is black and white.

- It should open by double-clicking, on an ordinary office PC in Chrome or Edge. Our internet at the elevators comes and goes.

## chippewa\_bend\_reference.xlsx

[Open the file](inputs/chippewa_bend_reference.xlsx) · Excel workbook, 12 KB

**Sheet: Facilities**

| Chippewa Bend Grain Cooperative - licensed locations (from license schedule, rev. 2026-09-21) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Facility ID | Location | License schedule no. | Permanent capacity (bu) | Effective | Temporary storage (bu) | Temp. approved from | Temp. approved through | Notes |
| 1 | Montevideo | CB-01 | 1850000 | 2025-07-01 |   |   |   | Main office |
| 2 | Granite Falls | CB-02 | 1300000 | 2025-07-01 |   |   |   | Superseded by next line |
| 2 | Granite Falls | CB-02-A | 1650000 | 2026-08-17 |   |   |   | New bin added to license |
| 3 | Clara City | CB-03 | 1720000 | 2025-07-01 |   |   |   |   |
| 4 | Maynard | CB-04 | 590000 | 2025-07-01 | 150000 | 2026-09-21 | 2027-03-31 | Ground pile, corn only |
| 5 | Appleton | CB-05 | 1240000 | 2025-07-01 |   |   |   |   |
| 6 | Danvers | CB-06 |   |   |   |   |   | Sold 2024, before go-live. Never on the ledger. |
| 7 | Benson | CB-07 | 1480000 | 2025-07-01 |   |   |   |   |

**Sheet: Commodities**

| Commodity codes used by the receipt contract |   |   |   |
|---|---|---|---|
| Code | Commodity | Short name | Contract unit |
| 1 | Corn | Corn | 0.01 bu |
| 2 | Soybeans | Soybeans | 0.01 bu |
| 3 | Hard red spring wheat | HRS wheat | 0.01 bu |
| 4 | Oats | Oats | 0.01 bu |

**Sheet: Accounts**

| Address book - who is behind each ledger address |   |   |   |   |
|---|---|---|---|---|
| Address | Type | Member no. | Name | Notes |
| 0x9C376436257207bC72a66eE41D4181130296B7B9 | Co-op |   | Chippewa Bend Grain Cooperative | Company-owned grain |
| 0x697AA5fe1109f8247928d8e6286c52aF829Da7bC | Lender |   | Prairie Lakes AgCredit | Co-op operating line |
| 0x11737a738b0Ba792441760d0897768B9FD78e87C | Lender |   | Commodity Credit Corporation (CCC) | Member marketing loans |
| 0xD949f67a9e83E97D0054b714ec9aABAbB3B5D09f | Lender |   | Kandi Valley State Bank | Member loans |
| 0x97C78DB5b6531b919a2cC84C53dC00f82bb17070 | Member | M-1044 | Bunde Farms |   |
| 0x544D34ef81315109DB8ED02646Ae4F11A71F9834 | Member | M-1059 | R &amp; J Sather Farms |   |
| 0x9461E0E65b55102a7E2FCcbc8d310E98cee946dF | Member | M-1068 | Hazel Run Farms |   |
| 0x3C7786a33319334CfFD9920e11F88a2F89F6A765 | Member | M-1088 | Akron Hill Farms |   |
| 0x2FA04B06Cd28A2BF18aE9fA729da7A6C9F6A5887 | Member | M-1107 | Sacred Heart Acres |   |
| 0x4B06f47683e669E8822AAe5aba4CDd3FAFae6133 | Member | M-1139 | Kerkhoven Road Farms |   |
| 0x5D63cbC839Dadfdfe90376a5a6Ff6fd676BD19b6 | Member | M-1147 | Wegdahl Farms |   |
| 0x6E4d1124755cEED69f0Baa078fc4BFfA346e85Cf | Member | M-1173 | Stoneham Acres | Old wallet. New phone 2026-01-14; receipts stay where they were until they close |
| 0x89D08521991B7e943291D030F15dF7e3E9363282 | Member | M-1173 | Stoneham Acres | Current wallet from 2026-01-14 |
| 0x260F8e8b4e161984Da3a4Dee88b96e2Eec5085a7 | Member | M-1207 | Torning Acres |   |
| 0xD6668B53733886E179419f0481Ad204D832Ab4FB | Member | M-1213 | Engebretson Farms |   |
| 0x44b9f90324cB5f6Cbf27E0C5214fdDa133B8e71e | Member | M-1240 | Six Mile Grove Farms |   |
| 0xC7732fa0F88bB2591c76F9DE1f481a39d44D8dF2 | Member | M-1254 | Tunsberg Grain |   |
| 0xBC6758159cE7708Ae8Ce339c6e906384921e3bc6 | Member | M-1268 | Oakridge Farm Partnership |   |
| 0xe856EDF89FD67B93EB7e4016DAdDe0be21c33479 | Member | M-1290 | Palmer Creek Grain |   |
| 0x6dE5868d49353a0BB1283b5BbCd952301edca040 | Member | M-1306 | Artichoke Lake Acres |   |
| 0xeE2E066652A66E9dfFbff4Bd216D341bF661fdF7 | Member | M-1324 | Havelock Acres |   |
| 0x82488F46Ce197EDF60A50295F3caca4221956185 | Member | M-1335 | Dry Weather Creek Farms |   |
| 0x6074CAB8F24872e19996485537E8B1da5a60742E | Member | M-1371 | Bohler Farms |   |
| 0x7E5835d4d804bc390e18e86e7C2A7e00e2EA6507 | Member | M-1387 | Shible Lake Farms |   |
| 0x28974C39679F46FD99e8e4Cd440D50D152F48b1D | Member | M-1421 | Baxter Prairie Farms |   |
| 0xCCa4a5f257a068470f892d742f12Ac4DE82b72ba | Member | M-1433 | Echo Creek Farms |   |
| 0x6D817C22c195D1cf4fB47d6DFf0Cc17BbEE6FD50 | Member | M-1445 | Rheiderland Farms |   |
| 0x7a87A1cF34bce4f0578c816C5a0Ce0cfAfD83763 | Member | M-1453 | Voss &amp; Sons |   |
| 0x87468E92832eE6C882194a5b4545b23806606763 | Member | M-1494 | Louriston Land Co. | Old wallet. New phone 2026-03-09; receipts stay where they were until they close |
| 0xBb57b6518AC9b3Fd23B8d75750BfB2a7F4fCE253 | Member | M-1494 | Louriston Land Co. | Current wallet from 2026-03-09 |
| 0xA0c2ffd4c5576F312D66d179C2ed8356C61AfE19 | Member | M-1530 | Tri-Creek Acres |   |
| 0x136924150e4dF4828cE909fB0b83f46334D03672 | Member | M-1559 | Big Bend Family Farm LLP |   |
| 0x7e253239c596C6A4a6fac3af8c312297A9c47A06 | Member | M-1563 | Lac qui Parle Acres |   |
| 0x51d6d869e33324263F3478879DB576DAc1Bf08bD | Member | M-1568 | Hawk Creek Acres LLC |   |
| 0xcBf4DC6B201E41fd60D0432da545fbc7cD43AF01 | Member | M-1576 | Wood Lake Grain |   |
| 0x09842e60b1d632f507cb31811693582D721390B9 | Member | M-1617 | Crate Creek Farms |   |
| 0xe4730F1002F8e52e30B3609D4250e0B0B0012DD2 | Member | M-1649 | Stony Ridge Dairy |   |
| 0x25CDeB9e8e8C2e9bF61ef06858CE99aA40Dafd4D | Member | M-1685 | Solem Farms |   |
| 0x57b39744D3b82bcF921ca3d7E096ab16a4b92551 | Member | M-1707 | Sparta Ridge Farms |   |
| 0x4c7F7aa180Db4e72fF639B71d7e86Ff6944Aba6f | Member | M-1733 | Camp Release Farms |   |
| 0x3e9b4287294522757d9a8CeFE442BE19d052A11c | Member | M-1748 | Posen Prairie LLC |   |
| 0x46FC702c5cE8B52919a52f003dFBcaD74b17dB8D | Member | M-1752 | Grace Township Farms LLP |   |
| 0xDc9bBC51F6c96E07fBEAE23ab0251A44cc8D06BA | Member | M-1786 | Mandt Family Farms |   |
| 0x2d2A29E5DE5241e2d9227143DF53AAF307060814 | Member | M-1823 | Windom Twp Farms |   |
| 0xE3b18D56F1b88b6C69128B7fD67bACCB054b88d1 | Member | M-1863 | Leenthrop Farms LLC |   |
| 0x4ef7d32411C0a44058c161E8db0fB22d417386Fb | Member | M-1885 | Moyer Farms |   |
| 0xdee978Cb9d95BBDD86427A3A56F77f8a0D67bA88 | Member | M-1910 | Marsh Lake Grain LLC |   |
| 0x5f7e10a7b7D0291747fDee13f10A300ccaed4867 | Member | M-1914 | Normania Farms Inc. | Old wallet. New phone 2026-06-22; receipts stay where they were until they close |
| 0x299F0e9d425668B58C1B77b02181D2274b09E5B3 | Member | M-1914 | Normania Farms Inc. | Current wallet from 2026-06-22 |
| 0xc7f051Ea4692ee8C157C92F5b2b06ACCDaf3d93e | Member | M-1947 | Otrey Farms |   |
| 0x2f459dCA9Ae254CcCc3aE3926E4fa0ddE972b731 | Member | M-1974 | Wang Prairie Farms |   |
| 0x5983B111bbd46fA48b2DAF4d8cBd78f1229c5582 | Member | M-1988 | Hantho Farms |   |
| 0x3f35D8a97836384a79159bE804cfB968612de024 | Member | M-2013 | Nordby Land &amp; Cattle |   |
| 0x5f00744D6cFb3043Da1872401F6f482B60D54C6A | Member | M-2024 | Rosewood Acres |   |
| 0x479aE0115EA90e3333461362814d6bb4a88eE50e | Member | M-2051 | Stony Run Farms LLC |   |
| 0xf7E6bcDF2C2E544239A0b9cA2c3f281dA8Ca4856 | Member | M-2073 | Milan Flats Farm |   |
| 0x560B766F759be375915B7Dc8be54D63903d23532 | Member | M-2086 | Minnesota Falls Farms |   |
| 0x82559162F8675f1eE0681a44C2ac0e27960B1572 | Member | M-2091 | Lindquist Grain Farms |   |

… (5 more rows in the original file)

**Sheet: Bids 2026-10-30**

| Posted cash bids at the close, Friday 2026-10-30, \$/bu |   |   |   |   |   |
|---|---|---|---|---|---|
| Facility ID | Location | Corn | Soybeans | HRS wheat | Oats |
| 1 | Montevideo | 3.94 | 10.12 | 5.58 |   |
| 2 | Granite Falls | 3.96 | 10.15 | 5.55 |   |
| 3 | Clara City | 3.91 | 10.08 | 5.52 |   |
| 4 | Maynard | 3.89 | 10.05 |   |   |
| 5 | Appleton | 3.85 | 10.01 | 5.71 | 3.18 |
| 7 | Benson | 3.87 | 10.03 | 5.69 | 3.22 |

## contract\_state\_2026-10-31.json

[Open the file](inputs/contract_state_2026-10-31.json) · JSON data, 1 KB

```
{
  "note": "Read from node mrl-msp-02 at the last block before month-end midnight, America/Chicago",
  "chainId": 48271,
  "contract": "0x97c2167F75318727F5cb731d5DFaEBCBCb3851D2",
  "blockNumber": 8927279,
  "blockTag": "0x88382f",
  "blockTimeUtc": "2026-11-01T04:59:55Z",
  "calls": [
    {
      "method": "eth_call",
      "function": "totalSupply()",
      "data": "0x18160ddd",
      "result": "0x00000000000000000000000000000000000000000000000000000000000000f5",
      "decoded": "245"
    },
    {
      "method": "eth_call",
      "function": "totalBushels()",
      "data": "0x2517edad",
      "result": "0x00000000000000000000000000000000000000000000000000000000236b3457",
      "decoded": "594228311"
    }
  ]
}
```

## event\_export\_notes.md

[Open the file](inputs/event_export_notes.md) · text, 2 KB

# Receipt event export: notes

Daniel Ryan, 4 Nov 2026

**File:** `receipt_events_chippewa_bend.csv`
**Contract:** `GrainReceipt` v1.3.0 at `0x97c2167F75318727F5cb731d5DFaEBCBCb3851D2`, ERC-721, one token per warehouse receipt. Token ID = receipt number.
**Network:** our permissioned Besu network, QBFT, 5-second blocks. Blocks are final when written, so no reorg handling.
**Range:** contract deployment (Aug 2025) through the morning I pulled it, 4 Nov 2026. Everything this customer has ever done is in here, so state at any date can be rebuilt by replay. Order by `block_number`, then `log_index`.

## Reading it

- The indexer pages overlap by a few rows where it resumes, so some rows appear twice, identical. `tx_hash` + `log_index` is the unique key.
- `block_time_utc` is UTC. The co-op works in Central time.
- `bushels` and `remaining` are integers in hundredths of a bushel.
- Addresses are lower case here and checksummed in the reference workbook.

## Events

| Event | What it means |
|---|---|
| `ReceiptIssued` | New receipt. `issueDate` (yyyymmdd) is the date on the receipt itself. For the 2-3 Sept 2025 go-live load that is the original paper date, so it is earlier than the block. |
| `Transfer` | Standard ERC-721. Also fires from the zero address on issue and to the zero address on cancel. The ones in between are real changes of holder. |
| `ReceiptPledged` / `PledgeReleased` | Lien on / lien off. The holder does not change. A pledged receipt is locked: no transfer, delivery or cancel until released. |
| `PartialDelivery` | Part of the grain loaded out. Receipt stays open for `remaining`. |
| `ReceiptCancelled` | Receipt closed for whatever bushels were left on it. `reason`: 1 = loaded out, 2 = settled (sold to the co-op), 3 = voided and replaced. |
| `FacilityRegistered` / `LenderApproved` | Setup, once, Aug 2025. |

Reason 3 is how the elevator fixes a mistake on a receipt. The void and the replacement are in the same transaction. The replacement gets a new number and keeps the original `issueDate`.

## Check

`contract_state_2026-10-31.json` is what the contract itself reported at the last block of October. A replay should land on it exactly.

## Where it runs

Dennis does month-end on `mrl-ops-01`: Python 3.12 with pandas, openpyxl and jinja2, and Node 22. No outbound internet from that box.

## millrace\_logo.svg

[Open the file](inputs/millrace_logo.svg) · drawing (SVG), 1 KB

```
Millrace 
   LEDGER
```

## receipt\_events\_chippewa\_bend.csv

[Open the file](inputs/receipt_events_chippewa_bend.csv) · CSV table, 977 KB

| block\_number | block\_time\_utc | tx\_hash | log\_index | contract | event\_name | args |
|---|---|---|---|---|---|---|
| 1366122 | 2025-08-20T15:23:30Z | 0xd62250788deb09e2bbefd0b64a3c0a962dc6bc94e8c79829c36df3f64ecb44ed | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | FacilityRegistered | {"facilityId":1,"name":"Montevideo"} |
| 1366122 | 2025-08-20T15:23:30Z | 0xd62250788deb09e2bbefd0b64a3c0a962dc6bc94e8c79829c36df3f64ecb44ed | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | FacilityRegistered | {"facilityId":2,"name":"Granite Falls"} |
| 1366122 | 2025-08-20T15:23:30Z | 0xd62250788deb09e2bbefd0b64a3c0a962dc6bc94e8c79829c36df3f64ecb44ed | 2 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | FacilityRegistered | {"facilityId":3,"name":"Clara City"} |
| 1366122 | 2025-08-20T15:23:30Z | 0xd62250788deb09e2bbefd0b64a3c0a962dc6bc94e8c79829c36df3f64ecb44ed | 3 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | FacilityRegistered | {"facilityId":4,"name":"Maynard"} |
| 1366122 | 2025-08-20T15:23:30Z | 0xd62250788deb09e2bbefd0b64a3c0a962dc6bc94e8c79829c36df3f64ecb44ed | 4 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | FacilityRegistered | {"facilityId":5,"name":"Appleton"} |
| 1366122 | 2025-08-20T15:23:30Z | 0xd62250788deb09e2bbefd0b64a3c0a962dc6bc94e8c79829c36df3f64ecb44ed | 5 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | FacilityRegistered | {"facilityId":7,"name":"Benson"} |
| 1369390 | 2025-08-20T19:55:50Z | 0x4547f987a5c5919d59a24878c54254cd79c5bb071645315c63220572a64f94a7 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | LenderApproved | {"lender":"0x697aa5fe1109f8247928d8e6286c52af829da7bc"} |
| 1369390 | 2025-08-20T19:55:50Z | 0x4547f987a5c5919d59a24878c54254cd79c5bb071645315c63220572a64f94a7 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | LenderApproved | {"lender":"0x11737a738b0ba792441760d0897768b9fd78e87c"} |
| 1369390 | 2025-08-20T19:55:50Z | 0x4547f987a5c5919d59a24878c54254cd79c5bb071645315c63220572a64f94a7 | 2 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | LenderApproved | {"lender":"0xd949f67a9e83e97d0054b714ec9aababb3b5d09f"} |
| 1589179 | 2025-09-02T13:11:35Z | 0x983cb6570b5398cf1d4f30259d33fe1b10e7addf72adbe042cd3922bb4498520 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1001"} |
| 1589179 | 2025-09-02T13:11:35Z | 0x983cb6570b5398cf1d4f30259d33fe1b10e7addf72adbe042cd3922bb4498520 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1001","facilityId":1,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":2,"bushels":"3371290","grade":"US 1 Y","issueDate":20250804} |
| 1589234 | 2025-09-02T13:16:10Z | 0xe42229ac984915e4535a05c7e1781ba5386da9e4baa91bb47891a3cba353082c | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x25cdeb9e8e8c2e9bf61ef06858ce99aa40dafd4d","tokenId":"1002"} |
| 1589234 | 2025-09-02T13:16:10Z | 0xe42229ac984915e4535a05c7e1781ba5386da9e4baa91bb47891a3cba353082c | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1002","facilityId":2,"holder":"0x25cdeb9e8e8c2e9bf61ef06858ce99aa40dafd4d","commodity":1,"bushels":"924576","grade":"US 2 YC","issueDate":20250113} |
| 1589314 | 2025-09-02T13:22:50Z | 0x79abd99f6cf5ef01e69148a803594ba7021966aa8494f5037deab291c328df33 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x82488f46ce197edf60a50295f3caca4221956185","tokenId":"1003"} |
| 1589314 | 2025-09-02T13:22:50Z | 0x79abd99f6cf5ef01e69148a803594ba7021966aa8494f5037deab291c328df33 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1003","facilityId":2,"holder":"0x82488f46ce197edf60a50295f3caca4221956185","commodity":2,"bushels":"301625","grade":"US 1 Y","issueDate":20250812} |
| 1589541 | 2025-09-02T13:41:45Z | 0x21641adc9c04a56caea92b806844f4d325a9419e02d15f0ddd757fe4cef91c91 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x3c7786a33319334cffd9920e11f88a2f89f6a765","tokenId":"1004"} |
| 1589541 | 2025-09-02T13:41:45Z | 0x21641adc9c04a56caea92b806844f4d325a9419e02d15f0ddd757fe4cef91c91 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1004","facilityId":7,"holder":"0x3c7786a33319334cffd9920e11f88a2f89f6a765","commodity":1,"bushels":"908359","grade":"US 1 YC","issueDate":20250626} |
| 1589683 | 2025-09-02T13:53:35Z | 0xdd3c0d9344be9abb60034f5626ef76cdd438540e41f6c5929ec5552358c7250a | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0xe3b18d56f1b88b6c69128b7fd67baccb054b88d1","tokenId":"1005"} |
| 1589683 | 2025-09-02T13:53:35Z | 0xdd3c0d9344be9abb60034f5626ef76cdd438540e41f6c5929ec5552358c7250a | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1005","facilityId":7,"holder":"0xe3b18d56f1b88b6c69128b7fd67baccb054b88d1","commodity":1,"bushels":"380545","grade":"US 2 YC","issueDate":20250623} |
| 1589884 | 2025-09-02T14:10:20Z | 0x3412e56695f6e57e761a7f95cc3eea17a9c8571fc74b486fb7ac361388d4d289 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1006"} |
| 1589884 | 2025-09-02T14:10:20Z | 0x3412e56695f6e57e761a7f95cc3eea17a9c8571fc74b486fb7ac361388d4d289 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1006","facilityId":5,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":3,"bushels":"1862788","grade":"US 1 DNS","issueDate":20250715} |
| 1589936 | 2025-09-02T14:14:40Z | 0x43a9c98f3022bcbe17d30ab53081f9852893000f0719b1e6dde1244d35853504 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x6e4d1124755ceed69f0baa078fc4bffa346e85cf","tokenId":"1007"} |
| 1589936 | 2025-09-02T14:14:40Z | 0x43a9c98f3022bcbe17d30ab53081f9852893000f0719b1e6dde1244d35853504 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1007","facilityId":5,"holder":"0x6e4d1124755ceed69f0baa078fc4bffa346e85cf","commodity":1,"bushels":"1340061","grade":"US 2 YC","issueDate":20250508} |
| 1590170 | 2025-09-02T14:34:10Z | 0x1814b0cccbd12fb534a089b71d67bcc20a96dba1a5124e7218bf02aa49707642 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x3e9b4287294522757d9a8cefe442be19d052a11c","tokenId":"1008"} |
| 1590170 | 2025-09-02T14:34:10Z | 0x1814b0cccbd12fb534a089b71d67bcc20a96dba1a5124e7218bf02aa49707642 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1008","facilityId":7,"holder":"0x3e9b4287294522757d9a8cefe442be19d052a11c","commodity":1,"bushels":"749723","grade":"US 2 YC","issueDate":20250124} |
| 1590641 | 2025-09-02T15:13:25Z | 0x7ce7a454ad3f9545bc482c82b9b5a3b10011ca6814407acac775d89239148c7a | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x7e5835d4d804bc390e18e86e7c2a7e00e2ea6507","tokenId":"1009"} |
| 1590641 | 2025-09-02T15:13:25Z | 0x7ce7a454ad3f9545bc482c82b9b5a3b10011ca6814407acac775d89239148c7a | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1009","facilityId":7,"holder":"0x7e5835d4d804bc390e18e86e7c2a7e00e2ea6507","commodity":1,"bushels":"484713","grade":"US 2 YC","issueDate":20250627} |
| 1590727 | 2025-09-02T15:20:35Z | 0x6407188d12f533764b53f124ae1a648185aaf3c7688744d3685418d99043cc2d | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0xbc7483e4b31b0e673e19b636e6b328ff84f58ec3","tokenId":"1010"} |
| 1590727 | 2025-09-02T15:20:35Z | 0x6407188d12f533764b53f124ae1a648185aaf3c7688744d3685418d99043cc2d | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1010","facilityId":3,"holder":"0xbc7483e4b31b0e673e19b636e6b328ff84f58ec3","commodity":2,"bushels":"480105","grade":"US 1 Y","issueDate":20250127} |
| 1590755 | 2025-09-02T15:22:55Z | 0x7e49b729d98a82c90148fb7400f5bd1ca8dc423e236f8657c284e5d141bcc8b7 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1011"} |
| 1590755 | 2025-09-02T15:22:55Z | 0x7e49b729d98a82c90148fb7400f5bd1ca8dc423e236f8657c284e5d141bcc8b7 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1011","facilityId":3,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":1,"bushels":"6500000","grade":"US 2 YC","issueDate":20250612} |
| 1590806 | 2025-09-02T15:27:10Z | 0xb3af4aad99975d9c6c04340727a499f717df2717bc66f6c76b1569abb2b4f765 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0xe856edf89fd67b93eb7e4016dadde0be21c33479","tokenId":"1012"} |
| 1590806 | 2025-09-02T15:27:10Z | 0xb3af4aad99975d9c6c04340727a499f717df2717bc66f6c76b1569abb2b4f765 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1012","facilityId":4,"holder":"0xe856edf89fd67b93eb7e4016dadde0be21c33479","commodity":3,"bushels":"270673","grade":"US 2 DNS","issueDate":20250805} |
| 1590912 | 2025-09-02T15:36:00Z | 0x3d0bcb219e3000d1cd24d0c468fbd7ab2027e7b7abeb49957e5882c1ece4c008 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1013"} |
| 1590912 | 2025-09-02T15:36:00Z | 0x3d0bcb219e3000d1cd24d0c468fbd7ab2027e7b7abeb49957e5882c1ece4c008 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1013","facilityId":3,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":2,"bushels":"1735230","grade":"US 2 Y","issueDate":20250623} |
| 1591034 | 2025-09-02T15:46:10Z | 0xfec502b6c3c784a7cf34e38bb15b0cd93cdafdbc2c9b9a18b98e3b2605ec08c8 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x560b766f759be375915b7dc8be54d63903d23532","tokenId":"1014"} |
| 1591034 | 2025-09-02T15:46:10Z | 0xfec502b6c3c784a7cf34e38bb15b0cd93cdafdbc2c9b9a18b98e3b2605ec08c8 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1014","facilityId":4,"holder":"0x560b766f759be375915b7dc8be54d63903d23532","commodity":3,"bushels":"503975","grade":"US 1 DNS","issueDate":20250402} |
| 1591090 | 2025-09-02T15:50:50Z | 0x2ef1daa0f590dd02c5a3a3773f2ceb2589be25a60949e3ac0689f4028c228629 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x479ae0115ea90e3333461362814d6bb4a88ee50e","tokenId":"1015"} |
| 1591090 | 2025-09-02T15:50:50Z | 0x2ef1daa0f590dd02c5a3a3773f2ceb2589be25a60949e3ac0689f4028c228629 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1015","facilityId":3,"holder":"0x479ae0115ea90e3333461362814d6bb4a88ee50e","commodity":1,"bushels":"704220","grade":"US 3 YC","issueDate":20250708} |
| 1591396 | 2025-09-02T16:16:20Z | 0x98bcddac99970d9623d736462f1f96709d2e86b348c0e8601e1ee2fff6e4ee49 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x5f7e10a7b7d0291747fdee13f10a300ccaed4867","tokenId":"1016"} |
| 1591396 | 2025-09-02T16:16:20Z | 0x98bcddac99970d9623d736462f1f96709d2e86b348c0e8601e1ee2fff6e4ee49 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1016","facilityId":3,"holder":"0x5f7e10a7b7d0291747fdee13f10a300ccaed4867","commodity":3,"bushels":"394211","grade":"US 1 DNS","issueDate":20250714} |
| 1591917 | 2025-09-02T16:59:45Z | 0x09f29298b5f54278642b29f20b4163e650abcd1eafcb33edd0fae37aac0a83a2 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x4c7f7aa180db4e72ff639b71d7e86ff6944aba6f","tokenId":"1017"} |
| 1591917 | 2025-09-02T16:59:45Z | 0x09f29298b5f54278642b29f20b4163e650abcd1eafcb33edd0fae37aac0a83a2 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1017","facilityId":5,"holder":"0x4c7f7aa180db4e72ff639b71d7e86ff6944aba6f","commodity":1,"bushels":"716823","grade":"US 2 YC","issueDate":20250825} |
| 1592044 | 2025-09-02T17:10:20Z | 0x4cf7b0f7f4a8730e834dfd0a16f07af2b236720e54088f93d96457698010a2eb | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1018"} |
| 1592044 | 2025-09-02T17:10:20Z | 0x4cf7b0f7f4a8730e834dfd0a16f07af2b236720e54088f93d96457698010a2eb | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1018","facilityId":7,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":2,"bushels":"1713132","grade":"US 1 Y","issueDate":20250721} |
| 1592080 | 2025-09-02T17:13:20Z | 0x8a3f4cad185ff0de0d66a3f37b759db1e1f1a8ec3c47cddcebc127292f0873a7 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1019"} |
| 1592080 | 2025-09-02T17:13:20Z | 0x8a3f4cad185ff0de0d66a3f37b759db1e1f1a8ec3c47cddcebc127292f0873a7 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1019","facilityId":7,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":4,"bushels":"1000000","grade":"US 2 HW","issueDate":20250723} |
| 1592134 | 2025-09-02T17:17:50Z | 0xba26cdad6e3f456ead1005b349db2665bde55739a336aa9093511b217cfd010f | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x82559162f8675f1ee0681a44c2ac0e27960b1572","tokenId":"1020"} |
| 1592134 | 2025-09-02T17:17:50Z | 0xba26cdad6e3f456ead1005b349db2665bde55739a336aa9093511b217cfd010f | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1020","facilityId":2,"holder":"0x82559162f8675f1ee0681a44c2ac0e27960b1572","commodity":1,"bushels":"188350","grade":"US 2 YC","issueDate":20250701} |
| 1592313 | 2025-09-02T17:32:45Z | 0x4eb9c5706ea55fd8df5f6edd7cdaed62cd94870db40859753b18023f312bad74 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x3e9b4287294522757d9a8cefe442be19d052a11c","tokenId":"1021"} |
| 1592313 | 2025-09-02T17:32:45Z | 0x4eb9c5706ea55fd8df5f6edd7cdaed62cd94870db40859753b18023f312bad74 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1021","facilityId":7,"holder":"0x3e9b4287294522757d9a8cefe442be19d052a11c","commodity":2,"bushels":"167909","grade":"US 2 Y","issueDate":20250714} |
| 1592396 | 2025-09-02T17:39:40Z | 0x478129268fa3ff82ec762fa3fd54bf3b2ac62a85757f81bc5c13489f54bea7c0 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1022"} |
| 1592396 | 2025-09-02T17:39:40Z | 0x478129268fa3ff82ec762fa3fd54bf3b2ac62a85757f81bc5c13489f54bea7c0 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1022","facilityId":7,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":4,"bushels":"1400000","grade":"US 2 HW","issueDate":20250421} |
| 1592419 | 2025-09-02T17:41:35Z | 0xa3c276e13664fdad3d20a93b2666935fa49197436825852e469a1058ae17bee6 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1023"} |
| 1592419 | 2025-09-02T17:41:35Z | 0xa3c276e13664fdad3d20a93b2666935fa49197436825852e469a1058ae17bee6 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1023","facilityId":3,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":1,"bushels":"11000000","grade":"US 1 YC","issueDate":20250407} |
| 1592871 | 2025-09-02T18:19:15Z | 0xf1e4c5e71ad7f467a0154cc2342e5dd8e1ae5342c85d396b6e39b0fc03987985 | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x97c78db5b6531b919a2cc84c53dc00f82bb17070","tokenId":"1024"} |
| 1592871 | 2025-09-02T18:19:15Z | 0xf1e4c5e71ad7f467a0154cc2342e5dd8e1ae5342c85d396b6e39b0fc03987985 | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1024","facilityId":1,"holder":"0x97c78db5b6531b919a2cc84c53dc00f82bb17070","commodity":2,"bushels":"167755","grade":"US 1 Y","issueDate":20250714} |
| 1593120 | 2025-09-02T18:40:00Z | 0xf822f3a522ee933dc7725d98faaa7a8369f278471ca886049052ad7385c0d71b | 0 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | Transfer | {"from":"0x0000000000000000000000000000000000000000","to":"0x9c376436257207bc72a66ee41d4181130296b7b9","tokenId":"1025"} |
| 1593120 | 2025-09-02T18:40:00Z | 0xf822f3a522ee933dc7725d98faaa7a8369f278471ca886049052ad7385c0d71b | 1 | 0x97c2167f75318727f5cb731d5dfaebcbcb3851d2 | ReceiptIssued | {"tokenId":"1025","facilityId":1,"holder":"0x9c376436257207bc72a66ee41d4181130296b7b9","commodity":3,"bushels":"6000000","grade":"US 1 DNS","issueDate":20250530} |

… (3,546 more rows in the original file)
