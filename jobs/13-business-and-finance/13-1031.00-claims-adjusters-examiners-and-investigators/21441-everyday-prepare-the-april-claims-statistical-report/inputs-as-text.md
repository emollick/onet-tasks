# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS-14\_coding\_guide\_rev\_2026-01.pdf

[Open the file](inputs/CS-14_coding_guide_rev_2026-01.pdf) · PDF, 13 KB

```
--- page 1 of 4 ---
CS-14 Coding Guide, Rev. 1/2026
Page 1
Three Forks Energy Corporation
Form CS-14 Claims Statistical Report: Coding Guide
Claims Department and Data Processing, Tulsa. Revised January 2026.
1. What goes on the CS-14
The CS-14 goes to Data Processing once a month and loads to the claims history file. The history file feeds the
injuries and damages expense analysis (FERC Account 925), the excess liability carrier's loss run, and the district
damage reports. Report:
• every third-party liability claim closed in the month, including claims closed without payment (action N);
• every claim reopened after an earlier close and closed again in the month (action R);
• records from an earlier CS-14 that the edit program rejected, corrected and sent again in full (action C).
Write one record for each claimant and each coverage line. A driver with vehicle damage and an injury is two records.
Damage to Company property is reported on the CS-15 and does not belong here.
2. Record layout (Detail tab)
Field
Column
How to complete
1
Seq
1, 2, 3 ... through the batch. Order: action N, then R, then C; within each, by claim number,
suffix, line.
2
Action
N, R or C.
3
Claim No
As printed on the file, for example E26-0123.
4
Sfx
Claimant suffix, two digits.
5
Occurrence No
Ties together all claims from one event. Use the lowest claim number on the event, whether
or not that claim is closed. A claim that stands alone carries its own number.
6-8
Loss Date, Report Date,
Close Date
YYYYMMDD. Loss date is the day of the event, or the day damage was first noticed if it
developed over time. For action R use the new close date.
9
State
State where the loss happened.
10
District
Table A, by place of loss.
11
Unit
Table B.
12
Line
GLPD, GLBI, ALPD or ALBI. AL is for claims alleged to arise from operating a Company
vehicle on the road; all others are GL. PD is property damage, BI is bodily injury.
13
Cause
Table C.
14
Damage
Table D.
15
Contractor
Table E. 0000 if no Company contractor was involved.
16
Disposition
Table F.
17
Paid Loss
Life to date. See section 3.
18
Paid Expense
Life to date. See section 3.
19
Recovery
Life to date, entered as a positive number. See section 3.
20
Net Incurred
Paid Loss plus Paid Expense minus Recovery.
21
Remarks
40 characters at most. Action C: error number cleared and field corrected. Disposition 32
with contractor 0000: name the responsible party. Otherwise optional.
3. Coding rules
Cause. Code what started the chain of events, not what it led to. An open neutral that ends in a house fire is 101. A
leak that closes a street is 201, whoever dug into the pipe. Use 104 only when weather did the damage and nothing on
our side contributed.
Damage, property. Code the type that makes up the largest share of the paid loss. If nothing was paid, use the
largest share of what was claimed.

--- page 2 of 4 ---
CS-14 Coding Guide, Rev. 1/2026
Page 2
Damage, injury. Code the most serious injury confirmed or, if none was confirmed, alleged.
Disposition. If suit was filed, small claims included, use 20, 21 or 22. Use the outcome at final close, not an earlier
position in the file.
Paid loss is everything paid to the claimant or on the claimant's behalf: repair shops, medical providers, lienholders,
subrogated carriers, and costs or interest awarded to the claimant in a judgment. Paid expense is what we pay
outsiders to investigate, evaluate or defend the claim. Adjusters' time is not reported.
Recovery is money received from others toward a loss we paid: contractors, joint owners, other carriers, salvage. A
vendor's refund of part of its own bill reduces the paid amount and is not a recovery. Voided checks net to zero.
4. Code tables
Table A. Districts
Code
District
St
Includes
110
Tulsa Metro
OK
Tulsa, Bixby, Glenpool, Jenks, Sand Springs, Sapulpa
121
Green Country East
OK
Broken Arrow, Catoosa, Claremore, Coweta, Inola, Wagoner
130
Bartlesville
OK
Bartlesville, Dewey, Nowata, Pawhuska
140
Muskogee
OK
Muskogee, Eufaula, Fort Gibson, Okmulgee, Tahlequah
150
McAlester
OK
McAlester, Hartshorne, Krebs, Wilburton
160
Southeast Kansas
KS
Coffeyville, Independence, Parsons, Pittsburg
170
Northwest Arkansas
AR
Bentonville, Fayetteville, Siloam Springs, Springdale
180
Southwest Missouri
MO
Carthage, Joplin, Neosho, Webb City
District 118 Claremore and 119 Broken Arrow were combined into 121 on January 1, 2026. The old codes no longer
load, whatever the loss date.
Table B. Operating units. The unit whose work or equipment caused the loss, or is alleged to have. For auto, the unit
the vehicle is assigned to.
Code
Unit
Notes
10
Electric Distribution
Lines, poles, transformers, substations below 69 kV, sidewalk boxes
20
Gas Operations
Mains, services, regulators, relights and field service calls
30
Electric Transmission
69 kV and up, including rebuild projects
40
Vegetation Management
Only where trimming or removal work was being done
60
Metering and Customer Field Services
Meter reading, meter exchanges
90
Corporate
Offices and grounds; also any claim where investigation ties the loss to no
Company unit
Table C. Cause of loss
Code
Cause
Notes
101
Overvoltage, open or loose neutral
Includes regulator or tap problems raising voltage
102
Low voltage or single-phasing
103
Outage, equipment failure
No overvoltage
104
Outage, weather
105
Outage, planned or switching
106
Contact with energized conductor
Person or equipment
107
Falling pole, crossarm or hardware
Not storm
108
Meter or service connection work
Electric; miswires, loose jaws
110
Tree trimming or removal
Includes dropped limbs, wrong tree, beyond easement
111
Tree or limb on line, no trimming under way
Not storm

--- page 3 of 4 ---
CS-14 Coding Guide, Rev. 1/2026
Page 3
Code
Cause
Notes
112
Fire started by electric facilities
Grass, brush or structure; not overvoltage
201
Gas leak or release
Main or service
202
Gas fire or explosion
203
Carbon monoxide, appliance or relight
205
Loss of gas service
Includes frozen pipes
206
Gas overpressure
301
Underground line struck by our digging or boring
Sewer, water, sprinkler, private cable
302
Settlement or restoration of our excavation
Damage that shows up after the job is backfilled
303
Open excavation or work-site hazard
Pedestrian and vehicle
304
Access and travel over property
Drives, gates, crops, livestock
305
Slip, trip or fall on Company premises
306
Vault, manhole, pull-box or meter-box cover
401
Auto, Company vehicle struck other in rear
402
Auto, backing
403
Auto, turning or failure to yield
404
Auto, lane change or sideswipe
405
Auto, struck parked vehicle or fixed object
Moving forward
406
Auto, object from Company vehicle or trailer
407
Auto, other driver at fault
408
Auto, Company vehicle not involved
901
Not connected to Company facilities or work
After investigation; GL lines only
Table D. Damage type
PD
Type
BI
Type
10
Appliances, HVAC, electronics, motors
50
Strain or sprain
11
Food, medicine, other perishables
51
Fracture
12
Dwelling or other building
52
Bruise, cut or abrasion
13
Fence, gate or shed
53
Burn
14
Lawn, trees, landscaping
54
Electric shock
15
Private underground line
55
Inhalation, carbon monoxide or gas
16
Crops or livestock
56
Other injury
17
Vehicle
59
Fatality
18
Business income
20
Driveway or paving
29
Other property
Table E. Company contractors
No.
Contractor
Work
0000
None
4107
Timber Ridge Line Clearance
Vegetation
4122
Arrowhead Directional Boring
Gas main and service boring
4135
Flint Hills Powerline Construction
Transmission
4141
Meridian Metering Services
Meter exchange

--- page 4 of 4 ---
CS-14 Coding Guide, Rev. 1/2026
Page 4
Table F. Disposition
Code
Disposition
10
Paid, release taken
11
Paid, no release taken
20
Suit filed, settled
21
Suit filed, judgment paid
22
Suit filed, dismissed or judgment for Company, no loss paid
30
Denied, no liability
31
Denied, tariff limitation on service interruption
32
No loss paid by us, tendered or referred to contractor or other responsible party
40
No payment, claimant withdrew or did not respond
41
No payment, statute of limitations ran
5. Edits
The edit program stops at the first error in a record, so check the whole record against the file before sending a
correction.
Error
Test
E01
Claim number, suffix and line must not repeat within a batch.
E04
Occurrence number must be a claim number.
E07
Loss date, report date and close date must fall in that order (same day allowed).
E10
District must be active and agree with the state.
E12
Damage code must agree with line: 10-29 with PD, 50-59 with BI.
E14
Cause 401-408 with AL lines only; all other causes with GL lines only.
E18
Dispositions 10, 11, 20 and 21 need a paid loss. All others must have none. Paid expense is allowed with any
disposition.
E21
Net Incurred must equal Paid Loss plus Paid Expense minus Recovery.
E25
Contractor number must be on Table E.
6. Transmittal tab and file name
Complete every line of the Transmittal from the finished Detail tab. The hash total is the plain sum of the Cause
column and only proves that no record was lost or altered. The register total is the sum of the AMOUNT column on the
life-to-date payment register run for the batch; it must equal total Net Incurred.
Batch number is CS14-YYYYMM-A for the month being reported (B, C and so on for a rerun). Name the file
CS14_YYYYMM_A.xlsx. Do not add, move or rename columns on the Detail tab.
```

## CS-14\_form\_blank.xlsx

[Open the file](inputs/CS-14_form_blank.xlsx) · Excel workbook, 11 KB

**Sheet: Transmittal**

| Three Forks Energy Corporation |   |   |   |   |   |
|---|---|---|---|---|---|
| Form CS-14  Claims Statistical Report: Transmittal to Data Processing |   |   |   |   |   |
| Batch number |   |   |   |   |   |
| Month reported |   |   |   |   |   |
| Date prepared |   |   |   |   |   |
| Prepared by |   |   |   |   |   |
| Approved by (Claims Manager) |   |   |   |   |   |
| Records by action | Records |   |   |   |   |
| N  New closing |   |   |   |   |   |
| R  Reopened and reclosed |   |   |   |   |   |
| C  Correction of rejected record |   |   |   |   |   |
| Total records |   |   |   |   |   |
| Totals by line | Records | Paid Loss | Paid Expense | Recovery | Net Incurred |
| GLPD |   |   |   |   |   |
| GLBI |   |   |   |   |   |
| ALPD |   |   |   |   |   |
| ALBI |   |   |   |   |   |
| Total |   |   |   |   |   |
| Controls |   |   |   |   |   |
| Hash total, Cause column |   |   |   |   |   |
| Number of different occurrences |   |   |   |   |   |
| Records with no paid loss |   |   |   |   |   |
| Payment register total |   |   |   |   |   |
| Register total less total Net Incurred |   |   |   |   |   |

**Sheet: Detail**

| Seq | Action | Claim No | Sfx | Occurrence No | Loss Date | Report Date | Close Date | State | District | Unit | Line | Cause | Damage | Contractor | Disposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

## CS14-202603-A\_edit\_listing.txt

[Open the file](inputs/CS14-202603-A_edit_listing.txt) · text, 3 KB

```
THREE FORKS ENERGY CORP      DATA PROCESSING - PRODUCTION CONTROL                        PAGE   1
JOB CLMH140E                 CLAIMS HISTORY LOAD - EDIT LISTING                  RUN 04/08/2026 21:14
BATCH CS14-202603-A          RETURN TO: CLAIMS DEPT                            CONTROL: A POWELL

REJECTED RECORDS SHOWN AS SUBMITTED. EDIT STOPS AT FIRST ERROR IN RECORD.
=================================================================================================
SEQ 0007  ACT N  CLAIM A26-0249  SFX 01  OCC A26-0249
          LOSS 20260202  RPT 20260202  CLOSE 20260324  ST OK  DIST 110  UNIT 10
          LINE ALBI  CAUSE 401  DMG 17  CONTR 0000  DISP 10
          LOSS PD   4,052.12  EXP PD    165.00  RECOV      0.00  NET   4,217.12
     *** E12 DAMAGE CODE / LINE CONFLICT
-------------------------------------------------------------------------------------------------
SEQ 0012  ACT N  CLAIM E26-0058  SFX 01  OCC E26-0058
          LOSS 20260106  RPT 20260107  CLOSE 20260326  ST OK  DIST 140  UNIT 40
          LINE GLPD  CAUSE 110  DMG 12  CONTR 4107  DISP 10
          LOSS PD   3,480.00  EXP PD    225.00  RECOV  1,740.00  NET   5,445.00
     *** E21 NET INCURRED DOES NOT FOOT
-------------------------------------------------------------------------------------------------
SEQ 0019  ACT N  CLAIM E26-0280  SFX 01  OCC E26-0280
          LOSS 20260205  RPT 20260206  CLOSE 20260319  ST OK  DIST 118  UNIT 10
          LINE GLPD  CAUSE 101  DMG 10  CONTR 0000  DISP 10
          LOSS PD   1,286.45  EXP PD      0.00  RECOV      0.00  NET   1,286.45
     *** E10 DISTRICT NOT ACTIVE
-------------------------------------------------------------------------------------------------
SEQ 0023  ACT N  CLAIM G26-0094  SFX 01  OCC G26-0094
          LOSS 20260209  RPT 20260112  CLOSE 20260312  ST OK  DIST 160  UNIT 20
          LINE GLPD  CAUSE 302  DMG 20  CONTR 0000  DISP 11
          LOSS PD   1,420.00  EXP PD      0.00  RECOV      0.00  NET   1,420.00
     *** E07 DATES OUT OF ORDER
-------------------------------------------------------------------------------------------------
SEQ 0031  ACT N  CLAIM G26-0166  SFX 01  OCC G26-0166
          LOSS 20260120  RPT 20260122  CLOSE 20260331  ST OK  DIST 130  UNIT 20
          LINE GLPD  CAUSE 301  DMG 15  CONTR 0000  DISP 30
          LOSS PD     650.00  EXP PD      0.00  RECOV      0.00  NET     650.00
     *** E18 DISPOSITION / PAID LOSS CONFLICT
-------------------------------------------------------------------------------------------------
SEQ 0034  ACT N  CLAIM G26-0300  SFX 01  OCC 26-0203-02
          LOSS 20260203  RPT 20260209  CLOSE 20260317  ST AR  DIST 170  UNIT 20
          LINE GLPD  CAUSE 206  DMG 10  CONTR 0000  DISP 10
          LOSS PD   2,118.30  EXP PD      0.00  RECOV      0.00  NET   2,118.30
     *** E04 OCCURRENCE NO INVALID
-------------------------------------------------------------------------------------------------

RECORDS READ        38
RECORDS LOADED      32
RECORDS REJECTED     6

CORRECT AND RESUBMIT WITH NEXT CS-14, ACTION CODE C.  END OF LISTING
```

## closing\_summaries\_2026-04.pdf

[Open the file](inputs/closing_summaries_2026-04.pdf) · PDF, 23 KB

```
--- page 1 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 1
Three Forks Energy Corporation, Claims Department
Closing Summaries, April 2026
Claims closed 04/01/2026 through 04/30/2026, in order of closing. Printed 05/04/2026. Individual claimants' names
are suppressed on this print. IV = Company vehicle, CV = claimant vehicle.
36 files
E26-0329
Closed 04/01/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
02/11/2026
Reported
02/13/2026
Location
W Main St, Jenks, OK
Event/order
WO M-30871
Claimant
Residential customer
Same event
none
Meridian Metering swapped the meter and left a jaw loose. Clmt lost one leg of his 240 and the A/C compressor
burned up, $2,875 quote. Meter base photos back him up. Meridian accepted tender 3/4 and settled with clmt
direct, copy of their release in file. Nothing paid by us.
G26-0356
Closed 04/02/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
02/10/2026
Reported
02/17/2026
Location
S Main St, Joplin, MO
Event/order
LK 26-0210-03
Claimant
Business customer - Main Street Smokehouse
Same event
none
OzarkLink Fiber's crew hit our 4-inch main while plowing in cable. Block evacuated, restaurant shut a day and a
half, claims $5,150 lost sales. Our main was located and marked on time, flags still in the ground. OzarkLink was
working for itself, not for us. Declined 3/13 and sent the owner to OzarkLink's carrier, who confirmed they have the
claim.
E26-0511
Closed 04/03/2026
Adjuster: C. Williams
Claimant/feature: 01 PD
Loss date
03/04/2026
Reported
03/09/2026
Location
E Electric Ave, McAlester, OK
Event/order
OMS 26-0304-0112
Claimant
Residential customer
Same event
none
Claimant asks for $412.00 for the contents of a refrigerator and deep freeze lost in the March 4 wind storm.
Straight-line winds took down 41 poles in Pittsburg County and service was out 52 hours. No defect in our
equipment and the restoration order was followed. Denied 3/27 under the service interruption section of the tariff.
No further contact.
A26-0532
Closed 04/06/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
03/11/2026
Reported
03/12/2026
Location
E Kenosha St & S 9th St, Broken Arrow, OK
Event/order
BAPD 26-01822
Claimant
Other driver
Same event
none
IV = meter reading pickup 1163, stopped at red light, EB Kenosha. CV ran into the back of it. Clmt says IV rolled
back. Police report and IV dashcam show IV stationary 9 seconds before impact. Clmt cited. Wanted $3,300 for
front end. Denied 3/25.
G24-0429
Closed 04/06/2026
Adjuster: B. Novak
Claimant/feature: 01 BI
Loss date
02/15/2024
Reported
02/26/2024
Location
W Okmulgee Ave, Muskogee, OK
Event/order
WO G-36604
Claimant
Pedestrian, formerly represented
Same event
none
Stepped in an excavation our gas crew left with only a cone beside it. Ankle sprain, boot for 3 weeks. Attorney sent
one letter of representation, then withdrew in late 2024. Offer of $1,500 never answered. Court records checked
4/3/26, no suit filed. Two-year statute ran in February.

--- page 2 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 2
G26-0323
Closed 04/07/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
02/03/2026
Reported
02/12/2026
Location
SW 14th St, Bentonville, AR
Event/order
LK 26-0203-02
Claimant
Residential customer
Same event
G26-0264 (open), G26-0300
Debris in the service regulator let high pressure through to three houses. Water heater valve and range burners
ruined at this one. Paid $1,765.00. Release 3/31.
A26-0671
Closed 04/08/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
03/30/2026
Reported
03/31/2026
Location
E 151st St S, Bixby, OK
Event/order
none
Claimant
Homeowner, non-customer
Same event
none
Clmt reported one of our trucks knocked down a brick mailbox, $725. GPS had no unit within 4 miles that morning.
Clmt then found neighbor's doorbell video showing a city trash truck. Called 4/7 and withdrew the claim.
E26-0160
Closed 04/08/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
01/18/2026
Reported
01/21/2026
Location
2200 blk W Norfolk St, Broken Arrow, OK
Event/order
OMS 26-0118-0447
Claimant
Residential customer
Same event
E26-0145 (open), E26-0172, E26-0204
Lights bright/dim then refrigerator, HVAC control board and two TVs out. Troubleman found corroded neutral
connection open at the pad-mount serving four addresses. Liability clear. Clmt claimed $4,316.20; depreciated the
TVs and agreed at $3,948.75. Also paid Redbud Electric direct, $385.00, for checking and repairing clmt's panel.
Release signed 4/2.
E25-2143
Closed 04/09/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
10/07/2025
Reported
10/15/2025
Location
Hickory Creek Rd, Neosho, MO
Event/order
WO E-70652
Claimant
Residential customer
Same event
none
Our digger derrick cracked clmt's concrete drive setting a pole. Offered $1,100, refused. Clmt filed small claims in
Newton County. Judge gave him the full $1,875.00 plus $232.00 costs and interest, 3/19. No appeal. Paid.
E26-0622
Closed 04/09/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
03/21/2026
Reported
03/24/2026
Location
N 24th St, Muskogee, OK
Event/order
OMS 26-0321-0075
Claimant
Residential customer
Same event
none
Dead elm in clmt's back yard dropped a limb on the service drop and pulled the weatherhead and mast off the
house. Wants $1,150 for the electrician. Tree is the customer's, no trim request on record, no crew on site. Mast
and weatherhead are customer-owned. Calm day. Denied 4/2, explained by phone.
E26-0422
Closed 04/10/2026
Adjuster: C. Williams
Claimant/feature: 01 PD
Loss date
02/23/2026
Reported
02/25/2026
Location
S Yorktown Ave, Tulsa, OK
Event/order
OMS 26-0223-0208
Claimant
Residential customer, on the medical-needs list
Same event
E26-0462
Direct-buried primary cable failed and the loop could not be switched; out 31 hours. Claimant lost insulin and
groceries. The tariff would support a denial, but this household is on the medical-needs list and was not called as
our procedure requires. E. Vega approved a courtesy payment of $275.00. No release taken.

--- page 3 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 3
E26-0462
Closed 04/10/2026
Adjuster: C. Williams
Claimant/feature: 01 PD
Loss date
02/23/2026
Reported
03/03/2026
Location
E 15th St, Tulsa, OK
Event/order
OMS 26-0223-0208
Claimant
Business customer - Yorktown Grill
Same event
E26-0422
Restaurant claims $6,200.00 in lost sales and $840.00 in discarded food from the same cable failure. Cable was
1984 vintage with no prior faults on the section. Denied 4/1 under the tariff limitation on interruption of service.
Owner acknowledged the letter and said he would look to his own policy.
A26-0379
Closed 04/13/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
02/19/2026
Reported
02/20/2026
Location
N Mt Olive St, Siloam Springs, AR
Event/order
Fleet 26-0219-B
Claimant
Vehicle owner
Same event
none
Line dept bucket truck 2207 backed out of a customer's drive into clmt's F-150 parked at the curb. No spotter used.
Repairs $2,284.60. First check went out without the lienholder on it; voided and reissued. Release 3/12.
E25-1845
Closed 04/14/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
09/03/2025
Reported
09/05/2025
Location
W Cherokee Ave, Nowata, OK
Event/order
OMS 25-0903-0090
Claimant
Residential customer
Same event
none
REOPENED 3/3/26, RECLOSED 4/14/26. Station voltage regulator stuck at high tap, 139 volts at the house. First
closed 12/4/25 after paying $2,610.00 for refrigerator, washer and microwave. Heat pump compressor then failed
on first hard use and the HVAC shop tied it to the same event. Our engineer agreed. Paid another $1,985.00. New
release 4/7.
G26-0517
Closed 04/14/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
03/02/2026
Reported
03/10/2026
Location
SE Washington Blvd, Bartlesville, OK
Event/order
WO G-42350
Claimant
Residential customer
Same event
none
Service replaced by our crew in January. Backfill settled about 8 inches over the winter, sank a strip of lawn and
pulled apart a sprinkler line. Sod and topsoil $1,180.00, sprinkler line $420.00. Paid on the landscaper's estimate.
No release taken.
E25-1666
Closed 04/15/2026
Adjuster: C. Williams
Claimant/feature: 01 PD
Loss date
07/30/2025
Reported
08/12/2025
Location
SE 15th St, Wagoner, OK
Event/order
none
Claimant
Residential customer
Same event
none
Claimant says a surge on July 30 ruined a home theater system, $2,900.00. Outage system, smart meter voltage
history and neighbors on the same transformer all show normal service that day. Repair shop's invoice says the
amplifier failed from age. Denied in September. Claimant filed in small claims court; heard 4/8/26. Judgment for the
Company, nothing awarded.
E26-0575
Closed 04/15/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
03/17/2026
Reported
03/18/2026
Location
S Hickory St, Sapulpa, OK
Event/order
WO V-88214
Claimant
Residential customer
Same event
none
Timber Ridge crew on cycle trim let a limb get away. Took out 3 panels of privacy fence ($1,900 est) and dented a
storage shed ($650 est). Foreman's report admits it. Tendered to Timber Ridge 3/20, accepted 3/26. Their carrier
has the clmt now. Nothing paid by us.

--- page 4 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 4
G26-0278
Closed 04/16/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
01/24/2026
Reported
02/06/2026
Location
N Penn Ave, Independence, KS
Event/order
LK 26-0124-01
Claimant
Residential customer; carrier Prairie States Insurance
subrogated
Same event
none
Regulator station froze off and about 60 customers lost gas overnight at 4 degrees. This one was not on the relight
list and sat without heat 22 hours. Pipes burst in the kitchen wall. Wall, cabinets and floor $5,240.00. Heater for the
station had a work order open since December. Paid carrier $4,240.00 plus $1,000.00 deductible to the owner.
Releases 4/8.
A26-0625
Closed 04/17/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
03/24/2026
Reported
03/25/2026
Location
N Broadway, Pittsburg, KS
Event/order
Fleet 26-0324-A
Claimant
Other driver
Same event
none
Traffic cone came off gas crew trailer on N Broadway and went into the windshield of CV following behind. Our
driver confirmed the cones were not strapped. Windshield paid direct to the glass shop, $487.35. No release taken.
E26-0172
Closed 04/17/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
01/18/2026
Reported
01/23/2026
Location
2200 blk W Norfolk St, Broken Arrow, OK
Event/order
OMS 26-0118-0447
Claimant
Residential customer; homeowner carrier Heartland
Mutual subrogated
Same event
E26-0145 (open), E26-0160, E26-0204
Same open neutral. Power strip in back bedroom overheated and caught fire; FD out in 10 min. Drywall, paint and
smoke cleaning $6,870.00, TV/computer/furnace board $1,940.00. Our engineer (Sooner Forensic) put the fire on
overvoltage at the strip. Carrier paid its insured less $1,000 deductible and came to us. Paid carrier $7,810.00 and
returned the deductible to the homeowner. Releases from both, 4/10.
A25-2550
Closed 04/20/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
12/09/2025
Reported
12/09/2025
Location
US-75 NB near Okmulgee, OK
Event/order
OHP 2025-118406
Claimant
Vehicle owner; lienholder Eastern Oklahoma Credit
Union
Same event
none
IV = transmission line crew 1-ton 3051 moved left into CV, 2018 Altima, then CV hit the cable barrier. CV total loss
at $14,650.00. Lienholder paid $9,812.44, owner $4,837.56. Tow and storage $485.00. No injuries. Release 1/15.
We took the salvage and it sold 4/15 for $2,310.00.
E25-2405
Closed 04/21/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
11/12/2025
Reported
11/19/2025
Location
E Blue Starr Dr, Claremore, OK (clmt mails from Tulsa)
Event/order
WO V-86930
Claimant
Property owner, non-customer
Same event
none
Timber Ridge removed 2 mature pecans standing about 14 ft outside our easement. Staked line confirmed it.
Arborist valued the trees at $5,600. Timber Ridge slow to respond so we paid the owner $5,600.00, release 2/6,
then billed the contractor. Reimbursed in full 4/16. Arborist fee not recovered.

--- page 5 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 5
E26-0540
Closed 04/21/2026
Adjuster: C. Williams
Claimant/feature: 01 PD
Loss date
03/12/2026
Reported
03/13/2026
Location
S Cherokee St, Catoosa, OK
Event/order
SW 26-0312-04
Claimant
Business customer - Port City Veterinary Clinic
Same event
none
Power was off five hours for a scheduled transformer change. The door-hanger notices for this block were never
put out. The clinic lost refrigerated vaccines, $1,340.00 by supplier invoice. Because no notice was given we did not
rely on the tariff. Paid in full. Release signed 4/13.
E24-1368
Closed 04/22/2026
Adjuster: C. Williams
Claimant/feature: 01 BI
Loss date
06/13/2024
Reported
07/02/2024
Location
W Dickson St, Fayetteville, AR
Event/order
none
Claimant
Pedestrian, represented
Same event
none
Claimant stepped on an electric pull-box lid in the sidewalk that tipped under her. Broken left wrist with plate and
screws, bruised knee. Lid bolts were missing and a customer had reported it five weeks earlier. Suit filed in
Washington County Circuit Court March 2025, defended by Ridgeway & Tull. Settled at mediation 3/18/26 for
$42,500.00. Release and dismissal with prejudice on file.
E26-0509
Closed 04/22/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
03/06/2026
Reported
03/09/2026
Location
Texanna Rd, Eufaula, OK
Event/order
none
Claimant
Rancher, customer
Same event
none
Meter reader left pasture gate unlatched. Five head got on the road, one heifer hit and put down. Heifer $2,050.00,
vet $350.00. Reader admitted the gate. Paid $2,400.00. Release 4/14.
E26-0456
Closed 04/23/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
02/27/2026
Reported
03/02/2026
Location
County Rd 4070, Pawhuska, OK
Event/order
OMS 26-0227-0019
Claimant
Ranch owner
Same event
E26-0477
Fused cutout failed and dropped hot metal in dry grass. About 70 acres. Fence $4,950.00, round bales $2,700.00.
Investigator put origin at base of our pole. Paid $7,650.00. Release 4/16.
E26-0477
Closed 04/23/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
02/27/2026
Reported
03/05/2026
Location
County Rd 4070, Pawhuska, OK
Event/order
OMS 26-0227-0019
Claimant
Adjoining landowner
Same event
E26-0456
Same grass fire, crossed the section line. Burned corner posts and 300 ft of fence. Paid $1,220.00. Release 4/15.
G26-0206
Closed 04/23/2026
Adjuster: C. Williams
Claimant/feature: 01 BI, 02 BI
Loss date
01/26/2026
Reported
01/27/2026
Location
W 9th St, Coffeyville, KS
Event/order
SO 26-11904
Claimant
01 residential customer; 02 adult household member
Same event
none
Our service technician relit the furnace after a meter change and did not notice the flue pipe had come apart at the
draft hood. Both occupants went to the emergency room that night with headache and nausea; carbon monoxide
levels were elevated and both were released after oxygen. Our heating consultant confirmed the flue condition was
visible at the relight. Hospital bills paid direct. Settled with claimant 01 for $3,500.00 and claimant 02 for $2,250.00.
Both releases signed 4/16.

--- page 6 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 6
E26-0204
Closed 04/24/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
01/18/2026
Reported
01/27/2026
Location
W Norfolk St at N Elm Pl, Broken Arrow, OK
Event/order
OMS 26-0118-0447
Claimant
Business customer - Elm Place Hair Studio
Same event
E26-0145 (open), E26-0160, E26-0172
Fourth address on the bad neutral. Dryers and point-of-sale unit ruined, $2,150.00. Shop closed 3 days waiting on
parts; lost appointments documented from booking records and prior-year receipts, $3,480.00. Paid both,
$5,630.00. Release signed 4/20.
E26-0413
Closed 04/24/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
02/04/2026
Reported
02/24/2026
Location
Ness Rd, 6 mi N of Parsons, KS
Event/order
WO T-5093
Claimant
Farm owner
Same event
none
Flint Hills Powerline rutted 9.4 acres of winter wheat hauling structures in for the 138 kV rebuild. We told them to
use that route in wet ground, so no tender. Agronomist figured yield loss. Paid $3,126.00, release 4/15.
E26-0092
Closed 04/27/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
01/08/2026
Reported
01/12/2026
Location
E Fairview Ave, Carthage, MO
Event/order
OMS 26-0108-0033
Claimant
Business customer - Spring River Feed & Grain
Same event
none
Recloser hung with one phase open and the mill ran single-phased about 20 min. Burned up a 75 hp motor.
Engineer agreed. Paid motor shop direct, $11,380.00, release 3/6. Shop later refunded $640.00 because it had
billed us without the core credit on the old motor.
E26-0225
Closed 04/28/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
01/29/2026
Reported
01/30/2026
Location
S Muskogee Ave, Tahlequah, OK
Event/order
OMS 26-0129-0051
Claimant
Vehicle owner
Same event
none
Pole 14-0883 broke at the groundline and came down on clmt's parked CR-V. Wind 12 mph. Core showed
advanced rot; last inspected 2013. Paid repairs and rental $6,418.90, release 3/13. Pole is joint-owned with
Cherokee Hills Telephone, who paid us half under the joint-use agreement. Inspection fee stays with us.
G25-2287
Closed 04/28/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
10/28/2025
Reported
11/03/2025
Location
N Denver Ave, Tulsa, OK
Event/order
WO G-41877
Claimant
Residential customer
Same event
none
Sewage backed up into basement. Camera run showed our new 2-inch gas main bored straight through the sewer
lateral. Arrowhead did the bore in August 2025; our inspector signed off without the post-bore camera run. Paid
Midtown Sewer for the lateral $4,275.00, Riverside for cleanup $2,930.00, and the customer $600.00 for contents.
Release 1/12. Arrowhead agreed to carry half, received $3,902.50.
A26-0109
Closed 04/29/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD, 01 BI, 02 BI
Loss date
01/14/2026
Reported
01/14/2026
Location
S Sheridan Rd & E 41st St, Tulsa, OK
Event/order
TPD 2026-003917
Claimant
01 other driver; 02 passenger in other vehicle
Same event
none
IV = gas service van 4418. IV turned left on flashing yellow in front of CV, SB Sheridan. IV driver cited for failure to
yield. CV 2021 Equinox, right front. Repairs $8,942.17 and rental $612.00. Driver: neck strain, 11 PT visits, settled
$6,750.00 plus PT balance $2,318.00 paid direct. Passenger: bruised forearm and shoulder, one urgent care visit,
settled $1,900.00. PD release 2/13, BI releases 4/21.

--- page 7 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 7
E25-1972
Closed 04/30/2026
Adjuster: C. Williams
Claimant/feature: 01 BI
Loss date
09/16/2025
Reported
09/22/2025
Location
Pennsylvania Ave, Hartshorne, OK
Event/order
SO 25-88310
Claimant
Roofer, self-employed
Same event
none
Claimant was moving an aluminum ladder along a roof edge and touched the service drop. Reported a shock to
both hands and numbness; treated and released. Our engineer measured the drop at 7 ft 2 in above the roof.
Claimant never sent medical records or wage loss. Letters of 12/3, 1/21 and 3/18 not answered, telephone
disconnected. Closed for lack of response. No suit filed.
E25-2503
Closed 04/30/2026
Adjuster: C. Williams
Claimant/feature: 01 BI
Loss date
12/02/2025
Reported
12/03/2025
Location
Company business office, SE Frank Phillips Blvd,
Bartlesville, OK
Event/order
none
Claimant
Customer, age 68, Medicare beneficiary
Same event
none
Claimant slipped on rain water inside the front door of the payment lobby. No mat and no wet-floor sign. Low back
strain with six therapy visits; X-rays negative. Settled for $4,100.00 to the claimant, $1,265.00 to the clinic, and
$318.22 to Medicare from the final demand letter. Release signed 4/14.

--- page 8 of 8 ---
Closing summaries, printed 05/04/2026. Confidential claim information.
Page 8
March 2026 Closings, Reprinted
6 files. Records rejected from the March CS-14.
G26-0094
Closed 03/12/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
01/09/2026
Reported
01/12/2026
Location
E 4th St, Coffeyville, KS
Event/order
WO G-42019
Claimant
Residential customer
Same event
none
Owner noticed on January 9 that the drive had dropped where our crew put in a new service last fall. Poor
compaction. Paid $1,420.00 on the estimate to replace one section of concrete. No release taken.
G26-0300
Closed 03/17/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
02/03/2026
Reported
02/09/2026
Location
SW 14th St, Bentonville, AR
Event/order
LK 26-0203-02
Claimant
Residential customer
Same event
G26-0264 (open), G26-0323
Service regulator let high pressure through. Furnace gas valve and range ruined. Paid $2,118.30. Release 3/9.
E26-0280
Closed 03/19/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
02/05/2026
Reported
02/06/2026
Location
N Florence Ave, Claremore, OK
Event/order
OMS 26-0205-0061
Claimant
Residential customer
Same event
none
Loose neutral at the weatherhead tap, our connector. Garage opener, modem and dishwasher board. Paid
$1,286.45. Release 3/11.
A26-0249
Closed 03/24/2026
Adjuster: J. Sanders
Claimant/feature: 01 PD
Loss date
02/02/2026
Reported
02/02/2026
Location
E 21st St & S Yale Ave, Tulsa, OK
Event/order
TPD 2026-008260
Claimant
Other driver
Same event
none
IV = line dept pickup 2291, ran into back of CV stopped in traffic, WB 21st. Repairs $3,764.12, rental $288.00. No
injury claimed, clmt confirmed on recorded call. Release 3/6.
E26-0058
Closed 03/26/2026
Adjuster: K. Vargas
Claimant/feature: 01 PD
Loss date
01/06/2026
Reported
01/07/2026
Location
Gibson St, Muskogee, OK
Event/order
WO V-87455
Claimant
Residential customer
Same event
none
Timber Ridge dropped a cut limb through the carport roof. Our forester had moved their rigging point, so agreed to
split 50/50. Paid $3,480.00, release 2/12. Timber Ridge's half, $1,740.00, received 3/23.
G26-0166
Closed 03/31/2026
Adjuster: B. Novak
Claimant/feature: 01 PD
Loss date
01/20/2026
Reported
01/22/2026
Location
N Osage Ave, Dewey, OK
Event/order
WO G-42107
Claimant
Residential customer
Same event
none
Our crew's trencher cut a sprinkler line. Denied 2/9 because clmt was asked to mark private lines and did not. Clmt
then produced a photo of his flags in the ground the morning of the dig. Compromised at $650.00. Release 3/20.
```

## payment\_register\_LTD\_2026-04-30.csv

[Open the file](inputs/payment_register_LTD_2026-04-30.csv) · CSV table, 8 KB

| CLAIM\_NO | SFX | FEAT | POST\_DATE | TRAN | REF\_NO | PAYEE\_PAYOR | MEMO | AMOUNT |
|---|---|---|---|---|---|---|---|---|
| A25-2550 | 01 | PD | 12/23/2025 | CHK | 420810 | Oklahoma Highway Patrol Records | Collision report 2025-118406 | 12.00 |
| A25-2550 | 01 | PD | 12/23/2025 | CHK | 420811 | Tri-County Auto Appraisal | Total loss valuation, 2018 Altima | 210.00 |
| A25-2550 | 01 | PD | 01/20/2026 | CHK | 421113 | Eastern Oklahoma Credit Union | Loan payoff, 2018 Altima | 9812.44 |
| A25-2550 | 01 | PD | 01/20/2026 | CHK | 421114 | CLAIMANT 01 | Balance of vehicle value | 4837.56 |
| A25-2550 | 01 | PD | 01/20/2026 | CHK | 421115 | Glenpool Wrecker Service | Tow and storage, clmt vehicle | 485.00 |
| A25-2550 | 01 | PD | 04/15/2026 | RCPT | R8054 | Central Plains Salvage Auction | Salvage sale, 2018 Altima, lot 60442 | -2310.00 |
| A26-0109 | 01 | BI | 04/24/2026 | CHK | 422147 | Southside Physical Therapy | PT balance, clmt 01 | 2318.00 |
| A26-0109 | 01 | BI | 04/24/2026 | CHK | 422148 | CLAIMANT 01 | Settlement, bodily injury | 6750.00 |
| A26-0109 | 01 | PD | 01/22/2026 | CHK | 421138 | City of Tulsa Police Records | Collision report 2026-003917 | 15.00 |
| A26-0109 | 01 | PD | 01/29/2026 | CHK | 421217 | Tri-County Auto Appraisal | Appraisal, 2021 Equinox | 165.00 |
| A26-0109 | 01 | PD | 02/18/2026 | CHK | 421434 | Sheridan Collision Center | Repairs, 2021 Equinox | 8942.17 |
| A26-0109 | 01 | PD | 02/18/2026 | CHK | 421435 | Route 66 Car Rental | Clmt rental, 17 days | 612.00 |
| A26-0109 | 02 | BI | 04/24/2026 | CHK | 422149 | CLAIMANT 02 | Settlement, bodily injury | 1900.00 |
| A26-0249 | 01 | PD | 02/12/2026 | CHK | 421366 | Tri-County Auto Appraisal | Appraisal, 2020 Corolla | 165.00 |
| A26-0249 | 01 | PD | 03/10/2026 | CHK | 421652 | Sheridan Collision Center | Repairs, 2020 Corolla | 3764.12 |
| A26-0249 | 01 | PD | 03/10/2026 | CHK | 421653 | Route 66 Car Rental | Clmt rental, 8 days | 288.00 |
| A26-0379 | 01 | PD | 03/17/2026 | CHK | 421734 | CLAIMANT 01 | Repairs, 2019 F-150 | 2284.60 |
| A26-0379 | 01 | PD | 03/26/2026 | VOID | 421734 | CLAIMANT 01 | Void, lienholder omitted from check | -2284.60 |
| A26-0379 | 01 | PD | 03/26/2026 | CHK | 421831 | CLAIMANT 01 &amp; Arvest Auto Finance | Reissue, repairs, 2019 F-150 | 2284.60 |
| A26-0532 | 01 | PD | 03/19/2026 | CHK | 421757 | Broken Arrow Police Records | Collision report 26-01822 | 10.00 |
| A26-0625 | 01 | PD | 04/14/2026 | CHK | 422039 | Crawford County Auto Glass | Windshield, 2022 Camry, inv 7716 | 487.35 |
| E24-1368 | 01 | BI | 05/20/2025 | CHK | 418416 | Ridgeway &amp; Tull, P.A. | Defense fees, stmt 1 | 3906.15 |
| E24-1368 | 01 | BI | 10/14/2025 | CHK | 420034 | Ozark Court Reporting | Plaintiff deposition transcript | 612.75 |
| E24-1368 | 01 | BI | 01/13/2026 | CHK | 421034 | Ridgeway &amp; Tull, P.A. | Defense fees, stmt 2 | 3487.25 |
| E24-1368 | 01 | BI | 03/24/2026 | CHK | 421807 | Boston Mountain Mediation | Company half of mediator fee | 1150.00 |
| E24-1368 | 01 | BI | 04/07/2026 | EFT | E91335 | Plaintiff and counsel trust acct | Settlement, all claims | 42500.00 |
| E24-1368 | 01 | BI | 04/17/2026 | CHK | 422076 | Ridgeway &amp; Tull, P.A. | Defense fees, final stmt | 1925.00 |
| E25-1666 | 01 | PD | 03/10/2026 | CHK | 421651 | Wagoner County Court Clerk | Certified copies, small claims file | 18.50 |
| E25-1845 | 01 | PD | 11/18/2025 | CHK | 420421 | CLAIMANT 01 | Settlement, appliances | 2610.00 |
| E25-1845 | 01 | PD | 04/09/2026 | CHK | 421987 | CLAIMANT 01 | Supplemental settlement, heat pump | 1985.00 |
| E25-1972 | 01 | BI | 11/06/2025 | CHK | 420288 | Sooner Forensic Engineering | Clearance measurements, service drop | 1240.00 |
| E25-2143 | 01 | PD | 04/03/2026 | CHK | 421914 | CLAIMANT 01 | Judgment, small claims | 1875.00 |
| E25-2143 | 01 | PD | 04/03/2026 | CHK | 421915 | CLAIMANT 01 | Court costs and interest awarded in judgment | 232.00 |
| E25-2405 | 01 | PD | 12/18/2025 | CHK | 420754 | Green Country Arborists | Tree valuation, 2 pecans | 475.00 |
| E25-2405 | 01 | PD | 02/10/2026 | CHK | 421342 | CLAIMANT 01 | Settlement, pecan trees | 5600.00 |
| E25-2405 | 01 | PD | 04/16/2026 | RCPT | R8052 | Timber Ridge Line Clearance | Contract indemnity reimbursement | -5600.00 |
| E25-2503 | 01 | BI | 04/17/2026 | CHK | 422069 | Washington County Orthopedics | Office visits and therapy, clmt 01 | 1265.00 |
| E25-2503 | 01 | BI | 04/17/2026 | CHK | 422070 | Medicare | Conditional payment reimbursement, clmt 01 | 318.22 |
| E25-2503 | 01 | BI | 04/24/2026 | CHK | 422151 | CLAIMANT 01 | Settlement, bodily injury | 4100.00 |
| E26-0058 | 01 | PD | 01/22/2026 | CHK | 421139 | Three Rivers Building Estimators | Carport roof estimate for Company | 225.00 |
| E26-0058 | 01 | PD | 02/17/2026 | CHK | 421422 | CLAIMANT 01 | Settlement, carport roof | 3480.00 |
| E26-0058 | 01 | PD | 03/23/2026 | RCPT | R8030 | Timber Ridge Line Clearance | 50 pct share of settlement | -1740.00 |
| E26-0092 | 01 | PD | 02/05/2026 | CHK | 421295 | Sooner Forensic Engineering | Motor exam for Company, rpt 26-044 | 1425.00 |
| E26-0092 | 01 | PD | 03/12/2026 | CHK | 421676 | Four State Motor &amp; Pump | Replace 75 hp motor, clmt mill, inv 11862 | 11380.00 |
| E26-0092 | 01 | PD | 04/21/2026 | RCPT | R8060 | Four State Motor &amp; Pump | Refund, core credit on inv 11862 | -640.00 |
| E26-0160 | 01 | PD | 02/12/2026 | CHK | 421365 | Redbud Electric Service | Clmt panel check and repair, inv 5518 | 385.00 |
| E26-0160 | 01 | PD | 04/06/2026 | CHK | 421949 | CLAIMANT 01 | Settlement, appliances and electronics | 3948.75 |
| E26-0172 | 01 | PD | 03/05/2026 | CHK | 421603 | Sooner Forensic Engineering | Origin and cause exam, rpt 26-081 | 1850.00 |
| E26-0172 | 01 | PD | 04/14/2026 | EFT | E91357 | Heartland Mutual Insurance | Subrogation claim HM-77120 | 7810.00 |
| E26-0172 | 01 | PD | 04/14/2026 | CHK | 422038 | CLAIMANT 01 | Homeowner deductible | 1000.00 |
| E26-0204 | 01 | PD | 04/22/2026 | CHK | 422123 | Elm Place Hair Studio | Settlement, equipment and lost appointments | 5630.00 |
| E26-0225 | 01 | PD | 02/26/2026 | CHK | 421525 | Lakeland Pole Inspection | Pole core and decay exam, pole 14-0883 | 900.00 |
| E26-0225 | 01 | PD | 03/19/2026 | CHK | 421749 | CLAIMANT 01 | Settlement, 2020 CR-V repairs and rental | 6418.90 |
| E26-0225 | 01 | PD | 04/24/2026 | RCPT | R8062 | Cherokee Hills Telephone | Joint-owner share, pole 14-0883 | -3209.45 |
| E26-0280 | 01 | PD | 03/16/2026 | CHK | 421722 | CLAIMANT 01 | Settlement, garage opener, modem, dishwasher | 1286.45 |
| E26-0413 | 01 | PD | 03/31/2026 | CHK | 421888 | Neosho Valley Agronomy | Wheat stand and yield evaluation | 650.00 |
| E26-0413 | 01 | PD | 04/21/2026 | CHK | 422119 | CLAIMANT 01 | Settlement, wheat crop damage | 3126.00 |
| E26-0422 | 01 | PD | 04/07/2026 | CHK | 421961 | CLAIMANT 01 | Food and insulin, courtesy payment | 275.00 |
| E26-0456 | 01 | PD | 03/20/2026 | CHK | 421761 | Osage Fire Investigations | Origin and cause, grass fire 2/27 | 1375.00 |

… (20 more rows in the original file)
