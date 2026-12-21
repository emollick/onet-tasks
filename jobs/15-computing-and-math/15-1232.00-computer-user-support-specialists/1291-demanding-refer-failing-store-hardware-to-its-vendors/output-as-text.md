# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Tessaly\_notice\_letter.docx

[Open the file](output/1_Tessaly_notice_letter.docx) · Word document, 40 KB

**Halvorsen Markets, Inc.**

Strategic Sourcing, 2210 Airport Way South, Seattle, WA 98134

March 10, 2026

**By overnight courier.** Copy by email the same day to contractclaims@tessalyretail.com

Contract Manager, Warranty and Contract Claims  
Tessaly Retail Systems, Inc.  
4100 SW Millrace Court, Suite 300, Beaverton, OR 97005

**Agreement TRS-MPA-2019-0463. Notice of Epidemic Failure (Section 9), firmware request (8.7), warranty claims (8.3 and 8.6) and request to hold and return parts (10.5)**

To the Contract Manager:

Calder C240E and C480E drives that Tessaly delivered to us in 2022 with firmware CE15 stop working when they reach 32,768 power-on hours. Between January 12 and March 6, 2026, 36 units in two Delivery Lots failed this way. This letter is our notice under Section 9 for both lots. Another 54 installed drives will reach 32,768 hours by March 31, the first of them today, so **we need the CE18 firmware by Friday, March 13**.

##### The two Delivery Lots

| **FRU Part Number** | **Delivery Lot** | **First Delivery** | **Purchase order lines**                       | **Units delivered** | **Units failed** | **Section 9.2 threshold** |
|---------------------|------------------|--------------------|------------------------------------------------|---------------------|------------------|---------------------------|
| 7F-2240-A (240 GB)  | Q1 2022          | March 14, 2022     | 4500118206 lines 10 and 30; 4500118391 line 10 | 400                 | **26** (6.5%)    | 16 (4%)                   |
| 7F-2480-A (480 GB)  | Q1 2022          | March 21, 2022     | 4500118415 lines 10 and 20                     | 128                 | **10** (7.8%)    | 10                        |

The enclosed form SRF-11 lists every failed unit by serial number (Part A) and every unit that still runs CE15 (Part B). Three goodwill drives from your shipment TS-88213 also failed at our Orting store. We count each with the unit it replaced, not as an extra failure.

##### Why these failures share one root cause

- **Same symptom.** The drive vanishes from the BIOS and from a bench dock. There is no identity string and no size. None of them had logged a media error.

- **Same hour.** We have 43 such failures: the 36 units above, the three goodwill drives and four from a later lot. We projected each drive forward from its last weekly reading. Forty were reported within 80 minutes of the projected 32,768-hour mark. The other three passed it between 2 and 4 a.m. on February 6 and were reported at 5:35 a.m. In ten weekly reports no CE15 drive has shown more than 32,758 hours.

- **Not wear.** Percentage Used on the failed drives was 5 to 17. Our 144 Halden drives in the same duty have all passed 32,768 hours, some beyond 52,000, with no failure of this kind.

- **CE18 drives pass the mark.** In September 2024 Tessaly had us load CE18 on all eight lanes at our Mercer Island store. Those eight 2022 drives now read 33,720 to 33,869 hours and all still run.

32,768 is 2 to the 15th power, which points to a counter in the CE15 firmware. Your release note says CE18 improves “general counter handling.” We ask you to confirm the cause.

##### What we require

| **Action**                                                                                                                                                                                                                                                                | **Section**   | **By**                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|--------------------------------------------------|
| Send CE18 with installation instructions for every Part B line, and tell us in writing what defect it corrects.                                                                                                                                                           | 8.7, 9.4(b)   | Friday, March 13                                 |
| Attend with drives at the four Premier stores whose servers are down: 036 Bonney Lake, 058 Haller Lake, 083 West Seattle Junction and 110 Fairwood. The 60-month warranty runs to March 21, 2027.                                                                         | 8.2, 8.3      | Next Business Day                                |
| Ship nine 240 GB drives under warranty: five for pharmacy workstations at 027 Ferndale and 045 Greenwood (48 months, to March 28, 2026), three for failed TS-88213 parts, and one for a separate read-error fault at 107 Magnolia Village (36 months, to April 17, 2026). | 8.2, 8.3, 8.6 | Two Business Days                                |
| Give us a written root cause finding and corrective action plan.                                                                                                                                                                                                          | 9.4(a)        | Ten Business Days after this notice is effective |
| Supply a permanent correction, or a replacement without the defect, for every unit in both lots, failed or not. Start with the 15 failed lane drives at 014 Orting, 052 Stanwood and 071 Everett Broadway that still need a part.                                         | 9.4(b)        | In the order of the SRF-11 “Needed by” dates     |
| Reimburse field labor at \$65.00 for each unit corrected or replaced. We will invoice as work is done.                                                                                                                                                                    | 9.4(c)        | On invoice                                       |

Every replacement must carry CE18 or later. The goodwill drives arrived on CE15 with 30,900 to 32,400 hours already on them. Three of the six we fitted failed within six weeks.

##### Parts at your Reno depot

You declined RMA-26-20417 through 20425 on March 2, so Section 10.5 would let the depot recycle those nine drives from April 1. **Do not recycle, erase or resell any of them.** Please confirm in writing.

- **Hold seven for failure analysis** (RMA-26-20417 through 20423, Stanwood lanes). They are encrypted and meet the five-unit requirement in Section 9.5.

- **Return two to us now, at our cost** (RMA-26-20424 and 20425, assets HM-136310 and HM-131370). They come from pharmacy workstations, are not encrypted and may hold patient information. Do not read, test or copy them. Tell us who has handled them. We will keep all five failed pharmacy drives and pay the Retained Media Charge.

##### Your earlier answers

**The RMA declines.** “Out of warranty” is wrong for the pharmacy drives. “SSD wear” is wrong for the Haller Lake server (RMA-26-20431): a drive is a consumable only at Percentage Used 100 (8.5), and those read 10 and 11. Continuous duty is normal use (8.1). Section 9 applies whether or not a warranty has ended (9.1). Please reopen all ten.

**The March 6 offer.** Halvorsen does not accept Mr. Simpson’s offer of discounted refurbished drives in settlement of claims under the four purchase orders. Nothing said or sent to date settles or waives any claim.

**Drives outside this claim.** Four of the 312 C240E units delivered in Q2 2022 have failed the same way, all at 066 Bellingham Meridian. That is below the threshold of 13, so we make no Section 9 claim for that lot today and reserve the right to. The firmware request covers it, and we ask you to correct those units now as well. This letter is also notice under Section 8.3 of the CE15 defect in every TR-310 and TR-620 still in warranty.

Helen Scott (helen.scott@halvorsenmarkets.com) will coordinate parts, visits and access. Please send contract replies to me.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Beverly Vasquez, Contract Manager  
Strategic Sourcing, Halvorsen Markets, Inc.  
beverly.vasquez@halvorsenmarkets.com

Enclosure: Form SRF-11, Part A (45 lines) and Part B (846 lines), printed, with the Excel file attached to the email copy  
cc: Otis Simpson, Tessaly Retail Systems; Helen Scott

## 2\_Tessaly\_SRF-11\_completed.xlsx

[Open the file](output/2_Tessaly_SRF-11_completed.xlsx) · Excel workbook, 94 KB

**Sheet: Instructions**

- TESSALY RETAIL SYSTEMS  -  SERVICE REFERRAL FORM  (SRF-11, rev. 10/2025)
- Use this form to refer failed or defective parts to Tessaly Service. Incomplete forms are returned without action.
- 1.  Complete the Header tab.
- 2.  Part A: one line for each FAILED drive or part. A server with two failed drives takes two lines. Give the serial of the part that failed, not the part originally shipped.
- 3.  Part B: one line for each drive, installed or in stock, that has NOT failed and on which you are asking Tessaly to act. State the date you need the part or fix by.
- 4.  Use the code lists on the Codes tab. Enter a second basis only if you are claiming on more than one.
- 5.  Dates as YYYY-MM-DD. Power-on hours as whole numbers, with the date of the reading.
- 6.  Parts returned to Tessaly must have all data removed before shipment.
- 7.  The form accompanies a referral. It does not replace any notice your agreement requires.

**Sheet: Header**

| Customer | Halvorsen Markets, Inc. |
|---|---|
| Agreement number | TRS-MPA-2019-0463 |
| Submitted by | Helen Scott |
| Phone / email | helen.scott@halvorsenmarkets.com |
| Date submitted | 2026-03-10 |
| Your reference | Notice letter dated 2026-03-10 (Sections 8, 8.7, 9 and 10.5) |
| Related Tessaly references | RMA-26-20417 through RMA-26-20425; RMA-26-20431; TSR-26-00718; TS-88213 |
| Summary of fault (max 500 characters) | C240E/C480E drives on firmware CE15 stop being detected at 32,768 power-on hours. 43 failed this way Jan 12 to Mar 7, 2026: 26 of 400 and 10 of 128 units in the two Q1 2022 Delivery Lots (Section 9), 4 from Q2 2022 and 3 goodwill refurbs. Halden drives and CE18 drives run past 32,768 h. 54 more … |
| Total lines, Part A | 45 |
| Total lines, Part B | 846 |

**Sheet: Part A - Failed**

| Line | Your ticket | Store | Asset tag | Product model | Product serial | PO | Delivery date | Part FRU | Failed part serial | Firmware | Last power-on hours | Reading date | Failure date | Symptom code | Claim basis 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | INC0048224 | 14 | HM-111372 | TR-440 | T440-2231002 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2K8Z8DX9 | CE15 | 32735 | 2026-01-11 | 2026-01-12 | S03 | E |
| 2 | INC0048248 | 14 | HM-125291 | TR-440 | T440-2231004 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2UP6AR13 | CE15 | 32703 | 2026-01-11 | 2026-01-13 | S03 | E |
| 3 | INC0048302 | 14 | HM-112014 | TR-440 | T440-2231006 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2CF74HEM | CE15 | 32666 | 2026-01-11 | 2026-01-15 | S03 | E |
| 4 | INC0048360 | 14 | HM-131010 | TR-440 | T440-2231010 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2FMYHACT | CE15 | 32629 | 2026-01-11 | 2026-01-16 | S03 | E |
| 5 | INC0048405 | 14 | HM-126345 | TR-440 | T440-2231013 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2HZAR1GB | CE15 | 32758 | 2026-01-18 | 2026-01-18 | S03 | E |
| 6 | INC0048435 | 22 | HM-105833 | TR-620 | T620-2202103 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2D2WKCD8 | CE15 | 32729 | 2026-01-18 | 2026-01-19 | S03 | W |
| 7 | INC0048435 | 22 | HM-105833 | TR-620 | T620-2202103 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS281KABH2 | CE15 | 32728 | 2026-01-18 | 2026-01-19 | S03 | W |
| 8 | INC0048475 | 14 | HM-136623 | TR-440 | T440-2231014 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ20FLK7EA | CE15 | 32707 | 2026-01-18 | 2026-01-20 | S03 | E |
| 9 | INC0048496 | 14 | HM-120270 | TR-440 | T440-2231015 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2AY4XG3B | CE15 | 32664 | 2026-01-18 | 2026-01-22 | S03 | E |
| 10 | INC0048570 | 27 | HM-136310 | TR-310 | T310-2208204 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ20810J8T | CE15 | 32686 | 2026-01-25 | 2026-01-28 | S03 | W |
| 11 | INC0048640 | 27 | HM-131370 | TR-310 | T310-2208205 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ2A7RA44K | CE15 | 32728 | 2026-02-01 | 2026-02-02 | S03 | W |
| 12 | INC0048629 | 52 | HM-134977 | TR-440 | T440-2231022 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2698MATY | CE15 | 32734 | 2026-02-01 | 2026-02-02 | S03 | E |
| 13 | INC0048688 | 52 | HM-116951 | TR-440 | T440-2231028 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2FRR115L | CE15 | 32681 | 2026-02-01 | 2026-02-04 | S03 | E |
| 14 | INC0048717 | 58 | HM-120497 | TR-620 | T620-2202106 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2C4EZPRB | CE15 | 32663 | 2026-02-01 | 2026-02-05 | S03 | W |
| 15 | INC0048717 | 58 | HM-120497 | TR-620 | T620-2202106 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2HVEV5YV | CE15 | 32662 | 2026-02-01 | 2026-02-05 | S03 | W |
| 16 | INC0048738 | 52 | HM-107392 | TR-440 | T440-2231024 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2C5DHD3K | CE15 | 32647 | 2026-02-01 | 2026-02-06 | S03 | E |
| 17 | INC0048738 | 52 | HM-132547 | TR-440 | T440-2231026 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ23PTA5LW | CE15 | 32646 | 2026-02-01 | 2026-02-06 | S03 | E |
| 18 | INC0048738 | 52 | HM-111157 | TR-440 | T440-2231032 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2LKA4V7N | CE15 | 32645 | 2026-02-01 | 2026-02-06 | S03 | E |
| 19 | INC0048828 | 27 | HM-137977 | TR-310 | T310-2208209 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ26ADUG5D | CE15 | 32735 | 2026-02-08 | 2026-02-09 | S03 | W |
| 20 | INC0048801 | 52 | HM-112095 | TR-440 | T440-2231033 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ28Y0DNRV | CE15 | 32737 | 2026-02-08 | 2026-02-09 | S03 | E |
| 21 | INC0048925 | 52 | HM-108846 | TR-440 | T440-2231035 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ259TLADT | CE15 | 32680 | 2026-02-08 | 2026-02-11 | S03 | E |
| 22 | INC0049046 | 83 | HM-124580 | TR-620 | T620-2202107 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2GTEKY5D | CE15 | 32708 | 2026-02-15 | 2026-02-17 | S03 | W |
| 23 | INC0049046 | 83 | HM-124580 | TR-620 | T620-2202107 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2KEY7W49 | CE15 | 32708 | 2026-02-15 | 2026-02-17 | S03 | W |
| 24 | INC0049216 | 71 | HM-114735 | TR-440 | T440-2231039 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ292UGMEB | CE15 | 32756 | 2026-02-22 | 2026-02-22 | S03 | E |
| 25 | INC0049298 | 71 | HM-135381 | TR-440 | T440-2231041 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2YHD8040 | CE15 | 32702 | 2026-02-22 | 2026-02-24 | S03 | E |
| 26 | INC0049379 | 45 | HM-105790 | TR-310 | T310-2208211 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ2TPFZ8ZR | CE15 | 32683 | 2026-02-22 | 2026-02-25 | S03 | W |
| 27 | INC0049421 | 71 | HM-108199 | TR-440 | T440-2231043 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2B9DE7GN | CE15 | 32664 | 2026-02-22 | 2026-02-26 | S03 | E |
| 28 | INC0049504 | 110 | HM-136436 | TR-620 | T620-2202110 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2EDKAJ4G | CE15 | 32644 | 2026-02-22 | 2026-02-27 | S03 | W |
| 29 | INC0049504 | 110 | HM-136436 | TR-620 | T620-2202110 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2BFWLLW4 | CE15 | 32644 | 2026-02-22 | 2026-02-27 | S03 | W |
| 30 | INC0049516 | 71 | HM-128151 | TR-440 | T440-2231046 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2VHY58EU | CE15 | 32610 | 2026-02-22 | 2026-02-28 | S03 | E |
| 31 | INC0049580 | 71 | HM-132522 | TR-440 | T440-2231050 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2PZ3N0KA | CE15 | 32735 | 2026-03-01 | 2026-03-02 | S03 | E |
| 32 | INC0049659 | 45 | HM-130236 | TR-310 | T310-2208214 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ270L8E8D | CE15 | 32710 | 2026-03-01 | 2026-03-03 | S03 | W |
| 33 | INC0049762 | 71 | HM-108981 | TR-440 | T440-2231052 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2RXUVGZT | CE15 | 32676 | 2026-03-01 | 2026-03-04 | S03 | E |
| 34 | INC0049938 | 36 | HM-138869 | TR-620 | T620-2202114 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS26A5DD2V | CE15 | 32638 | 2026-03-01 | 2026-03-06 | S03 | W |
| 35 | INC0049938 | 36 | HM-138869 | TR-620 | T620-2202114 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS23CY1FU7 | CE15 | 32638 | 2026-03-01 | 2026-03-06 | S03 | W |
| 36 | INC0049880 | 71 | HM-124202 | TR-440 | T440-2231054 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ22TCM04X | CE15 | 32641 | 2026-03-01 | 2026-03-06 | S03 | E |
| 37 | INC0048959 | 14 | HM-111372 | TR-440 | T440-2231002 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2WUL7H8V | CE15 | 32614 | 2026-02-08 | 2026-02-14 | S03 | P |
| 38 | INC0049467 | 14 | HM-112014 | TR-440 | T440-2231006 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ24JDX9AZ | CE15 | 32657 | 2026-02-22 | 2026-02-26 | S03 | P |
| 39 | INC0049702 | 14 | HM-126345 | TR-440 | T440-2231013 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ24MBMC6D | CE15 | 32684 | 2026-03-01 | 2026-03-04 | S03 | P |
| 40 | INC0049598 | 66 | HM-135965 | TR-440 | T440-2231742 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2G2CLTVB | CE15 | 32730 | 2026-03-01 | 2026-03-02 | S03 | F |
| 41 | INC0049692 | 66 | HM-136389 | TR-440 | T440-2231744 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2M019NHW | CE15 | 32689 | 2026-03-01 | 2026-03-04 | S03 | F |
| 42 | INC0049819 | 66 | HM-123228 | TR-440 | T440-2231748 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ21T64N4W | CE15 | 32655 | 2026-03-01 | 2026-03-05 | S03 | F |
| 43 | INC0049961 | 66 | HM-124481 | TR-440 | T440-2231752 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ222X0A2R | CE15 | 32614 | 2026-03-01 | 2026-03-07 | S03 | F |
| 44 | INC0048874 | 5 | HM-118996 | TR-440 | T440-2231460 | 4500118206 | 2022-03-17 | 7F-2240-A | CLQ299MT7BR | CE15 | 19412 | 2026-02-12 | 2026-02-11 | S04 | E |
| 45 | INC0049094 | 107 | HM-115162 | TR-440 | T440-2332969 | 4500126640 | 2023-04-17 | 7F-2240-A | CLQ29VW1CDR | CE18 | 22119 | 2026-02-15 | 2026-02-19 | S04 | W |

… (more columns in the original file)

**Sheet: Part B - Not failed**

| Line | Store | Asset tag | Product model | Product serial | PO | Delivery date | Part FRU | Part serial | Slot | Firmware | Last power-on hours | Reading date | Claim basis | Action requested | Needed by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 66 | HM-118063 | TR-440 | T440-2231754 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2T4N1L38 | 0 | CE15 | 32712 | 2026-03-08 | F | FW | 2026-03-10 |
| 2 | 71 | HM-132428 | TR-440 | T440-2231058 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ22K573LB | 0 | CE15 | 32706 | 2026-03-08 | E | FW | 2026-03-10 |
| 3 | 14 | HM-125291 | TR-440 | T440-2231004 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ24VJJUMH | 0 | CE15 | 32688 | 2026-03-08 | P | REPL | 2026-03-10 |
| 4 | 88 | HM-127702 | TR-440 | T440-2231060 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2BACGD64 | 0 | CE15 | 32687 | 2026-03-08 | E | FW | 2026-03-10 |
| 5 | 41 | HM-129842 | TR-620 | T620-2202118 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2CZ9PR7J | 0 | CE15 | 32683 | 2026-03-08 | E | FW | 2026-03-10 |
| 6 | 41 | HM-129842 | TR-620 | T620-2202118 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2FWBKUFC | 1 | CE15 | 32682 | 2026-03-08 | E | FW | 2026-03-10 |
| 7 | 66 | HM-112215 | TR-440 | T440-2231755 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2ZX281NJ | 0 | CE15 | 32679 | 2026-03-08 | F | FW | 2026-03-10 |
| 8 | 88 | HM-109701 | TR-440 | T440-2231064 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2FZUX5RJ | 0 | CE15 | 32665 | 2026-03-08 | E | FW | 2026-03-11 |
| 9 | 66 | HM-135365 | TR-440 | T440-2231759 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ28CEP9G2 | 0 | CE15 | 32661 | 2026-03-08 | F | FW | 2026-03-11 |
| 10 | 45 | HM-105446 | TR-310 | T310-2208217 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ2B8DWKAM | 0 | CE15 | 32659 | 2026-03-08 | E | FW | 2026-03-11 |
| 11 | 88 | HM-115919 | TR-440 | T440-2231068 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2NXHY9W6 | 0 | CE15 | 32575 | 2026-03-05 | E | FW | 2026-03-16 |
| 12 | 88 | HM-135109 | TR-440 | T440-2231065 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2HB0FCRB | 0 | CE15 | 32636 | 2026-03-08 | E | FW | 2026-03-11 |
| 13 | 66 | HM-138906 | TR-440 | T440-2231760 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2HAHEG3T | 0 | CE15 | 32633 | 2026-03-08 | F | FW | 2026-03-11 |
| 14 | 127 | HM-116573 | TR-620 | T620-2202119 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2Z7PZK1B | 0 | CE15 | 31960 | 2026-02-08 | E | FW | 2026-03-11 |
| 15 | 127 | HM-116573 | TR-620 | T620-2202119 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2NTCJ8DW | 1 | CE15 | 31959 | 2026-02-08 | E | FW | 2026-03-11 |
| 16 | 88 | HM-116931 | TR-440 | T440-2231069 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2KWRC4NF | 0 | CE15 | 32615 | 2026-03-08 | E | FW | 2026-03-11 |
| 17 | 103 | HM-110644 | TR-440 | T440-2231081 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2A7CZZBM | 0 | CE15 | 32593 | 2026-03-08 | E | FW | 2026-03-11 |
| 18 | 88 | HM-114837 | TR-440 | T440-2231073 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2YCWBUBH | 0 | CE15 | 32582 | 2026-03-08 | E | FW | 2026-03-11 |
| 19 | 9 | HM-108836 | TR-620 | T620-2202121 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2B7R1X3M | 0 | CE15 | 32565 | 2026-03-08 | E | FW | 2026-03-11 |
| 20 | 9 | HM-108836 | TR-620 | T620-2202121 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2077HFR3 | 1 | CE15 | 32564 | 2026-03-08 | E | FW | 2026-03-11 |
| 21 | 88 | HM-135796 | TR-440 | T440-2231075 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2C64153E | 0 | CE15 | 32564 | 2026-03-08 | E | FW | 2026-03-11 |
| 22 | 103 | HM-109219 | TR-440 | T440-2231082 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ28FV72D5 | 0 | CE15 | 32560 | 2026-03-08 | E | FW | 2026-03-11 |
| 23 | 88 | HM-114821 | TR-440 | T440-2231078 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2411RUTU | 0 | CE15 | 32542 | 2026-03-08 | E | FW | 2026-03-11 |
| 24 | 112 | HM-113395 | TR-310 | T310-2208219 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ2DBK5JTZ | 0 | CE15 | 32541 | 2026-03-08 | E | FW | 2026-03-11 |
| 25 | 103 | HM-132922 | TR-440 | T440-2231086 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ29F9MKNV | 0 | CE15 | 32533 | 2026-03-08 | E | FW | 2026-03-11 |
| 26 | 103 | HM-135850 | TR-440 | T440-2231088 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ261HHG35 | 0 | CE15 | 32521 | 2026-03-08 | E | FW | 2026-03-11 |
| 27 | 95 | HM-110213 | TR-440 | T440-2231762 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2B4KKXUB | 0 | CE15 | 32520 | 2026-03-08 | F | FW | 2026-03-11 |
| 28 | 76 | HM-128973 | TR-620 | T620-2202123 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2U439242 | 0 | CE15 | 32496 | 2026-03-08 | E | FW | 2026-03-12 |
| 29 | 76 | HM-128973 | TR-620 | T620-2202123 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS26BG0N9W | 1 | CE15 | 32496 | 2026-03-08 | E | FW | 2026-03-12 |
| 30 | 95 | HM-122008 | TR-440 | T440-2231766 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2PML1D49 | 0 | CE15 | 32492 | 2026-03-08 | F | FW | 2026-03-12 |
| 31 | 103 | HM-125077 | TR-440 | T440-2231092 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2DNYL0MJ | 0 | CE15 | 32491 | 2026-03-08 | E | FW | 2026-03-12 |
| 32 | 14 | HM-131010 | TR-440 | T440-2231010 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ21ZE0Y93 | 0 | CE15 | 32485 | 2026-03-08 | P | REPL | 2026-03-12 |
| 33 | 119 | HM-123426 | TR-440 | T440-2231098 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2YW98A08 | 0 | CE15 | 32472 | 2026-03-08 | E | FW | 2026-03-13 |
| 34 | 103 | HM-114626 | TR-440 | T440-2231095 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2P2KPHME | 0 | CE15 | 32469 | 2026-03-08 | E | FW | 2026-03-13 |
| 35 | 95 | HM-126611 | TR-440 | T440-2231770 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2FRLF41P | 0 | CE15 | 32463 | 2026-03-08 | F | FW | 2026-03-13 |
| 36 | 112 | HM-131369 | TR-310 | T310-2208222 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ2V8141YK | 0 | CE15 | 32447 | 2026-03-08 | E | FW | 2026-03-14 |
| 37 | 119 | HM-115617 | TR-440 | T440-2231099 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2C74WTRZ | 0 | CE15 | 32445 | 2026-03-08 | E | FW | 2026-03-14 |
| 38 | 103 | HM-122964 | TR-440 | T440-2231096 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ25AXEZX4 | 0 | CE15 | 32440 | 2026-03-08 | E | FW | 2026-03-14 |
| 39 | 95 | HM-114152 | TR-440 | T440-2231772 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2GL3TCY4 | 0 | CE15 | 32425 | 2026-03-08 | F | FW | 2026-03-15 |
| 40 | 103 | HM-113341 | TR-440 | T440-2231097 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2DWP9WCW | 0 | CE15 | 32423 | 2026-03-08 | E | FW | 2026-03-15 |
| 41 | 119 | HM-120848 | TR-440 | T440-2231100 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2J1KLHAW | 0 | CE15 | 32414 | 2026-03-08 | E | FW | 2026-03-15 |
| 42 | 95 | HM-121136 | TR-440 | T440-2231773 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2RLAY3TC | 0 | CE15 | 32393 | 2026-03-08 | F | FW | 2026-03-16 |
| 43 | 119 | HM-124222 | TR-440 | T440-2231103 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2NV7VBLV | 0 | CE15 | 32389 | 2026-03-08 | E | FW | 2026-03-16 |
| 44 | 64 | HM-127748 | TR-620 | T620-2202125 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2RNTX29F | 0 | CE15 | 32370 | 2026-03-08 | E | FW | 2026-03-17 |
| 45 | 64 | HM-127748 | TR-620 | T620-2202125 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2FP7W7RX | 1 | CE15 | 32370 | 2026-03-08 | E | FW | 2026-03-17 |
| 46 | 95 | HM-127128 | TR-440 | T440-2231776 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2NYZ2RED | 0 | CE15 | 32366 | 2026-03-08 | F | FW | 2026-03-17 |
| 47 | 119 | HM-116963 | TR-440 | T440-2231104 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2WYRG0KT | 0 | CE15 | 32353 | 2026-03-08 | E | FW | 2026-03-18 |
| 48 | 95 | HM-125100 | TR-440 | T440-2231777 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2LZP8W35 | 0 | CE15 | 32327 | 2026-03-08 | F | FW | 2026-03-19 |
| 49 | 119 | HM-108338 | TR-440 | T440-2231107 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2W1W5RNZ | 0 | CE15 | 32326 | 2026-03-08 | E | FW | 2026-03-19 |
| 50 | 112 | HM-105345 | TR-310 | T310-2208226 | 4500118391 | 2022-03-28 | 7F-2240-A | CLQ2CN3CBGW | 0 | CE15 | 32321 | 2026-03-08 | E | FW | 2026-03-19 |
| 51 | 95 | HM-130056 | TR-440 | T440-2231779 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2CW4H3JF | 0 | CE15 | 32300 | 2026-03-08 | F | FW | 2026-03-20 |
| 52 | 119 | HM-138158 | TR-440 | T440-2231108 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2KKKGANN | 0 | CE15 | 32298 | 2026-03-08 | E | FW | 2026-03-20 |
| 53 | 119 | HM-111993 | TR-440 | T440-2231109 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2PWWR45N | 0 | CE15 | 32280 | 2026-03-08 | E | FW | 2026-03-21 |
| 54 | 98 | HM-129471 | TR-620 | T620-2202126 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2UECHMD5 | 0 | CE15 | 32278 | 2026-03-08 | E | FW | 2026-03-21 |
| 55 | 98 | HM-129471 | TR-620 | T620-2202126 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2DXLYWWX | 1 | CE15 | 32278 | 2026-03-08 | E | FW | 2026-03-21 |
| 56 | 21 | HM-124756 | TR-440 | T440-2231785 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2EP7A3RM | 0 | CE15 | 32186 | 2026-03-08 | F | FW | 2026-03-25 |
| 57 | 9 | HM-110473 | TR-440 | T440-2231132 | 4500118206 | 2022-03-14 | 7F-2240-A | CLQ2A2AFPFJ | 0 | CE15 | 32163 | 2026-03-08 | E | FW | 2026-03-26 |
| 58 | 21 | HM-121425 | TR-440 | T440-2231792 | 4500118206 | 2022-04-11 | 7F-2240-A | CLQ2E64WA72 | 0 | CE15 | 32163 | 2026-03-08 | F | FW | 2026-03-26 |
| 59 | 73 | HM-127773 | TR-620 | T620-2202130 | 4500118415 | 2022-03-21 | 7F-2480-A | CLS2PY4XRN9 | 0 | CE15 | 32130 | 2026-03-08 | E | FW | 2026-03-27 |

… (787 more rows and more columns in the original file)

**Sheet: Codes**

| List | Code | Meaning |
|---|---|---|
| Symptom code | S01 | No power |
| Symptom code | S02 | Powers on, no display |
| Symptom code | S03 | Drive not detected |
| Symptom code | S04 | Drive detected, will not boot or read errors |
| Symptom code | S05 | Other, describe |
| Claim basis | W | Product warranty (Section 8) |
| Claim basis | P | Replacement part warranty (Section 8.6) |
| Claim basis | E | Epidemic failure (Section 9) |
| Claim basis | F | Firmware support (Section 8.7) |
| Claim basis | C | Chargeable |
| Action requested | REPL | Replacement part |
| Action requested | FW | Firmware |
| Action requested | REPL+FW | Both |
| Action requested | FA | Failure analysis only |
| Action requested | HOLD | Hold part, do not dispose |
| Media code | R | Returned, data removed or unreadable without key |
| Media code | K-MR | Kept by customer, media option on PO |
| Media code | K-CH | Kept by customer, retained media charge applies |
| Media code | N | Not a storage part |

## 3\_Referrals\_all\_other\_teams.docx

[Open the file](output/3_Referrals_all_other_teams.docx) · Word document, 44 KB

#### Referrals ready to send

One email per page. Paste from “Subject” down. The first four cannot wait for the rest.

| **Page** | **To**                              | **About**                                        | **Send**                                                   |
|----------|-------------------------------------|--------------------------------------------------|------------------------------------------------------------|
| 2        | Beverly Vasquez, Strategic Sourcing | Sign and courier the Tessaly notice              | First. Courier pickup Tue Mar 10, no later than Thu Mar 12 |
| 3        | Gregory Contreras, Privacy Office   | Unencrypted pharmacy drives at Tessaly           | Today                                                      |
| 4        | Loss Prevention duty desk           | PIN pad tamper message, store 083                | Today. Call ext. 4410, then email                          |
| 5        | Cordwell Payment Services           | PIN pad tamper message, store 083                | Today. Call, then email                                    |
| 6        | Cordwell Payment Services           | Chip reader, store 059                           | Tue Mar 10                                                 |
| 7        | Brightlane Software                 | LaneWorks freeze, six tickets, one case          | Tue Mar 10                                                 |
| 8        | Duwamish Technical Services         | Six units to repair                              | Tue Mar 10, once you approve the \$2,400 limit             |
| 9        | Tidewater Print Service             | Two receipt printers                             | Tue Mar 10                                                 |
| 10       | Otis Simpson, Tessaly               | Cover email for form SRF-11, and no to his offer | Tue Mar 10, after Beverly agrees to the notice             |

#### Strategic Sourcing

**To:** beverly.vasquez@halvorsenmarkets.com  
**Subject:** Please sign and courier by Thursday, March 12: Tessaly epidemic failure notice (TRS-MPA-2019-0463)

Beverly,

I need your signature on the attached notice to Tessaly. **It must be with an overnight courier by Thursday, March 12. Tuesday or Wednesday is safer.** If it goes on Friday it takes effect on Monday, March 16, and we lose the larger claim.

**Why you.** Section 17.2 says a notice under Sections 8.7, 9 or 10.5 counts only if the Contract Manager signs it and it goes by overnight courier. Email alone is not notice.

**Why Thursday.** Section 9.3 gives us 48 months from the first delivery in each lot. For the 240 GB drives that ends Saturday, March 14. For the 480 GB drives it ends March 21.

**What it claims.** Tessaly’s C240E and C480E drives on firmware CE15 stop at 32,768 power-on hours. In the Q1 2022 lots, 26 of 400 (threshold 16) and 10 of 128 (threshold 10) have failed. The notice asks for firmware, replacements, a root cause report and \$65 labor per unit. If our crew does all the work, labor alone is worth about \$33,000.

What I need you to do:

- Sign the letter. Courier it with a printed SRF-11 to 4100 SW Millrace Court, Suite 300, Beaverton, OR 97005. Keep the pickup receipt.

- The same day, email the signed letter and the Excel form to contractclaims@tessalyretail.com. Copy Otis Simpson and me.

- Do not let anyone reply “accepted” to Otis Simpson’s March 6 offer. It trades all claims on four purchase orders for up to 60 half-price refurbished drives. The letter turns it down. If you would rather handle that separately, take out that paragraph.

- Put Thursday, April 9 in your calendar. A second 240 GB lot (Q2 2022, 312 units) has 4 failures and needs 13. If it gets there, that notice must be with the courier by April 9. I will send you the count on March 23 and April 6.

The 480 GB lot sits exactly on its threshold, so we are keeping all ten failed drives as evidence.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Privacy Office

**To:** gregory.contreras@halvorsenmarkets.com  
**Subject:** Same day: two unencrypted pharmacy drives are at a vendor, and others need custody

Gregory,

Two failed drives from pharmacy workstations at store 027 Ferndale were shipped to our hardware vendor, Tessaly, without being erased. Our inventory shows them as not encrypted. They may hold patient information. I do not know what the pharmacy system stores on the workstation, so please treat that as open.

| **Workstation** | **Asset tag** | **Drive serial** | **Tessaly reference** |
|-----------------|---------------|------------------|-----------------------|
| 027 RX01        | HM-136310     | CLQ20810J8T      | RMA-26-20424          |
| 027 RX02        | HM-131370     | CLQ2A7RA44K      | RMA-26-20425          |

**When.** Shipped February 20, received February 24. Tessaly declined the claims on March 2.

**Where now.** Tessaly’s depot in Reno, Nevada. Under the agreement they can be recycled from April 1 unless we ask in writing for them back.

**Condition.** A computer cannot detect the drives, so we could not erase them. The fault looks like firmware, so the data is probably still on them and might be recoverable.

**Contract position.** Section 10.2 makes us responsible for removing data before a return. In Section 10.4 Tessaly says it has not agreed to act as our business associate.

**What I have started.** A signed notice goes to Tessaly this week. It tells them not to read, copy, erase or recycle the two drives, to return them, and to say who has handled them.

**Also in our hands, all unencrypted:**

- Three more failed pharmacy drives: one from 027 and one from 045 Greenwood in a bench drawer at Kent, and one still inside the PC at 045.

- Ten failed back-office server drives: eight on a shelf at Kent and two in the server at 110 Fairwood.

**What I need from you:**

- Today: is “return to us, unread” the right instruction, or do you want something different in the notice?

- Who should receive the two drives, and how should we store and later destroy all fifteen?

- Do you need anything else from us to assess whether this is reportable?

Until you answer, the drives at Kent go into a locked cabinet and no pharmacy or server drive leaves the company.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Loss Prevention

**To:** lpduty@halvorsenmarkets.com (call ext. 4410 first)  
**Subject:** Same day: PIN pad tamper message, store 083 West Seattle Junction, lane 3

| **Item**        | **Detail**                                                              |
|-----------------|-------------------------------------------------------------------------|
| Store and lane  | 083 West Seattle Junction, Seattle. Checkout lane 3                     |
| Reported        | Friday, March 6, 2:10 PM (INC0049951)                                   |
| Message         | “TAMPER DETECTED - DO NOT USE”                                          |
| Device          | PIN pad, serial CP7-4410922                                             |
| Where it is now | In the store cash office. The assistant manager moved it there          |
| What was done   | Our desk asked the store to unplug it and try again. The message stayed |
| Lane status     | Cash only                                                               |

This may be a fault, but we cannot rule out skimming. Please:

- Take charge of the device. Record who has handled it since Friday.

- Save the lane 3 video from before the report. We do not know when the message first appeared.

- Find out from the store who was near the device and whether anyone claimed to be a technician.

- Tell us when Cordwell may collect it. We have told them not to take it without your agreement.

We are asking the store not to plug it in or open it, and to look over every other PIN pad today. We do not know whether any cards were exposed, so please tell us if Payments or Privacy should be brought in.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Cordwell, tamper case

**To:** devicedesk@cordwellpay.com (call first; tamper messages are same day)  
**Subject:** SAME DAY: tamper message on PIN pad CP7-4410922, Halvorsen store 083

Device desk,

A PIN pad at one of our stores shows a tamper message. This email follows our call.

| **Item**        | **Detail**                                                                    |
|-----------------|-------------------------------------------------------------------------------|
| Device serial   | CP7-4410922                                                                   |
| Location        | Halvorsen store 083 West Seattle Junction, Seattle. Lane 3                    |
| Message shown   | “TAMPER DETECTED - DO NOT USE”                                                |
| First reported  | Friday, March 6, 2:10 PM                                                      |
| Who has had it  | The assistant manager, who took it off the lane. Anyone else is not yet known |
| Where it is now | Store cash office, unplugged                                                  |
| Tried so far    | Unplugged and reconnected once. No change. It has not been opened             |
| Our ticket      | INC0049951                                                                    |

Please:

- Tell us today how to secure the device, and whether you can see when the tamper state was set.

- Block the serial so it cannot be used.

- Send a sealed replacement for lane 3.

- Do not collect the old device until our Loss Prevention team releases it.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Cordwell, chip reader

**To:** devicedesk@cordwellpay.com  
**Subject:** PIN pad swap, CP7-4398107, Halvorsen store 059 lane 6

Device desk,

Please swap this PIN pad within your two business days.

| **Item**        | **Detail**                                                |
|-----------------|-----------------------------------------------------------|
| Device serial   | CP7-4398107                                               |
| Location        | Halvorsen store 059 Bremerton. Lane 6                     |
| Fault           | Chip cards do not read. Tap works. Cleaning did not help  |
| Message shown   | None. No tamper message                                   |
| Since           | Reported February 26                                      |
| Where it is now | On lane 6. Our ticket shows no one removing or opening it |
| Our ticket      | INC0049446                                                |

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Brightlane

**To:** support@brightlanesoftware.com  
**Subject:** Severity 2, contract BL-20871: LaneWorks 8.4.2 freezes on gift card split tender (LW-TND-0417)

Support team,

Please open one case for this fault. Six lanes at four stores have frozen at payment since we moved to 8.4.2. The register stops, the store has to cut power, and at least one sale was lost.

| **Item**            | **Detail**                                                                                                                                                                           |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Version             | LaneWorks 8.4.2. On store 110 since February 17, 2026                                                                                                                                |
| Error code          | LW-TND-0417 in the LaneWorks log, and on screen at store 110                                                                                                                         |
| First report        | February 18, 2026                                                                                                                                                                    |
| To reproduce        | 1\. Ring up a sale. 2. Pay part of it with a gift card. 3. Pay the rest with debit or EBT. The lane freezes at tender. Store 049 also reports a hang after a gift card balance check |
| Recovery            | Restart or power cycle. It comes back, then happens again                                                                                                                            |
| Affected            | TR-430 lane controllers only                                                                                                                                                         |
| Not affected so far | TR-440 lane controllers. We have found no case                                                                                                                                       |
| Ruled out           | PIN pad swapped at store 100. No change. The controllers start normally                                                                                                              |

| **Store**         | **Lane** | **Asset tag** | **Reported** | **Our ticket** |
|-------------------|----------|---------------|--------------|----------------|
| 110 Fairwood      | 4        | HM-104321     | Feb 18       | INC0049073     |
| 100 Black Diamond | 5        | HM-138622     | Feb 19       | INC0049149     |
| 110 Fairwood      | 7        | HM-114051     | Feb 21       | INC0049197     |
| 049 Columbia City | 6        | HM-123048     | Feb 24       | INC0049280     |
| 100 Black Diamond | 3        | HM-125339     | Feb 25       | INC0049351     |
| 054 Crown Hill    | 6        | HM-126124     | Mar 5        | INC0049862     |

We have 144 TR-430 lanes in 18 stores, plus 14 TR-430 loaners in use at four more. We have not confirmed which run 8.4.2. Please tell us:

- whether this is a known fault on TR-430 hardware, and when a fix will be out

- whether we can safely go back to the previous version

- what cashiers should do until then

- whether to hold 8.4.2 from the remaining TR-430 lanes

Jean Perkins holds the tickets and can send logs.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Duwamish

**To:** dispatch@duwamishtech.com  
**Subject:** Six units for repair at our Kent depot, authorized to \$2,400 in total

Dispatch,

Please repair these six Tessaly lane controllers. All are at our depot in Kent with Chidi Wong. None is covered by the manufacturer for this fault.

| **Ticket** | **Asset tag** | **Model** | **From** | **Fault found**                           | **Work wanted**                            | **Limit** |
|------------|---------------|-----------|----------|-------------------------------------------|--------------------------------------------|-----------|
| INC0049733 | HM-115919     | TR-440    | 088 LN04 | Power supply dead. Runs on a bench supply | Fit power supply. **First, by Fri Mar 13** | \$300     |
| INC0048273 | HM-104478     | TR-440    | 075 LN08 | Power supply dead. Runs on a bench supply | Fit power supply                           | \$300     |
| INC0049181 | HM-127415     | TR-440    | 092 LN03 | Power supply dead, same failure           | Fit power supply                           | \$300     |
| INC0048619 | HM-127547     | TR-430    | 054 LN05 | Drive failing, read errors. Unit is fine  | Fit 240 GB drive, 7F-1240-C                | \$300     |
| INC0048750 | HM-115726     | TR-440    | 024 LN06 | Soda. Board corroded at the SATA header   | Replace board                              | \$600     |
| INC0049557 | HM-134748     | TR-440    | 065 LN03 | Iced coffee. Supply and board shorted     | Replace board and power supply             | \$600     |

- **Authorization.** The limits include labor at \$118 per hour and parts. Call before you go over any of them. If a board costs more than its limit, quote first.

- **Drives.** We will take the good drives out of the five TR-440 units before you collect them. Please test from your own media. Return the failed TR-430 drive to us.

- **Parts.** The TR-440 power supply is Tessaly part 7F-9011-P, list \$94.

- **Store 083.** If anyone asked you to quote a RAID controller board for the server there (HM-124580), please cancel it. The controller is good.

Please confirm a collection time with Chidi and the return date for HM-115919.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Tidewater

**To:** service@tidewaterprint.com  
**Subject:** Two receipt printers, \$95 flat each

Service desk,

Please repair these two receipt printers at your flat rate of \$95 each, \$190 in total.

| **Printer serial** | **Location**                 | **Symptom**                   | **Tried so far**                        | **Our ticket** |
|--------------------|------------------------------|-------------------------------|-----------------------------------------|----------------|
| TWR-60218          | 036 Bonney Lake, lane 4      | Prints light on the left side | New roll. Head cleaned twice. No change | INC0048950     |
| TWR-58840          | 115 Kirkland Juanita, lane 2 | Cutter jams half way          | Cleared per the guide. Jams again       | INC0049645     |

Please confirm both visit dates within your five business days.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

#### Tessaly account manager

**To:** otis.simpson@tessalyretail.com  
**Cc:** contractclaims@tessalyretail.com; beverly.vasquez@halvorsenmarkets.com  
**Subject:** Service referral SRF-11: 45 failed drives, 846 more still on CE15

Otis,

Thank you for the March 6 offer. We are not accepting it. A formal notice from Beverly Vasquez, our Contract Manager, goes to your Contract Manager by courier. Please send any questions on the agreement to her.

The service referral is attached on form SRF-11. Please start these now:

- **CE18 firmware by Friday, March 13**, with instructions, for every Part B line. Our drives stop at 32,768 power-on hours on CE15. The first is due Tuesday, March 10.

- **Next-Business-Day visits with drives** for four Premier servers: 036 Bonney Lake first, then 110 Fairwood, 083 West Seattle Junction and 058 Haller Lake. Two 480 GB drives each. We keep the old drives.

- **Nine 240 GB warranty drives within two Business Days**, shipped to Kent: five for pharmacy workstations, three for failed TS-88213 parts and one for store 107. All must carry CE18.

- **Do not recycle, erase or read the nine drives in Reno.** Please send back the two on RMA-26-20424 and 20425 now. They are unencrypted pharmacy drives.

Please reply with the CE18 delivery date and the name of the technician for each visit.

Helen Scott  
Store Systems Support, Halvorsen Markets  
helen.scott@halvorsenmarkets.com

## 4\_Ticket\_routing\_list.xlsx

[Open the file](output/4_Ticket_routing_list.xlsx) · Excel workbook, 32 KB

**Sheet: Routing list**

| # | Ticket | Opened | Store | Store name | Unit | Asset tag | Model | Export priority | Our priority | What is wrong | Goes to | Also notify | What happens next | By when | Owner here |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | INC0048224 | 2026-01-12 09:34 | 14 | Orting | LN01 | HM-111372 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. The goodwill refurb fitted Jan 23 failed on Feb 14 (INC0048959). New drive goes in Thu Mar 12. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 2 | INC0048248 | 2026-01-13 18:00 | 14 | Orting | LN02 | HM-125291 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. The goodwill refurb now in lane 2 reaches 32,768 h Wed Mar 11, about 10 AM. Switch it off then and leave it off until Tessaly sends a part. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 3 | INC0048273 | 2026-01-14 07:20 | 75 | Woodinville | LN08 | HM-104478 | TR-440 | 3 - Moderate | 3 - Moderate | Power supply failed. Unit runs on the bench supply; the drive is good. | Duwamish |   | Fit a power supply at the Kent depot. 36-month warranty ended May 16, 2025. | Send Tue Mar 10 | Chidi |
| 4 | INC0048302 | 2026-01-15 06:33 | 14 | Orting | LN03 | HM-112014 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. The goodwill refurb failed on Feb 26 (INC0049467). New drive goes in Thu Mar 12. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 5 | INC0048360 | 2026-01-16 20:21 | 14 | Orting | LN04 | HM-131010 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. The goodwill refurb now in lane 4 reaches 32,768 h Thu Mar 19. Switch the lane off from Thu Mar 12 and hold it as a reserve. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 6 | INC0048405 | 2026-01-18 11:24 | 14 | Orting | LN05 | HM-126345 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. The goodwill refurb failed on Mar 4 (INC0049702). Lane stays closed until Tessaly sends a part. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 7 | INC0048435 | 2026-01-19 15:44 | 22 | Sequim | BO01 | HM-105833 | TR-620 | 1 - Critical | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Both mirrored drives went within an hour. | Tessaly |   | Server is fixed (Tessaly, Jan 21, TSR-26-00718). On SRF-11 for the Section 9 count and root cause finding. Keep both old drives locked up. | Send Tue Mar 10 | Helen |
| 8 | INC0048475 | 2026-01-20 14:02 | 14 | Orting | LN06 | HM-136623 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. The goodwill refurb now in lane 6 reaches 32,768 h Mon Apr 6. Swap before then. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 9 | INC0048496 | 2026-01-22 08:23 | 14 | Orting | LN07 | HM-120270 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Loaner stays in place until Tessaly sends a part. No goodwill drive was left for this lane. | Send Tue Mar 10 | Helen; Chidi for lane work |
| 10 | INC0048511 | 2026-01-27 08:40 | 63 | Tumwater | LN01 | HM-119367 | TR-440 | 3 - Moderate | 3 - Moderate | SATA cable was half out after the stand was moved. Billy reseated it; boots fine. | No one (close) |   | Call the store to confirm the lane is still good, then close. | Tue Mar 10 | Billy |
| 11 | INC0048570 | 2026-01-28 11:36 | 27 | Ferndale | RX01 | HM-136310 | TR-310 | 2 - High | 2 - High | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Pharmacy PC, drive not encrypted. Declined in error: 48-month warranty runs to Mar 28, 2026. | Tessaly | Privacy Office | On SRF-11 as a warranty claim. Letter orders the drive held and returned from Reno. Fit the replacement when it arrives (Ferndale trip, Thu Mar 19). | Send Tue Mar 10 | Helen; Billy to fit |
| 12 | INC0048619 | 2026-01-29 09:20 | 54 | Crown Hill | LN05 | HM-127547 | TR-430 | 3 - Moderate | 3 - Moderate | TR-430 Halden drive is failing (read errors, SMART failure). Unit is fine. Not the CE15 fault. | Duwamish |   | Fit a new 7F-1240-C drive at the Kent depot. Warranty ended Feb 2023. | Send Tue Mar 10 | Chidi |
| 13 | INC0048629 | 2026-02-02 11:00 | 52 | Stanwood | LN01 | HM-134977 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Letter tells Reno to hold the drive for failure analysis. Loaner stays in until the replacement arrives. | Send Tue Mar 10 | Helen |
| 14 | INC0048640 | 2026-02-02 16:50 | 27 | Ferndale | RX02 | HM-131370 | TR-310 | 2 - High | 2 - High | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Pharmacy PC, drive not encrypted. Declined in error: 48-month warranty runs to Mar 28, 2026. | Tessaly | Privacy Office | On SRF-11 as a warranty claim. Letter orders the drive held and returned from Reno. Fit the replacement when it arrives (Ferndale trip, Thu Mar 19). | Send Tue Mar 10 | Helen; Billy to fit |
| 15 | INC0048676 | 2026-02-03 10:00 | 46 | Anacortes |   |   |   | 4 - Low | 4 - Low | Password expired. Reset. | No one (close) |   | None. Already resolved. | Done |   |
| 16 | INC0048688 | 2026-02-04 16:38 | 52 | Stanwood | LN04 | HM-116951 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Letter tells Reno to hold the drive for failure analysis. Loaner stays in until the replacement arrives. | Send Tue Mar 10 | Helen |
| 17 | INC0048717 | 2026-02-05 10:10 | 58 | Haller Lake | BO01 | HM-120497 | TR-620 | 1 - Critical | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Both mirrored drives went together. Tessaly called it SSD wear, but the drives read 10 and 11 percent used. Premier warranty to Mar 21, 2027. | Tessaly |   | On SRF-11 as a warranty claim, two drives. Tessaly owes a next-Business-Day visit with drives. Then restore and return the temporary PC. Keep the old drives. | Send Tue Mar 10; visit due Wed Mar 11 | Helen; Chidi to meet them |
| 18 | INC0048738 | 2026-02-06 05:35 | 52 | Stanwood | LN02, LN03, LN05 | HM-107392, HM-132547, HM-111157 | TR-440 | 2 - High | 2 - High | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Three lanes, three drives, all past 32,768 h between 2 and 4 AM. Not a power cut. Assets HM-107392, HM-132547 and HM-111157. | Tessaly |   | On SRF-11 under Section 9, one line per drive. Letter tells Reno to hold all three. Loaners stay in. | Send Tue Mar 10 | Helen |
| 19 | INC0048750 | 2026-02-08 12:15 | 24 | Enumclaw | LN06 | HM-115726 | TR-440 | 3 - Moderate | 3 - Moderate | Soda in the vent. Board corroded around the SATA header. Drive is good. | Duwamish |   | Replace the board at the Kent depot. Spills are excluded from warranty, and it ended May 16, 2025. | Send Tue Mar 10 | Chidi |
| 20 | INC0048801 | 2026-02-09 07:44 | 52 | Stanwood | LN06 | HM-112095 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Ticket has no asset tag: it is HM-112095. | Tessaly |   | On SRF-11 under Section 9. Letter tells Reno to hold the drive for failure analysis. Loaner stays in until the replacement arrives. | Send Tue Mar 10 | Helen |
| 21 | INC0048828 | 2026-02-09 10:09 | 27 | Ferndale | RX03 | HM-137977 | TR-310 | 2 - High | 2 - High | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Pharmacy PC, drive not encrypted. 48-month warranty runs to Mar 28, 2026. | Tessaly | Privacy Office | On SRF-11 as a warranty claim. Drive is in the bench drawer: lock it up, do not ship it. Fit the replacement when it arrives. | Send Tue Mar 10 | Helen; Billy to fit |
| 22 | INC0048848 | 2026-02-10 09:50 | 127 | North Bend | BO01 | HM-116573 | TR-620 | 4 - Low | 1 - Critical | Not low priority. The server runs CE15 and was at 31,960 h on Feb 8. If it has run since, both drives stop about 6 PM Fri Mar 13. Last good backup is Feb 7. | Store Systems (us) | Tessaly (Part B) | Visit Thu Mar 12: restart the agent, take a full image to a portable drive, then swap one mirror drive for a new 480 GB. Also listed on SRF-11 Part B. | Thu Mar 12 | Chidi and Billy |
| 23 | INC0048874 | 2026-02-11 13:20 | 5 | Silver Lake | LN09 | HM-118996 | TR-440 | 3 - Moderate | 3 - Moderate | Drive is failing with read errors (over 2,000 media errors at 19,412 h). Not the CE15 hour fault and not in the count of 26. | Tessaly |   | On SRF-11 because Section 9.4(b) covers every unit in its Delivery Lot. If Tessaly refuses, a drive lists at \$148. Store has 8 of 9 lanes. | Send Tue Mar 10 | Helen |
| 24 | INC0048925 | 2026-02-11 17:11 | 52 | Stanwood | LN07 | HM-108846 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Letter tells Reno to hold the drive for failure analysis. Loaner stays in until the replacement arrives. | Send Tue Mar 10 | Helen |
| 25 | INC0048950 | 2026-02-12 16:00 | 36 | Bonney Lake | LN04 | HM-132995 | TR-440 | 4 - Low | 4 - Low | Printer head worn or failing: light print on the left after two cleanings. S/N TWR-60218. | Tidewater |   | Repair at \$95 flat, 5 business days. | Send Tue Mar 10 | Jean |
| 26 | INC0048959 | 2026-02-14 10:58 | 14 | Orting | LN01 | HM-111372 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault in the goodwill refurb Tessaly sent in January (TS-88213): it stopped at 32,768 h. 90-day part warranty to Apr 21, 2026. | Tessaly |   | On SRF-11 as a replacement part claim. We fit a new drive from our shelf in the meantime. | Send Tue Mar 10; fit Thu Mar 12 | Helen; Chidi to fit |
| 27 | INC0049004 | 2026-02-17 07:45 | 16 | Burien |   |   |   | 3 - Moderate | 3 - Moderate | Carrier maintenance. | No one (close) |   | None. Already resolved. | Done |   |
| 28 | INC0049046 | 2026-02-17 12:23 | 83 | West Seattle Junction | BO01 | HM-124580 | TR-620 | 1 - Critical | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Both mirrored drives went together. Not the RAID controller: Chidi ran good drives in this box and it built and booted. Premier warranty to Mar 21, 2027. | Tessaly |   | On SRF-11 as a warranty claim, two drives. Cancel the Duwamish controller board quote. Next-Business-Day visit, then restore and return the temporary PC. | Send Tue Mar 10; visit due Wed Mar 11 | Helen; Samuel to cancel quote |
| 29 | INC0049073 | 2026-02-18 11:05 | 110 | Fairwood | LN04 | HM-104321 | TR-430 | 3 - Moderate | 3 - Moderate | LaneWorks 8.4.2 freezes on split tender with a gift card, code LW-TND-0417. Software, not the controller. Comes back after a restart. | Brightlane |   | One Brightlane case for all six tickets (contract BL-20871, Severity 2). Add the case number to each ticket. | Send Tue Mar 10 | Jean |
| 30 | INC0049094 | 2026-02-19 10:15 | 107 | Magnolia Village | LN10 | HM-115162 | TR-440 | 3 - Moderate | 3 - Moderate | Drive is failing with read errors (873 media errors). Runs CE18 at about 22,000 h, so not the CE15 fault. | Tessaly |   | On SRF-11 as an ordinary warranty claim. 36-month warranty runs to Apr 17, 2026. Store has 9 of 10 lanes. | Send Tue Mar 10 | Helen; Billy to fit |
| 31 | INC0049149 | 2026-02-19 17:20 | 100 | Black Diamond | LN05 | HM-138622 | TR-430 | 3 - Moderate | 3 - Moderate | LaneWorks 8.4.2 freezes on split tender with a gift card, code LW-TND-0417. Software, not the controller. PIN pad swap made no difference. | Brightlane |   | One Brightlane case for all six tickets (contract BL-20871, Severity 2). Add the case number to each ticket. | Send Tue Mar 10 | Jean |
| 32 | INC0049181 | 2026-02-20 09:25 | 92 | Lynnwood | LN03 | HM-127415 | TR-440 | 3 - Moderate | 3 - Moderate | Power supply failed, same as 075 and 088. Drive is good. | Duwamish |   | Fit a power supply at the Kent depot. 36-month warranty ended Mar 17, 2025. | Send Tue Mar 10 | Chidi |
| 33 | INC0049197 | 2026-02-21 15:40 | 110 | Fairwood | LN07 | HM-114051 | TR-430 | 3 - Moderate | 3 - Moderate | LaneWorks 8.4.2 freezes on split tender with a gift card, code LW-TND-0417. Software, not the controller. The manager suspected the controller; it is a healthy TR-430 and not part of the drive fault. | Brightlane |   | One Brightlane case for all six tickets (contract BL-20871, Severity 2). Add the case number to each ticket. | Send Tue Mar 10 | Jean |
| 34 | INC0049216 | 2026-02-22 12:40 | 71 | Everett Broadway | LN01 | HM-114735 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Loaner stays in until the replacement arrives. Keep the drive on the shelf for Tessaly. | Send Tue Mar 10 | Helen |
| 35 | INC0049247 | 2026-02-23 17:30 | 22 | Sequim | LN04 | HM-119858 | TR-440 | 3 - Moderate | 3 - Moderate | SATA cable cracked at the latch. Chidi replaced it; back in service Feb 26. Drive is good. | No one (close) |   | None. Close. | Tue Mar 10 | Chidi |
| 36 | INC0049280 | 2026-02-24 09:30 | 49 | Columbia City | LN06 | HM-123048 | TR-430 | 3 - Moderate | 3 - Moderate | LaneWorks 8.4.2 freezes on split tender with a gift card, code LW-TND-0417. Software, not the controller. Store reports it after a gift card balance check. | Brightlane |   | One Brightlane case for all six tickets (contract BL-20871, Severity 2). Add the case number to each ticket. | Send Tue Mar 10 | Jean |
| 37 | INC0049298 | 2026-02-24 18:55 | 71 | Everett Broadway | LN02 | HM-135381 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Loaner stays in until the replacement arrives. Keep the drive on the shelf for Tessaly. | Send Tue Mar 10 | Helen |
| 38 | INC0049351 | 2026-02-25 12:10 | 100 | Black Diamond | LN03 | HM-125339 | TR-430 | 3 - Moderate | 3 - Moderate | LaneWorks 8.4.2 freezes on split tender with a gift card, code LW-TND-0417. Software, not the controller. A sale was lost. | Brightlane |   | One Brightlane case for all six tickets (contract BL-20871, Severity 2). Add the case number to each ticket. | Send Tue Mar 10 | Jean |
| 39 | INC0049379 | 2026-02-25 14:12 | 45 | Greenwood | RX01 | HM-105790 | TR-310 | 2 - High | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Pharmacy PC, drive not encrypted. 48-month warranty runs to Mar 28, 2026. | Tessaly | Privacy Office | On SRF-11 as a warranty claim. Fit a new drive from our shelf Tue Mar 10. Lock up the old drive, do not ship it. | Send and fit Tue Mar 10 | Helen; Billy to fit |
| 40 | INC0049421 | 2026-02-26 09:20 | 71 | Everett Broadway | LN03 | HM-108199 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Loaner stays in until the replacement arrives. Keep the drive on the shelf for Tessaly. | Send Tue Mar 10 | Helen |
| 41 | INC0049446 | 2026-02-26 10:45 | 59 | Bremerton | LN06 | HM-128700 | TR-440 | 4 - Low | 4 - Low | Chip reader failed; tap works, no tamper message. S/N CP7-4398107. | Cordwell |   | Swap the PIN pad, 2 business days. Keep it sealed. | Send Tue Mar 10 | Samuel |
| 42 | INC0049467 | 2026-02-26 16:00 | 14 | Orting | LN03 | HM-112014 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault in the goodwill refurb Tessaly sent in January (TS-88213): it stopped at 32,768 h. 90-day part warranty to Apr 21, 2026. | Tessaly |   | On SRF-11 as a replacement part claim. We fit a new drive from our shelf in the meantime. | Send Tue Mar 10; fit Thu Mar 12 | Helen; Chidi to fit |
| 43 | INC0049504 | 2026-02-27 05:50 | 110 | Fairwood | BO01 | HM-136436 | TR-620 | 1 - Critical | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Both mirrored drives went together. Not a power fault. Premier warranty to Mar 21, 2027. | Tessaly |   | On SRF-11 as a warranty claim, two drives. Old drives are still in the server: keep them when Tessaly attends. Next-Business-Day visit, then restore and return the temporary PC. | Send Tue Mar 10; visit due Wed Mar 11 | Helen; Chidi to meet them |
| 44 | INC0049516 | 2026-02-28 14:29 | 71 | Everett Broadway | LN04 | HM-128151 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Loaner stays in until the replacement arrives. Keep the drive on the shelf for Tessaly. | Send Tue Mar 10 | Helen |
| 45 | INC0049526 | 2026-03-01 09:05 | 71 | Everett Broadway | LN04 | HM-128151 | TR-440 | 3 - Moderate | 3 - Moderate | Duplicate of INC0049516: same lane, same asset, same failure. | No one (close) |   | Link to INC0049516 and close. Tell the morning lead lane 4 already has a loaner. | Tue Mar 10 | Samuel |
| 46 | INC0049557 | 2026-03-01 16:20 | 65 | Lakeland Hills | LN03 | HM-134748 | TR-440 | 3 - Moderate | 3 - Moderate | Iced coffee in the unit. Power supply and board both shorted. Drive is good. | Duwamish |   | Replace the board and power supply at the Kent depot. Unit is in warranty to Apr 2026, but spills are excluded (8.4). | Send Tue Mar 10 | Chidi |
| 47 | INC0049580 | 2026-03-02 10:00 | 71 | Everett Broadway | LN05 | HM-132522 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Loaner stays in until the replacement arrives. Keep the drive on the shelf for Tessaly. | Send Tue Mar 10 | Helen |
| 48 | INC0049598 | 2026-03-02 14:50 | 66 | Bellingham Meridian | LN01 | HM-135965 | TR-440 | 2 - High | 2 - High | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Delivered Q2 2022, so not in either Section 9 lot today (4 of 312 failed; 13 needed). | Tessaly |   | On SRF-11 for failure analysis, not claimed yet. Loaner stays in. Section 9 can be claimed if the count reaches 13; that notice must go by Thu Apr 9. | Send Tue Mar 10 | Helen |
| 49 | INC0049645 | 2026-03-03 08:15 | 115 | Kirkland Juanita | LN02 | HM-118839 | TR-430 | 4 - Low | 4 - Low | Receipt cutter jams again after clearing. S/N TWR-58840. | Tidewater |   | Repair at \$95 flat, 5 business days. | Send Tue Mar 10 | Jean |
| 50 | INC0049659 | 2026-03-03 10:40 | 45 | Greenwood | RX02 | HM-130236 | TR-310 | 2 - High | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Pharmacy PC, drive not encrypted. 48-month warranty runs to Mar 28, 2026. Drive is still in the PC. | Tessaly | Privacy Office | On SRF-11 as a warranty claim. Fit a new drive from our shelf Tue Mar 10 and bring the old one back to lock up. The last PC (Rx 3) stops Thu Mar 12, about 3 PM. | Send and fit Tue Mar 10 | Helen; Billy to fit |
| 51 | INC0049692 | 2026-03-04 08:30 | 66 | Bellingham Meridian | LN02 | HM-136389 | TR-440 | 2 - High | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Delivered Q2 2022, so not in either Section 9 lot today (4 of 312 failed; 13 needed). | Tessaly |   | On SRF-11 for failure analysis, not claimed yet. We fit a new drive from our shelf Wed Mar 11, so this lane does not wait for Tessaly. | Send Tue Mar 10; fit Wed Mar 11 | Billy and Chidi |
| 52 | INC0049702 | 2026-03-04 12:34 | 14 | Orting | LN05 | HM-126345 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault in the goodwill refurb Tessaly sent in January (TS-88213): it stopped at 32,768 h. 90-day part warranty to Apr 21, 2026. | Tessaly |   | On SRF-11 as a replacement part claim. Lane stays closed until the part arrives; the store runs on five lanes from Thu Mar 12. | Send Tue Mar 10 | Helen |
| 53 | INC0049733 | 2026-03-04 20:05 | 88 | Oak Harbor | LN04 | HM-115919 | TR-440 | 3 - Moderate | 3 - Moderate | Power supply failed. The drive works but is CE15 at 32,575 h, 193 hours from the limit. | Duwamish | Tessaly (Part B, drive) | Fit a power supply. Ask for this one first, by Fri Mar 13. Send it without the drive and do not put that drive back in service on CE15. Warranty ended Mar 14, 2025. | Send Tue Mar 10 | Chidi |
| 54 | INC0049762 | 2026-03-04 20:45 | 71 | Everett Broadway | LN06 | HM-108981 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Lane stays closed until the replacement arrives; the store trades on its five loaners. | Send Tue Mar 10 | Helen |
| 55 | INC0049795 | 2026-03-05 13:30 | 85 | Sedro-Woolley |   |   |   | 4 - Low | 4 - Low | Default printer was wrong. Reset. | No one (close) |   | None. Already resolved. | Done |   |
| 56 | INC0049819 | 2026-03-05 17:40 | 66 | Bellingham Meridian | LN03 | HM-123228 | TR-440 | 2 - High | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Delivered Q2 2022, so not in either Section 9 lot today (4 of 312 failed; 13 needed). | Tessaly |   | On SRF-11 for failure analysis, not claimed yet. We fit a new drive from our shelf Wed Mar 11, so this lane does not wait for Tessaly. | Send Tue Mar 10; fit Wed Mar 11 | Billy and Chidi |
| 57 | INC0049862 | 2026-03-05 18:15 | 54 | Crown Hill | LN06 | HM-126124 | TR-430 | 3 - Moderate | 3 - Moderate | LaneWorks 8.4.2 freezes on split tender with a gift card, code LW-TND-0417. Software, not the controller. | Brightlane |   | One Brightlane case for all six tickets (contract BL-20871, Severity 2). Add the case number to each ticket. | Send Tue Mar 10 | Jean |
| 58 | INC0049880 | 2026-03-06 08:10 | 71 | Everett Broadway | LN07 | HM-124202 | TR-440 | 3 - Moderate | 3 - Moderate | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. | Tessaly |   | On SRF-11 under Section 9. Lane stays closed until the replacement arrives; the store trades on its five loaners. | Send Tue Mar 10 | Helen |
| 59 | INC0049938 | 2026-03-06 11:14 | 36 | Bonney Lake | BO01 | HM-138869 | TR-620 | 1 - Critical | 1 - Critical | CE15 firmware fault: drive stopped at 32,768 power-on hours and is no longer detected. Both mirrored drives went together. Premier warranty to Mar 21, 2027. This store has our last temporary PC. | Tessaly |   | On SRF-11 as a warranty claim, two drives. Ask Tessaly to do this store first. Then restore and return the temporary PC. | Send Tue Mar 10; visit due Wed Mar 11 | Helen; Chidi to meet them |

… (2 more rows and more columns in the original file)

**Sheet: Totals**

| Tickets by destination |   |   |
|---|---|---|
| Goes to | Tickets | Note |
| Tessaly | 38 | 38 tickets, 45 lines on SRF-11 Part A. One ticket can cover several drives. |
| Duwamish | 6 | One referral, six units. |
| Brightlane | 6 | One case for all six. |
| Cordwell | 2 | Two referrals: the tamper case goes first and on its own. |
| Tidewater | 2 | One referral, two printers. |
| Store Systems (us) | 1 | 127 North Bend server. Our work, and urgent. |
| No one (close) | 6 | Two fixed, one duplicate, three already resolved. |
| Total | 61 | The export has 61 tickets. |

**Sheet: Van plan**

| Van plan and which drive goes where |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One van, Chidi and Billy together. If CE18 arrives, load CE18 instead of using refurbs. Label every refurb with its "Good until" date. |   |   |   |   |   |   |   |   |   |
| One new 240 GB drive stays in reserve: CLQ2ELEL55R, bin B2-13. "Good until" assumes 19 hours a day for lanes that shut down overnight, 24 hours for servers and for Lynden. |   |   |   |   |   |   |   |   |   |
| Day | Store | Name | Unit | Fit this drive | Bin | Firmware | Drive type | Good until | Why and what to check |
| 2026-03-10 | 41 | Mukilteo | BO01 (either slot) | CLS25AZF4T2 | B3-10 | CE18 | New | None, CE18 | Both drives stop Wed Mar 11, about 3 PM. Check that Monday night's backup completed first. |
| 2026-03-10 | 45 | Greenwood | RX01 | CLQ2D3J29NC | B2-12 | CE18 | New | None, CE18 | Pharmacy has one PC left and it stops Thu Mar 12, about 3 PM. |
| 2026-03-10 | 45 | Greenwood | RX02 | CLQ2ZAMWMRU | B2-12 | CE18 | New | None, CE18 | Bring back the old drive from RX02 and lock it up. |
| 2026-03-11 | 66 | Bellingham Meridian | LN02 | CLQ2X7NLMUE | B2-07 | CE18 | New | None, CE18 | Dead lane, back in service. |
| 2026-03-11 | 66 | Bellingham Meridian | LN03 | CLQ2J3V03M0 | B2-14 | CE18 | New | None, CE18 | Dead lane, back in service. |
| 2026-03-11 | 66 | Bellingham Meridian | LN04 | CLQ241RET2H | B2-05 | CE18 | New | None, CE18 | Dead lane, back in service. |
| 2026-03-11 | 66 | Bellingham Meridian | LN05 | CLQ2C2LD080 | B2-11 | CE15 | Refurb, short life | 2026-05-13 | Drive stopped Tue Mar 10. |
| 2026-03-11 | 66 | Bellingham Meridian | LN06 | CLQ28Z41RTC | B2-13 | CE15 | Refurb, short life | 2026-04-29 | Drive has only hours left. |
| 2026-03-12 | 127 | North Bend | BO01 (either slot) | CLS21UKH9R8 | B3-02 | CE15 | New | Over 3 years | No backup since Feb 7. Restart the agent and take a full image to a portable drive before you pull anything. Both drives are due about 6 PM Fri Mar 13. |
| 2026-03-12 | 76 | Twin Lakes | BO01 (either slot) | CLS2F11CGLZ | B3-01 | CE15 | New | Over 3 years | Both drives stop Thu Mar 19, about 10 AM. |
| 2026-03-12 | 14 | Orting | LN01 | CLQ2WNENCHX | B2-14 | CE15 | New | Over 3 years | Goodwill drive failed Feb 14. |
| 2026-03-12 | 14 | Orting | LN03 | CLQ2U0RXEP9 | B2-08 | CE15 | New | Over 3 years | Goodwill drive failed Feb 26. |
| 2026-03-13 | 9 | Chehalis | BO01 (either slot) | CLS2MKY480Z | B3-07 | CE15 | New | Over 3 years | Both drives stop Mon Mar 16, about 1 PM. |
| 2026-03-16 | 88 | Oak Harbor | LN01 | CLQ2H689ZEZ | B2-09 | CE15 | New | Over 3 years | Swap the four lanes with the least hours left. |
| 2026-03-16 | 88 | Oak Harbor | LN02 | CLQ29L61U3L | B2-09 | CE15 | New | Over 3 years | Swap the four lanes with the least hours left. |
| 2026-03-16 | 88 | Oak Harbor | LN03 | CLQ2K745CFV | B2-10 | CE15 | New | Over 3 years | Swap the four lanes with the least hours left. |
| 2026-03-16 | 88 | Oak Harbor | LN05 | CLQ2PGC6VG8 | B2-13 | CE15 | New | Over 3 years | Swap the four lanes with the least hours left. |
| 2026-03-16 | 88 | Oak Harbor | LN06 | CLQ2CG0U6JE | B2-10 | CE15 | Refurb, short life | 2026-04-10 | Take lane 4's unit back too if Duwamish has finished the power supply. Give it the spare new drive, not its old one. |
| 2026-03-17 | 112 | Covington | RX01 | CLQ28GV9EBT | B2-04 | CE15 | New | Over 3 years | Do this first thing: the drive stops about 1 PM if the PC has been left on around the clock. |
| 2026-03-19 | 95 | Lynden | LN04 | CLQ2U099PCR | B2-11 | CE15 | Refurb, short life | 2026-06-03 | 24-hour store. |
| 2026-03-19 | 95 | Lynden | LN05 | CLQ2G4HJMUY | B2-05 | CE15 | Refurb, short life | 2026-05-14 | 24-hour store. |
| 2026-03-19 | 27 | Ferndale | RX01 to RX03 |   |   |   |   |   | Fit Tessaly's three warranty drives if they have arrived. Nothing from our shelf. |
| 2026-03-20 | 64 | Steilacoom | BO01 (either slot) | CLS2PF8TVUR | B3-01 | CE15 | Refurb, short life | 2026-04-15 | Both drives stop Tue Mar 24, about 4 PM. Backups have failed since Jan 29: clear the full volume and get a good backup first. |
| 2026-03-24 | 103 | Crossroads | LN04 | CLQ2WJFCT8C | B2-13 | CE15 | Refurb, short life | 2026-04-22 | Swap the four lanes with the least hours left. |
| 2026-03-24 | 103 | Crossroads | LN05 | CLQ2RU11X3P | B2-01 | CE15 | Refurb, short life | 2026-05-03 | Swap the four lanes with the least hours left. |
| 2026-03-24 | 103 | Crossroads | LN06 | CLQ22PD33WN | B2-12 | CE15 | Refurb, short life | 2026-04-29 | Swap the four lanes with the least hours left. |
| 2026-03-24 | 103 | Crossroads | LN07 | CLQ274MPGV0 | B2-02 | CE15 | Refurb, short life | 2026-04-11 | Swap the four lanes with the least hours left. |
| 2026-03-26 | 98 | Tukwila | BO01 (either slot) | CLS2JGA9U9L | B3-05 | CE15 | Refurb, short life | 2026-05-06 | Both drives stop Sat Mar 28, about noon. |

**Sheet: Lanes to run**

| Which lanes to run, by day, while we wait on Tessaly |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every lane not listed stays switched fully off. Its clock stops and it is kept as a reserve. All lanes also go off at close, except at the 24-hour stores (014, 071, 095). |   |   |   |   |   |   |   |
| This assumes the van plan is met and nothing at all arrives from Tessaly. It runs to April 11 to show where the shelf runs out. On a van day, change over when the crew leaves. |   |   |   |   |   |   |   |
| Store | Name | From | Through | Run these lanes | Lanes open | Minimum | Flag |
| 66 | Bellingham Meridian | 2026-03-10 | 2026-03-10 | 1, 6, 7, 8 | 4 | 4 |   |
| 66 | Bellingham Meridian | 2026-03-11 | 2026-04-11 | 1, 2, 3, 4, 5, 6 | 6 | 4 |   |
| 88 | Oak Harbor | 2026-03-10 | 2026-03-13 | 3, 5, 6, 7, 8 | 5 | 4 |   |
| 88 | Oak Harbor | 2026-03-14 | 2026-03-14 | 2, 5, 6, 7, 8 | 5 | 4 |   |
| 88 | Oak Harbor | 2026-03-15 | 2026-03-15 | 1, 2, 6, 7, 8 | 5 | 4 |   |
| 88 | Oak Harbor | 2026-03-16 | 2026-04-10 | 1, 2, 3, 5, 6 | 5 | 4 |   |
| 88 | Oak Harbor | 2026-04-11 | 2026-04-11 | 1, 2, 3, 5, 8 | 5 | 4 |   |
| 103 | Crossroads | 2026-03-10 | 2026-03-19 | 4, 5, 6, 7, 8 | 5 | 4 |   |
| 103 | Crossroads | 2026-03-20 | 2026-03-21 | 3, 5, 6, 7, 8 | 5 | 4 |   |
| 103 | Crossroads | 2026-03-22 | 2026-03-22 | 2, 3, 6, 7, 8 | 5 | 4 |   |
| 103 | Crossroads | 2026-03-23 | 2026-03-23 | 1, 2, 3, 7, 8 | 5 | 4 |   |
| 103 | Crossroads | 2026-03-24 | 2026-03-29 | 2, 4, 5, 6, 7 | 5 | 4 |   |
| 103 | Crossroads | 2026-03-30 | 2026-04-03 | 3, 4, 5, 6, 7 | 5 | 4 |   |
| 103 | Crossroads | 2026-04-04 | 2026-04-08 | 1, 4, 5, 6, 7 | 5 | 4 |   |
| 103 | Crossroads | 2026-04-09 | 2026-04-09 | 4, 5, 6, 7, 8 | 5 | 4 |   |
| 103 | Crossroads | 2026-04-10 | 2026-04-11 | 4, 5, 6, 7 | 4 | 4 |   |
| 95 | Lynden | 2026-03-10 | 2026-03-23 | 4, 5, 6, 7, 8 | 5 | 4 |   |
| 95 | Lynden | 2026-03-24 | 2026-03-25 | 3, 4, 5, 7, 8 | 5 | 4 |   |
| 95 | Lynden | 2026-03-26 | 2026-03-26 | 2, 3, 4, 5, 8 | 5 | 4 |   |
| 95 | Lynden | 2026-03-27 | 2026-04-02 | 1, 2, 3, 4, 5 | 5 | 4 |   |
| 95 | Lynden | 2026-04-03 | 2026-04-03 | 1, 2, 4, 5 | 4 | 4 |   |
| 95 | Lynden | 2026-04-04 | 2026-04-11 | 4, 5 | 2 | 4 | BELOW MINIMUM |
| 119 | Yelm | 2026-03-10 | 2026-03-26 | 4, 5, 6, 7, 8 | 5 | 4 |   |
| 119 | Yelm | 2026-03-27 | 2026-03-28 | 3, 5, 6, 7, 8 | 5 | 4 |   |
| 119 | Yelm | 2026-03-29 | 2026-03-29 | 2, 3, 6, 7, 8 | 5 | 4 |   |
| 119 | Yelm | 2026-03-30 | 2026-03-31 | 1, 2, 3, 7, 8 | 5 | 4 |   |
| 119 | Yelm | 2026-04-01 | 2026-04-01 | 1, 2, 3, 8 | 4 | 4 |   |
| 119 | Yelm | 2026-04-02 | 2026-04-11 | 1, 2, 3 | 3 | 4 | BELOW MINIMUM |
| 14 | Orting | 2026-03-10 | 2026-03-10 | 2, 4, 6, 7, 8 | 5 | 4 |   |
| 14 | Orting | 2026-03-11 | 2026-03-11 | 4, 6, 7, 8 | 4 | 4 |   |
| 14 | Orting | 2026-03-12 | 2026-04-05 | 1, 3, 6, 7, 8 | 5 | 4 |   |
| 14 | Orting | 2026-04-06 | 2026-04-11 | 1, 3, 4, 7, 8 | 5 | 4 |   |
| 71 | Everett Broadway | 2026-03-10 | 2026-04-11 | 1, 2, 3, 4, 5 | 5 | 4 |   |

**Sheet: Next failures**

| Drives that reach 32,768 hours by April 30 if nothing changes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 117 drives. Projected from each drive's own weekly readings, as of Sunday March 8, 1 AM. Switching a unit off moves its date later. |   |   |   |   |   |   |   |   |
| The 127 North Bend server is an estimate: it has not reported since February 8. |   |   |   |   |   |   |   |   |
| Projected stop (local time) | Store | Name | Unit | Asset tag | Drive serial | Last hours reading | Read on | SRF-11 Part B line |
| 2026-03-10 10:00 | 66 | Bellingham Meridian | LN05 | HM-118063 | CLQ2T4N1L38 | 32712 | 2026-03-08 | 1 |
| 2026-03-10 16:00 | 71 | Everett Broadway | LN08 | HM-132428 | CLQ22K573LB | 32706 | 2026-03-08 | 2 |
| 2026-03-11 10:00 | 14 | Orting | LN02 | HM-125291 | CLQ24VJJUMH | 32688 | 2026-03-08 | 3 |
| 2026-03-11 11:00 | 88 | Oak Harbor | LN01 | HM-127702 | CLQ2BACGD64 | 32687 | 2026-03-08 | 4 |
| 2026-03-11 15:00 | 41 | Mukilteo | BO01 slot 0 | HM-129842 | CLS2CZ9PR7J | 32683 | 2026-03-08 | 5 |
| 2026-03-11 16:00 | 41 | Mukilteo | BO01 slot 1 | HM-129842 | CLS2FWBKUFC | 32682 | 2026-03-08 | 6 |
| 2026-03-11 19:00 | 66 | Bellingham Meridian | LN06 | HM-112215 | CLQ2ZX281NJ | 32679 | 2026-03-08 | 7 |
| 2026-03-12 09:00 | 88 | Oak Harbor | LN02 | HM-109701 | CLQ2FZUX5RJ | 32665 | 2026-03-08 | 8 |
| 2026-03-12 13:00 | 66 | Bellingham Meridian | LN07 | HM-135365 | CLQ28CEP9G2 | 32661 | 2026-03-08 | 9 |
| 2026-03-12 15:00 | 45 | Greenwood | RX03 | HM-105446 | CLQ2B8DWKAM | 32659 | 2026-03-08 | 10 |
| 2026-03-13 14:00 | 88 | Oak Harbor | LN03 | HM-135109 | CLQ2HB0FCRB | 32636 | 2026-03-08 | 12 |
| 2026-03-13 17:00 | 66 | Bellingham Meridian | LN08 | HM-138906 | CLQ2HAHEG3T | 32633 | 2026-03-08 | 13 |
| 2026-03-13 18:00 | 127 | North Bend | BO01 slot 0 | HM-116573 | CLS2Z7PZK1B | 31960 | 2026-02-08 | 14 |
| 2026-03-13 19:00 | 127 | North Bend | BO01 slot 1 | HM-116573 | CLS2NTCJ8DW | 31959 | 2026-02-08 | 15 |
| 2026-03-14 11:00 | 88 | Oak Harbor | LN05 | HM-116931 | CLQ2KWRC4NF | 32615 | 2026-03-08 | 16 |
| 2026-03-15 09:00 | 103 | Crossroads | LN01 | HM-110644 | CLQ2A7CZZBM | 32593 | 2026-03-08 | 17 |
| 2026-03-15 20:00 | 88 | Oak Harbor | LN06 | HM-114837 | CLQ2YCWBUBH | 32582 | 2026-03-08 | 18 |
| 2026-03-16 13:00 | 9 | Chehalis | BO01 slot 0 | HM-108836 | CLS2B7R1X3M | 32565 | 2026-03-08 | 19 |
| 2026-03-16 14:00 | 9 | Chehalis | BO01 slot 1 | HM-108836 | CLS2077HFR3 | 32564 | 2026-03-08 | 20 |
| 2026-03-16 14:00 | 88 | Oak Harbor | LN07 | HM-135796 | CLQ2C64153E | 32564 | 2026-03-08 | 21 |
| 2026-03-16 18:00 | 103 | Crossroads | LN02 | HM-109219 | CLQ28FV72D5 | 32560 | 2026-03-08 | 22 |
| 2026-03-17 12:00 | 88 | Oak Harbor | LN08 | HM-114821 | CLQ2411RUTU | 32542 | 2026-03-08 | 23 |
| 2026-03-17 13:00 | 112 | Covington | RX01 | HM-113395 | CLQ2DBK5JTZ | 32541 | 2026-03-08 | 24 |
| 2026-03-17 21:00 | 103 | Crossroads | LN03 | HM-132922 | CLQ29F9MKNV | 32533 | 2026-03-08 | 25 |
| 2026-03-18 09:00 | 103 | Crossroads | LN04 | HM-135850 | CLQ261HHG35 | 32521 | 2026-03-08 | 26 |
| 2026-03-18 10:00 | 95 | Lynden | LN01 | HM-110213 | CLQ2B4KKXUB | 32520 | 2026-03-08 | 27 |
| 2026-03-19 10:00 | 76 | Twin Lakes | BO01 slot 0 | HM-128973 | CLS2U439242 | 32496 | 2026-03-08 | 28 |
| 2026-03-19 10:00 | 76 | Twin Lakes | BO01 slot 1 | HM-128973 | CLS26BG0N9W | 32496 | 2026-03-08 | 29 |
| 2026-03-19 14:00 | 95 | Lynden | LN02 | HM-122008 | CLQ2PML1D49 | 32492 | 2026-03-08 | 30 |
| 2026-03-19 15:00 | 103 | Crossroads | LN05 | HM-125077 | CLQ2DNYL0MJ | 32491 | 2026-03-08 | 31 |
| 2026-03-19 21:00 | 14 | Orting | LN04 | HM-131010 | CLQ21ZE0Y93 | 32485 | 2026-03-08 | 32 |
| 2026-03-20 10:00 | 119 | Yelm | LN01 | HM-123426 | CLQ2YW98A08 | 32472 | 2026-03-08 | 33 |
| 2026-03-20 13:00 | 103 | Crossroads | LN06 | HM-114626 | CLQ2P2KPHME | 32469 | 2026-03-08 | 34 |
| 2026-03-20 19:00 | 95 | Lynden | LN03 | HM-126611 | CLQ2FRLF41P | 32463 | 2026-03-08 | 35 |
| 2026-03-21 11:00 | 112 | Covington | RX02 | HM-131369 | CLQ2V8141YK | 32447 | 2026-03-08 | 36 |
| 2026-03-21 13:00 | 119 | Yelm | LN02 | HM-115617 | CLQ2C74WTRZ | 32445 | 2026-03-08 | 37 |
| 2026-03-21 18:00 | 103 | Crossroads | LN07 | HM-122964 | CLQ25AXEZX4 | 32440 | 2026-03-08 | 38 |
| 2026-03-22 09:00 | 95 | Lynden | LN04 | HM-114152 | CLQ2GL3TCY4 | 32425 | 2026-03-08 | 39 |
| 2026-03-22 11:00 | 103 | Crossroads | LN08 | HM-113341 | CLQ2DWP9WCW | 32423 | 2026-03-08 | 40 |
| 2026-03-22 20:00 | 119 | Yelm | LN03 | HM-120848 | CLQ2J1KLHAW | 32414 | 2026-03-08 | 41 |
| 2026-03-23 17:00 | 95 | Lynden | LN05 | HM-121136 | CLQ2RLAY3TC | 32393 | 2026-03-08 | 42 |
| 2026-03-23 21:00 | 119 | Yelm | LN04 | HM-124222 | CLQ2NV7VBLV | 32389 | 2026-03-08 | 43 |
| 2026-03-24 16:00 | 64 | Steilacoom | BO01 slot 0 | HM-127748 | CLS2RNTX29F | 32370 | 2026-03-08 | 44 |
| 2026-03-24 16:00 | 64 | Steilacoom | BO01 slot 1 | HM-127748 | CLS2FP7W7RX | 32370 | 2026-03-08 | 45 |
| 2026-03-24 20:00 | 95 | Lynden | LN06 | HM-127128 | CLQ2NYZ2RED | 32366 | 2026-03-08 | 46 |
| 2026-03-25 09:00 | 119 | Yelm | LN05 | HM-116963 | CLQ2WYRG0KT | 32353 | 2026-03-08 | 47 |
| 2026-03-26 11:00 | 95 | Lynden | LN07 | HM-125100 | CLQ2LZP8W35 | 32327 | 2026-03-08 | 48 |
| 2026-03-26 12:00 | 119 | Yelm | LN06 | HM-108338 | CLQ2W1W5RNZ | 32326 | 2026-03-08 | 49 |
| 2026-03-26 17:00 | 112 | Covington | RX03 | HM-105345 | CLQ2CN3CBGW | 32321 | 2026-03-08 | 50 |
| 2026-03-27 14:00 | 95 | Lynden | LN08 | HM-130056 | CLQ2CW4H3JF | 32300 | 2026-03-08 | 51 |
| 2026-03-27 16:00 | 119 | Yelm | LN07 | HM-138158 | CLQ2KKKGANN | 32298 | 2026-03-08 | 52 |
| 2026-03-28 10:00 | 119 | Yelm | LN08 | HM-111993 | CLQ2PWWR45N | 32280 | 2026-03-08 | 53 |
| 2026-03-28 12:00 | 98 | Tukwila | BO01 slot 0 | HM-129471 | CLS2UECHMD5 | 32278 | 2026-03-08 | 54 |
| 2026-03-28 12:00 | 98 | Tukwila | BO01 slot 1 | HM-129471 | CLS2DXLYWWX | 32278 | 2026-03-08 | 55 |
| 2026-04-01 08:00 | 21 | Ravenna | LN03 | HM-124756 | CLQ2EP7A3RM | 32186 | 2026-03-08 | 56 |
| 2026-04-02 07:00 | 9 | Chehalis | LN01 | HM-110473 | CLQ2A2AFPFJ | 32163 | 2026-03-08 | 57 |

… (61 more rows in the original file)

## 5\_Note\_to\_Helen.docx

[Open the file](output/5_Note_to_Helen.docx) · Word document, 40 KB

#### Dead drives: what I found, the plan, and your decisions

To: Helen Scott. For forwarding to Bryan Walker and Chidi Wong. Monday, March 9, 2026

**One firmware fault explains 43 dead drives, and it runs on a clock.** Tessaly’s C240E and C480E drives on firmware CE15 stop for good at 32,768 power-on hours. If we do nothing, 54 more stop by March 31: 38 lanes at seven stores, four pharmacy PCs and six servers (two drives each). The first is Bellingham lane 5, Tuesday about 10 AM. Tessaly owes us the fix, but **Beverly Vasquez must sign the notice and a courier must have it by Thursday, March 12.** Please do not reply “accepted” to Otis.

##### What I need you to decide

| **Decision**                 | **My recommendation**                                                                                                                                                                                                              | **By**            |
|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| Otis’s offer                 | **Say no.** It gives up every claim on four POs for up to 60 half-price refurbs. His last refurbs came with the same firmware and most of their hours gone; three of six have died. The letter and the email to Otis both decline. | Before Fri Mar 13 |
| Who signs the Tessaly letter | **Beverly, not you.** The agreement counts only a notice signed by the Contract Manager and sent by courier. Miss Thursday and we lose the claim on 400 drives.                                                                    | Tue Mar 10        |
| Pharmacy drives              | **Keep all five and pay \$85 each, \$425.** They are not encrypted. Two are already in Reno, so Privacy needs to hear from us today.                                                                                               | Today             |
| Repair spending              | **Approve \$2,400 for Duwamish** (six units) and \$190 for Tidewater. The Duwamish limits are my estimates; I had no board prices.                                                                                                 | Tue Mar 10        |
| Buying drives                | **If CE18 is not here by Mon Mar 23, buy our own:** 11 for servers and 6 for lanes. About \$3,500 at Tessaly’s list prices. Any make of 480 GB or larger works in a server.                                                        | Mon Mar 23        |
| Fewer lanes (Bryan)          | **Agree to run five lanes** at Oak Harbor, Crossroads, Lynden and Yelm through March. A switched-off lane does not age.                                                                                                            | Today             |

##### What I found

- **The evidence is strong.** 40 of the 43 failures were reported within 80 minutes of the hour I projected; the other three happened overnight. Mercer Island’s eight lanes, moved to CE18 in 2024, are past 33,700 hours and fine. Only Tessaly can confirm the cause.

- **The declines were wrong for pharmacy PCs and servers.** Pharmacy PCs have 48 months of warranty, to March 28. Servers have 60 months with next-day service. Lanes are out of warranty but covered by the epidemic failure clause: 26 of 400 failed (16 needed) and 10 of 128 (10 needed).

- **Bellingham’s four lanes are not in the claim yet.** Their lot has 4 failures and needs 13. If it gets there, a second notice must go by April 9. Switching lanes off may keep us under 13. I would still protect the stores.

- **Store 127 North Bend is urgent, not low priority.** Its server has not reported since February 8 and its last backup is February 7. Both drives should stop Friday, about 6 PM.

- **Store 083’s RAID controller is fine.** It needs two drives, not the controller quote. Its lane 3 PIN pad shows a tamper message, so Loss Prevention and Cordwell need a call today.

- **The 61 tickets:** 38 Tessaly, 6 Duwamish, 6 Brightlane (one software fault), 2 Cordwell, 2 Tidewater, 1 ours, 6 to close or already resolved.

##### Today, by phone and remotely (Samuel and Jean)

- **Switch off the spare lanes** at 088, 103, 095 and 119. The “Lanes to run” tab in the routing list workbook shows which, by day. If this waits until Tuesday we lose about a day of slack, not the plan.

- **Shut lanes down at close** at 066, 088, 103 and 119. Yelm (119) is set to do this but is running all night. Do 009, 021 and 094 this week. At 112, switch the pharmacy PCs off overnight.

- **Fix backups** at 064, 056, 080 and 094, where the backup volume is full. 064 comes first: its last good backup is January 29.

##### Van plan (Chidi and Billy)

| **Day**       | **Stores and work**                                                                                                                           | **Why that day**                                       |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| Tue Mar 10    | **041 Mukilteo** server, then **045 Greenwood** pharmacy PCs 1 and 2                                                                          | Server stops Wed 3 PM. Last pharmacy PC stops Thu 3 PM |
| Wed Mar 11    | **066 Bellingham Meridian** lanes 2 to 6                                                                                                      | Below four lanes Wed evening                           |
| Thu Mar 12    | **127 North Bend** server (back up first), **076 Twin Lakes** server, **014 Orting** lanes 1 and 3                                            | 127 stops about Fri 6 PM; 076 stops Thu Mar 19         |
| Fri Mar 13    | **009 Chehalis** server                                                                                                                       | Stops Mon Mar 16, 1 PM                                 |
| Mon Mar 16    | **088 Oak Harbor**, five lanes                                                                                                                | Reserve hours run out that day                         |
| Mar 17 to 20  | Tue **112 Covington** pharmacy PC 1. Thu **095 Lynden** lanes, and **027 Ferndale** if Tessaly’s drives are in. Fri **064 Steilacoom** server | 112 as early as Tue 1 PM; 064 stops Tue Mar 24         |
| Mar 24 and 26 | Tue **103 Crossroads** lanes. Thu **098 Tukwila** server                                                                                      | 103 falls below five; 098 stops Sat Mar 28             |

At each server, replace **one** drive and let the mirror rebuild (90 minutes). The server then survives when the old drive stops. Never pull a drive without a good backup from the night before. The shelf has 13 good 240 GB drives and four good 480s. The 11 refurbs have 15 to 77 days left, so they are stopgaps only. The “Van plan” tab in the routing list workbook gives a serial and bin for every stop.

##### What stores should expect through March 31 (Bryan)

| **Store**                | **Open now**   | **If we do nothing**                          | **With this plan**                                                     |
|--------------------------|----------------|-----------------------------------------------|------------------------------------------------------------------------|
| 066 Bellingham Meridian  | 5 of 8         | 3 lanes Wed evening, 1 by Friday              | 4 lanes Tue and Wed, then **6** from Wed night                         |
| 088 Oak Harbor           | 7 of 8         | 3 lanes Sat Mar 14, none by Mar 17            | **5**                                                                  |
| 103 Crossroads           | 8 of 8         | 3 lanes Mar 19, none by Mar 22                | **5**                                                                  |
| 095 Lynden               | 8 of 8         | 3 lanes Mar 23, none by Mar 27                | **5** (below four from Apr 4 without Tessaly)                          |
| 119 Yelm                 | 8 of 8         | 3 lanes Mar 25, none by Mar 28                | **5** (below four from Apr 2 without Tessaly)                          |
| 014 Orting               | 5 of 8         | 4 lanes Wed, 3 from Mar 19                    | 4 on Wed, then **5**                                                   |
| 071 Everett Broadway     | 6 of 8         | 5 from Tue 4 PM                               | **5**                                                                  |
| Pharmacies 045, 027, 112 | 1, 2 and 3 PCs | 045 has none from Thu; 112 has none by Mar 26 | 045: **2**. 027: two borrowed PCs until Tessaly ships. 112: **2 or 3** |

All of these stores need at least four lanes. Servers at 036, 058, 083 and 110 stay on temporary PCs until Tessaly attends, and **there is no spare PC for a fifth**. Eleven more servers come due in April.

**Single lanes down.** 024, 054, 065, 075 and 092 have one lane at Duwamish. Power supplies and the drive should be ready about March 16; boards may take longer. 005 and 107 each wait on a Tessaly drive. **Payment freezes** on gift card sales at 049, 054, 100 and 110 continue until Brightlane answers. **Fallback:** Stanwood runs seven loaners and needs four lanes, so it could lend three.

##### What I assumed

One van, with Chidi and Billy together, also available after this week. The desk can change lane power settings remotely. Nothing arrives from Tessaly before March 31. North Bend’s server has run non-stop since February 8. Orting’s 10 failed drives are at Kent; the notes do not say. You are the submitter on the SRF-11. Five spare drives received in 2022 are not on the shelf count, so please ask Chidi.
