# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-26-118\_backout.txt

[Open the file](output/CR-26-118_backout.txt) · text, 14 KB

```
! CR-26-118  CORRECTION OF SWITCH PROGRAMMING          BACK-OUT FILE
! Charleston CS 1000M, customer 0
! Returns the switch to its state before record 001 of
! CR-26-118_correct.txt. 112 records, the same numbers in reverse order.
!
! Use only on the order of the Manager or Senior Switch Technician.
!
! WHOLE BACK-OUT: start at the first record below.
! PART BACK-OUT: if entry stopped at a refused record, start at the first
! record here marked "Undoes" with a LOWER number than the refused one.
! Load the overlay that record belongs to (the LD line above it) first.
!
! SECTION 1, EMERGENCY, IS LAST AND HAS A STOP BEFORE IT. Undoing it
! sends 911 back to a national relay desk with no location. The other
! sections can be backed out and section 1 left corrected.
!
! The fire alarm panel on 4452 calls at 03:00. Enter nothing from 02:55
! until the call has gone.
! ==================================================================
! UNDO SECTION 5  GREER AND STEERING CODES  (records 112 to 064)
! ==================================================================
! Keep to the order, so that the steering table never passes 64.
! Calls to 3700-3799 fail between the removal of code 37 and the return
! of 370 to 379. Do not pause there.
LD 87
! Undoes 112  Steering code 4489 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4489

! Undoes 111  Steering code 4488 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4488

! Undoes 110  Steering code 4487 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4487

! Undoes 109  Steering code 4486 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4486

! Undoes 108  Steering code 4485 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4485

! Undoes 107  Steering code 4484 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4484

! Undoes 106  Steering code 4482 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4482

! Undoes 105  Steering code 4481 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4481

! Undoes 104  Steering code 4480 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4480

! Undoes 103  Steering code 4459 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4459

! Undoes 102  Steering code 4458 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4458

! Undoes 101  Steering code 4457 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4457

! Undoes 100  Steering code 4456 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4456

! Undoes 099  Steering code 4455 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4455

! Undoes 098  Steering code 4454 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4454

! Undoes 097  Steering code 4453 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4453

! Undoes 096  Steering code 4451 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4451

! Undoes 095  Steering code 4450 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4450

! Undoes 094  Steering code 4419 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4419

! Undoes 093  Steering code 4418 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4418

! Undoes 092  Steering code 4416 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4416

! Undoes 091  Steering code 4415 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4415

! Undoes 090  Steering code 4414 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4414

! Undoes 089  Steering code 4413 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4413

! Undoes 088  Steering code 4412 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4412

! Undoes 087  Steering code 4411 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4411

! Undoes 086  Steering code 4410 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 4410

! Undoes 085  449x back to RLI 31
REQ CHG
CUST 0
FEAT CDP
TYPE DSC
DSC 449
RLI 31

! Undoes 084  Steering code 37 removed
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 37

! Undoes 083  Steering code 379 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 379
FLEN 4
DSP LSC
RLI 30

! Undoes 082  Steering code 378 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 378
FLEN 4
DSP LSC
RLI 30

! Undoes 081  Steering code 377 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 377
FLEN 4
DSP LSC
RLI 30

! Undoes 080  Steering code 376 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 376
FLEN 4
DSP LSC
RLI 30

! Undoes 079  Steering code 375 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 375
FLEN 4
DSP LSC
RLI 30

! Undoes 078  Steering code 374 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 374
FLEN 4
DSP LSC
RLI 30

! Undoes 077  Steering code 373 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 373
FLEN 4
DSP LSC
RLI 30

! Undoes 076  Steering code 372 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 372
FLEN 4
DSP LSC
RLI 30

! Undoes 075  Steering code 371 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 371
FLEN 4
DSP LSC
RLI 30

! Undoes 074  Steering code 370 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 370
FLEN 4
DSP LSC
RLI 30

****
LD 86
! Undoes 073  RLI 33 removed
REQ OUT
CUST 0
FEAT RLB
RLI 33

! Undoes 072  DMI 11 back to DEL 1, INST 8645553
REQ CHG
CUST 0
FEAT DGT
DMI 11
DEL 1
INST 8645553

! Undoes 071  DMI 10 back to deleting one digit
REQ CHG
CUST 0
FEAT DGT
DMI 10
DEL 1

! Undoes 070  DMI 12 back to dropping four digits
REQ CHG
CUST 0
FEAT DGT
DMI 12
DEL 4
INST X
CTYP NPA

! Undoes 069  DMI 14 back to Dorchester Road digits
REQ CHG
CUST 0
FEAT DGT
DMI 14
INST 84355508

! Undoes 068  RLI 32 restored
REQ NEW
CUST 0
FEAT RLB
RLI 32
ENTR 0
ROUT 1
DMI 14

****
LD 87
! Undoes 067  Steering code 463 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 463
FLEN 4
DSP LSC
RLI 32

! Undoes 066  Steering code 462 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 462
FLEN 4
DSP LSC
RLI 32

! Undoes 065  Steering code 461 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 461
FLEN 4
DSP LSC
RLI 32

! Undoes 064  Steering code 460 restored
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 460
FLEN 4
DSP LSC
RLI 32

****
! ==================================================================
! UNDO SECTION 4  NUMBER TRANSLATION  (records 063 to 013)
! ==================================================================
! This reopens 900, 976 and dial-around calling.
LD 90
! Undoes 063  988 service code removed
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE SPN
SPN 988

! Undoes 062  Exchange 988 restored
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 988
RLI 2

! Undoes 061  1010 restored
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE SPN
SPN 1010
FLEN 0
RLI 1

! Undoes 060  Exchange 976 restored
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 976
RLI 2

! Undoes 059  1900 restored
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1900
RLI 20

! Undoes 058  1849 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1849
RLI 20

! Undoes 057  1829 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1829
RLI 20

! Undoes 056  1721 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1721
RLI 20

! Undoes 055  1658 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1658
RLI 20

! Undoes 054  1942 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1942
RLI 20

! Undoes 053  1873 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1873
RLI 20

! Undoes 052  1825 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1825
RLI 20

! Undoes 051  1782 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1782
RLI 20

! Undoes 050  1753 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1753
RLI 20

! Undoes 049  1742 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1742
RLI 20

! Undoes 048  1683 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1683
RLI 20

! Undoes 047  1672 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1672
RLI 20

! Undoes 046  1639 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1639
RLI 20

! Undoes 045  1587 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1587
RLI 20

! Undoes 044  1584 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1584
RLI 20

! Undoes 043  1581 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1581
RLI 20

! Undoes 042  1579 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1579
RLI 20

! Undoes 041  1548 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1548
RLI 20

! Undoes 040  1474 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1474
RLI 20

! Undoes 039  1468 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1468
RLI 20

! Undoes 038  1437 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1437
RLI 20

! Undoes 037  1431 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1431
RLI 20

! Undoes 036  1428 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1428
RLI 20

! Undoes 035  1382 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1382
RLI 20

! Undoes 034  1368 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1368
RLI 20

! Undoes 033  1367 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1367
RLI 20

! Undoes 032  1365 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1365
RLI 20

! Undoes 031  1354 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1354
RLI 20

! Undoes 030  1343 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1343
RLI 20

! Undoes 029  1263 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1263
RLI 20

! Undoes 028  1257 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1257
RLI 20

! Undoes 027  1249 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1249
RLI 20

! Undoes 026  1236 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1236
RLI 20

! Undoes 025  1684 back to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1684
RLI 41

! Undoes 024  1670 back to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1670
RLI 41

! Undoes 023  1340 back to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1340
RLI 41

! Undoes 022  1844 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1844
RLI 20

! Undoes 021  1833 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1833
RLI 20

! Undoes 020  Area code 821 removed
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 821

! Undoes 019  Exchange 821 restored
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 821
RLI 2

! Undoes 018  1821 back to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1821
RLI 20

! Undoes 017  1864 back to RLI 22
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1864
RLI 22

! Undoes 016  Area code 854 removed
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 854

! Undoes 015  Exchange 854 restored
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 854
RLI 2

! Undoes 014  1854 back to RLI 1, denial of 976 removed
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1854
RLI 1
SDRR DENY
DENY X976

! Undoes 013  1843 back to RLI 1
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1843
RLI 1

****
! ==================================================================
! UNDO SECTION 3  ROUTE LISTS AND DIGITS, OFF-NET CALLS  (records 012 to 005)
! ==================================================================
! This puts toll-free back on the Coastal circuit, which stops for good
! at 17:00 on Friday 20 November.
LD 86
! Undoes 012  RLI 23 removed
REQ OUT
CUST 0
FEAT RLB
RLI 23

! Undoes 011  RLI 3 removed
REQ OUT
CUST 0
FEAT RLB
RLI 3

! Undoes 010  DMI 8 back to dropping the 1 only
REQ CHG
CUST 0
FEAT DGT
DMI 8
INST X

! Undoes 009  RLI 40: Fallline DMI 4, Tidewater FRL 2
REQ CHG
CUST 0
FEAT RLB
RLI 40
ENTR 0
DMI 4
ENTR 1
FRL 2

! Undoes 008  RLI 25: first choice back to Coastal route 5, DMI 8
REQ CHG
CUST 0
FEAT RLB
RLI 25
ENTR 0
ROUT 5
DMI 8

! Undoes 007  RLI 22: Fallline back to DMI 0
REQ CHG
CUST 0
FEAT RLB
RLI 22
ENTR 1
DMI 0

! Undoes 006  RLI 20: Fallline off in schedule 3. Tidewater FRL 3, DMI 1
REQ CHG
CUST 0
FEAT RLB
RLI 20
ENTR 0
TOD X3
ENTR 1
FRL 3
DMI 1

! Undoes 005  RLI 1: Greer back as fourth choice
REQ CHG
CUST 0
FEAT RLB
RLI 1
ENTR 3
ROUT 20
FRL 1
DMI 7

****
! ==================================================================
! UNDO SECTION 2  CLASS LEVEL  (records 004 to 004)
! ==================================================================
LD 87
! Undoes 004  Class 4 back to FRL 3
REQ CHG
CUST 0
FEAT NCTL
NCOS 4
FRL 3

****
! STOP. Do not go on to section 1 unless you were told in so many words
! to undo the emergency correction. If not, go straight to the data
! dump at the end of the file.
! ==================================================================
! UNDO SECTION 1  EMERGENCY CALLING  (records 003 to 001)
! ==================================================================
LD 24
! Undoes 003  911 without the 9 back to route 12, alert back to 4410
REQ CHG
TYPE ESA
CUST 0
ESDN 911
ESRT 12
OSDN 4410

****
LD 90
! Undoes 002  9-911 back to RLI 1
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE SPN
SPN 911
RLI 1

****
LD 86
! Undoes 001  RLI 4 as it was: route 2 at FRL 1, Fallline as third choice
REQ CHG
CUST 0
FEAT RLB
RLI 4
ENTR 1
FRL 1
ENTR 2
ROUT 12

****
! ==================================================================
! DATA DUMP
! ==================================================================
LD 43
EDD
****
! Look for CONFIG DATA DUMP COMPLETE. Repeat if OVL429 comes back.
! END OF FILE
```

## CR-26-118\_changes.xlsx

[Open the file](output/CR-26-118_changes.xlsx) · Excel workbook, 29 KB

**Sheet: Corrections**

| CR-26-118  Corrections, Charleston CS 1000M, customer 0 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 112 records, in the order of entry. "Record" is the number in the entry file; the back-out file uses the same numbers. Present values are from the print-outs of November 11, 2026. |   |   |   |   |   |   |   |   |
| FRL: the class a caller must have to use the route. DMI: the digit table applied on that route. RLI: the route list. |   |   |   |   |   |   |   |   |
| Record | Overlay | Item | Prompt | Present value | Corrected value | Reason | Basis | Ticket |
| Section 1. Emergency calling |   |   |   |   |   |   |   |   |
| 1 | LD 86 | Route list 4, entry 1 (route 2) | FRL | 1 | 0 | Class 0 telephones could not use the second route for 911 or the free service codes. | TS-114 s.3, s.4, s.6 |   |
| 1 | LD 86 | Route list 4, entry 2 | Entry | Route 12, FRL 0, DMI 0 | Removed | Fallline does not carry three-digit codes, and takes 911 only to its relay desk with no location. | TS-114 s.4, s.6; Fallline sheet |   |
| 2 | LD 90 | Special number 911 (dialed 9-911) | RLI | 1 | 4 | List 1 refused class 0, marked 911 as a ten-digit number on Tidewater, sent 1911 to Fallline, and fell over to Greer, whose emergency center does not answer for Charleston. | TS-114 s.6; Tidewater sheet; TS-109 s.3 |   |
| 3 | LD 24 | Direct-dialed 911 (ESA) | ESRT | 12 | 1 | Every 911 call dialed without the 9 was going to Fallline's national relay desk with no location, at \$75.00 a call. Tidewater delivers to Charleston County with the location. | TS-114 s.6; carrier sheets |   |
| 3 | LD 24 | Direct-dialed 911 (ESA) | OSDN | 4410 | 2199 | 4410 left for Greer on 6 November and is not on this switch, so no alert was being raised. 2199 is the display telephone in the control room, staffed around the clock. 2190 beside it has no display. | TS-114 s.6; Sullivan 6 Nov; station export |   |
| Section 2. Class level |   |   |   |   |   |   |   |   |
| 4 | LD 87 | Class of service 4 | FRL | 3 | 4 | Each class earns the FRL of the same number. At 3, the Customs liaison desks were refused Canada. | TS-114 s.3 | T26-3314 |
| Section 3. Route lists and digits, calls off the network |   |   |   |   |   |   |   |   |
| 5 | LD 86 | Route list 1, entry 3 | Entry | Route 20, FRL 1, DMI 7 | Removed | Local calls use routes 1, 2 and 12 only. This was also the path that let Charleston 911 reach Greer. | TS-114 s.4, s.6 |   |
| 6 | LD 86 | Route list 20, entry 0 (route 12) | TOD 3 (22:00 to 05:59) | OFF | ON | The overnight long distance restriction was withdrawn on 1 July 2025. | TS-114 s.4 | T26-3311 |
| 6 | LD 86 | Route list 20, entry 1 (route 1) | FRL | 3 | 6 | Toll overflow to Tidewater is for class 6 and above, at about six times the Fallline rate. | TS-114 s.4 |   |
| 6 | LD 86 | Route list 20, entry 1 (route 1) | DMI | 1 | 2 | Tidewater refuses a leading 1. DMI 2 removes it. | Tidewater sheet | T26-3311 |
| 7 | LD 86 | Route list 22, entry 1 (route 12) | DMI | 0 | 5 | Fallline answers ten digits with 484. DMI 5 puts the 1 in front. | Fallline sheet |   |
| 8 | LD 86 | Route list 25, entry 0 | ROUT | 5 | 12 | Toll-free was still on the Coastal circuit, which stops at 17:00 on 20 November. | TS-114 s.4; Coastal letter 3 Nov |   |
| 8 | LD 86 | Route list 25, entry 0 | DMI | 8 | 0 | Fallline wants 1 and ten digits. DMI 8 took the 1 off. | Fallline sheet |   |
| 9 | LD 86 | Route list 40, entry 0 (route 12) | DMI | 4 | 0 | Fallline wants 011 as dialed and answers 404 without it. DMI 4 itself is correct for Tidewater and is left alone. | Fallline sheet; Tidewater sheet | T26-3312 |
| 9 | LD 86 | Route list 40, entry 1 (route 1) | FRL | 2 | 6 | Classes 2 to 4 were allowed overseas calls on Tidewater, at the higher rate. | TS-114 s.3, s.4 | T26-3318 |
| 10 | LD 86 | Digit table 8 | INST | (none) | 9 | Greer wants 9 and ten digits and does not strip a 1. The digit table is full, so number 8, idle once list 25 leaves Coastal, is reused. DEL stays 1. | Carlson 10 Nov; TS-109 s.4 | T26-3316 |
| 11 | LD 86 | Route list 3 | Whole list | (none) | Route 1 FRL 1 DMI 2; route 2 FRL 1 DMI 2; route 12 FRL 1 DMI 0 | Same routes as list 1, with the 1 taken off for Tidewater and kept for Fallline. One list cannot serve both dialing forms. | TS-114 s.4, s.5; carrier sheets | T26-3307 |
| 12 | LD 86 | Route list 23 | Whole list | (none) | Route 20 FRL 2 DMI 8; route 12 FRL 3 DMI 0; route 1 FRL 6 DMI 2 | Same routes as list 22 for the 1 + ten digit form. | TS-114 s.4, s.5; Carlson 10 Nov | T26-3316 |
| Section 4. Number translation |   |   |   |   |   |   |   |   |
| 13 | LD 90 | Area code 1843 | RLI | 1 | 3 | List 1 sent the 1 on to Tidewater, which refuses it. | TS-114 s.5; Tidewater sheet | T26-3307 |
| 14 | LD 90 | Area code 1854 | RLI | 1 | 3 | List 1 sent the 1 on to Tidewater, which refuses it. | TS-114 s.5; Tidewater sheet | T26-3308 |
| 14 | LD 90 | Area code 1854 | SDRR | NONE | DENY 976 | Pay-per-call was open by this form of dialing. | TS-114 s.5 |   |
| 15 | LD 90 | Exchange 854 | Code | RLI 2 | Removed | It blocks area code 854. Ten-digit local dialing must work; seven-digit is a convenience only. | TS-114 s.5 | T26-3308 |
| 16 | LD 90 | Area code 854 | Code | (none) | RLI 1, 976 denied | Ten-digit calls to 854 did not translate. | TS-114 s.4, s.5 | T26-3308 |
| 17 | LD 90 | Area code 1864 | RLI | 22 | 23 | List 22 sent 9 1 864 to Greer, which turns away a 1 after the 9. | TS-114 s.5; Carlson 10 Nov | T26-3316 |
| 18 | LD 90 | Area code 1821 | RLI | 20 | 23 | 821 is the overlay of 864 and serves the same area as Greer. | TS-114 s.4 |   |
| 19 | LD 90 | Exchange 821 | Code | RLI 2 | Removed | It blocks area code 821, as 854 does above. | TS-114 s.5 |   |
| 20 | LD 90 | Area code 821 | Code | (none) | RLI 22 | Upstate numbers must work as ten digits as well as with the 1. | TS-114 s.4, s.5 |   |
| 21 | LD 90 | Area code 1833 | RLI | 20 | 25 | Toll-free, filed as United States toll. Class 1 and 2 were refused. | TS-114 s.4 | T26-3315 |
| 22 | LD 90 | Area code 1844 | RLI | 20 | 25 | Toll-free, filed as United States toll. Class 1 and 2 were refused. | TS-114 s.4 |   |
| 23 | LD 90 | Area code 1340 | RLI | 41 | 20 | U.S. Virgin Islands: a United States territory, filed as a foreign country. | TS-114 s.4 | T26-3329 |
| 24 | LD 90 | Area code 1670 | RLI | 41 | 20 | Northern Mariana Islands: a United States territory, filed as a foreign country. | TS-114 s.4 |   |
| 25 | LD 90 | Area code 1684 | RLI | 41 | 20 | American Samoa: a United States territory, filed as a foreign country. | TS-114 s.4 |   |
| 26 | LD 90 | Area code 1236 | RLI | 20 | 42 | British Columbia, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 27 | LD 90 | Area code 1249 | RLI | 20 | 42 | Ontario, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 28 | LD 90 | Area code 1257 | RLI | 20 | 42 | British Columbia, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 29 | LD 90 | Area code 1263 | RLI | 20 | 42 | Quebec, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 30 | LD 90 | Area code 1343 | RLI | 20 | 42 | Ontario, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 31 | LD 90 | Area code 1354 | RLI | 20 | 42 | Quebec, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 32 | LD 90 | Area code 1365 | RLI | 20 | 42 | Ontario, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 33 | LD 90 | Area code 1367 | RLI | 20 | 42 | Quebec, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 34 | LD 90 | Area code 1368 | RLI | 20 | 42 | Alberta, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 35 | LD 90 | Area code 1382 | RLI | 20 | 42 | Ontario, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 36 | LD 90 | Area code 1428 | RLI | 20 | 42 | New Brunswick, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 37 | LD 90 | Area code 1431 | RLI | 20 | 42 | Manitoba, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 38 | LD 90 | Area code 1437 | RLI | 20 | 42 | Ontario, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 | T26-3314 |
| 39 | LD 90 | Area code 1468 | RLI | 20 | 42 | Quebec, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 40 | LD 90 | Area code 1474 | RLI | 20 | 42 | Saskatchewan, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 41 | LD 90 | Area code 1548 | RLI | 20 | 42 | Ontario, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 42 | LD 90 | Area code 1579 | RLI | 20 | 42 | Quebec, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 43 | LD 90 | Area code 1581 | RLI | 20 | 42 | Quebec, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 44 | LD 90 | Area code 1584 | RLI | 20 | 42 | Manitoba, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |
| 45 | LD 90 | Area code 1587 | RLI | 20 | 42 | Alberta, Canada. Filed as United States, so class 3 could call it. | TS-114 s.3, s.4 |   |

… (68 more rows in the original file)

**Sheet: Test calls**

| CR-26-118  Test calls |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A to G are to be placed in the window unless marked. Read the route and the digits from the call record or a trunk trace, not from what is heard. A test passes when both match. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Numbers are from the tickets, or examples. Any number of the same kind may be used instead; only the last digits change. The stations are suggestions: any station of the same class will do. At this hour, choose numbers that a recording or an open office answers. "Number type" is the marking … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | When | Class | Calling station | Dial | Kind of call | Route list | Routes taken out first | Route it should use | Digits leaving the switch | Number type | What should happen | Proves | Result and initials |
| A. Emergency. At STOP 2, right after section 1. Agree the time with the 9-1-1 Center and the control room first |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Stop 2 | 0 | 2100, main lobby | 911 | Emergency, without the 9 | ESA | — | 1 Tidewater downtown | 911 | Unknown | County center answers, reads back Concord Street and 843-555-2100 or the number the calling number table gives it. Alert shows on 2199 | Rec 3 |   |
| 2 | Stop 2 | 0 | 2100, main lobby | 9 911 | Emergency, with the 9 | List 4 | — | 1 Tidewater downtown | 911 | Unknown | As test 1. Write down whether 2199 alerts. The print-outs do not settle that | Rec 1, 2 |   |
| 3 | By arrangement | 0 | 5100, driver lobby, Hobcaw | 911 | Emergency from Hobcaw | ESA | — | 1 Tidewater downtown | 911 | Unknown | Center reads back the Hobcaw location. Alert on 2199. Needs a person at the telephone | Rec 3 |   |
| 4 | By arrangement | 0 | 6000, lobby, Filbin Creek | 911 | Emergency from Filbin Creek | ESA | — | 1 Tidewater downtown | 911 | Unknown | Center reads back the Filbin Creek location. Alert on 2199. Needs a person at the telephone | Rec 3 |   |
| B. Local and toll-free |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Window | 1 | 2105, conference room, HQ 1st floor | 9 843 722 5100 | Local, ten digits | List 1 | — | 1 Tidewater downtown | 8437225100 | National | Rings or recording at the far end | Rec 5 |   |
| 6 | Window | 1 | 2105, conference room, HQ 1st floor | 9 1 843 722 5100 | Local, 1 + ten digits | List 3 | — | 1 Tidewater downtown | 8437225100 | National | Rings or recording at the far end | Rec 11, 13. T26-3307 |   |
| 7 | Window | 1 | 2105, conference room, HQ 1st floor | 9 854 333 5100 | Local overlay, ten digits | List 1 | — | 1 Tidewater downtown | 8543335100 | National | Rings or recording at the far end | Rec 15, 16. T26-3308 |   |
| 8 | Window | 1 | 2105, conference room, HQ 1st floor | 9 1 854 333 5100 | Local overlay, 1 + ten digits | List 3 | — | 1 Tidewater downtown | 8543335100 | National | Rings or recording at the far end | Rec 11, 14 |   |
| 9 | Window | 1 | 2105, conference room, HQ 1st floor | 9 722 5100 | Local, seven digits | List 2 | — | 1 Tidewater downtown | 8437225100 | National | Rings or recording at the far end | Left as found |   |
| 10 | Window | 1 | 2105, conference room, HQ 1st floor | 9 1 833 222 0177 | Toll-free | List 25 | — | 12 Fallline | 18332220177 | Not looked at | Rings or recording at the far end | Rec 8, 21. T26-3315 |   |
| 11 | Window | 1 | 2105, conference room, HQ 1st floor | 9 1 800 555 0199 | Toll-free, formerly on Coastal | List 25 | — | 12 Fallline | 18005550199 | Not looked at | Rings or recording at the far end | Rec 8 |   |
| 12 | Window | 0 | 2100, main lobby | 9 843 577 0100 | Local from a House telephone | List 1 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | T26-3319. Correct for class 0 |   |
| C. Upstate |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | Window | 2 | 2026, conference room, Annex | 9 864 222 5100 | Upstate, ten digits | List 22 | — | 20 Greer tie | 98642225100 | Not looked at | Rings or recording at the far end | Left as found |   |
| 14 | Window | 2 | 2026, conference room, Annex | 9 1 864 222 5100 | Upstate, 1 + ten digits | List 23 | — | 20 Greer tie | 98642225100 | Not looked at | Rings or recording at the far end | Rec 10, 12, 17. T26-3316 |   |
| 15 | Window | 2 | 2026, conference room, Annex | 9 821 222 5100 | Upstate overlay, ten digits | List 22 | — | 20 Greer tie | 98212225100 | Not looked at | Rings or recording at the far end | Rec 19, 20 |   |
| 16 | Window | 2 | 2026, conference room, Annex | 9 1 821 222 5100 | Upstate overlay, 1 + ten digits | List 23 | — | 20 Greer tie | 98212225100 | Not looked at | Rings or recording at the far end | Rec 12, 18 |   |
| 17 | Window | 1 | 2105, conference room, HQ 1st floor | 9 864 222 5100 | Upstate from class 1 | List 22 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Correct for class 1 |   |
| D. Long distance. The window falls in the night schedule, so D also proves the night restriction is gone |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | Window | 3 | 2591, conference room, HQ 2nd floor | 9 1 404 222 0180 | United States | List 20 | — | 12 Fallline | 14042220180 | Not looked at | Rings or recording at the far end. Must be placed between 22:00 and 05:59 | Rec 6. T26-3311 |   |
| 19 | Window | 3 | 2591, conference room, HQ 2nd floor | 9 1 340 222 0130 | U.S. territory | List 20 | — | 12 Fallline | 13402220130 | Not looked at | Rings or recording at the far end | Rec 23. T26-3329 |   |
| 20 | Window | 2 | 2026, conference room, Annex | 9 1 404 222 0180 | United States from class 2 | List 20 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Correct for class 2 |   |
| 21 | Window | 4 | 6121, Customs Liaison, Filbin Creek | 9 1 416 222 0119 | Canada | List 42 | — | 12 Fallline | 14162220119 | Not looked at | Rings or recording at the far end. Needs a person at Filbin Creek | Rec 4. T26-3314 |   |
| 22 | Window | 4 | 6121, Customs Liaison, Filbin Creek | 9 1 437 222 0119 | Canada, newer area code | List 42 | — | 12 Fallline | 14372220119 | Not looked at | Rings or recording at the far end. Needs a person at Filbin Creek | Rec 4, 38 |   |
| 23 | Window | 3 | 2591, conference room, HQ 2nd floor | 9 1 437 222 0119 | Canada from class 3 | List 42 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 38 |   |
| 24 | Window | 5 | 2310, Vessel Planning, HQ 3rd floor | 9 1 876 222 0119 | Other country, 1 + ten digits | List 41 | — | 12 Fallline | 18762220119 | Not looked at | Rings or recording at the far end | Left as found |   |
| 25 | Window | 5 | 2310, Vessel Planning, HQ 3rd floor | 9 1 829 222 0119 | Other country, newer area code | List 41 | — | 12 Fallline | 18292220119 | Not looked at | Rings or recording at the far end | Rec 57 |   |
| 26 | Window | 3 | 2591, conference room, HQ 2nd floor | 9 1 829 222 0119 | Other country from class 3 | List 41 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 57 |   |
| 27 | Window | 5 | 2310, Vessel Planning, HQ 3rd floor | 9 011 31 10 222 4567 | Overseas | List 40 | — | 12 Fallline | 01131102224567 | Not looked at | Rings or recording at the far end | Rec 9. T26-3312 |   |
| 28 | Window | 3 | 2591, conference room, HQ 2nd floor | 9 011 44 20 2222 0101 | Overseas from class 3 | List 40 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 9. T26-3318 |   |
| E. Service codes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 | Window | 0 | 2100, main lobby | 9 988 | Crisis line | List 4 | — | 1 Tidewater downtown | 988 | Unknown | Answered. Say it is a line test and hang up | Rec 62, 63. T26-3321 |   |
| 30 | Window | 0 | 2100, main lobby | 9 211 | Free service code | List 4 | — | 1 Tidewater downtown | 211 | Unknown | Answered or carrier recording | Rec 1 |   |
| 31 | Window | 3 | 2591, conference room, HQ 2nd floor | 9 411 | Directory assistance | List 6 | — | 1 Tidewater downtown | 411 | Unknown | Answered | Left as found |   |
| 32 | Window | 1 | 2105, conference room, HQ 1st floor | 9 411 | Directory assistance from class 1 | List 6 | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Correct for class 1 |   |
| 33 | Window | 0 | 2100, main lobby | 9 611 | Repair desk | List 45 | — | 12 Fallline | 18335550142 | Not looked at | Repair desk or its recording | Left as found |   |
| F. Calls that must not go through |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 | Window | 6 | 2523, training room, Annex | 9 1 900 222 0119 | 900 number | Not translated | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 59 |   |
| 35 | Window | 6 | 2523, training room, Annex | 9 976 0119 | 976, seven digits | Not translated | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 60 |   |
| 36 | Window | 6 | 2523, training room, Annex | 9 843 976 0119 | 976, ten digits | Denied | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Left as found |   |
| 37 | Window | 6 | 2523, training room, Annex | 9 854 976 0119 | 976, ten digits, overlay | Denied | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 16 |   |
| 38 | Window | 6 | 2523, training room, Annex | 9 1 854 976 0119 | 976, 1 + ten digits, overlay | Denied | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 14 |   |
| 39 | Window | 6 | 2523, training room, Annex | 9 1010 288 1 404 222 0180 | Dial-around | Not translated | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 61 |   |
| G. Greer, Dillon and Dorchester Road |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 | Window | 3 | 2591, conference room, HQ 2nd floor | 4423 | Relocated extension | List 31 | — | 20 Greer tie | 3823 | Not looked at | Rings 3823 | Rec 71. T26-3326 |   |
| 41 | Window | 3 | 2591, conference room, HQ 2nd floor | 4412 | Relocated extension | List 31 | — | 20 Greer tie | 3812 | Not looked at | Rings 3812 | Rec 88. T26-3327 |   |
| 42 | Window | 3 | 2591, conference room, HQ 2nd floor | 4455 | Relocated extension | List 31 | — | 20 Greer tie | 3855 | Not looked at | Rings 3855 | Rec 99. T26-3327 |   |
| 43 | Window | 3 | 2591, conference room, HQ 2nd floor | 4488 | Relocated extension | List 31 | — | 20 Greer tie | 3888 | Not looked at | Rings 3888 | Rec 111. T26-3328 |   |
| 44 | Window | 3 | 2591, conference room, HQ 2nd floor | 4493 | Relocated extension, 449x | List 33 | — | 20 Greer tie | 3793 | Not looked at | Rings 3793 | Rec 69, 70, 73, 85. T26-3336 |   |
| 45 | Window | 3 | 2591, conference room, HQ 2nd floor | 4410 | Old gatehouse number | List 31 | — | 20 Greer tie | 3810 | Not looked at | Rings 3810, or the Greer intercept recording | Rec 86 |   |
| 46 | Window | 3 | 2591, conference room, HQ 2nd floor | 3712 | Greer extension | List 30 | — | 20 Greer tie | 3712 | Not looked at | As before the change | Rec 74 to 84 |   |
| 47 | Window | 3 | 2591, conference room, HQ 2nd floor | 4701 | Dillon rail ramp | List 34 | — | 20 Greer tie | 4701 | Not looked at | As before the change | Left as found |   |
| 48 | Window | 3 | 2591, conference room, HQ 2nd floor | 4601 | Dorchester Road, closed | Not translated | — | None | None. Refused at the switch | n/a | Refused. No trunk is taken | Rec 64 to 68 |   |
| 49 | Window | 3 | 2591, conference room, HQ 2nd floor | 4417 | Freight elevator, HQ | Station | — | None. Stays in the switch | None | n/a | Rings in the elevator | Kept in Charleston |   |

… (23 more rows in the original file)

**Sheet: Tickets**

| CR-26-118  Disposition of open tickets |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All 18 tickets in the export of November 11, 2026. Thirteen are corrected by this change, two are not faults and can be closed now, and three go to other queues. |   |   |   |   |   |   |   |   |
| Call the reporter back on Monday, November 16 before closing a corrected ticket. |   |   |   |   |   |   |   |   |
| Ticket | Station | Class | Reported | Disposition | Finding | Records | Action | What to tell the caller |
| T26-3307 | 2044 | 3 | 843 with the 1 fails | Corrected | List 1 passed the 1 on to Tidewater, which refuses it. | 11, 13 | Close when test 6 passes | Both ways of dialing work. No need to drop the 1. |
| T26-3308 | 5140 | 3 | 854 in ten digits fails | Corrected | Exchange 854 blocked area code 854. 1854 was in the table, but Tidewater refused its 1 as well, so the advice to dial 1 854 did not work either. | 14, 15, 16 | Close when test 7 and 8 passes | Dial 854 numbers with or without the 1. Seven-digit calls to 843-854 numbers now need the 843. |
| T26-3311 | 5222 | 3 | Long distance stops at 22:00 | Corrected | Fallline was switched off in list 20 from 22:00 to 05:59, a leftover of the restriction withdrawn in July 2025. Not a carrier outage. | 6 | Close when test 18 passes | Long distance works at all hours. |
| T26-3312 | 2310 | 5 | Rotterdam: number not found | Corrected | The 011 was being taken off for Fallline, which needs it. The contractor's proposal, DMI 4 to delete 0, would have broken the Tidewater route, which needs it off. | 9 | Close when test 27 passes | Dial overseas as usual. |
| T26-3314 | 6121 | 4 | Toronto 416 blocked, 437 goes through | Corrected | Two faults. Class 4 earned only FRL 3, and 437 with 28 other Canadian codes was filed as United States. The proposal to move Canada to list 20 would have opened it to class 3. | 4, 26 to 54 | Close when test 21 and 22 passes | All of Canada works from the Customs liaison desks. |
| T26-3315 | 5214 | 1 | Toll-free 833 fails | Corrected | 833 and 844 were filed as long distance, which class 1 may not call. | 8, 21, 22 | Close when test 10 passes | Toll-free numbers work. |
| T26-3316 | 5333 | 2 | 864 with the 1 fails | Corrected | Not the same as 3307. This call goes by Greer, which turns away a 1 after the 9. | 10, 12, 17 | Close when test 14 passes | Both ways of dialing work. |
| T26-3318 | 5140 | 3 | Wants to call England | No fault. Class 3 does not allow it | Overseas needs class 5. Before this change the Tidewater entry in list 40 was open to class 2 and above, so the print-outs do not explain the fast busy the caller heard. Record 9 closes that entry, and the call will be refused by design. | 9 | Close now. Test 28 confirms the refusal | If the work calls for it, the department head may ask for class 5 on form TS-20. |
| T26-3319 | 2100 | 0 | Taxi from the lobby telephone | No fault. Working as the standard intends | House telephones reach extensions, emergency and free service codes only. Not raised to class 1. | None | Close now | The front desk can place the call for a visitor. |
| T26-3321 | 2266 | 3 | 988 does nothing | Corrected | 988 was never entered. The record was refused because exchange 988 was in the way. | 62, 63 | Close when test 29 passes | The poster may say: dial 9, then 988. It works from every telephone, lobbies included. |
| T26-3322 | 6230 | 1 | Crackling, worse in rain | Not programming. Refer to repair | Noise that follows the weather points to wet cable or a bad joint on the line to Warehouse 6. | None | Stays open. Assign to station repair to test the pair | A technician will test the line. |
| T26-3326 | 2044 | 3 | 4423: not in service | Corrected | Charleston sent 38423 in place of 3823. Not a Greer problem. | 71, 72 | Close when test 40 passes | Keep dialing 4423, or dial 3823. |
| T26-3327 | 2266 | 3 | 4412 and 4455 dead | Corrected | Not steered to Greer. The three "old sets" are the freight elevator (4417), the fire alarm panel (4452) and the tide gauge (4483). They are in service and stay. | 71, 86 to 103 | Close when test 41 and 42 passes | Keep dialing the old numbers. |
| T26-3328 | 2310 | 5 | Cannot reach 4488 | Corrected | Same cause as 3327, in the 448x numbers. | 71, 104 to 112 | Close when test 43 passes | Keep dialing 4488, or dial 3888. |
| T26-3329 | 2044 | 3 | St. Thomas fails | Corrected | 340 is the U.S. Virgin Islands, a United States territory, filed as a foreign country. Class 3 is enough. No TS-20 is needed. | 23 | Close when test 19 passes | Dial 9 1 340 as before. |
| T26-3331 | 5140 | 3 | Wants a one-button key | Outside this change | A key on a telephone is a station record. | None | Stays open. Move to the station work queue | It will be handled as an ordinary request. |
| T26-3333 | 5214 | 1 | Wrong name on the display | Outside this change | The display name belongs to the station record and was not moved with the desks. | None | Stays open. Move to the station work queue | It will be handled as an ordinary request. |
| T26-3336 | 2266 | 3 | 4493 reached nobody | Corrected | 449x became 379x at Greer, not 389x. Charleston treated it like the rest of the block. Not a Greer problem. | 69, 70, 73, 85 | Close when test 44 passes | Keep dialing 4493, or dial 3793. |

**Sheet: Open points and limits**

| CR-26-118  Open points, items left as found, and table space |   |   |
|---|---|---|
| Item | What was found | What was done or is needed |
| Open points, for a decision or a check |   |   |
| 911 dialed as 9-911: alert at 2199 | The alert belongs to the direct-dialed record (LD 24). The print-outs do not show whether 9-911 raises it too. | Test 2 will show. If it does not, TS-114 section 6 is not met for that form of dialing, and TS-109 gives no prompt that would mend it. Refer to the switch vendor. |
| 911 dialed without the 9: one route only | LD 24 takes one route. If all 46 downtown circuits are busy or down, the direct form has no fall-back. 9-911 has one. | Within TS-114, which asks for a second route only with the access code. Tell staff that 9-911 is the second try. |
| United States area codes not in the table at all | From trade knowledge, with no current list here to check against: 283, 357, 436, 457, 471, 483, 621, 686, 729, 738, 748. | Not entered. Check against the numbering administrator's current list. Those in service should be added to list 20 as a later change; until then they cannot be dialed. |
| 821 as the overlay of 864 | Also from trade knowledge. The folder names only 864 and 854 in tickets, and the standard says "area codes serving the Greer terminal". | Entered as upstate (records 18 to 20). Greer can confirm before Sunday. |
| Left as found, on purpose |   |   |
| Stations 4417, 4452, 4483 | Freight elevator, fire alarm panel and tide gauge modem. In service in Charleston, and on the station export. | Kept. No steering code, so they ring here. |
| Station 3561, Pilots Liaison, Annex | A Charleston station inside the Greer block. The steering codes already go around it. | Kept. 3561 cannot be reached at Greer. Station records are outside this change. |
| Digit table 4 | Takes the 011 off. | Correct for Tidewater (list 40, entry 1). Not changed. |
| Route lists 2, 6, 30, 34, 41, 42, 45 | Seven-digit local, 411, Greer, Dillon, other countries, Canada, repair desk. | Checked against TS-114 and the carrier sheets. They agree. |
| Coastal, route 5 | No route list uses it after record 8. | Trunk records are outside this change. Remove the route and circuit equipment after November 20. |
| Classes of individual stations | Nine stations are class 6, among them a training room (2523). | Set by department heads on TS-20. Not changed. |
| ESN data block | Table limits. | Not to be changed before the processor is replaced in March 2027 (TS-109 s.4). |
| Table space after the change |   |   |
| Digit tables (MXDM 16) | 16 of 16 before, 16 of 16 after. | Full. Three idle tables were reused: 8 (Coastal), 12 (not in use), 14 (Dorchester Road). |
| Steering codes (MXSC 64) | 50 before, 64 after: 4 removed, ten 37x folded into one, 27 added. | Full. Any new steering code needs one taken out first. |
| Route lists (MXRL 64) | 15 before, 17 after, counting only lists that hold entries. | Room to spare. |

## CR-26-118\_correct.txt

[Open the file](output/CR-26-118_correct.txt) · text, 17 KB

```
! CR-26-118  CORRECTION OF SWITCH PROGRAMMING          ENTRY FILE
! Charleston CS 1000M, customer 0
! Window: Sunday 15 November 2026, 01:00 to 04:00
! 112 records in 5 sections, with a data dump before and after.
! Back-out file: CR-26-118_backout.txt
!
! BEFORE STARTING
!  a  Have the test call sheet in CR-26-118_changes.xlsx at hand.
!  b  Tell the Charleston County 9-1-1 Center, on its non-emergency
!     line, that 911 test calls are coming. Agree the time.
!  c  Tell the Harbor Police control room (2199) the same, and ask them
!     to watch the display.
!  d  The fire alarm panel on 4452 makes its daily test call at 03:00.
!     Be at a stopping point, with nothing half entered, from 02:55
!     until the call has gone.
!  e  This file was written against the print-outs of 11 November. If
!     the switch has restarted since, or anything else was entered, do
!     not start. Call the Senior Switch Technician.
!  f  If the Manager orders section 1 entered early, finish it with the
!     last data dump. On Sunday do the check and first dump, then go
!     straight to section 2.
!
! IF A RECORD IS REFUSED, stop and note its number. Do not skip it.
! To back out from there, start the back-out file at the first record
! marked "Undoes" with a LOWER number than the one refused.
! ==================================================================
! CHECK AND FIRST DATA DUMP
! ==================================================================
! Read only. The reply must show DSC 440 with RLI 31. If it does not,
! the entries of 9 November have been lost. Stop and call.
LD 87
REQ PRT
CUST 0
FEAT CDP
TYPE DSC
DSC 440

****
! The dump of 9 November failed, so the disk does not hold the Greer
! entries. This dump makes the disk match the switch before we begin.
! Look for CONFIG DATA DUMP COMPLETE. If OVL429 comes back, the terminal
! was busy with call records. Wait, repeat, and do not go on without it.
LD 43
EDD
****
! STOP 1. Dump complete? Then go on.
! ==================================================================
! SECTION 1  EMERGENCY CALLING  (records 001 to 003)
! ==================================================================
! Stands on its own. It needs none of the later sections.
LD 86
! 001  RLI 4 becomes route 1 then route 2, all classes. Fallline removed
REQ CHG
CUST 0
FEAT RLB
RLI 4
ENTR 1
FRL 0
ENTR X2

****
LD 90
! 002  9-911 moved to RLI 4 (route 1, then route 2, sent as 911)
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE SPN
SPN 911
RLI 4

****
LD 24
! 003  911 without the 9: Tidewater route 1. Alert to 2199, Harbor Police
REQ CHG
TYPE ESA
CUST 0
ESDN 911
ESRT 1
OSDN 2199

****
! STOP 2. Place test calls 1 and 2 now. Each must reach the County
! center with the right location, and 2199 must show an alert. If test 1
! fails, or test 2 does not reach the center, stop and call. If only
! the alert is missing on test 2, write it down and go on.
! ==================================================================
! SECTION 2  CLASS LEVEL  (records 004 to 004)
! ==================================================================
LD 87
! 004  Class 4 (Brokerage) earns FRL 4
REQ CHG
CUST 0
FEAT NCTL
NCOS 4
FRL 4

****
! ==================================================================
! SECTION 3  ROUTE LISTS AND DIGITS, OFF-NET CALLS  (records 005 to 012)
! ==================================================================
! Keep to the order. DMI 8 must not change until RLI 25 has.
LD 86
! 005  RLI 1 (local, ten digits): Greer removed
REQ CHG
CUST 0
FEAT RLB
RLI 1
ENTR X3

! 006  RLI 20 (United States): Fallline on at night. Tidewater FRL 6, no 1
REQ CHG
CUST 0
FEAT RLB
RLI 20
ENTR 0
TOD 3
ENTR 1
FRL 6
DMI 2

! 007  RLI 22 (upstate, ten digits): Fallline gets the 1 it needs
REQ CHG
CUST 0
FEAT RLB
RLI 22
ENTR 1
DMI 5

! 008  RLI 25 (toll-free): Coastal route 5 replaced by Fallline, 11 digits
REQ CHG
CUST 0
FEAT RLB
RLI 25
ENTR 0
ROUT 12
DMI 0

! 009  RLI 40 (overseas): Fallline gets the 011. Tidewater raised to FRL 6
REQ CHG
CUST 0
FEAT RLB
RLI 40
ENTR 0
DMI 0
ENTR 1
FRL 6

! 010  DMI 8 reused: drop the 1, put 9 in front. For 1864 and 1821 to Greer
REQ CHG
CUST 0
FEAT DGT
DMI 8
INST 9

! 011  New RLI 3: local dialed with the 1
REQ NEW
CUST 0
FEAT RLB
RLI 3
ENTR 0
ROUT 1
FRL 1
DMI 2
ENTR 1
ROUT 2
FRL 1
DMI 2
ENTR 2
ROUT 12
FRL 1

! 012  New RLI 23: upstate dialed with the 1
REQ NEW
CUST 0
FEAT RLB
RLI 23
ENTR 0
ROUT 20
FRL 2
DMI 8
ENTR 1
ROUT 12
FRL 3
ENTR 2
ROUT 1
FRL 6
DMI 2

****
! STOP 3. Check the time against the 03:00 panel call.
! ==================================================================
! SECTION 4  NUMBER TRANSLATION  (records 013 to 063)
! ==================================================================
! 854, 821 and 988: the old exchange comes out first, then the new code
! goes in. The order matters.
LD 90
! 013  1843 from RLI 1 to RLI 3
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1843
RLI 3

! 014  1854 from RLI 1 to RLI 3, and 976 denied
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1854
RLI 3
SDRR DENY
DENY 976

! 015  Exchange 854 removed to make room for area code 854
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 854

! 016  Area code 854, ten digits, 976 denied
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 854
RLI 1
SDRR DENY
DENY 976

! 017  1864 from RLI 22 to RLI 23
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1864
RLI 23

! 018  1821 from RLI 20 to RLI 23
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1821
RLI 23

! 019  Exchange 821 removed to make room for area code 821
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 821

! 020  Area code 821, ten digits
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 821
RLI 22

! 021  1833 from RLI 20 to RLI 25
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1833
RLI 25

! 022  1844 from RLI 20 to RLI 25
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1844
RLI 25

! 023  1340 from RLI 41 to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1340
RLI 20

! 024  1670 from RLI 41 to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1670
RLI 20

! 025  1684 from RLI 41 to RLI 20
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1684
RLI 20

! 026  1236 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1236
RLI 42

! 027  1249 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1249
RLI 42

! 028  1257 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1257
RLI 42

! 029  1263 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1263
RLI 42

! 030  1343 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1343
RLI 42

! 031  1354 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1354
RLI 42

! 032  1365 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1365
RLI 42

! 033  1367 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1367
RLI 42

! 034  1368 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1368
RLI 42

! 035  1382 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1382
RLI 42

! 036  1428 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1428
RLI 42

! 037  1431 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1431
RLI 42

! 038  1437 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1437
RLI 42

! 039  1468 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1468
RLI 42

! 040  1474 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1474
RLI 42

! 041  1548 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1548
RLI 42

! 042  1579 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1579
RLI 42

! 043  1581 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1581
RLI 42

! 044  1584 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1584
RLI 42

! 045  1587 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1587
RLI 42

! 046  1639 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1639
RLI 42

! 047  1672 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1672
RLI 42

! 048  1683 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1683
RLI 42

! 049  1742 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1742
RLI 42

! 050  1753 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1753
RLI 42

! 051  1782 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1782
RLI 42

! 052  1825 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1825
RLI 42

! 053  1873 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1873
RLI 42

! 054  1942 from RLI 20 to RLI 42
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1942
RLI 42

! 055  1658 from RLI 20 to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1658
RLI 41

! 056  1721 from RLI 20 to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1721
RLI 41

! 057  1829 from RLI 20 to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1829
RLI 41

! 058  1849 from RLI 20 to RLI 41
REQ CHG
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1849
RLI 41

! 059  Area code 900 removed (pay-per-call)
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NPA
NPA 1900

! 060  Exchange 976 removed (pay-per-call, seven digits)
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 976

! 061  Dial-around prefix 1010 removed
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE SPN
SPN 1010

! 062  Exchange 988 removed to make room for the 988 service code
REQ OUT
CUST 0
FEAT NET
TRAN AC1
TYPE NXX
NXX 988

! 063  988 service code, all classes
REQ NEW
CUST 0
FEAT NET
TRAN AC1
TYPE SPN
SPN 988
FLEN 3
RLI 4

****
! STOP 4. Check the time against the 03:00 panel call.
! ==================================================================
! SECTION 5  GREER AND STEERING CODES  (records 064 to 112)
! ==================================================================
! Do not add or leave out a steering code. The table holds 64 and this
! section ends at exactly 64.
! Do NOT remove stations 4417 (elevator), 4452 (fire alarm panel) or
! 4483 (tide gauge). They stay, and have no steering code on purpose.
! Calls to 3700-3799 fail between the first 37x record and the one for
! code 37. Do not pause there.
LD 87
! 064  Steering code 460 removed (Dorchester Road, closed)
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 460

! 065  Steering code 461 removed (Dorchester Road, closed)
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 461

! 066  Steering code 462 removed (Dorchester Road, closed)
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 462

! 067  Steering code 463 removed (Dorchester Road, closed)
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 463

****
LD 86
! 068  RLI 32 removed. Nothing uses it now
REQ OUT
CUST 0
FEAT RLB
RLI 32

! 069  DMI 14 reused: 449x as the public number 864-555-379x
REQ CHG
CUST 0
FEAT DGT
DMI 14
INST 86455537

! 070  DMI 12 reused: 449x becomes 379x on the tie trunks
REQ CHG
CUST 0
FEAT DGT
DMI 12
DEL 2
INST 37
CTYP CDP

! 071  DMI 10: 44xx becomes 38xx (4423 sends 3823)
REQ CHG
CUST 0
FEAT DGT
DMI 10
DEL 2

! 072  DMI 11: 44xx as the public number 864-555-38xx
REQ CHG
CUST 0
FEAT DGT
DMI 11
DEL 2
INST 86455538

! 073  New RLI 33: 449x to Greer, then by public number
REQ NEW
CUST 0
FEAT RLB
RLI 33
ENTR 0
ROUT 20
DMI 12
ENTR 1
ROUT 1
DMI 14

****
LD 87
! 074  Steering code 370 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 370

! 075  Steering code 371 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 371

! 076  Steering code 372 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 372

! 077  Steering code 373 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 373

! 078  Steering code 374 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 374

! 079  Steering code 375 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 375

! 080  Steering code 376 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 376

! 081  Steering code 377 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 377

! 082  Steering code 378 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 378

! 083  Steering code 379 removed, to be covered by 37
REQ OUT
CUST 0
FEAT CDP
TYPE DSC
DSC 379

! 084  Steering code 37 covers 3700 to 3799
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 37
FLEN 4
DSP LSC
RLI 30

! 085  449x to its own list
REQ CHG
CUST 0
FEAT CDP
TYPE DSC
DSC 449
RLI 33

! 086  Steering code 4410 to Greer as 3810
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4410
FLEN 4
DSP LSC
RLI 31

! 087  Steering code 4411 to Greer as 3811
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4411
FLEN 4
DSP LSC
RLI 31

! 088  Steering code 4412 to Greer as 3812
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4412
FLEN 4
DSP LSC
RLI 31

! 089  Steering code 4413 to Greer as 3813
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4413
FLEN 4
DSP LSC
RLI 31

! 090  Steering code 4414 to Greer as 3814
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4414
FLEN 4
DSP LSC
RLI 31

! 091  Steering code 4415 to Greer as 3815
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4415
FLEN 4
DSP LSC
RLI 31

! 092  Steering code 4416 to Greer as 3816
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4416
FLEN 4
DSP LSC
RLI 31

! 093  Steering code 4418 to Greer as 3818
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4418
FLEN 4
DSP LSC
RLI 31

! 094  Steering code 4419 to Greer as 3819
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4419
FLEN 4
DSP LSC
RLI 31

! 095  Steering code 4450 to Greer as 3850
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4450
FLEN 4
DSP LSC
RLI 31

! 096  Steering code 4451 to Greer as 3851
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4451
FLEN 4
DSP LSC
RLI 31

! 097  Steering code 4453 to Greer as 3853
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4453
FLEN 4
DSP LSC
RLI 31

! 098  Steering code 4454 to Greer as 3854
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4454
FLEN 4
DSP LSC
RLI 31

! 099  Steering code 4455 to Greer as 3855
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4455
FLEN 4
DSP LSC
RLI 31

! 100  Steering code 4456 to Greer as 3856
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4456
FLEN 4
DSP LSC
RLI 31

! 101  Steering code 4457 to Greer as 3857
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4457
FLEN 4
DSP LSC
RLI 31

! 102  Steering code 4458 to Greer as 3858
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4458
FLEN 4
DSP LSC
RLI 31

! 103  Steering code 4459 to Greer as 3859
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4459
FLEN 4
DSP LSC
RLI 31

! 104  Steering code 4480 to Greer as 3880
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4480
FLEN 4
DSP LSC
RLI 31

! 105  Steering code 4481 to Greer as 3881
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4481
FLEN 4
DSP LSC
RLI 31

! 106  Steering code 4482 to Greer as 3882
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4482
FLEN 4
DSP LSC
RLI 31

! 107  Steering code 4484 to Greer as 3884
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4484
FLEN 4
DSP LSC
RLI 31

! 108  Steering code 4485 to Greer as 3885
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4485
FLEN 4
DSP LSC
RLI 31

! 109  Steering code 4486 to Greer as 3886
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4486
FLEN 4
DSP LSC
RLI 31

! 110  Steering code 4487 to Greer as 3887
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4487
FLEN 4
DSP LSC
RLI 31

! 111  Steering code 4488 to Greer as 3888
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4488
FLEN 4
DSP LSC
RLI 31

! 112  Steering code 4489 to Greer as 3889
REQ NEW
CUST 0
FEAT CDP
TYPE DSC
DSC 4489
FLEN 4
DSP LSC
RLI 31

****
! STOP 5. Place the rest of the window test calls before the dump.
! Until the dump is done the disk still holds the old programming.
! If a call fails, stop and call before dumping.
! ==================================================================
! LAST DATA DUMP
! ==================================================================
LD 43
EDD
****
! Look for CONFIG DATA DUMP COMPLETE, and write down the sequence number.
! Then print LD 86 (DGT, RLB), LD 87 (NCTL, DSC), LD 90 (NPA, NXX, SPN)
! and LD 24 (ESA), and send them in with the test results.
! END OF FILE
```

## CR-26-118\_memo.docx

[Open the file](output/CR-26-118_memo.docx) · Word document, 38 KB

**LOWCOUNTRY HARBOR TERMINALS AUTHORITY**

**MEMORANDUM**

**TO:** Katherine Miller, Manager, Telecommunications Services

**FROM:** Senior Switch Technician, Telecommunications Services

**DATE:** November 13, 2026

**SUBJECT:** Correction of switch programming, Charleston (Change CR-26-118)

**A decision is needed today.** Since the carrier change of November 7, 911 dialed without the 9 from any Charleston telephone goes to Fallline’s national relay desk, which does not receive the caller’s location. The Harbor Police get no alert. I ask that the three emergency records (section 1 of the entry file) be entered tonight and not held for Sunday. They stand alone. Until then, anyone calling 911 should give the street address first.

##### What was wrong

- **Emergency calls.** Besides the above, lobby, elevator and call box telephones could not use 9-911 at all, and other 9-911 calls could fall over to Greer.

- **Digits.** Each carrier wants numbers in its own form, and several were sent in the wrong one. Local and upstate calls dialed with a 1 failed, as did overseas calls. Long distance was also shut off from 10 p.m. to 6 a.m.

- **Who may call what.** Customs desks were refused most of Canada, while 33 Canadian and other foreign area codes were open to domestic-class telephones. 900 and 976 numbers were open too.

- **Greer.** Calls to 27 of the relocated 44xx numbers went nowhere. The rest went to wrong numbers.

The 112 corrections bring the switch into line with TS-114, except as noted in items 4 and 5 below. They clear 13 of the 18 open tickets. Two others are not faults, and three belong to other work queues.

##### What I decided

- **4417, 4452 and 4483 stay in Charleston.** The contractor wanted these “old sets” removed. They are the freight elevator, the fire alarm panel and the tide gauge.

- **911 will not fall over to Greer.** Ms. Harrison asked to keep this and has told her director it is in place. Greer’s emergency center does not answer for Charleston. The second path for 9-911 is now Tidewater’s Mount Pleasant trunks.

- **911 alerts go to 2199,** the display telephone in the Harbor Police control room. The old alert telephone was moved to Greer.

- **Seven-digit dialing ends for exchanges 854, 821 and 988,** so that area codes 854 and 821 and the 988 crisis line can work. Callers add 843 in front.

##### What the Authority should know or do next

1.  Get from Fallline a list of 911 calls received since November 7, and confirm that each caller was helped. Each call is billed at \$75.00.

2.  Tell Ms. Harrison and her director that Greer is not a backup for Charleston 911.

3.  Do not let this change slip past 5:00 p.m. on November 20. Most toll-free calls still use the Coastal circuit, which ends then.

4.  The 911 test will show whether 9-911 also alerts 2199. If it does not, the standard is not met for that form of dialing, and the switch vendor must be asked.

5.  Eleven newer U.S. area codes appear to be missing from the switch. I had no current list to check, so I did not enter them. They are listed in the workbook.

6.  Two switch tables are now full, and stay so until the processor is replaced in March 2027. Moving another block of numbers before then means giving something up.

7.  Review Tidewater’s bills for overseas calls. Classes 2 to 4 were open to place them at the higher rate, and the contractor’s log does not show that he opened this.
