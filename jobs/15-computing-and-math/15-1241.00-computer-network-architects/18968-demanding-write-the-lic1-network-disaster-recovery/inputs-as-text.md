# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_BC-04\_Business\_Impact\_Register\_FY26.xlsx

[Open the file](inputs/01_BC-04_Business_Impact_Register_FY26.xlsx) · Excel workbook, 11 KB

**Sheet: Register**

| Business Impact Analysis - service register FY26 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Corlears Food Markets, Inc. \| Business Continuity Office \| BC-04 rev 7 \| approved 29 May 2026 |   |   |   |   |   |   |   |
| Tiers are as rated by the owning department. See sheet 'Definitions'. |   |   |   |   |   |   |   |
| Service ID | Service | Owning department | Tier | Recovery time objective | Recovery point objective | Replication group | Owner's remarks |
| S01 | Payment authorization switch | Treasury | 1 | 4 h | 5 min | RG1 | Registers hold credit and signature debit offline, up to \$50 a ticket, for 24 h. PIN debit, EBT/SNAP and WIC cannot be taken offline. |
| S02 | Register central services (totals, lookups, returns) | Store Operations | 1 | 4 h | 15 min | RG4 | Registers trade on their last good item file for up to 48 h. |
| S03 | Pharmacy dispensing (RxCore) | Pharmacy | 1 | 4 h | 15 min | RG2 | No paper fallback beyond refills already in the will-call bins. |
| S04 | E-prescription gateway | Pharmacy | 1 | 4 h | 15 min | RG2 | Connects to ScriptBridge. Prescriber can telephone an urgent script. |
| S05 | Online shop and click-and-collect | Digital | 1 | 4 h | 30 min | RG3 | Peak day is Sunday. Orders already picked can be released from the store printout. |
| S06 | Refill portal and mobile app | Pharmacy | 2 | 12 h | 30 min | RG2 | Customers can telephone the pharmacy. |
| S07 | Warehouse management (Bronx and Edison) | Distribution | 2 | 12 h | 15 min | RG4 | Fresh loads leave 18:00 to 02:00. Stores carry about 1.5 days of fresh stock. |
| S08 | Voice picking | Distribution | 2 | 12 h | 60 min | RG4 | Paper pick runs at roughly a third of normal rate. |
| S09 | Store ordering and replenishment | Merchandising | 2 | 12 h | 60 min | RG4 | Order cut-off 14:00. Batch runs 22:00 to 02:00. |
| S10 | Cold-chain temperature monitoring | Food Safety | 3 | 72 h | 60 min | RG4 | Alarms also sound at the case. Central record is what the inspectors ask for. |
| S11 | Route planning and delivery tracking | Distribution | 2 | 12 h | 60 min | RG4 |   |
| S12 | Associate scheduling and time clock | Human Resources | 3 | 72 h | 4 h | RG5 | Clocks store punches for 7 days. |
| S13 | Payroll | Human Resources | 3 | 72 h | 24 h | RG5 | Weekly run is Tuesday. Bank will repeat the prior week's file on request. |
| S14 | Finance ERP | Finance | 3 | 72 h | 24 h | RG5 |   |
| S15 | Price file and shelf-label distribution | Merchandising | 3 | 72 h | 4 h | RG4 | Full file 02:00 to 05:00; small intraday changes. |
| S16 | CCTV central viewing | Asset Protection | 2 | 12 h | 24 h | not replicated | Central wall pulls live streams from stores. Recorders in each store keep 30 days locally. |
| S17 | Digital signage | Marketing | 4 | 14 days | 24 h | not replicated | Screens loop their last playlist. |
| S18 | Store software image distribution | Store Systems | 2 | 12 h | 24 h | RG5 | Rated 2 at the owner's request in 2025 for the register refresh program. About 15 stores a day; no fixed hour. |
| S19 | Loyalty and digital coupons | Marketing | 2 | 12 h | 60 min | RG3 | Without it the register charges shelf price. 61% of baskets carry a card; weekly circular offers are card-only. |
| S20 | Directory and single sign-on (ADFS) | Infrastructure | 1 | 4 h | 15 min | RG5 |   |
| S21 | Database cluster A | Infrastructure | 1 | 4 h | 5 min | RG1 |   |
| S22 | Key management (HSM pair) | Information Security | 3 | 72 h | 24 h | not replicated | Separate pair installed at NJ2. |
| S23 | Network time | Infrastructure | 4 | 14 days | 24 h | not replicated |   |
| S24 | Clinical drug file and interaction screening | Pharmacy | 3 | 72 h | 24 h | RG2 | Vendor updates weekly. |
| S25 | Pharmacy label and leaflet service | Pharmacy | 3 | 72 h | 24 h | RG2 |   |
| S26 | Product catalog | Merchandising | 2 | 12 h | 4 h | RG3 |   |
| S27 | Message bus | Infrastructure | 2 | 12 h | 15 min | RG4 |   |
| S28 | Internal DNS and DHCP | Infrastructure | 1 | 4 h | 60 min | RG5 |   |
| S29 | Telephony call control (stores and pharmacies) | Infrastructure | 2 | 12 h | 24 h | not replicated | Stores keep one analog line each. |
| S30 | Outbound mail relay | Infrastructure | 3 | 72 h | 24 h | not replicated | Mailboxes are hosted by the mail provider. |
| S31 | Intranet | Corporate Communications | 4 | 14 days | 24 h | RG5 |   |
| S32 | Data warehouse | Finance | 3 | 72 h | 24 h | RG5 | Nightly load 01:00 to 05:00. |
| S33 | Backup copy to cloud vault | Infrastructure | 4 | 14 days | 24 h | not replicated | Nightly copy of all production volumes, immutable 35 days. |
| S34 | Remote access VPN and MFA | Infrastructure | 2 | 12 h | 60 min | RG5 |   |
| S35 | Supplier EDI | Merchandising | 3 | 72 h | 4 h | RG4 |   |
| S36 | License server | Infrastructure | 4 | 14 days | 24 h | RG5 |   |
| S37 | Certificate services (internal PKI, revocation) | Information Security | 3 | 72 h | 24 h | RG5 |   |
| S38 | Vendor-managed inventory portal | Merchandising | 3 | 72 h | 24 h | RG3 |   |
| S39 | Pharmacy claims link (NorthPoint) | Pharmacy | 1 | 4 h | 15 min | RG2 | Claims can be held and submitted later; the customer pays cash or waits. |

**Sheet: Definitions**

| Term | Meaning |
|---|---|
| Tier 1 | Trading or patient care stops, or a legal duty is breached, within one shift. |
| Tier 2 | Trading continues with loss or heavy manual work. |
| Tier 3 | Can be carried for up to three days. |
| Tier 4 | Convenience. Restored when effort allows. |
| Recovery time objective | Longest time the service may be unavailable. Measured as set out in BC-02 section 5. |
| Recovery point objective | Largest span of committed data, in time, that may be lost. |
| Replication group | Set of volumes copied together from LIC1 to NJ2. 'Not replicated' means the service runs from equipment or images held separately at NJ2, or has no data worth keeping. |
| Stores in scope | 186 stores open at 1 July 2026, of which 97 have a pharmacy. Two distribution centers. Headquarters at 711 Third Avenue. |

**Sheet: Changes**

| Rev | Date | Change | By |
|---|---|---|---|
| 5 | 2024-06-03 | Annual review. Telephony raised from 3 to 2. | Jacob Brown |
| 6 | 2025-06-12 | Store software image distribution raised from 3 to 2 at request of Store Systems. | Jacob Brown |
| 7 | 2026-05-29 | Annual review. Pharmacy claims link listed separately. Departments confirmed their own ratings; no cross-check between departments this year. | Jacob Brown |

## 02\_Service\_Dependencies\_and\_Traffic.xlsx

[Open the file](inputs/02_Service_Dependencies_and_Traffic.xlsx) · Excel workbook, 14 KB

**Sheet: Dependencies**

| Service dependencies - discovery export, reconciled with service owners June 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| hard = the service cannot start or run without it. soft = the service runs with reduced function. |   |   |   |   |   |
| Service ID | Service | Needs (ID) | Needs | Type | Remark |
| S01 | Payment authorization switch | S21 | Database cluster A | hard | Transaction log and routing tables |
| S01 | Payment authorization switch | S22 | Key management (HSM pair) | hard | PIN translation and card data keys |
| S01 | Payment authorization switch | S28 | Internal DNS and DHCP | hard |   |
| S02 | Register central services (totals, lookups, returns) | S21 | Database cluster A | hard |   |
| S02 | Register central services (totals, lookups, returns) | S27 | Message bus | hard | Totals and returns travel on the bus |
| S02 | Register central services (totals, lookups, returns) | S20 | Directory and single sign-on (ADFS) | hard | Supervisor override sign-on |
| S02 | Register central services (totals, lookups, returns) | S15 | Price file and shelf-label distribution | soft | Uses last good item file |
| S02 | Register central services (totals, lookups, returns) | S19 | Loyalty and digital coupons | soft | Shelf price if absent |
| S03 | Pharmacy dispensing (RxCore) | S21 | Database cluster A | hard |   |
| S03 | Pharmacy dispensing (RxCore) | S20 | Directory and single sign-on (ADFS) | hard | Pharmacist sign-on |
| S03 | Pharmacy dispensing (RxCore) | S24 | Clinical drug file and interaction screening | hard | RxCore will not release a fill without screening |
| S03 | Pharmacy dispensing (RxCore) | S25 | Pharmacy label and leaflet service | hard | Label must print before verification step |
| S03 | Pharmacy dispensing (RxCore) | S39 | Pharmacy claims link (NorthPoint) | soft | Claim can be queued |
| S03 | Pharmacy dispensing (RxCore) | S29 | Telephony call control (stores and pharmacies) | soft |   |
| S04 | E-prescription gateway | S03 | Pharmacy dispensing (RxCore) | hard |   |
| S04 | E-prescription gateway | S37 | Certificate services (internal PKI, revocation) | hard | Mutual TLS; revocation check fails closed |
| S05 | Online shop and click-and-collect | S20 | Directory and single sign-on (ADFS) | hard |   |
| S05 | Online shop and click-and-collect | S21 | Database cluster A | hard |   |
| S05 | Online shop and click-and-collect | S26 | Product catalog | hard | No catalog, no basket |
| S05 | Online shop and click-and-collect | S01 | Payment authorization switch | hard | Card-not-present authorization |
| S05 | Online shop and click-and-collect | S19 | Loyalty and digital coupons | soft |   |
| S05 | Online shop and click-and-collect | S30 | Outbound mail relay | soft | Order confirmations |
| S06 | Refill portal and mobile app | S03 | Pharmacy dispensing (RxCore) | hard |   |
| S06 | Refill portal and mobile app | S20 | Directory and single sign-on (ADFS) | hard |   |
| S06 | Refill portal and mobile app | S30 | Outbound mail relay | soft |   |
| S07 | Warehouse management (Bronx and Edison) | S21 | Database cluster A | hard |   |
| S07 | Warehouse management (Bronx and Edison) | S27 | Message bus | hard |   |
| S07 | Warehouse management (Bronx and Edison) | S11 | Route planning and delivery tracking | soft |   |
| S08 | Voice picking | S07 | Warehouse management (Bronx and Edison) | hard |   |
| S08 | Voice picking | S36 | License server | hard | Checks out a license per headset at shift start; no grace period |
| S09 | Store ordering and replenishment | S27 | Message bus | hard |   |
| S09 | Store ordering and replenishment | S21 | Database cluster A | hard |   |
| S09 | Store ordering and replenishment | S35 | Supplier EDI | hard | Supplier orders and acknowledgements |
| S09 | Store ordering and replenishment | S32 | Data warehouse | soft | Forecast; falls back to last week's |
| S10 | Cold-chain temperature monitoring | S27 | Message bus | hard |   |
| S10 | Cold-chain temperature monitoring | S30 | Outbound mail relay | soft | Alarm mail |
| S11 | Route planning and delivery tracking | S07 | Warehouse management (Bronx and Edison) | hard |   |
| S11 | Route planning and delivery tracking | S34 | Remote access VPN and MFA | soft |   |
| S12 | Associate scheduling and time clock | S20 | Directory and single sign-on (ADFS) | hard |   |
| S13 | Payroll | S12 | Associate scheduling and time clock | hard |   |
| S13 | Payroll | S14 | Finance ERP | hard |   |
| S14 | Finance ERP | S21 | Database cluster A | hard |   |
| S14 | Finance ERP | S20 | Directory and single sign-on (ADFS) | hard |   |
| S15 | Price file and shelf-label distribution | S21 | Database cluster A | hard |   |
| S15 | Price file and shelf-label distribution | S27 | Message bus | soft |   |
| S16 | CCTV central viewing | S20 | Directory and single sign-on (ADFS) | hard |   |
| S17 | Digital signage | S26 | Product catalog | soft |   |
| S18 | Store software image distribution | S20 | Directory and single sign-on (ADFS) | hard |   |
| S19 | Loyalty and digital coupons | S21 | Database cluster A | hard |   |
| S19 | Loyalty and digital coupons | S27 | Message bus | hard |   |
| S20 | Directory and single sign-on (ADFS) | S23 | Network time | hard | Kerberos tolerance is five minutes |
| S20 | Directory and single sign-on (ADFS) | S28 | Internal DNS and DHCP | hard |   |
| S21 | Database cluster A | S28 | Internal DNS and DHCP | hard |   |
| S21 | Database cluster A | S20 | Directory and single sign-on (ADFS) | hard | Service accounts |
| S24 | Clinical drug file and interaction screening | S21 | Database cluster A | hard |   |
| S25 | Pharmacy label and leaflet service | S20 | Directory and single sign-on (ADFS) | soft | Local service account |
| S26 | Product catalog | S15 | Price file and shelf-label distribution | hard | Price is read at publish and at basket |

… (14 more rows in the original file)

**Sheet: Hourly traffic**

| Traffic between data center and outside (stores, warehouses, HQ, public), Mbps by clock hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 95th percentile, busier direction, measured on the wire with tunnel overhead, 8 June to 5 July 2026. Column 17 = 17:00 to 17:59. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Traffic inside the data center and LIC1-NJ2 replication are excluded. Services showing 0 have no outside traffic. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Service ID | Service | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 |
| S33 | Backup copy to cloud vault | 309 | 311 | 301 | 315 | 305 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S05 | Online shop and click-and-collect | 43 | 26 | 18 | 13 | 17 | 25 | 51 | 77 | 104 | 119 | 125 | 134 | 137 | 135 |
| S16 | CCTV central viewing | 127 | 131 | 130 | 126 | 125 | 131 | 129 | 130 | 125 | 125 | 129 | 127 | 125 | 131 |
| S02 | Register central services (totals, lookups, returns) | 12 | 9 | 8 | 8 | 12 | 24 | 48 | 64 | 73 | 75 | 80 | 90 | 101 | 94 |
| S18 | Store software image distribution | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 98 | 96 | 96 | 98 | 95 | 96 |
| S17 | Digital signage | 8 | 8 | 9 | 8 | 8 | 8 | 83 | 83 | 84 | 84 | 86 | 84 | 85 | 83 |
| S15 | Price file and shelf-label distribution | 8 | 9 | 72 | 71 | 71 | 9 | 9 | 8 | 9 | 9 | 8 | 9 | 9 | 9 |
| S32 | Data warehouse | 3 | 3 | 3 | 3 | 3 | 3 | 7 | 19 | 45 | 59 | 64 | 66 | 59 | 62 |
| S03 | Pharmacy dispensing (RxCore) | 4 | 4 | 4 | 4 | 4 | 4 | 6 | 22 | 44 | 58 | 62 | 64 | 59 | 56 |
| S19 | Loyalty and digital coupons | 6 | 5 | 4 | 4 | 6 | 13 | 24 | 33 | 37 | 41 | 44 | 49 | 52 | 49 |
| S09 | Store ordering and replenishment | 57 | 57 | 15 | 15 | 15 | 14 | 15 | 15 | 14 | 15 | 15 | 15 | 15 | 14 |
| S29 | Telephony call control (stores and pharmacies) | 3 | 3 | 3 | 3 | 3 | 3 | 5 | 18 | 36 | 48 | 51 | 53 | 47 | 47 |
| S08 | Voice picking | 44 | 41 | 27 | 18 | 13 | 11 | 13 | 16 | 15 | 15 | 15 | 15 | 15 | 17 |
| S26 | Product catalog | 10 | 6 | 4 | 3 | 4 | 6 | 12 | 19 | 26 | 29 | 32 | 32 | 33 | 32 |
| S07 | Warehouse management (Bronx and Edison) | 38 | 36 | 22 | 15 | 11 | 9 | 12 | 13 | 13 | 14 | 13 | 13 | 13 | 15 |
| S14 | Finance ERP | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 11 | 26 | 36 | 39 | 39 | 33 | 37 |
| S34 | Remote access VPN and MFA | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 11 | 25 | 34 | 35 | 36 | 31 | 34 |
| S06 | Refill portal and mobile app | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 12 | 24 | 30 | 31 | 33 | 30 | 30 |
| S20 | Directory and single sign-on (ADFS) | 3 | 2 | 2 | 2 | 3 | 6 | 11 | 15 | 17 | 18 | 19 | 22 | 23 | 22 |
| S01 | Payment authorization switch | 2 | 2 | 2 | 2 | 2 | 4 | 9 | 12 | 13 | 14 | 15 | 17 | 19 | 18 |
| S27 | Message bus | 2 | 2 | 1 | 2 | 2 | 5 | 9 | 12 | 13 | 15 | 15 | 17 | 18 | 18 |
| S24 | Clinical drug file and interaction screening | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 6 | 13 | 17 | 17 | 18 | 16 | 16 |
| S30 | Outbound mail relay | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 5 | 13 | 17 | 18 | 18 | 16 | 17 |
| S11 | Route planning and delivery tracking | 16 | 15 | 10 | 7 | 5 | 4 | 5 | 6 | 6 | 6 | 5 | 5 | 6 | 6 |
| S25 | Pharmacy label and leaflet service | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 10 | 13 | 13 | 14 | 13 | 12 |
| S31 | Intranet | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 10 | 13 | 14 | 14 | 12 | 13 |
| S12 | Associate scheduling and time clock | 1 | 1 | 1 | 1 | 1 | 2 | 5 | 7 | 7 | 8 | 8 | 9 | 10 | 9 |
| S04 | E-prescription gateway | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 8 | 8 | 9 | 8 | 8 |
| S38 | Vendor-managed inventory portal | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 6 | 8 | 9 | 9 | 8 | 8 |
| S28 | Internal DNS and DHCP | 1 | 1 | 1 | 1 | 1 | 2 | 3 | 4 | 5 | 5 | 6 | 6 | 7 | 6 |
| S35 | Supplier EDI | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 4 | 6 | 6 | 6 | 5 | 6 |
| S39 | Pharmacy claims link (NorthPoint) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 4 | 6 | 6 | 6 | 5 | 5 |
| S13 | Payroll | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 4 | 5 | 5 | 5 | 5 | 5 |
| S10 | Cold-chain temperature monitoring | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| S37 | Certificate services (internal PKI, revocation) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 3 |
| S22 | Key management (HSM pair) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S23 | Network time | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S36 | License server | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| S21 | Database cluster A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

## 03\_Core\_Circuit\_Inventory.xlsx

[Open the file](inputs/03_Core_Circuit_Inventory.xlsx) · Excel workbook, 10 KB

**Sheet: Inventory**

| Core circuit inventory - data centers, headquarters and distribution centers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Owner: Larry Petrov, Telecommunications \| last reconciled to carrier invoices 2 July 2026 \| store access lines are in the Store WAN Register |   |   |   |   |   |   |   |   |   |
| Circuit | Carrier | Carrier circuit ID | Service | Site | Rate (Mbps) | Address | Diverse (Y/N) | Term ends | Remarks |
| LIC1-INT-A | Meridian Lightpath | MLP/IPX/208114 | Internet, BGP | LIC1 | 10000 | 31-08 Hunters Point Ave, LIC | Y | 31 Jan 2028 | AS64499 |
| LIC1-INT-B | Tristate Fiber Networks | TFN-DIA-55102 | Internet, BGP | LIC1 | 10000 | 31-08 Hunters Point Ave, LIC | Y | 30 Sep 2027 | AS64496 |
| DCI-1 | Tristate Fiber Networks | TFN-EPL-55118 | Point-to-point Ethernet, LIC1 to NJ2 | LIC1 / NJ2 | 1000 | both ends | n/a | 30 Sep 2027 | Replication and inter-site routing. Shaped to 800 Mbps by carrier. |
| NJ2-INT-A | Tristate Fiber Networks | TFN-DIA-55119 | Internet, BGP | NJ2 | 1000 | 200 Circle Drive North, Piscataway | Y | 30 Sep 2027 | AS64496. See agreement TFN-MSA-0917 for recovery terms. |
| NJ2-INT-B | Meridian Lightpath | MLP/IPX/211870 | Internet, BGP | NJ2 | 1000 | 200 Circle Drive North, Piscataway | Y | 31 Jan 2028 | AS64499. Second carrier, own entrance and riser at NJ2. Added March 2025 on the LIC1 master order. |
| HQ-INT-A | Meridian Lightpath | MLP/DIA/190233 | Internet | HQ | 1000 | 711 Third Avenue, New York | Y | 31 Jan 2028 | Tunnels to LIC1 and NJ2 hubs |
| HQ-INT-B | City Cable Business | CCB-7710-4431 | Internet | HQ | 1000 | 711 Third Avenue, New York | Y | Monthly | Tunnels to LIC1 and NJ2 hubs |
| HQ-LIC-1 | Meridian Lightpath | MLP/EPL/190241 | Point-to-point Ethernet, HQ to LIC1 | HQ / LIC1 | 2000 | both ends | n/a | 31 Jan 2028 |   |
| BRX-INT-A | Tristate Fiber Networks | TFN-DIA-55140 | Internet | Bronx DC | 500 | 1290 Halleck Street, Bronx | Y | 30 Sep 2027 | Tunnels to LIC1 and NJ2 hubs |
| BRX-INT-B | City Cable Business | CCB-7712-0086 | Internet | Bronx DC | 300 | 1290 Halleck Street, Bronx | Y | Monthly | Tunnels to LIC1 and NJ2 hubs |
| EDI-INT-A | Tristate Fiber Networks | TFN-DIA-55141 | Internet | Edison DC | 500 | 45 Mill Road, Edison | Y | 30 Sep 2027 | Tunnels to LIC1 and NJ2 hubs |
| EDI-INT-B | Local exchange carrier | 32.LGGS.004417 | Internet | Edison DC | 200 | 45 Mill Road, Edison | Y | Monthly | Tunnels to LIC1 and NJ2 hubs |

**Sheet: Design layout records**

| Design layout records supplied by carriers |   |   |   |   |   |
|---|---|---|---|---|---|
| Where From and To are the same, the row is the port on which the service is delivered. No records held for City Cable or local exchange lines. |   |   |   |   |   |
| Circuit | Section | From | To | Facility | Record date |
| LIC1-INT-A | 1 | LGCYNYHC | LGCYNY44 | In-building fiber, riser 2 | 2024-10-02 |
| LIC1-INT-A | 2 | LGCYNY44 | LGCYNY44 | IP port, mlp-pe1.lgc | 2024-10-02 |
| LIC1-INT-B | 1 | LGCYNYHC | LGCYNY07 | Cable TFN-L-118, Hunters Point Ave manhole 6 | 2024-10-02 |
| LIC1-INT-B | 2 | LGCYNY07 | NYCMNY83 | Wave | 2024-10-02 |
| LIC1-INT-B | 3 | NYCMNY83 | NYCMNY83 | IP port, cr3.nyc | 2024-10-02 |
| DCI-1 | 1 | LGCYNYHC | LGCYNY07 | Cable TFN-L-118, Hunters Point Ave manhole 6 | 2024-10-02 |
| DCI-1 | 2 | LGCYNY07 | NYCMNY83 | Wave | 2024-10-02 |
| DCI-1 | 3 | NYCMNY83 | NWRKNJ18 | Wave, Hudson crossing south | 2024-10-02 |
| DCI-1 | 4 | NWRKNJ18 | PSWYNJ12 | Wave | 2024-10-02 |
| DCI-1 | 5 | PSWYNJ12 | PSWYNJCP | Cable TFN-P-402, entrance A | 2024-10-02 |
| NJ2-INT-A | 1 | PSWYNJCP | PSWYNJ12 | Cable TFN-P-402, entrance A | 2024-10-02 |
| NJ2-INT-A | 2 | PSWYNJ12 | NWRKNJ18 | Wave | 2024-10-02 |
| NJ2-INT-A | 3 | NWRKNJ18 | NWRKNJ18 | IP port, cr1.nwk | 2024-10-02 |
| NJ2-INT-B | 1 | PSWYNJCP | PSWYNJ04 | Leased local loop, entrance B | 2025-03-11 |
| NJ2-INT-B | 2 | PSWYNJ04 | NWRKNJ02 | Wave | 2025-03-11 |
| NJ2-INT-B | 3 | NWRKNJ02 | NYCMNY54 | Wave, Hudson crossing north | 2025-03-11 |
| NJ2-INT-B | 4 | NYCMNY54 | LGCYNY44 | Wave, East River | 2025-03-11 |
| NJ2-INT-B | 5 | LGCYNY44 | LGCYNY44 | IP port, mlp-pe2.lgc | 2025-03-11 |
| HQ-INT-A | 1 | NYCMNYHQ | NYCMNY54 | Cable MLP-M-77 | 2024-10-02 |
| HQ-INT-A | 2 | NYCMNY54 | NYCMNY54 | IP port, mlp-pe4.nyc | 2024-10-02 |
| HQ-LIC-1 | 1 | NYCMNYHQ | NYCMNY54 | Cable MLP-M-77 | 2024-10-02 |
| HQ-LIC-1 | 2 | NYCMNY54 | LGCYNY44 | Wave, East River | 2024-10-02 |
| HQ-LIC-1 | 3 | LGCYNY44 | LGCYNYHC | In-building fiber, riser 2 | 2024-10-02 |
| BRX-INT-A | 1 | BRNXNYDC | BRNXNY11 | Cable TFN-B-031 | 2024-10-02 |
| BRX-INT-A | 2 | BRNXNY11 | NYCMNY83 | Wave | 2024-10-02 |
| BRX-INT-A | 3 | NYCMNY83 | NYCMNY83 | IP port, cr3.nyc | 2024-10-02 |
| EDI-INT-A | 1 | EDSNNJDC | PSWYNJ12 | Cable TFN-E-009 | 2024-10-02 |
| EDI-INT-A | 2 | PSWYNJ12 | NWRKNJ18 | Wave | 2024-10-02 |
| EDI-INT-A | 3 | NWRKNJ18 | NWRKNJ18 | IP port, cr1.nwk | 2024-10-02 |

**Sheet: Location codes**

| Code | Location | Use |
|---|---|---|
| BRNXNY11 | 880 Garrison Ave, Bronx | Tristate node |
| BRNXNYDC | 1290 Halleck St, Bronx | Bronx distribution center |
| EDSNNJDC | 45 Mill Rd, Edison | Edison distribution center |
| LGCYNY07 | 43-40 Crescent St, Long Island City | Tristate node |
| LGCYNY44 | 31-08 Hunters Point Ave, 2 Fl, Long Island City | Meridian node |
| LGCYNYHC | 31-08 Hunters Point Ave, 3 Fl, Long Island City | Corlears LIC1 |
| NWRKNJ02 | 160 Halsted St, Newark | Meridian node |
| NWRKNJ18 | 75 Commerce Ct, Newark | Tristate node |
| NYCMNY54 | 348 Hudson Sq, New York | Meridian node |
| NYCMNY83 | 19 Beaver Ct, New York | Tristate node |
| NYCMNYHQ | 711 Third Ave, New York | Corlears headquarters |
| PSWYNJ04 | 12 Stelton Plaza, Piscataway | Local exchange office |
| PSWYNJ12 | 900 Centennial Ct, Piscataway | Tristate node |
| PSWYNJCP | 200 Circle Dr N, Piscataway | Raritan Colocation, Corlears cage NJ2 |

## 04\_Tristate\_Agreement\_TFN-MSA-0917\_Schedules\_C-D.pdf

[Open the file](inputs/04_Tristate_Agreement_TFN-MSA-0917_Schedules_C-D.pdf) · PDF, 4 KB

```
TFN-MSA-0917 / Schedules C and D / Amendment 2, effective 1 October 2024
Page 1
Tristate Fiber Networks, Inc.
Master Services Agreement TFN-MSA-0917 with Corlears Food Markets, Inc.
Extract: Schedule C (Internet Routing) and Schedule D (Recovery Site Terms)
Schedule C. Internet Routing
C.1 The Customer shall exchange routes with Tristate (AS64496) by BGP at each Port listed in Table C-1.
C.2 Tristate shall accept from the Customer at each Port only the prefixes listed against that Port in Table
C-1. Other announcements are discarded.
Port
Circuit
Customer AS
Accepted prefixes
cr3.nyc
TFN-DIA-55102 (LIC1)
64500
198.51.100.0/24
cr1.nwk
TFN-DIA-55119 (NJ2)
64510
203.0.113.0/24
C.3 A change to Table C-1 requires a signed request and a letter of authority for the address block from an
officer of the Customer. Changes are made within three Business Days of receipt of both. Business Days are
Monday to Friday other than federal holidays. The Network Operations Center does not make routing policy
changes outside that process.
C.4 Tristate may apply generally accepted routing security practice, including origin validation, to routes
received from customers and peers, and may vary that practice on notice given on its website.
C.5 Tristate does not guarantee acceptance by third-party networks of any route announced by the Customer.
Schedule D. Recovery Site Terms
D.1 Circuit TFN-DIA-55119 at 200 Circle Drive North, Piscataway is provided at a committed rate of 1
Gbps on a 1000BASE-LX hand-off.
D.2 On receipt of a Recovery Order the committed rate shall be raised to 2 Gbps within 24 hours. Recovery
Orders are accepted at any hour on any day by telephone to the Network Operations Center, confirmed by
email within one hour.
D.3 A Recovery Order may be placed only by a person named in Table D-1.
Authorized person
Position
Added
Larry Petrov
Manager, Telecommunications
14 Feb 2022
D.4 The raised rate is delivered on a 10GBASE-LR hand-off. Tristate's side is installed. The Customer shall
have a compatible port and optic ready at the demarcation and shall move its own patch. Until the patch is
moved, the circuit continues at 1 Gbps on the existing hand-off.
D.5 The raised rate may be kept for up to 90 days in any period of 12 months. It may be ordered for a test on
10 Business Days' notice, twice a year, at no charge.
D.6 A Recovery Order need not follow an outage. The Customer may place one in anticipation of an event
that it reasonably expects to disable its principal data center.
D.7 Circuit TFN-EPL-55118 (LIC1 to NJ2) is outside this Schedule. If either end is destroyed or
inaccessible, the circuit shall be re-provided to a new address on standard terms. The standard interval is 60
to 90 days.
Service credits, limitation of liability and definitions are in the body of the Agreement and are not reproduced here.
```

## 05\_NJ2\_running\_configs\_2026-07-06.txt

[Open the file](inputs/05_NJ2_running_configs_2026-07-06.txt) · text, 28 KB

```
Corlears Food Markets, Inc. - NJ2 network device configurations
Nightly collection, 6 July 2026. Secrets removed at export. Store routers and LIC1 devices are in separate files.

================================================================================
NJ2-EDGE-1   show running-config   collected 2026-07-06 02:11 by cfgbackup
================================================================================
!
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NJ2-EDGE-1
!
boot-start-marker
boot-end-marker
!
logging buffered 512000 informational
enable secret 9 <removed>
!
aaa new-model
!
aaa group server tacacs+ CFM-TAC
 server name LIC-ISE-1
 server name LIC-ISE-2
 ip tacacs source-interface Loopback0
!
aaa authentication login default group CFM-TAC local
aaa authentication enable default group CFM-TAC enable
aaa authorization console
aaa authorization config-commands
aaa authorization exec default group CFM-TAC local if-authenticated
aaa authorization commands 1 default group CFM-TAC
aaa authorization commands 15 default group CFM-TAC
aaa accounting exec default start-stop group CFM-TAC
aaa accounting commands 15 default start-stop group CFM-TAC
!
clock timezone EST -5 0
clock summer-time EDT recurring
ip domain name nj2.corlearsfoodmarkets.com
username netadmin-local privilege 15 secret 9 <removed>
!
track 10 interface GigabitEthernet0/0/0 line-protocol
!
interface Loopback0
 ip address 10.40.255.1 255.255.255.255
!
interface GigabitEthernet0/0/0
 description TRISTATE TFN-DIA-55119 1G handoff entrance A
 ip address 192.0.2.2 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip access-group INET-IN in
 negotiation auto
!
interface GigabitEthernet0/0/1
 description to NJ2-FW outside VLAN 900
 ip address 203.0.113.2 255.255.255.0
 standby version 2
 standby 90 ip 203.0.113.1
 standby 90 priority 100
 standby 90 preempt delay minimum 60
 standby 90 track 10 decrement 30
!
interface GigabitEthernet0/0/2
 description iBGP to NJ2-EDGE-2
 ip address 10.40.0.1 255.255.255.252
!
interface TenGigabitEthernet0/0/4
 description spare
 no ip address
 shutdown
!
interface TenGigabitEthernet0/0/5
 description spare
 no ip address
 shutdown
!
router bgp 64510
 bgp router-id 10.40.255.1
 bgp log-neighbor-changes
 neighbor 192.0.2.1 remote-as 64496
 neighbor 192.0.2.1 description TRISTATE
 neighbor 192.0.2.1 password 7 <removed>
 neighbor 10.40.0.2 remote-as 64510
 neighbor 10.40.0.2 description NJ2-EDGE-2
 !
 address-family ipv4
  network 198.51.100.128 mask 255.255.255.128
  network 203.0.113.0 mask 255.255.255.0
  neighbor 192.0.2.1 activate
  neighbor 192.0.2.1 soft-reconfiguration inbound
  neighbor 192.0.2.1 prefix-list DEFAULT-ONLY in
  neighbor 192.0.2.1 prefix-list TO-ISP out
  neighbor 192.0.2.1 route-map FROM-ISP in
  neighbor 10.40.0.2 activate
  neighbor 10.40.0.2 next-hop-self
 exit-address-family
!
ip prefix-list DEFAULT-ONLY seq 5 permit 0.0.0.0/0
ip prefix-list TO-ISP description NJ2 block and DR service half
ip prefix-list TO-ISP seq 5 permit 203.0.113.0/24
ip prefix-list TO-ISP seq 10 permit 198.51.100.128/25
!
route-map FROM-ISP permit 10
 set local-preference 150
!
ip access-list extended INET-IN
 deny   ip 10.0.0.0 0.255.255.255 any
 deny   ip 172.16.0.0 0.15.255.255 any
 deny   ip 192.168.0.0 0.0.255.255 any
 deny   ip 203.0.113.0 0.0.0.255 any
 permit ip any any
ip access-list standard MGMT-IN
 permit 10.20.9.0 0.0.0.255
 permit 10.40.9.0 0.0.0.255
!
ip ssh version 2
ip tacacs source-interface Loopback0
logging host 10.20.9.40
logging host 10.40.9.40
snmp-server community <removed> RO SNMP-RO
snmp-server location Raritan Colocation cage 14, Piscataway NJ
ntp server 10.20.8.5 prefer
ntp server 10.40.8.5
!
tacacs server LIC-ISE-1
 address ipv4 10.20.9.21
 key 7 <removed>
 timeout 3
tacacs server LIC-ISE-2
 address ipv4 10.20.9.22
 key 7 <removed>
 timeout 3
!
line con 0
 exec-timeout 10 0
 stopbits 1
line vty 0 15
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 transport input ssh
!
end

================================================================================
NJ2-EDGE-2   show running-config   collected 2026-07-06 02:12 by cfgbackup
================================================================================
!
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NJ2-EDGE-2
!
boot-start-marker
boot-end-marker
!
logging buffered 512000 informational
enable secret 9 <removed>
!
aaa new-model
!
aaa group server tacacs+ CFM-TAC
 server name LIC-ISE-1
 server name LIC-ISE-2
 ip tacacs source-interface Loopback0
!
aaa authentication login default group CFM-TAC local
aaa authentication enable default group CFM-TAC enable
aaa authorization console
aaa authorization config-commands
aaa authorization exec default group CFM-TAC local if-authenticated
aaa authorization commands 1 default group CFM-TAC
aaa authorization commands 15 default group CFM-TAC
aaa accounting exec default start-stop group CFM-TAC
aaa accounting commands 15 default start-stop group CFM-TAC
!
clock timezone EST -5 0
clock summer-time EDT recurring
ip domain name nj2.corlearsfoodmarkets.com
username netadmin-local privilege 15 secret 9 <removed>
!
track 10 interface GigabitEthernet0/0/0 line-protocol
!
interface Loopback0
 ip address 10.40.255.2 255.255.255.255
!
interface GigabitEthernet0/0/0
 description MERIDIAN MLP/IPX/211870 1G PE mlp-pe2.lgc, handoff entrance B
 ip address 192.0.2.10 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip access-group INET-IN in
 negotiation auto
!
interface GigabitEthernet0/0/1
 description to NJ2-FW outside VLAN 900
 ip address 203.0.113.3 255.255.255.0
 standby version 2
 standby 90 ip 203.0.113.1
 standby 90 priority 110
 standby 90 preempt delay minimum 60
 standby 90 track 10 decrement 30
!
interface GigabitEthernet0/0/2
 description iBGP to NJ2-EDGE-1
 ip address 10.40.0.2 255.255.255.252
!
interface TenGigabitEthernet0/0/4
 description spare
 no ip address
 shutdown
!
interface TenGigabitEthernet0/0/5
 description spare
 no ip address
 shutdown
!
router bgp 64510
 bgp router-id 10.40.255.2
 bgp log-neighbor-changes
 neighbor 192.0.2.9 remote-as 64499
 neighbor 192.0.2.9 description MERIDIAN
 neighbor 192.0.2.9 password 7 <removed>
 neighbor 10.40.0.1 remote-as 64510
 neighbor 10.40.0.1 description NJ2-EDGE-1
 !
 address-family ipv4
  network 198.51.100.128 mask 255.255.255.128
  network 203.0.113.0 mask 255.255.255.0
  neighbor 192.0.2.9 activate
  neighbor 192.0.2.9 soft-reconfiguration inbound
  neighbor 192.0.2.9 prefix-list DEFAULT-ONLY in
  neighbor 192.0.2.9 prefix-list TO-ISP out
  neighbor 192.0.2.9 route-map FROM-ISP in
  neighbor 10.40.0.1 activate
  neighbor 10.40.0.1 next-hop-self
 exit-address-family
!
ip prefix-list DEFAULT-ONLY seq 5 permit 0.0.0.0/0
ip prefix-list TO-ISP description NJ2 block and DR service half
ip prefix-list TO-ISP seq 5 permit 203.0.113.0/24
ip prefix-list TO-ISP seq 10 permit 198.51.100.128/25
!
route-map FROM-ISP permit 10
 set local-preference 200
!
ip access-list extended INET-IN
 deny   ip 10.0.0.0 0.255.255.255 any
 deny   ip 172.16.0.0 0.15.255.255 any
 deny   ip 192.168.0.0 0.0.255.255 any
 deny   ip 203.0.113.0 0.0.0.255 any
 permit ip any any
ip access-list standard MGMT-IN
 permit 10.20.9.0 0.0.0.255
 permit 10.40.9.0 0.0.0.255
!
ip ssh version 2
ip tacacs source-interface Loopback0
logging host 10.20.9.40
logging host 10.40.9.40
snmp-server community <removed> RO SNMP-RO
snmp-server location Raritan Colocation cage 14, Piscataway NJ
ntp server 10.20.8.5 prefer
ntp server 10.40.8.5
!
tacacs server LIC-ISE-1
 address ipv4 10.20.9.21
 key 7 <removed>
 timeout 3
tacacs server LIC-ISE-2
 address ipv4 10.20.9.22
 key 7 <removed>
 timeout 3
!
line con 0
 exec-timeout 10 0
 stopbits 1
line vty 0 15
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 transport input ssh
!
end

================================================================================
NJ2-CORE-1   show running-config   collected 2026-07-06 02:21 by cfgbackup
================================================================================
!
version 17.6
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NJ2-CORE-1
!
boot-start-marker
boot-end-marker
!
logging buffered 512000 informational
enable secret 9 <removed>
!
aaa new-model
!
aaa group server tacacs+ CFM-TAC
 server name LIC-ISE-1
 server name LIC-ISE-2
 ip tacacs source-interface Vlan409
!
aaa authentication login default group CFM-TAC local
aaa authentication enable default group CFM-TAC enable
aaa authorization console
aaa authorization config-commands
aaa authorization exec default group CFM-TAC local if-authenticated
aaa authorization commands 1 default group CFM-TAC
aaa authorization commands 15 default group CFM-TAC
aaa accounting exec default start-stop group CFM-TAC
aaa accounting commands 15 default start-stop group CFM-TAC
!
username netadmin-local privilege 15 secret 9 <removed>
spanning-tree mode rapid-pvst
spanning-tree vlan 1-4094 priority 4096
!
vlan 201
 name DIRECTORY-DNS-TIME-RADIUS
!
vlan 209
 name MANAGEMENT-SERVERS
!
vlan 220
 name DATABASE
!
vlan 230
 name WEB-AND-PORTAL
!
vlan 231
 name PHARMACY
!
vlan 232
 name PAYMENTS
!
vlan 240
 name DISTRIBUTION-AND-MERCHANDISING
!
vlan 250
 name CORPORATE
!
interface Port-channel1
 description peer NJ2-CORE-2
 switchport mode trunk
!
interface TenGigabitEthernet1/0/1
 description NJ2-FW-1 inside
 switchport mode trunk
!
interface range TenGigabitEthernet1/0/5 - 20
 description ESX and storage heads, dual-homed to both cores
 switchport mode trunk
!
interface GigabitEthernet1/0/47
 description DCI-1 TFN-EPL-55118 to LIC1
 no switchport
 ip address 10.255.0.2 255.255.255.252
 ip ospf network point-to-point
 ip ospf cost 100
!
interface Vlan201
 description Directory, DNS, time, RADIUS - LIC1 range, enable on recovery only
 ip address 10.20.8.2 255.255.255.0
 standby version 2
 standby 201 ip 10.20.8.1
 standby 201 priority 110
 standby 201 preempt
 shutdown
!
interface Vlan209
 description Management servers - LIC1 range, enable on recovery only
 ip address 10.20.9.2 255.255.255.0
 standby version 2
 standby 209 ip 10.20.9.1
 standby 209 priority 110
 standby 209 preempt
 shutdown
!
interface Vlan220
 description Database - LIC1 range, enable on recovery only
 ip address 10.20.20.2 255.255.255.0
 standby version 2
 standby 220 ip 10.20.20.1
 standby 220 priority 110
 standby 220 preempt
 shutdown
!
interface Vlan230
 description Web and portal - LIC1 range, enable on recovery only
 ip address 10.20.30.2 255.255.255.0
 standby version 2
 standby 230 ip 10.20.30.1
 standby 230 priority 110
 standby 230 preempt
 shutdown
!
interface Vlan231
 description Pharmacy - LIC1 range, enable on recovery only
 ip address 10.20.31.2 255.255.255.0
 standby version 2
 standby 231 ip 10.20.31.1
 standby 231 priority 110
 standby 231 preempt
 shutdown
!
interface Vlan232
 description Payments - LIC1 range, enable on recovery only
 ip address 10.20.32.2 255.255.255.0
 standby version 2
 standby 232 ip 10.20.32.1
 standby 232 priority 110
 standby 232 preempt
 shutdown
!
interface Vlan240
 description Distribution and merchandising - LIC1 range, enable on recovery only
 ip address 10.20.40.2 255.255.255.0
 standby version 2
 standby 240 ip 10.20.40.1
 standby 240 priority 110
 standby 240 preempt
 shutdown
!
interface Vlan250
 description Corporate - LIC1 range, enable on recovery only
 ip address 10.20.50.2 255.255.255.0
 standby version 2
 standby 250 ip 10.20.50.1
 standby 250 priority 110
 standby 250 preempt
 shutdown
!
interface Vlan401
 description To NJ2-FW inside
 ip address 10.40.1.4 255.255.255.0
 standby version 2
 standby 401 ip 10.40.1.3
 standby 401 priority 110
!
interface Vlan402
 description To NJ2 hub routers
 ip address 10.40.2.4 255.255.255.0
 standby version 2
 standby 402 ip 10.40.2.1
 standby 402 priority 110
!
interface Vlan408
 description NJ2 infrastructure
 ip address 10.40.8.2 255.255.255.0
 standby version 2
 standby 408 ip 10.40.8.1
 standby 408 priority 110
!
interface Vlan409
 description NJ2 management
 ip address 10.40.9.2 255.255.255.0
 standby version 2
 standby 409 ip 10.40.9.1
 standby 409 priority 110
!
router ospf 10
 router-id 10.40.255.11
 passive-interface default
 no passive-interface Port-channel1
 no passive-interface GigabitEthernet1/0/47
 network 10.20.0.0 0.0.255.255 area 0
 network 10.40.0.0 0.0.255.255 area 0
 network 10.255.0.0 0.0.0.3 area 0
 default-information originate
!
ip route 0.0.0.0 0.0.0.0 10.40.1.1 name NJ2-FW
ip route 10.64.0.0 255.254.0.0 10.40.2.2 name STORES-HUB-1
ip route 10.64.0.0 255.254.0.0 10.40.2.3 10 name STORES-HUB-2
ip access-list standard MGMT-IN
 permit 10.20.9.0 0.0.0.255
 permit 10.40.9.0 0.0.0.255
!
ip ssh version 2
ip tacacs source-interface Vlan409
logging host 10.20.9.40
logging host 10.40.9.40
snmp-server community <removed> RO SNMP-RO
snmp-server location Raritan Colocation cage 14, Piscataway NJ
ntp server 10.20.8.5 prefer
ntp server 10.40.8.5
!
tacacs server LIC-ISE-1
 address ipv4 10.20.9.21
 key 7 <removed>
 timeout 3
tacacs server LIC-ISE-2
 address ipv4 10.20.9.22
 key 7 <removed>
 timeout 3
!
line con 0
 exec-timeout 10 0
 stopbits 1
line vty 0 15
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 transport input ssh
!
end

================================================================================
NJ2-CORE-2   show running-config   collected 2026-07-06 02:22 by cfgbackup
================================================================================
!
version 17.6
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NJ2-CORE-2
!
boot-start-marker
boot-end-marker
!
logging buffered 512000 informational
enable secret 9 <removed>
!
aaa new-model
!
aaa group server tacacs+ CFM-TAC
 server name LIC-ISE-1
 server name LIC-ISE-2
 ip tacacs source-interface Vlan409
!
aaa authentication login default group CFM-TAC local
aaa authentication enable default group CFM-TAC enable
aaa authorization console
aaa authorization config-commands
aaa authorization exec default group CFM-TAC local if-authenticated
aaa authorization commands 1 default group CFM-TAC
aaa authorization commands 15 default group CFM-TAC
aaa accounting exec default start-stop group CFM-TAC
aaa accounting commands 15 default start-stop group CFM-TAC
!
username netadmin-local privilege 15 secret 9 <removed>
spanning-tree mode rapid-pvst
spanning-tree vlan 1-4094 priority 8192
!
vlan 201
 name DIRECTORY-DNS-TIME-RADIUS
!
vlan 209
 name MANAGEMENT-SERVERS
!
vlan 220
 name DATABASE
!
vlan 230
 name WEB-AND-PORTAL
!
vlan 231
 name PHARMACY
!
vlan 232
 name PAYMENTS
!
vlan 240
 name DISTRIBUTION-AND-MERCHANDISING
!
vlan 250
 name CORPORATE
!
interface Port-channel1
 description peer NJ2-CORE-1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/1
 description NJ2-FW-2 inside
 switchport mode trunk
!
interface range TenGigabitEthernet1/0/5 - 20
 description ESX and storage heads, dual-homed to both cores
 switchport mode trunk
!
interface Vlan201
 description Directory, DNS, time, RADIUS - LIC1 range, enable on recovery only
 ip address 10.20.8.3 255.255.255.0
 standby version 2
 standby 201 ip 10.20.8.1
 standby 201 priority 100
 standby 201 preempt
 shutdown
!
interface Vlan209
 description Management servers - LIC1 range, enable on recovery only
 ip address 10.20.9.3 255.255.255.0
 standby version 2
 standby 209 ip 10.20.9.1
 standby 209 priority 100
 standby 209 preempt
 shutdown
!
interface Vlan220
 description Database - LIC1 range, enable on recovery only
 ip address 10.20.20.3 255.255.255.0
 standby version 2
 standby 220 ip 10.20.20.1
 standby 220 priority 100
 standby 220 preempt
 shutdown
!
interface Vlan230
 description Web and portal - LIC1 range, enable on recovery only
 ip address 10.20.30.3 255.255.255.0
 standby version 2
 standby 230 ip 10.20.30.1
 standby 230 priority 100
 standby 230 preempt
 shutdown
!
interface Vlan231
 description Pharmacy - LIC1 range, enable on recovery only
 ip address 10.20.31.3 255.255.255.0
 standby version 2
 standby 231 ip 10.20.31.1
 standby 231 priority 100
 standby 231 preempt
 shutdown
!
interface Vlan232
 description Payments - LIC1 range, enable on recovery only
 ip address 10.20.32.3 255.255.255.0
 standby version 2
 standby 232 ip 10.20.32.1
 standby 232 priority 100
 standby 232 preempt
 shutdown
!
interface Vlan240
 description Distribution and merchandising - LIC1 range, enable on recovery only
 ip address 10.20.40.3 255.255.255.0
 standby version 2
 standby 240 ip 10.20.40.1
 standby 240 priority 100
 standby 240 preempt
 shutdown
!
interface Vlan250
 description Corporate - LIC1 range, enable on recovery only
 ip address 10.20.50.3 255.255.255.0
 standby version 2
 standby 250 ip 10.20.50.1
 standby 250 priority 100
 standby 250 preempt
 shutdown
!
interface Vlan401
 description To NJ2-FW inside
 ip address 10.40.1.5 255.255.255.0
 standby version 2
 standby 401 ip 10.40.1.3
 standby 401 priority 100
!
interface Vlan402
 description To NJ2 hub routers
 ip address 10.40.2.5 255.255.255.0
 standby version 2
 standby 402 ip 10.40.2.1
 standby 402 priority 100
!
interface Vlan408
 description NJ2 infrastructure
 ip address 10.40.8.3 255.255.255.0
 standby version 2
 standby 408 ip 10.40.8.1
 standby 408 priority 100
!
interface Vlan409
 description NJ2 management
 ip address 10.40.9.3 255.255.255.0
 standby version 2
 standby 409 ip 10.40.9.1
 standby 409 priority 100
!
router ospf 10
 router-id 10.40.255.12
 passive-interface default
 no passive-interface Port-channel1
 network 10.20.0.0 0.0.255.255 area 0
 network 10.40.0.0 0.0.255.255 area 0
 network 10.255.0.0 0.0.0.3 area 0
 default-information originate
!
ip route 0.0.0.0 0.0.0.0 10.40.1.1 name NJ2-FW
ip route 10.64.0.0 255.254.0.0 10.40.2.2 name STORES-HUB-1
ip route 10.64.0.0 255.254.0.0 10.40.2.3 10 name STORES-HUB-2
ip access-list standard MGMT-IN
 permit 10.20.9.0 0.0.0.255
 permit 10.40.9.0 0.0.0.255
!
ip ssh version 2
ip tacacs source-interface Vlan409
logging host 10.20.9.40
logging host 10.40.9.40
snmp-server community <removed> RO SNMP-RO
snmp-server location Raritan Colocation cage 14, Piscataway NJ
ntp server 10.20.8.5 prefer
ntp server 10.40.8.5
!
tacacs server LIC-ISE-1
 address ipv4 10.20.9.21
 key 7 <removed>
 timeout 3
tacacs server LIC-ISE-2
 address ipv4 10.20.9.22
 key 7 <removed>
 timeout 3
!
line con 0
 exec-timeout 10 0
 stopbits 1
line vty 0 15
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 transport input ssh
!
end

================================================================================
NJ2-HUB-1   show running-config   collected 2026-07-06 02:31 by cfgbackup
================================================================================
!
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NJ2-HUB-1
!
boot-start-marker
boot-end-marker
!
logging buffered 512000 informational
enable secret 9 <removed>
!
aaa new-model
!
aaa group server tacacs+ CFM-TAC
 server name LIC-ISE-1
 server name LIC-ISE-2
 ip tacacs source-interface Loopback0
!
aaa authentication login default group CFM-TAC local
aaa authentication enable default group CFM-TAC enable
aaa authorization console
aaa authorization config-commands
aaa authorization exec default group CFM-TAC local if-authenticated
aaa authorization commands 1 default group CFM-TAC local if-authenticated
aaa authorization commands 15 default group CFM-TAC local if-authenticated
aaa accounting exec default start-stop group CFM-TAC

… (the rest is in the original file)
```

## 06\_DNS\_and\_Internet\_Number\_Export\_2026-07-10.txt

[Open the file](inputs/06_DNS_and_Internet_Number_Export_2026-07-10.txt) · text, 4 KB

```
; ======================================================================
; PART 1  Zone corlearsfoodmarkets.com - export from ns-master.lic1 (198.51.100.53)
; Exported 2026-07-10 14:07 EDT  A. Walker
; ======================================================================
$ORIGIN corlearsfoodmarkets.com.
$TTL 86400
@               IN SOA  ns1.anchordns.example. hostmaster.corlearsfoodmarkets.com. (
                        2026070903 ; serial
                        3600       ; refresh
                        600        ; retry
                        259200     ; expire
                        3600 )     ; negative answer
@               IN NS   ns1.anchordns.example.
@               IN NS   ns2.anchordns.example.
@               IN NS   ns3.anchordns.example.
@               IN MX   10 mx-a.hostedmail.example.
@               IN MX   20 mx-b.hostedmail.example.
@               IN TXT  "v=spf1 include:spf.hostedmail.example ip4:198.51.100.0/24 -all"
@          300  IN A    198.51.100.140
www        300  IN A    198.51.100.140
shop       300  IN A    198.51.100.140
img        300  IN CNAME shop
rx              IN A    198.51.100.150
refill          IN CNAME rx
m.rx            IN CNAME rx
erx       3600  IN A    198.51.100.170
sso       3600  IN A    198.51.100.160
vpn       3600  IN A    198.51.100.20
vpn2      3600  IN A    203.0.113.4
vendors         IN A    198.51.100.145
edi             IN A    198.51.100.147
careers         IN CNAME corlears.jobsite.example.
gift            IN CNAME corlears.giftcards.example.
circular        IN CNAME corlears.weeklyad.example.
autodiscover    IN CNAME autodiscover.hostedmail.example.
smtp-out        IN A    198.51.100.146
hub-a           IN A    198.51.100.10
hub-b           IN A    198.51.100.11
hub-nj          IN A    203.0.113.10
ns-master       IN A    198.51.100.53
status          IN CNAME corlears.statushost.example.
selector1._domainkey IN CNAME selector1.dkim.hostedmail.example.
_dmarc          IN TXT  "v=DMARC1; p=quarantine; rua=mailto:dmarc@corlearsfoodmarkets.com"

; ======================================================================
; PART 2  Anchor DNS account settings - copied from portal 2026-07-10
; ======================================================================
; Zone                     corlearsfoodmarkets.com
; Role at Anchor           Secondary (transfers from customer master)
; Transfer master          198.51.100.53      second master: not set
; TSIG key                 cfm-axfr-2023
; Last good transfer       2026-07-10 13:31 EDT   serial 2026070903
; Records editable here    No - zone is secondary. Role can be changed to Primary
;                          in Settings; last transferred copy becomes editable
;                          in about 15 minutes.
; Portal sign-in           Single sign-on through sso.corlearsfoodmarkets.com
; Local sign-in users      1  (webmaster-legacy@corlearsfoodmarkets.com, last used 2022-11-30,
;                          mailbox closed)
; Registrar                Anchor Registry Services, same account

; ======================================================================
; PART 3  Internet number resources - registry account CORLE-17, 2026-07-10
; ======================================================================
; AS64500   LIC1         AS64510   NJ2
;
; Route origin authorizations
; Prefix              Max length   Origin     Created      Expires
; 198.51.100.0/24     24           AS64500    2023-05-04   2033-05-04
; 203.0.113.0/24      24           AS64510    2024-08-12   2034-08-12
;
; Address use
; 198.51.100.0/25     LIC1 hubs, DNS master, VPN
; 198.51.100.128/25   LIC1 public services
; 203.0.113.0/24      NJ2, in use since August 2024 (hubs .10 .11, VPN .4, edge .1-.3)
```

## 07\_EX-25-02\_Recovery\_Exercise\_Report.docx

[Open the file](inputs/07_EX-25-02_Recovery_Exercise_Report.docx) · Word document, 38 KB

#### Recovery Exercise Report EX-25-02

LIC1 to NJ2 failover exercise, Saturday 15 November 2025  
Prepared by Jacob Brown, Business Continuity, 24 November 2025  
Circulation: Sharon Murray, Arjun Walker, Leilani Robinson, Risk Committee

##### 1. Result

All Tier 1 applications were started at NJ2 in 3 hours 10 minutes against an objective of 4 hours. The Tier 1 objective is met. The exercise is recorded as passed.

##### 2. Scope and conditions

- The team met in the NJ2 recovery room at 08:30. The exercise clock started at 09:00 when the controller gave the instruction.

- LIC1 carried the business throughout. NJ2 ran as an isolated copy: server ranges were brought up at NJ2 with the inter-site link shut at LIC1's side for application traffic, and the LIC1 management network left reachable over it.

- Test clients reached the online shop and refill portal by host file entries on their laptops. Public names were not changed.

- Twelve stores were pointed at NJ2: 120, 128, 130, 159, 208, 304, 325, 344, 351, 368, 378 and 400. All twelve have a tunnel to NJ2 already. The payment, prescription and claims partners were not involved; test transactions were answered by simulators.

- Owning departments were not asked to confirm the services, as it was a Saturday.

##### 3. Log

| **Step** | **Work**                                                     | **Start** | **End** | **Min** | **By**              | **Cannot start until** | **Note**                                                                                                                 |
|----------|--------------------------------------------------------------|-----------|---------|---------|---------------------|------------------------|--------------------------------------------------------------------------------------------------------------------------|
| 1        | Briefing, roles confirmed                                    | 09:00     | 09:05   | 5       | All                 | \-                     |                                                                                                                          |
| 2        | Promote storage copies at NJ2                                | 09:05     | 09:40   | 35      | L. Robinson         | \-                     | Fiber channel only; does not use the core switches                                                                       |
| 3        | Bring recovery rule set into force on NJ2-FW                 | 09:05     | 09:35   | 30      | J. Morgan           | \-                     | Rules loaded in advance                                                                                                  |
| 4        | Core: bring up LIC1 server ranges on NJ2-CORE-1, then CORE-2 | 09:40     | 10:05   | 25      | A. Walker, L. Ortiz | \-                     | Waited for step 2 at controller's request; not technically required. CORE-1 alone carries the load once its part is done |
| 5        | Directory, sign-on, DNS, time, RADIUS                        | 10:05     | 10:45   | 40      | L. Robinson         | 2, 3, 4                | Includes check of remote access sign-on                                                                                  |
| 6        | Store hubs: offer LIC1 ranges from NJ2                       | 10:05     | 10:25   | 20      | T. Gutierrez        | 4                      | 12 stores checked                                                                                                        |
| 7        | Database cluster A, message bus, key management              | 10:45     | 11:35   | 50      | L. Robinson         | 5                      | Includes log replay                                                                                                      |
| 8        | Payment switch                                               | 11:35     | 12:00   | 25      | Payments on-call    | 6, 7                   | Simulator                                                                                                                |
| 9        | Price file, catalog, then online shop                        | 11:35     | 12:05   | 30      | Digital on-call     | 7                      | Simulator for cards                                                                                                      |
| 10       | Drug file, labels, RxCore, prescription gateway              | 11:35     | 12:05   | 30      | Pharmacy on-call    | 6, 7                   | Simulator                                                                                                                |
| 11       | Register central services                                    | 11:35     | 12:00   | 25      | Stores on-call      | 6, 7                   |                                                                                                                          |
| 12       | Close out                                                    | 12:05     | 12:10   | 5       | J. Brown            | \-                     | Clock stopped 12:10                                                                                                      |

##### 4. Observations

- Both NJ2 internet circuits stayed up for the whole exercise. Peak use was 41 Mbps.

- The NJ2 edge routers are ready to announce the recovery half of the public range, 198.51.100.128/25. One static route on each router arms it. It was not armed, to avoid drawing live customers to NJ2.

- As a trial, store 192 (no tunnel to NJ2) was re-pointed through its mobile management SIM by T. Gutierrez. It took 15 minutes, including a test. The store was set back afterwards. A router without a management SIM has to be changed at the store.

- Return to LIC1 was done by discarding the NJ2 copy and resuming replication.

##### 5. Actions

| **No.** | **Action**                             | **Owner** | **Due**            |
|---------|----------------------------------------|-----------|--------------------|
| 1       | Book 2026 exercise                     | J. Brown  | 31 Oct 2026        |
| 2       | Add desks to NJ2 recovery room booking | M. Watson | 31 Jan 2026 - done |

## 08\_Store\_WAN\_Register\_2026-07-06.csv

[Open the file](inputs/08_Store_WAN_Register_2026-07-06.csv) · CSV table, 27 KB

| store\_no | address | town | county | state | status | pharmacy | hours | router\_model | template | access\_carrier | lan | tunnel\_peer\_1 | tunnel\_peer\_2 | oob\_sim | config\_last\_changed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 104 | 2926 Myrtle Ave | White Plains | Westchester | NY | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.104.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2025-04-27 |
| 105 | 1785 Bell Blvd | Great Kills | Staten Island | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.105.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-04-23 |
| 106 | 3215 Merrick Rd | New Rochelle | Westchester | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.106.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-01-17 |
| 108 | 213 Springfield Ave | Long Beach | Nassau | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.108.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2023-05-29 |
| 110 | 2757 Springfield Ave | Montclair | Essex | NJ | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.110.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-08-25 |
| 111 | 3162 Atlantic Ave | Sheepshead Bay | Brooklyn | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.111.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2025-08-04 |
| 114 | 801 Central Ave | Montclair | Essex | NJ | Open | N | 06:00-24:00 | ISR1121-8P | v3 | Cable broadband | 10.64.114.0/24 | 198.51.100.10 | 203.0.113.11 | N | 2023-03-16 |
| 116 | 3287 Boston Post Rd | Ridgewood | Queens | NY | Open | N | 07:00-23:00 | ISR1121-8PLTEP | v2 | Meridian Lightpath | 10.64.116.0/24 | 198.51.100.10 |   | Y | 2021-03-30 |
| 117 | 1334 Post Rd | Massapequa | Nassau | NY | Open | N | 07:00-23:00 | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.117.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-12-21 |
| 119 | 50 Myrtle Ave | Jamaica | Queens | NY | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.119.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2024-03-26 |
| 120 | 530 Main St | Long Beach | Nassau | NY | Open | N | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.120.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2023-07-23 |
| 121 | 213 Springfield Ave | Metuchen | Middlesex | NJ | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.121.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-11-04 |
| 122 | 2752 Hillside Ave | Howard Beach | Queens | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.122.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2023-10-29 |
| 124 | 2927 Amboy Rd | Chelsea | Manhattan | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.124.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2024-02-13 |
| 126 | 736 Broadway | Bushwick | Brooklyn | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.126.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2023-05-09 |
| 128 | 329 Springfield Ave | Forest Hills | Queens | NY | Open | Y | 07:00-23:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.128.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-05-04 |
| 130 | 1141 Union Tpke | Throgs Neck | Bronx | NY | Open | Y | 07:00-23:00 | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.130.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-02-16 |
| 131 | 1210 Union Tpke | Bayonne | Hudson | NJ | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.131.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-01-10 |
| 132 | 2678 Boston Post Rd | Jamaica | Queens | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.132.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-07-15 |
| 133 | 3772 Main St | Babylon | Suffolk | NY | Open | N | 07:00-23:00 | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.133.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-03-07 |
| 135 | 3575 Central Ave | Throgs Neck | Bronx | NY | Open | N | 07:00-22:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.135.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-08-14 |
| 136 | 2079 Jerome Ave | Inwood | Manhattan | NY | Open | N | 06:00-24:00 | ISR1121-8P | v3 | Cable broadband | 10.64.136.0/24 | 198.51.100.10 | 203.0.113.10 | N | 2025-08-05 |
| 138 | 1109 Central Ave | East Harlem | Manhattan | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.138.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2023-06-12 |
| 139 | 1184 Boston Post Rd | Hoboken | Hudson | NJ | Open | Y | 07:00-23:00 | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.139.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2023-08-29 |
| 140 | 2482 Union Tpke | Bayside | Queens | NY | Open | Y | 07:00-23:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.140.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-01-19 |
| 143 | 1753 Boston Post Rd | Babylon | Suffolk | NY | Open | N | 06:00-24:00 | ISR1121-8P | v3 | Tristate Fiber | 10.64.143.0/24 | 198.51.100.10 | 198.51.100.11 | N | 2023-05-16 |
| 146 | 3703 Main St | Norwalk | Fairfield | CT | Closed 30 May 2026 | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.146.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2024-08-10 |
| 147 | 1910 Merrick Rd | New Rochelle | Westchester | NY | Open | N | 07:00-23:00 | ISR1121-8PLTEP | v2 | Local exchange DIA | 10.64.147.0/24 | 198.51.100.10 |   | Y | 2021-03-10 |
| 150 | 3268 Hillside Ave | Yonkers | Westchester | NY | Open | N | 07:00-22:00 | ISR1121-8PLTEP | v2 | Cable broadband | 10.64.150.0/24 | 198.51.100.10 |   | Y | 2021-06-06 |
| 151 | 795 Broadway | Howard Beach | Queens | NY | Open | Y | 06:00-24:00 | ISR1121-8P | v2 | Tristate Fiber | 10.64.151.0/24 | 198.51.100.10 |   | N | 2021-08-29 |
| 152 | 3378 Merrick Rd | East Harlem | Manhattan | NY | Open | N | 07:00-23:00 | ISR1121-8P | v2 | Tristate Fiber | 10.64.152.0/24 | 198.51.100.10 |   | N | 2021-09-17 |
| 154 | 2127 Northern Blvd | Massapequa | Nassau | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.154.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2024-01-13 |
| 155 | 82 Amboy Rd | Hoboken | Hudson | NJ | Open | N | 07:00-23:00 | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.155.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2026-01-02 |
| 157 | 2612 Myrtle Ave | Massapequa | Nassau | NY | Open | N | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.157.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2023-09-14 |
| 158 | 2282 Amboy Rd | Astoria | Queens | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.158.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2026-03-25 |
| 159 | 2596 Central Ave | Ridgewood | Queens | NY | Open | N | 06:00-24:00 | ISR1121-8P | v3 | Meridian Lightpath | 10.64.159.0/24 | 198.51.100.10 | 203.0.113.10 | N | 2024-09-23 |
| 161 | 3850 Hillside Ave | Throgs Neck | Bronx | NY | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.161.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2024-03-01 |
| 162 | 1086 Atlantic Ave | Montclair | Essex | NJ | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.162.0/24 | 198.51.100.10 | 198.51.100.11 | Y | 2025-08-02 |
| 163 | 3682 Post Rd | Yorkville | Manhattan | NY | Open | Y | 24 h | ISR1121-8P | v3 | Cable broadband | 10.64.163.0/24 | 198.51.100.10 | 203.0.113.10 | N | 2024-06-17 |
| 164 | 2196 Central Ave | East Harlem | Manhattan | NY | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.164.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2025-03-19 |
| 165 | 1642 Post Rd | Chelsea | Manhattan | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.165.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2024-06-29 |
| 167 | 11 Northern Blvd | Long Beach | Nassau | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Meridian Lightpath | 10.64.167.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-02-22 |
| 170 | 2404 Flatbush Ave | Babylon | Suffolk | NY | Open | Y | 07:00-23:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.170.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-09-05 |
| 171 | 3289 Amsterdam Ave | Norwalk | Fairfield | CT | Closed 30 May 2026 | Y | 06:00-24:00 | ISR1121-8PLTEP | v2 | Local exchange DIA | 10.64.171.0/24 | 198.51.100.10 |   | Y | 2022-05-27 |
| 172 | 1741 Northern Blvd | Long Beach | Nassau | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.172.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2025-03-19 |
| 173 | 930 Hillside Ave | Huntington | Suffolk | NY | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v2 | Cable broadband | 10.64.173.0/24 | 198.51.100.10 |   | Y | 2021-07-18 |
| 174 | 1548 Flatbush Ave | New Rochelle | Westchester | NY | Open | Y | 07:00-22:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.174.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2023-08-15 |
| 175 | 1894 Boston Post Rd | Yorkville | Manhattan | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.175.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2023-05-31 |
| 176 | 2491 Central Ave | New Rochelle | Westchester | NY | Open | Y | 06:00-24:00 | ISR1121-8P | v3 | Meridian Lightpath | 10.64.176.0/24 | 198.51.100.10 | 203.0.113.10 | N | 2023-12-12 |
| 177 | 2180 Springfield Ave | Riverdale | Bronx | NY | Open | N | 24 h | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.177.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-12-19 |
| 179 | 3972 Central Ave | Riverdale | Bronx | NY | Open | Y | 07:00-22:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.179.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2023-12-28 |
| 180 | 1096 Hillside Ave | Forest Hills | Queens | NY | Open | Y | 07:00-22:00 | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.180.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2026-02-12 |
| 183 | 966 Myrtle Ave | Hicksville | Nassau | NY | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Cable broadband | 10.64.183.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2024-10-28 |
| 184 | 333 Hillside Ave | Great Kills | Staten Island | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.184.0/24 | 198.51.100.10 | 203.0.113.11 | Y | 2023-03-01 |
| 185 | 2635 Union Tpke | Chelsea | Manhattan | NY | Open | N | 06:00-24:00 | ISR1121-8P | v3 | Tristate Fiber | 10.64.185.0/24 | 198.51.100.10 | 203.0.113.10 | N | 2025-05-15 |
| 186 | 482 Post Rd | New Dorp | Staten Island | NY | Open | N | 06:00-24:00 | ISR1121-8PLTEP | v2 | Cable broadband | 10.64.186.0/24 | 198.51.100.10 |   | Y | 2022-04-18 |
| 191 | 2465 Central Ave | Paramus | Bergen | NJ | Open | Y | 24 h | ISR1121-8PLTEP | v3 | Local exchange DIA | 10.64.191.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-09-28 |
| 192 | 1196 Merrick Rd | Astoria | Queens | NY | Open | Y | 06:00-24:00 | ISR1121-8PLTEP | v2 | Cable broadband | 10.64.192.0/24 | 198.51.100.10 |   | Y | 2021-03-16 |
| 193 | 2507 Atlantic Ave | Inwood | Manhattan | NY | Open | N | 24 h | ISR1121-8PLTEP | v3 | Tristate Fiber | 10.64.193.0/24 | 198.51.100.10 | 203.0.113.10 | Y | 2025-10-29 |

… (129 more rows in the original file)

## 09\_Replication\_LIC1-NJ2\_2026-06-28\_to\_2026-07-11.csv

[Open the file](inputs/09_Replication_LIC1-NJ2_2026-06-28_to_2026-07-11.csv) · CSV table, 75 KB

| hour\_start | group | group\_size\_tb | changed\_gb | sent\_gb | lag\_min\_at\_hour\_end | mode |
|---|---|---|---|---|---|---|
| 2026-06-28 00:00 | RG1 | 4.2 | 1.7 | 1.7 | 1.3 | ASYNC |
| 2026-06-28 00:00 | RG2 | 18.6 | 1.6 | 1.6 | 2.6 | ASYNC |
| 2026-06-28 00:00 | RG3 | 22.4 | 6.0 | 6.0 | 1.1 | ASYNC |
| 2026-06-28 00:00 | RG4 | 31.8 | 18.9 | 18.9 | 1.1 | ASYNC |
| 2026-06-28 00:00 | RG5 | 71.0 | 4.8 | 4.8 | 2.7 | ASYNC |
| 2026-06-28 01:00 | RG1 | 4.2 | 1.4 | 1.1 | 14.6 | ASYNC |
| 2026-06-28 01:00 | RG2 | 18.6 | 1.7 | 1.4 | 15.4 | ASYNC |
| 2026-06-28 01:00 | RG3 | 22.4 | 4.5 | 3.6 | 15.3 | ASYNC |
| 2026-06-28 01:00 | RG4 | 31.8 | 19.2 | 15.5 | 15.6 | ASYNC |
| 2026-06-28 01:00 | RG5 | 71.0 | 419.3 | 338.4 | 17.4 | ASYNC |
| 2026-06-28 02:00 | RG1 | 4.2 | 1.5 | 1.3 | 26.8 | ASYNC |
| 2026-06-28 02:00 | RG2 | 18.6 | 1.6 | 1.4 | 28.5 | ASYNC |
| 2026-06-28 02:00 | RG3 | 22.4 | 3.4 | 3.0 | 26.2 | ASYNC |
| 2026-06-28 02:00 | RG4 | 31.8 | 4.5 | 5.9 | 24.7 | ASYNC |
| 2026-06-28 02:00 | RG5 | 71.0 | 406.3 | 348.4 | 25.6 | ASYNC |
| 2026-06-28 03:00 | RG1 | 4.2 | 1.5 | 1.2 | 37.8 | ASYNC |
| 2026-06-28 03:00 | RG2 | 18.6 | 1.6 | 1.3 | 42.8 | ASYNC |
| 2026-06-28 03:00 | RG3 | 22.4 | 3.0 | 2.6 | 42.9 | ASYNC |
| 2026-06-28 03:00 | RG4 | 31.8 | 4.8 | 4.3 | 39.3 | ASYNC |
| 2026-06-28 03:00 | RG5 | 71.0 | 438.3 | 350.5 | 41.6 | ASYNC |
| 2026-06-28 04:00 | RG1 | 4.2 | 1.6 | 2.1 | 7.0 | ASYNC |
| 2026-06-28 04:00 | RG2 | 18.6 | 1.5 | 2.1 | 8.8 | ASYNC |
| 2026-06-28 04:00 | RG3 | 22.4 | 3.7 | 4.9 | 8.3 | ASYNC |
| 2026-06-28 04:00 | RG4 | 31.8 | 5.3 | 7.3 | 7.4 | ASYNC |
| 2026-06-28 04:00 | RG5 | 71.0 | 152.2 | 343.6 | 7.5 | ASYNC |
| 2026-06-28 05:00 | RG1 | 4.2 | 2.5 | 2.7 | 3.0 | ASYNC |
| 2026-06-28 05:00 | RG2 | 18.6 | 1.4 | 1.6 | 3.3 | ASYNC |
| 2026-06-28 05:00 | RG3 | 22.4 | 4.0 | 4.5 | 1.9 | ASYNC |
| 2026-06-28 05:00 | RG4 | 31.8 | 6.6 | 7.3 | 2.6 | ASYNC |
| 2026-06-28 05:00 | RG5 | 71.0 | 4.6 | 39.7 | 3.6 | ASYNC |
| 2026-06-28 06:00 | RG1 | 4.2 | 3.6 | 3.6 | 1.1 | ASYNC |
| 2026-06-28 06:00 | RG2 | 18.6 | 1.8 | 1.8 | 1.5 | ASYNC |
| 2026-06-28 06:00 | RG3 | 22.4 | 6.5 | 6.5 | 1.8 | ASYNC |
| 2026-06-28 06:00 | RG4 | 31.8 | 10.6 | 10.6 | 3.5 | ASYNC |
| 2026-06-28 06:00 | RG5 | 71.0 | 5.4 | 5.4 | 2.4 | ASYNC |
| 2026-06-28 07:00 | RG1 | 4.2 | 5.2 | 5.2 | 1.3 | ASYNC |
| 2026-06-28 07:00 | RG2 | 18.6 | 3.9 | 3.9 | 3.4 | ASYNC |
| 2026-06-28 07:00 | RG3 | 22.4 | 7.7 | 7.7 | 3.5 | ASYNC |
| 2026-06-28 07:00 | RG4 | 31.8 | 15.1 | 15.1 | 2.5 | ASYNC |
| 2026-06-28 07:00 | RG5 | 71.0 | 9.4 | 9.4 | 1.1 | ASYNC |
| 2026-06-28 08:00 | RG1 | 4.2 | 4.8 | 4.8 | 2.5 | ASYNC |
| 2026-06-28 08:00 | RG2 | 18.6 | 8.0 | 8.0 | 1.3 | ASYNC |
| 2026-06-28 08:00 | RG3 | 22.4 | 9.9 | 9.9 | 1.0 | ASYNC |
| 2026-06-28 08:00 | RG4 | 31.8 | 16.0 | 16.0 | 2.4 | ASYNC |
| 2026-06-28 08:00 | RG5 | 71.0 | 14.5 | 14.5 | 2.5 | ASYNC |
| 2026-06-28 09:00 | RG1 | 4.2 | 5.3 | 5.3 | 1.0 | ASYNC |
| 2026-06-28 09:00 | RG2 | 18.6 | 9.9 | 9.9 | 1.8 | ASYNC |
| 2026-06-28 09:00 | RG3 | 22.4 | 11.1 | 11.1 | 1.2 | ASYNC |
| 2026-06-28 09:00 | RG4 | 31.8 | 14.5 | 14.5 | 3.3 | ASYNC |
| 2026-06-28 09:00 | RG5 | 71.0 | 18.3 | 18.3 | 2.6 | ASYNC |
| 2026-06-28 10:00 | RG1 | 4.2 | 6.1 | 6.1 | 2.8 | ASYNC |
| 2026-06-28 10:00 | RG2 | 18.6 | 9.7 | 9.7 | 0.9 | ASYNC |
| 2026-06-28 10:00 | RG3 | 22.4 | 11.6 | 11.6 | 2.2 | ASYNC |
| 2026-06-28 10:00 | RG4 | 31.8 | 15.4 | 15.4 | 1.7 | ASYNC |
| 2026-06-28 10:00 | RG5 | 71.0 | 18.1 | 18.1 | 1.0 | ASYNC |
| 2026-06-28 11:00 | RG1 | 4.2 | 6.5 | 6.5 | 3.4 | ASYNC |
| 2026-06-28 11:00 | RG2 | 18.6 | 10.5 | 10.5 | 2.7 | ASYNC |
| 2026-06-28 11:00 | RG3 | 22.4 | 14.0 | 14.0 | 3.2 | ASYNC |
| 2026-06-28 11:00 | RG4 | 31.8 | 19.5 | 19.5 | 3.0 | ASYNC |

… (1,621 more rows in the original file)

## 10\_Recovery\_Staff\_and\_Contacts.xlsx

[Open the file](inputs/10_Recovery_Staff_and_Contacts.xlsx) · Excel workbook, 10 KB

**Sheet: Recovery staff**

| Infrastructure recovery staff - July 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All are on call. Allow 30 minutes at night between the call and leaving home. Travel times assume roads, bridges and tunnels are open. |   |   |   |   |   |   |
| Name | Position | Home | To NJ2, night (min) | To NJ2, weekday day (min) | To LIC1, night (min) | NJ2 badge |
| Arjun Walker | Principal Network Engineer | Astoria, Queens | 75 | 120 | 10 | Valid to 31 Mar 2027 |
| Lucas Ortiz | Senior Network Engineer | Newark, NJ | 30 | 45 | 45 | Expired 30 Apr 2026 |
| Terrence Gutierrez | Network Engineer | Edison, NJ | 20 | 30 | 65 | Valid to 30 Nov 2026 |
| Jose Morgan | Network Security Engineer | Yonkers, NY | 80 | 130 | 30 | Valid to 31 Mar 2027 |
| Leilani Robinson | Storage and Systems Lead | New Brunswick, NJ | 15 | 20 | 70 | Valid to 31 Mar 2027 |
| Larry Petrov | Manager, Telecommunications | Great Neck, NY | 90 | 140 | 30 | None |
| Marvin Watson | Manager, Data Center Facilities | Sunnyside, Queens | 80 | 125 | 10 | None |

**Sheet: Who can do what**

| Work | Lead | Deputy | Remark |
|---|---|---|---|
| Core switching and routing | Arjun Walker | Lucas Ortiz |   |
| Router and switch console work, password recovery | Arjun Walker | Lucas Ortiz, Terrence Gutierrez | Needs a person in the cage. One person per device. |
| Store tunnels and hub routers | Terrence Gutierrez | Lucas Ortiz, Arjun Walker |   |
| Firewalls | Jose Morgan | - | Position of deputy vacant since February |
| Public DNS and internet numbering | Arjun Walker | Terrence Gutierrez |   |
| Storage, directory, databases | Leilani Robinson | Systems on-call (rota of 4) | Rota staff work by remote access only |
| Application start and checks | Application on-call teams | - | Work by remote access only. Teams are separate, so applications can be started side by side. |
| Carrier orders and faults | Larry Petrov | - | Can be done by telephone from anywhere |

**Sheet: NJ2 site**

| Item | Terms |
|---|---|
| Operator | Raritan Colocation Partners LLC, 200 Circle Drive North, Piscataway. Agreement RCP-2207, cage 14. |
| Entry | 24 hours, badge holders only. A person without a valid badge may enter if a badge holder meets them at the desk. New or renewed badges: 2 business days. |
| Remote hands | 24 hours, attendance within 30 minutes of the call. Cabling, power cycling, attaching a console cable, reading out lights. Does not log in to or configure customer equipment. |
| Remote access to cage equipment | Console server NJ2-CON-1 is reached from the LIC1 management network, or by plugging in at the cage. Remote access VPN terminates on NJ2-FW-1; see configuration. |
| Documents held in cage | None at present. Recovery documents are on the intranet (LIC1). |
| Work space | Six desks in shared recovery room, first come. Guest internet available. |

**Sheet: Outside parties**

| Party | Used by | How we connect | Our addresses on their allow-list | To change the list | Out of hours |
|---|---|---|---|---|---|
| Paylane Merchant Services | Payment authorization switch (S01) | IPsec over internet, we initiate | 198.51.100.172; 203.0.113.172 | 5 business days | Yes, operations desk; no list changes |
| ScriptBridge Network | E-prescription gateway (S04) | Mutual TLS, both directions. They call erx.corlearsfoodmarkets.com | 198.51.100.170 | 5 business days. Emergency form: 4 hours from receipt, any day | 24-hour desk. Undelivered scripts are held 24 hours, then returned to the prescriber as failed. |
| NorthPoint Claims Exchange | Pharmacy claims link (S39) | TLS, we initiate | 198.51.100.171 | 2 business days | None. Service desk Monday to Friday 08:00 to 18:00 |
| OrderWay EDI | Supplier EDI (S35) | AS2, certificate only | No address check | n/a | Yes |
| Anchor DNS | Public DNS for corlearsfoodmarkets.com | See DNS export | n/a | n/a | Telephone support 24 hours. Account recovery by identity check: 1 business day |

## 11\_BC-02\_Continuity\_Policy\_2026.pdf

[Open the file](inputs/11_BC-02_Continuity_Policy_2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Corlears Food Markets, Inc. / BC-02 rev 9 / approved 12 March 2026 / Internal
Page 1
Corlears Food Markets, Inc.
BC-02 Business Continuity Policy
Revision 9. Approved by the Risk Committee 12 March 2026. Owner: Jacob Brown, Director, Business
Continuity
1. Purpose
This policy sets the rules under which a continuity plan is written, approved, called into use and tested. It
applies to the corporate office, the two data centers, the distribution centers and all stores. It does not cover
evacuation or injury, which are in SF-01.
2. Planning case
2.1 Plans for the data centers shall be written for the total loss of LIC1, without notice, at 02:30 on a Sunday,
with no access to the building and no equipment or connection in it in working order. A plan that works for
this case shall then be reviewed for lesser events and for events that can be seen coming.
2.2 A plan shall not rely on any person, building, system or document that the planning case removes.
3. What a plan shall contain
3.1 A plan names its owner, the event that starts it, who decides, the order of work with the person and
deputy for each step, the point at which each step is proved, how the business runs from the recovery site,
and how it returns.
3.2 A plan states which recovery objectives are met on the date it is approved. Where one is not met, the
plan says so and gives the figure that can be relied upon. An objective expected to be met after further work
is shown separately.
4. Calling a plan into use
4.1 The duty manager escalates to the declaring officers within 15 minutes of the loss of a Tier 1 service or
of contact with a data center. For planning, assume the full 15 minutes.
4.2 The declaring officers are the Chief Operating Officer, Sharon Murray and Jacob Brown. Any two may
declare. They shall decide within 45 minutes of escalation. For planning, assume the full 45 minutes.
4.3 Staff may be called out, and outside parties put on notice, from the moment of escalation. No change is
to be made at NJ2, and no binding order or form is to be sent to an outside party, before declaration.
5. Measuring recovery
5.1 Recovery time runs from the moment the service is lost. It ends when the owning department confirms
that the service works for its users. For planning, allow 15 minutes for that confirmation after a service has
started.
5.2 Recovery point is the age of the newest data held at the recovery site at the moment of loss.
6. Planning margins
6.1 No connection at a recovery site shall be planned above 80 percent of its committed rate in any clock
hour.
6.2 Where a tier cannot be carried in full, the plan states what is held back, for how long, and the reason. The
Committee does not require services to be held back in tier order.

--- page 2 of 2 ---
Corlears Food Markets, Inc. / BC-02 rev 9 / approved 12 March 2026 / Internal
Page 2
7. Testing
7.1 Each data center plan is exercised once in each calendar year. The exercise report states what was not
tested.
Annex A. Data center particulars (Marvin Watson, February 2026)
LIC1
NJ2
Address
31-08 Hunters Point Avenue, Long Island City,
Queens. 3rd floor, leased
200 Circle Drive North, Piscataway, NJ. Cage 14,
Raritan Colocation Partners
Role
Production
Recovery. Storage copies and idle servers; carries no
production service
Flood
Street level 9 ft above datum; FEMA base flood
elevation 11 ft. City hurricane evacuation zone 1
Outside mapped flood hazard area
Standby power
Two generators on roof, 36 hours at present load.
Fuel tanks and transfer pumps in cellar
Operator's plant, 72 hours, two fuel suppliers
History
1 September 2021: 14 inches of water in cellar,
pumps out 19 hours, building ran on utility power
throughout
None
Other tenants
2nd floor: carrier space. Ground floor: vacant
Various
```

## 12\_Incident\_INC-0048213\_Edison\_Core\_Switch.pdf

[Open the file](inputs/12_Incident_INC-0048213_Edison_Core_Switch.pdf) · PDF, 3 KB

```
INC-0048213 / closed 4 April 2025
Page 1
Incident record INC-0048213
Field
Entry
Opened
Sunday 16 March 2025 01:52
Closed
Friday 4 April 2025
Site
Edison distribution center
Device
EDI-CORE-1, Catalyst 9500, IOS-XE 17.6.5
Severity
3
Assigned
Terrence Gutierrez
Related change
CHG-0119720, LIC1 management network maintenance, 16 March 00:00 to 06:00
Description
A port change was needed for the freezer aisle radio controllers during the LIC1 management network
maintenance window. Both TACACS+ servers (appliances in LIC1; there are no others) were unreachable
from Edison.
Log
Time
By
Entry
01:52
T. Gutierrez
On site. TACACS+ login to EDI-CORE-1 timed out. Local account netadmin-local accepted.
01:55
T. Gutierrez
Every command refused, including show running-config. 'Command authorization failed.'
02:06
T. Gutierrez
Same result from console port.
02:15
A. Walker
By phone. Maintenance cannot be rolled back before 05:00. Agreed to use password
recovery.
02:20
T. Gutierrez
Start. Reload to boot loader, startup configuration bypassed, configuration copied back, AAA
lines corrected, saved, second reload.
03:10
T. Gutierrez
Switch back in service with working local access. 50 minutes.
03:25
T. Gutierrez
Port change made. Radio controllers up.
Cause
Command authorization on the switch was set to TACACS+ with nothing after it.
Actions
Action
Owner
Done
Correct AAA lines on EDI-CORE-1 and EDI-CORE-2
T. Gutierrez
21 March 2025
Correct AAA lines in hub router build template, reload hubs at both data centers
L. Ortiz
2 April 2025
```
