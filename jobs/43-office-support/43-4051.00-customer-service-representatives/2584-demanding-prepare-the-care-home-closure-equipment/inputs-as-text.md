# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS-14A\_batch\_order\_template.xlsx

[Open the file](inputs/CS-14A_batch_order_template.xlsx) · Excel workbook, 13 KB

**Sheet: LINES**

| LINES - one row per equipment line (patient and house), batch PB-0731 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Acct / house tag | HCPCS | Serial | Code | Status (REL / HOLD) | Title holder | Paid rental months to date | Effective date | Reason / remarks |

**Sheet: COA**

| COA - change of address records |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Acct | Type (PERM / TEMP / BILL-TO ONLY) | Effective date | New service address | Unit | City | State | ZIP | County | Bill-to after change | RP / phone | Authority (document) | Status (REL / HOLD) | Remarks |

**Sheet: DSO**

| DSO - service discontinuance orders (codes DP and CV, and house account) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Acct / house tag | HCPCS | Serial | Reason | Last billable DOS | Billing stop date | Pick up? (Y / N) | Pickup location | Pickup date | Authority (document) | Claims action (claim no. / amount) | Status (REL / HOLD) | Remarks |

**Sheet: SCHEDULE**

| SCHEDULE - dispatch units by day |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Date | Acct / house tag | Work | From | To | Units | Running total for day | Units open | Remarks |

## CS-14\_batch\_orders\_procedure.docx

[Open the file](inputs/CS-14_batch_orders_procedure.docx) · Word document, 38 KB

#### CS-14 Batch address changes, relocations and discontinuances

Withlacoochee Home Medical, Inc. \| Customer Service \| Rev. 9, effective March 2, 2026 \| Owner: D. Padilla

##### 1. What this covers

Use CS-14 when ten or more patients at one location change address or service together. It covers how orders are entered. Payer rental, coverage and title rules are not repeated here. Representatives are expected to know them and to code each line accordingly. The asset class shown in the system (RENTAL / SALE) is how the item first went out. It is not updated afterwards.

##### 2. Line codes

| **Code** | **Meaning**                                                                                                        |
|----------|--------------------------------------------------------------------------------------------------------------------|
| RL       | Relocate. WHM equipment stays with the patient, service continues at the new address under the existing agreement. |
| DP       | Discontinue and pick up WHM equipment.                                                                             |
| OW       | Patient-owned. No WHM pickup or transport. Close the rental line if one is open.                                   |
| CV       | Convert. Equipment stays in service, the party billed changes. Close the old billing line.                         |
| TS       | Temporary suspension. Billing paused, equipment kept for the patient.                                              |
| NW       | New placement. Needs a Rental and Service Agreement (form CS-20).                                                  |
| HD       | Hold. Not loaded until the named item clears. Say what is needed, from whom, and by when.                          |

Every equipment line at the location gets one code, including lines with nothing to do. If a line has to wait, code what it will be and set the status to HOLD, or use HD if the outcome is open.

##### 3. Who can authorize

- Address changes: the patient or the responsible party (RP) on file. A facility list is accepted where it shows the date the family agreed. A later written message from the RP replaces the list.

- Anything a facility, relative or other supplier asks for must also be something WHM is allowed to do. Cite the document you relied on in the Authority column.

- Refunds go through Billing (Peter Morales). Name the payee and the amount.

##### 4. Change of address records (COA)

- One record per patient whose service address or bill-to changes. Street address in postal format, with unit, ZIP and county.

- Leave the bill-to address alone if it is already somewhere other than the old service address. If it is "Same as service", it follows the new service address unless the RP says otherwise.

- PERM means the patient now lives there. TEMP means the patient is expected to move again; give the expected end date in Remarks.

##### 5. Discontinuance orders (DSO)

- Last billable DOS is the last monthly date of service WHM may bill. Rentals bill on the monthly anniversary shown in the ledger.

- Billing stop date is the day the right to bill ends. It is often not the pickup date.

- If a claim already sent has a date of service WHM may not bill, put the claim number and amount under Claims action. Billing will void it.

- Pick up by the serial number that is physically there.

##### 6. Scheduling

- Use the units in the dispatch workbook. A day cannot go over the units open.

- A booked transport date does not move. If the family has said another day works, you may use it.

- WHM trucks do not carry patient-owned equipment. The family arranges it.

- Returned equipment is cleaned and inspected for two working days before it goes out again. Use READY stock for new placements.

##### 7. Agreements (CS-20)

- One agreement per patient with a new placement. An address change does not need one.

- Complete every field except the customer's choices, signatures and dates. Those are the customer's.

- Section 4 is written in plain words for the customer: who owns the item, how long rent runs, what happens after.

- Round each item's monthly share to the cent, then add.

##### 8. Contract hospices

| **Hospice**                           | **WHM account** | **Terms**                                                              |
|---------------------------------------|-----------------|------------------------------------------------------------------------|
| Suwannee River Hospice Care, Valdosta | HSP-014         | WHM supplies equipment on written hospice order, billed to the hospice |
| Plumb Creek Hospice, Tifton           | HSP-009         | As above                                                               |

No agreement with any other hospice.

##### 9. Normal service area

| **County**                               | **ZIPs**                                                                  |
|------------------------------------------|---------------------------------------------------------------------------|
| Lowndes GA                               | 31601, 31602, 31603 (PO box), 31605, 31606, 31632 Hahira, 31636 Lake Park |
| Cook GA                                  | 31620 Adel, 31647 Sparks                                                  |
| Brooks GA                                | 31643 Quitman, 31638 Morven                                               |
| Berrien GA                               | 31639 Nashville, 31645 Ray City                                           |
| Lanier GA                                | 31635 Lakeland                                                            |
| Thomas, Tift, Colquitt GA                | Served from Thomasville and Tifton branches                               |
| Columbia, Hamilton, Madison, Suwannee FL | Served from Lake City branch                                              |

WHM has no branches or delivery outside these counties.

## CS-20\_rental\_service\_agreement\_blank.docx

[Open the file](inputs/CS-20_rental_service_agreement_blank.docx) · Word document, 38 KB

#### Rental and Service Agreement

Withlacoochee Home Medical, Inc., 2417 Bemiss Road, Valdosta, GA 31602 \| 229-555-0100 \| Form CS-20 (01/26)

##### 1. Customer

| Account no.       |     | Customer name   | (system fills) |
|-------------------|-----|-----------------|----------------|
| Service address   |     | County          |                |
| Bill-to address   |     | Phone           |                |
| Responsible party |     | Relationship    |                |
| Primary payer     |     | Secondary payer |                |

##### 2. Equipment

| **HCPCS** | **Description** | **Serial no.** | **Delivery date** | **New rental or replacement** |
|-----------|-----------------|----------------|-------------------|-------------------------------|
|           |                 |                |                   |                               |
|           |                 |                |                   |                               |
|           |                 |                |                   |                               |

Prescriber and order date (if payer requires an order): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### 3. Charges

| **Item** | **Monthly charge, first month** | **Customer share, first month** | **Later months: charge / customer share, and from which month** | **Longest rent can run (months)** | **Customer share if rented full term** |
|----------|---------------------------------|---------------------------------|-----------------------------------------------------------------|-----------------------------------|----------------------------------------|
|          |                                 |                                 |                                                                 |                                   |                                        |
|          |                                 |                                 |                                                                 |                                   |                                        |
|          |                                 |                                 |                                                                 |                                   |                                        |
| Total    |                                 |                                 |                                                                 |                                   |                                        |

| Deposit                           |     |
|-----------------------------------|-----|
| Delivery, set-up or pickup charge |     |
| Due at signing                    |     |

##### 4. Ownership and rental term

State for each item: who owns it during the rental, how long rent runs, who owns it afterwards, and what WHM continues to provide.

|     |
|-----|

##### 5. Standard terms

1.  The customer will use the equipment as prescribed or as instructed, keep it at the service address, and tell WHM before moving it, entering a hospital or nursing facility, or starting hospice care.

2.  WHM maintains and repairs equipment it owns at no added charge, except for damage from misuse. 24-hour line: 229-555-0199.

3.  Oxygen must not be used near smoking materials or open flame. WHM checks the home at set-up.

4.  Private-pay rentals run month to month until the equipment is returned. Rent paid does not count toward purchase. The equipment remains the property of WHM.

5.  Amounts in Section 3 are estimates at current rates. Payers may change rates each January.

##### 6. Customer choices and signatures

\[ \] I assign benefits for this equipment to WHM. \[ \] I received the supplier standards, warranty and complaint information.

| Customer or representative signature |     | Date |     |
|--------------------------------------|-----|------|-----|
| Printed name / relationship          |     |      |     |
| WHM representative                   |     | Date |     |

## FE-0093\_facility\_equipment\_agreement.pdf

[Open the file](inputs/FE-0093_facility_equipment_agreement.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Facility Equipment Agreement FE-0093
between Withlacoochee Home Medical, Inc. ("WHM") and Pinebranch Commons Assisted Living
("Facility"). Dated January 6, 2025.
1. Equipment
WHM rents to Facility the items in Schedule A for use inside 4120 Inner Perimeter Road, Valdosta, Georgia.
WHM owns the items at all times.
2. Purpose
Beds, wheelchairs and the lift are for respite stays, vacancies and short-term loan to residents while in the
building. Concentrators are emergency standby units for use under Facility's emergency protocol until a resident's
own oxygen is ordered and delivered.
3. Not transferable
Items may not leave the building with a resident and may not be assigned to a resident or family.
4. Rent
Facility pays the monthly rent in Schedule A on the first of each month. Part months are prorated by calendar
days in that month.
5. Care
Facility keeps items clean and reports damage within two business days. WHM services items each quarter.
6. Loss
Lost items are charged at replacement cost, less depreciation.
7. Term and ending
The term is one year and renews month to month after that. Either party may end this agreement by written
notice. It ends 60 days after the other party receives the notice. Rent runs to the end date whether or not items
have been returned sooner.
8. Sale or closing
If Facility is sold or closes, this agreement is not assigned to the buyer without WHM's consent, and section 7
applies.
9. Recovery
Facility will give WHM access to collect items for 14 days after the building closes or the agreement ends,
whichever is first.
10. Notices
Notices go to WHM Contracts, 2417 Bemiss Road, Valdosta, and to Facility's Executive Director. The count of
days begins the day after receipt.
Dana Padilla
for WHM, 01/06/2025
Frank Dominguez
for Facility, 01/06/2025

--- page 2 of 2 ---
Schedule A - Equipment and rent
Tag
HCPCS
Item
Serial
Monthly rent
H-01
E0260
Hospital bed, semi-electric, w/ rails & mattress
BD-23836
$95.00
H-02
E0260
Hospital bed, semi-electric, w/ rails & mattress
BD-29086
$95.00
H-03
E0260
Hospital bed, semi-electric, w/ rails & mattress
BD-32788
$95.00
H-04
E0260
Hospital bed, semi-electric, w/ rails & mattress
BD-52701
$95.00
H-05
E1390
Oxygen concentrator, stationary
CN-32871
$85.00
H-06
E1390
Oxygen concentrator, stationary
CN-58725
$85.00
H-07
K0001
Standard wheelchair
WC-38235
$28.00
H-08
K0001
Standard wheelchair
WC-74523
$28.00
H-09
E0630
Patient lift, hydraulic
LF-82601
$62.00
Total
$668.00
```

## PB-0731\_correspondence.pdf

[Open the file](inputs/PB-0731_correspondence.pdf) · PDF, 20 KB

```
--- page 1 of 12 ---
Batch folder PB-0731  -  correspondence
1
Pinebranch Commons Assisted Living
4120 Inner Perimeter Road, Valdosta, Georgia 31602
June 24, 2026
Withlacoochee Home Medical, Inc.
Attn: Contracts, 2417 Bemiss Road, Valdosta, GA 31602
Re: Closing of Pinebranch Commons and end of Facility Equipment Agreement FE-0093
Please take this letter as written notice that Pinebranch Commons will close on Friday, July 31, 2026,
and that we are ending Facility Equipment Agreement FE-0093 as of that date. Residents and families
were given notice today.
We ask that all equipment be removed and all rent stop on July 31. The building will be locked after 5
p.m. that day. I will hold a key until our sale closes on August 14 and can let a driver in with a day's
notice.
I will send a list of where each resident is going.
Sincerely,
Frank Dominguez
Frank Dominguez
Executive Director
RECEIVED  JUN 26 2026  WHM CONTRACTS

--- page 2 of 12 ---
Batch folder PB-0731  -  correspondence
2
From
Frank Dominguez <fdominguez@pinebranchcommons.com>
To
orders@withlacoocheehomemed.com
Sent
Mon 7/20/2026 4:52 PM
Subject
Relocation list, rev 7/20
Attached is the list, as final as it is going to get. Where I put a date under "Family OK'd" I spoke with the
family or the resident myself.
Rm 125 still has nowhere to go. His brother's phone is off. We are working with the county on it and I will
tell you as soon as I know. He sleeps in that bed, so please don't take it out from under him.
I really need the building empty by noon Thursday the 30th. Cleaners come at 1. Anything in a hallway
after that is a problem for me.
Frank

--- page 3 of 12 ---
Batch folder PB-0731  -  correspondence
3
From
Lauren Perry <lperry.lakepark@perryfamilymail.com>
To
orders@withlacoocheehomemed.com
Sent
Sun 7/19/2026 8:13 PM
Subject
Mom's oxygen, acct 204871
I am the daughter and responsible party for A.P. in room 107. She is coming to live with us on Wednesday
the 29th. We are at 5092 Long Pond Drive, Lake Park, GA 31636. Please send the bills to us there too.
She has not used the oxygen in weeks and she hates it. It dries out her nose and the machine keeps her
up. She seems fine without it. I would like you to pick up the concentrator and the tanks before the move
so we don't have to find room for them. I am happy to sign whatever you need.
Her walker is coming with her.
Thank you,
Lauren Perry

--- page 4 of 12 ---
Batch folder PB-0731  -  correspondence
4
Harold Schmidt
1620 Iron Bridge Circle
Valdosta, GA 31606
229-555-0187
July 16, 2026
To Withlacoochee Home Medical,
My mother, G.S., your account 204650, passed away at Pinebranch on Sunday, July 12. You have my
power of attorney on file from last year.
As her POA I am asking you to pick up the hospital bed, the oxygen machine and the wheelchair, and
close the account. Pinebranch wants the room back. The office there told me she has a credit of
$118.40. Please make that check out to me, since I handle her affairs. The lawyer says it will be a few
weeks before anything is opened with the probate court.
Any mail about the account can come to me at the address above.
Thank you,
H. Schmidt

--- page 5 of 12 ---
Batch folder PB-0731  -  correspondence
5
FAX 07/21/2026 09:26 FROM: ALAPAHA HOSPICE 229-555-0115 TO: WHM 229-555-0102 PG 1/1
Alapaha Hospice, Inc. - Notice to Equipment Supplier
Patient
D.M. (your acct 205102)
Hospice election effective
July 17, 2026
Terminal diagnosis
COPD, end stage (J44.9)
Nurse case manager
Carmen Stevens, RN, 229-555-0116
D.M. is moving to her daughter's home, 1127 Massee Post Road, Adel, GA 31620, on Wednesday, July
29. Our own equipment company will set up a bed, concentrator and portable oxygen in Adel on Tuesday,
July 28. It will be tested before she gets there.
She stays at Pinebranch on your equipment until the van leaves at 9 a.m. on the 29th. Please do not
remove anything before then. Our supplier is not bringing a nebulizer. The daughter says they will use the
one she has.
All respiratory equipment and the bed are related to the terminal diagnosis.
Carmen Stevens RN

--- page 6 of 12 ---
Batch folder PB-0731  -  correspondence
6
FAX 07/09/2026 14:40 SUWANNEE RIVER HOSPICE CARE INTAKE 229-555-0128 P. 01
Suwannee River Hospice Care - DME Order
Patient
L.J. (WHM acct 205466)
Election effective
07/08/2026
Terminal diagnosis
C25.9 Malignant neoplasm of pancreas
Order
Continue semi-electric hospital bed and stationary concentrator, 2 LPM. Equipment presently
in place may be used.
Not related
G47.33 Obstructive sleep apnea. CPAP is not part of the hospice plan of care and is
unrelated to the terminal diagnosis.
Bill to
Suwannee River Hospice Care, HSP-014
Location
Moves 07/28/2026 from Pinebranch to Brooks Landing Assisted Living, 800 E Screven St,
Apt 14, Quitman, GA 31643. Needs bed and O2 there the same day.
Ordering clinician
Hospice medical director, signature on file. NPI 1285601944

--- page 7 of 12 ---
Batch folder PB-0731  -  correspondence
7
From
Elijah Larson <elarson@southgalumberco.com>
To
orders@withlacoocheehomemed.com
Sent
Tue 7/21/2026 12:07 PM
Subject
H.L. rm 115, bed and wheelchair
This is about my uncle H.L., acct 205588. I told Frank Wednesday the 29th for the move to my house at
2208 Glynndale Drive, 31602. I have the whole week off and his ride is me, so Thursday or Friday would
be just as good.
We have been paying $220 a month since October 2024. By my math that is more than $4,800 and I could
have bought the things. Pinebranch tells me that after a year they belong to the patient anyway. So please
move them, and stop the autopay.
He does need both, so don't leave us without them.
Elijah Larson

--- page 8 of 12 ---
Batch folder PB-0731  -  correspondence
8
Lowndes Internal Medicine Associates
1804 N. Forrest Street, Suite C, Valdosta, GA 31602 Tel 229-555-0140 Fax 229-555-0141
Standard Written Order - Durable Medical Equipment
Patient
E.R. (WHM acct 203415)
Order date
07/15/2026
Items
1 stationary oxygen concentrator (E1390)
1 portable gaseous oxygen system with contents (E0431)
2 LPM by nasal cannula, continuous
Diagnosis
J96.11 Chronic respiratory failure with hypoxia
Length of need
99 (lifetime)
Notes
Replaces present equipment. Patient seen 07/15/2026, continues to use and benefit.
Practitioner
Jonathan Mendez, MD NPI 1740385217
Jonathan Mendez MD
Signed 07/15/2026

--- page 9 of 12 ---
Batch folder PB-0731  -  correspondence
9
Lowndes Internal Medicine Associates
1804 N. Forrest Street, Suite C, Valdosta, GA 31602 Tel 229-555-0140 Fax 229-555-0141
Standard Written Order - Durable Medical Equipment
Patient
N.W. (WHM acct 205721)
Order date
07/16/2026
Items
1 semi-electric hospital bed with side rails and mattress (E0260)
Diagnosis
I50.32 Chronic diastolic heart failure; M54.50
Length of need
99 (lifetime)
Notes
Needs head elevated more than 30 degrees most of the time, and frequent changes of position.
Seen 07/13/2026.
Practitioner
Jonathan Mendez, MD NPI 1740385217
Jonathan Mendez MD
Signed 07/16/2026

--- page 10 of 12 ---
Batch folder PB-0731  -  correspondence
10
FAX 07/21/26 16:18 CAT CREEK HEALTH & REHABILITATION ADMISSIONS 229-555-0161
Notice of Planned Admission
Resident
WHM acct
Admit date
Type of stay
Equipment and oxygen
C.D.
205310
Mon 07/27/2026, 10 AM
Long-term care
Nebulizer supplied by us. May bring own
CPAP if it belongs to her.
S.F.
205377
Thu 07/30/2026, 2 PM
Long-term care
Oxygen 2 LPM during sleep, supplied by us,
ready on arrival.
3850 Cat Creek Road, Valdosta, GA 31605. Both are permanent placements. Please change their records
with you.
FAX 07/22/26 08:02 SKIPPER BRIDGE NURSING CENTER 229-555-0173
Resident Status Notice to Outside Supplier
Resident
WHM acct
Admit date
Type of stay
Plan
V.A.
205240
07/14/2026 from
hospital
Medicare skilled rehab,
short stay after hip
fracture
Going home with daughter. Expected
discharge Wed 08/12/2026. Will need
hospital bed and wheelchair at home.
P.N.
204407
Tue 07/28/2026, 10
AM
Long-term care,
permanent
Bed and oxygen (2 LPM cont.)
supplied by us, ready on arrival. May
bring own wheelchair.
4402 Skipper Bridge Road, Valdosta, GA 31605

--- page 11 of 12 ---
Batch folder PB-0731  -  correspondence
11
From
Customer portal, message export
To
orders@withlacoocheehomemed.com
Sent
Wed 7/22/2026 7:30 AM
Subject
Open portal messages, FAC-0093
Export of unanswered portal messages. Senders were verified at login as the responsible party on file.
Acct
Received
Message
204118
07/18 10:22
Dad moves in with us in Greenville on the 30th. You can come get the oxygen machine and
portable that morning. I figure we'll find an oxygen company up here once he is settled. He
wears it all the time so I will need to do it that week. The wheelchair fits in my truck.
203415
07/19 15:40
Dr. Mendez said he would write for a new oxygen machine for Mom because hers is so old
and loud. If she is entitled to a new one we would like it. Would be nice to have it waiting at
Cypress Gate. Monday or Tuesday both work for us, I'm driving her myself.
204233
07/20 09:05
We leave Tuesday the 28th at 10. Miami Valley Respiratory in Dayton is setting up Mom's
oxygen at my house at 6 that evening and they have her prescription and test results. They
already shipped her a portable concentrator for the drive, it came Friday and works. So you
can have yours when we go.
205721
07/20 18:31
My grandmother N.W. comes to me on the 29th, 4715 Planters Crossing, Valdosta 31605.
Same phone as you have. Can you tell me what the bed will cost us each month and for how
long? Medicare is all she has.
205240
07/21 11:15
Mother is in rehab at Skipper Bridge and they say about August 12. She is coming to us, not
back to Pinebranch: 118 Nelson Street, Hahira 31632. Please don't lose her bed! You can
start sending her mail here now.
204902
07/21 17:48
Picking Mom up Thursday the 30th around 11. I can put the feeding pump, pole and
wheelchair in my van so nobody has to come out. Frank says they're hers. She feeds
overnight so the pump has to work that night. Formula already comes to us in Nashville.
204988
07/22 06:58
Frank has us down for Wed the 29th at 1 PM. Will the therapist be there to set the breathing
machine? He can't sleep without it.

--- page 12 of 12 ---
Batch folder PB-0731  -  correspondence
12
From
Kathryn Reynolds <kreynolds@azaleacitymail.com>
To
orders@withlacoocheehomemed.com
Sent
Tue 7/21/2026 6:20 PM
Subject
Wheelchair for T.Q., acct 205690
My mother T.Q. moves from Pinebranch room 119 to my place on Thursday, July 30: 915 East Moore
Street, Unit B, Valdosta 31601.
She has been using one of the building's wheelchairs and is used to it. She only needs one for outings until
her knee is better, I would say two months. There is no insurance, I will pay by card. Please send me the
paperwork with the price and what I owe the first day. Bills to my address.
Kathryn Reynolds
```

## Pinebranch\_relocation\_list\_rev0720.xlsx

[Open the file](inputs/Pinebranch_relocation_list_rev0720.xlsx) · Excel workbook, 8 KB

**Sheet: Residents**

| PINEBRANCH COMMONS ASSISTED LIVING - RESIDENT RELOCATION LIST |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4120 Inner Perimeter Rd, Valdosta GA 31602     Prepared by F. Dominguez     rev. 7/20/26     For: Withlacoochee Home Medical |   |   |   |   |   |   |   |   |   |   |   |
| Initials only, per our privacy officer. All transport is booked unless the notes say otherwise. |   |   |   |   |   |   |   |   |   |   |   |
| Rm | Init. | WHM acct # | Move date | Going to | Street | City / ZIP | Kind of place | Equipment per our staff | What we need WHM to do | Family OK'd (date) | Notes |
| 101 | W.T. | 204118 | 2026-07-30 | Son's home | 27 Harbor Oak Court | Greenville SC 29607 | Family | O2 concentrator, O2 portable, wheelchair | PICK UP ALL Thurs AM. Family getting new oxygen in SC. | 6/30 |   |
| 102 | M.K. | 204233 | 2026-07-28 | Daughter's home | 4418 Ridgeleigh Rd | Kettering, OH 45429 | Family | concentrator, portable, CPAP | Pick up all | 7/2 | leaves 10 AM, daughter driving |
| 103 | R.V. | 204988 | 2026-07-29 | Home w/ spouse | 611 Jones St | Ray City GA 31645 | Family | breathing machine (vent type) at night | Move with him | 7/6 | has spouse at home |
| 104 | B.H. | 203977 | 2026-07-28 | Hahira Pines PCH | 205 W. Stanfill St, Rm 6 | Hahira GA 31632 | PCH | hosp. bed, wheelchair | Bed is his now per resident (over a year). Just move both. | 6/29 | leaves 1 PM |
| 105 | C.D. | 205310 | 2026-07-27 | Cat Creek Health &amp; Rehab | 3850 Cat Creek Rd | Valdosta 31605 | Nursing home, long term | CPAP, nebulizer | PICK UP BOTH, nursing home has their own | 7/8 |   |
| 107 | A.P. | 204871 | 2026-07-29 | Daughter's | 5092 Long Pond Dr | Lake Park GA 31605 | Family | O2 concentrator + portable, walker | Does not use O2. PICK UP. Walker goes w/ her. | 7/1 |   |
| 108 | G.S. | 204650 | n/a | - |   |   |   | hosp. bed, concentrator; wheelchair in activity closet | DECEASED 7/12. Pick up all ASAP, need the room | n/a | see son |
| 109 | J.B. | 205519 | 2026-07-31 | Daughter's home | 309 N Hutchinson Ave | Adel GA 31620 | Family | hosp. bed, lift, commode | Move all | 7/10 | leaves Fri 9 AM, last one out |
| 110 | D.M. | 205102 | 2026-07-29 | Daughter's home | 1127 Massee Post Rd | Adel 31620 | Family / hospice | hosp. bed, concentrator, portable, neb | Hospice now. Move all to daughter | 7/18 | leaves 9 AM |
| 111 | L.J. | 205466 | 2026-07-28 | Brooks Landing Assisted Living | 800 E Screven St, Apt 14 | Quitman GA 31643 | ALC / hospice | hosp. bed, concentrator, CPAP | Hospice now. Pick up all? (hospice supplies) | 7/9 | leaves 11 AM |
| 112 | F.B. | 204902 | 2026-07-30 | Daughter's | 77 Tifton Hwy | Nashville GA 31639 | Family | feeding pump + pole, wheelchair | All hers (since early last year). Daughter taking in her van | 7/6 |   |
| 114 | E.R. | 203415 | 2026-07-28 | Cypress Gate Assisted Living | 2960 N. Oak Street Ext., Apt 212 | Valdosta 31605 | ALC | concentrator, portable tanks | Move | 7/3 | Apt ready from 7/27. Transport NOT booked |
| 115 | H.L. | 205588 | 2026-07-29 | Nephew's home | 2208 Glynndale Dr | Valdosta 31602 | Family | hosp. bed, wheelchair | Resident owns both. Nephew wants them moved. | 7/7 |   |
| 116 | N.W. | 205721 | 2026-07-29 | Granddaughter's | 4715 Planters Crossing | Valdosta 31605 | Family | hosp. bed (ours, #H-02) | Dr wrote order for a bed at home. Could she just keep this one? | 7/6 |   |
| 118 | O.C. | 205733 | 2026-07-30 | Banks Lake Personal Care | 38 Lakeview Cir, Rm 3 | Lakeland GA 31635 | PCH | concentrator (#H-05) | Send concentrator w/ her. Uses most nights now, some days | 7/8 | new place asked about her O2 paperwork |
| 119 | T.Q. | 205690 | 2026-07-30 | Daughter's | 915 E. Moore St, Unit B | Valdosta 31601 | Family | wheelchair (ours, #H-07) | Daughter asked to keep it a couple months | 7/10 |   |
| 120 | V.A. | 205240 | 7/14 | Skipper Bridge Nursing Ctr (rehab) |   |   |   | hosp. bed, wheelchair | Went out to hospital 7/9, now in nursing home. PICK UP ALL, room is cleared |   | not coming back here |
| 121 | P.N. | 204407 | 2026-07-28 | Skipper Bridge Nursing Center | 4402 Skipper Bridge Rd | Valdosta 31605 | Nursing home, long term | hosp. bed, concentrator, wheelchair | PICK UP ALL | 7/7 | leaves 10 AM |
| 123A | S.F. | 205377 | 2026-07-30 | Cat Creek Health &amp; Rehab | 3850 Cat Creek Rd | Valdosta 31605 | Nursing home, long term | concentrator | Pick up, his only | 7/8 | leaves 2 PM, spouse in 123B |
| 123B | I.F. | 205378 | 2026-07-30 | Hahira Pines PCH | 205 W. Stanfill St, Rm 9 | Hahira GA 31632 | PCH | concentrator, portable | Move with her | 7/8 | leaves 2 PM |
| 125 | J.G. | 205602 | TBD | TBD |   |   |   | hosp. bed | TBD |   | No destination yet. Brother not returning calls. County is helping us look. |
| House equipment (ours from WHM, 9 pcs): 4 beds, 2 concentrators, 2 wheelchairs, 1 lift. Pick up everything. |   |   |   |   |   |   |   |   |   |   |   |
| Rooms not listed have no WHM equipment in them. |   |   |   |   |   |   |   |   |   |   |   |
| Need the whole building clear by NOON THURSDAY 7/30.   F.D. |   |   |   |   |   |   |   |   |   |   |   |

## WHM\_account\_extract\_FAC0093.xlsx

[Open the file](inputs/WHM_account_extract_FAC0093.xlsx) · Excel workbook, 13 KB

**Sheet: Accounts**

| WHM ACCOUNT EXTRACT - SERVICE LOCATION = PINEBRANCH COMMONS (FAC-0093)   Run 07/22/2026 07:14   Patient names suppressed on batch extracts (PR-04); system fills name from account number at load |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Acct | Init | Unit | Service address | Primary payer | Secondary | Part B ded. 2026 met | Responsible party (RP) | Bill-to address | RP phone | Acct status |
| 203415 | E.R. | 114 | 4120 Inner Perimeter Rd, 114, Valdosta, GA 31602 | Medicare Part B | none | Y | Daughter | Same as service | 229-555-0147 | ACTIVE |
| 203977 | B.H. | 104 | 4120 Inner Perimeter Rd, 104, Valdosta, GA 31602 | Medicare Part B | none | Y | Self | Same as service | 229-555-0171 | ACTIVE |
| 204118 | W.T. | 101 | 4120 Inner Perimeter Rd, 101, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan G) | Y | Son | 27 Harbor Oak Ct, Greenville, SC 29607 | 864-555-0142 | ACTIVE |
| 204233 | M.K. | 102 | 4120 Inner Perimeter Rd, 102, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan N) | Y | Daughter | Same as service | 937-555-0118 | ACTIVE |
| 204407 | P.N. | 121 | 4120 Inner Perimeter Rd, 121, Valdosta, GA 31602 | Medicare Part B | GA Medicaid (pending) | Y | Son | Same as service | 229-555-0168 | ACTIVE |
| 204650 | G.S. | 108 | 4120 Inner Perimeter Rd, 108, Valdosta, GA 31602 | Medicare Part B | none | Y | Son - Harold Schmidt (POA on file 02/2025) | Same as service | 229-555-0187 | ACTIVE |
| 204871 | A.P. | 107 | 4120 Inner Perimeter Rd, 107, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan G) | Y | Daughter - Lauren Perry | Same as service | 229-555-0163 | ACTIVE |
| 204902 | F.B. | 112 | 4120 Inner Perimeter Rd, 112, Valdosta, GA 31602 | Medicare Part B | none | Y | Daughter | Same as service | 229-555-0195 | ACTIVE |
| 204988 | R.V. | 103 | 4120 Inner Perimeter Rd, 103, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan G) | Y | Spouse | Same as service | 229-555-0126 | ACTIVE |
| 205102 | D.M. | 110 | 4120 Inner Perimeter Rd, 110, Valdosta, GA 31602 | Medicare Part B | none | Y | Daughter | Same as service | 229-555-0158 | ACTIVE |
| 205240 | V.A. | 120 | 4120 Inner Perimeter Rd, 120, Valdosta, GA 31602 | Medicare Part B | none | Y | Daughter | Same as service | 229-555-0153 | ACTIVE |
| 205310 | C.D. | 105 | 4120 Inner Perimeter Rd, 105, Valdosta, GA 31602 | Medicare Part B | none | Y | Niece | PO Box 1188, Valdosta, GA 31603 | 229-555-0109 | ACTIVE |
| 205377 | S.F. | 123A | 4120 Inner Perimeter Rd, 123A, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan F) | Y | Daughter | Same as service | 229-555-0139 | ACTIVE |
| 205378 | I.F. | 123B | 4120 Inner Perimeter Rd, 123B, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan F) | Y | Daughter | Same as service | 229-555-0139 | ACTIVE |
| 205466 | L.J. | 111 | 4120 Inner Perimeter Rd, 111, Valdosta, GA 31602 | Medicare Part B | Medigap (Plan G) | Y | Son | 1406 Williams St, Valdosta, GA 31601 | 229-555-0122 | ACTIVE |
| 205519 | J.B. | 109 | 4120 Inner Perimeter Rd, 109, Valdosta, GA 31602 | Medicare Part B | none | Y | Daughter | Same as service | 229-555-0134 | ACTIVE |
| 205588 | H.L. | 115 | 4120 Inner Perimeter Rd, 115, Valdosta, GA 31602 | Private pay | none | n/a | Nephew - Elijah Larson | Same as service | 229-555-0130 | ACTIVE |
| 205602 | J.G. | 125 | 4120 Inner Perimeter Rd, 125, Valdosta, GA 31602 | Medicare Part B | none | Y | Brother (no current phone) | Same as service | - | ACTIVE |
| 205690 | T.Q. | 119 | 4120 Inner Perimeter Rd, 119, Valdosta, GA 31602 | Private pay | none | n/a | Daughter - Kathryn Reynolds | Same as service | 229-555-0184 | PROSPECT |
| 205721 | N.W. | 116 | 4120 Inner Perimeter Rd, 116, Valdosta, GA 31602 | Medicare Part B | none | Y | Granddaughter | Same as service | 229-555-0176 | PROSPECT |
| 205733 | O.C. | 118 | 4120 Inner Perimeter Rd, 118, Valdosta, GA 31602 | Medicare Part B | none | Y | Self | Same as service | 229-555-0111 | PROSPECT |

**Sheet: Equipment**

| Acct | HCPCS | Description | Serial | WHM start date | Asset class | Location on file | Prescriber NPI |
|---|---|---|---|---|---|---|---|
| 203415 | E1390 | Oxygen concentrator, stationary | CN-22742 | 2021-07-19 | RENTAL | FAC-0093 / 114 | 1740385217 |
| 203415 | E0431 | Portable gaseous oxygen system | PO-52732 | 2021-07-19 | RENTAL | FAC-0093 / 114 | 1740385217 |
| 203977 | K0001 | Standard wheelchair | WC-31369 | 2025-01-20 | RENTAL | FAC-0093 / 104 | 1992780436 |
| 203977 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-54517 | 2025-06-28 | RENTAL | FAC-0093 / 104 | 1992780436 |
| 204118 | E1390 | Oxygen concentrator, stationary | CN-62434 | 2023-02-14 | RENTAL | FAC-0093 / 101 | 1992780436 |
| 204118 | E0431 | Portable gaseous oxygen system | PO-86645 | 2023-02-14 | RENTAL | FAC-0093 / 101 | 1992780436 |
| 204118 | K0001 | Standard wheelchair | WC-21111 | 2024-06-14 | RENTAL | FAC-0093 / 101 | 1992780436 |
| 204233 | E1390 | Oxygen concentrator, stationary | CN-54725 | 2024-09-10 | RENTAL | FAC-0093 / 102 | 1992780436 |
| 204233 | E0431 | Portable gaseous oxygen system | PO-40288 | 2024-09-10 | RENTAL | FAC-0093 / 102 | 1992780436 |
| 204233 | E0601 | CPAP device | PA-46118 | 2025-02-10 | RENTAL | FAC-0093 / 102 | 1992780436 |
| 204407 | E1390 | Oxygen concentrator, stationary | CN-59046 | 2024-02-08 | RENTAL | FAC-0093 / 121 | 1992780436 |
| 204407 | K0001 | Standard wheelchair | WC-22284 | 2024-12-08 | RENTAL | FAC-0093 / 121 | 1992780436 |
| 204407 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-66496 | 2025-12-08 | RENTAL | FAC-0093 / 121 | 1992780436 |
| 204650 | E1390 | Oxygen concentrator, stationary | CN-67929 | 2025-01-03 | RENTAL | FAC-0093 / 108 | 1992780436 |
| 204650 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-89039 | 2025-05-22 | RENTAL | FAC-0093 / 108 | 1992780436 |
| 204650 | K0001 | Standard wheelchair | WC-79914 | 2026-01-20 | RENTAL | FAC-0093 / 108 | 1992780436 |
| 204871 | E0143 | Walker, folding, wheeled | WK-23170 | 2025-10-02 | SALE | FAC-0093 / 107 | 1992780436 |
| 204871 | E1390 | Oxygen concentrator, stationary | CN-45402 | 2025-12-16 | RENTAL | FAC-0093 / 107 | 1992780436 |
| 204871 | E0431 | Portable gaseous oxygen system | PO-86159 | 2025-12-16 | RENTAL | FAC-0093 / 107 | 1992780436 |
| 204902 | B9002 | Enteral feeding pump | EP-77283 | 2025-03-05 | RENTAL | FAC-0093 / 112 | 1992780436 |
| 204902 | K0001 | Standard wheelchair | WC-78447 | 2025-03-05 | RENTAL | FAC-0093 / 112 | 1992780436 |
| 204902 | E0776 | IV pole | IV-32763 | 2025-03-05 | SALE | FAC-0093 / 112 | 1992780436 |
| 204988 | E0466 | Home ventilator, non-invasive interface | NV-46147 | 2024-12-17 | RENTAL | FAC-0093 / 103 | 1992780436 |
| 205102 | E0570 | Nebulizer with compressor | NB-70919 | 2025-03-21 | RENTAL | FAC-0093 / 110 | 1992780436 |
| 205102 | E1390 | Oxygen concentrator, stationary | CN-24832 | 2025-06-21 | RENTAL | FAC-0093 / 110 | 1992780436 |
| 205102 | E0431 | Portable gaseous oxygen system | PO-65570 | 2025-06-21 | RENTAL | FAC-0093 / 110 | 1992780436 |
| 205102 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-23970 | 2025-11-21 | RENTAL | FAC-0093 / 110 | 1992780436 |
| 205240 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-52320 | 2026-03-02 | RENTAL | FAC-0093 / 120 | 1992780436 |
| 205240 | K0001 | Standard wheelchair | WC-87083 | 2026-03-02 | RENTAL | FAC-0093 / 120 | 1992780436 |
| 205310 | E0601 | CPAP device | PA-87139 | 2025-11-05 | RENTAL | FAC-0093 / 105 | 1992780436 |
| 205310 | E0570 | Nebulizer with compressor | NB-27174 | 2026-03-09 | RENTAL | FAC-0093 / 105 | 1992780436 |
| 205377 | E1390 | Oxygen concentrator, stationary | CN-52933 | 2025-08-25 | RENTAL | FAC-0093 / 123A | 1740385217 |
| 205378 | E1390 | Oxygen concentrator, stationary | CN-66016 | 2025-10-13 | RENTAL | FAC-0093 / 123B | 1992780436 |
| 205378 | E0431 | Portable gaseous oxygen system | PO-47311 | 2025-10-13 | RENTAL | FAC-0093 / 123B | 1992780436 |
| 205466 | E0601 | CPAP device | PA-62112 | 2026-01-11 | RENTAL | FAC-0093 / 111 | 1992780436 |
| 205466 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-44876 | 2026-02-11 | RENTAL | FAC-0093 / 111 | 1992780436 |
| 205466 | E1390 | Oxygen concentrator, stationary | CN-39494 | 2026-06-11 | RENTAL | FAC-0093 / 111 | 1992780436 |
| 205519 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-37048 | 2026-04-24 | RENTAL | FAC-0093 / 109 | 1992780436 |
| 205519 | E0630 | Patient lift, hydraulic | LF-65786 | 2026-04-24 | RENTAL | FAC-0093 / 109 | 1992780436 |
| 205519 | E0163 | Commode chair, fixed arms | CM-41862 | 2026-04-24 | SALE | FAC-0093 / 109 | 1992780436 |
| 205588 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-39360 | 2024-10-01 | RENTAL | FAC-0093 / 115 | - |
| 205588 | K0001 | Standard wheelchair | WC-40444 | 2024-10-01 | RENTAL | FAC-0093 / 115 | - |
| 205602 | E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-71478 | 2026-01-15 | RENTAL | FAC-0093 / 125 | 1740385217 |

**Sheet: Notes**

| Acct | Date | Note |
|---|---|---|
| 203415 | 07/19/2021 | O2 set up at residence. Home safety check done. RX on file 2 LPM cont. |
| 203415 | 08/14/2023 | Address chg to Pinebranch. Equipment relocated, same units. |
| 203415 | 06/11/2026 | Dtr called, machine loud, filter replaced. Asked about a newer one. |
| 203977 | 01/20/2025 | Wheelchair delivered to rm 104. |
| 203977 | 09/18/2025 | Facility reports pt to hospital then SNF. Equipment left in room, billing paused. |
| 203977 | 11/14/2025 | Pt back in rm 104. Billing resumed, same equipment, no new order needed. |
| 204118 | 02/14/2023 | O2 set up. 2 LPM cont. Home safety check done. |
| 204118 | 01/20/2026 | Contents only from next cycle per Billing. |
| 204118 | 07/20/2026 | Son called re: Thurs pickup. Told him order would come from CS. |
| 204233 | 09/10/2024 | O2 set up. 2 LPM w/ exertion and sleep. |
| 204233 | 05/20/2025 | PAP claim denied for modifier, rebilled. |
| 204407 | 02/08/2024 | O2 set up 2 LPM cont. Wheelchair added 12/08. |
| 204407 | 03/13/2026 | Bed claim denied for missing NPI, rebilled, paid. |
| 204650 | 02/11/2025 | POA document scanned - son H. Schmidt. |
| 204650 | 07/13/2026 | Facility reports pt deceased 07/12/2026. Family will write. Credit bal. \$118.40 (coins. overpaid). |
| 204871 | 12/16/2025 | O2 set up after hospital stay. RX 2 LPM cont., length of need 99. |
| 204871 | 05/19/2026 | Tech visit: concentrator hours low, 212 hrs since Dec. Pt says it dries her nose out. Humidifier left. |
| 204902 | 03/05/2025 | Pump, pole and wheelchair set up same day. Dtr trained on pump. |
| 204902 | 06/09/2026 | Pump alarm, unit checked, OK. No billing this month per Billing. |
| 204988 | 12/17/2024 | NIV set up by RT, nocturnal. RT visits q 90 days. |
| 205102 | 03/21/2025 | Nebulizer delivered. |
| 205102 | 06/21/2025 | O2 set up, 3 LPM cont. Dx J44.9 |
| 205102 | 07/20/2026 | Facility says pt on hospice. No paperwork at the branch yet. |
| 205240 | 07/09/2026 | Facility reports pt to hospital. |
| 205310 | 11/05/2025 | PAP transferred in from prior supplier in Tifton (closed). Their ledger rec'd: DOS 02/05/25 through 10/05/25 paid. |
| 205310 | 03/09/2026 | Nebulizer delivered. |
| 205377 | 08/25/2025 | O2 set up, 2 LPM sleep. |
| 205378 | 10/13/2025 | O2 set up, 2 LPM cont. Same model as spouse, set side by side. |
| 205378 | 06/24/2026 | Filter service both units 123A/B, units moved to clean behind beds. |
| 205466 | 06/11/2026 | O2 set up 2 LPM cont. |
| 205466 | 07/09/2026 | Hospice admission notice rec'd by fax, routed to batch folder. |
| 205519 | 04/24/2026 | Bed, lift, commode delivered. |
| 205588 | 10/01/2024 | Private rental, bed and wheelchair. Agreement PP-2231 signed by nephew. Monthly autopay. |
| 205602 | 01/15/2026 | Bed delivered. |
| 205602 | 07/15/2026 | Called brother x2, number not in service. |
| 205690 | 07/14/2026 | Dtr inquiry: short-term wheelchair, no insurance, wants to pay cash/card. |
| 205721 | 07/16/2026 | Bed order rec'd from Dr. Mendez office. Prospect acct opened. |
| 205733 | 07/17/2026 | Prospect acct opened by sweep tech so the room could be logged. No referral, no RX on file. |

## WHM\_rate\_sheet\_2026.pdf

[Open the file](inputs/WHM_rate_sheet_2026.pdf) · PDF, 3 KB

```
WHM Rate Sheet 2026
Valdosta branch. Effective January 1, 2026. Billing, P. Morales.
Medicare Part B
Monthly allowable for the first rental month. WHM accepts assignment on all rentals. Patient share is the
Part B coinsurance on the allowable, less any supplement.
HCPCS
Item
First-month allowable
E0260
Hospital bed, semi-electric, w/ rails & mattress
$112.40
K0001
Standard wheelchair
$41.60
E0601
CPAP device
$46.20
E0570
Nebulizer with compressor
$10.80
E1390
Oxygen concentrator, stationary
$128.50
E0431
Portable gaseous oxygen system
$19.30
E0443
Portable oxygen contents, gaseous, 1 mo
$58.75
E0466
Home ventilator, non-invasive interface
$975.00
B9002
Enteral feeding pump
$104.20
E0630
Patient lift, hydraulic
$88.60
Private pay
HCPCS
Item
Per month
Refundable
deposit
E0260
Hospital bed, semi-electric, w/ rails & mattress
$165.00
$200.00
K0001
Standard wheelchair
$55.00
$75.00
E0630
Patient lift, hydraulic
$95.00
$150.00
E1390
Not rented without a prescription
$190.00
$250.00
First month and deposit are due at signing. One-month minimum.
Other charges
Charge
Amount
Applies to
Delivery and set-up
$35.00 per trip
Where the payer allows it
Relocation
$35.00 per trip
Where the payer allows it
Pickup at end of rental
No charge
All
System adds sales tax where it applies. Do not enter tax on CS-20.
```

## billing\_ledger\_FAC0093.csv

[Open the file](inputs/billing_ledger_FAC0093.csv) · CSV table, 49 KB

| claim\_no | acct | payer | hcpcs | modifiers | dos\_from | dos\_thru | units | allowed | status | post\_date |
|---|---|---|---|---|---|---|---|---|---|---|
| C418819 | 203415 | MEDICARE B | E1390 | RR | 07/19/2021 | 08/18/2021 | 1 | 115.65 | PAID | 07/21/2021 |
| C418821 | 203415 | MEDICARE B | E0431 | RR | 07/19/2021 | 08/18/2021 | 1 | 17.37 | PAID | 07/23/2021 |
| C418834 | 203415 | MEDICARE B | E1390 | RR | 08/19/2021 | 09/18/2021 | 1 | 115.65 | PAID | 08/20/2021 |
| C418846 | 203415 | MEDICARE B | E0431 | RR | 08/19/2021 | 09/18/2021 | 1 | 17.37 | PAID | 08/22/2021 |
| C418863 | 203415 | MEDICARE B | E0431 | RR | 09/19/2021 | 10/18/2021 | 1 | 17.37 | PAID | 09/21/2021 |
| C418883 | 203415 | MEDICARE B | E1390 | RR | 09/19/2021 | 10/18/2021 | 1 | 115.65 | PAID | 09/22/2021 |
| C418917 | 203415 | MEDICARE B | E0431 | RR | 10/19/2021 | 11/18/2021 | 1 | 17.37 | PAID | 10/20/2021 |
| C418941 | 203415 | MEDICARE B | E1390 | RR | 10/19/2021 | 11/18/2021 | 1 | 115.65 | PAID | 10/23/2021 |
| C418975 | 203415 | MEDICARE B | E0431 | RR | 11/19/2021 | 12/18/2021 | 1 | 17.37 | PAID | 11/20/2021 |
| C418986 | 203415 | MEDICARE B | E1390 | RR | 11/19/2021 | 12/18/2021 | 1 | 115.65 | PAID | 11/23/2021 |
| C419023 | 203415 | MEDICARE B | E1390 | RR | 12/19/2021 | 01/18/2022 | 1 | 115.65 | PAID | 12/22/2021 |
| C419028 | 203415 | MEDICARE B | E0431 | RR | 12/19/2021 | 01/18/2022 | 1 | 17.37 | PAID | 12/23/2021 |
| C419052 | 203415 | MEDICARE B | E0431 | RR | 01/19/2022 | 02/18/2022 | 1 | 17.95 | PAID | 01/22/2022 |
| C419082 | 203415 | MEDICARE B | E1390 | RR | 01/19/2022 | 02/18/2022 | 1 | 119.51 | PAID | 01/23/2022 |
| C419088 | 203415 | MEDICARE B | E0431 | RR | 02/19/2022 | 03/18/2022 | 1 | 17.95 | PAID | 02/20/2022 |
| C419100 | 203415 | MEDICARE B | E1390 | RR | 02/19/2022 | 03/18/2022 | 1 | 119.51 | PAID | 02/22/2022 |
| C419105 | 203415 | MEDICARE B | E0431 | RR | 03/19/2022 | 04/18/2022 | 1 | 17.95 | PAID | 03/21/2022 |
| C419120 | 203415 | MEDICARE B | E1390 | RR | 03/19/2022 | 04/18/2022 | 1 | 119.51 | PAID | 03/22/2022 |
| C419156 | 203415 | MEDICARE B | E0431 | RR | 04/19/2022 | 05/18/2022 | 1 | 17.95 | PAID | 04/21/2022 |
| C419174 | 203415 | MEDICARE B | E1390 | RR | 04/19/2022 | 05/18/2022 | 1 | 119.51 | PAID | 04/23/2022 |
| C419176 | 203415 | MEDICARE B | E1390 | RR | 05/19/2022 | 06/18/2022 | 1 | 119.51 | PAID | 05/21/2022 |
| C419187 | 203415 | MEDICARE B | E0431 | RR | 05/19/2022 | 06/18/2022 | 1 | 17.95 | PAID | 05/23/2022 |
| C419209 | 203415 | MEDICARE B | E0431 | RR | 06/19/2022 | 07/18/2022 | 1 | 17.95 | PAID | 06/22/2022 |
| C419245 | 203415 | MEDICARE B | E1390 | RR | 06/19/2022 | 07/18/2022 | 1 | 119.51 | PAID | 06/22/2022 |
| C419279 | 203415 | MEDICARE B | E1390 | RR | 07/19/2022 | 08/18/2022 | 1 | 119.51 | PAID | 07/21/2022 |
| C419282 | 203415 | MEDICARE B | E0431 | RR | 07/19/2022 | 08/18/2022 | 1 | 17.95 | PAID | 07/23/2022 |
| C419316 | 203415 | MEDICARE B | E0431 | RR | 08/19/2022 | 09/18/2022 | 1 | 17.95 | PAID | 08/21/2022 |
| C419331 | 203415 | MEDICARE B | E1390 | RR | 08/19/2022 | 09/18/2022 | 1 | 119.51 | PAID | 08/23/2022 |
| C419353 | 203415 | MEDICARE B | E0431 | RR | 09/19/2022 | 10/18/2022 | 1 | 17.95 | PAID | 09/20/2022 |
| C419375 | 203415 | MEDICARE B | E1390 | RR | 09/19/2022 | 10/18/2022 | 1 | 119.51 | PAID | 09/21/2022 |
| C419378 | 203415 | MEDICARE B | E0431 | RR | 10/19/2022 | 11/18/2022 | 1 | 17.95 | PAID | 10/20/2022 |
| C419390 | 203415 | MEDICARE B | E1390 | RR | 10/19/2022 | 11/18/2022 | 1 | 119.51 | PAID | 10/23/2022 |
| C419409 | 203415 | MEDICARE B | E0431 | RR | 11/19/2022 | 12/18/2022 | 1 | 17.95 | PAID | 11/21/2022 |
| C419417 | 203415 | MEDICARE B | E1390 | RR | 11/19/2022 | 12/18/2022 | 1 | 119.51 | PAID | 11/21/2022 |
| C419450 | 203415 | MEDICARE B | E0431 | RR | 12/19/2022 | 01/18/2023 | 1 | 17.95 | PAID | 12/20/2022 |
| C419462 | 203415 | MEDICARE B | E1390 | RR | 12/19/2022 | 01/18/2023 | 1 | 119.51 | PAID | 12/22/2022 |
| C419489 | 203415 | MEDICARE B | E1390 | RR | 01/19/2023 | 02/18/2023 | 1 | 122.72 | PAID | 01/20/2023 |
| C419495 | 203415 | MEDICARE B | E0431 | RR | 01/19/2023 | 02/18/2023 | 1 | 18.43 | PAID | 01/21/2023 |
| C419532 | 204118 | MEDICARE B | E0431 | RR | 02/14/2023 | 03/13/2023 | 1 | 18.43 | PAID | 02/17/2023 |
| C419540 | 204118 | MEDICARE B | E1390 | RR | 02/14/2023 | 03/13/2023 | 1 | 122.72 | PAID | 02/17/2023 |
| C419551 | 203415 | MEDICARE B | E0431 | RR | 02/19/2023 | 03/18/2023 | 1 | 18.43 | PAID | 02/21/2023 |
| C419554 | 203415 | MEDICARE B | E1390 | RR | 02/19/2023 | 03/18/2023 | 1 | 122.72 | DENIED | 02/23/2023 |
| C419571 | 204118 | MEDICARE B | E0431 | RR | 03/14/2023 | 04/13/2023 | 1 | 18.43 | PAID | 03/15/2023 |
| C419581 | 204118 | MEDICARE B | E1390 | RR | 03/14/2023 | 04/13/2023 | 1 | 122.72 | PAID | 03/17/2023 |
| C419615 | 203415 | MEDICARE B | E0431 | RR | 03/19/2023 | 04/18/2023 | 1 | 18.43 | PAID | 03/21/2023 |
| C419634 | 203415 | MEDICARE B | E1390 | RR | 03/19/2023 | 04/18/2023 | 1 | 122.72 | PAID | 03/21/2023 |
| C419661 | 203415 | MEDICARE B | E1390 | RR | 02/19/2023 | 03/18/2023 | 1 | 122.72 | PAID | 03/24/2023 |
| C419676 | 204118 | MEDICARE B | E0431 | RR | 04/14/2023 | 05/13/2023 | 1 | 18.43 | PAID | 04/15/2023 |
| C419696 | 204118 | MEDICARE B | E1390 | RR | 04/14/2023 | 05/13/2023 | 1 | 122.72 | PAID | 04/15/2023 |
| C419717 | 203415 | MEDICARE B | E0431 | RR | 04/19/2023 | 05/18/2023 | 1 | 18.43 | PAID | 04/22/2023 |
| C419750 | 203415 | MEDICARE B | E1390 | RR | 04/19/2023 | 05/18/2023 | 1 | 122.72 | PAID | 04/22/2023 |
| C419771 | 204118 | MEDICARE B | E1390 | RR | 05/14/2023 | 06/13/2023 | 1 | 122.72 | PAID | 05/17/2023 |
| C419795 | 204118 | MEDICARE B | E0431 | RR | 05/14/2023 | 06/13/2023 | 1 | 18.43 | PAID | 05/18/2023 |
| C419826 | 203415 | MEDICARE B | E0431 | RR | 05/19/2023 | 06/18/2023 | 1 | 18.43 | PAID | 05/21/2023 |
| C419829 | 203415 | MEDICARE B | E1390 | RR | 05/19/2023 | 06/18/2023 | 1 | 122.72 | PAID | 05/22/2023 |
| C419837 | 204118 | MEDICARE B | E1390 | RR | 06/14/2023 | 07/13/2023 | 1 | 122.72 | PAID | 06/15/2023 |
| C419840 | 204118 | MEDICARE B | E0431 | RR | 06/14/2023 | 07/13/2023 | 1 | 18.43 | PAID | 06/18/2023 |
| C419846 | 203415 | MEDICARE B | E1390 | RR | 06/19/2023 | 07/18/2023 | 1 | 122.72 | PAID | 06/20/2023 |
| C419879 | 203415 | MEDICARE B | E0431 | RR | 06/19/2023 | 07/18/2023 | 1 | 18.43 | PAID | 06/23/2023 |

… (548 more rows in the original file)

## dispatch\_capacity\_wk0727.xlsx

[Open the file](inputs/dispatch_capacity_wk0727.xlsx) · Excel workbook, 8 KB

**Sheet: Capacity**

| VALDOSTA DISPATCH - UNITS OPEN FOR PINEBRANCH, WEEK OF 07/27/2026 |   |   |   |
|---|---|---|---|
| Date | Day | Units open | Comment |
| 2026-07-27 | Mon | 14 | Both trucks |
| 2026-07-28 | Tue | 14 | Both trucks |
| 2026-07-29 | Wed | 12 | Truck 2 has Thomasville AM run |
| 2026-07-30 | Thu | 12 | Truck 2 has Lake City PM run |
| 2026-07-31 | Fri | 9 | Trucks in at 1 PM for month-end inventory |
| 2026-08-03 | Mon | 10 | Open |
| 2026-08-04 | Tue | 10 | Open |
| Units are firm. No overtime this week, both spare drivers are out. |   |   |   |

**Sheet: Units**

| Work | Units |
|---|---|
| Bed - pick up | 2 |
| Bed - set up | 2 |
| Oxygen (concentrator with or without portable) - pick up | 1 |
| Oxygen - set up, includes home safety check | 2 |
| Ventilator / NIV - pick up | 1 |
| Ventilator / NIV - set up with RT | 2 |
| Anything else (wheelchair, lift, PAP, nebulizer, pump) - per item per leg, only when no bed, oxygen or NIV is on the same patient's order that day | 1 |
| Anything else, riding with a bed, oxygen or NIV for the same patient that day | 0 |
| House account items - beds as above, every other item 1 each | 1 |
| Set-up address outside Lowndes County - add per patient | 1 |
| A relocation is a pick up plus a set up, both on the day the patient travels. Pickups can run any open day once the patient has left or stopped using the item. |   |

**Sheet: Stock 0722**

| HCPCS | Description | Serial | Status | Location |
|---|---|---|---|---|
| E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-84737 | READY | Bay 2 |
| E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-66953 | IN REPAIR - head motor | Shop |
| E0260 | Hospital bed, semi-electric, w/ rails &amp; mattress | BD-58656 | IN REPAIR - awaiting rail kit | Shop |
| E1390 | Oxygen concentrator, stationary | CN-32437 | READY | Bay 4 |
| E1390 | Oxygen concentrator, stationary | CN-46818 | RESERVED - on-call | On-call van |
| E0431 | Portable gaseous oxygen system | PO-59736 | READY | Bay 4 |
| E0431 | Portable gaseous oxygen system | PO-48313 | RESERVED - on-call | On-call van |
| K0001 | Standard wheelchair | WC-41054 | READY | Bay 1 |
| K0001 | Standard wheelchair | WC-77849 | IN REPAIR - wheel lock | Shop |
| E0570 | Nebulizer with compressor | NB-82422 | READY | Bay 4 |

## room\_sweep\_2026-07-17.csv

[Open the file](inputs/room_sweep_2026-07-17.csv) · CSV table, 2 KB

| location | hcpcs | serial\_read | house\_tag | tech\_note |
|---|---|---|---|---|
| Activity closet | K0001 | WC-79914 |   | folded behind chairs |
| Lobby | K0001 | WC-74523 | H-08 |   |
| Nurse station | E1390 | CN-58725 | H-06 | on standby, capped |
| Rm 101 | E1390 | CN-62434 |   |   |
| Rm 101 | E0431 | PO-86645 |   |   |
| Rm 101 | K0001 | WC-21111 |   |   |
| Rm 102 | E1390 | CN-54725 |   |   |
| Rm 102 | E0431 | PO-40288 |   |   |
| Rm 102 | E0601 | PA-46118 |   |   |
| Rm 103 | E0466 | NV-46147 |   |   |
| Rm 104 | E0260 | BD-54517 |   |   |
| Rm 104 | K0001 | WC-31369 |   |   |
| Rm 105 | E0601 | PA-87139 |   |   |
| Rm 105 | E0570 | NB-27174 |   |   |
| Rm 107 | E1390 | CN-45402 |   | off at visit, resident SpO2 not taken |
| Rm 107 | E0431 | PO-86159 |   |   |
| Rm 108 | E0260 | BD-89039 |   |   |
| Rm 108 | E1390 | CN-67929 |   |   |
| Rm 109 | E0260 | BD-37048 |   |   |
| Rm 109 | E0630 | LF-65786 |   |   |
| Rm 110 | E1390 | CN-24832 |   |   |
| Rm 110 | E0431 | PO-65570 |   |   |
| Rm 110 | E0260 | BD-23970 |   |   |
| Rm 110 | E0570 | NB-70919 |   |   |
| Rm 111 | E0260 | BD-44876 |   |   |
| Rm 111 | E1390 | CN-39494 |   |   |
| Rm 111 | E0601 | PA-62112 |   |   |
| Rm 112 | B9002 | EP-77283 |   |   |
| Rm 112 | K0001 | WC-78447 |   |   |
| Rm 114 | E1390 | CN-22742 |   |   |
| Rm 114 | E0431 | PO-52732 |   |   |
| Rm 115 | E0260 | BD-39360 |   |   |
| Rm 115 | K0001 | WC-40444 |   |   |
| Rm 116 | E0260 | BD-29086 | H-02 | in use, N.W. |
| Rm 117 | E0260 | BD-23836 | H-01 | vacant room |
| Rm 118 | E1390 | CN-32871 | H-05 | running at 2 LPM, resident O.C. on it at visit. Staff: "most nights" |
| Rm 119 | K0001 | WC-38235 | H-07 | in use, T.Q. |
| Rm 120 | E0260 | BD-52320 |   | room empty, bed stripped |
| Rm 120 | K0001 | WC-87083 |   | in closet |
| Rm 121 | E0260 | BD-66496 |   |   |
| Rm 121 | E1390 | CN-59046 |   |   |
| Rm 121 | K0001 | WC-22284 |   |   |
| Rm 123A | E1390 | CN-66016 |   | bedside 123A, running |
| Rm 123B | E1390 | CN-52933 |   | bedside 123B, running |
| Rm 123B | E0431 | PO-47311 |   |   |
| Rm 125 | E0260 | BD-71478 |   |   |
| Rm 126 | E0260 | BD-52701 | H-04 | vacant room |
| Storage B | E0260 | BD-32788 | H-03 |   |
| Storage B | E0630 | LF-82601 | H-09 |   |
