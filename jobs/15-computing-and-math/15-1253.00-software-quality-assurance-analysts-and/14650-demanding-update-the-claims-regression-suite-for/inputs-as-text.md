# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ClaimCore\_27.1\_Release\_Notes.docx

[Open the file](inputs/ClaimCore_27.1_Release_Notes.docx) · Word document, 38 KB

CC-REL-271, revision 2, December 9, 2026. Release candidate 2 (27.1.0rc2).  
Prepared by Austin Moretti, Systems. Reviewed by Nathan Sorensen.  
Gate: Friday, December 18, 2026. Go-live: overnight December 31, 2026, for first use January 1, 2027.

#### 1. What the release is for

27.1 carries the January 1, 2027 plan changes, the new fee schedule and version 3 of the claim interface. It replaces 26.2 in full.

#### 2. Claim interface

See ClaimCore Claim Interface v3 (CC-INT-003). In short: the rendering dentist’s NPI is now required, the result fields have new names, amounts are returned as text, and returned claims carry codes instead of a sentence. Engine() has accepted an as_of processing date since 26.0 and still does.

#### 3. Group configuration

Loaded from the plan changes received in Systems through November 30, 2026.

| **Group** | **Change loaded**                                                                                            | **From**   |
|-----------|--------------------------------------------------------------------------------------------------------------|------------|
| 1040      | Maximum \$1,750. Alternate benefit on posterior composites off.                                              | 1/1/2027   |
| 1187      | Deductible \$75. Timely filing 180 days. Alternate benefit on posterior composites off.                      | 1/1/2027   |
| 1262      | Maximum \$1,500. Endodontics to major.                                                                       | 7/1/2027   |
| 1305      | D4910 to preventive.                                                                                         | 1/1/2027   |
| 1419      | Preventive no longer uses the maximum.                                                                       | 1/1/2027   |
| 1608      | Terminated 12/31/2026. Run-out to 3/31/2027, new edit E25.                                                   | 12/31/2026 |
| 1720      | Deductible \$50. Cleanings two per rolling 12 months. Children to the end of the month of the 26th birthday. | 1/1/2027   |
| 1811      | New group.                                                                                                   | 1/1/2027   |

#### 4. Fee schedules

The 2027 schedule (44 codes) is loaded alongside 2026. The schedule is chosen by date of service.  
The 2025 schedule has been removed. The last 2025 services reach their 12-month filing limit on December 31, 2026, so claims for 2025 services are returned with E15 from this release.

#### 5. Defects fixed

| **Defect**       | **Summary**                                                  |
|------------------|--------------------------------------------------------------|
| DEF-398          | Family deductible limit applied                              |
| DEF-412          | Secondary payment on basic services limited to the balance   |
| DEF-420          | Charge of 0.00 returned                                      |
| DEF-429          | Remark codes list sorted                                     |
| DEF-436          | Claim notes saved when the claim number has a trailing space |
| DEF-443, DEF-444 | Found in rc1, fixed in rc2                                   |

#### 6. Other changes

- Money is now handled in decimal arithmetic throughout, in place of floating point. Differences of one cent from 26.2 may be seen on some lines.

- Duplicate checking has been rewritten, for speed.

- The alternate benefit setting is now held once for each group, which shortens group set-up.

- export_remit_csv() has been removed. No provider has collected the file since August.

#### 7. Carried to 27.2

DEF-424, DEF-431, DEF-441.

#### 8. Revision history

| **Rev.** | **Date**         | **Note**                                               |
|----------|------------------|--------------------------------------------------------|
| 1        | December 1, 2026 | rc1                                                    |
| 2        | December 9, 2026 | rc2. Section 5 updated; no change to sections 3 and 4. |

## ClaimCore\_Claim\_Interface\_v3.pdf

[Open the file](inputs/ClaimCore_Claim_Interface_v3.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
CC-INT-003 rev 3.0   Internal
Page 1
ClaimCore Claim Interface, version 3
Fort Caroline Benefit Administrators, Inc.
Document CC-INT-003, revision 3.0, 20 November 2026. Applies to ClaimCore 27.1 and later. Prepared by
A. Moretti; approved by L. Carroll (Claims) and N. Roberts (Systems).
1. Scope
This document describes the claim that ClaimCore accepts, the result it returns and the rules it follows in
between. Benefit amounts and limits that differ by group are in the plan documents and are not repeated
here. Version 2 (ClaimCore 26.0 to 26.2) is withdrawn when 27.1 goes live; there is no overlap period.
2. Claim layout
Field
Required
Content
claim_id
Yes
Claim number, unique to the submission
group_id
Yes
Four-digit group number
member_id
Yes
Group, subscriber and person number, for example 1040-00217-01. All
persons under one subscriber number are a family.
received_date
Yes
Date the claim reached Fort Caroline, YYYY-MM-DD
billing_npi
Yes
National Provider Identifier of the billing practice
rendering_npi
Yes (new in version 3)
NPI of the treating dentist. A solo practice may send the same number in
both fields.
network
Yes
IN or OUT
lines
Yes, at least one
Services, see below
Line field
Required
Content
code
Yes
CDT procedure code
dos
Yes
Date of service, YYYY-MM-DD
billed
Yes
Charge, greater than zero
tooth
Where the procedure
table says so
Tooth number
primary_paid
No
Amount paid on the line by a primary plan. Send 0.00 if the primary
plan denied the line.
Both NPI fields are checked for length and check digit (Luhn formula with the 80840 prefix).
3. Result layout
Version 3 renames most of the result. All amounts are returned as text with two decimals.
Version 2
Version 3
Content
status
status
PROCESSED or REJECTED
reject_reason (text)
reject_codes (list)
Codes from section 4, ascending. Empty when processed.
lines
service_lines
One entry for each line of the claim, in claim order. Empty
when rejected.
line, code, dos, status, remarks
unchanged
Line status is PAID or DENIED

--- page 2 of 3 ---
CC-INT-003 rev 3.0   Internal
Page 2
Version 2
Version 3
Content
allowed
allowed
Amount the plan recognizes for the service performed
basis
benefit_basis
Amount the benefit is figured on. Differs from allowed
when an alternate benefit applies.
deductible
deductible_applied
Deductible taken on the line
paid
plan_paid
Plan payment
patient
patient_resp
Amount the member owes
totals
totals
Same renaming; sums of the lines
Amounts were numbers in version 2. Line remarks: A01 alternate benefit, B02 included in periodontal
therapy, C01 coordination of benefits, F01 frequency limit, M01 annual maximum reached.
4. Edits
Schema edits run first. A claim that fails one is returned with its S codes only, and the claim edits are not
run. A well-formed claim then goes through all of the claim edits, and every code that applies is returned. A
claim is accepted or returned as a whole.
Code
Meaning
S01
Required field missing or empty
S02
Field present but not valid (date, amount, network, NPI)
E10
Not eligible: person, group or coverage not in force on the date of service
E15
No benefit terms or fee schedule on file for the date of service
E20
Received after the group's timely filing limit
E25
Received after the end of a terminated group's run-out period
E30
Duplicate: claim number already processed, or a line repeats a service already paid for the member (same
code, date of service and tooth)
E40
Procedure code not on file
E50
Tooth number required
E60
Date of service later than received date
E61
Received date later than the processing date
The processing date is the as_of argument of Engine(). The system date is used when it is not given.
5. How a line is paid
5.1 Terms. The group's benefit terms and the fee schedule are those in force on the date of service of the
line.
5.2 Accumulators. Deductible, annual maximum and plan-year frequency counts belong to the plan year
that contains the date of service, whatever the received date.
5.3 Allowed amount. The lesser of the charge and the schedule amount, in and out of network. In network
the member owes nothing above the allowed amount. Out of network the member owes the rest of the
charge.
5.4 Alternate benefit. Where the group has it, a posterior composite (D2391, D2392, D2393, D2394) is
paid on the amalgam of the same number of surfaces (D2140, D2150, D2160, D2161). The member owes

--- page 3 of 3 ---
CC-INT-003 rev 3.0   Internal
Page 3
the difference up to the allowed amount.
5.5 Deductible. Taken from the benefit basis before coinsurance, on basic and major services, in date of
service order and then line order. A family pays no more than three individual deductibles in a plan year.
5.6 Coinsurance. The plan percentage is applied to the basis less deductible. The result is rounded to the
nearest cent, a half cent going up, line by line.
5.7 Other coverage. Standard groups: the plan pays the lesser of its normal benefit and the allowed amount
less the primary payment. Non-duplication groups: the plan pays its normal benefit less the primary
payment, if that is more than zero.
5.8 Annual maximum. Applied last, to the amount otherwise payable.
5.9 Frequency. Denied lines use no deductible and no maximum. Under a rolling limit, a service stops
counting on the same calendar date twelve months later. Crowns are limited to one per tooth in 60 months,
examinations (D0120 and D0150 together) to two per plan year, bitewings to one set per plan year. Cleaning
limits are set by group.
6. Output
render_eob(result, group_name) prints the Explanation of Benefits. The legacy remittance CSV
(export_remit_csv) is withdrawn in 27.1. Providers receive the 835 file from the clearinghouse, which
tests it.
7. Revisions
Rev.
Date
Change
2.0
14 Jan 2025
First issue for ClaimCore 26.0 planning
2.2
3 Mar 2026
Section 5.7 rewritten for non-duplication groups
3.0
20 Nov 2026
Rendering NPI, reject codes, result renamed, amounts as text, run-out edit E25,
remittance CSV withdrawn
```

## Defect\_Log\_export\_2026-12-11.csv

[Open the file](inputs/Defect_Log_export_2026-12-11.csv) · CSV table, 4 KB

| Defect | Opened | Severity | Area | Summary | Status | Fix version | Assigned to | Resolution |
|---|---|---|---|---|---|---|---|---|
| DEF-371 | 2025-11-04 | Minor | EOB | Phone number on EOB footer is the old one | Closed | 26.0 | A. Moretti | Fixed |
| DEF-374 | 2025-11-18 | Major | Adjudication | Crown limit counted by arch instead of tooth | Closed | 26.0 | A. Moretti | Fixed |
| DEF-377 | 2025-12-02 | Minor | Membership | Hyphen in last name dropped by membership load | Closed | 26.0 | N. Sorensen | Fixed |
| DEF-379 | 2025-12-09 | Major | Adjudication | Bitewings and full-mouth series both paid on one day | Closed | - | A. Moretti | Works as designed. No limit between the two in any plan document. L. Carroll |
| DEF-380 | 2026-01-06 | Critical | Adjudication | 2025 services received in January paid on the 2026 schedule | Closed | 26.0.1 | A. Moretti | Fixed. RUN tests added by P. Adams |
| DEF-383 | 2026-01-20 | Minor | Reports | Weekly claims count leaves out Sunday | Closed | 26.1 | N. Sorensen | Fixed |
| DEF-386 | 2026-02-11 | Major | Adjudication | Non-duplication rule used for all groups | Closed | 26.1 | A. Moretti | Fixed. Interface document section 5.7 rewritten |
| DEF-389 | 2026-02-26 | Minor | Screens | Tab order wrong on claim entry screen | Closed | 26.1 | N. Sorensen | Fixed |
| DEF-392 | 2026-03-12 | Minor | Membership | Duplicate address lines in extract | Deferred | 28.1 | N. Sorensen | Low value, revisit in 2027 |
| DEF-395 | 2026-03-30 | Major | Screens | Adjuster can release a claim that is on hold | Closed | 26.1 | A. Moretti | Fixed |
| DEF-398 | 2026-04-16 | Major | Adjudication | Family deductible limit not applied: a fourth family member still pays an individual deductible | Closed | 27.1 | A. Moretti | Fixed. Limit of three individual deductibles per family is now applied |
| DEF-401 | 2026-04-29 | Minor | Reports | Run-out report column headings cut off | Closed | 26.2 | N. Sorensen | Fixed |
| DEF-403 | 2026-05-05 | Minor | EOB | Remark text repeated when two lines carry the same remark | Closed | - | A. Moretti | Works as designed. Remark belongs to the line |
| DEF-405 | 2026-05-13 | Major | EOB | Returned claims print a blank page instead of a notice | Closed | 26.2 | A. Moretti | Fixed. Verified by P. Adams 2026-07-21 |
| DEF-408 | 2026-05-27 | Minor | Screens | Group search is case sensitive | Closed | 26.2 | N. Sorensen | Fixed |
| DEF-410 | 2026-06-03 | Major | Membership | Terminated spouse reactivated by reload | Closed | 26.2 | N. Sorensen | Fixed |
| DEF-412 | 2026-06-10 | Major | Adjudication | Secondary payment on basic services not limited to the allowed amount less the primary payment | Closed | 27.1 | A. Moretti | Fixed |
| DEF-415 | 2026-06-18 | Minor | Reports | Export to Excel drops leading zeros in subscriber number | Open | - | N. Sorensen |   |
| DEF-417 | 2026-06-25 | Minor | Screens | Session times out after 10 minutes, should be 20 | Closed | 26.2.1 | N. Sorensen | Fixed |
| DEF-420 | 2026-07-08 | Major | Adjudication | Charge of 0.00 accepted | Closed | 27.1 | A. Moretti | Fixed. Returned with S02 |
| DEF-422 | 2026-07-22 | Minor | EOB | Accented characters in provider names print as ? | Open | - | A. Moretti |   |
| DEF-424 | 2026-08-05 | Minor | Membership | Load log does not show rejected row numbers | Deferred | 27.2 | N. Sorensen |   |
| DEF-427 | 2026-08-19 | Major | Adjudication | Cleaning (D1110) denied with B02 when scaling and root planing is done the same day. Test FRQ\_08 expects both to be paid | Closed | - | A. Moretti | Works as designed. A cleaning on the day of D4341 or D4342 is part of the periodontal therapy and is not paid separately. All groups. L. Carroll 2026-09-03 |
| DEF-429 | 2026-08-27 | Minor | Screens | Remark codes list not sorted | Closed | 27.1 | N. Sorensen | Fixed |
| DEF-431 | 2026-09-09 | Minor | EOB | Plan names over 60 characters run into the right margin | Deferred | 27.2 | A. Moretti | No current plan name is that long. Skip of EOB\_05 agreed, R. Castro 2026-09-10 |
| DEF-433 | 2026-09-23 | Minor | Reports | Daily balancing report prints in portrait | Open | - | N. Sorensen |   |
| DEF-436 | 2026-10-07 | Major | Screens | Claim notes not saved if the claim number has a trailing space | Closed | 27.1 | N. Sorensen | Fixed |
| DEF-438 | 2026-10-21 | Minor | Membership | Effective date defaults to today on manual add | Open | - | N. Sorensen |   |
| DEF-441 | 2026-11-12 | Minor | EOB | Second page has no claim number | Deferred | 27.2 | A. Moretti |   |
| DEF-443 | 2026-12-02 | Major | Screens | rc1: rendering NPI box missing from claim entry | Closed | 27.1 | N. Sorensen | Fixed in rc2 |
| DEF-444 | 2026-12-03 | Minor | Screens | rc1: help text still says version 26 | Closed | 27.1 | N. Sorensen | Fixed in rc2 |

## Fee\_Schedule\_2026\_2027.xlsx

[Open the file](inputs/Fee_Schedule_2026_2027.xlsx) · Excel workbook, 9 KB

**Sheet: Schedule 2026**

| Fort Caroline Dental Fee Schedule 2026 |   |   |
|---|---|---|
| Dates of service January 1 to December 31, 2026. All groups, in and out of network. Issued November 24, 2025, L. Carroll. |   |   |
| Code | Description | Schedule amount |
| D0120 | Periodic oral evaluation - established patient | 38 |
| D0140 | Limited oral evaluation - problem focused | 55.75 |
| D0150 | Comprehensive oral evaluation | 62.5 |
| D0210 | Intraoral - comprehensive series of radiographic images | 101 |
| D0220 | Intraoral - periapical, first image | 22.25 |
| D0230 | Intraoral - periapical, each additional image | 17.75 |
| D0272 | Bitewings - two images | 34 |
| D0274 | Bitewings - four images | 48.75 |
| D0330 | Panoramic radiographic image | 85 |
| D1110 | Prophylaxis - adult | 71.5 |
| D1120 | Prophylaxis - child | 52.25 |
| D1206 | Topical application of fluoride varnish | 30 |
| D1351 | Sealant - per tooth | 42.25 |
| D1510 | Space maintainer - fixed, unilateral | 243 |
| D2140 | Amalgam - one surface | 98 |
| D2150 | Amalgam - two surfaces | 121.5 |
| D2160 | Amalgam - three surfaces | 146.25 |
| D2161 | Amalgam - four or more surfaces | 176.25 |
| D2330 | Resin-based composite - one surface, anterior | 126 |
| D2331 | Resin-based composite - two surfaces, anterior | 154.5 |
| D2391 | Resin-based composite - one surface, posterior | 148.75 |
| D2392 | Resin-based composite - two surfaces, posterior | 186.5 |
| D2393 | Resin-based composite - three surfaces, posterior | 230.75 |
| D2394 | Resin-based composite - four or more surfaces, posterior | 274 |
| D2740 | Crown - porcelain/ceramic | 871.25 |
| D2750 | Crown - porcelain fused to high noble metal | 886.75 |
| D2920 | Re-cement or re-bond crown | 78.25 |
| D2950 | Core buildup, including any pins when required | 196.35 |
| D3220 | Therapeutic pulpotomy | 143.25 |
| D3310 | Endodontic therapy, anterior tooth | 577.75 |
| D3320 | Endodontic therapy, premolar tooth | 674.75 |
| D3330 | Endodontic therapy, molar tooth | 812.35 |
| D4341 | Periodontal scaling and root planing - four or more teeth per quadrant | 228 |
| D4342 | Periodontal scaling and root planing - one to three teeth per quadrant | 154 |
| D4910 | Periodontal maintenance | 104.5 |
| D5110 | Complete denture - maxillary | 1124.65 |
| D5120 | Complete denture - mandibular | 1124.65 |
| D5213 | Maxillary partial denture - cast metal framework | 1207.25 |
| D6240 | Pontic - porcelain fused to high noble metal | 873.5 |
| D7140 | Extraction, erupted tooth or exposed root | 117.25 |
| D7210 | Extraction, erupted tooth requiring removal of bone | 188.5 |
| D7240 | Removal of impacted tooth - completely bony | 358.5 |
| D9110 | Palliative treatment of dental pain | 73.25 |
| D9222 | Deep sedation/general anesthesia - first 15 minutes | 146.25 |

**Sheet: Schedule 2027**

| Fort Caroline Dental Fee Schedule 2027 |   |   |
|---|---|---|
| Dates of service January 1 to December 31, 2027. All groups, in and out of network. Issued November 23, 2026, L. Carroll. |   |   |
| Code | Description | Schedule amount |
| D0120 | Periodic oral evaluation - established patient | 39.25 |
| D0140 | Limited oral evaluation - problem focused | 57.5 |
| D0150 | Comprehensive oral evaluation | 64.25 |
| D0210 | Intraoral - comprehensive series of radiographic images | 104 |
| D0220 | Intraoral - periapical, first image | 23 |
| D0230 | Intraoral - periapical, each additional image | 18.25 |
| D0272 | Bitewings - two images | 35 |
| D0274 | Bitewings - four images | 50.25 |
| D0330 | Panoramic radiographic image | 87.5 |
| D1110 | Prophylaxis - adult | 73.75 |
| D1120 | Prophylaxis - child | 53.75 |
| D1206 | Topical application of fluoride varnish | 31 |
| D1351 | Sealant - per tooth | 43.5 |
| D1510 | Space maintainer - fixed, unilateral | 250.25 |
| D2140 | Amalgam - one surface | 101.25 |
| D2150 | Amalgam - two surfaces | 125.25 |
| D2160 | Amalgam - three surfaces | 150.75 |
| D2161 | Amalgam - four or more surfaces | 181.5 |
| D2330 | Resin-based composite - one surface, anterior | 129.75 |
| D2331 | Resin-based composite - two surfaces, anterior | 159.25 |
| D2391 | Resin-based composite - one surface, posterior | 153.25 |
| D2392 | Resin-based composite - two surfaces, posterior | 192.25 |
| D2393 | Resin-based composite - three surfaces, posterior | 237.75 |
| D2394 | Resin-based composite - four or more surfaces, posterior | 282.25 |
| D2740 | Crown - porcelain/ceramic | 897.45 |
| D2750 | Crown - porcelain fused to high noble metal | 913.25 |
| D2920 | Re-cement or re-bond crown | 80.5 |
| D2950 | Core buildup, including any pins when required | 202.25 |
| D3220 | Therapeutic pulpotomy | 147.5 |
| D3310 | Endodontic therapy, anterior tooth | 595 |
| D3320 | Endodontic therapy, premolar tooth | 695 |
| D3330 | Endodontic therapy, molar tooth | 836.75 |
| D4341 | Periodontal scaling and root planing - four or more teeth per quadrant | 236 |
| D4342 | Periodontal scaling and root planing - one to three teeth per quadrant | 158.5 |
| D4910 | Periodontal maintenance | 107.75 |
| D5110 | Complete denture - maxillary | 1158.35 |
| D5120 | Complete denture - mandibular | 1158.35 |
| D5213 | Maxillary partial denture - cast metal framework | 1243.5 |
| D6240 | Pontic - porcelain fused to high noble metal | 899.75 |
| D7140 | Extraction, erupted tooth or exposed root | 120.75 |
| D7210 | Extraction, erupted tooth requiring removal of bone | 194.25 |
| D7240 | Removal of impacted tooth - completely bony | 369.25 |
| D9110 | Palliative treatment of dental pain | 75.5 |
| D9222 | Deep sedation/general anesthesia - first 15 minutes | 150.75 |

## Group\_Benefit\_Summary\_2026.xlsx

[Open the file](inputs/Group_Benefit_Summary_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Terms 2026**

| Group | Sponsor | Plan year begins | Covered lives | Individual deductible | Annual maximum | Preventive / basic / major, in network | Preventive / basic / major, out of network | Endodontics (D3xxx) | Scaling and root planing (D4341, D4342) | Periodontal maintenance (D4910) | Alternate benefit, posterior composites | Cleanings | Timely filing | Children covered to | Other coverage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1040 | Baymeadows Tile &amp; Stone Supply, Inc. | January 1 | 212 | 50 | 1500 | 100% / 80% / 50% | 100% / 80% / 50% | Basic | Basic | Basic | Yes | 2 per plan year | 12 months | 26th birthday | Standard |
| 1187 | Duval Marine Fabricators, LLC | January 1 | 148 | 50 | 1500 | 100% / 80% / 50% | 80% / 60% / 40% | Major | Basic | Basic | Yes | 2 per plan year | 12 months | 26th birthday | Non-duplication |
| 1262 | Ribault River Academy, Inc. | July 1 | 96 | 50 | 1250 | 100% / 80% / 50% | 100% / 80% / 50% | Basic | Basic | Basic | No | 2 per plan year | 12 months | 26th birthday | Standard |
| 1305 | Trout River Boatworks, Inc. | January 1 | 41 | 75 | 1000 | 100% / 80% / 50% | 100% / 80% / 50% | Major | Major | Major | Yes | 2 per plan year | 12 months | 26th birthday | Standard |
| 1419 | Intracoastal Veterinary Partners, P.A. | January 1 | 133 | 25 | 2000 | 100% / 90% / 60% | 90% / 70% / 50% | Basic | Basic | Basic | No | 2 per plan year | 12 months | 26th birthday | Standard |
| 1533 | Palmetto Leaf Grounds Management, Inc. | January 1 | 187 | 50 | 1000 | 100% / 70% / 50% | 100% / 70% / 50% | Major | Major | Major | No | 2 per plan year | 12 months | 26th birthday | Standard |
| 1608 | San Marco Hospitality Group, LLC | January 1 | 164 | 50 | 1500 | 100% / 80% / 50% | 100% / 80% / 50% | Basic | Basic | Basic | Yes | 2 per plan year | 12 months | 26th birthday | Standard |
| 1720 | First Coast Millwork &amp; Door, Inc. | January 1 | 119 | 100 | 1500 | 100% / 80% / 50% | 100% / 80% / 50% | Basic | Basic | Basic | Yes | 2 per plan year | 12 months | 26th birthday | Standard |

… (more columns in the original file)

**Sheet: Service categories**

| Code | Description | Category | Tooth number required |
|---|---|---|---|
| D0120 | Periodic oral evaluation - established patient | Preventive |   |
| D0140 | Limited oral evaluation - problem focused | Preventive |   |
| D0150 | Comprehensive oral evaluation | Preventive |   |
| D0210 | Intraoral - comprehensive series of radiographic images | Preventive |   |
| D0220 | Intraoral - periapical, first image | Preventive |   |
| D0230 | Intraoral - periapical, each additional image | Preventive |   |
| D0272 | Bitewings - two images | Preventive |   |
| D0274 | Bitewings - four images | Preventive |   |
| D0330 | Panoramic radiographic image | Preventive |   |
| D1110 | Prophylaxis - adult | Preventive |   |
| D1120 | Prophylaxis - child | Preventive |   |
| D1206 | Topical application of fluoride varnish | Preventive |   |
| D1351 | Sealant - per tooth | Preventive | Yes |
| D1510 | Space maintainer - fixed, unilateral | Preventive |   |
| D2140 | Amalgam - one surface | Basic | Yes |
| D2150 | Amalgam - two surfaces | Basic | Yes |
| D2160 | Amalgam - three surfaces | Basic | Yes |
| D2161 | Amalgam - four or more surfaces | Basic | Yes |
| D2330 | Resin-based composite - one surface, anterior | Basic | Yes |
| D2331 | Resin-based composite - two surfaces, anterior | Basic | Yes |
| D2391 | Resin-based composite - one surface, posterior | Basic | Yes |
| D2392 | Resin-based composite - two surfaces, posterior | Basic | Yes |
| D2393 | Resin-based composite - three surfaces, posterior | Basic | Yes |
| D2394 | Resin-based composite - four or more surfaces, posterior | Basic | Yes |
| D2740 | Crown - porcelain/ceramic | Major | Yes |
| D2750 | Crown - porcelain fused to high noble metal | Major | Yes |
| D2920 | Re-cement or re-bond crown | Basic | Yes |
| D2950 | Core buildup, including any pins when required | Major | Yes |
| D3220 | Therapeutic pulpotomy | By group: see Terms 2026 | Yes |
| D3310 | Endodontic therapy, anterior tooth | By group: see Terms 2026 | Yes |
| D3320 | Endodontic therapy, premolar tooth | By group: see Terms 2026 | Yes |
| D3330 | Endodontic therapy, molar tooth | By group: see Terms 2026 | Yes |
| D4341 | Periodontal scaling and root planing - four or more teeth per quadrant | By group: see Terms 2026 |   |
| D4342 | Periodontal scaling and root planing - one to three teeth per quadrant | By group: see Terms 2026 |   |
| D4910 | Periodontal maintenance | By group: see Terms 2026 |   |
| D5110 | Complete denture - maxillary | Major |   |
| D5120 | Complete denture - mandibular | Major |   |
| D5213 | Maxillary partial denture - cast metal framework | Major |   |
| D6240 | Pontic - porcelain fused to high noble metal | Major | Yes |
| D7140 | Extraction, erupted tooth or exposed root | Basic | Yes |
| D7210 | Extraction, erupted tooth requiring removal of bone | Basic | Yes |
| D7240 | Removal of impacted tooth - completely bony | Basic | Yes |
| D9110 | Palliative treatment of dental pain | Basic |   |
| D9222 | Deep sedation/general anesthesia - first 15 minutes | Basic |   |

**Sheet: Renewal log**

| Date | Group | Entry | By |
|---|---|---|---|
| 2026-09-22 | All | Renewal packets out to January groups. 1262 renews in July but asked to settle its changes now. | J. Lindqvist |
| 2026-10-06 | 1608 | Sponsor is moving to a fully insured carrier on January 1. Asked what run-out would cost. | J. Lindqvist |
| 2026-10-14 | 1040 | Broker asks for a price to drop the composite alternate benefit and for a higher maximum. | J. Lindqvist |
| 2026-10-14 | 1187 | Same broker as 1040, same request on composites. Also wants to look at a higher deductible to pay for it. | J. Lindqvist |
| 2026-10-22 | 1040 | Quoted: maximum \$1,750, +1.9%. Composite alternate benefit off, +2.4%. | J. Lindqvist |
| 2026-10-22 | 1187 | Quoted: deductible \$75, -1.6%. Composite alternate benefit off, +3.1%. 180-day filing, no change. | J. Lindqvist |
| 2026-10-28 | 1305 | Mr. Pappalardo will sign for D4910 as preventive. Nothing else this year. | J. Lindqvist |
| 2026-10-29 | 1040, 1187 | Told Systems both groups are likely to take composites without the alternate benefit, for planning. | J. Lindqvist |
| 2026-11-06 | 1040 | Amendment 3 back, signed. | J. Lindqvist |
| 2026-11-10 | 1187 | Mr. Desrosiers is going over the cost of each item with his partner. | J. Lindqvist |
| 2026-11-13 | 1187 | Amendment 2 back, signed. | J. Lindqvist |
| 2026-11-17 | 1720 | Amendment 6 back. They want the rolling count on cleanings from day one, not a fresh start. | J. Lindqvist |
| 2026-11-20 | 1811 | New group signed. 74 employees, enrollment file due December 11. | J. Lindqvist |
| 2026-11-24 | 1533 | Mr. Pell out until the 30th. Amendment 1 still with him. | J. Lindqvist |
| 2026-12-04 | 1533 | Amendment 1 back, signed. Original to Ms. Okafor. | J. Lindqvist |

## Plan\_Amendments\_2027.pdf

[Open the file](inputs/Plan_Amendments_2027.pdf) · PDF, 17 KB

```
--- page 1 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 1
2027 Plan Amendments and Group Notices
Fort Caroline Benefit Administrators, Inc.
Compiled by Emily Okafor, Plan Documents and Compliance. Signed copies, in group order, as of
December 8, 2026.
Group
Sponsor
Document
Received signed
1040
Baymeadows Tile & Stone Supply, Inc.
Amendment No. 3
November 6, 2026
1187
Duval Marine Fabricators, LLC
Amendment No. 2
November 13, 2026
1262
Ribault River Academy, Inc.
Amendment No. 4
November 19, 2026
1305
Trout River Boatworks, Inc.
Amendment No. 5
October 30, 2026
1419
Intracoastal Veterinary Partners, P.A.
Amendment No. 2
November 10, 2026
1533
Palmetto Leaf Grounds Management, Inc.
Amendment No. 1
December 4, 2026
1608
San Marco Hospitality Group, LLC
Notice of termination and run-out
agreement
November 24, 2026
1720
First Coast Millwork & Door, Inc.
Amendment No. 6
November 17, 2026
1811
Heckscher Terminal Services, LLC
Schedule of Benefits (new group)
November 20, 2026
Terms for the 2026 benefit year are in the Group Benefit Summary. The fee schedule is issued separately,
changes each January 1 for all groups by date of service and is not part of any plan amendment.

--- page 2 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 2
AMENDMENT NO. 3
to the Baymeadows Tile & Stone Supply, Inc. Employee Dental Benefit Plan
Group 1040
The Plan Sponsor, Baymeadows Tile & Stone Supply, Inc., amends the Plan as follows.
1. Effective date
This Amendment applies to services with a date of service on or after January 1, 2027. Services before that
date are paid under the terms then in force, whenever the claim is received.
2. Changes
2.1 The annual maximum benefit is increased from $1,500 to $1,750 per covered person.
2.2 Section 6.4, Alternate Benefit for Posterior Composite Restorations, is deleted. Posterior composite
restorations are covered as Basic Services on the allowed amount for the composite.
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Harriet Boudreaux
Vice President, Human Resources
November 5, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 6, 2026

--- page 3 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 3
AMENDMENT NO. 2
to the Duval Marine Fabricators, LLC Employee Dental Benefit Plan
Group 1187
The Plan Sponsor, Duval Marine Fabricators, LLC, amends the Plan as follows.
1. Effective date
This Amendment applies to services with a date of service on or after January 1, 2027. Services before that
date are paid under the terms then in force, whenever the claim is received.
2. Changes
2.1 The individual deductible is increased from $50 to $75 per plan year. The family limit of three individual
deductibles is unchanged in number.
2.2 Section 9.1, Timely Filing, is replaced: “A claim must be received by the Claims Administrator within
180 days after the date of service. Day one is the day after the service.”
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Walter Desrosiers
Managing Member
November 12, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 13, 2026

--- page 4 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 4
AMENDMENT NO. 4
to the Ribault River Academy, Inc. Employee Dental Benefit Plan
Group 1262
The Plan Sponsor, Ribault River Academy, Inc., amends the Plan as follows.
1. Effective date
This Amendment takes effect on the first day of the Plan Year that begins on or after January 1, 2027, for
services with a date of service on or after that day.
2. Changes
2.1 The annual maximum benefit is increased from $1,250 to $1,500 per covered person.
2.2 Endodontic services (D3000 to D3999) are moved from Basic Services to Major Services.
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Dr. Colleen Abernathy
Head of School
November 18, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 19, 2026

--- page 5 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 5
AMENDMENT NO. 5
to the Trout River Boatworks, Inc. Employee Dental Benefit Plan
Group 1305
The Plan Sponsor, Trout River Boatworks, Inc., amends the Plan as follows.
1. Effective date
This Amendment applies to services with a date of service on or after January 1, 2027. Services before that
date are paid under the terms then in force, whenever the claim is received.
2. Changes
2.1 Periodontal maintenance (D4910) is moved from Major Services to Preventive Services. It is paid at the
Preventive percentage and the deductible does not apply. Other periodontal services remain Major Services.
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Gus Pappalardo
Owner
October 28, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
October 30, 2026

--- page 6 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 6
AMENDMENT NO. 2
to the Intracoastal Veterinary Partners, P.A. Employee Dental Benefit Plan
Group 1419
The Plan Sponsor, Intracoastal Veterinary Partners, P.A., amends the Plan as follows.
1. Effective date
This Amendment applies to services with a date of service on or after January 1, 2027. Services before that
date are paid under the terms then in force, whenever the claim is received.
2. Changes
2.1 Section 5.3, Annual Maximum, is amended by adding: “Benefits paid for Preventive Services are not
subject to the annual maximum and do not reduce it.” The maximum of $2,000 is unchanged.
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Dr. Renee Falkenberg
President
November 9, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 10, 2026

--- page 7 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 7
AMENDMENT NO. 1
to the Palmetto Leaf Grounds Management, Inc. Employee Dental Benefit Plan
Group 1533
The Plan Sponsor, Palmetto Leaf Grounds Management, Inc., amends the Plan as follows.
1. Effective date
This Amendment applies to services with a date of service on or after January 1, 2027. Services before that
date are paid under the terms then in force, whenever the claim is received.
2. Changes
2.1 The plan percentage for Major Services is increased from 50% to 60%, in and out of network.
2.2 The annual maximum benefit is increased from $1,000 to $1,200 per covered person.
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Thaddeus Pell
Chief Financial Officer
December 3, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
December 4, 2026

--- page 8 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 8
NOTICE OF TERMINATION AND RUN-OUT AGREEMENT
San Marco Hospitality Group, LLC Employee Dental Benefit Plan
Group 1608
1. The Administrative Services Agreement between the Plan Sponsor and Fort Caroline Benefit
Administrators, Inc. ends at midnight on December 31, 2026. No service after that date is covered under the
administration of Fort Caroline.
2. Fort Caroline will continue to process claims for services on or before December 31, 2026, on the terms
then in force, if the claim is received on or before March 31, 2027. Later claims are returned to the provider.
3. The run-out fee is $6.85 per claim processed, billed monthly. The claims account remains funded by the
Plan Sponsor until April 30, 2027.
4. Eligibility records are closed on December 31, 2026. Reinstatements will not be accepted during the
run-out period.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Marisol Echeverria
Chief Operating Officer
November 23, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 24, 2026

--- page 9 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 9
AMENDMENT NO. 6
to the First Coast Millwork & Door, Inc. Employee Dental Benefit Plan
Group 1720
The Plan Sponsor, First Coast Millwork & Door, Inc., amends the Plan as follows.
1. Effective date
This Amendment applies to services with a date of service on or after January 1, 2027. Services before that
date are paid under the terms then in force, whenever the claim is received.
2. Changes
2.1 The individual deductible is reduced from $100 to $50 per plan year.
2.2 Cleanings (D1110 and D1120) are limited to two in any rolling twelve-month period, in place of two per
plan year. Services received before January 1, 2027 count.
2.3 Coverage of a dependent child ends on the last day of the month in which the child reaches age 26, in
place of the 26th birthday.
3. Remaining terms
Except as stated in this Amendment, every provision of the Plan remains in force as last amended.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Ellis Whitcomb
Director of Administration
November 16, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 17, 2026

--- page 10 of 10 ---
Fort Caroline Benefit Administrators, Inc.   Plan Documents
Page 10
SCHEDULE OF BENEFITS
Heckscher Terminal Services, LLC Employee Dental Benefit Plan
Group 1811, new group effective January 1, 2027
Provision
Term
Plan year
January 1 to December 31
Individual deductible
$50, basic and major services. Family limit: three individual deductibles.
Annual maximum
$1,500 per person. All services count.
Preventive
100%, in and out of network
Basic
80%, in and out of network. Includes endodontic and periodontal services, including
D4910.
Major
50%, in and out of network
Posterior composites
Covered as composites. No alternate benefit.
Cleanings
Two per plan year
Timely filing
180 days after the date of service
Dependent children
To the 26th birthday
Other coverage
Standard coordination
Waiting periods
None
No service before January 1, 2027 is covered. There is no credit for deductibles paid under the prior carrier.
For the Plan Sponsor
For Fort Caroline Benefit Administrators, Inc.
/s/ Dominic Farrugia
General Manager
November 19, 2026
/s/ Emily Okafor
Director, Plan Documents and Compliance
November 20, 2026
```

## RE\_27.1\_rc2\_first\_run.eml

[Open the file](inputs/RE_27.1_rc2_first_run.eml) · email, 2 KB

```
From: Austin Moretti <amoretti@fortcarolinebenefits.com>
To: Raymond Castro <rcastro@fortcarolinebenefits.com>, Cheyenne Munoz <cmunoz@fortcarolinebenefits.com>
Cc: Nathan Sorensen <nsorensen@fortcarolinebenefits.com>, Natalie Roberts <nroberts@fortcarolinebenefits.com>
Date: Thu, 10 Dec 2026 16:47:12 -0500
Subject: RE: 27.1 rc2 - first run with the 26.2 suite

Mr. Castro, Ms. Munoz,

I ran the 26.2 suite against rc2 this afternoon. As expected, it is mostly
red. My notes, for whoever brings the suite up to date:

1. Nearly everything stops on the missing rendering NPI. Behind that it is
   the new field names.

2. The rejection tests in SUB and ELG pass as they are, so I do not believe
   those need attention.

3. I then patched a copy of the suite on my machine with an NPI and the new
   names, to see what was left:
   - BEN_08, BEN_09 and the composite rows of the grid for 1040 and 1187.
     This is the alternate benefit coming off. Please re-baseline them to
     the new amounts.
   - BEN_10 and the 1262 rows of the grid. The engine takes a deductible
     because the suite seeds the plan year that began in July 2025, and we
     are now in the July 2026 year. The seed date should be moved up.
   - RUN_01 to RUN_05 and ELG_09. They use 2025 dates, and 2025 is no
     longer in the configuration.
   - BEN_17. The family deductible fix, DEF-398.
   - EOB_06 and EOB_07. The remittance CSV is gone.

4. A few lines move by a cent because of the decimal change. The tolerance
   in the suite covers it.

I have not kept the patched copy. I can send the actual results from rc2 as
a file, if it would save someone time in filling in the expected values.

Respectfully,
Austin Moretti
Senior Developer, Systems
Fort Caroline Benefit Administrators, Inc.
Jacksonville, Florida

-----Original Message-----
From: Raymond Castro
Sent: Thursday, December 10, 2026 9:38 AM
To: Austin Moretti
Cc: Cheyenne Munoz; Nathan Sorensen; Natalie Roberts
Subject: 27.1 rc2 - first run with the 26.2 suite

Mr. Moretti,

Would you please run the existing suite against rc2 and let us know what
state it is in? The gate is Friday, December 18, at 3:00 PM. Ms. Roberts has
told the January groups that cards and benefits will be correct on the first,
and I would like as few surprises as possible.

Thank you,
Raymond Castro
Release Manager
```

## Test\_Register\_26.2.xlsx

[Open the file](inputs/Test_Register_26.2.xlsx) · Excel workbook, 10 KB

**Sheet: Register 26.2**

| Test ID | Module | What it checks | Source | Benefit year | State | Last reviewed | Reviewed by | Notes |
|---|---|---|---|---|---|---|---|---|
| SUB\_01 | test\_submission.py | A complete claim is processed | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_02 | test\_submission.py | No member number - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_03 | test\_submission.py | No received date - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_04 | test\_submission.py | No billing NPI - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_05 | test\_submission.py | Claim without services - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_06 | test\_submission.py | Date of service not a date - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_07 | test\_submission.py | Negative charge - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_08 | test\_submission.py | Procedure code not on file - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_09 | test\_submission.py | Crown without a tooth number - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_10 | test\_submission.py | Service dated after the claim was received - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_11 | test\_submission.py | Same member, code, date and tooth sent again under a new claim number - returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams | Pair taken from a returned submission, May 2026 |
| SUB\_12 | test\_submission.py | Same claim number sent twice - second one returned | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_13 | test\_submission.py | Same code and date on another tooth is paid | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| SUB\_14 | test\_submission.py | Same code and tooth on another date is paid | Claim Interface v2, sections 2 and 4 | - | Active | 2026-07-09 | P. Adams |   |
| BEN\_01 | test\_benefits.py | 1040: preventive at 100%, no deductible | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_02 | test\_benefits.py | 1040: filling, \$50 deductible then 80% | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_03 | test\_benefits.py | 1040: crown, \$50 deductible then 50% | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_04 | test\_benefits.py | 1040: deductible is not taken again on a later claim in the year | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_05 | test\_benefits.py | 1720: \$100 deductible, \$98.00 filling uses most of it and the next line the rest | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_06 | test\_benefits.py | 1040: \$1,400.00 already paid, \$1,500 maximum, crown pays the last \$100.00 | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_07 | test\_benefits.py | 1040: nothing left of the maximum | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_08 | test\_benefits.py | 1040: posterior composite paid as amalgam | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_09 | test\_benefits.py | 1187: two-surface posterior composite paid as amalgam after the deductible | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_10 | test\_benefits.py | 1262: posterior composite paid as composite | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_11 | test\_benefits.py | 1187: out of network filling at 60%, member owes the rest of the charge | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_12 | test\_benefits.py | Molar root canal: basic for 1040, major for 1187 | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_13 | test\_benefits.py | 1305: scaling and root planing, \$75 deductible then 50% | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_14 | test\_benefits.py | 1305: periodontal maintenance is a major service | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_15 | test\_benefits.py | 1419: cleaning counts toward the \$2,000 maximum | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_16 | test\_benefits.py | 1720: \$100 deductible | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_17 | test\_benefits.py | 1040: family of four, all with fillings | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams | Expected result matches the engine, see DEF-398 |
| BEN\_18 | test\_benefits.py | 1533: crown at 50%, deductible met | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_19 | test\_benefits.py | 1533: \$900.00 already paid, \$1,000 maximum | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_20 | test\_benefits.py | Charge lower than the schedule: the charge is the allowed amount | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| BEN\_21 | test\_benefits.py | Claim totals are the sum of the lines | Group Benefit Summary 2026; Fee Schedule 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_01 | test\_frequency.py | 1040: two cleanings in the plan year | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_02 | test\_frequency.py | 1040: third cleaning in the plan year | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_03 | test\_frequency.py | 1262: plan year starts 1 July, so a third cleaning in September is paid | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_04 | test\_frequency.py | 1040: second set of bitewings in the plan year | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_05 | test\_frequency.py | 1040: third examination in the plan year | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_06 | test\_frequency.py | 1720: crown on the same tooth inside 60 months | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_07 | test\_frequency.py | 1720: crown on another tooth | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| FRQ\_08 | test\_frequency.py | 1040: cleaning and scaling on one day, both paid | Claim Interface v2, section 5.9 | 2026 | Skipped | 2026-09-10 | P. Adams | Skipped, DEF-427 |
| FRQ\_09 | test\_frequency.py | 1720: crown on the same tooth, 60 months to the day | Claim Interface v2, section 5.9 | 2026 | Active | 2026-07-09 | P. Adams |   |
| ELG\_01 | test\_eligibility.py | Active member | Claim Interface v2, section 4; Group Benefit Summary 2026 | Current | Active | 2026-07-09 | P. Adams |   |
| ELG\_02 | test\_eligibility.py | Service after the member's coverage ended - returned | Claim Interface v2, section 4; Group Benefit Summary 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| ELG\_03 | test\_eligibility.py | Member number not on file - returned | Claim Interface v2, section 4; Group Benefit Summary 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| ELG\_04 | test\_eligibility.py | 1720: child is covered on the day before the 26th birthday | Claim Interface v2, section 4; Group Benefit Summary 2026 | Current | Active | 2026-07-09 | P. Adams |   |
| ELG\_05 | test\_eligibility.py | 1720: coverage ends on the 26th birthday | Claim Interface v2, section 4; Group Benefit Summary 2026 | Current | Active | 2026-07-09 | P. Adams |   |
| ELG\_06 | test\_eligibility.py | Spouse is not subject to the age limit | Claim Interface v2, section 4; Group Benefit Summary 2026 | Current | Active | 2026-07-09 | P. Adams |   |
| ELG\_07 | test\_eligibility.py | 1187: filed 200 days after the service | Claim Interface v2, section 4; Group Benefit Summary 2026 | Current | Active | 2026-07-09 | P. Adams |   |
| ELG\_08 | test\_eligibility.py | 1040: filed more than 12 months after the service - returned | Claim Interface v2, section 4; Group Benefit Summary 2026 | 2026 | Active | 2026-11-10 | N. Sorensen | Taken from a returned submission, November 2026 |
| ELG\_09 | test\_eligibility.py | 1040: received 12 months to the day after the service | Claim Interface v2, section 4; Group Benefit Summary 2026 | 2025/2026 | Active | 2026-07-09 | P. Adams |   |
| ELG\_10 | test\_eligibility.py | Group number not on file - returned | Claim Interface v2, section 4; Group Benefit Summary 2026 | 2026 | Active | 2026-07-09 | P. Adams |   |
| RUN\_01 | test\_runout.py | 1040: December service received in January is paid on the December schedule | DEF-380; Fee Schedules 2025 and 2026 | 2025/2026 | Active | 2026-07-09 | P. Adams |   |
| RUN\_02 | test\_runout.py | 1040: 2025 deductible was met, so none is taken on a 2025 service received in 2026 | DEF-380; Fee Schedules 2025 and 2026 | 2025/2026 | Active | 2026-07-09 | P. Adams |   |
| RUN\_03 | test\_runout.py | 1040: one claim, one line each side of 1 January - each year takes its own deductible | DEF-380; Fee Schedules 2025 and 2026 | 2025/2026 | Active | 2026-07-09 | P. Adams |   |
| RUN\_04 | test\_runout.py | 1040: a 2025 crown paid in January does not reduce the 2026 maximum | DEF-380; Fee Schedules 2025 and 2026 | 2025/2026 | Active | 2026-07-09 | P. Adams |   |
| RUN\_05 | test\_runout.py | 1262: plan year runs July to June, so 1 January does not restart the deductible | DEF-380; Fee Schedules 2025 and 2026 | 2025/2026 | Active | 2026-07-09 | P. Adams |   |

… (16 more rows in the original file)

## claimcore-27.1.0rc2.zip

[Open the file](inputs/claimcore-27.1.0rc2.zip) · ZIP archive, 10 KB

```
claimcore-27.1.0rc2/BUILD.txt  (139 bytes)
claimcore-27.1.0rc2/claimcore/__init__.py  (215 bytes)
claimcore-27.1.0rc2/claimcore/config/fees_2026.csv  (617 bytes)
claimcore-27.1.0rc2/claimcore/config/fees_2027.csv  (618 bytes)
claimcore-27.1.0rc2/claimcore/config/groups.json  (14,644 bytes)
claimcore-27.1.0rc2/claimcore/config/members.csv  (1,602 bytes)
claimcore-27.1.0rc2/claimcore/config/procedures.csv  (2,395 bytes)
claimcore-27.1.0rc2/claimcore/config.py  (1,176 bytes)
claimcore-27.1.0rc2/claimcore/dates.py  (696 bytes)
claimcore-27.1.0rc2/claimcore/edits.py  (3,652 bytes)
claimcore-27.1.0rc2/claimcore/engine.py  (7,921 bytes)
claimcore-27.1.0rc2/claimcore/eob.py  (1,101 bytes)
claimcore-27.1.0rc2/claimcore/money.py  (703 bytes)
```

## claimcore-regression-26.2.zip

[Open the file](inputs/claimcore-regression-26.2.zip) · ZIP archive, 14 KB

```
claimcore-regression-26.2/README.md  (2,079 bytes)
claimcore-regression-26.2/data/benefit_grid.csv  (13,923 bytes)
claimcore-regression-26.2/fixtures/negative_claims.json  (2,756 bytes)
claimcore-regression-26.2/helpers.py  (2,592 bytes)
claimcore-regression-26.2/run_suite.py  (1,381 bytes)
claimcore-regression-26.2/tests/__init__.py  (0 bytes)
claimcore-regression-26.2/tests/test_benefits.py  (7,019 bytes)
claimcore-regression-26.2/tests/test_cob.py  (2,128 bytes)
claimcore-regression-26.2/tests/test_eligibility.py  (2,315 bytes)
claimcore-regression-26.2/tests/test_eob.py  (2,903 bytes)
claimcore-regression-26.2/tests/test_frequency.py  (3,064 bytes)
claimcore-regression-26.2/tests/test_grid.py  (1,467 bytes)
claimcore-regression-26.2/tests/test_runout.py  (2,549 bytes)
claimcore-regression-26.2/tests/test_submission.py  (3,367 bytes)
```

## nightly\_26.2\_2026-12-11.log

[Open the file](inputs/nightly_26.2_2026-12-11.log) · log, 12 KB

```
ClaimCore 26.2.0   suite run 2026-12-11 02:15
test_BEN_01_preventive_in_full (tests.test_benefits.Benefits.test_BEN_01_preventive_in_full)
1040: preventive at 100%, no deductible ... ok
test_BEN_02_basic_after_deductible (tests.test_benefits.Benefits.test_BEN_02_basic_after_deductible)
1040: filling, $50 deductible then 80% ... ok
test_BEN_03_major_after_deductible (tests.test_benefits.Benefits.test_BEN_03_major_after_deductible)
1040: crown, $50 deductible then 50% ... ok
test_BEN_04_deductible_once_a_year (tests.test_benefits.Benefits.test_BEN_04_deductible_once_a_year)
1040: deductible is not taken again on a later claim in the year ... ok
test_BEN_05_deductible_over_two_lines (tests.test_benefits.Benefits.test_BEN_05_deductible_over_two_lines)
1720: $100 deductible, $98.00 filling uses most of it and the next line the rest ... ok
test_BEN_06_annual_maximum_caps_payment (tests.test_benefits.Benefits.test_BEN_06_annual_maximum_caps_payment)
1040: $1,400.00 already paid, $1,500 maximum, crown pays the last $100.00 ... ok
test_BEN_07_annual_maximum_used_up (tests.test_benefits.Benefits.test_BEN_07_annual_maximum_used_up)
1040: nothing left of the maximum ... ok
test_BEN_08_alternate_benefit_1040 (tests.test_benefits.Benefits.test_BEN_08_alternate_benefit_1040)
1040: posterior composite paid as amalgam ... ok
test_BEN_09_alternate_benefit_1187 (tests.test_benefits.Benefits.test_BEN_09_alternate_benefit_1187)
1187: two-surface posterior composite paid as amalgam after the deductible ... ok
test_BEN_10_no_alternate_benefit_1262 (tests.test_benefits.Benefits.test_BEN_10_no_alternate_benefit_1262)
1262: posterior composite paid as composite ... ok
test_BEN_11_out_of_network_1187 (tests.test_benefits.Benefits.test_BEN_11_out_of_network_1187)
1187: out of network filling at 60%, member owes the rest of the charge ... ok
test_BEN_12_root_canal_basic_or_major (tests.test_benefits.Benefits.test_BEN_12_root_canal_basic_or_major)
Molar root canal: basic for 1040, major for 1187 ... ok
test_BEN_13_scaling_is_major_1305 (tests.test_benefits.Benefits.test_BEN_13_scaling_is_major_1305)
1305: scaling and root planing, $75 deductible then 50% ... ok
test_BEN_14_perio_maintenance_1305 (tests.test_benefits.Benefits.test_BEN_14_perio_maintenance_1305)
1305: periodontal maintenance is a major service ... ok
test_BEN_15_preventive_uses_maximum_1419 (tests.test_benefits.Benefits.test_BEN_15_preventive_uses_maximum_1419)
1419: cleaning counts toward the $2,000 maximum ... ok
test_BEN_16_deductible_1720 (tests.test_benefits.Benefits.test_BEN_16_deductible_1720)
1720: $100 deductible ... ok
test_BEN_17_family_deductible (tests.test_benefits.Benefits.test_BEN_17_family_deductible)
1040: family of four, all with fillings ... ok
test_BEN_18_major_1533 (tests.test_benefits.Benefits.test_BEN_18_major_1533)
1533: crown at 50%, deductible met ... ok
test_BEN_19_annual_maximum_1533 (tests.test_benefits.Benefits.test_BEN_19_annual_maximum_1533)
1533: $900.00 already paid, $1,000 maximum ... ok
test_BEN_20_charge_below_schedule (tests.test_benefits.Benefits.test_BEN_20_charge_below_schedule)
Charge lower than the schedule: the charge is the allowed amount ... ok
test_BEN_21_totals_match_lines (tests.test_benefits.Benefits.test_BEN_21_totals_match_lines)
Claim totals are the sum of the lines ... ok
test_COB_01_pays_balance_of_allowed (tests.test_cob.Coordination.test_COB_01_pays_balance_of_allowed)
1040: primary paid $50.00 of a $71.50 cleaning ... ok
test_COB_02_primary_paid_allowed_in_full (tests.test_cob.Coordination.test_COB_02_primary_paid_allowed_in_full)
1040: primary paid the whole allowed amount ... ok
test_COB_03_non_duplication_1187 (tests.test_cob.Coordination.test_COB_03_non_duplication_1187)
1187: pays only what its own benefit exceeds the primary payment by ... ok
test_COB_04_basic_service_limited_to_balance (tests.test_cob.Coordination.test_COB_04_basic_service_limited_to_balance)
1040: filling, primary paid $60.00 of $98.00, balance $38.00 ... skipped 'DEF-412 secondary payment not limited to the balance on basic services'
test_COB_05_primary_paid_nothing (tests.test_cob.Coordination.test_COB_05_primary_paid_nothing)
1040: primary denied, normal benefit is paid ... ok
test_COB_06_only_actual_payment_uses_maximum (tests.test_cob.Coordination.test_COB_06_only_actual_payment_uses_maximum)
1040: the maximum is reduced by what was paid, not by the normal benefit ... ok
test_ELG_01_active_member (tests.test_eligibility.Eligibility.test_ELG_01_active_member)
Active member ... ok
test_ELG_02_terminated_member (tests.test_eligibility.Eligibility.test_ELG_02_terminated_member)
Service after the member's coverage ended - returned ... ok
test_ELG_03_unknown_member (tests.test_eligibility.Eligibility.test_ELG_03_unknown_member)
Member number not on file - returned ... ok
test_ELG_04_child_turns_26_tomorrow (tests.test_eligibility.Eligibility.test_ELG_04_child_turns_26_tomorrow)
1720: child is covered on the day before the 26th birthday ... ok
test_ELG_05_child_turns_26_today (tests.test_eligibility.Eligibility.test_ELG_05_child_turns_26_today)
1720: coverage ends on the 26th birthday ... ok
test_ELG_06_no_age_limit_for_spouse (tests.test_eligibility.Eligibility.test_ELG_06_no_age_limit_for_spouse)
Spouse is not subject to the age limit ... ok
test_ELG_07_filed_in_time (tests.test_eligibility.Eligibility.test_ELG_07_filed_in_time)
1187: filed 200 days after the service ... ok
test_ELG_08_filed_late (tests.test_eligibility.Eligibility.test_ELG_08_filed_late)
1040: filed more than 12 months after the service - returned ... ok
test_ELG_09_filed_on_last_day (tests.test_eligibility.Eligibility.test_ELG_09_filed_on_last_day)
1040: received 12 months to the day after the service ... ok
test_ELG_10_unknown_group (tests.test_eligibility.Eligibility.test_ELG_10_unknown_group)
Group number not on file - returned ... ok
test_EOB_01_header (tests.test_eob.Output.test_EOB_01_header)
Claim number and plan name are printed ... ok
test_EOB_02_every_line_printed (tests.test_eob.Output.test_EOB_02_every_line_printed)
Each service is printed with what the plan paid ... ok
test_EOB_03_member_share_not_more_than_allowed (tests.test_eob.Output.test_EOB_03_member_share_not_more_than_allowed)
In network the member never owes more than the allowed amount ... ok
test_EOB_04_denied_line_explained (tests.test_eob.Output.test_EOB_04_denied_line_explained)
A denied line carries its remark in words ... ok
test_EOB_05_long_plan_name_wraps (tests.test_eob.Output.test_EOB_05_long_plan_name_wraps)
Plan names over 60 characters wrap ... skipped 'DEF-431 long plan names run into the margin'
test_EOB_06_remittance_csv_header (tests.test_eob.Output.test_EOB_06_remittance_csv_header)
Legacy remittance file: heading row ... ok
test_EOB_07_remittance_csv_rows (tests.test_eob.Output.test_EOB_07_remittance_csv_rows)
Legacy remittance file: one row for each service ... ok
test_EOB_08_returned_claim_notice (tests.test_eob.Output.test_EOB_08_returned_claim_notice)
A returned claim prints a notice, not an empty EOB ... skipped 'DEF-405 returned claims print a blank page'
test_FRQ_01_two_cleanings_paid (tests.test_frequency.Frequency.test_FRQ_01_two_cleanings_paid)
1040: two cleanings in the plan year ... ok
test_FRQ_02_third_cleaning_denied (tests.test_frequency.Frequency.test_FRQ_02_third_cleaning_denied)
1040: third cleaning in the plan year ... ok
test_FRQ_03_limit_restarts_with_plan_year (tests.test_frequency.Frequency.test_FRQ_03_limit_restarts_with_plan_year)
1262: plan year starts 1 July, so a third cleaning in September is paid ... ok
test_FRQ_04_bitewings_once (tests.test_frequency.Frequency.test_FRQ_04_bitewings_once)
1040: second set of bitewings in the plan year ... ok
test_FRQ_05_third_exam_denied (tests.test_frequency.Frequency.test_FRQ_05_third_exam_denied)
1040: third examination in the plan year ... ok
test_FRQ_06_crown_within_five_years (tests.test_frequency.Frequency.test_FRQ_06_crown_within_five_years)
1720: crown on the same tooth inside 60 months ... ok
test_FRQ_07_crown_other_tooth (tests.test_frequency.Frequency.test_FRQ_07_crown_other_tooth)
1720: crown on another tooth ... ok
test_FRQ_08_cleaning_same_day_as_scaling (tests.test_frequency.Frequency.test_FRQ_08_cleaning_same_day_as_scaling)
1040: cleaning and scaling on one day, both paid ... skipped 'DEF-427 cleaning denied when scaling is done the same day'
test_FRQ_09_crown_after_five_years (tests.test_frequency.Frequency.test_FRQ_09_crown_after_five_years)
1720: crown on the same tooth, 60 months to the day ... ok
test_GRD_01_benefit_grid (tests.test_grid.Grid.test_GRD_01_benefit_grid)
Allowed and paid amounts for this year's rows of the grid ... ok
test_GRD_02_schedule_amounts (tests.test_grid.Grid.test_GRD_02_schedule_amounts)
Every schedule amount is the one the engine allows ... ok
test_RUN_01_prior_year_schedule (tests.test_runout.RunOut.test_RUN_01_prior_year_schedule)
1040: December service received in January is paid on the December schedule ... ok
test_RUN_02_prior_year_deductible (tests.test_runout.RunOut.test_RUN_02_prior_year_deductible)
1040: 2025 deductible was met, so none is taken on a 2025 service received in 2026 ... ok
test_RUN_03_claim_covers_both_years (tests.test_runout.RunOut.test_RUN_03_claim_covers_both_years)
1040: one claim, one line each side of 1 January - each year takes its own deductible ... ok
test_RUN_04_runout_leaves_new_maximum_alone (tests.test_runout.RunOut.test_RUN_04_runout_leaves_new_maximum_alone)
1040: a 2025 crown paid in January does not reduce the 2026 maximum ... ok
test_RUN_05_july_plan_year_runs_on (tests.test_runout.RunOut.test_RUN_05_july_plan_year_runs_on)
1262: plan year runs July to June, so 1 January does not restart the deductible ... ok
test_SUB_01_clean_claim_accepted (tests.test_submission.Submission.test_SUB_01_clean_claim_accepted)
A complete claim is processed ... ok
test_SUB_02_member_id_missing (tests.test_submission.Submission.test_SUB_02_member_id_missing)
No member number - returned ... ok
test_SUB_03_received_date_missing (tests.test_submission.Submission.test_SUB_03_received_date_missing)
No received date - returned ... ok
test_SUB_04_billing_npi_missing (tests.test_submission.Submission.test_SUB_04_billing_npi_missing)
No billing NPI - returned ... ok
test_SUB_05_no_service_lines (tests.test_submission.Submission.test_SUB_05_no_service_lines)
Claim without services - returned ... ok
test_SUB_06_bad_service_date (tests.test_submission.Submission.test_SUB_06_bad_service_date)
Date of service not a date - returned ... ok
test_SUB_07_negative_charge (tests.test_submission.Submission.test_SUB_07_negative_charge)
Negative charge - returned ... ok
test_SUB_08_unknown_procedure (tests.test_submission.Submission.test_SUB_08_unknown_procedure)
Procedure code not on file - returned ... ok
test_SUB_09_crown_without_tooth (tests.test_submission.Submission.test_SUB_09_crown_without_tooth)
Crown without a tooth number - returned ... ok
test_SUB_10_service_after_receipt (tests.test_submission.Submission.test_SUB_10_service_after_receipt)
Service dated after the claim was received - returned ... ok
test_SUB_11_duplicate_service_new_claim_number (tests.test_submission.Submission.test_SUB_11_duplicate_service_new_claim_number)
Same member, code, date and tooth sent again under a new claim number - returned ... ok
test_SUB_12_claim_number_reused (tests.test_submission.Submission.test_SUB_12_claim_number_reused)
Same claim number sent twice - second one returned ... ok
test_SUB_13_other_tooth_is_not_duplicate (tests.test_submission.Submission.test_SUB_13_other_tooth_is_not_duplicate)
Same code and date on another tooth is paid ... ok
test_SUB_14_other_date_is_not_duplicate (tests.test_submission.Submission.test_SUB_14_other_date_is_not_duplicate)
Same code and tooth on another date is paid ... ok

----------------------------------------------------------------------
Ran 75 tests in 0.105s

OK (skipped=4)
```
