# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Enoree\_Registration\_Database.xlsx

[Open the file](output/Enoree_Registration_Database.xlsx) · Excel workbook, 136 KB

**Sheet: Read\_Me**

| Enoree registration database and order release tables |   |
|---|---|
| Built from the source documents for the February 23, 2026 cutover. Marilyn's tracker was used for background only. Where it was the only source, the record says so. |   |
| Where things stand |   |
| Open orders: 9 ship as allocated (\$79,892), 10 ship with a change (\$317,004), 9 hold (\$88,009). 28 lines in all. |   |
| Stock: 18 of 46 lots on hand are stopped on February 23. 28 are clear. |   |
| Item and state rows: 235 of 496 are Y. |   |
| Customer shipments since July 1, 2025: 114 of 388 lines should not have gone, \$619,774 in all. One export line (\$5,490) cannot be judged without paperwork and is not in that total. |   |
| MildewBan is loaded as Y on an assumption that must be checked with EPA before the Thursday load. See Open\_Questions 1. |   |
| Tabs |   |
| GATE\_ITEM\_STATE | For Ethan. 496 rows, spec rev 3. Dates are text in yyyy-mm-dd form. |
| GATE\_LOT | For Ethan. 46 rows, spec rev 3. |
| Open\_Orders | Every open order line with a decision, the change, and the reason. |
| Stock\_On\_Hold | The stopped lots, the label each one needs, and the order to relabel them in. |
| Shipment\_Exceptions | Shipments since July 1 that should not have gone, with count, dollars and cause. |
| Shipments\_Checked | Every line in the shipment file with its result. |
| Calendar | What is due to EPA and the states through February 2027. |
| EPA\_Registrations | Our nine registrations. |
| Label\_Versions | Every label decision EPA has made that is in the folder. |
| Printed\_Labels | All 24 printed labels compared with what EPA accepted. |
| Distributor\_Products | The five private-label products. |
| State\_Registrations | Every product on every state certificate, 2025 and 2026. |
| State\_Grid | Product by state, one page. |
| Establishments | Plants and the warehouse. |
| Open\_Questions | What the documents do not settle, what I assumed, and who can settle it. |
| Tracker\_Differences | Where the tracker disagrees with the documents. |
| Rules applied |   |
| An old label may ship for 18 months after EPA accepts our amended label (40 CFR 152.130(c)), counted to the same day of the month. EPA's letters on Enostat IP-40 and MildewBan set their own dates and those are used instead. |   |
| A label that carries a claim or use EPA has not accepted may not ship at any time. |   |
| A state row is Y only if a certificate in the folder names the product, by EPA number and brand, for that date. Shipments are tested on the ship date and the ship-to state. |   |
| When more than one code applies, the first in Ethan's list is used. Second faults are shown beside it in the shipment tabs. |   |
| Page numbers are PDF page numbers. They match the number printed at the foot of each page. Row numbers for .csv and .xlsx files count the header as row 1. |   |

**Sheet: GATE\_ITEM\_STATE**

| item | state | release | reason | release\_through | source |
|---|---|---|---|---|---|
| EB20-05 | AL | N | STATE |   | State\_registration\_binder.pdf p2-3 |
| EB20-05 | CA | N | STATE |   | State\_registration\_binder.pdf p2-30 (no CA certificate) |
| EB20-05 | FL | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p4; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | GA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p7; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | IN | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p9; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | KY | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p11; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | MI | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p12; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | MS | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p14; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | NC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p18; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | NY | N | STATE |   | State\_registration\_binder.pdf p2-30 (no NY certificate) |
| EB20-05 | OH | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p19; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | PA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p21; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | SC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p25; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | TN | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p26; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | TX | Y | OK | 2026-03-31 | State\_registration\_binder.pdf p28; EPA\_correspondence\_file.pdf p1-4 |
| EB20-05 | VA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p30; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | AL | N | STATE |   | State\_registration\_binder.pdf p2-3 |
| EB20-55 | CA | N | STATE |   | State\_registration\_binder.pdf p2-30 (no CA certificate) |
| EB20-55 | FL | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p4; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | GA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p7; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | IN | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p9; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | KY | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p11; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | MI | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p12; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | MS | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p14; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | NC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p18; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | NY | N | STATE |   | State\_registration\_binder.pdf p2-30 (no NY certificate) |
| EB20-55 | OH | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p19; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | PA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p21; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | SC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p25; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | TN | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p26; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | TX | Y | OK | 2026-03-31 | State\_registration\_binder.pdf p28; EPA\_correspondence\_file.pdf p1-4 |
| EB20-55 | VA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p30; EPA\_correspondence\_file.pdf p1-4 |
| SG20-55 | AL | N | STATE |   | State\_registration\_binder.pdf p2 (not listed) |
| SG20-55 | CA | N | STATE |   | State\_registration\_binder.pdf p2-30 (no CA certificate) |
| SG20-55 | FL | N | STATE |   | State\_registration\_binder.pdf p4 (not listed) |
| SG20-55 | GA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p7; EPA\_correspondence\_file.pdf p1-4 |
| SG20-55 | IN | N | STATE |   | State\_registration\_binder.pdf p8, p9 (not listed) |
| SG20-55 | KY | N | STATE |   | State\_registration\_binder.pdf p10, p11 (not listed) |
| SG20-55 | MI | N | STATE |   | State\_registration\_binder.pdf p12 (not listed) |
| SG20-55 | MS | N | STATE |   | State\_registration\_binder.pdf p13, p14 (not listed) |
| SG20-55 | NC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p18; EPA\_correspondence\_file.pdf p1-4 |
| SG20-55 | NY | N | STATE |   | State\_registration\_binder.pdf p2-30 (no NY certificate) |
| SG20-55 | OH | N | STATE |   | State\_registration\_binder.pdf p19 (not listed) |
| SG20-55 | PA | N | STATE |   | State\_registration\_binder.pdf p20, p21 (not listed) |
| SG20-55 | SC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p25; EPA\_correspondence\_file.pdf p1-4 |
| SG20-55 | TN | N | STATE |   | State\_registration\_binder.pdf p26, p27 (not listed) |
| SG20-55 | TX | N | STATE |   | State\_registration\_binder.pdf p28 (not listed) |
| SG20-55 | VA | N | STATE |   | State\_registration\_binder.pdf p29, p30 (not listed) |
| EIP40-05 | AL | N | STATE |   | State\_registration\_binder.pdf p2-3 |
| EIP40-05 | CA | N | STATE |   | State\_registration\_binder.pdf p2-30 (no CA certificate) |
| EIP40-05 | FL | N | STATE |   | State\_registration\_binder.pdf p4 (not listed) |
| EIP40-05 | GA | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p7; EPA\_correspondence\_file.pdf p7-8 |
| EIP40-05 | IN | N | STATE |   | State\_registration\_binder.pdf p8, p9 (not listed) |
| EIP40-05 | KY | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p11; EPA\_correspondence\_file.pdf p7-8 |
| EIP40-05 | MI | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p12; EPA\_correspondence\_file.pdf p7-8 |
| EIP40-05 | MS | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p14; EPA\_correspondence\_file.pdf p7-8 |
| EIP40-05 | NC | Y | OK | 2026-12-31 | State\_registration\_binder.pdf p18; EPA\_correspondence\_file.pdf p7-8 |
| EIP40-05 | NY | N | STATE |   | State\_registration\_binder.pdf p2-30 (no NY certificate) |
| EIP40-05 | OH | Y | OK | 2026-06-30 | State\_registration\_binder.pdf p19; EPA\_correspondence\_file.pdf p7-8 |

… (437 more rows in the original file)

**Sheet: GATE\_LOT**

| lot | item | label\_code | release | reason | release\_through | source |
|---|---|---|---|---|---|---|
| G4319 | AWMB-30 | A7-B | N | FED |   | EPA\_correspondence\_file.pdf p33 |
| G5368 | BLS-05 | BL-B | Y | OK | 2027-03-30 | Printed\_label\_proofs.pdf p9, p19; EPA\_correspondence\_file.pdf p19 |
| G5262 | BLS-55 | BL-B | Y | OK | 2027-03-30 | Printed\_label\_proofs.pdf p9, p19; EPA\_correspondence\_file.pdf p19 |
| C25105 | CAT2-05 | CF-2 | Y | OK | 2026-12-31 | Printed\_label\_proofs.pdf p16; EPA\_correspondence\_file.pdf p27 |
| C25115 | CAT2-55 | CF-2 | Y | OK | 2026-12-31 | Printed\_label\_proofs.pdf p16; EPA\_correspondence\_file.pdf p27 |
| G6011 | DEF30-55 |   | Y | NR |   | item\_master.csv row 32 (no EPA Reg. No.) |
| G5404 | EB20-05 | E1-C | Y | OK |   | Printed\_label\_proofs.pdf p1; EPA\_correspondence\_file.pdf p1-4 |
| G5374 | EB20-55 | E1-C | Y | OK |   | Printed\_label\_proofs.pdf p1; EPA\_correspondence\_file.pdf p1-4 |
| G6019 | EB20-55 | E1-C | Y | OK |   | Printed\_label\_proofs.pdf p1; EPA\_correspondence\_file.pdf p1-4 |
| G5441 | EIP40-05 | E2-B | Y | OK |   | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| G6030 | EIP40-05 | E2-B | N | LABEL |   | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| G5444 | EIP40-55 | E2-B | Y | OK |   | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| G5479 | EIP40-55 | E2-B | Y | OK |   | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| G6027 | EIP40-55 | E2-B | N | LABEL |   | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| G6048 | EIP40-55 | E2-C | Y | OK |   | Printed\_label\_proofs.pdf p4; EPA\_correspondence\_file.pdf p8, p32 |
| G5434 | ESC110-55 |   | Y | NR |   | item\_master.csv row 31 (no EPA Reg. No.) |
| G5462 | ESF200-55 |   | Y | NR |   | item\_master.csv row 30 (no EPA Reg. No.) |
| G4348 | FS40-05 | F3-D | N | LABEL |   | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p11-14 |
| G5470 | FS40-05 | F3-E | N | LABEL |   | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| G4351 | FS40-55 | F3-D | N | LABEL |   | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p11-14 |
| G4358 | FS40-55 | F3-D | N | LABEL |   | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p11-14 |
| G5468 | FS40-55 | F3-E | N | LABEL |   | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| G6037 | FS40-55 | F3-E | N | LABEL |   | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| G5329 | GLP-05 | GP-A | N | FED |   | Supplemental\_distribution\_8570-5.pdf p5 |
| G5366 | GLR-05 | GS-B | N | LABEL |   | Printed\_label\_proofs.pdf p10, p20; EPA\_correspondence\_file.pdf p19, p36 |
| G5163 | LDC-01 | D6-B | N | LABEL |   | Printed\_label\_proofs.pdf p12; EPA\_correspondence\_file.pdf p34-35 |
| G5401 | LDC-01 | D6-C | Y | OK | 2027-05-05 | Printed\_label\_proofs.pdf p13; EPA\_correspondence\_file.pdf p23 |
| G5088 | LDC-05 | D6-B | N | LABEL |   | Printed\_label\_proofs.pdf p12; EPA\_correspondence\_file.pdf p34-35 |
| G6041 | LDC-05 | D6-D | Y | OK |   | Printed\_label\_proofs.pdf p14; EPA\_correspondence\_file.pdf p24, p32 |
| G5376 | LSQ-01 | L5-D | N | LABEL |   | Printed\_label\_proofs.pdf p10; EPA\_correspondence\_file.pdf p19, p36 |
| G6026 | LSQ-01 | L5-E | Y | OK |   | Printed\_label\_proofs.pdf p11; EPA\_correspondence\_file.pdf p19-20, p32 |
| G5377 | LSQ-05 | L5-D | N | LABEL |   | Printed\_label\_proofs.pdf p10; EPA\_correspondence\_file.pdf p19, p36 |
| G5481 | LSQ-05 | L5-E | Y | OK |   | Printed\_label\_proofs.pdf p11; EPA\_correspondence\_file.pdf p19-20, p32 |
| G5393 | LSQ-55 | L5-C | Y | OK | 2027-03-30 | Printed\_label\_proofs.pdf p9; EPA\_correspondence\_file.pdf p19 |
| G5153 | MBD-01 | MB-A | N | LABEL |   | Printed\_label\_proofs.pdf p12, p22; EPA\_correspondence\_file.pdf p34-35 |
| G5403 | MBD-05 | MB-B | Y | OK | 2027-05-05 | Printed\_label\_proofs.pdf p13, p23; EPA\_correspondence\_file.pdf p23 |
| G5268 | MBW-05 | M8-A | Y | OK |   | Printed\_label\_proofs.pdf p17; EPA\_correspondence\_file.pdf p27-28 |
| G5271 | MBW-55 | M8-A | Y | OK |   | Printed\_label\_proofs.pdf p17; EPA\_correspondence\_file.pdf p27-28 |
| B5473 | NWG-275 | N4-C | Y | OK |   | Printed\_label\_proofs.pdf p8; EPA\_correspondence\_file.pdf p15-16 |
| B5347 | NWG-55 | N4-B | N | LABEL |   | Printed\_label\_proofs.pdf p7-8; lot\_master\_2026-02-12.csv row 61 |
| G5375 | NWG-55 | N4-B | Y | OK |   | Printed\_label\_proofs.pdf p7; EPA\_correspondence\_file.pdf p15-16 |
| B5460 | NWG-55 | N4-C | Y | OK |   | Printed\_label\_proofs.pdf p8; EPA\_correspondence\_file.pdf p15-16 |
| G4329 | PAW-30 | PA-A | N | FED |   | EPA\_correspondence\_file.pdf p33; Supplemental\_distribution\_8570-5.pdf p1 |
| G5412 | SG20-55 | SG-A | Y | OK |   | Printed\_label\_proofs.pdf p2; EPA\_correspondence\_file.pdf p3-4 |
| G5365 | WPS-05 | W9-A | Y | OK |   | Printed\_label\_proofs.pdf p18; EPA\_correspondence\_file.pdf p30-32 |
| G5367 | WPS-55 | W9-A | Y | OK |   | Printed\_label\_proofs.pdf p18; EPA\_correspondence\_file.pdf p30-32 |

**Sheet: Open\_Orders**

| Open orders at February 12, 2026, judged for release on February 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 ship as allocated, \$79,892.  10 ship with a change, \$317,004.  9 hold, \$88,009.  Amounts are as booked.  SO-26118 and the first 6 drums of SO-26121 must leave by Friday, February 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Customer | City | State | Item | Qty | Requested | Allocated lot | Label code | Amount \$ | Gate 02/23: item and state | Gate 02/23: lot | Decision | The change | Why | What releases it |
| SO-26104 | Saginaw Fiber Products | Saginaw | MI | LDC-01 | 20 | 2026-02-24 | G5401 | D6-C | 1220 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Michigan registration runs to 06/30/2026. Label D6-C is good to 05/05/2027. |   |
| SO-26107 | Maumee Coated Fabrics | Toledo | OH | EIP40-55 | 8 | 2026-02-24 | G5444 | E2-B | 38960 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Ohio registration runs to 06/30/2026. Lot was labeled 11/20/2025, before the 01/15/2026 cutoff, so the old label stands. |   |
| SO-26109 | Reedy Branch Mills | Greer | SC | EIP40-05 | 20 | 2026-02-25 | G6030 | E2-B | 9720 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Same item, change lot G6030 to G5441 (36 pails on hand). | G6030 was labeled 01/22/2026 with the old label, after EPA's 01/15/2026 cutoff. G5441 was labeled 11/18/2025 and is fine. |   |
| SO-26112 | Textiles Choloma S.A. | Choloma | HN | AWMB-30 | 12 | 2026-03-04 | G4319 | A7-B | 10980 | Manual | N (FED) | HOLD |   | AirWash was cancelled 12/18/2024. Since 12/18/2025 export or disposal are the only ways out for it. No export paperwork is in the folder. The gate does not check exports, so this relies on a manual hold. | Purchaser acknowledgment statement signed by Textiles Choloma and sent to EPA, and export labeling added ("Not Registered for Use in the United States of America", in English and Spanish). Regulatory Affairs then releases it by hand. Target 03/03 for the 03/04 date. |
| SO-26113 | Smoky Mountain Linen | Sevierville | TN | LSQ-55 | 6 | 2026-02-24 | G5393 | L5-C | 4452 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Tennessee registration runs to 06/30/2026. Label L5-C has no MRSA claim and is good to 03/30/2027. |   |
| SO-26115 | Peach State Uniform | Macon | GA | LSQ-05 | 18 | 2026-02-25 | G5481 | L5-E | 1584 | N (STATE) | Y (OK) | HOLD |   | LaunderSan Q is missing from Georgia's 2026 certificate. The 2025 one ended 12/31/2025. The lot itself is fine. | Georgia 2026 registration for LaunderSan Q. |
| SO-26116 | Catawba Valley Textile Rental | Newton | NC | LSQ-05 | 24 | 2026-02-24 | G5377 | L5-D | 2112 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Same item, change lot G5377 to G5481 (60 pails on hand, label L5-E). | G5377 carries the MRSA label EPA refused. G5481 carries the corrected label. |   |
| SO-26118 | Haw Creek Nonwovens | Burlington | NC | FS40-55 | 40 | 2026-02-27 | G5468 | F3-E | 159200 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Same item, change lot G5468 to 28 drums from G4351 (Charlotte) plus 12 from G4358 (Greenville). Load Thursday 02/19. Last truck Friday 02/20. | G5468 carries label F3-E, which lists three uses EPA did not accept. The older F3-D drums are legal for us to ship until Saturday 02/21/2026. Haw Creek takes early delivery any weekday. |   |
| SO-26121 | Etowah Floor Covering | Dalton | GA | FS40-55 | 20 | 2026-03-02 | G6037 | F3-E | 79600 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Split. 6 drums from G4358 by Friday 02/20. Balance of 14 from G6037 after relabeling at Greenville, about 02/27, due 03/10. | G6037 carries label F3-E, same fault as Haw Creek. Etowah accepts a partial. If any of the 46 old drums fail a check, Haw Creek is filled first. |   |
| SO-26125 | Cahaba Tufting | Talladega | AL | FS40-55 | 12 | 2026-02-19 | G4358 | F3-D | 47760 | N (STATE) | N (LABEL) | HOLD |   | Alabama returned our 2026 renewal on 01/27/2026 because the fee was short. Nothing of ours except non-pesticides and Gulf States' own brand is registered there. The old drums cannot go even before 02/21. | Alabama 2026 registration for Fabri-Stat 40, then drums from G5468 or G6037 with the corrected label. |
| SO-26126 | Keystone Textile Rental | Reading | PA | LSQ-01 | 40 | 2026-02-26 | G5376 | L5-D | 2960 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Same item, change lot G5376 to G6026 (110 cases on hand, label L5-E). | G5376 carries the MRSA label EPA refused. Pennsylvania registration is current from 02/03/2026. |   |
| SO-26128 | Wabash Nonwovens | Kokomo | IN | NWG-55 | 12 | 2026-02-25 | B5347 | N4-B | 27720 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Same item, change lot B5347 to B5460 (32 drums on hand, Charlotte, label N4-C). | B5347 was made at Broad River but its label shows only our Greenville establishment number. B5460 shows both. |   |
| SO-26129 | Dan River Specialty Weavers | Danville | VA | NWG-55 | 8 | 2026-02-27 | B5460 | N4-C | 18480 | N (STATE) | Y (OK) | HOLD |   | NW Guard is missing from Virginia's 2026 certificate. The 2025 one ended 12/31/2025. The lot itself is fine. | Virginia 2026 registration for Enoree NW Guard. |
| SO-26130 | Dan River Specialty Weavers | Danville | VA | SG20-55 | 4 | 2026-02-27 | G5412 | SG-A | 8380 | N (STATE) | Y (OK) | SHIP WITH A CHANGE | Change item SG20-55 to EB20-55, lot G5374, 4 drums, if Dan River agrees. | SizeGuard 20 is not registered in Virginia, and Virginia registers by brand name. Enostat B-20 is the same product under the same EPA number, has the warp size directions, and is registered in Virginia through 12/31/2026. |   |
| SO-26131 | Upstate Linen Service | Spartanburg | SC | LDC-05 | 16 | 2026-02-24 | G5088 | D6-B | 1152 | Y (OK) | N (LABEL) | SHIP WITH A CHANGE | Same item, change lot G5088 to G6041 (64 pails on hand, label D6-D). | G5088 carries the old 1:64 dilution label. Our time to ship it ended 12/11/2025. |   |
| SO-26133 | Palmetto Mill Supply | Columbia | SC | PAW-30 | 5 | 2026-02-24 | G4329 | PA-A | 4300 | N (FED) | N (FED) | HOLD |   | Palmetto AirWash 10 rides on our cancelled AirWash registration. Our right to ship it ended 12/18/2025. South Carolina's 2026 certificate does not change that. | Nothing releases it. Cancel the order and tell Palmetto. |
| SO-26134 | Holston Tent &amp; Tarp | Kingsport | TN | MBW-55 | 4 | 2026-03-03 | G5271 | M8-A | 9840 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Our own Tennessee registration for MildewBan runs to 06/30/2026. |   |
| SO-26136 | Cape Fear Rope &amp; Cordage | Fayetteville | NC | CAT2-55 | 10 | 2026-02-26 | C25115 | CF-2 | 23100 | N (STATE) | Y (OK) | SHIP WITH A CHANGE | Change item CAT2-55 to MBW-55, lot G5271 (Greenville), 10 drums. | Catawba's North Carolina registration ended 12/31/2025. Our own MildewBan label is registered in North Carolina through 12/31/2026. Same formula, same directions. |   |
| SO-26137 | Pearl River Canvas | Columbia | MS | CAT2-05 | 20 | 2026-02-25 | C25105 | CF-2 | 4800 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Catawba's Mississippi registration was renewed through 12/31/2026 and covers this stock. |   |
| SO-26138 | Pearl River Canvas | Columbia | MS | MBW-05 | 12 | 2026-03-05 | G5268 | M8-A | 3060 | N (STATE) | Y (OK) | SHIP WITH A CHANGE | Change item MBW-05 to CAT2-05, lot C25105, 12 pails. | Our own MildewBan label is not registered in Mississippi. The Catawba-label stock is. Same formula, same directions. |   |
| SO-26140 | Gulf States Textile Care | Mobile | AL | GLR-05 | 24 | 2026-02-24 | G5366 | GS-B | 1920 | Y (OK) | N (LABEL) | HOLD |   | All GulfSan Laundry Rinse on hand (46 pails) carries the MRSA directions EPA refused. Gulf States' Alabama registration is current, so only the label is in the way. | G5366 relabeled at Greenville with a corrected GulfSan label, approved by Gulf States and Regulatory Affairs. |
| SO-26141 | Gulf States c/o Biloxi Bay Laundry | Biloxi | MS | GLP-05 | 15 | 2026-02-26 | G5329 | GP-A | 1245 | N (FED) | N (FED) | HOLD |   | The GulfSan Plus form has only our signature. It was never signed by Gulf States or sent to EPA. Mississippi registration and label text are fine. | Form 8570-5 signed by T. Marsh and sent to EPA. Then it can go as allocated. |
| SO-26143 | Blue Ridge Linen c/o Lake Keowee Resort | Seneca | SC | BLS-05 | 12 | 2026-02-25 | G5368 | BL-B | 972 | N (STATE) | Y (OK) | HOLD |   | The last South Carolina certificate in the folder ended 12/31/2025. Blue Ridge does its own renewals, so one may exist. | Copy of Blue Ridge's 2026 South Carolina certificate for BrightLine. |
| SO-26144 | Blue Ridge Linen c/o Roanoke Inn Laundry | Roanoke | VA | BLS-05 | 20 | 2026-02-25 | G5368 | BL-B | 1620 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Blue Ridge's Virginia registration runs to 12/31/2026. Label BL-B has no MRSA claim and is good to 03/30/2027. |   |
| SO-26145 | Palmetto Mill c/o Cape Fear Rope | Fayetteville | NC | MBD-05 | 10 | 2026-02-27 | G5403 | MB-B | 660 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Palmetto's North Carolina registration runs to 12/31/2026. Label MB-B is good to 05/05/2027. |   |
| SO-26147 | Peach State Uniform | Macon | GA | WPS-05 | 8 | 2026-03-02 | G5365 | W9-A | 768 | N (STATE) | Y (OK) | HOLD |   | WashPoint has never been registered in Georgia. No certificate lists it. | Georgia registration for WashPoint PAA Sour (a new application). |
| SO-26148 | Licking Valley Coatings | Cynthiana | KY | EB20-55 | 6 | 2026-02-26 | G5374 | E1-C | 12240 | Y (OK) | Y (OK) | SHIP AS ALLOCATED |   | Kentucky registration runs to 12/31/2026. Label is current. |   |
| SO-26150 | Pacific Crest Garment Dyers | Los Angeles | CA | ESF200-55 | 10 | 2026-02-25 | G5462 |   | 6100 | Y (NR) | Y (NR) | SHIP AS ALLOCATED |   | Softener, not a pesticide. Nothing to check. |   |

… (more columns in the original file)

**Sheet: Stock\_On\_Hold**

| Stopped lots and how to clear them |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Relabel in number order. 0 means ship before 02/21 and no relabel is needed. All relabeling is done at a registered plant, never at Queen City. |   |   |   |   |   |   |   |   |   |   |   |   |
| Assuming the 46 old drums leave by 02/20, 525 units need new labels: about 9 days at Ruben's 60 a day, longer for the 157 cases because each holds four bottles. Check label stock on hand for E2-C, L5-E, D6-D and N4-C. |   |   |   |   |   |   |   |   |   |   |   |   |
| Relabel order | Lot | Item | Label now | Units on hand | Warehouse | Value at list \$ | Code | Why it is stopped | Label it needs | What to do | Where | Source |
| 0 | G4351 | FS40-55 | F3-D | 28 | CLT | 111440 | LABEL | Old Fabri-Stat label; 18 months from EPA's 08/21/2024 acceptance ends 02/21/2026 | None if shipped by 02/20 | 28 drums to Haw Creek Thursday 02/19. Anything left after 02/21 needs F3-F | Greenville | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p11-14 |
| 0 | G4358 | FS40-55 | F3-D | 18 | GVL | 71640 | LABEL | Old Fabri-Stat label; 18 months from EPA's 08/21/2024 acceptance ends 02/21/2026 | None if shipped by 02/20 | 12 drums to Haw Creek, 6 to Etowah by 02/20. Anything left after 02/21 needs F3-F | Greenville | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p11-14 |
| 1 | G4348 | FS40-05 | F3-D | 30 | CLT | 11940 | LABEL | Old Fabri-Stat label; 18 months from EPA's 08/21/2024 acceptance ends 02/21/2026 | F3-F, pail size | 30 pails in Charlotte, no open order. Bring to Greenville | Greenville | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p11-14 |
| 1 | G5470 | FS40-05 | F3-E | 90 | GVL | 35820 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 | F3-F, pail size | 90 pails, no open order | Greenville | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| 1 | G5468 | FS40-55 | F3-E | 40 | GVL | 159200 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 | F3-F | 40 drums. Backup for Haw Creek, then Cahaba once Alabama is registered | Greenville | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| 1 | G6037 | FS40-55 | F3-E | 24 | GVL | 95520 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 | F3-F (new). F3-E without the three uses in Printed\_Labels row 10 | 24 drums. First 14 go to Etowah (SO-26121) | Greenville | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| 2 | G5366 | GLR-05 | GS-B | 46 | GVL | 3680 | LABEL | MRSA claim at 6 fl oz / 5 min was never accepted; EPA refused it 12/16/2024 | GS-C (new). Use L5-E directions, Gulf States name | 46 pails. Releases SO-26140 | Greenville | Printed\_label\_proofs.pdf p10, p20; EPA\_correspondence\_file.pdf p19, p36 |
| 3 | G6030 | EIP40-05 | E2-B | 40 | GVL | 19440 | LABEL | Old IP-40 label on a lot packed 01/22/2026; everything released for shipment after 01/15/2026 must carry the new label | E2-C | 40 pails | Greenville | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| 3 | G6027 | EIP40-55 | E2-B | 10 | GVL | 48700 | LABEL | Old IP-40 label on a lot packed 01/20/2026; everything released for shipment after 01/15/2026 must carry the new label | E2-C | 10 drums | Greenville | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p7 |
| 3 | B5347 | NWG-55 | N4-B | 20 | CLT | 46200 | LABEL | Made at Broad River but the label shows only the Greenville establishment number | N4-C | 20 drums in Charlotte. Broad River is the other plant that could do it | Greenville or Broad River | Printed\_label\_proofs.pdf p7-8; lot\_master\_2026-02-12.csv row 61 |
| 4 | G5163 | LDC-01 | D6-B | 55 | GVL | 3355 | LABEL | Old 1:64 dilution label; replaced 06/11/2024, so 18 months ended 12/11/2025 | D6-D | 55 cases, 220 bottles to label | Greenville | Printed\_label\_proofs.pdf p12; EPA\_correspondence\_file.pdf p34-35 |
| 4 | G5088 | LDC-05 | D6-B | 24 | GVL | 1728 | LABEL | Old 1:64 dilution label; replaced 06/11/2024, so 18 months ended 12/11/2025 | D6-D | 24 pails | Greenville | Printed\_label\_proofs.pdf p12; EPA\_correspondence\_file.pdf p34-35 |
| 4 | G5376 | LSQ-01 | L5-D | 72 | GVL | 5328 | LABEL | MRSA claim at 6 fl oz / 5 min was never accepted; EPA refused it 12/16/2024 | L5-E | 72 cases, 288 bottles to label | Greenville | Printed\_label\_proofs.pdf p10; EPA\_correspondence\_file.pdf p19, p36 |
| 4 | G5377 | LSQ-05 | L5-D | 44 | GVL | 3872 | LABEL | MRSA claim at 6 fl oz / 5 min was never accepted; EPA refused it 12/16/2024 | L5-E | 44 pails | Greenville | Printed\_label\_proofs.pdf p10; EPA\_correspondence\_file.pdf p19, p36 |
| 4 | G5153 | MBD-01 | MB-A | 30 | GVL | 1710 | LABEL | Old 1:64 dilution label; replaced 06/11/2024, so 18 months ended 12/11/2025 | MB-B, or a new label with D6-D text | 30 cases, 120 bottles to label | Greenville | Printed\_label\_proofs.pdf p12, p22; EPA\_correspondence\_file.pdf p34-35 |
| - | G4319 | AWMB-30 | A7-B | 18 | GVL | 16470 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 | Export labeling or disposal | 18 drums. 12 are on the Honduras order | Greenville | EPA\_correspondence\_file.pdf p33 |
| - | G5329 | GLP-05 | GP-A | 38 | GVL | 3154 | FED | GulfSan Plus: Notice of Supplemental Distribution never signed by Gulf States and never sent to EPA | No relabel. Needs the signed form sent to EPA | 38 pails. Releases SO-26141 | - | Supplemental\_distribution\_8570-5.pdf p5 |
| - | G4329 | PAW-30 | PA-A | 9 | GVL | 7740 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 | Export labeling or disposal | 9 drums. Cancel SO-26133 | Greenville | EPA\_correspondence\_file.pdf p33; Supplemental\_distribution\_8570-5.pdf p1 |

**Sheet: Shipment\_Exceptions**

| Customer shipments since July 1, 2025 that should not have gone |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line is tested on its ship date and ship-to state, and counted once under the first reason that applies. Voided lines, returns and warehouse transfers are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause |   |   |   |   |   |   | Lines | Amount \$ |   |   |   |   |   |
| GulfSan Plus: distributor form never signed or sent to EPA |   |   |   |   |   |   | 4 | 4980 |   |   |   |   |   |
| AirWash and Palmetto AirWash: shipped after 12/18/2025 cutoff |   |   |   |   |   |   | 5 | 7850 |   |   |   |   |   |
| Not registered in the ship-to state on the ship date |   |   |   |   |   |   | 16 | 49372 |   |   |   |   |   |
| Fabri-Stat 40 label F3-E: three uses EPA did not accept |   |   |   |   |   |   | 29 | 406358 |   |   |   |   |   |
| LaunderSan Q / GulfSan Laundry Rinse: MRSA label EPA refused |   |   |   |   |   |   | 45 | 56854 |   |   |   |   |   |
| NW Guard made at Broad River, wrong establishment number |   |   |   |   |   |   | 8 | 62370 |   |   |   |   |   |
| Enostat IP-40: old label on lot packed after 01/15/2026 |   |   |   |   |   |   | 3 | 29220 |   |   |   |   |   |
| Loomside / Mill-Brite: old dilution label after 12/11/2025 |   |   |   |   |   |   | 4 | 2770 |   |   |   |   |   |
| Total |   |   |   |   |   |   | 114 | 619774 |   |   |   |   |   |
| Not in the total: INV-51986, 12/22/2025, 6 drums of AirWash to Honduras, \$5,490. Export is allowed with paperwork we do not have in the folder. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not netted: Keystone returned 4 cases from lot G5376 on 11/05/2025 (INV-51790, \$296). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Ship date | Ship-to | State | Item | Lot | Label | Qty | Amount \$ | Code | Why | Second fault | Source | Cause |
| INV-51609 | 2025-09-23 | Gulf States Textile Care | AL | GLP-05 | G5329 | GP-A | 16 | 1328 | FED | GulfSan Plus: Notice of Supplemental Distribution never signed by Gulf States and never sent to EPA |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 155; Supplemental\_distribution\_8570-5.pdf p5 | GulfSan Plus: distributor form never signed or sent to EPA |
| INV-51780 | 2025-11-04 | Gulf States Textile Care | AL | GLP-05 | G5329 | GP-A | 16 | 1328 | FED | GulfSan Plus: Notice of Supplemental Distribution never signed by Gulf States and never sent to EPA |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 224; Supplemental\_distribution\_8570-5.pdf p5 | GulfSan Plus: distributor form never signed or sent to EPA |
| INV-51976 | 2025-12-22 | Gulf States Textile Care | AL | GLP-05 | G5329 | GP-A | 15 | 1245 | FED | GulfSan Plus: Notice of Supplemental Distribution never signed by Gulf States and never sent to EPA |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 307; Supplemental\_distribution\_8570-5.pdf p5 | GulfSan Plus: distributor form never signed or sent to EPA |
| INV-52175-2 | 2026-02-09 | Gulf States Textile Care | AL | GLP-05 | G5329 | GP-A | 13 | 1079 | FED | GulfSan Plus: Notice of Supplemental Distribution never signed by Gulf States and never sent to EPA |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 394; Supplemental\_distribution\_8570-5.pdf p5 | GulfSan Plus: distributor form never signed or sent to EPA |
| INV-51992 | 2025-12-26 | Yadkin Weaving | NC | AWMB-30 | G4319 | A7-B | 1 | 915 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 314; EPA\_correspondence\_file.pdf p33 | AirWash and Palmetto AirWash: shipped after 12/18/2025 cutoff |
| INV-52001 | 2025-12-29 | Palmetto Mill Supply | SC | PAW-30 | G4329 | PA-A | 3 | 2580 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 317; EPA\_correspondence\_file.pdf p33; Supplemental\_distribution\_8570-5.pdf p1 | AirWash and Palmetto AirWash: shipped after 12/18/2025 cutoff |
| INV-52060 | 2026-01-13 | Palmetto Mill c/o Savannah Spinning | GA | PAW-30 | G4329 | PA-A | 2 | 1720 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 347; EPA\_correspondence\_file.pdf p33; Supplemental\_distribution\_8570-5.pdf p1 | AirWash and Palmetto AirWash: shipped after 12/18/2025 cutoff |
| INV-52118 | 2026-01-27 | Reedy Branch Mills | SC | AWMB-30 | G4319 | A7-B | 1 | 915 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 | STATE: SC registration ended 12/31/2025; no certificate covers the ship date | shipments\_2025-07-01\_to\_2026-02-12.csv row 369; EPA\_correspondence\_file.pdf p33; State\_registration\_binder.pdf p22, p23, p24, p25 (expired) | AirWash and Palmetto AirWash: shipped after 12/18/2025 cutoff |
| INV-52181 | 2026-02-10 | Palmetto Mill Supply | SC | PAW-30 | G4329 | PA-A | 2 | 1720 | FED | AirWash registration cancelled 12/18/2024; our right to sell existing stock ended 12/18/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 397; EPA\_correspondence\_file.pdf p33; Supplemental\_distribution\_8570-5.pdf p1 | AirWash and Palmetto AirWash: shipped after 12/18/2025 cutoff |
| INV-51334 | 2025-07-18 | Dan River Specialty Weavers | VA | SG20-55 | G5144 | SG-A | 1 | 2095 | STATE | SizeGuard 20 has never been registered in VA on the documents in the folder |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 52; State\_registration\_binder.pdf p29, p30 (not listed) | Not registered in the ship-to state on the ship date |
| INV-51342 | 2025-07-22 | Holston Tent &amp; Tarp | TN | MBW-05 | G5268 | M8-A | 7 | 1785 | STATE | Not registered in TN on that date; cover starts 09/09/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 55; State\_registration\_binder.pdf p26, p27 (expired) | Not registered in the ship-to state on the ship date |
| INV-51348 | 2025-07-22 | Reedy Branch Mills | SC | MBW-05 | G5268 | M8-A | 6 | 1530 | STATE | Not registered in SC on that date; cover starts 08/04/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 57; State\_registration\_binder.pdf p22, p23, p24, p25 (expired) | Not registered in the ship-to state on the ship date |
| INV-51356 | 2025-07-28 | Coosa Canvas | GA | MBW-55 | G5271 | M8-A | 1 | 2460 | STATE | Not registered in GA on that date; cover starts 08/18/2025 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 60; State\_registration\_binder.pdf p5, p6, p7 (expired) | Not registered in the ship-to state on the ship date |
| INV-51567 | 2025-09-16 | Dan River Specialty Weavers | VA | SG20-55 | G5144 | SG-A | 2 | 4190 | STATE | SizeGuard 20 has never been registered in VA on the documents in the folder |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 140; State\_registration\_binder.pdf p29, p30 (not listed) | Not registered in the ship-to state on the ship date |
| INV-51804 | 2025-11-10 | Dan River Specialty Weavers | VA | SG20-55 | G5144 | SG-A | 2 | 4190 | STATE | SizeGuard 20 has never been registered in VA on the documents in the folder |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 234; State\_registration\_binder.pdf p29, p30 (not listed) | Not registered in the ship-to state on the ship date |
| INV-52021 | 2026-01-05 | Dan River Specialty Weavers | VA | SG20-55 | G5412 | SG-A | 2 | 4190 | STATE | SizeGuard 20 has never been registered in VA on the documents in the folder |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 327; State\_registration\_binder.pdf p29, p30 (not listed) | Not registered in the ship-to state on the ship date |
| INV-52027 | 2026-01-05 | Peach State Uniform | GA | LSQ-05 | G5481 | L5-E | 10 | 880 | STATE | GA registration ended 12/31/2025; no certificate covers the ship date |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 330; State\_registration\_binder.pdf p5, p6, p7 (expired) | Not registered in the ship-to state on the ship date |
| INV-52040 | 2026-01-09 | Cape Fear Rope &amp; Cordage | NC | CAT2-55 | C25115 | CF-2 | 2 | 4620 | STATE | NC registration ended 12/31/2025; no certificate covers the ship date |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 337; State\_registration\_binder.pdf p38 (expired) | Not registered in the ship-to state on the ship date |
| INV-52059 | 2026-01-13 | Lehigh Print Works | PA | EB20-05 | G5404 | E1-C | 7 | 1484 | STATE | Not registered in PA on that date; registration ended 12/31/2025 and cover starts 02/03/2026 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 346; State\_registration\_binder.pdf p20, p21 (expired) | Not registered in the ship-to state on the ship date |
| INV-52067 | 2026-01-15 | Dan River Specialty Weavers | VA | NWG-55 | B5460 | N4-C | 4 | 9240 | STATE | VA registration ended 12/31/2025; no certificate covers the ship date |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 350; State\_registration\_binder.pdf p29, p30 (expired) | Not registered in the ship-to state on the ship date |
| INV-52082 | 2026-01-20 | Blue Ridge Linen c/o Lake Keowee Resort | SC | BLS-05 | G5368 | BL-B | 8 | 648 | STATE | SC registration ended 12/31/2025; no certificate covers the ship date |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 355; State\_registration\_binder.pdf p45 (expired) | Not registered in the ship-to state on the ship date |
| INV-52085 | 2026-01-20 | Cahaba Tufting | AL | FS40-55 | G5468 | F3-E | 2 | 7960 | STATE | AL registration ended 12/31/2025; no certificate covers the ship date | LABEL: Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 | shipments\_2025-07-01\_to\_2026-02-12.csv row 356; State\_registration\_binder.pdf p2-3; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Not registered in the ship-to state on the ship date |
| INV-52140 | 2026-01-30 | Peach State Uniform | GA | LSQ-05 | G5481 | L5-E | 15 | 1320 | STATE | GA registration ended 12/31/2025; no certificate covers the ship date |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 380; State\_registration\_binder.pdf p5, p6, p7 (expired) | Not registered in the ship-to state on the ship date |
| INV-52156 | 2026-02-02 | Keystone Textile Rental | PA | LSQ-01 | G6026 | L5-E | 10 | 740 | STATE | Not registered in PA on that date; registration ended 12/31/2025 and cover starts 02/03/2026 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 385; State\_registration\_binder.pdf p20, p21 (expired) | Not registered in the ship-to state on the ship date |
| INV-52164 | 2026-02-03 | Tallapoosa Yarn Co. | AL | EB20-55 | G5374 | E1-C | 1 | 2040 | STATE | AL registration ended 12/31/2025; no certificate covers the ship date |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 390; State\_registration\_binder.pdf p2-3 | Not registered in the ship-to state on the ship date |
| INV-51239 | 2025-07-07 | Cahaba Tufting | AL | FS40-55 | G5211 | F3-E | 2 | 7960 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 14; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51261 | 2025-07-08 | Haw Creek Nonwovens | NC | FS40-55 | G5211 | F3-E | 6 | 23880 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 23; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51336 | 2025-07-18 | Etowah Floor Covering | GA | FS40-55 | G5211 | F3-E | 2 | 7960 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 53; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51370 | 2025-08-04 | Haw Creek Nonwovens | NC | FS40-55 | G5211 | F3-E | 5 | 19900 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 66; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51451 | 2025-08-18 | Dan River Specialty Weavers | VA | FS40-05 | G5288 | F3-E | 5 | 1990 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 94; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51463 | 2025-08-22 | Cahaba Tufting | AL | FS40-55 | G5211 | F3-E | 4 | 15920 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 99; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51465 | 2025-08-25 | Brazos Awning &amp; Canvas | TX | FS40-05 | G5288 | F3-E | 10 | 3980 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 100; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51467-2 | 2025-08-25 | Etowah Floor Covering | GA | FS40-55 | G5211 | F3-E | 3 | 11940 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 102; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51471-2 | 2025-08-25 | Haw Creek Nonwovens | NC | FS40-55 | G5211 | F3-E | 8 | 31840 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 104; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51594 | 2025-09-22 | Haw Creek Nonwovens | NC | FS40-55 | G5345 | F3-E | 5 | 19900 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 149; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51634 | 2025-09-29 | Etowah Floor Covering | GA | FS40-55 | G5345 | F3-E | 6 | 23880 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 165; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51638 | 2025-10-01 | Brazos Awning &amp; Canvas | TX | FS40-05 | G5288 | F3-E | 5 | 1990 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 166; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51641 | 2025-10-01 | Dan River Specialty Weavers | VA | FS40-05 | G5288 | F3-E | 5 | 1990 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 167; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51667 | 2025-10-09 | Cahaba Tufting | AL | FS40-55 | G5345 | F3-E | 2 | 7960 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 177; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51681 | 2025-10-13 | Haw Creek Nonwovens | NC | FS40-55 | G5345 | F3-E | 5 | 19900 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 183; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51766 | 2025-11-03 | Etowah Floor Covering | GA | FS40-55 | G5345 | F3-E | 4 | 15920 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 217; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51798 | 2025-11-06 | Dan River Specialty Weavers | VA | FS40-05 | G5288 | F3-E | 6 | 2388 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 231; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51802 | 2025-11-10 | Brazos Awning &amp; Canvas | TX | FS40-05 | G5288 | F3-E | 6 | 2388 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 233; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51808 | 2025-11-10 | Haw Creek Nonwovens | NC | FS40-55 | G5345 | F3-E | 8 | 31840 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 236; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |
| INV-51870 | 2025-12-01 | Cahaba Tufting | AL | FS40-55 | G5345 | F3-E | 3 | 11940 | LABEL | Label lists athletic footwear, gym bags and sports pads, which are not on the label EPA accepted 08/21/2024 |   | shipments\_2025-07-01\_to\_2026-02-12.csv row 262; Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 | Fabri-Stat 40 label F3-E: three uses EPA did not accept |

… (69 more rows in the original file)

**Sheet: Shipments\_Checked**

| Every line in the shipment file, checked on its ship date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 388 customer lines tested. 114 should not have gone. Source rows are in shipments\_2025-07-01\_to\_2026-02-12.csv. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row in file | Invoice | Line | Ship date | Type | Status | Ship-to | City | State | Item | Lot | Label code | Qty | Amount \$ | Result | Code |
| 2 | INV-51212 | 1 | 2025-07-01 | CUST | S | Haw Creek Nonwovens | Burlington | NC | EB20-55 | G5221 | E1-C | 3 | 6120 | OK | OK |
| 3 | INV-51215 | 1 | 2025-07-01 | CUST | S | Licking Valley Coatings | Cynthiana | KY | EB20-05 | G5173 | E1-C | 10 | 2120 | OK | OK |
| 4 | INV-51215 | 2 | 2025-07-01 | CUST | S | Licking Valley Coatings | Cynthiana | KY | LDC-05 | G5088 | D6-B | 8 | 576 | OK | OK |
| 5 | INV-51218 | 1 | 2025-07-01 | CUST | S | Palmetto Mill c/o Cape Fear Rope | Fayetteville | NC | MBD-01 | G5153 | MB-A | 11 | 627 | OK | OK |
| 6 | INV-51219 | 1 | 2025-07-01 | CUST | S | Textiles Choloma S.A. | Choloma | HN | ESC110-55 | G5222 |   | 6 | 3270 | OK | NR |
| 7 | INV-51221 | 1 | 2025-07-01 | CUST | S | Yadkin Weaving | Elkin | NC | SG20-55 | G5144 | SG-A | 3 | 6285 | OK | OK |
| 8 | INV-51225 | 1 | 2025-07-02 | CUST | S | Gulf Breeze Hospitality Laundry | Pensacola | FL | LSQ-55 | G5204 | L5-C | 3 | 2226 | OK | OK |
| 9 | INV-51227 | 1 | 2025-07-02 | CUST | S | Reedy Branch Mills | Greer | SC | AWMB-30 | G4319 | A7-B | 1 | 915 | OK | OK |
| 10 | INV-51229 | 1 | 2025-07-02 | CUST | S | Upstate Linen Service | Spartanburg | SC | LSQ-05 | G5223 | L5-D | 13 | 1144 | Should not have gone | LABEL |
| 11 | INV-51232 | 1 | 2025-07-03 | CUST | S | Brazos Awning &amp; Canvas | Waco | TX | EIP40-55 | G5230 | E2-B | 1 | 4870 | OK | OK |
| 12 | INV-51234 | 1 | 2025-07-07 | CUST | S | Blue Ridge Linen c/o Roanoke Inn Laundry | Roanoke | VA | BLS-05 | G5195 | BL-B | 14 | 1134 | OK | OK |
| 13 | INV-51236 | 1 | 2025-07-07 | CUST | S | Brazos Awning &amp; Canvas | Waco | TX | FS40-05 | G4348 | F3-D | 7 | 2786 | OK | OK |
| 14 | INV-51239 | 1 | 2025-07-07 | CUST | S | Cahaba Tufting | Talladega | AL | FS40-55 | G5211 | F3-E | 2 | 7960 | Should not have gone | LABEL |
| 15 | INV-51241 | 1 | 2025-07-07 | CUST | S | Dan River Specialty Weavers | Danville | VA | NWG-55 | G5214 | N4-B | 4 | 9240 | OK | OK |
| 16 | INV-51243 | 1 | 2025-07-07 | CUST | S | Etowah Floor Covering | Dalton | GA | EB20-05 | G5173 | E1-C | 13 | 2756 | OK | OK |
| 17 | INV-51244 | 1 | 2025-07-07 | CUST | S | Maumee Coated Fabrics | Toledo | OH | EIP40-55 | G5230 | E2-B | 1 | 4870 | OK | OK |
| 18 | INV-51248 | 1 | 2025-07-07 | CUST | S | Pearl River Canvas | Columbia | MS | CAT2-05 | C25105 | CF-2 | 9 | 2160 | OK | OK |
| 19 | INV-51250 | 1 | 2025-07-07 | CUST | S | Pearl River Uniform | Jackson | MS | LSQ-01 | G5182 | L5-D | 21 | 1554 | Should not have gone | LABEL |
| 20 | INV-51253 | 1 | 2025-07-07 | CUST | S | Saginaw Fiber Products | Saginaw | MI | LDC-01 | G5077 | D6-B | 9 | 549 | OK | OK |
| 21 | INV-51256 | 1 | 2025-07-07 | CUST | S | Wabash Nonwovens | Kokomo | IN | NWG-55 | G5214 | N4-B | 5 | 11550 | OK | OK |
| 22 | INV-51258 | 1 | 2025-07-07 | CUST | S | Yadkin Weaving | Elkin | NC | LDC-01 | G5077 | D6-B | 17 | 1037 | OK | OK |
| 23 | INV-51261 | 1 | 2025-07-08 | CUST | S | Haw Creek Nonwovens | Burlington | NC | FS40-55 | G5211 | F3-E | 6 | 23880 | Should not have gone | LABEL |
| 24 | INV-51263 | 1 | 2025-07-08 | CUST | S | Reedy Branch Mills | Greer | SC | SG20-55 | G5144 | SG-A | 1 | 2095 | OK | OK |
| 25 | INV-51266 | 1 | 2025-07-08 | CUST | S | Tallapoosa Yarn Co. | Alexander City | AL | ESF200-55 | G5232 |   | 2 | 1220 | OK | NR |
| 26 | INV-51267 | 1 | 2025-07-08 | CUST | S | Upstate Linen Service | Spartanburg | SC | LDC-05 | G5088 | D6-B | 9 | 648 | OK | OK |
| 27 | INV-51268 | 1 | 2025-07-09 | CUST | S | Gulf States Textile Care | Mobile | AL | GLR-05 | G5233 | GS-B | 23 | 1840 | Should not have gone | LABEL |
| 28 | INV-51269 | 1 | 2025-07-10 | CUST | S | Catawba Valley Textile Rental | Newton | NC | LSQ-05 | G5223 | L5-D | 11 | 968 | Should not have gone | LABEL |
| 29 | INV-51271 | 1 | 2025-07-10 | CUST | S | Palmetto Mill Supply | Columbia | SC | PAW-30 | G4329 | PA-A | 2 | 1720 | OK | OK |
| 30 | INV-51275 | 1 | 2025-07-10 | TRF | S | Queen City Distribution &amp; Storage | Charlotte | NC | CAT2-55 | C25115 | CF-2 | 40 | 0 | Not counted: transfer to our Charlotte warehouse |   |
| 31 | INV-51277 | 1 | 2025-07-10 | CUST | S | Reedy Branch Mills | Greer | SC | ESC110-55 | G5222 |   | 5 | 2725 | OK | NR |
| 32 | INV-51280 | 1 | 2025-07-11 | CUST | S | Blue Ridge Linen Supply | Asheville | NC | BLS-05 | G5195 | BL-B | 14 | 1134 | OK | OK |
| 33 | INV-51284 | 1 | 2025-07-11 | CUST | S | Etowah Floor Covering | Dalton | GA | EIP40-55 | G5230 | E2-B | 1 | 4870 | OK | OK |
| 34 | INV-51288 | 1 | 2025-07-14 | CUST | S | Blue Ridge Linen c/o Gatlin Lodges | Gatlinburg | TN | BLS-55 | G5262 | BL-B | 1 | 690 | OK | OK |
| 35 | INV-51291 | 1 | 2025-07-14 | CUST | S | Blue Ridge Linen c/o Lake Keowee Resort | Seneca | SC | BLS-05 | G5195 | BL-B | 9 | 729 | OK | OK |
| 36 | INV-51292 | 1 | 2025-07-14 | CUST | S | Dan River Specialty Weavers | Danville | VA | FS40-05 | G4348 | F3-D | 10 | 3980 | OK | OK |
| 37 | INV-51294 | 1 | 2025-07-14 | CUST | S | Gulf States c/o Biloxi Bay Laundry | Biloxi | MS | GLR-05 | G5233 | GS-B | 15 | 1200 | Should not have gone | LABEL |
| 38 | INV-51297 | 1 | 2025-07-14 | CUST | S | Haw Creek Nonwovens | Burlington | NC | DEF30-55 | G5241 |   | 1 | 720 | OK | NR |
| 39 | INV-51300 | 1 | 2025-07-14 | CUST | S | Holston Tent &amp; Tarp | Kingsport | TN | EIP40-05 | G5240 | E2-B | 4 | 1944 | OK | OK |
| 40 | INV-51302 | 1 | 2025-07-14 | CUST | S | Maumee Coated Fabrics | Toledo | OH | EB20-55 | G5221 | E1-C | 3 | 6120 | OK | OK |
| 41 | INV-51305 | 1 | 2025-07-14 | CUST | S | Pacific Crest Garment Dyers | Los Angeles | CA | ESF200-55 | G5232 |   | 7 | 4270 | OK | NR |
| 42 | INV-51306 | 1 | 2025-07-14 | CUST | S | Palmetto Mill Supply | Columbia | SC | MBD-05 | G5156 | MB-A | 18 | 1188 | OK | OK |
| 43 | INV-51310 | 1 | 2025-07-14 | CUST | S | Peach State Uniform | Macon | GA | LSQ-05 | G5223 | L5-D | 12 | 1056 | Should not have gone | LABEL |
| 44 | INV-51312 | 1 | 2025-07-14 | CUST | S | Reedy Branch Mills | Greer | SC | EB20-55 | G5221 | E1-C | 4 | 8160 | OK | OK |
| 45 | INV-51315 | 1 | 2025-07-14 | CUST | S | Tallapoosa Yarn Co. | Alexander City | AL | EB20-55 | G5221 | E1-C | 1 | 2040 | OK | OK |
| 46 | INV-51319 | 1 | 2025-07-14 | CUST | S | Yadkin Weaving | Elkin | NC | AWMB-30 | G4319 | A7-B | 2 | 1830 | OK | OK |
| 47 | INV-51321 | 1 | 2025-07-15 | CUST | S | Keystone Textile Rental | Reading | PA | LSQ-01 | G5182 | L5-D | 30 | 2220 | Should not have gone | LABEL |
| 48 | INV-51322 | 1 | 2025-07-15 | CUST | S | Smoky Mountain Linen | Sevierville | TN | LSQ-55 | G5204 | L5-C | 1 | 742 | OK | OK |
| 49 | INV-51326 | 1 | 2025-07-16 | CUST | S | Reedy Branch Mills | Greer | SC | EIP40-05 | G5240 | E2-B | 9 | 4374 | OK | OK |
| 50 | INV-51330 | 1 | 2025-07-17 | CUST | S | Cape Fear Rope &amp; Cordage | Fayetteville | NC | CAT2-55 | C25115 | CF-2 | 3 | 6930 | OK | OK |
| 51 | INV-51333 | 1 | 2025-07-17 | CUST | S | Lehigh Print Works | Allentown | PA | EB20-05 | G5173 | E1-C | 6 | 1272 | OK | OK |
| 52 | INV-51334 | 1 | 2025-07-18 | CUST | S | Dan River Specialty Weavers | Danville | VA | SG20-55 | G5144 | SG-A | 1 | 2095 | Should not have gone | STATE |
| 53 | INV-51336 | 1 | 2025-07-18 | CUST | S | Etowah Floor Covering | Dalton | GA | FS40-55 | G5211 | F3-E | 2 | 7960 | Should not have gone | LABEL |
| 54 | INV-51340 | 1 | 2025-07-21 | CUST | S | Saginaw Fiber Products | Saginaw | MI | NWG-55 | G5214 | N4-B | 4 | 9240 | OK | OK |
| 55 | INV-51342 | 1 | 2025-07-22 | CUST | S | Holston Tent &amp; Tarp | Kingsport | TN | MBW-05 | G5268 | M8-A | 7 | 1785 | Should not have gone | STATE |
| 56 | INV-51345 | 1 | 2025-07-22 | CUST | S | Hudson Wallcovering | Newburgh | NY | CAT2-55 | C25115 | CF-2 | 1 | 2310 | OK | OK |
| 57 | INV-51348 | 1 | 2025-07-22 | CUST | S | Reedy Branch Mills | Greer | SC | MBW-05 | G5268 | M8-A | 6 | 1530 | Should not have gone | STATE |
| 58 | INV-51351 | 1 | 2025-07-24 | CUST | S | Etowah Floor Covering | Dalton | GA | EB20-05 | G5173 | E1-C | 8 | 1696 | OK | OK |

… (341 more rows and more columns in the original file)

**Sheet: Calendar**

| Due to EPA and the states, February 2026 through February 2027 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| "Start or file by" dates are my suggestion: about six weeks ahead for renewals. The states' own processing times are not in the folder. |   |   |   |   |   |   |   |
| Due | Start or file by | Agency | What | Products | Who | Status | Source |
| 2026-02-18 | Now | EPA | Confirm MildewBan (87462-8) status and pay the 2026 maintenance fee, late | MildewBan WB | Regulatory Affairs | OVERDUE. Was due 01/15/2026 | EPA\_correspondence\_file.pdf p37; Reg\_Tracker\_v14.xlsx Calendar row 2 |
| 2026-02-18 | Now | Alabama | Resubmit 2026 renewal on the 2026 fee schedule | Enostat B-20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside. Ask about SizeGuard 20 and MildewBan WB | Regulatory Affairs | OVERDUE. Lapsed 12/31/2025 | State\_registration\_binder.pdf p2-3 |
| 2026-02-20 | 02/19 | EPA | Last working day to ship Fabri-Stat drums with label F3-D. Legal end is Saturday 02/21/2026 | Lots G4351, G4358, G4348 | Ruben Watkins | Open | EPA\_correspondence\_file.pdf p13; Printed\_label\_proofs.pdf p5 |
| 2026-02-20 | 02/20 | EPA | GulfSan Plus form 8570-5: get T. Marsh's signature and send it in | GulfSan Plus | Regulatory Affairs | OVERDUE. Product has shipped since 09/23/2025 | Supplemental\_distribution\_8570-5.pdf p5 |
| 2026-02-20 | 02/20 | Georgia | Apply to add LaunderSan Q (left off 2026) and WashPoint (never registered) | LaunderSan Q, WashPoint PAA Sour | Regulatory Affairs | OVERDUE for LaunderSan Q | State\_registration\_binder.pdf p5, p7 |
| 2026-02-20 | 02/20 | Virginia | Apply to add NW Guard (left off 2026) and SizeGuard 20 (never registered) | Enoree NW Guard, SizeGuard 20 | Regulatory Affairs | OVERDUE for NW Guard | State\_registration\_binder.pdf p29-30 |
| 2026-02-20 | 02/20 | South Carolina | Get Blue Ridge's 2026 certificate for BrightLine, or stop | BrightLine | Julie Ferguson, Blue Ridge | Open | State\_registration\_binder.pdf p45 |
| 2026-02-25 | 02/25 | EPA | Send final printed label F3-F before any relabeled drum is released. Send GS-C and any other new label the same way | Fabri-Stat 40, GulfSan Laundry Rinse | Regulatory Affairs | Open | EPA\_correspondence\_file.pdf p13, p19 |
| 2026-03-01 | 02/27 | EPA | Annual pesticide production report for 2025, Form 3540-16, Greenville plant. 03/01 is a Sunday. Broad River files its own | All products made at Greenville | Regulatory Affairs | Not on the tracker. Nothing in the folder shows it filed | Not in the folder. Federal rule: 40 CFR 167.85 |
| 2026-03-04 | 03/03 | EPA | Purchaser acknowledgment statement for the Honduras AirWash order, in hand and sent before the drums leave. Also find the one for INV-51986 (12/22/2025) | AirWash MB-10 | Regulatory Affairs | Open | EPA\_correspondence\_file.pdf p33; Not in the folder. Federal rule: 40 CFR 168.75 |
| 2026-03-10 | 02/20 | EPA | Last day for voluntary disclosure under EPA's audit policy, counting 21 days from 02/17/2026. Counsel decides whether and how | Shipment\_Exceptions | Regina Young with counsel | Decision needed | Not in the folder. EPA Audit Policy, 65 FR 19618 |
| 2026-03-31 | 02/27 | Texas | Two-year renewal. Gate rows for TX turn false on 04/01 unless renewed and reloaded | Enostat B-20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p28 |
| 2026-06-30 | 05/15 | Michigan | Annual renewal | Enostat B-20, Enostat IP-40, NW Guard, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p12 |
| 2026-06-30 | 05/15 | Ohio | Annual renewal | Enostat B-20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p19 |
| 2026-06-30 | 05/15 | Tennessee | Annual renewal. Leave AirWash off | Enostat B-20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside, MildewBan WB (our label) | Regulatory Affairs | Open | State\_registration\_binder.pdf p26-27 |
| 2026-06-30 | 05/15 | Tennessee | Blue Ridge renews BrightLine. Get the copy | BrightLine | Julie Ferguson, Blue Ridge | Open | State\_registration\_binder.pdf p46 |
| 2026-06-30 | 06/15 | Tennessee | Catawba-label MildewBan stops here. Catawba will not renew | CAT2-05, CAT2-55 | Chidi Vargas | Open | State\_registration\_binder.pdf p32, p41 |
| 2026-10-01 | 10/01 | New York, Florida, Mississippi | Decide whether to register our own MildewBan label. Catawba cover ends 12/31/2026 | MildewBan WB | Regina Young | Open | State\_registration\_binder.pdf p34, p37, p39 |
| 2026-12-31 | 11/13 | Florida | Two-year renewal | Enostat B-20, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p4 |
| 2026-12-31 | 11/13 | Georgia | Annual renewal. Add any product registered in 2026 | Enostat B-20, SizeGuard 20, Enostat IP-40, Fabri-Stat 40, NW Guard, Loomside, MildewBan WB | Regulatory Affairs | Open | State\_registration\_binder.pdf p7 |
| 2026-12-31 | 11/13 | Indiana | Annual renewal | Enostat B-20, Fabri-Stat 40, NW Guard, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p9 |
| 2026-12-31 | 11/13 | Kentucky | Annual renewal | Enostat B-20, Enostat IP-40, Fabri-Stat 40, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p11 |
| 2026-12-31 | 11/13 | Mississippi | Annual renewal | Enostat B-20, Enostat IP-40, Fabri-Stat 40, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p14 |
| 2026-12-31 | 11/13 | North Carolina | Annual renewal | Enostat B-20, SizeGuard 20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside, MildewBan WB, WashPoint | Regulatory Affairs | Open | State\_registration\_binder.pdf p18 |
| 2026-12-31 | 11/13 | Pennsylvania | Annual renewal. File early: 2026 was issued 02/03, a month late | Enostat B-20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p21 |
| 2026-12-31 | 11/13 | South Carolina | Annual renewal | Enostat B-20, SizeGuard 20, Enostat IP-40, Fabri-Stat 40, NW Guard, LaunderSan Q, Loomside, MildewBan WB, WashPoint | Regulatory Affairs | Open | State\_registration\_binder.pdf p25 |
| 2026-12-31 | 11/13 | Virginia | Annual renewal. Add any product registered in 2026 | Enostat B-20, Enostat IP-40, Fabri-Stat 40, LaunderSan Q, Loomside | Regulatory Affairs | Open | State\_registration\_binder.pdf p30 |
| 2026-12-31 | 11/13 | Alabama | Annual renewal, once 2026 is reinstated. Assumes the period ends 12/31 as in 2025 | Products reinstated in 2026 | Regulatory Affairs | Open | State\_registration\_binder.pdf p2 |
| 2026-12-31 | 11/13 | NC, VA | Blue Ridge renews BrightLine (and SC if registered). Get the copies | BrightLine | Julie Ferguson, Blue Ridge | Open | State\_registration\_binder.pdf p44, p48 |
| 2026-12-31 | 11/13 | AL, FL, GA, MS | Gulf States renews GulfSan products. Get the copies | GulfSan Laundry Rinse (all four), GulfSan Plus (AL, MS) | T. Marsh, Gulf States | Open | State\_registration\_binder.pdf p51-52, p54, p57 |
| 2026-12-31 | 11/13 | GA, NC, SC | Palmetto renews Mill-Brite. Get the copies. Palmetto AirWash should come off | Mill-Brite Disinfectant | D. Palmer, Palmetto | Open | State\_registration\_binder.pdf p59, p61, p63 |
| 2026-12-31 | 12/15 | EPA | Last day to sell Catawba-label MildewBan anywhere. FL, MS and NY state cover ends the same day | CAT2-05, CAT2-55 (lots C25105, C25115) | Chidi Vargas | Open | EPA\_correspondence\_file.pdf p27; State\_registration\_binder.pdf p34, p37, p39 |
| 2027-01-15 | 01/05/2027 | EPA | 2027 maintenance fee. Eight products, MildewBan included, AirWash left off | 87462-1, -2, -3, -4, -5, -6, -8, -9 | Regulatory Affairs | Open | EPA\_correspondence\_file.pdf p33, p37; Reg\_Tracker\_v14.xlsx Calendar row 6 |
| 2027-01-22 | 12/18/2026 | EPA | WashPoint storage stability and corrosion studies, 18 months from 07/22/2025. Study started October 2025, so a full year ends October 2026 | WashPoint PAA Sour | Regulatory Affairs | In progress at Piedmont Analytical. Get a report date | EPA\_correspondence\_file.pdf p30; Reg\_Tracker\_v14.xlsx EPA Regs row 10 |
| 2027-02-28 | 02/26/2027 | EPA | 2026 production report falls due 03/01/2027, just outside this calendar | All products made at Greenville | Regulatory Affairs | Open | Not in the folder. Federal rule: 40 CFR 167.85 |
| 2027-02-28 | 02/26/2027 | EPA | Plan ahead: old labels L5-C and BL-B end 03/30/2027, D6-C and MB-B end 05/05/2027 | LaunderSan Q drums, BrightLine, Loomside, Mill-Brite | Ruben Watkins | Open | EPA\_correspondence\_file.pdf p19, p23 |

**Sheet: EPA\_Registrations**

| EPA registrations, company number 87462 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| File and page in the last column. "Last accepted label" is the newest label EPA accepted. |   |   |   |   |   |   |   |   |   |
| EPA Reg. No. | Product | Active ingredient | Status at 02/23/2026 | Last accepted label | Later notification | Cleared federally (Y/N) | 2026 maintenance fee | Note | Source |
| 87462-1 | Enostat B-20 (alternate name SizeGuard 20) | 1,2-Benzisothiazolin-3-one 19.3% | Registered | 2019-04-12 | 2022-02-17 | Y | 2026 fee filed |   | EPA\_correspondence\_file.pdf p1-4, p37 |
| 87462-2 | Enostat IP-40 | 3-Iodo-2-propynyl butylcarbamate 40.0% | Registered | 2025-01-15 |   | Y | 2026 fee filed | Stock packed after 01/15/2026 must carry label E2-C | EPA\_correspondence\_file.pdf p5-8, p37 |
| 87462-3 | Fabri-Stat 40 | 3-(Trihydroxysilyl)propyldimethyloctadecyl ammonium chloride 40.0% | Registered | 2024-08-21 |   | Y | 2026 fee filed | Printed label F3-E does not match the accepted label | EPA\_correspondence\_file.pdf p9-14, p37 |
| 87462-4 | Enoree NW Guard | Sodium 2-pyridinethiol-1-oxide 40.0% | Registered | 2020-09-22 |   | Y | 2026 fee filed | Also made at Broad River, Gaffney | EPA\_correspondence\_file.pdf p15-16, p37 |
| 87462-5 | LaunderSan Q | ADBAC 6.0%, DDAC 4.0% | Registered | 2025-09-30 |   | Y | 2026 fee filed | Accepted with two required label changes. MRSA only at 9 fl oz per 100 lb for 10 minutes | EPA\_correspondence\_file.pdf p17-20, p36-37 |
| 87462-6 | Loomside Disinfectant Cleaner | ADBAC 4.6%, DDAC 6.9% | Registered | 2025-11-05 |   | Y | 2026 fee filed | The 06/11/2024 acceptance is filed out of order at p34-35 | EPA\_correspondence\_file.pdf p21-24, p34-35, p37 |
| 87462-7 | AirWash MB-10 | Methylene bis(thiocyanate) 10.0% | Cancelled 12/18/2024 | 2016-06-14 |   | N | No fee due | Our right to sell ended 12/18/2025. Export under FIFRA section 17 or disposal only | EPA\_correspondence\_file.pdf p25-26, p33 |
| 87462-8 (was 71995-2) | MildewBan WB | 2-(4-Thiazolyl)benzimidazole 20.0% | Registered. Fee not shown as paid | 2025-06-30 |   | Y | NOT on the 2026 fee filing | Transferred from Catawba 06/30/2025. EPA can cancel a registration for an unpaid fee. No cancellation is in the folder. Catawba-label stock may be sold through 12/31/2026 | EPA\_correspondence\_file.pdf p27-29, p37 |
| 87462-9 | WashPoint PAA Sour | Peroxyacetic acid 5.3%, hydrogen peroxide 23.0% | Registered, conditional | 2025-07-22 |   | Y | 2026 fee filed | Storage stability and corrosion studies due to EPA 01/22/2027 | EPA\_correspondence\_file.pdf p30-31, p37 |

**Sheet: Label\_Versions**

| EPA label decisions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row for each label EPA accepted, or refused, in the correspondence file. |   |   |   |   |   |   |   |   |
| EPA Reg. No. | Product | EPA date | Action | What changed | Decision no. | Status at 02/23/2026 | We may ship the old label through | Source |
| 87462-1 | Enostat B-20 | 2019-04-12 | Amendment accepted | Formatting, first aid statement | 548812 | In force |   | EPA\_correspondence\_file.pdf p1-2 |
| 87462-1 | Enostat B-20 | 2022-02-17 | Notification accepted | Adds brand name SizeGuard 20 | 580277 | In force |   | EPA\_correspondence\_file.pdf p3-4 |
| 87462-2 | Enostat IP-40 | 2018-08-08 | Amendment accepted | Adds awning and tent fabrics | 539106 | Replaced 01/15/2025 |   | EPA\_correspondence\_file.pdf p5-6 |
| 87462-2 | Enostat IP-40 | 2025-01-15 | Registration review label | Lower top rate, children's textiles removed, respirator added | 597740 | In force. Old label allowed only on stock released for shipment by 01/15/2026, no end date for that stock |   | EPA\_correspondence\_file.pdf p7-8 |
| 87462-3 | Fabri-Stat 40 | 2018-10-30 | Amendment accepted | Adds foam and spray | 541390 | Replaced 08/21/2024 | 2026-02-21 | EPA\_correspondence\_file.pdf p9-10, p13 |
| 87462-3 | Fabri-Stat 40 | 2023-05-09 | Notification accepted | Adds footwear, gym bags, sports pads | 588935 | Replaced 08/21/2024 | 2026-02-21 | EPA\_correspondence\_file.pdf p11-13 |
| 87462-3 | Fabri-Stat 40 | 2024-08-21 | Amendment accepted | Exhaust application, lower rates, respirator. Filed 03/02/2023, before the notification, and does not list its three added uses | 586604 | In force |   | EPA\_correspondence\_file.pdf p13-14 |
| 87462-4 | Enoree NW Guard | 2020-09-22 | Amendment accepted | Adds wet-laid process additives | 562018 | In force |   | EPA\_correspondence\_file.pdf p15-16 |
| 87462-5 | LaunderSan Q | 2021-05-18 | Amendment accepted | Adds mop heads and mats | 569455 | Replaced 09/30/2025 | 2027-03-30 | EPA\_correspondence\_file.pdf p17-19 |
| 87462-5 | LaunderSan Q | 2024-12-16 | Notification REFUSED | MRSA claim. Needs efficacy review | 599871 | Never accepted. Nothing may ship on it |   | EPA\_correspondence\_file.pdf p36 |
| 87462-5 | LaunderSan Q | 2025-09-30 | Amendment accepted with comments | MRSA claim allowed only at 9 fl oz / 10 min. "Hospital-strength" must come off | 601582 | In force with the two changes |   | EPA\_correspondence\_file.pdf p19-20 |
| 87462-6 | Loomside Disinfectant Cleaner | 2021-03-03 | Amendment accepted | Adds Pseudomonas. 2 fl oz per gallon | 566730 | Replaced 06/11/2024 | 2025-12-11 | EPA\_correspondence\_file.pdf p21-22, p34 |
| 87462-6 | Loomside Disinfectant Cleaner | 2024-06-11 | Amendment accepted | Adds Influenza A. 3 fl oz per gallon | 593348 | Replaced 11/05/2025 | 2027-05-05 | EPA\_correspondence\_file.pdf p34-35, p23 |
| 87462-6 | Loomside Disinfectant Cleaner | 2025-11-05 | Amendment accepted | Adds SARS-CoV-2. 5 min for viruses | 603217 | In force |   | EPA\_correspondence\_file.pdf p23-24 |
| 87462-7 | AirWash MB-10 | 2016-06-14 | Amendment accepted | Environmental hazard statement | 514466 | Registration cancelled 12/18/2024 | 2025-12-18 | EPA\_correspondence\_file.pdf p25-26, p33 |
| 71995-2 | MildewBan WB (Catawba) | 2020-11-09 | Accepted label | Catawba's label |   | Replaced by transfer 06/30/2025 | 2026-12-31 | EPA\_correspondence\_file.pdf p27, p29 |
| 87462-8 | MildewBan WB | 2025-06-30 | Transfer label accepted | Our number, name and address |   | In force |   | EPA\_correspondence\_file.pdf p27-28 |
| 87462-9 | WashPoint PAA Sour | 2025-07-22 | New registration, conditional | First label | 598119 | In force |   | EPA\_correspondence\_file.pdf p30-31 |

**Sheet: Printed\_Labels**

| Printed labels compared with the EPA-accepted label |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each proof was compared line by line with the EPA label it was drawn from. |   |   |   |   |   |   |   |   |   |   |
| Label code | Product | EPA no. on label | Plant no. on label | Print date | EPA label it was drawn from | Compared with the EPA label | May we ship it? | Units on hand | Final printed label sent to EPA | Source |
| E1-C | Enostat B-20 | 87462-1 | 87462-SC-1 | 2022-03-08 | 04/12/2019 | Matches | Yes, no end date | 100 |   | Printed\_label\_proofs.pdf p1; EPA\_correspondence\_file.pdf p1-4 |
| SG-A | SizeGuard 20 | 87462-1 | 87462-SC-1 | 2022-03-21 | 04/12/2019 + 02/17/2022 | Matches | Yes, no end date | 14 |   | Printed\_label\_proofs.pdf p2; EPA\_correspondence\_file.pdf p1-4 |
| E2-B | Enostat IP-40 | 87462-2 | 87462-SC-1 | 2018-09-11 | 08/08/2018 | Matches the old label | Only on lots packed by 01/15/2026 | 114 |   | Printed\_label\_proofs.pdf p3; EPA\_correspondence\_file.pdf p5-8 |
| E2-C | Enostat IP-40 | 87462-2 | 87462-SC-1 | 2025-11-24 | 01/15/2025 | Matches | Yes, no end date | 24 | 12/11/2025, p32 | Printed\_label\_proofs.pdf p4; EPA\_correspondence\_file.pdf p7-8 |
| F3-D | Fabri-Stat 40 | 87462-3 | 87462-SC-1 | 2023-06-05 | 10/30/2018 + 05/09/2023 | Matches the old label | Through 02/21/2026 only | 76 |   | Printed\_label\_proofs.pdf p5; EPA\_correspondence\_file.pdf p9-14 |
| F3-E | Fabri-Stat 40 | 87462-3 | 87462-SC-1 | 2024-09-23 | 08/21/2024 | DOES NOT MATCH. Adds "Athletic footwear, insoles and linings; Gym bags and equipment bags; Sports pads and helmet liners" | No | 154 | None in folder | Printed\_label\_proofs.pdf p6; EPA\_correspondence\_file.pdf p13-14 |
| N4-B | Enoree NW Guard | 87462-4 | 87462-SC-1 | 2020-10-19 | 09/22/2020 | Matches, Greenville number only | Greenville lots yes. Broad River lots no | 30 |   | Printed\_label\_proofs.pdf p7; EPA\_correspondence\_file.pdf p15-16 |
| N4-C | Enoree NW Guard | 87462-4 | 87462-SC-1 (G), 81377-SC-1 (B) | 2025-10-27 | 09/22/2020 | Matches, both plant numbers | Yes, no end date | 38 | None in folder | Printed\_label\_proofs.pdf p8; EPA\_correspondence\_file.pdf p15-16 |
| L5-C | LaunderSan Q | 87462-5 | 87462-SC-1 | 2021-06-10 | 05/18/2021 | Matches the old label | Through 03/30/2027 | 26 |   | Printed\_label\_proofs.pdf p9; EPA\_correspondence\_file.pdf p17-19 |
| L5-D | LaunderSan Q | 87462-5 | 87462-SC-1 | 2024-10-21 | Notification of 10/07/2024, refused 12/16/2024 | NEVER ACCEPTED. MRSA at 6 fl oz / 5 min and "Hospital-strength" | No | 116 |   | Printed\_label\_proofs.pdf p10; EPA\_correspondence\_file.pdf p19, p36 |
| L5-E | LaunderSan Q | 87462-5 | 87462-SC-1 | 2025-11-18 | 09/30/2025 | Matches, both EPA changes made | Yes, no end date | 170 | 11/24/2025, p32 | Printed\_label\_proofs.pdf p11; EPA\_correspondence\_file.pdf p19-20 |
| D6-B | Loomside Disinfectant Cleaner | 87462-6 | 87462-SC-1 | 2021-04-06 | 03/03/2021 | Matches the label before last | No. Ended 12/11/2025 | 79 |   | Printed\_label\_proofs.pdf p12; EPA\_correspondence\_file.pdf p21-22, p34 |
| D6-C | Loomside Disinfectant Cleaner | 87462-6 | 87462-SC-1 | 2025-05-20 | 06/11/2024 | Matches the old label | Through 05/05/2027 | 80 | None in folder | Printed\_label\_proofs.pdf p13; EPA\_correspondence\_file.pdf p34-35, p23 |
| D6-D | Loomside Disinfectant Cleaner | 87462-6 | 87462-SC-1 | 2025-12-09 | 11/05/2025 | Matches | Yes, no end date | 64 | 12/11/2025, p32 | Printed\_label\_proofs.pdf p14; EPA\_correspondence\_file.pdf p23-24 |
| A7-B | AirWash MB-10 | 87462-7 | 87462-SC-1 | 2016-08-02 | 06/14/2016 | Matches | No. Registration cancelled | 18 |   | Printed\_label\_proofs.pdf p15; EPA\_correspondence\_file.pdf p25-26, p33 |
| CF-2 | MildewBan WB (Catawba stock) | 71995-2 | 71995-NC-1 | 2020-12-01 | 11/09/2020 | Matches | Through 12/31/2026 | 74 |   | Printed\_label\_proofs.pdf p16; EPA\_correspondence\_file.pdf p27, p29 |
| M8-A | MildewBan WB | 87462-8 | 87462-SC-1 | 2025-07-09 | 06/30/2025 | Matches | Yes, no end date | 55 | None in folder | Printed\_label\_proofs.pdf p17; EPA\_correspondence\_file.pdf p27-28 |
| W9-A | WashPoint PAA Sour | 87462-9 | 87462-SC-1 | 2025-09-08 | 07/22/2025 | Matches | Yes, no end date | 46 | 09/18/2025, p32 | Printed\_label\_proofs.pdf p18; EPA\_correspondence\_file.pdf p30-31 |
| BL-B | BrightLine Linen Sanitizer | 87462-5-69821 | 87462-SC-1 | 2021-07-14 | 05/18/2021 (L5-C text) | Matches the old label | Through 03/30/2027 | 66 |   | Printed\_label\_proofs.pdf p19; EPA\_correspondence\_file.pdf p17-19 |
| GS-B | GulfSan Laundry Rinse | 87462-5-74406 | 87462-SC-1 | 2024-11-12 | L5-D text, refused 12/16/2024 | NEVER ACCEPTED. MRSA at 6 fl oz / 5 min | No | 46 |   | Printed\_label\_proofs.pdf p20; EPA\_correspondence\_file.pdf p19, p36 |
| GP-A | GulfSan Plus | 87462-5-74406 | 87462-SC-1 | 2025-07-28 | 05/18/2021 (L5-C text) | Matches the old label | Not until the distributor form is signed and sent. Then through 03/30/2027 | 38 |   | Printed\_label\_proofs.pdf p21; EPA\_correspondence\_file.pdf p17-19 |
| MB-A | Mill-Brite Disinfectant | 87462-6-90133 | 87462-SC-1 | 2021-05-11 | 03/03/2021 (D6-B text) | Matches the label before last | No. Ended 12/11/2025 | 30 |   | Printed\_label\_proofs.pdf p22; EPA\_correspondence\_file.pdf p21-22, p34 |
| MB-B | Mill-Brite Disinfectant | 87462-6-90133 | 87462-SC-1 | 2025-08-19 | 06/11/2024 (D6-C text) | Matches the old label | Through 05/05/2027 | 40 |   | Printed\_label\_proofs.pdf p23; EPA\_correspondence\_file.pdf p34-35, p23 |
| PA-A | Palmetto AirWash 10 | 87462-7-90133 | 87462-SC-1 | 2017-03-30 | 06/14/2016 (A7-B text) | Matches | No. Registration cancelled | 9 |   | Printed\_label\_proofs.pdf p24; EPA\_correspondence\_file.pdf p25-26, p33 |

**Sheet: Distributor\_Products**

| Distributor products |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The distributor holds the state registrations. We are the EPA registrant and answer for the label. |   |   |   |   |   |   |   |   |   |   |   |   |
| Distributor | Company no. | Product | EPA Reg. No. | Made from | We signed | They signed | Sent to EPA | Form 8570-5 | State registrations (held by the distributor) | Label codes | Cleared federally (Y/N) | Source |
| Blue Ridge Linen Supply Co. | 69821 | BrightLine Linen Sanitizer | 87462-5-69821 | LaunderSan Q | 2021-06-22 | 2021-06-28 | 2021-06-30 | Complete | NC, VA to 12/31/2026. TN to 06/30/2026. SC ended 12/31/2025, no 2026 copy | BL-B | Y | Supplemental\_distribution\_8570-5.pdf p3; State\_registration\_binder.pdf p43-48 |
| Gulf States Textile Care, LLC | 74406 | GulfSan Laundry Rinse | 87462-5-74406 | LaunderSan Q | 2022-08-10 | 2022-08-15 | 2022-08-16 | Complete | AL, FL, GA, MS to 12/31/2026 | GS-B (cannot ship) | Y | Supplemental\_distribution\_8570-5.pdf p4; State\_registration\_binder.pdf p49-57 |

… (the rest is in the original file)

## Memo\_to\_Regina\_Young.docx

[Open the file](output/Memo_to_Regina_Young.docx) · Word document, 40 KB

**MEMO**

**To:** Regina Young, VP Operations (for discussion with Margaret Powell, Wednesday, February 18)  
**From:** Regulatory Affairs **Date:** February 17, 2026  
**Subject:** What can ship, what stops, and what we do first

**Nineteen of our 28 open orders can move. Nine must stop.** Nine of the 19 go as planned and ten need a change. The urgent one is Haw Creek (\$159,200). The 40 drums set aside for it have a wrong label and cannot go. We have 46 older drums that can legally ship, but only if they **leave by this Friday, February 20**.

Our products that stop germs or mildew are pesticides by law. We may ship a container only if EPA has registered the product, the state it is going to has registered it, and the label matches the one EPA accepted. If any one of these fails, shipping it is a violation and we are the ones who answer for it. Of our 46 lots in stock, 18 fail on February 23.

##### What stops

| **Orders**                                          | **Why**                                                                                                                   | **What frees it**                                                 |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| Cahaba, AL, \$47,760                                | Alabama sent back our 2026 renewal because the fee was short. None of our own pesticides is registered there.             | Refile with the right fee. Then relabeled drums.                  |
| Dan River, VA, \$18,480 (NW Guard)                  | Left off Virginia's 2026 certificate.                                                                                     | Virginia adds it.                                                 |
| Peach State, GA, \$1,584 and \$768                  | LaunderSan Q was left off Georgia's 2026 certificate. WashPoint was never registered there.                               | Georgia adds both.                                                |
| Honduras, \$10,980; Palmetto, SC, \$4,300 (AirWash) | EPA cancelled AirWash at our request. Our last day to sell it in the U.S. was December 18.                                | Honduras: export papers and labels. Palmetto: nothing. Cancel it. |
| Gulf States, AL, \$1,920 and MS, \$1,245            | The Alabama order has a label EPA refused. The Mississippi product's EPA form was never signed by Gulf States or sent in. | New label. Signed form sent to EPA.                               |
| Blue Ridge, SC, \$972                               | We have no 2026 South Carolina certificate.                                                                               | Blue Ridge sends us a copy, if it has one.                        |

##### What can still move, and how

- **Haw Creek:** send 28 old drums from Charlotte and 12 from Greenville, loaded Thursday. They take early delivery any weekday. If the drums slip or fail Ruben's check, we relabel the 40 new drums in Greenville on February 26 and ship on the 27th. That is tight for their March 2 start, and late costs us \$6,500 a day.

- **Etowah:** 6 old drums by Friday. The other 14 follow about February 27, once relabeled. They want them by March 10.

- **Five orders** ship the same product from a lot with a good label: Reedy Branch, Catawba Valley, Keystone, Wabash and Upstate.

- **Three orders** need the customer to accept a different item number for the same formula: Dan River (SizeGuard), Cape Fear and Pearl River (both MildewBan). Chidi should call them.

##### Ruben's label plan: no, on both points

**The drums are in the wrong order.** The new F3-E label lists three uses (footwear, gym bags, sports pads) that are not on the label EPA accepted in August 2024. No F3-E drum can ship. The old drums Ruben is leaving till last are the legal ones, until Saturday, February 21.

**Queen City cannot put on labels.** The law treats labeling a pesticide as making it, and only a plant registered with EPA may do that. Queen City is a warehouse with no EPA number in our records, so its \$4 a drum quote is no use to us. All relabeling goes to Greenville. There are 525 containers and cases to do. At Ruben's 60 a day that is nine working days or more, with Fabri-Stat first.

##### What we tell Clyde

"Do not reprint F3-E. We need a corrected label, F3-F, with these words taken out of the use sites: Athletic footwear, insoles and linings; Gym bags and equipment bags; Sports pads and helmet liners. Nothing else changes. 500 for drums and 130 for pails, on the rush. Proof to Regulatory Affairs on Wednesday."

If we approve the proof Wednesday, rush labels arrive February 25. Normal time is March 2. The rush costs 35% more, but it is our only backup for Haw Creek. Ruben should destroy the 70 or so F3-E labels he has left.

##### What already went out

Since July 1, **114 of 388 customer shipment lines should not have gone, worth \$619,774**. The Fabri-Stat F3-E label accounts for \$406,358 of it. One set matters for health: 45 lines of LaunderSan Q and GulfSan told laundries that a dose kills MRSA when EPA accepts that claim only at half again the dose and twice the time. Those customers need to be told. EPA can reduce penalties for companies that report their own violations within 21 days of finding them. Counting from today, that is March 10. **Call an environmental lawyer this week**, before anyone writes to EPA or customers about past shipments.

##### What we do first

| **By**   | **Who**                   | **What**                                                                                                                                                                        |
|----------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wed 2/18 | Ruben                     | Tag the 18 stopped lots and hold the nine stopped orders by hand. Of the tagged lots, only the old Fabri-Stat drums may leave. The new system does not protect us until Monday. |
| Wed 2/18 | Regina, Margaret          | Approve this plan and the rush labels. Call the lawyer. Name who may change a Y or N, and who signs off exports.                                                                |
| Wed 2/18 | Chidi                     | Confirm early delivery with Haw Creek and the split with Etowah. Call the three item-change customers and the customers on hold.                                                |
| Wed 2/18 | Regulatory Affairs        | Answer Clyde. Ask EPA about MildewBan: it was **left off our 2026 fee payment**, due January 15. Pay it.                                                                        |
| Thu 2/19 | Ruben                     | Check the September 2024 drums are still good. Load Haw Creek, then Etowah. Friday is the last day.                                                                             |
| Thu 2/19 | Ethan                     | Load the two tables. Test Friday.                                                                                                                                               |
| Fri 2/20 | Regulatory Affairs        | Refile Alabama. Apply to Georgia and Virginia. Get the Gulf States signature (T. Marsh) and Blue Ridge certificate (Julie Ferguson).                                            |
| Fri 2/27 | Ruben; Regulatory Affairs | Fabri-Stat relabeled, new label filed with EPA first, Etowah's 14 shipped. Our yearly EPA production report is also due (March 1 is a Sunday).                                  |
| Tue 3/31 | Regulatory Affairs        | Texas renewed and the tables reloaded. A Y does not appear to turn itself off when a registration ends. Michigan, Ohio and Tennessee follow on June 30.                         |

##### What the documents do not settle

**MildewBan** is loaded as Y because nothing shows EPA has cancelled it. If EPA says otherwise before Thursday night, four orders (\$40,800) stop. I also assumed that EPA meant to leave off the three Fabri-Stat uses, that Alabama allows no sales while we refile, and that SizeGuard is not registered in eight states whose certificates do not name it (no open orders there). The workbook's Open_Questions tab has all 18 questions and who can answer each.
