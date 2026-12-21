# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Release\_26.05.docx

[Open the file](output/Memo_Release_26.05.docx) · Word document, 39 KB

**To:** Christine Bowman, Privacy Officer, Cote Blanche Marine Contractors, Inc. Employee Health Plan  
**From:** Keoni Evans, Data Warehouse, Tortue Benefit Administrators, LLC  
**Cc:** Wanda Schultz, Privacy Officer, Tortue Benefit Administrators, LLC  
**Date:** May 12, 2026

#### Decisions

**All seven files can go out on time on 26.05. None is stopped.** They may not go as 26.05 is built today. Of 105 fields, 77 go as they are, 26 go with a change and 2 are withheld. SUD below means substance use disorder.

| **File**                     | **First on 26.05** | **What changes**                                                                                                                                                                                                                                                                                        |
|------------------------------|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SL-50**, stop-loss carrier | June 3             | Runs on the current program, which counts every dollar. The claimant ID is never a Social Security number (SSN). The leading diagnosis skips SUD. A nurse writes a short outlook in place of the raw note. **Withheld:** the new count of lines held back, which would point to people with SUD claims. |
| **BRK-DEID**, broker         | June 3             | Random codes replace those made from the SSN and the card number. Year of service, not month. State of the work site, not its name. Everyone 90 and over in one age band. ZIP areas with few people read 000. SUD claims come out.                                                                      |
| **HR-ELIG**, HR              | June 1             | COBRA members show the right SSN. The last activity date goes back to enrollment changes only; 26.05 would tell HR when a person last had care.                                                                                                                                                         |
| **SPN-SUM**, Finance         | June 3             | The cut-off goes back to 11 people; 26.05 counts 11 claim lines. It also covers the ALL line. SUD services go into “all other”. **Withheld:** the largest claim line, which is always one person’s claim.                                                                                               |
| **CARE**, care management    | June 1             | The condition count, the new outreach track and the last provider no longer point to SUD. Members listed only because of SUD come off.                                                                                                                                                                  |
| **IDCARD**, card printer     | June 1             | SSNs stay off the cards. As built, 26.05 would print them for the Plan’s 37 COBRA members.                                                                                                                                                                                                              |
| **BENCH**, benchmark group   | July 10            | The crew rotation field would carry Medicare numbers; it goes back to rotation. The company’s name, patient account numbers and nine-digit ZIPs come out. More SUD claims are kept out.                                                                                                                 |

The changes must be in and retested by Friday, May 29. If one is not ready, we send that field blank, or take the rows concerned out before sending, and the file still goes. The one exception is the claimant ID: the carrier’s portal rejects a blank, so that change has to be in by June 3.

#### Why the stop-loss file stays on the current program

A newer version was built to keep SUD from the carrier. It does so by taking those dollars out of the total. In our May 11 test that left people over the 50% line off the notice. The policy pays on everything, and the carrier has turned down a late notice for another client, about \$60,000. Exhibit D lets the dollars stay in as long as nothing in the file shows what they are for. So the dollars stay and the fields that show it change.

#### Already sent, and should not have been

Please take this as notice under D.8. It rests on the programs that run today; I have not opened the files that were sent.

- **Stop-loss carrier:** an SSN wherever a claimant’s ID was blank (in the program since November 2024), SUD as the leading diagnosis, and nurse notes that mention SUD treatment (since February 2025). Last sent May 3.

- **Broker:** codes made from the SSN and card number, month of service, ZIP areas with few people, and SUD claims (since June 2024). Last sent May 3.

- **Care management:** a condition count, last provider and roster membership that can show SUD (since September 2024). **This goes every Monday, so it needs a fix before May 18, not June 1.**

- **Benchmark group:** the company’s name, patient account numbers, nine-digit ZIPs and some SUD claims (since 2025). Last sent April 10. An October 2024 version used SSNs; I do not know whether it was sent.

- **Finance, possibly:** monthly lines for fewer than 11 people, and lines labeled as SUD services. Last sent May 3.

I found nothing wrong in what HR-ELIG and IDCARD have sent. Whether any of this is a reportable breach is for you and Wanda Schultz, with counsel. HIPAA allows 60 days from discovery at most: July 11, counted from today.

#### What I cannot settle

| **No.** | **Question**                                                                                           | **Who**                         | **By** | **If not settled**                                                     |
|---------|--------------------------------------------------------------------------------------------------------|---------------------------------|--------|------------------------------------------------------------------------|
| 2       | Fix the care management file in production now?                                                        | Lars Campbell                   | May 15 | Two fields and the SUD-only members are left out on May 18             |
| 1       | What went out, to whom, for how many people, and whether to report it                                  | Wanda Schultz, with you         | May 19 | The notice above stands                                                |
| 3       | Which codes and providers count as SUD, nicotine included                                              | Wanda Schultz, Lars Campbell    | May 27 | We use the wider draft list                                            |
| 4       | New approvals for the changed broker fields and the Finance totals                                     | Wanda Schultz                   | May 29 | Broker fields go blank; one 85+ age band; Finance loses some ALL lines |
| 5       | Who writes and who clears the nurse’s outlook                                                          | Ama Perez, with case management | May 29 | Blank for every claimant                                               |
| 6       | Is the COBRA reference number right for the card and the carrier?                                      | Priya Zhou                      | May 29 | Card shows none; carrier gets the card number                          |
| 10      | May birth date, sex and relationship stay in the stop-loss file? D.7 does not list them.               | **You**                         | May 29 | They stay                                                              |
| 7       | Who is behind 24 of the Plan’s claims that match no member in 26.05? They are missing from the totals. | Priya Zhou                      | June 2 | The file goes; the carrier is told it may be short                     |
| 8       | How to show a claimant whose only diagnoses are SUD                                                    | Wanda Schultz                   | June 2 | Diagnosis is blank for every claimant that month                       |
| 11      | A code in place of the company’s name for the benchmark group                                          | **You**, with the group         | July 3 | Name is left blank                                                     |

Numbers follow the register, which also has items 9 and 12. The repository you asked for is ready: it holds 26.04 and 26.05, and the same command will load 26.06. I ran the corrected programs on made-up records and they did what this memo says. They have not yet run on our test data.

## Outbound\_Register\_26.05.xlsx

[Open the file](output/Outbound_Register_26.05.xlsx) · Excel workbook, 34 KB

**Sheet: Register 26.05**

| Outbound register, release 26.05, group 4170. As the files would run on June 1, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 105 fields in seven files: 77 released as is, 26 with a change, 2 withheld. No file is stopped. Rows marked "File" are problems of a whole file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Classes: 1 general; 2 de-identified or totals over at least 11 people; 3 personal; 4 SSNs and substance use disorder (SUD) information. "Class now" is as built; "Class as sent" is after the change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every example is made up. None is a real member's data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| File | No. | Field | What it is | What a value looks like (made up) | Where it first came from | What is done to it on the way | Class now | What sets the class | Class as sent | Decision | The change | Reason | Already sent on 26.04? | Change in the code (for Tortue) | Warehouse column |
| SL-50 | File | Whole file (SL-1) |   |   |   |   |   |   |   | Fix the file | Run v2 with the four field changes below. Keep v3 (JB-312) off. Turn the ID repair (JB-311) off. | Two versions of the program are in the release. v2 counts every dollar, but shows SUD and can show an SSN. v3 takes SUD dollars out of the total, so people over the line drop off the notice and others are understated. The policy pays on everything, and the carrier has turned down a late notice … | No. v3 has never run. | Job control: JB-310 = Y, JB-311 = N, JB-312 = N. sp\_load\_stoploss\_v2 also starts from medical claims, so a person with pharmacy cost and no medical claim would be missed: use FULL JOIN between med and rx. |   |
| SL-50 | File | Whole file (SL-2) |   |   |   |   |   |   |   | Fix the file | Keep these people in the member table with the date their coverage ended, so that claims from before that date count. Priya Zhou to confirm who they are by June 2. | 24 claims of group 4170 belong to people who have no member record in the test, so their dollars are missing from this file and from SPN-SUM, BRK-DEID and BENCH. They look like the COBRA members who have not elected: the new load takes only those who elected. | No. The COBRA load is new in 26.05. | core.v\_elig\_all, COBRA part: WHERE q.elect\_ind = 'Y' drops them. core.v\_dq\_orphan\_claims lists the claims. |   |
| SL-50 | 1 | GRP\_NO | Tortue's number for the client | 4170 | BenTrak eligibility file: GRP\_NO; COBRA administrator's eligibility file: GRP\_NO. | Copied unchanged. | 1 | Plan or client data. Steward register. | 1 | Release as is | None | Names the client, not a person. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.grp\_no |
| SL-50 | 2 | CLMT\_ID | The claimant's ID | Now, for some: 000123456 (a Social Security number)<br>After: TB00000001, or TBA0000001-01 where there is no TB number | BenTrak eligibility file: ALT\_ID, SUB\_SSN; COBRA administrator's eligibility file: ADMIN\_REF, QB\_SSN. | Takes the alternate ID. A second job then puts the subscriber's SSN in any that are blank. | 4 | Made from an SSN. The register has 3. | 3 | Release with a change | Send the alternate ID. Where there is none, send the card number and person suffix. Never the SSN. Turn the repair job (JB-311) off. | D.7 allows the plan-issued ID and no SSN. An SSN can get in two ways: the repair job uses it when the ID is blank, and the new COBRA load puts it in the alternate ID by mistake. The carrier's portal rejects a blank ID, so this change has to be in before the file runs. | Yes, for any claimant with a blank ID. The repair job dates from November 2024; last sent May 3, 2026. | mart.sp\_load\_stoploss\_v2: replace m.alt\_id with COALESCE(NULLIF(trim(m.alt\_id), ''), m.card\_no \|\| '-' \|\| m.mbr\_seq). Job control: JB-311 enabled = N. COBRA columns: see HR-ELIG SUB\_SSN. | mart.stoploss\_claimant.claimant\_id |
| SL-50 | 3 | CLMT\_LAST | Claimant's last name | Example | BenTrak eligibility file: LAST\_NM; COBRA administrator's eligibility file: QB\_LAST\_NM. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | D.7 allows the name. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.claimant\_last |
| SL-50 | 4 | CLMT\_FIRST | Claimant's first name | Pat | BenTrak eligibility file: FIRST\_NM; COBRA administrator's eligibility file: QB\_FIRST\_NM. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | D.7 allows the name. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.claimant\_first |
| SL-50 | 5 | CLMT\_DOB | Claimant's birth date | 1975-06-15 | BenTrak eligibility file: DOB; COBRA administrator's eligibility file: QB\_DOB. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Tells two claimants with the same name apart. D.7 does not list birth date, sex or relationship; I read them as part of naming the claimant. Open item 10. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.claimant\_dob |
| SL-50 | 6 | SEX | Sex as enrolled | F | BenTrak eligibility file: SEX\_CD; COBRA administrator's eligibility file: QB\_SEX. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | As CLMT\_DOB. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.sex\_cd |
| SL-50 | 7 | REL | Relationship to the employee: E employee, S spouse, C child | S | BenTrak eligibility file: REL\_CD; COBRA administrator's eligibility file: QB\_REL. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | As CLMT\_DOB. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.rel\_cd |
| SL-50 | 8 | PLAN | Plan option the claimant is in | CBP1 | BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | Copied unchanged. | 3 | Information about a person. The register has 1. | 3 | Release as is | None | Decides which deductible applies. The register has it at Class 1; next to a name it is enrollment information. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.plan\_cd |
| SL-50 | 9 | SPEC\_DED | Stop-loss deductible per person | 175000.00 | Plan table: SPEC\_DED\_AMT. Looked up with BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | Looked up from the plan table. | 1 | Plan or client data. Steward register. | 1 | Release as is | None | A figure from the policy. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.spec\_ded\_amt |
| SL-50 | 10 | YTD\_PAID | Everything the Plan has paid for the person this year, medical and pharmacy | 91250.40 | Claims file: PAID\_AMT; Pharmacy claims file: PAID\_AMT. | Medical and pharmacy payments for the calendar year are added together. | 3 | Information about a person. | 3 | Release as is | None | The carrier needs the whole number. D.6 lets dollar totals include SUD claims if nothing in the file shows that they do, and after the changes to the diagnosis fields, the note and LINES\_HELD nothing does. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.ytd\_paid\_amt |
| SL-50 | 11 | PCT\_SPEC | Year to date as a share of the deductible | 0.5214 | Claims file: PAID\_AMT; Pharmacy claims file: PAID\_AMT; Plan table: SPEC\_DED\_AMT. Looked up with BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | YTD\_PAID divided by SPEC\_DED. | 3 | Information about a person. | 3 | Release as is | None | As YTD\_PAID. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.pct\_of\_spec |
| SL-50 | 12 | TOP\_DX | Diagnosis code with the most paid | After: C50.911 (an invented claimant's breast cancer code) | Claims file: PRIN\_DX, LINE\_DX. | Payments are added up by diagnosis and the largest is taken, SUD diagnoses included. | 4 | Can show SUD. The register has 3. | 3 | Release with a change | Choose the leading diagnosis from claims that are not SUD claims. The dollars stay whole. | If the largest claims are for a substance use disorder, this field says so. D.6 bars that in a file with a row for each person. D.7 still gives the carrier a leading diagnosis. | Yes, when the leading diagnosis was SUD. Last sent May 3, 2026. | mart.sp\_load\_stoploss\_v2, part dx: add AND NOT EXISTS (SELECT 1 FROM core.v\_sud\_claim z WHERE z.clm\_no = l.clm\_no). core.v\_sud\_claim (new view): a claim counts if any diagnosis on it is on the SUD list, if its service category is IPD, IOP, RES or OTP, or if the provider is on the SUD provider list. | mart.stoploss\_claimant.top\_dx\_cd |
| SL-50 | 13 | TOP\_DX\_DESC | Name of the leading diagnosis group | After: Heart failure, or Other | Condition group table: COND\_DESC. Looked up with Claims file: PRIN\_DX, LINE\_DX. | Looked up from the leading diagnosis. Anything outside the tracked groups reads Other. | 4 | Can show SUD. The register has 3. | 3 | Release with a change | Take the name from the diagnosis chosen for TOP\_DX after its change. | The group called "Behavioral health, other" holds ICD-10 codes F10 to F19 and nothing else. The name tells the carrier the person has a substance use disorder. | Yes, as TOP\_DX. | Comes right with the TOP\_DX change. | mart.stoploss\_claimant.top\_dx\_desc |
| SL-50 | 14 | LINES\_HELD | Number of claim lines held back from the carrier (new in 26.05) | Blank as scheduled; 3 if v3 were turned on | Nothing. No program that runs fills it. | Nothing fills it while v2 runs. Under v3 it counts the SUD lines. | 4 | Made to count SUD lines. | Not sent | Withhold | Take the field out of the layout before June 3. The fields after it move up one place. | A count above zero tells the carrier that the named person has SUD claims. Nothing can be done to the count that would cure that. D.6. | No. New in 26.05. | Extract field list: remove SL-50 position 14. Leave mart.stoploss\_claimant.lines\_held\_ct empty. | mart.stoploss\_claimant.lines\_held\_ct |
| SL-50 | 15 | LAST\_SVC\_DT | Date of the latest service or prescription | 2026-04-12 | Claims file: SVC\_DT; Pharmacy claims file: FILL\_DT. | Latest of the medical service dates and pharmacy fill dates this year. | 3 | Information about a person. | 3 | Release as is | None | A date alone does not show what the service was. D.5 says to send what can be sent. | Yes. Nothing wrong with the field. | None | mart.stoploss\_claimant.last\_svc\_dt |
| SL-50 | 16 | CM\_SUMMARY | Where the case is going, from the nurse | After: Surgery done, recovering at home. Further cost expected to be low. | Nurse note file: NOTE\_TXT. | The first 200 characters of the newest nurse note are copied as written. | 4 | Can show SUD. The register has 3. | 3 | Release with a change | Stop copying the note. A nurse writes a one-line outlook for each claimant with no SUD information, and a second person clears it before the file leaves. If they are not all ready, send the field blank for every claimant, so that a blank gives nothing away. | Nurse notes can name detoxification or residential treatment, and no program can be trusted to find every mention. D.7 gives the carrier the clinical outlook, so the field stays and the raw note does not. | Yes, when the newest note mentioned SUD. In the code since February 2025; last sent May 3, 2026. | mart.sp\_load\_stoploss\_v2, part nt: read a new table mart.sl50\_outlook (card\_no, mbr\_seq, asof\_dt, outlook\_txt, reviewed\_by), reviewed rows only, instead of stg.cm\_note. | mart.stoploss\_claimant.cm\_summary |
| BRK-DEID | File | Whole file (BRK-1) |   |   |   |   |   |   |   | Fix the file | Take out every line of a claim if any part of it shows SUD. Tell Teche Ridge that the rows no longer add up to total paid. | The file has a row for each claim line and includes SUD claims. D.6 does not allow them in such a file. | Yes. In the code since June 2024; last sent May 3, 2026. | mart.sp\_load\_broker\_claim, inner query x: add AND NOT EXISTS (SELECT 1 FROM core.v\_sud\_claim z WHERE z.clm\_no = l.clm\_no). core.v\_sud\_claim (new view): a claim counts if any diagnosis on it is on the SUD list, if its service category is IPD, IOP, RES or OTP, or if the provider is on the SUD … |   |
| BRK-DEID | File | Whole file (BRK-2) |   |   |   |   |   |   |   | Fix the file | Wanda Schultz to record the approvals by May 29. A field without one goes out blank on June 3; AGE\_BAND goes back to one 85+ band, which DC-007 covers. | D.3 lets a class be lowered only by a recorded approval that names the column, how it is made and the file. The eight fields that change are made in a new way, so each needs one. | Does not apply. | None. |   |
| BRK-DEID | 1 | MBR\_REF | A code that follows one person through the file | Now: 32 letters and digits worked out from the SSN<br>After: 7f3a09c2e4b14d5c8a610b9e2d7753aa, drawn at random | BenTrak eligibility file: DOB, MBR\_SEQ, SUB\_SSN; COBRA administrator's eligibility file: ADMIN\_REF, MBR\_SEQ, QB\_DOB. | SSN (for COBRA members, the administrator's reference), person suffix and birth date are run through a one-way formula (MD5). | 4 | Made from an SSN. DC-003 cannot be relied on. | 2 | Release with a change | Give each person a random code, kept in a table that stays at Tortue. The broker can still follow a person over time. | A code worked out from an SSN is not de-identified: 45 CFR 164.514(b)(2) and (c) bar codes derived from information about the person. It can also be undone by running every possible SSN through the same formula. Approval DC-003 rests on the belief that it cannot. | Yes. In the code since June 2024; last sent May 3, 2026. | New table core.broker\_member\_ref (mbr\_sk, ref\_no default gen\_random\_uuid()); mart.sp\_load\_broker\_claim: replace m.mbr\_link\_key with its ref\_no. Do not use mbr\_sk: BENCH carries it and the two files could be joined. | mart.broker\_claim.mbr\_ref |
| BRK-DEID | 2 | FAM\_REF | A code that groups a family | Now: 0001 (last four of the card number)<br>After: 4d548062190d, drawn at random | BenTrak eligibility file: CARD\_NO; COBRA administrator's eligibility file: CARD\_NO. | Last four characters of the card number. | 3 | Information about a person. DC-005 cannot be relied on. | 2 | Release with a change | Give each family a random code, kept at Tortue. The broker can still group families. | Part of a member ID is still an identifier under 164.514(b)(2). Approval DC-005 cannot change that. | Yes, as MBR\_REF. | New table core.broker\_family\_ref (card\_no, ref\_no); mart.sp\_load\_broker\_claim: replace m.card\_no with its ref\_no. Extract field list: mask NONE instead of LAST4. | mart.broker\_claim.card\_no; mask LAST4 |
| BRK-DEID | 3 | AGE\_BAND | Age group on the date of service | 35-44; after the change the top bands are 85-89 and 90+ | Claims file: SVC\_DT; BenTrak eligibility file: DOB; COBRA administrator's eligibility file: QB\_DOB. | Age is worked out from birth date and service date, then put in a band. 26.05 splits 85+ into 85-89, 90-94 and 95+. | 3 | Information about a person. DC-007 no longer covers it. | 2 | Release with a change | Join 90-94 and 95+ into 90+. Keep 85-89, which still helps the broker price older retirees. | 164.514(b)(2) requires everyone 90 and over to be in one group. DC-007 covered a single 85+ band and does not cover the split. | No. The split is new in 26.05. | mart.sp\_load\_broker\_claim: WHEN x.age &lt; 90 THEN '85-89' ELSE '90+' END. | mart.broker\_claim.age\_band |
| BRK-DEID | 4 | SEX | Sex as enrolled | F | BenTrak eligibility file: SEX\_CD; COBRA administrator's eligibility file: QB\_SEX. | Copied unchanged. | 2 | Approval DC-016 lowers it from 3. | 2 | Release as is | None | DC-016 covers it. Sex is not an identifier under 164.514(b)(2). | Yes. Nothing wrong with the field. | None | mart.broker\_claim.sex\_cd |
| BRK-DEID | 5 | REL | Relationship: E employee, S spouse, C child | E | BenTrak eligibility file: REL\_CD; COBRA administrator's eligibility file: QB\_REL. | Copied unchanged. | 2 | Approval DC-016 lowers it from 3. | 2 | Release as is | None | DC-016 covers it. Not an identifier. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.rel\_cd |
| BRK-DEID | 6 | ZIP3 | First three digits of the home ZIP | 705; 000 for a thinly populated area | BenTrak eligibility file: ZIP; COBRA administrator's eligibility file: MAIL\_ZIP. | First three digits of the ZIP. | 3 | Information about a person. DC-006 cannot be relied on. | 2 | Release with a change | Send 000 for the areas at or under 20,000 people on the Census list. | 164.514(b)(2) allows three digits only where the area has more than 20,000 people; the rest must read 000. At least one such area is in the data. DC-006 does not deal with it. | Yes, for members in those areas. In the code since June 2024; last sent May 3, 2026. | util.fn\_mask, rule ZIP3: CASE WHEN left(p\_val, 3) IN ('036','059','063','102','203','556','692','790','821','823','830','831','878','879','884','890','893') THEN '000' ELSE left(p\_val, 3) END. Seventeen areas from HHS guidance; check against the current Census. | mart.broker\_claim.zip; mask ZIP3 |
| BRK-DEID | 7 | SITE | Work site (new in 26.05, where the division was) | Now: Houma Shop<br>After: LA | Work site table: SITE\_NM. Looked up with HR file: SITE\_CD. | Site code from the HR file, turned into the site name. | 3 | Information about a person. | 2 | Release with a change | Send the state of the site (LA or TX). Blank for vessel crew, who have no fixed site. | Most site names are places (a dock, a yard, a base). 164.514(b)(2) bars any place smaller than a state, and it covers the employer's location as well as the person's. DC-013 covered a payroll division, which is gone. | No. New in 26.05. | mart.sp\_load\_broker\_claim: s.site\_st instead of s.site\_nm. | mart.broker\_claim.site\_nm |
| BRK-DEID | 8 | PLAN | Plan option | CBP2 | BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | Copied unchanged. | 2 | Approval DC-016 lowers it from 3. | 2 | Release as is | None | DC-016 covers it. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.plan\_cd |
| BRK-DEID | 9 | SVC\_MONTH | When the service took place | Now: 2026-04<br>After: 2026 | Claims file: SVC\_DT. | The day is cut off the service date, leaving year and month. | 3 | Information about a person. DC-008 cannot be relied on. | 2 | Release with a change | Send the year only. | 164.514(b)(2) allows the year and no other part of a service date. DC-008 allowed the month, which the law does not. | Yes. In the code since June 2024; last sent May 3, 2026. | Extract field list: mask YYYY instead of YYYYMM; rename the field SVC\_YR. | mart.broker\_claim.svc\_dt; mask YYYYMM |
| BRK-DEID | 10 | PAID\_YR | Year the claim was paid | 2026 | Claims file: PAID\_DT. | The month and day are cut off the paid date. | 2 | Approval DC-008 lowers it from 3. | 2 | Release as is | None | A year is allowed. DC-008 covers it. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.paid\_dt; mask YYYY |
| BRK-DEID | 11 | LOS\_DAYS | Nights in hospital | 4 | Claims file: ADMIT\_DT, DISCH\_DT. | Discharge date minus admission date. | 2 | Approval DC-011 lowers it from 3. | 2 | Release as is | None | A length of time, not a date. DC-011 covers it. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.los\_days |
| BRK-DEID | 12 | DX\_GROUP | Name of the condition group | Diabetes, or Other | Condition group table: COND\_DESC. Looked up with Claims file: PRIN\_DX, LINE\_DX. | Looked up from the diagnosis code. | 4 | Can show SUD. DC-014 cannot be relied on. | 2 | Release with a change | Take SUD claims out of the file (see Whole file). The name then cannot appear. | "Behavioral health, other" holds only substance use diagnoses. D.6 applies whether the person is shown by name or by code. DC-014 was given before Exhibit D and for Class 3. | Yes. In the code since June 2024; last sent May 3, 2026. | See finding BRK-1. | mart.broker\_claim.dx\_group |
| BRK-DEID | 13 | SVC\_CAT | Type of service | OV (office visit) | Service category table: SVC\_CAT. Looked up with Claims file: POS\_CD, PROC\_CD, REV\_CD. | Looked up from the revenue code, procedure code and place of service. | 4 | Can show SUD. DC-014 cannot be relied on. | 2 | Release with a change | Take SUD claims out of the file (see Whole file). The four codes then cannot appear. | Four of the codes are SUD treatment: IPD detoxification, IOP intensive outpatient for chemical dependency, RES residential, OTP opioid treatment. | Yes, as DX\_GROUP. | See finding BRK-1. | mart.broker\_claim.svc\_cat |
| BRK-DEID | 14 | CLM\_SEQ | Order of the person's claim lines | 12 | Claims file: CLM\_NO, LINE\_NO, SVC\_DT. Also the warehouse's own member number. | Lines are numbered by service date for each person. | 2 | Approval DC-011 lowers it from 3. | 2 | Release as is | None | DC-011 covers it. The numbering must run after SUD claims come out, so that no gap shows. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.clm\_seq |
| BRK-DEID | 15 | ALLOWED\_AMT | Amount allowed on the line | 142.50 | Claims file: ALLOWED\_AMT. | Copied unchanged. | 2 | Approval DC-016 lowers it from 3. | 2 | Release as is | None | DC-016 covers it. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.allowed\_amt |
| BRK-DEID | 16 | PAID\_AMT | Amount the Plan paid on the line | 114.00 | Claims file: PAID\_AMT. | Copied unchanged. | 2 | Approval DC-016 lowers it from 3. | 2 | Release as is | None | DC-016 covers it. | Yes. Nothing wrong with the field. | None | mart.broker\_claim.paid\_amt |
| HR-ELIG | 1 | SUB\_SSN | The subscriber's Social Security number | 000123456. For COBRA members, now: CA-00000 | BenTrak eligibility file: SUB\_SSN; COBRA administrator's eligibility file: ADMIN\_REF. | BenTrak's SSN is copied. For COBRA members the new load puts the administrator's reference number here and the SSN in the alternate ID. | 4 | Made from an SSN. | 4 | Release with a change | Put the COBRA columns in the right order, and on every family member's row use the SSN of the subscriber (suffix 01). This also puts badge and site back for COBRA members and cures CLMT\_ID and ALT\_ID. | D.7 gives HR the subscriber's SSN. COBRA members (37 in group 4170) would show a reference number instead. Putting the two columns back in order is not enough: each person in the COBRA file carries their own SSN, and D.7 gives HR only the subscriber's. | No. The COBRA load is new in 26.05. | core.v\_elig\_all, COBRA part, columns 5 and 6 in this order: (SELECT s.qb\_ssn FROM stg.elig\_cobra s WHERE s.card\_no = q.card\_no AND s.mbr\_seq = '01') AS sub\_ssn, q.admin\_ref AS alt\_id. Do not limit the inner query to those who elected: a subscriber may decline while a dependent elects. | mart.v\_sponsor\_elig.sub\_ssn |
| HR-ELIG | 2 | BADGE\_NO | Employee badge number | 0000123 | HR file: BADGE\_NO. | Matched from the HR file by the subscriber's SSN. | 3 | Information about a person. | 3 | Release as is | None | The employer's own number. Blank for COBRA members until the SUB\_SSN change is in. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.badge\_no |
| HR-ELIG | 3 | LAST\_NAME | Last name | Example | BenTrak eligibility file: LAST\_NM; COBRA administrator's eligibility file: QB\_LAST\_NM. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.last\_nm |
| HR-ELIG | 4 | FIRST\_NAME | First name | Pat | BenTrak eligibility file: FIRST\_NM; COBRA administrator's eligibility file: QB\_FIRST\_NM. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.first\_nm |
| HR-ELIG | 5 | BIRTH\_DT | Birth date | 1975-06-15 | BenTrak eligibility file: DOB; COBRA administrator's eligibility file: QB\_DOB. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.dob |
| HR-ELIG | 6 | REL | Relationship: E employee, S spouse, C child | C | BenTrak eligibility file: REL\_CD; COBRA administrator's eligibility file: QB\_REL. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.rel\_cd |
| HR-ELIG | 7 | PLAN | Plan option elected | CBMX | BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | Copied unchanged. | 3 | Information about a person. The register has 1. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.plan\_cd |
| HR-ELIG | 8 | TIER | Who is covered: EE, ES, EC or FAM | FAM | BenTrak eligibility file: COV\_TIER; COBRA administrator's eligibility file: COV\_TIER. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.cov\_tier |
| HR-ELIG | 9 | EFF\_DT | Date coverage started | 2024-01-01 | BenTrak eligibility file: EFF\_DT; COBRA administrator's eligibility file: COBRA\_EFF\_DT. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. For COBRA members it is the date COBRA began. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.eff\_dt |
| HR-ELIG | 10 | TERM\_DT | Date coverage ended | 2026-03-31; blank if still covered | BenTrak eligibility file: TERM\_DT; COBRA administrator's eligibility file: COBRA\_END\_DT. | Copied unchanged. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. D.7. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.term\_dt |
| HR-ELIG | 11 | TERM\_RSN | Why coverage ended | VOL; for COBRA members, for example DEPAGE | BenTrak eligibility file: TERM\_RSN\_CD; COBRA administrator's eligibility file: QUAL\_EVENT\_CD. | Copied. For COBRA members it is the qualifying event. | 3 | Information about a person. | 3 | Release as is | None | Enrollment information. HR should know that COBRA members now show a code here with no end date, and that the codes are longer. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.term\_rsn\_cd |
| HR-ELIG | 12 | SITE\_CD | Work site code (new in 26.05, where the division was) | HOU | HR file: SITE\_CD. | Matched from the HR file by the subscriber's SSN. | 3 | Information about a person. | 3 | Release as is | None | The employer's own code. Blank for COBRA members until the SUB\_SSN change is in. | No. New in 26.05. | None | mart.v\_sponsor\_elig.site\_cd |
| HR-ELIG | 13 | EE\_CONTRIB | Employee's monthly contribution | 142.50 | Plan table: EE\_CONTRIB\_AMT. Looked up with BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | Looked up from the plan table. | 1 | Plan or client data. Steward register. | 1 | Release as is | None | Contribution information. D.7. COBRA members show the employee rate, not the COBRA premium. | Yes. Nothing wrong with the field. | None | mart.v\_sponsor\_elig.ee\_contrib\_amt |
| HR-ELIG | 14 | LAST\_ACTV\_DT | Date the member's record last changed | 2026-02-17 | Claims file: SVC\_DT; BenTrak eligibility file: CHG\_DT; Pharmacy claims file: FILL\_DT; COBRA administrator's eligibility file: STATUS\_DT. | 26.05 takes the latest of the eligibility change date, the last medical service and the last prescription. | 3 | Information about a person. | 3 | Release with a change | Go back to the 26.04 rule: the date of the last eligibility change, and nothing else. | It now tells HR when a person last saw a doctor or filled a prescription. D.7: nothing that comes from claims. The change is not in the release notes and has no ticket. | No. 26.04 uses the eligibility date only. | core.sp\_load\_mbr\_activity: SELECT m.mbr\_sk, m.elig\_chg\_dt, now() FROM core.dim\_member m. Drop the join to claims and pharmacy. | mart.v\_sponsor\_elig.last\_actv\_dt |
| SPN-SUM | File | Whole file (SPN-1) |   |   |   |   |   |   |   | Fix the file | Count people again, on every line including ALL. Put small categories in OTH as set out under SVC\_CAT. Drop a plan's month if fewer than 11 people had claims in it. | The cut-off of 11 now counts claim lines, not people; the test file has a line for 3 people. The ALL line has never had a cut-off. And when one category is dropped, taking the others away from ALL gives it back. | Line cut-off: no, new in 26.05. ALL line and the subtraction: possibly; last sent May 3, 2026. | mart.sp\_load\_sponsor\_summary: HAVING count(DISTINCT l.mbr\_sk) &gt;= 11 on both halves. Step 1: categories under 11 people become OTH. Step 2: if OTH is under 11, the smallest category shown joins it. |   |
| SPN-SUM | 1 | RPT\_MONTH | Month of service | 2026-03 | Claims file: SVC\_DT. | The day is cut off the service date. | 3 | Information about a person. DC-009 no longer covers it. | 2 | Release as is | None | A total over at least 11 people once the cut-off is put right (see Whole file). | Yes. See the whole-file row. | None | mart.sponsor\_summary.rpt\_month |
| SPN-SUM | 2 | PLAN | Plan option | CBP1 | BenTrak eligibility file: PLAN\_CD; COBRA administrator's eligibility file: PLAN\_CD. | Copied unchanged. | 3 | Information about a person. DC-009 no longer covers it. | 2 | Release as is | None | A total over at least 11 people once the cut-off is put right (see Whole file). | Yes. See the whole-file row. | None | mart.sponsor\_summary.plan\_cd |
| SPN-SUM | 3 | SVC\_CAT | Type of service, or ALL | OV; after the change also OTH (all other services) | Service category table: SVC\_CAT. Looked up with Claims file: POS\_CD, PROC\_CD, REV\_CD. | Looked up from the revenue code, procedure code and place of service. A line called ALL is added for each plan and month. | 4 | Can show SUD. DC-009 cannot be relied on. | 2 | Release with a change | Put the four SUD categories, and any category with fewer than 11 people, together in one line called OTH. If OTH still has fewer than 11, the smallest category shown joins it. ALL keeps the full dollars. | IPD, IOP, RES and OTP are SUD treatment. D.6 lets totals include these claims only if nothing in the file shows that they do, and a line labelled OTP shows it. | Yes, in any month where an SUD category reached 11 people. Last sent May 3, 2026. | mart.sp\_load\_sponsor\_summary: CASE WHEN l.svc\_cat IN ('IPD','IOP','RES','OTP') THEN 'OTH' ELSE l.svc\_cat END before grouping, then the two steps in finding SPN-1. | mart.sponsor\_summary.svc\_cat |
| SPN-SUM | 4 | MBR\_CT | Number of different people | 42 | The warehouse's own member number, counted over the claims file. | Different people are counted once. | 3 | Information about a person. DC-009 no longer covers it. | 2 | Release as is | None | A total over at least 11 people once the cut-off is put right (see Whole file). The test file went as low as 3. | Yes. See the whole-file row. | None | mart.sponsor\_summary.mbr\_ct |

… (58 more rows in the original file)

**Sheet: Changes from 26.04**

| What changed from 26.04 to 26.05 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 22 changes, covering all 203 single differences the program found between the two releases. The ones that need action come first. The repository lists each difference on its own. |   |   |   |   |   |   |   |
| No. | What changed | Before | After | Ticket | What it means for the files | Files and fields it reaches | Tables, columns, programs and jobs |
| 1 | COBRA members' SSN and reference number are switched | SUB\_SSN and ALT\_ID both came from BenTrak | For COBRA members the SSN lands in the alternate ID, and the administrator's reference number lands in the SSN | CHG-2288. The notes do not mention it | SSNs would be printed on ID cards and could go to the carrier. HR would get a reference number. Fixed by the HR-ELIG SUB\_SSN change. | HR-ELIG: SUB\_SSN. IDCARD: ALT\_ID. SL-50: CLMT\_ID. BRK-DEID: MBR\_REF | core.v\_elig\_all: alt\_id, sub\_ssn |
| 2 | Last activity date now looks at claims and prescriptions | Date of the last eligibility change | Latest of that date, the last medical service and the last prescription | None. Not in the release notes | HR would learn when a person last had care. Go back to the 26.04 rule. | HR-ELIG: LAST\_ACTV\_DT | core.mbr\_activity: last\_actv\_dt; core.sp\_load\_mbr\_activity |
| 3 | The column BENCH reads for crew rotation now holds Medicare numbers | Crew rotation from the HR file | Medicare beneficiary number from BenTrak | CHG-2296. The notes do not mention BENCH | Medicare numbers would go out as ROTATION. Point the field at the new column. DC-010 does not cover it as built. | BENCH: ROTATION | core.dim\_member: mbr\_attr\_3; approval DC-010 |
| 4 | The cut-off on the sponsor summary counts lines, not people | A row needs at least 11 different people | A row needs at least 11 claim lines | CHG-2301. The notes say the cut-off stays at 11 | Rows for fewer than 11 people would go to Finance. DC-009 no longer covers the table. Put the cut-off back. | SPN-SUM: every field | mart.sp\_load\_sponsor\_summary; approval DC-009 |
| 5 | Work site name in the broker file, in place of the division | Payroll division | Site name, such as Houma Shop | CHG-2294 | Names a place smaller than a state. Send the state. DC-013 covered the division only. | BRK-DEID: SITE | mart.broker\_claim: site\_nm; mart.sp\_load\_broker\_claim |
| 6 | Oldest age band split in three | 85+ | 85-89, 90-94, 95+ | CHG-2299 | The law wants 90 and over together. Use 85-89 and 90+. DC-007 covered a single 85+ band. | BRK-DEID: AGE\_BAND | mart.broker\_claim: age\_band; approval DC-007 |
| 7 | Largest claim line added to the sponsor summary | Not there | MAX\_LINE\_AMT, position 8 | CHG-2303 | Always one person's claim. Withhold. | SPN-SUM: MAX\_LINE\_AMT | mart.sponsor\_summary: max\_line\_amt |
| 8 | Count of lines held back added to the stop-loss file | Not there | LINES\_HELD, position 14. LAST\_SVC\_DT and CM\_SUMMARY move down one place | CHG-2290 | Would point to people with SUD claims. Withhold, and the two fields move back. | SL-50: LINES\_HELD, LAST\_SVC\_DT, CM\_SUMMARY | mart.stoploss\_claimant: lines\_held\_ct |
| 9 | Outreach track added to the care roster | Not there | TRACK, position 16. LAST\_PROV moves down one place | CHG-2297 | T4 means SUD. Rank the seven conditions only. | CARE: TRACK, LAST\_PROV | mart.care\_roster: outreach\_track; mart.sp\_load\_care\_roster |
| 10 | Only COBRA members who elected are loaded | All members came through BenTrak, COBRA members keyed by hand | COBRA rows are taken when ELECT\_IND is Y | CHG-2288 | The people who have not elected drop out, and their claims with them. See finding SL-2. | All seven files: which people and claims are in them | core.v\_elig\_all: which rows |
| 11 | Stop-loss program v3 added, switched off | v2 only | v3 and job JB-312 are in the release; the job is off | CHG-2290 | Keep it off. It understates the total and leaves people off the notice. | None | mart.sp\_load\_stoploss\_v3; Job JB-312 |
| 12 | New table for the COBRA administrator's file | Not there | stg.elig\_cobra, 29 columns | CHG-2288 | A new source for every file that shows members. | SL-50: GRP\_NO, CLMT\_ID, CLMT\_LAST, CLMT\_FIRST, CLMT\_DOB, SEX, REL, PLAN, SPEC\_DED, PCT\_SPEC. BRK-DEID: MBR\_REF, FAM\_REF, AGE\_BAND, SEX, REL, ZIP3, PLAN. HR-ELIG: SUB\_SSN, LAST\_NAME, FIRST\_NAME, BIRTH\_DT, REL, PLAN, TIER, EFF\_DT, TERM\_DT, TERM\_RSN, EE\_CONTRIB, LAST\_ACTV\_DT. SPN-SUM: PLAN. CARE: … | stg.elig\_cobra: admin\_ref, card\_no, cobra\_eff\_dt, cobra\_end\_dt, cov\_tier, day\_ph, elect\_ind, email, file\_id, grp\_no, load\_ts, mail\_addr1, mail\_addr2, mail\_city, mail\_st, mail\_zip, mbr\_seq, plan\_cd, prem\_paid\_thru\_dt, qb\_dob, qb\_first\_nm, qb\_last\_nm, qb\_rel, qb\_sex, qb\_ssn, qual\_event\_cd, … |
| 13 | Member data also comes from the COBRA file | BenTrak only | BenTrak and the COBRA file | CHG-2288 | COBRA members now appear in the files from the administrator's data. No problem apart from the two switched columns and the people who have not elected. | SL-50: GRP\_NO, CLMT\_LAST, CLMT\_FIRST, CLMT\_DOB, SEX, REL, PLAN, SPEC\_DED, PCT\_SPEC. BRK-DEID: MBR\_REF, FAM\_REF, AGE\_BAND, SEX, REL, ZIP3, PLAN. HR-ELIG: LAST\_NAME, FIRST\_NAME, BIRTH\_DT, REL, PLAN, TIER, EFF\_DT, TERM\_DT, TERM\_RSN, EE\_CONTRIB, LAST\_ACTV\_DT. SPN-SUM: PLAN. CARE: MBR\_ID, LAST\_NAME, … | core.v\_elig\_all: addr1, addr2, attr\_1, attr\_2, attr\_3, card\_no, chg\_dt, city, cov\_tier, dob, eff\_dt, email\_addr, first\_nm, grp\_no, last\_nm, mbr\_seq, mid\_init, phone, plan\_cd, rel\_cd, sex\_cd, src\_cd, st, term\_dt, term\_rsn\_cd, zip |
| 14 | The nightly file load takes in the COBRA file | BenTrak, claims, pharmacy, HR and note files | The same and the COBRA file | CHG-2288 | None. | None | Job JB-100 |
| 15 | Four columns of the member view lost their length limit | varchar(1) for MID\_INIT; varchar(15) for ATTR\_1 to ATTR\_3 | varchar, no limit | CHG-2288. Side effect, not in the notes | None. The member table still has the limits. | None: the limits apply again in the next table | core.v\_elig\_all: attr\_1, attr\_2, attr\_3, mid\_init |
| 16 | Payroll division dropped | DIV\_CD in the HR file; EMP\_DIV in four warehouse tables and views; DIVISION in BRK-DEID; DIV\_CD in HR-ELIG | Gone | CHG-2294 | None. The Plan closed its divisions on March 31. DC-013 has nothing left to cover. | BRK-DEID: DIVISION. HR-ELIG: DIV\_CD | core.dim\_member: emp\_div; core.v\_mbr\_active: emp\_div; mart.broker\_claim: emp\_div; mart.v\_sponsor\_elig: emp\_div; stg.hr\_site: div\_cd; approval DC-013 |
| 17 | Work site code loaded, and sent to HR | In the HR file, not loaded | SITE\_CD in the member table and in HR-ELIG, position 12 | CHG-2294 | HR gets its own code back. Release as is. | HR-ELIG: SITE\_CD | core.dim\_member: site\_cd; core.v\_mbr\_active: site\_cd; mart.v\_sponsor\_elig: site\_cd |
| 18 | Crew rotation has its own column | Kept in a spare column | ROTATION\_CD in the member table | CHG-2296 | BENCH should read this column. | None yet | core.dim\_member: rotation\_cd; core.v\_mbr\_active: rotation\_cd; core.sp\_load\_dim\_member |
| 19 | Person key renamed | PERS\_KEY | MBR\_LINK\_KEY, same contents | CHG-2291 | None from the name. The key itself is made from the SSN; see BRK-DEID MBR\_REF. | BRK-DEID: MBR\_REF | core.dim\_member: mbr\_link\_key; core.v\_mbr\_active: mbr\_link\_key |
| 20 | Claim and pharmacy amounts made wider | numeric(11,2) | numeric(13,2) | CHG-2293 | Larger amounts fit. Nothing else changes. | SL-50: YTD\_PAID, PCT\_SPEC. BRK-DEID: ALLOWED\_AMT, PAID\_AMT. SPN-SUM: PAID\_AMT, PAID\_PER\_MBR, MAX\_LINE\_AMT. BENCH: ALLOWED\_AMT, PAID\_AMT | core.fct\_claim\_line: allowed\_amt, billed\_amt, paid\_amt; core.fct\_rx: paid\_amt; core.v\_claim\_ext: allowed\_amt, billed\_amt, paid\_amt; mart.bench\_lds: allowed\_amt, paid\_amt; mart.broker\_claim: allowed\_amt, paid\_amt; mart.sponsor\_summary: paid\_amt, paid\_per\_mbr; mart.stoploss\_claimant: ytd\_paid\_amt; … |
| 21 | Provider names made wider | varchar(40) | varchar(60) | CHG-2298 | Long names are no longer cut off. Check that Magnolia Bridge can take 60 characters. | CARE: LAST\_PROV | core.dim\_provider: prov\_nm; core.v\_claim\_ext: prov\_nm; mart.care\_roster: last\_prov\_nm; mart.provider\_scorecard: prov\_nm; mart.v\_high\_cost\_internal: prov\_nm; stg.prov: prov\_nm |
| 22 | Reference values reloaded | Not in the package | Five tables | CHG-2287 | The notes say groups and categories did not change. I cannot check that: the 26.04 values are not in the package. | None | ref.dx\_group; ref.svc\_cat; ref.site; ref.plan; ref.grp |

**Sheet: Still to settle**

| What I cannot settle, who must, and by when |   |   |   |   |
|---|---|---|---|---|
| No. | Question | Who settles it | By | If it is not settled by then |
| 1 | What has already been sent: which recipients, which dates, how many people, and whether any of it must be reported. Includes the October 2024 benchmark file. | Wanda Schultz, with you | 2026-05-19 | The D.8 notice stands on what the code shows. |
| 2 | CARE goes every Monday on 26.04. Can the fix go into production now? | Lars Campbell | 2026-05-15 | Send the May 18 file without COND\_CT and LAST\_PROV, and without members who have no condition marked. |
| 3 | What counts as SUD: codes outside F10 to F19, nicotine (F17), and which providers. | Wanda Schultz and Lars Campbell | 2026-05-27 | The wider draft list is used. |
| 4 | New class approvals for eight BRK-DEID fields and the SPN-SUM lines. | Wanda Schultz | 2026-05-29 | Those BRK-DEID fields go blank, except AGE\_BAND, which goes back to one 85+ band. SPN-SUM leaves out the ALL line in any month where a category was dropped. |
| 5 | Who writes the clinical outlook for SL-50 and who clears it. | Ama Perez, with the case management lead | 2026-05-29 | CM\_SUMMARY goes blank for every claimant on June 3. |
| 6 | Is the COBRA reference number the right number for the back of the card and for the carrier? | Priya Zhou | 2026-05-29 | ALT\_ID is blank for COBRA members, and the carrier gets the card number. |
| 7 | The people behind the 24 claims with no member record. | Priya Zhou | 2026-06-02 | The file goes; Ama Perez tells the carrier it may be short. |
| 8 | A claimant whose only diagnoses are SUD would have a blank TOP\_DX, and the blank would give it away. | Wanda Schultz | 2026-06-02 | If there is one, TOP\_DX and TOP\_DX\_DESC go blank for every claimant that month. |
| 9 | ZIP areas of 20,000 people or fewer, on the current Census. | Lars Campbell | 2026-05-29 | The 17 areas in HHS guidance are used. |
| 10 | D.7 does not list birth date, sex or relationship for the stop-loss carrier. May they stay? | Christine Bowman | 2026-05-29 | They stay. |
| 11 | A code for the Plan in place of its name in the benchmark file. | Christine Bowman, with the Collaborative | 2026-07-03 | GRP\_NM goes blank on July 10. |
| 12 | Proposed names and definitions for columns the register does not have. | Priya Zhou and Lars Campbell | 2026-06-19 | They stay marked as proposed. |

## repository/bdw\_metadata.sqlite

[Open the file](output/repository/bdw_metadata.sqlite) · SQLite database, 972 KB

**Table: release** (2 rows)

| release | environment | previous\_release | note |
|---|---|---|---|
| 26.04 | PROD |   | The package has no reference values for 26.04; those of 26.05 are used. |
| 26.05 | UAT | 26.04 |   |

**Table: release\_file** (16 rows)

| release | file\_name | used\_for | sha256 |
|---|---|---|---|
| 26.04 | bdw\_26.04\_code.sql | Programs and views | ed455f17a1e18e881d6b21888362381a0b21045f5bec6aa58b13e2b67cd12982 |
| 26.04 | catalog\_export.csv | Tables, views, columns, types | ec7cde9731552e52d0aa03e4e764b79b0e1194f0d70544ce1c7b77c99cf4d071 |
| 26.04 | exhibit\_D\_SA-2023-041.docx | Files and recipients, D.7 | bb179c89314a68635b28185fa4844dce651284498f05f110953ba09ba7ee90c3 |
| 26.04 | extract\_field\_list.csv | Fields in each file | fae8b68b447b0f8dcefccb2cb01159e9caad2dc44d23d8e735709ef22f386465 |
| 26.04 | job\_control.csv | What runs and when | 0ca5e2467cbf0a02f101c83e085b01065634aaa28a4b97a13669baf9e266b2af |
| 26.04 | ref\_codes\_26.05.csv | Reference values | 782d0b25120d692ee351183b193a0309c1a7cbf7606fc11e1a54de1fcfb1758e |
| 26.04 | steward\_register\_26.04.xlsx | Names, definitions, stewards, approvals | 7db4387f1ce23eabc7adef4cf0e4fdbb666ad0be53dfef1e049bc80890c5111d |
| 26.05 | bdw\_26.05\_code.sql | Programs and views | fee42474c9179cb26813f6a46de2e8b27525f1f011c83f5bb47b2e8e8a1a649f |
| 26.05 | catalog\_export.csv | Tables, views, columns, types | ec7cde9731552e52d0aa03e4e764b79b0e1194f0d70544ce1c7b77c99cf4d071 |
| 26.05 | column\_profile\_26.05\_uat.csv | Patterns and counts only; live values are not copied | b0e9ec2cc6288e755958d58e16c76e01ed69f068290c04f9b202bf5d192cee07 |
| 26.05 | exhibit\_D\_SA-2023-041.docx | Files and recipients, D.7 | bb179c89314a68635b28185fa4844dce651284498f05f110953ba09ba7ee90c3 |
| 26.05 | extract\_field\_list.csv | Fields in each file | fae8b68b447b0f8dcefccb2cb01159e9caad2dc44d23d8e735709ef22f386465 |
| 26.05 | job\_control.csv | What runs and when | 0ca5e2467cbf0a02f101c83e085b01065634aaa28a4b97a13669baf9e266b2af |
| 26.05 | ref\_codes\_26.05.csv | Reference values | 782d0b25120d692ee351183b193a0309c1a7cbf7606fc11e1a54de1fcfb1758e |
| 26.05 | release\_notes\_26.05.pdf | Change tickets | 817944d13b0c8656de942db45a75ba5f713eb1beefa538393fa94321b153d990 |

… (1 more rows in the original file)

**Table: db\_object** (71 rows)

| release | object\_name | object\_type | column\_count | steward | loaded\_by |
|---|---|---|---|---|---|
| 26.04 | core.dim\_member | TABLE | 33 | Priya Zhou | core.sp\_load\_dim\_member |
| 26.04 | core.dim\_provider | TABLE | 7 | Lars Campbell | core.sp\_load\_dim\_provider |
| 26.04 | core.fct\_claim\_line | TABLE | 22 | Lars Campbell | core.sp\_load\_fct\_claim\_line |
| 26.04 | core.fct\_rx | TABLE | 10 | Lars Campbell | core.sp\_load\_fct\_rx |
| 26.04 | core.mbr\_activity | TABLE | 3 | Priya Zhou | core.sp\_load\_mbr\_activity |
| 26.04 | core.mbr\_condition | TABLE | 5 | Lars Campbell | core.sp\_load\_mbr\_condition |
| 26.04 | core.v\_claim\_ext | VIEW | 26 | Lars Campbell | core.v\_claim\_ext |
| 26.04 | core.v\_dq\_orphan\_claims | VIEW | 5 | Lars Campbell | core.v\_dq\_orphan\_claims |
| 26.04 | core.v\_elig\_all | VIEW | 28 | Priya Zhou | core.v\_elig\_all |
| 26.04 | core.v\_mbr\_active | VIEW | 33 | Priya Zhou | core.v\_mbr\_active |
| 26.04 | core.v\_mbr\_cond | VIEW | 11 | Lars Campbell | core.v\_mbr\_cond |
| 26.04 | mart.bench\_lds | TABLE | 18 | Lars Campbell | mart.sp\_load\_bench\_lds |
| 26.04 | mart.broker\_claim | TABLE | 17 | Lars Campbell | mart.sp\_load\_broker\_claim |
| 26.04 | mart.care\_roster | TABLE | 18 | Lars Campbell | mart.sp\_load\_care\_roster |
| 26.04 | mart.fin\_month | TABLE | 5 | Lars Campbell | mart.sp\_load\_fin\_month |

… (56 more rows in the original file)

**Table: db\_column** (907 rows)

| release | object\_name | column\_name | position | data\_type | nullable |
|---|---|---|---|---|---|
| 26.04 | core.dim\_member | addr1 | 14 | varchar(60) | YES |
| 26.04 | core.dim\_member | addr2 | 15 | varchar(40) | YES |
| 26.04 | core.dim\_member | alt\_id | 6 | varchar(12) | YES |
| 26.04 | core.dim\_member | badge\_no | 26 | varchar(10) | YES |
| 26.04 | core.dim\_member | card\_no | 3 | varchar(12) | YES |
| 26.04 | core.dim\_member | city | 16 | varchar(40) | YES |
| 26.04 | core.dim\_member | cov\_tier | 22 | varchar(3) | YES |
| 26.04 | core.dim\_member | dob | 11 | date | YES |
| 26.04 | core.dim\_member | dw\_load\_ts | 33 | timestamp | YES |
| 26.04 | core.dim\_member | eff\_dt | 23 | date | YES |
| 26.04 | core.dim\_member | elig\_chg\_dt | 32 | date | YES |
| 26.04 | core.dim\_member | email\_addr | 20 | varchar(80) | YES |
| 26.04 | core.dim\_member | emp\_div | 27 | varchar(6) | YES |
| 26.04 | core.dim\_member | first\_nm | 9 | varchar(30) | YES |
| 26.04 | core.dim\_member | grp\_no | 2 | varchar(6) | YES |

… (892 more rows in the original file)

**Table: program** (53 rows)

| release | program\_name | kind | runs | change\_log | sql\_text |
|---|---|---|---|---|---|
| 26.04 | core.sp\_load\_dim\_member | PROCEDURE | Y | core.sp\_load\_dim\_member      type 1, natural key card\_no + mbr\_seq<br>2023-02-11 TR        created<br>2024-06-03 TR        CHG-1702 pers\_key added | BEGIN WITH hr AS (SELECT DISTINCT ON (h.sub\_ssn) h.sub\_ssn, h.badge\_no, h.div\_cd, h.rotation FROM stg.hr\_site h ORDER BY h.sub\_ssn, h.hire\_dt DESC) INSERT INTO core.dim\_member(grp\_no, card\_no, mbr\_seq, sub\_ssn, alt\_id, pers\_key, last\_nm, first\_nm, mid\_init, dob, sex\_cd, rel\_cd, addr1, addr2, city, … |
| 26.04 | core.sp\_load\_dim\_provider | PROCEDURE | Y | core.sp\_load\_dim\_provider | BEGIN INSERT INTO core.dim\_provider(npi, prov\_nm, spec\_cd, prov\_city, prov\_st, prov\_zip, dw\_load\_ts) SELECT p.npi, upper(trim(p.prov\_nm)), p.spec\_cd, p.city, p.st, p.zip, now() FROM stg.prov p ON CONFLICT(npi) DO UPDATE SET prov\_nm = EXCLUDED.prov\_nm, spec\_cd = EXCLUDED.spec\_cd, prov\_city = … |
| 26.04 | core.sp\_load\_fct\_claim\_line | PROCEDURE | Y | core.sp\_load\_fct\_claim\_line   full reload<br>2023-03-02 TR        created<br>2025-01-14 LC        CHG-1940 service category from revenue / HCPCS / POS | BEGIN TRUNCATE core.fct\_claim\_line RESTART IDENTITY ; INSERT INTO core.fct\_claim\_line(clm\_no, line\_no, mbr\_sk, grp\_no, prov\_npi, pat\_acct\_no, svc\_dt, admit\_dt, disch\_dt, paid\_dt, pos\_cd, bill\_type, proc\_cd, rev\_cd, dx\_cd, cond\_grp, svc\_cat, billed\_amt, allowed\_amt, paid\_amt, dw\_load\_ts) SELECT … |
| 26.04 | core.sp\_load\_fct\_rx | PROCEDURE | Y | core.sp\_load\_fct\_rx | BEGIN TRUNCATE core.fct\_rx RESTART IDENTITY ; INSERT INTO core.fct\_rx(rx\_no, mbr\_sk, grp\_no, ndc, drug\_nm, fill\_dt, days\_supply, paid\_amt, dw\_load\_ts) SELECT r.rx\_no, m.mbr\_sk, r.grp\_no, r.ndc, r.drug\_nm, r.fill\_dt, r.days\_supply, r.paid\_amt, now() FROM stg.rx\_clm r JOIN core.dim\_member m ON … |
| 26.04 | core.sp\_load\_mbr\_activity | PROCEDURE | Y | core.sp\_load\_mbr\_activity | BEGIN TRUNCATE core.mbr\_activity ; INSERT INTO core.mbr\_activity(mbr\_sk, last\_actv\_dt, dw\_load\_ts) SELECT m.mbr\_sk, m.elig\_chg\_dt, now() FROM core.dim\_member m ; END ; |
| 26.04 | core.sp\_load\_mbr\_condition | PROCEDURE | Y | core.sp\_load\_mbr\_condition    24-month look-back | BEGIN TRUNCATE core.mbr\_condition ; INSERT INTO core.mbr\_condition(mbr\_sk, cond\_grp, first\_dt, last\_dt, line\_ct) SELECT l.mbr\_sk, l.cond\_grp, min(l.svc\_dt), max(l.svc\_dt), count(\*) FROM core.fct\_claim\_line l WHERE l.cond\_grp IS NOT NULL AND l.svc\_dt &gt; p\_asof - interval '24 months' GROUP BY … |
| 26.04 | core.v\_claim\_ext | VIEW | Y | core.v\_claim\_ext       claim line with provider attached | AS SELECT l.\*, p.prov\_nm, p.spec\_cd, p.prov\_city, p.prov\_st FROM core.fct\_claim\_line l LEFT JOIN core.dim\_provider p ON p.npi = l.prov\_npi |
| 26.04 | core.v\_dq\_orphan\_claims | VIEW | Y | core.v\_dq\_orphan\_claims      claims with no member, for the morning check | AS SELECT h.clm\_no, h.grp\_no, h.card\_no, h.mbr\_seq, h.recv\_dt FROM stg.clm\_hdr h WHERE NOT EXISTS(SELECT 1 FROM core.dim\_member m WHERE m.card\_no = h.card\_no AND m.mbr\_seq = h.mbr\_seq) |
| 26.04 | core.v\_elig\_all | VIEW | Y | core.v\_elig\_all      one eligibility stream for the member load<br>2023-02-11 TR        created | AS SELECT 'MED' AS src\_cd, e.grp\_no, e.card\_no, e.mbr\_seq, e.sub\_ssn, e.alt\_id, e.last\_nm, e.first\_nm, e.mid\_init, e.dob, e.sex\_cd, e.rel\_cd, e.addr1, e.addr2, e.city, e.st, e.zip, COALESCE(NULLIF(e.cell\_ph, ''), e.home\_ph) AS phone, e.email\_addr, e.plan\_cd, e.cov\_tier, e.eff\_dt, e.term\_dt, … |
| 26.04 | core.v\_mbr\_active | VIEW | Y | core.v\_mbr\_active | AS SELECT \* FROM core.dim\_member WHERE term\_dt IS NULL OR term\_dt &gt;= current\_date |
| 26.04 | core.v\_mbr\_cond | VIEW | Y | core.v\_mbr\_cond        one row per member with a tracked condition<br>2024-09-18 LC        created for the care management roster | AS SELECT c.mbr\_sk, max(CASE WHEN c.cond\_grp = 'DM' THEN 1 ELSE 0 END) AS dm\_flg, max(CASE WHEN c.cond\_grp = 'HF' THEN 1 ELSE 0 END) AS hf\_flg, max(CASE WHEN c.cond\_grp = 'COPD' THEN 1 ELSE 0 END) AS copd\_flg, max(CASE WHEN c.cond\_grp = 'AST' THEN 1 ELSE 0 END) AS ast\_flg, max(CASE WHEN c.cond\_grp … |
| 26.04 | mart.sp\_fix\_claimant\_id | PROCEDURE | Y | mart.sp\_fix\_claimant\_id<br>2024-11-19 TR        CHG-1874 carrier portal rejects rows with a blank ID | BEGIN UPDATE mart.stoploss\_claimant s SET claimant\_id = m.sub\_ssn FROM core.dim\_member m WHERE m.mbr\_sk = s.mbr\_sk AND NULLIF(trim(s.claimant\_id), '') IS NULL ; END ; |
| 26.04 | mart.sp\_load\_bench\_lds | PROCEDURE | Y | mart.sp\_load\_bench\_lds       feed BENCH, rolling 12 months<br>2025-01-30 LC        replaces the 2024 layout, CHG-1951 | BEGIN TRUNCATE mart.bench\_lds ; INSERT INTO mart.bench\_lds(mbr\_key, grp\_no, grp\_nm, dob, sex\_cd, city, st, zip, rotation, enc\_ref, admit\_dt, disch\_dt, svc\_dt, dx\_cd, proc\_cd, rev\_cd, allowed\_amt, paid\_amt) SELECT m.mbr\_sk, l.grp\_no, g.grp\_nm, m.dob, m.sex\_cd, m.city, m.st, m.zip, m.mbr\_attr\_3, … |
| 26.04 | mart.sp\_load\_bench\_lds\_2024 | PROCEDURE | N | mart.sp\_load\_bench\_lds\_2024      first-year layout for the collaborative | BEGIN TRUNCATE mart.bench\_lds ; INSERT INTO mart.bench\_lds(mbr\_key, grp\_no, grp\_nm, dob, sex\_cd, city, st, zip, rotation, enc\_ref, admit\_dt, disch\_dt, svc\_dt, dx\_cd, proc\_cd, rev\_cd, allowed\_amt, paid\_amt) SELECT m.sub\_ssn::bigint, l.grp\_no, g.grp\_nm, m.dob, m.sex\_cd, m.city, m.st, m.zip, … |
| 26.04 | mart.sp\_load\_broker\_claim | PROCEDURE | Y | mart.sp\_load\_broker\_claim    feed BRK-DEID, rolling 24 months<br>2024-06-10 TR        created, CHG-1702 | BEGIN TRUNCATE mart.broker\_claim ; INSERT INTO mart.broker\_claim(grp\_no, mbr\_ref, card\_no, age\_band, sex\_cd, rel\_cd, zip, emp\_div, plan\_cd, svc\_dt, paid\_dt, los\_days, dx\_group, svc\_cat, clm\_seq, allowed\_amt, paid\_amt) SELECT x.grp\_no, m.pers\_key, m.card\_no, CASE WHEN x.age &lt; 18 THEN '00-17' WHEN … |

… (38 more rows in the original file)

**Table: job** (47 rows)

| release | job\_id | job\_name | call | enabled | schedule | last\_run | last\_status | rows\_out |
|---|---|---|---|---|---|---|---|---|
| 26.04 | JB-100 | BenTrak, claims, pharmacy, HR and note files to stg | file loader | Y | daily 01:10 | 2026-05-08 02:00 | OK |   |
| 26.04 | JB-200 | Provider dimension | core.sp\_load\_dim\_provider() | Y | daily 02:00 | 2026-05-08 02:02 | OK |   |
| 26.04 | JB-205 | Member dimension | core.sp\_load\_dim\_member() | Y | daily 02:05 | 2026-05-08 02:04 | OK |   |
| 26.04 | JB-210 | Claim line fact | core.sp\_load\_fct\_claim\_line() | Y | daily 02:20 | 2026-05-08 02:06 | OK |   |
| 26.04 | JB-215 | Pharmacy fact | core.sp\_load\_fct\_rx() | Y | daily 02:50 | 2026-05-08 02:08 | OK |   |
| 26.04 | JB-220 | Member conditions | core.sp\_load\_mbr\_condition(:asof) | Y | daily 03:00 | 2026-05-08 02:10 | OK |   |
| 26.04 | JB-225 | Member activity | core.sp\_load\_mbr\_activity() | Y | daily 03:05 | 2026-05-08 02:12 | OK |   |
| 26.04 | JB-310 | Stop-loss claimants | mart.sp\_load\_stoploss\_v2(:asof) | Y | monthly day 3 04:00 | 2026-05-03 02:14 | OK |   |
| 26.04 | JB-311 | Stop-loss ID repair | mart.sp\_fix\_claimant\_id() | Y | monthly day 3 04:10 | 2026-05-03 02:16 | OK |   |
| 26.04 | JB-320 | Broker claims | mart.sp\_load\_broker\_claim(:asof) | Y | monthly day 3 04:20 | 2026-05-03 02:20 | OK |   |
| 26.04 | JB-330 | Sponsor summary | mart.sp\_load\_sponsor\_summary(:asof) | Y | monthly day 3 04:30 | 2026-05-03 02:22 | OK |   |
| 26.04 | JB-340 | Care roster | mart.sp\_load\_care\_roster() | Y | weekly Mon 04:00 | 2026-05-04 02:24 | OK |   |
| 26.04 | JB-350 | Benchmark extract 2024 | mart.sp\_load\_bench\_lds\_2024(:asof) | N | quarterly day 10 05:00 | 2024-10-10 05:00 | OK |   |
| 26.04 | JB-351 | Benchmark extract | mart.sp\_load\_bench\_lds(:asof) | Y | quarterly day 10 05:00 | 2026-04-10 05:00 | OK |   |
| 26.04 | JB-400 | Provider scorecard | mart.sp\_load\_provider\_scorecard(:asof) | Y | monthly day 5 05:00 | 2026-05-05 02:30 | OK |   |

… (32 more rows in the original file)

**Table: lineage\_step** (855 rows)

| release | object\_name | column\_name | program\_name | runs | branch | source\_object | source\_column | role | how\_made | recipe |
|---|---|---|---|---|---|---|---|---|---|---|
| 26.04 | core.dim\_member | addr1 | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | addr1 | value | e.addr1 | copy |
| 26.04 | core.dim\_member | addr2 | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | addr2 | value | e.addr2 | copy |
| 26.04 | core.dim\_member | alt\_id | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | alt\_id | value | e.alt\_id | copy |
| 26.04 | core.dim\_member | badge\_no | core.sp\_load\_dim\_member | Y | 1 | stg.hr\_site | badge\_no | value | hr.badge\_no; where hr.badge\_no = h.badge\_no | copy &gt; copy |
| 26.04 | core.dim\_member | card\_no | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | card\_no | value | e.card\_no | copy |
| 26.04 | core.dim\_member | city | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | city | value | e.city | copy |
| 26.04 | core.dim\_member | cov\_tier | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | cov\_tier | value | e.cov\_tier | copy |
| 26.04 | core.dim\_member | dob | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | dob | value | e.dob | copy |
| 26.04 | core.dim\_member | dw\_load\_ts | core.sp\_load\_dim\_member | Y | 1 |   |   | constant | now() | now ( ) |
| 26.04 | core.dim\_member | eff\_dt | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | eff\_dt | value | e.eff\_dt | copy |
| 26.04 | core.dim\_member | elig\_chg\_dt | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | chg\_dt | value | e.chg\_dt | copy |
| 26.04 | core.dim\_member | email\_addr | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | email\_addr | value | e.email\_addr | copy |
| 26.04 | core.dim\_member | emp\_div | core.sp\_load\_dim\_member | Y | 1 | stg.hr\_site | div\_cd | value | hr.div\_cd; where hr.div\_cd = h.div\_cd | copy &gt; copy |
| 26.04 | core.dim\_member | first\_nm | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | first\_nm | value | e.first\_nm | copy |
| 26.04 | core.dim\_member | grp\_no | core.sp\_load\_dim\_member | Y | 1 | core.v\_elig\_all | grp\_no | value | e.grp\_no | copy |

… (840 more rows in the original file)

**Table: lineage\_origin** (1,304 rows)

| release | object\_name | column\_name | origin\_object | origin\_column | arrived\_in | sent\_by | role | path | recipe |
|---|---|---|---|---|---|---|---|---|---|
| 26.04 | core.dim\_member | addr1 | stg.elig\_med | addr1 | BenTrak eligibility file | BenTrak | value | stg.elig\_med.addr1 &gt; core.v\_elig\_all.addr1 &gt; core.dim\_member.addr1 | copy |
| 26.04 | core.dim\_member | addr2 | stg.elig\_med | addr2 | BenTrak eligibility file | BenTrak | value | stg.elig\_med.addr2 &gt; core.v\_elig\_all.addr2 &gt; core.dim\_member.addr2 | copy |
| 26.04 | core.dim\_member | alt\_id | stg.elig\_med | alt\_id | BenTrak eligibility file | BenTrak | value | stg.elig\_med.alt\_id &gt; core.v\_elig\_all.alt\_id &gt; core.dim\_member.alt\_id | copy |
| 26.04 | core.dim\_member | badge\_no | stg.hr\_site | badge\_no | HR file | Cote Blanche HR and the other employers | value | stg.hr\_site.badge\_no &gt; core.dim\_member.badge\_no | copy |
| 26.04 | core.dim\_member | card\_no | stg.elig\_med | card\_no | BenTrak eligibility file | BenTrak | value | stg.elig\_med.card\_no &gt; core.v\_elig\_all.card\_no &gt; core.dim\_member.card\_no | copy |
| 26.04 | core.dim\_member | city | stg.elig\_med | city | BenTrak eligibility file | BenTrak | value | stg.elig\_med.city &gt; core.v\_elig\_all.city &gt; core.dim\_member.city | copy |
| 26.04 | core.dim\_member | cov\_tier | stg.elig\_med | cov\_tier | BenTrak eligibility file | BenTrak | value | stg.elig\_med.cov\_tier &gt; core.v\_elig\_all.cov\_tier &gt; core.dim\_member.cov\_tier | copy |
| 26.04 | core.dim\_member | dob | stg.elig\_med | dob | BenTrak eligibility file | BenTrak | value | stg.elig\_med.dob &gt; core.v\_elig\_all.dob &gt; core.dim\_member.dob | copy |
| 26.04 | core.dim\_member | dw\_load\_ts |   |   | Made in the warehouse |   | constant | (now()) &gt; core.dim\_member.dw\_load\_ts | now ( ) |
| 26.04 | core.dim\_member | eff\_dt | stg.elig\_med | eff\_dt | BenTrak eligibility file | BenTrak | value | stg.elig\_med.eff\_dt &gt; core.v\_elig\_all.eff\_dt &gt; core.dim\_member.eff\_dt | copy |
| 26.04 | core.dim\_member | elig\_chg\_dt | stg.elig\_med | chg\_dt | BenTrak eligibility file | BenTrak | value | stg.elig\_med.chg\_dt &gt; core.v\_elig\_all.chg\_dt &gt; core.dim\_member.elig\_chg\_dt | copy |
| 26.04 | core.dim\_member | email\_addr | stg.elig\_med | email\_addr | BenTrak eligibility file | BenTrak | value | stg.elig\_med.email\_addr &gt; core.v\_elig\_all.email\_addr &gt; core.dim\_member.email\_addr | copy |
| 26.04 | core.dim\_member | emp\_div | stg.hr\_site | div\_cd | HR file | Cote Blanche HR and the other employers | value | stg.hr\_site.div\_cd &gt; core.dim\_member.emp\_div | copy |
| 26.04 | core.dim\_member | first\_nm | stg.elig\_med | first\_nm | BenTrak eligibility file | BenTrak | value | stg.elig\_med.first\_nm &gt; core.v\_elig\_all.first\_nm &gt; core.dim\_member.first\_nm | copy |
| 26.04 | core.dim\_member | grp\_no | stg.elig\_med | grp\_no | BenTrak eligibility file | BenTrak | value | stg.elig\_med.grp\_no &gt; core.v\_elig\_all.grp\_no &gt; core.dim\_member.grp\_no | copy |

… (1,289 more rows in the original file)

**Table: row\_rule** (67 rows)

| release | object\_name | program\_name | runs | branch | query\_part | rule\_type | rule\_text |
|---|---|---|---|---|---|---|---|
| 26.04 | core.dim\_member | core.sp\_load\_dim\_member | Y | 0 | hr | distinct on | h.sub\_ssn |
| 26.04 | core.dim\_member | core.sp\_load\_dim\_member | Y | 0 | hr | order | h.sub\_ssn, h.hire\_dt DESC |
| 26.04 | core.fct\_claim\_line | core.sp\_load\_fct\_claim\_line | Y | 1 | main | where | h.clm\_stat = 'P' |
| 26.04 | core.fct\_claim\_line | core.sp\_load\_fct\_claim\_line | Y | 1 | main/sc | limit | 1 |
| 26.04 | core.fct\_claim\_line | core.sp\_load\_fct\_claim\_line | Y | 1 | main/sc | order | s.prio |
| 26.04 | core.fct\_claim\_line | core.sp\_load\_fct\_claim\_line | Y | 1 | main/sc | where | (s.code\_type = 'REV' AND l.rev\_cd BETWEEN s.code\_from AND s.code\_to) OR (s.code\_type = 'HCPCS' AND l.proc\_cd BETWEEN s.code\_from AND s.code\_to) OR (s.code\_type = 'POS' AND h.pos\_cd BETWEEN s.code\_from AND s.code\_to) |
| 26.04 | core.mbr\_condition | core.sp\_load\_mbr\_condition | Y | 1 | main | where | l.cond\_grp IS NOT NULL AND l.svc\_dt &gt; p\_asof - interval '24 months' |
| 26.04 | core.v\_dq\_orphan\_claims | core.v\_dq\_orphan\_claims | Y | 1 | main | where | NOT EXISTS(SELECT 1 FROM core.dim\_member m WHERE m.card\_no = h.card\_no AND m.mbr\_seq = h.mbr\_seq) |
| 26.04 | core.v\_mbr\_active | core.v\_mbr\_active | Y | 1 | main | where | term\_dt IS NULL OR term\_dt &gt;= current\_date |
| 26.04 | mart.bench\_lds | mart.sp\_load\_bench\_lds | Y | 1 | main | where | l.cond\_grp IS DISTINCT FROM 'BH2' AND l.svc\_dt &gt; p\_asof - interval '12 months' |
| 26.04 | mart.bench\_lds | mart.sp\_load\_bench\_lds\_2024 | N | 1 | main | where | m.sub\_ssn \~ '^\[0-9\]{9}\$' AND l.svc\_dt &gt; p\_asof - interval '12 months' |
| 26.04 | mart.broker\_claim | mart.sp\_load\_broker\_claim | Y | 1 | main/x | where | l.svc\_dt &gt; p\_asof - interval '24 months' |
| 26.04 | mart.care\_roster | mart.sp\_load\_care\_roster | Y | 0 | lp | distinct on | x.mbr\_sk |
| 26.04 | mart.care\_roster | mart.sp\_load\_care\_roster | Y | 0 | lp | order | x.mbr\_sk, x.svc\_dt DESC, x.clm\_no DESC |
| 26.04 | mart.care\_roster | mart.sp\_load\_care\_roster | Y | 0 | lp | where | x.prov\_nm IS NOT NULL |

… (52 more rows in the original file)

**Table: definition** (907 rows)

| release | object\_name | column\_name | business\_name | definition | steward | came\_from | last\_reviewed | review\_flag |
|---|---|---|---|---|---|---|---|---|
| 26.04 | core.dim\_member | addr1 | Street address | Street address | Priya Zhou | steward\_register\_26.04.xlsx | 2025-11-18 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | addr2 | Street address line 2 | Street address line 2 | Priya Zhou | steward\_register\_26.04.xlsx | 2025-08-12 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | alt\_id | Alternate ID | TB number used by the carrier and the networks. Prints on the back of the card. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-10-22 |   |
| 26.04 | core.dim\_member | badge\_no | Badge number | Employer badge, from the HR file. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-02-22 |   |
| 26.04 | core.dim\_member | card\_no | Card number | Member ID printed on the card, without the person suffix. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-02-04 |   |
| 26.04 | core.dim\_member | city | City | Mailing city. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-08-26 |   |
| 26.04 | core.dim\_member | cov\_tier | Coverage tier | EE, ES, EC, FAM. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-01-26 |   |
| 26.04 | core.dim\_member | dob | Birth date | Birth date | Priya Zhou | steward\_register\_26.04.xlsx | 2025-06-12 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | dw\_load\_ts | Load time | Load time | Priya Zhou | steward\_register\_26.04.xlsx | 2025-09-17 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | eff\_dt | Coverage start | Coverage start | Priya Zhou | steward\_register\_26.04.xlsx | 2025-10-18 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | elig\_chg\_dt | Last eligibility change | Date BenTrak last changed the member record. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-05-12 |   |
| 26.04 | core.dim\_member | email\_addr | Email | Email | Priya Zhou | steward\_register\_26.04.xlsx | 2025-02-12 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | emp\_div | Payroll division | Client payroll division. Accounting split, not a location. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-12-12 |   |
| 26.04 | core.dim\_member | first\_nm | First name | First name | Priya Zhou | steward\_register\_26.04.xlsx | 2025-01-29 | No definition given; the name is shown in its place |
| 26.04 | core.dim\_member | grp\_no | Group number | TBA client number. | Priya Zhou | steward\_register\_26.04.xlsx | 2025-01-30 |   |

… (892 more rows in the original file)

**Table: column\_class** (907 rows)

| release | object\_name | column\_name | class | what\_set\_it | register\_class | holds\_ssn | holds\_sud | approval\_no | approval\_status | approved\_class | approval\_for\_file |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 26.04 | core.dim\_member | addr1 | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | addr2 | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | alt\_id | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | badge\_no | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | card\_no | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | city | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | cov\_tier | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | dob | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | dw\_load\_ts | 1 | Steward register; same as what it is made from | 1 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | eff\_dt | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | elig\_chg\_dt | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | email\_addr | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | emp\_div | 3 | Made from stg.hr\_site.div\_cd, Class 3 (D.3(a)) | 2 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | first\_nm | 3 | Steward register; same as what it is made from | 3 | N | N |   |   |   |   |
| 26.04 | core.dim\_member | grp\_no | 1 | Steward register; same as what it is made from | 1 | N | N |   |   |   |   |

… (892 more rows in the original file)

**Table: approval** (22 rows)

| release | approval\_no | approval\_date | column\_text | file | how\_made\_when\_approved | from\_class | to\_class | approved\_by | notes |
|---|---|---|---|---|---|---|---|---|---|
| 26.04 | DC-003 | 2024-06-12 | core.dim\_member.pers\_key; mart.broker\_claim.mbr\_ref | BRK-DEID | MD5 of SSN, person suffix and birth date. One way, cannot be turned back into the SSN. | 4 | 2 | Wanda Schultz | Reviewed again 2025-06, no change |
| 26.04 | DC-005 | 2024-06-12 | mart.broker\_claim.card\_no | BRK-DEID | Last four characters of the card number | 3 | 2 | Wanda Schultz | Broker groups families with it |
| 26.04 | DC-006 | 2024-06-12 | mart.broker\_claim.zip | BRK-DEID | First three digits of ZIP | 3 | 2 | Wanda Schultz |   |
| 26.04 | DC-007 | 2024-06-12 | mart.broker\_claim.age\_band | BRK-DEID | Bands of about ten years. Everyone 85 and over is in one band. | 3 | 2 | Wanda Schultz |   |
| 26.04 | DC-008 | 2024-06-12 | mart.broker\_claim.svc\_dt | BRK-DEID | Year and month of service. Day removed. | 3 | 2 | Wanda Schultz | Paid date goes as year only, same approval |
| 26.04 | DC-009 | 2024-07-01 | mart.sponsor\_summary, all columns | SPN-SUM | Grouped by month, plan and service category. Groups with fewer than 11 different members are dropped. | 3 | 2 | Wanda Schultz | GF asked for an ALL line per plan, OK |
| 26.04 | DC-010 | 2025-01-30 | mart.bench\_lds.rotation | BENCH | Crew rotation pattern from the employer HR file | 3 | 1 | Wanda Schultz |   |
| 26.04 | DC-011 | 2025-03-17 | mart.broker\_claim.los\_days; clm\_seq | BRK-DEID | Discharge minus admission in days; running number within member | 3 | 2 | Wanda Schultz |   |
| 26.04 | DC-013 | 2025-03-17 | mart.broker\_claim.emp\_div | BRK-DEID | Payroll division code. Accounting split only. | 3 | 2 | Wanda Schultz |   |
| 26.04 | DC-014 | 2025-03-17 | mart.broker\_claim.dx\_group; svc\_cat | BRK-DEID | Group name in place of the ICD-10, revenue and procedure codes | 3 | 2 | Wanda Schultz |   |
| 26.04 | DC-016 | 2025-03-17 | mart.broker\_claim.sex\_cd; rel\_cd; plan\_cd; allowed\_amt; paid\_amt | BRK-DEID | As loaded. None of these on its own or together names a person. | 3 | 2 | Wanda Schultz |   |
| 26.05 | DC-003 | 2024-06-12 | core.dim\_member.pers\_key; mart.broker\_claim.mbr\_ref | BRK-DEID | MD5 of SSN, person suffix and birth date. One way, cannot be turned back into the SSN. | 4 | 2 | Wanda Schultz | Reviewed again 2025-06, no change |
| 26.05 | DC-005 | 2024-06-12 | mart.broker\_claim.card\_no | BRK-DEID | Last four characters of the card number | 3 | 2 | Wanda Schultz | Broker groups families with it |
| 26.05 | DC-006 | 2024-06-12 | mart.broker\_claim.zip | BRK-DEID | First three digits of ZIP | 3 | 2 | Wanda Schultz |   |
| 26.05 | DC-007 | 2024-06-12 | mart.broker\_claim.age\_band | BRK-DEID | Bands of about ten years. Everyone 85 and over is in one band. | 3 | 2 | Wanda Schultz |   |

… (7 more rows in the original file)

**Table: approval\_status** (53 rows)

| release | approval\_no | object\_name | column\_name | program\_finding | status | reason |
|---|---|---|---|---|---|---|
| 26.04 | DC-003 | core.dim\_member | pers\_key | No older release in the repository had this approval; nothing to compare | Cannot be relied on | 45 CFR 164.514(b)(2) and (c) bar a code derived from information about the person, and an MD5 of an SSN can be undone by trying every SSN. |
| 26.04 | DC-003 | mart.broker\_claim | mbr\_ref | No older release in the repository had this approval; nothing to compare | Cannot be relied on | 45 CFR 164.514(b)(2) and (c) bar a code derived from information about the person, and an MD5 of an SSN can be undone by trying every SSN. |
| 26.04 | DC-005 | mart.broker\_claim | card\_no | No older release in the repository had this approval; nothing to compare | Cannot be relied on | Part of a member ID is still an identifier under 45 CFR 164.514(b)(2). |
| 26.04 | DC-006 | mart.broker\_claim | zip | No older release in the repository had this approval; nothing to compare | Cannot be relied on | Does not deal with areas of 20,000 people or fewer, which 45 CFR 164.514(b)(2) requires to read 000. |
| 26.04 | DC-007 | mart.broker\_claim | age\_band | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-008 | mart.broker\_claim | paid\_dt | No older release in the repository had this approval; nothing to compare | Stands | Named in the note on DC-008: paid date goes as year only. |
| 26.04 | DC-008 | mart.broker\_claim | svc\_dt | No older release in the repository had this approval; nothing to compare | Cannot be relied on | 45 CFR 164.514(b)(2) allows the year of a service date and no more. |
| 26.04 | DC-009 | mart.sponsor\_summary | grp\_no | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | line\_ct | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | mbr\_ct | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | paid\_amt | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | paid\_per\_mbr | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | plan\_cd | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | rpt\_month | No older release in the repository had this approval; nothing to compare | Stands |   |
| 26.04 | DC-009 | mart.sponsor\_summary | svc\_cat | No older release in the repository had this approval; nothing to compare | Cannot be relied on | Lowers Class 3 to 2. Four of the category codes show substance use treatment, which is Class 4. |

… (38 more rows in the original file)

**Table: file\_recipient** (14 rows)

| release | file | recipient | standing | may\_have | group\_filter | schedule | extract\_job |
|---|---|---|---|---|---|---|---|
| 26.04 | BENCH | Gulf South Employer Health Data Collaborative | Data use agreement dated January 20, 2025 | Limited data set under 45 CFR 164.514(e). Claim lines, with codes. | 4170 | quarterly day 10 06:00 | JB-906 |
| 26.04 | BRK-DEID | Teche Ridge Benefit Consultants | Broker. Not a business associate | De-identified data only, under 45 CFR 164.514(b)(2). | 4170 | monthly day 3 06:05 | JB-901 |
| 26.04 | CARE | Magnolia Bridge Care Management | Business associate | Members with diabetes, heart failure, COPD, asthma, coronary disease, hypertension or depression: identity, contact details, those conditions, and who is treating them. | 4170 | weekly Mon 06:10 | JB-904 |
| 26.04 | HR-ELIG | Cote Blanche HR | Plan sponsor, as employer | Enrollment and contribution information for employees and dependents, including the subscriber’s SSN. Nothing that comes from claims. | 4170 | weekly Mon 06:00 | JB-902 |
| 26.04 | IDCARD | Cypress Print &amp; Mail | Business associate | What is printed on the card and needed to mail it. No SSN. | 4170 | weekly Mon 06:20 | JB-905 |
| 26.04 | SL-50 | Calcasieu Re | Stop-loss carrier | Claimants at or over 50% of the specific deductible, by name and plan-issued ID, with amounts, leading diagnosis and clinical outlook. No SSN. | 4170 | monthly day 3 06:00 | JB-900 |
| 26.04 | SPN-SUM | Cote Blanche Finance | Plan sponsor, as employer | Class 2 totals by month, plan option and service category. | 4170 | monthly day 3 06:10 | JB-903 |
| 26.05 | BENCH | Gulf South Employer Health Data Collaborative | Data use agreement dated January 20, 2025 | Limited data set under 45 CFR 164.514(e). Claim lines, with codes. | 4170 | quarterly day 10 06:00 | JB-906 |
| 26.05 | BRK-DEID | Teche Ridge Benefit Consultants | Broker. Not a business associate | De-identified data only, under 45 CFR 164.514(b)(2). | 4170 | monthly day 3 06:05 | JB-901 |
| 26.05 | CARE | Magnolia Bridge Care Management | Business associate | Members with diabetes, heart failure, COPD, asthma, coronary disease, hypertension or depression: identity, contact details, those conditions, and who is treating them. | 4170 | weekly Mon 06:10 | JB-904 |
| 26.05 | HR-ELIG | Cote Blanche HR | Plan sponsor, as employer | Enrollment and contribution information for employees and dependents, including the subscriber’s SSN. Nothing that comes from claims. | 4170 | weekly Mon 06:00 | JB-902 |
| 26.05 | IDCARD | Cypress Print &amp; Mail | Business associate | What is printed on the card and needed to mail it. No SSN. | 4170 | weekly Mon 06:20 | JB-905 |
| 26.05 | SL-50 | Calcasieu Re | Stop-loss carrier | Claimants at or over 50% of the specific deductible, by name and plan-issued ID, with amounts, leading diagnosis and clinical outlook. No SSN. | 4170 | monthly day 3 06:00 | JB-900 |
| 26.05 | SPN-SUM | Cote Blanche Finance | Plan sponsor, as employer | Class 2 totals by month, plan option and service category. | 4170 | monthly day 3 06:10 | JB-903 |

**Table: file\_field** (207 rows)

| release | file | position | field\_name | source\_object | source\_column | mask\_rule | mask\_meaning | class\_as\_built | class\_as\_sent | decision | change\_required | reason | change\_for\_programmers | example | decision\_basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26.04 | BENCH | 1 | MBR\_KEY | mart.bench\_lds | mbr\_key | NONE |   | 2 | 2 | Release as is |   | Not made from anything about the person, and not on the list of identifiers a limited data set must leave out. |   | 1207 | Decided for this release |
| 26.04 | BENCH | 10 | ADMIT\_DT | mart.bench\_lds | admit\_dt | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | 2026-01-09 | Decided for this release |
| 26.04 | BENCH | 11 | DISCH\_DT | mart.bench\_lds | disch\_dt | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | 2026-01-13 | Decided for this release |
| 26.04 | BENCH | 12 | SVC\_DT | mart.bench\_lds | svc\_dt | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | 2026-01-09 | Decided for this release |
| 26.04 | BENCH | 13 | DX\_CD | mart.bench\_lds | dx\_cd | NONE |   | 4 | 3 | Release with a change | Take the whole claim out when any part of it shows SUD (see Whole file). | Only codes F10 to F19 are kept out today. SUD claims with other codes still pass: the test file holds counseling, detoxification and chemical dependency program codes. D.6. | See finding BENCH-1. | E11.9 | Decided for this release |
| 26.04 | BENCH | 14 | PROC\_CD | mart.bench\_lds | proc\_cd | NONE |   | 4 | 3 | Release with a change | Take the whole claim out when any part of it shows SUD (see Whole file). | Only codes F10 to F19 are kept out today. SUD claims with other codes still pass: the test file holds counseling, detoxification and chemical dependency program codes. D.6. | See finding BENCH-1. | 99213 | Decided for this release |
| 26.04 | BENCH | 15 | REV\_CD | mart.bench\_lds | rev\_cd | NONE |   | 4 | 3 | Release with a change | Take the whole claim out when any part of it shows SUD (see Whole file). | Only codes F10 to F19 are kept out today. SUD claims with other codes still pass: the test file holds counseling, detoxification and chemical dependency program codes. D.6. | See finding BENCH-1. | 0301 | Decided for this release |
| 26.04 | BENCH | 16 | ALLOWED\_AMT | mart.bench\_lds | allowed\_amt | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | 142.50 | Decided for this release |
| 26.04 | BENCH | 17 | PAID\_AMT | mart.bench\_lds | paid\_amt | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | 114.00 | Decided for this release |
| 26.04 | BENCH | 2 | GRP\_NM | mart.bench\_lds | grp\_nm | NONE |   | 3 | 1 | Release with a change | Send a code agreed with the Collaborative. Keep the company name out of the file name as well. | A limited data set must leave out names of the person and of the person's employer. 164.514(e)(2)(i). The register has it at Class 1; in this file it is an identifier. | mart.sp\_load\_bench\_lds: the agreed code instead of g.grp\_nm. | Now: Cote Blanche Marine Contractors, Inc.<br>After: EMPLOYER-01 | Decided for this release |
| 26.04 | BENCH | 3 | DOB | mart.bench\_lds | dob | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | 1975-06-15 | Decided for this release |
| 26.04 | BENCH | 4 | SEX | mart.bench\_lds | sex\_cd | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | F | Decided for this release |
| 26.04 | BENCH | 5 | CITY | mart.bench\_lds | city | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | New Iberia | Decided for this release |
| 26.04 | BENCH | 6 | ST | mart.bench\_lds | st | NONE |   | 3 | 3 | Release as is |   | A limited data set may carry it. 164.514(e). |   | LA | Decided for this release |
| 26.04 | BENCH | 7 | ZIP5 | mart.bench\_lds | zip | NONE |   | 3 | 3 | Release with a change | Send the first five digits. | The field is meant to hold five digits. The extra four can narrow the address to one side of a street, and a limited data set may not carry a street address. | mart.sp\_load\_bench\_lds: left(m.zip, 5). | Now, for some: 70560-0000<br>After: 70560 | Decided for this release |

… (192 more rows in the original file)

**Table: file\_finding** (13 rows)

| release | file | finding\_no | problem | change\_required | change\_for\_programmers | covers\_fields | decision\_basis |
|---|---|---|---|---|---|---|---|

… (the rest is in the original file)

## repository/build\_repository.py

[Open the file](output/repository/build_repository.py) · Python code, 85 KB

```
#!/usr/bin/env python3
"""
Build or update the BDW metadata repository (Exhibit D, section D.4).

    python build_repository.py RELEASE_FOLDER [--db FILE] [--review FILE]

Reads every release found in RELEASE_FOLDER and writes one SQLite file. Releases already in
the SQLite file that are not in the folder are kept. Running it again on the same files gives
the same file, byte for byte. Nothing the release files say is typed in here; the judgements
people made (decisions, class rules, proposed definitions) are in review_decisions.xlsx.
See README.md.  Needs Python 3.10+, pandas and openpyxl.
"""
import argparse
import base64
import fnmatch
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
import zlib
from pathlib import Path

import pandas as pd

REL = re.compile(r"(\d\d\.\d\d)")


class BuildError(Exception):
    """A problem that stops the load. The existing repository is left as it was."""


# ======================================================================================
# 1. SQL reader: enough of PostgreSQL to follow a column from a view or a load to its source
# ======================================================================================
TOKEN = re.compile(r"""
    (?P<ws>\s+|--[^\n]*|/\*.*?\*/)
  | (?P<str>'(?:[^']|'')*')
  | (?P<num>\d+(?:\.\d+)?)
  | (?P<id>"[^"]+"|[A-Za-z_][A-Za-z_0-9]*)
  | (?P<op>::|\|\||<=|>=|<>|!=|:=|[-+*/%<>=~(),.;\[\]!:|&@#?^$])
""", re.S | re.X)

KEYWORDS = set("""select distinct on from where group by having order limit union all as and or not in is null
 case when then else end between like ilike interval left right full inner outer cross join lateral using
 with insert into update set exists asc desc filter over partition true false current_date nulls first last
 values conflict do except intersect rows range unbounded preceding following current row both leading trailing
 for extract cast within""".split())
CONSTANT_WORDS = {"current_date", "true", "false", "null"}


class Tok:
    __slots__ = ("kind", "text")

    def __init__(self, kind, text):
        self.kind, self.text = kind, text

    @property
    def low(self):
        return self.text.lower() if self.kind == "id" else self.text


def tokenize(sql):
    out, pos = [], 0
    while pos < len(sql):
        m = TOKEN.match(sql, pos)
        if not m:
            raise BuildError(f"SQL not understood near: {sql[pos:pos + 60]!r}")
        pos = m.end()
        if m.lastgroup != "ws":
            out.append(Tok(m.lastgroup, m.group()))
    return out


def text_of(tokens):
    s = " ".join(t.text for t in tokens)
    s = re.sub(r"\s*\.\s*", ".", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+([),])", r"\1", s)
    s = re.sub(r"\s*::\s*", "::", s)
    return re.sub(r"\b(?!AND\b|OR\b|IN\b|WHEN\b|THEN\b|ELSE\b|WHERE\b|FILTER\b|OVER\b|AS\b|ON\b|NOT\b|BY\b|INTERVAL\b)"
                  r"([A-Za-z_]\w*) \(", r"\1(", s, flags=re.I)


def matching(tokens, i):
    """Index of the bracket that closes the one at i."""
    depth = 0
    for j in range(i, len(tokens)):
        if tokens[j].text == "(":
            depth += 1
        elif tokens[j].text == ")":
            depth -= 1
            if depth == 0:
                return j
    raise BuildError("unbalanced brackets in SQL")


def split_top(tokens, sep):
    parts, cur, depth = [], [], 0
    for t in tokens:
        depth += (t.text == "(") - (t.text == ")")
        if depth == 0 and t.text == sep:
            parts.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        parts.append(cur)
    return parts


class FromItem:
    def __init__(self, alias, table=None, query=None, on=None):
        self.alias, self.table, self.query, self.on = alias, table, query, on or []


class Select:
    def __init__(self):
        self.items, self.sources = [], []           # items: (name, tokens)
        self.clauses = {}                           # where / having / group / order / limit / distinct on


class Query:
    def __init__(self, branches, ctes):
        self.branches, self.ctes = branches, ctes


def parse_query(tokens):
    ctes, i = {}, 0
    if tokens and tokens[0].low == "with":
        i = 1
        while True:
            name = tokens[i].low
            if tokens[i + 1].low != "as":
                raise BuildError("WITH clause not understood")
            j = matching(tokens, i + 2)
            ctes[name] = parse_query(tokens[i + 3:j])
            i = j + 1
            if i < len(tokens) and tokens[i].text == ",":
                i += 1
                continue
            break
    branches, cur, depth = [], [], 0
    k = i
    while k < len(tokens):
        t = tokens[k]
        depth += (t.text == "(") - (t.text == ")")
        if depth == 0 and t.low in ("union", "except", "intersect"):
            branches.append(cur)
            cur = []
            if tokens[k + 1].low == "all":
                k += 1
        else:
            cur.append(t)
        k += 1
    branches.append(cur)
    return Query([parse_select(b) for b in branches], ctes)


def parse_select(tokens):
    if not tokens or tokens[0].low != "select":
        raise BuildError("expected SELECT, found: " + text_of(tokens[:8]))
    marks, depth = [(0, "select")], 0
    for i, t in enumerate(tokens):
        depth += (t.text == "(") - (t.text == ")")
        if depth or i == 0 or t.kind != "id":
            continue
        if t.low == "from" and tokens[i - 1].low == "distinct" and tokens[i - 2].low in ("is", "not"):
            continue                                    # IS [NOT] DISTINCT FROM
        if t.low in ("from", "where", "having", "limit"):
            marks.append((i, t.low))
        elif t.low in ("group", "order") and tokens[i + 1].low == "by":
            marks.append((i, t.low))
    marks.append((len(tokens), "end"))
    sel, parts = Select(), {}
    for (a, name), (b, _) in zip(marks, marks[1:]):
        parts[name] = tokens[a + (2 if name in ("group", "order") else 1):b]
    items = parts["select"]
    if items and items[0].low == "distinct":
        if len(items) > 1 and items[1].low == "on":
            j = matching(items, 2)
            sel.clauses["distinct on"] = items[3:j]
            items = items[j + 1:]
        else:
            sel.clauses["distinct"] = []
            items = items[1:]
    for it in split_top(items, ","):
        sel.items.append(split_alias(it))
    for name in ("where", "group", "having", "order", "limit"):
        if name in parts:
            sel.clauses[name] = parts[name]
    sel.sources = parse_from(parts.get("from", []))
    return sel


def split_alias(tok):
    if len(tok) >= 3 and tok[-2].low == "as" and tok[-1].kind == "id":
        return tok[-1].low, tok[:-2]
    if len(tok) >= 2 and tok[-1].kind == "id" and tok[-1].low not in KEYWORDS \
            and (tok[-2].kind in ("str", "num") or tok[-2].text == ")" or
                 (tok[-2].kind == "id" and (tok[-2].low == "end" or tok[-2].low not in KEYWORDS))):
        return tok[-1].low, tok[:-1]
    if tok[-1].kind == "id":
        return tok[-1].low, tok
    return (tok[-1].text if tok[-1].text == "*" else ""), tok


def parse_from(tokens):
    out, i, n = [], 0, len(tokens)
    while i < n:
        if tokens[i].text == "," or tokens[i].low in ("join", "inner", "outer", "cross", "full", "left", "right"):
            i += 1
            continue
        if tokens[i].low == "lateral":
            i += 1
        if tokens[i].text == "(":
            j = matching(tokens, i)
            item = FromItem(None, query=parse_query(tokens[i + 1:j]))
            i = j + 1
        else:
            name = tokens[i].low
            i += 1
            while i < n and tokens[i].text == ".":
                name += "." + tokens[i + 1].low
                i += 2
            item = FromItem(name.split(".")[-1], table=name)
        if i < n and tokens[i].low == "as":
            i += 1
        if i < n and tokens[i].kind == "id" and tokens[i].low not in KEYWORDS:
            item.alias = tokens[i].low
            i += 1
        if i < n and tokens[i].low == "using":
            j = matching(tokens, i + 1)
            item.on = tokens[i + 2:j]
            i = j + 1
        elif i < n and tokens[i].low == "on":
            i += 1
            start, depth = i, 0
            while i < n:
                depth += (tokens[i].text == "(") - (tokens[i].text == ")")
                if depth == 0 and (tokens[i].text == "," or tokens[i].low in ("join", "inner", "cross", "full") or
                                   (tokens[i].low in ("left", "right") and tokens[i + 1].low in ("join", "outer"))):
                    break
                i += 1
            item.on = tokens[start:i]
        out.append(item)
    return out


class Src:
    """One column that another column is made from."""
    __slots__ = ("table", "column", "role", "chain")

    def __init__(self, table, column, role, chain=()):
        self.table, self.column, self.role, self.chain = table, column, role, tuple(chain)


class Scope:
    def __init__(self, reader, select, ctes, parent=None):
        self.reader, self.select, self.ctes, self.parent = reader, select, ctes, parent
        self.alias = {s.alias: s for s in select.sources}

    def find(self, alias):
        s = self
        while s:
            if alias in s.alias:
                return s, s.alias[alias]
            s = s.parent
        return None, None

    def columns_of(self, item):
        if item.query:
            return self.reader.output_names(item.query, self.ctes, self)
        if item.table in self.ctes:
            return self.reader.output_names(self.ctes[item.table], self.ctes, None)
        return self.reader.table_columns(item.table)

    def item_column(self, item, col):
        """Sources of item.col, plus the text of any inner definition."""
        q = item.query or self.ctes.get(item.table)
        if q is None:
            if col not in self.reader.table_columns(item.table):
                self.reader.problems.append(f"{item.table}.{col} is used in {self.reader.program} "
                                            f"but is not in the catalog")
            srcs, notes = [Src(item.table, col, "value")], []
        else:
            parent = self if item.query else None
            srcs, notes = self.reader.output_column(q, col, self.ctes, parent)
            notes = [f"{item.alias}.{col} = {n}" if k == 0 else n for k, n in enumerate(notes)]
        # A value read from a reference table says the same thing as the code used to look it up.
        if item.on and srcs and all(self.reader.is_lookup(s.table) for s in srcs if s.table):
            for a, c in self.reader.column_refs(item.on, self):
                owner, other = self.find(a)
                if other is not None and other is not item:
                    more, _ = owner.item_column(other, c)
                    srcs = srcs + [Src(s.table, s.column, "lookup key", s.chain) for s in more]
        return srcs, notes


class SqlReader:
    """Reads one release's script. Needs that release's catalog to expand '*'."""

    def __init__(self, catalog, is_lookup):
        self.catalog, self.is_lookup = catalog, is_lookup      # {'schema.table': [columns]}
        self.programs, self.steps, self.rules, self.problems = {}, [], [], []
        self.program, self.params, self.masks = None, set(), {}

    def table_columns(self, table):
        if table not in self.catalog:
            self.problems.append(f"{table} is used in {self.program} but is not in the catalog")
            return []
        return self.catalog[table]

    # ---- expressions -----------------------------------------------------------------
    def column_refs(self, tokens, scope):
        """(alias, column) pairs used directly in an expression; nested SELECTs are left out."""
        refs, i = [], 0
        while i < len(tokens):
            t = tokens[i]
            if t.text == "(" and i + 1 < len(tokens) and tokens[i + 1].low == "select":
                i = matching(tokens, i) + 1
                continue
            if t.kind == "id" and (i == 0 or tokens[i - 1].text != "::"):
                nxt = tokens[i + 1].text if i + 1 < len(tokens) else ""
                if nxt == "." and i + 2 < len(tokens):
                    if not (i + 3 < len(tokens) and tokens[i + 3].text == "("):
                        refs.append((t.low, tokens[i + 2].low))
                    i += 3
                    continue
                before = tokens[i - 1].low if i else ""
                typed = before == "as" or (i + 1 < len(tokens) and tokens[i + 1].kind == "str") or \
                    (before == "(" and i > 1 and tokens[i - 2].low == "extract")        # a type or a date part, not a column
                if nxt != "(" and not typed and t.low not in KEYWORDS and t.low not in self.params:
                    s, hit = scope, None
                    while s and not hit:
                        hit = next((a for a, it in s.alias.items() if t.low in s.columns_of(it)), None)
                        s = s.parent
                    if hit:
                        refs.append((hit, t.low))
                    else:
                        self.problems.append(f"'{t.low}' in {self.program} could not be traced to a column")
            i += 1
        return refs

    def expression(self, tokens, scope):
        """Everything an expression is made from, with the text of each inner step."""
        srcs, notes = [], []
        for a, c in self.column_refs(tokens, scope):
            owner, item = scope.find(a)
            if item is None:
                self.problems.append(f"alias '{a}' in {self.program} not found")
                continue
            s, n = owner.item_column(item, c)
            srcs += s
            notes += [x for x in n if x not in notes]
        i = 0
        while i < len(tokens):
            if tokens[i].text == "(" and i + 1 < len(tokens) and tokens[i + 1].low == "select":
                j = matching(tokens, i)
                q = parse_query(tokens[i + 1:j])
                s, n = self.output_column(q, None, scope.ctes, scope)
                srcs += s
                i = j
            elif tokens[i].low == "count" and [t.text for t in tokens[i + 1:i + 4]] == ["(", "*", ")"]:
                base = self.row_source(scope)
                if base:
                    srcs.append(Src(base, "*", "rows counted"))
            i += 1
        shape = self.shape(tokens, scope)
        return [Src(s.table, s.column, s.role, s.chain + (shape,)) for s in srcs], notes

    def shape(self, tokens, scope):
        """The expression with column names blanked, so a rename alone does not look like a new recipe."""
        out, i = [], 0
        while i < len(tokens):
            t = tokens[i]
            if t.kind == "id" and i + 2 < len(tokens) and tokens[i + 1].text == "." and t.low in scope_names(scope):
                out.append("#")
                i += 3
                continue
            if t.kind == "id" and t.low not in KEYWORDS and (i + 1 >= len(tokens) or tokens[i + 1].text != "(") \
                    and t.low not in self.params:
                out.append("#")
            else:
                out.append(t.text if t.kind in ("str", "num") else t.text.lower())
            i += 1
        s = " ".join(out)
        return "copy" if s == "#" else s

    def row_source(self, scope):
        s = scope.select.sources[0] if scope.select.sources else None
        while s is not None:
            q = s.query or scope.ctes.get(s.table)
            if q is None:
                return s.table
            s = q.branches[0].sources[0] if q.branches[0].sources else None
        return None

    # ---- queries ---------------------------------------------------------------------
    def expand(self, select, ctes, parent):
        scope, out = Scope(self, select, ctes, parent), []
        for name, tok in select.items:
            if name == "*":
                who = [tok[0].low] if len(tok) == 3 else list(scope.alias)
                for a in who:
                    item = scope.alias[a]
                    for c in scope.columns_of(item):
                        out.append((c, [Tok("id", a), Tok("op", "."), Tok("id", c)]))
            else:
                out.append((name, tok))
        return scope, out

    def output_names(self, q, ctes, parent):
        return [n for n, _ in self.expand(q.branches[0], {**ctes, **q.ctes}, parent)[1]]

    def output_column(self, q, col, ctes, parent):
        ctes, srcs, notes = {**ctes, **q.ctes}, [], []
        names = self.output_names(q, ctes, parent)
        pos = 0 if col is None else (names.index(col) if col in names else None)
        if pos is None:
            self.problems.append(f"column {col} not found in an inner query of {self.program}")
            return [], []
        for b in q.branches:
            scope, items = self.expand(b, ctes, parent)
            s, n = self.expression(items[pos][1], scope)
            srcs += s
            notes += [text_of(items[pos][1])] + n
            if parent and "where" in b.clauses and all(self.is_lookup(x.table) for x in s if x.table):
                for a, c in self.column_refs(b.clauses["where"], scope):
                    owner, item = scope.find(a)
                    if owner is not scope and item is not None:
                        more, _ = owner.item_column(item, c)
                        srcs += [Src(x.table, x.column, "lookup key", x.chain) for x in more]
        return srcs, notes

    # ---- statements ------------------------------------------------------------------
    def load_query(self, target, columns, q):
        for bno, b in enumerate(q.branches, 1):
            scope, items = self.expand(b, q.ctes, None)
            if len(items) != len(columns):
                raise BuildError(f"{self.program}: {len(items)} values for {len(columns)} columns of {target}")
            for pos, (name, tok) in zip(range(len(items)), items):
                srcs, notes = self.expression(tok, scope)
                self.add_step(target, columns[pos], bno, text_of(tok), name, notes, srcs,
                              self.shape(tok, scope), self.row_source(scope))
            self.row_rules(target, bno, "main", b)
        for name, c in q.ctes.items():
            for b in c.branches:
                self.row_rules(target, 0, name, b)

    def row_rules(self, target, branch, part, select):
        for kind, tok in select.clauses.items():
            if kind in ("where", "having", "distinct on", "order", "limit"):
                self.rules.append(dict(target=target, program=self.program, branch=branch, query_part=part,
                                       rule_type=kind, rule_text=text_of(tok)))
        for s in select.sources:
            if s.query:
                for b in s.query.branches:
                    self.row_rules(target, branch, f"{part}/{s.alias}", b)

    def add_step(self, target, column, branch, expr, out_name, notes, srcs, shape, rows_from):
        if notes:
            expr += "; where " + "; ".join(dict.fromkeys(notes))
        base = dict(program=self.program, branch=branch, target=target, column=column, how=expr, shape=shape,
                    rows_from=rows_from or "", output_name=out_name)
        seen = set()
        for s in srcs:
            key = (s.table, s.column, s.role, s.chain)
            if key not in seen:
                seen.add(key)
                self.steps.append({**base, "source": s.table, "source_column": s.column, "role": s.role,
                                   "chain": " > ".join(s.chain)})
        if not srcs:
            self.steps.append({**base, "source": "", "source_column": "", "role": "constant", "chain": shape})

    def read(self, script):
        """Split the script into CREATE statements and follow each one."""
        heads = list(re.finditer(r"CREATE\s+(?:OR\s+REPLACE\s+)?(?:MATERIALIZED\s+)?(VIEW|PROCEDURE|FUNCTION)\s+([\w.]+)\s*(\(([^)]*)\))?",
                                 script, re.I))
        for k, m in enumerate(heads):
            kind, name = m.group(1).upper(), m.group(2).lower()
            end = heads[k + 1].start() if k + 1 < len(heads) else len(script)
            body, before = script[m.end():end], script[heads[k - 1].end() if k else 0:m.start()]
            self.program = name
            self.params = {p.split()[0].lower() for p in (m.group(4) or "").split(",") if p.strip()}
            log = []
            for ln in reversed(before.splitlines()):
                if ln.strip() and not ln.startswith("--"):
                    break
                if re.match(r"--\s+[^\s-]", ln):
                    log.insert(0, ln[2:].strip())
            if kind == "VIEW":
                toks = until_semicolon(body)
                sql = text_of(toks)
                try:
                    if toks[0].low != "as":
                        raise BuildError("view not understood")
                    q = parse_query(toks[1:])
                    cols = [p.strip().lower() for p in (m.group(4) or "").split(",") if p.strip()] or self.output_names(q, {}, None)
                    cat = self.table_columns(name)
                    if cat and cols != cat:
                        self.problems.append(f"{name}: columns in the script do not match the catalog")
                    self.load_query(name, cols, q)
                except (BuildError, IndexError, StopIteration) as e:
                    self.problems.append(f"{name} was not read ({e}); its columns have no lineage in this load")
            else:
                d = re.search(r"AS\s+(\$\w*\$)(.*?)\1", body, re.S | re.I)
                sql = d.group(2) if d else ""
                if not d:
                    self.problems.append(f"{name}: program body not found")
                elif kind == "PROCEDURE":
                    head = re.match(r"(.*?)\bBEGIN\b", sql, re.S | re.I)
                    self.params |= {v.lower() for v in re.findall(r"^\s*(\w+)\s+\w", head.group(1) if head else "", re.M)}
                    inner = re.sub(r"\bEND\s*;\s*$", "", sql[head.end() if head else 0:], flags=re.I)
                    for st in split_top(tokenize(inner), ";"):
                        try:
                            self.statement(st)
                        except (BuildError, IndexError, StopIteration) as e:
                            self.problems.append(f"{name}: a statement was not read ({e}); what it loads has no lineage here")
                else:
                    for r, e in re.findall(r"WHEN\s+'(\w+)'\s+THEN\s+(.+)", sql):
                        self.masks[r.upper()] = e.strip()
            self.programs[name] = dict(kind=kind, sql=canonical(sql), log="\n".join(log))

    def statement(self, st):
        if not st:
            return
        # Drop IF ... THEN, ELSE, LOOP in front of the statement that does the work
        while st and st[0].low not in ("with", "insert", "update", "merge"):
            k = next((i for i, t in enumerate(st) if t.low in ("then", "else", "loop", "begin")), None)
            if k is None:
                return                                    # TRUNCATE, DELETE, ANALYZE and the like move no columns
            st = st[k + 1:]
        if not st:
            return
        if st[0].low == "update":
            return self.update(st)
        i, depth = 0, 0
        while i < len(st):
            depth += (st[i].text == "(") - (st[i].text == ")")
            if depth == 0 and st[i].low == "insert":
                break
            i += 1
        if i == len(st):
            raise BuildError(f"{self.program}: statement not understood: {text_of(st[:12])}")
        target, j = st[i + 2].low + "." + st[i + 4].low, i + 5
        close = matching(st, j)
        columns = [p[0].low for p in split_top(st[j + 1:close], ",")]
        for c in columns:
            if c not in self.table_columns(target):
                self.problems.append(f"{self.program} loads {target}.{c}, which is not in the catalog")
        rest, depth = [], 0
        for k in range(close + 1, len(st)):
            depth += (st[k].text == "(") - (st[k].text == ")")
            if depth == 0 and st[k].low == "on" and k + 1 < len(st) and st[k + 1].low == "conflict":
                break
            rest.append(st[k])
        self.load_query(target, columns, parse_query(st[:i] + rest))

    def update(self, st):
        target = st[1].low + "." + st[3].low
        k = next(i for i, t in enumerate(st) if t.low == "set")
        alias = st[k - 1].low
        f = next((i for i, t in enumerate(st) if t.low == "from" and i > k), len(st))
        w = next((i for i, t in enumerate(st) if t.low == "where" and i > k), len(st))
        sel = Select()
        sel.sources = [FromItem(alias, table=target)] + parse_from(st[f + 1:w])
        if w < len(st):
            sel.clauses["where"] = st[w + 1:]
        scope = Scope(self, sel, {}, None)
        for a in split_top(st[k + 1:f], ","):
            srcs, notes = self.expression(a[2:], scope)
            self.add_step(target, a[0].low, 1, text_of(a[2:]), a[0].low, notes, srcs, self.shape(a[2:], scope), "")
        self.row_rules(target, 1, "update", sel)


def until_semicolon(text):
    out, pos = [], 0
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise BuildError(f"SQL not understood near: {text[pos:pos + 60]!r}")
        if m.group() == ";":
            break
        pos = m.end()
        if m.lastgroup != "ws":
            out.append(Tok(m.lastgroup, m.group()))
    return out


def scope_names(scope):
    out = set()
    while scope:
        out |= set(scope.alias)
        scope = scope.parent
    return out


def canonical(sql):
    """Program text without comments or spacing, so that only real changes show."""
    try:
        return text_of(tokenize(sql))
    except BuildError:
        return re.sub(r"\s+", " ", sql).strip()


# ======================================================================================
# 2. Readers for the other release files
# ======================================================================================
def read_csv(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8")


def find(folder, *patterns):
    hits = [p for p in sorted(Path(folder).iterdir()) if p.is_file()
            and any(fnmatch.fnmatch(p.name.lower(), x) for x in patterns)]
    return hits


def by_release(paths):
    out = {}
    for p in paths:
        m = REL.search(p.name)
        if m:
            out[m.group(1)] = p
    return out


def latest(d, rel):
    """Newest file that is not newer than this release."""
    ok = [r for r in d if r <= rel]
    return (max(ok), d[max(ok)]) if ok else (None, None)


def read_register(path):
    """Steward register: column list, approvals and notes. Headings are found, not assumed."""
    book = pd.read_excel(path, sheet_name=None, header=None, dtype=object, engine="openpyxl")

    def table(sheet, first):
        df = book[sheet]
        at = next(i for i in range(len(df)) if str(df.iat[i, 0]).strip() == first)
        heads = [str(h).strip() for h in df.iloc[at]]
        rows = []
        for i in range(at + 1, len(df)):
            vals = ["" if pd.isna(v) else (v.strftime("%Y-%m-%d") if hasattr(v, "strftime") else str(v).strip())
                    for v in df.iloc[i]]
            if any(vals):
                rows.append(dict(zip(heads, vals)))
        return rows
    cols, apps = table("Columns", "Schema"), table("Approvals", "No.")
    notes = [str(v).strip() for v in book["Notes"][0] if not pd.isna(v)]
    for r in cols:
        m = re.search(r"[1-4]", r["Class"])
        r["class_no"] = int(m.group()) if m else None
    return cols, apps, notes


def approval_columns(a):
    """'core.dim_member.pers_key; mart.broker_claim.mbr_ref' -> full names. '*' means every column."""
    out, prefix = [], ""
    txt = a["Column"]
    m = re.match(r"([\w.]+),\s*all columns", txt, re.I)
    if m:
        return [m.group(1).lower() + ".*"]
    for part in [p.strip().lower() for p in txt.split(";")]:
        if part.count(".") == 2:
            prefix = part.rsplit(".", 1)[0]
            out.append(part)
        elif part:
            out.append(prefix + "." + part)
    return out


def read_notes_pdf(path):
    """Change table in the release notes. Returns [(ticket, by, what, where)]."""
    data, blocks = path.read_bytes(), []
    for m in re.finditer(rb"<<((?:(?!>>).)*?)>>\s*stream\r?\n(.*?)endstream", data, re.S):
        raw = m.group(2).strip()
        try:
            if b"ASCII85" in m.group(1):
                raw = base64.a85decode(raw[:-2] if raw.endswith(b"~>") else raw)
            if b"Flate" in m.group(1):
                raw = zlib.decompress(raw)
        except (ValueError, zlib.error):
            continue
        text = raw.decode("cp1252", "replace")
        stack, x, y = [], 0.0, 0.0
        for t in re.finditer(r"(?m)^q$|^Q$|1 0 0 1 (\S+) (\S+) cm|BT 1 0 0 1 (\S+) (\S+) Tm(.*?)ET", text, re.S):
            if t.group() == "q":
                stack.append((x, y))
            elif t.group() == "Q":
                x, y = stack.pop() if stack else (0.0, 0.0)
            elif t.group(1):
                x, y = x + float(t.group(1)), y + float(t.group(2))
            else:
                lines = [re.sub(r"\\([()\\])", r"\1", re.sub(r"\\(\d{3})", lambda o: bytes([int(o.group(1), 8)])
                         .decode("cp1252"), s)) for s in re.findall(r"\(((?:\\.|[^\\)])*)\)\s*Tj", t.group(5))]
                blocks.append((len(blocks), round(x + float(t.group(3)), 1), round(y + float(t.group(4)), 1),
                               " ".join(s.strip() for s in lines)))
    rows, heads = [], {}
    for _, x, y, s in blocks:
        if s in ("Ticket", "By", "What changed", "Where"):
            heads[s] = x
    if len(heads) < 4:
        return []
    for _, x, y, s in blocks:
        if x == heads["Ticket"] and re.match(r"CHG-\d+", s):
            cell = {h: next((b[3] for b in blocks if b[1] == hx and abs(b[2] - y) < 0.6), "") for h, hx in heads.items()}
            rows.append((s, cell["By"], cell["What changed"], cell["Where"]))
    return rows


def read_exhibit(path):
    """Table D.7: file, recipient, standing, what the recipient may have."""
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    for tbl in root.iter(ns + "tbl"):
        rows = [["".join(t.text or "" for t in c.iter(ns + "t")).strip() for c in r.iter(ns + "tc")]
                for r in tbl.iter(ns + "tr")]
        if rows and rows[0][:2] == ["File", "Recipient"]:
            return rows[1:]
    return []


def read_review(path):
    book = pd.read_excel(path, sheet_name=None, dtype=str, keep_default_na=False, engine="openpyxl")
    need = ["class_rules", "sud_values", "source_files", "table_stewards", "definitions", "file_rules",
            "field_decisions", "file_findings", "approval_review", "open_items"]
    for n in need:
        if n not in book:
            raise BuildError(f"{path.name} has no sheet '{n}'")
    return {n: [{k: v.strip() for k, v in r.items()} for r in book[n].to_dict("records")] for n in need}


# ======================================================================================
# 3. Repository layout
# ======================================================================================
SCHEMA = """
CREATE TABLE release(release TEXT PRIMARY KEY, environment TEXT, previous_release TEXT, note TEXT);
CREATE TABLE release_file(release TEXT, file_name TEXT, used_for TEXT, sha256 TEXT);
CREATE TABLE db_object(release TEXT, object_name TEXT, object_type TEXT, column_count INTEGER, steward TEXT, loaded_by TEXT);
CREATE TABLE db_column(release TEXT, object_name TEXT, column_name TEXT, position INTEGER, data_type TEXT, nullable TEXT);
CREATE TABLE program(release TEXT, program_name TEXT, kind TEXT, runs TEXT, change_log TEXT, sql_text TEXT);
CREATE TABLE job(release TEXT, job_id TEXT, job_name TEXT, call TEXT, enabled TEXT, schedule TEXT, last_run TEXT, last_status TEXT, rows_out TEXT);
CREATE TABLE lineage_step(release TEXT, object_name TEXT, column_name TEXT, program_name TEXT, runs TEXT, branch INTEGER, source_object TEXT, source_column TEXT, role TEXT, how_made TEXT, recipe TEXT);
CREATE TABLE lineage_origin(release TEXT, object_name TEXT, column_name TEXT, origin_object TEXT, origin_column TEXT, arrived_in TEXT, sent_by TEXT, role TEXT, path TEXT, recipe TEXT);
CREATE TABLE row_rule(release TEXT, object_name TEXT, program_name TEXT, runs TEXT, branch INTEGER, query_part TEXT, rule_type TEXT, rule_text TEXT);
CREATE TABLE definition(release TEXT, object_name TEXT, column_name TEXT, business_name TEXT, definition TEXT, steward TEXT, came_from TEXT, last_reviewed TEXT, review_flag TEXT);
CREATE TABLE column_class(release TEXT, object_name TEXT, column_name TEXT, class INTEGER, what_set_it TEXT, register_class INTEGER, holds_ssn TEXT, holds_sud TEXT, approval_no TEXT, approval_status TEXT, approved_class INTEGER, approval_for_file TEXT);
CREATE TABLE approval(release TEXT, approval_no TEXT, approval_date TEXT, column_text TEXT, file TEXT, how_made_when_approved TEXT, from_class INTEGER, to_class INTEGER, approved_by TEXT, notes TEXT);
CREATE TABLE approval_status(release TEXT, approval_no TEXT, object_name TEXT, column_name TEXT, program_finding TEXT, status TEXT, reason TEXT);
CREATE TABLE file_recipient(release TEXT, file TEXT, recipient TEXT, standing TEXT, may_have TEXT, group_filter TEXT, schedule TEXT, extract_job TEXT);
CREATE TABLE file_field(release TEXT, file TEXT, position INTEGER, field_name TEXT, source_object TEXT, source_column TEXT, mask_rule TEXT, mask_meaning TEXT, class_as_built INTEGER, class_as_sent INTEGER, decision TEXT, change_required TEXT, reason TEXT, change_for_programmers TEXT, example TEXT, decision_basis TEXT);
CREATE TABLE file_finding(release TEXT, file TEXT, finding_no TEXT, problem TEXT, change_required TEXT, change_for_programmers TEXT, covers_fields TEXT, decision_basis TEXT);
CREATE TABLE change(release TEXT, previous_release TEXT, kind TEXT, object_name TEXT, item TEXT, before TEXT, after TEXT, ticket TEXT, files_reached TEXT);
CREATE TABLE ticket(release TEXT, ticket TEXT, raised_by TEXT, what_changed TEXT, where_changed TEXT);
CREATE TABLE ref_code(release TEXT, ref_table TEXT, code_type TEXT, code_from TEXT, code_to TEXT, value TEXT, description TEXT, attributes TEXT, read_from TEXT);
CREATE TABLE column_profile(release TEXT, object_name TEXT, column_name TEXT, row_count INTEGER, blank_pct REAL, distinct_count INTEGER, pattern_1 TEXT, pattern_2 TEXT, pattern_3 TEXT);
CREATE TABLE open_item(release TEXT, item_no TEXT, question TEXT, who_settles_it TEXT, by_when TEXT, if_not_settled TEXT);
CREATE TABLE check_result(release TEXT, check_name TEXT, result TEXT, detail TEXT);
"""
VIEWS = """
CREATE VIEW v_field_lineage AS
SELECT f.release, f.file, f.position, f.field_name, f.source_object||'.'||f.source_column AS warehouse_column,
       f.mask_rule, o.arrived_in, o.origin_object||'.'||o.origin_column AS first_column, o.role, o.path
FROM file_field f JOIN lineage_origin o ON o.release=f.release AND o.object_name=f.source_object AND o.column_name=f.source_column;
CREATE VIEW v_decisions AS
SELECT release, file, decision, count(*) AS fields FROM file_field GROUP BY release, file, decision;
CREATE VIEW v_column AS
SELECT c.release, c.object_name, c.column_name, c.position, c.data_type, d.business_name, d.definition, d.steward, d.came_from,
       d.review_flag, k.class, k.what_set_it, k.approval_no, k.approval_status
FROM db_column c LEFT JOIN definition d USING(release, object_name, column_name) LEFT JOIN column_class k USING(release, object_name, column_name);
"""
TABLES = re.findall(r"CREATE TABLE (\w+)\(", SCHEMA)


def columns_in(table):
    body = re.search(rf"CREATE TABLE {table}\((.*?)\);", SCHEMA, re.S).group(1)
    return [p.split()[0] for p in body.split(",")]


class Release:
    """One release: rows for every repository table, filled in order."""

    def __init__(self, name):
        self.name, self.rows = name, {t: [] for t in TABLES}

    def add(self, table, **kw):
        cols = columns_in(table)
        bad = set(kw) - set(cols)
        if bad:
            raise BuildError(f"{table}: unknown column {bad}")
        self.rows[table].append({c: kw.get(c, self.name if c == "release" else None) for c in cols})

    @classmethod
    def from_db(cls, con, name):
        r = cls(name)
        for t in TABLES:
            cur = con.execute(f"SELECT * FROM {t} WHERE release=?", (name,))
            cols = [d[0] for d in cur.description]
            r.rows[t] = [dict(zip(cols, row)) for row in cur]
        return r

    def check(self, name, problems, ok):
        problems = list(dict.fromkeys(problems))
        for p in problems:
            self.add("check_result", check_name=name, result="LOOK", detail=p)
        if not problems:
            self.add("check_result", check_name=name, result="OK", detail=ok)


# ======================================================================================
# 4. Build one release
# ======================================================================================
def type_text(r):
    t = {"character varying": "varchar", "timestamp without time zone": "timestamp"}.get(r["data_type"], r["data_type"])
    if t == "varchar" and r["length_or_precision"]:
        return f"varchar({r['length_or_precision']})"
    if t == "numeric" and r["length_or_precision"]:
        return f"numeric({r['length_or_precision']},{r['scale']})"
    return t


def build_release(name, pack, review, earlier):
    R = Release(name)
    cat = pack["catalog"][pack["catalog"].release == name]
    jobs = pack["jobs"][pack["jobs"].release == name].to_dict("records")

    # ---- objects and columns (D.4 a) ----
    catalog, kinds = {}, {}
    for r in cat.to_dict("records"):
        full = f"{r['table_schema']}.{r['table_name']}"
        catalog.setdefault(full, []).append((int(r["ordinal_position"]), r["column_name"]))
        kinds[full] = r["table_type"]
        R.add("db_column", object_name=full, column_name=r["column_name"], position=int(r["ordinal_position"]),
              data_type=type_text(r), nullable=r["is_nullable"])
    catalog = {t: [c for _, c in sorted(v)] for t, v in catalog.items()}

    # ---- reference codes ----
    ref_rel, ref_path = latest(pack["refs"], name)
    ref_note = ""
    if ref_path is None and pack["refs"]:
        ref_rel = min(pack["refs"])
        ref_path = pack["refs"][ref_rel]
        ref_note = f"The package has no reference values for {name}; those of {ref_rel} are used."
    refs = read_csv(ref_path).to_dict("records") if ref_path else []
    keep_out = {r["table"]: r["why"] for r in review["class_rules"] if r["kind"] == "LEAVE OUT VALUES"}
    left_out = sorted({r["ref_table"] for r in refs if r["ref_table"] in keep_out})
    R.check("Reference values left out on purpose",
            [f"{t}: {sum(r['ref_table'] == t for r in refs)} rows not kept. {keep_out[t]}" for t in left_out], "None left out")
    for r in refs:
        if r["ref_table"] in keep_out:
            continue
        R.add("ref_code", ref_table=r["ref_table"], code_type=r["code_type"], code_from=r["code_from"], code_to=r["code_to"],
              value=r["value"], description=r["description"], attributes=r["attributes"], read_from=ref_path.name)

    # ---- programs, jobs, lineage (D.4 b) ----
    lookup_tables = [r["table"] for r in review["class_rules"] if r["kind"] == "LOOKUP TABLE"]

    def is_lookup(t):
        return any(fnmatch.fnmatch(t or "", p) for p in lookup_tables)
    sql = SqlReader(catalog, is_lookup)

… (the rest is in the original file)
```

## repository/README.md

[Open the file](output/repository/README.md) · text, 4 KB

# BDW metadata repository

Meets section D.4 of Exhibit D, SA-2023-041. Holds releases 26.04 and 26.05.

## Run it

    python build_repository.py RELEASE_FOLDER

Needs Python 3.10 or later, pandas and openpyxl.

**For 26.06:** put the new files in the same folder as the old ones, let the new catalog export, field list and job control replace the old copies, and run the same command. 26.04 and 26.05 stay. They also stay if the folder holds only 26.06. Keep the steward register in the folder either way.

The same files give the same repository, byte for byte. If something is missing the program says what, and leaves the repository as it was.

## What is here

| File | What it is |
|---|---|
| `build_repository.py` | The program. It reads the release files and writes the repository. |
| `bdw_metadata.sqlite` | The repository. Opens in any SQLite viewer. |
| `review_decisions.xlsx` | What people decided, which no release file says: the D.5 decisions and reasons, class rules, what counts as substance use disorder (SUD), findings on approvals, proposed definitions, open items. Change decisions here, not in the program. |

## Where to look in the repository

| D.4 | Table or view |
|---|---|
| (a) tables, views, columns, types | `db_object`, `db_column` |
| (b) what each column is made from, back to the first file | `lineage_step` (one step), `lineage_origin` (all the way), `row_rule`, `program`, `job` |
| (c) name, definition, steward | `definition` |
| (d) class, what set it, approval | `column_class`, `approval`, `approval_status` |
| (e) fields, columns behind them, decisions | `file_field`, `file_finding`, `file_recipient`; view `v_field_lineage` |
| (f) changes from the release before | `change`, `ticket` |

`check_result` lists what the program could not settle. Read it after every run. Start with `v_column` and `v_decisions` for a quick look.

## How it decides

- **Lineage** comes from the SQL script. Only programs that a job runs count, so v3 of the stop-loss load and the 2024 benchmark load are recorded but marked as not running.
- **Class** is the highest class of anything a column is made from. The steward register can raise it. Only an approval that still fits can lower it. Columns on the way in start from the `class_rules` sheet.
- **Approvals** are compared with the oldest release here that has them. If the column is made differently now, the approval is marked Lapsed. Nothing before 26.04 can be compared.
- **Decisions** carry forward to a new release only if the field is still made the same way. Otherwise the field reads NOT DECIDED until someone fills it in. When the 26.05 changes go in, those fields will need a fresh decision, and the program will list them.
- **No live data.** From the column profile only counts and patterns are kept, never the values. Examples are made up.
- **No other client's terms.** The rows of the client table and the plan table are left out, because they name every Tortue client. Their columns are recorded. Which tables to leave out is set in `class_rules`.

## Limits

- The 26.04 decisions were made in May 2026, after those files had gone. They show what should have changed, not what was decided at the time.
- Column counts are from the test run of May 10 and cover all groups, not only 4170.
- The program reads the kind of SQL in these scripts. A statement it cannot read is listed in `check_result` under "Script read in full", and the fields behind it lose their decisions.
- The package has no reference values for 26.04, so those of 26.05 are used for both.
- The staging tables and internal views have no steward entries. Their names and definitions are marked "Same as" another column, or "Proposed" until a steward confirms them.
- The release files name the BenTrak and COBRA files only. The other source files are described, not named.

## repository/review\_decisions.xlsx

[Open the file](output/repository/review_decisions.xlsx) · Excel workbook, 43 KB

**Sheet: field\_decisions**

| release | file | field | decision | class\_as\_sent | change\_required | reason | change\_for\_programmers | example |
|---|---|---|---|---|---|---|---|---|
| 26.04 | SL-50 | GRP\_NO | Release as is | 1 |   | Names the client, not a person. |   | 4170 |
| 26.04 | SL-50 | CLMT\_ID | Release with a change | 3 | Send the card number and person suffix where the alternate ID is blank. Turn JB-311 off. | D.7 allows the plan-issued ID and no SSN. The repair job puts the SSN in when the ID is blank. | mart.sp\_load\_stoploss\_v2: replace m.alt\_id with COALESCE(NULLIF(trim(m.alt\_id), ''), m.card\_no \|\| '-' \|\| m.mbr\_seq). Job control: JB-311 enabled = N. COBRA columns: see HR-ELIG SUB\_SSN. | Now, for some: 000123456 (a Social Security number)<br>After: TB00000001, or TBA0000001-01 where there is no TB number |
| 26.04 | SL-50 | CLMT\_LAST | Release as is | 3 |   | D.7 allows the name. |   | Example |
| 26.04 | SL-50 | CLMT\_FIRST | Release as is | 3 |   | D.7 allows the name. |   | Pat |
| 26.04 | SL-50 | CLMT\_DOB | Release as is | 3 |   | Tells two claimants with the same name apart. D.7 does not list birth date, sex or relationship; I read them as part of naming the claimant. Open item 10. |   | 1975-06-15 |
| 26.04 | SL-50 | SEX | Release as is | 3 |   | As CLMT\_DOB. |   | F |
| 26.04 | SL-50 | REL | Release as is | 3 |   | As CLMT\_DOB. |   | S |
| 26.04 | SL-50 | PLAN | Release as is | 3 |   | Decides which deductible applies. The register has it at Class 1; next to a name it is enrollment information. |   | CBP1 |
| 26.04 | SL-50 | SPEC\_DED | Release as is | 1 |   | A figure from the policy. |   | 175000.00 |
| 26.04 | SL-50 | YTD\_PAID | Release as is | 3 |   | The carrier needs the whole number. D.6 lets dollar totals include SUD claims if nothing in the file shows that they do. |   | 91250.40 |
| 26.04 | SL-50 | PCT\_SPEC | Release as is | 3 |   | As YTD\_PAID. |   | 0.5214 |
| 26.04 | SL-50 | TOP\_DX | Release with a change | 3 | Choose the leading diagnosis from claims that are not SUD claims. The dollars stay whole. | If the largest claims are for a substance use disorder, this field says so. D.6 bars that in a file with a row for each person. D.7 still gives the carrier a leading diagnosis. | mart.sp\_load\_stoploss\_v2, part dx: add AND NOT EXISTS (SELECT 1 FROM core.v\_sud\_claim z WHERE z.clm\_no = l.clm\_no). core.v\_sud\_claim (new view): a claim counts if any diagnosis on it is on the SUD list, if its service category is IPD, IOP, RES or OTP, or if the provider is on the SUD provider list. | After: C50.911 (an invented claimant's breast cancer code) |
| 26.04 | SL-50 | TOP\_DX\_DESC | Release with a change | 3 | Take the name from the diagnosis chosen for TOP\_DX after its change. | The group called "Behavioral health, other" holds ICD-10 codes F10 to F19 and nothing else. The name tells the carrier the person has a substance use disorder. | Comes right with the TOP\_DX change. | After: Heart failure, or Other |
| 26.04 | SL-50 | LAST\_SVC\_DT | Release as is | 3 |   | A date alone does not show what the service was. D.5 says to send what can be sent. |   | 2026-04-12 |
| 26.04 | SL-50 | CM\_SUMMARY | Release with a change | 3 | Stop copying the note. A nurse writes a one-line outlook for each claimant with no SUD information, and a second person clears it before the file leaves. If they are not all ready, send the field blank for every claimant, so that a blank gives nothing away. | Nurse notes can name detoxification or residential treatment, and no program can be trusted to find every mention. D.7 gives the carrier the clinical outlook, so the field stays and the raw note does not. | mart.sp\_load\_stoploss\_v2, part nt: read a new table mart.sl50\_outlook (card\_no, mbr\_seq, asof\_dt, outlook\_txt, reviewed\_by), reviewed rows only, instead of stg.cm\_note. | After: Surgery done, recovering at home. Further cost expected to be low. |
| 26.04 | BRK-DEID | MBR\_REF | Release with a change | 2 | Give each person a random code, kept in a table that stays at Tortue. The broker can still follow a person over time. | A code worked out from an SSN is not de-identified: 45 CFR 164.514(b)(2) and (c) bar codes derived from information about the person. It can also be undone by running every possible SSN through the same formula. Approval DC-003 rests on the belief that it cannot. | New table core.broker\_member\_ref (mbr\_sk, ref\_no default gen\_random\_uuid()); mart.sp\_load\_broker\_claim: replace m.mbr\_link\_key with its ref\_no. Do not use mbr\_sk: BENCH carries it and the two files could be joined. | Now: 32 letters and digits worked out from the SSN<br>After: 7f3a09c2e4b14d5c8a610b9e2d7753aa, drawn at random |
| 26.04 | BRK-DEID | FAM\_REF | Release with a change | 2 | Give each family a random code, kept at Tortue. The broker can still group families. | Part of a member ID is still an identifier under 164.514(b)(2). Approval DC-005 cannot change that. | New table core.broker\_family\_ref (card\_no, ref\_no); mart.sp\_load\_broker\_claim: replace m.card\_no with its ref\_no. Extract field list: mask NONE instead of LAST4. | Now: 0001 (last four of the card number)<br>After: 4d548062190d, drawn at random |
| 26.04 | BRK-DEID | AGE\_BAND | Release as is | 2 |   | DC-007 covers it: everyone 85 and over is in one band. |   | 35-44; after the change the top bands are 85-89 and 90+ |
| 26.04 | BRK-DEID | SEX | Release as is | 2 |   | DC-016 covers it. Sex is not an identifier under 164.514(b)(2). |   | F |
| 26.04 | BRK-DEID | REL | Release as is | 2 |   | DC-016 covers it. Not an identifier. |   | E |
| 26.04 | BRK-DEID | ZIP3 | Release with a change | 2 | Send 000 for the areas at or under 20,000 people on the Census list. | 164.514(b)(2) allows three digits only where the area has more than 20,000 people; the rest must read 000. At least one such area is in the data. DC-006 does not deal with it. | util.fn\_mask, rule ZIP3: CASE WHEN left(p\_val, 3) IN ('036','059','063','102','203','556','692','790','821','823','830','831','878','879','884','890','893') THEN '000' ELSE left(p\_val, 3) END. Seventeen areas from HHS guidance; check against the current Census. | 705; 000 for a thinly populated area |
| 26.04 | BRK-DEID | DIVISION | Release as is | 2 |   | DC-013 covers it. Dropped in 26.05. |   | D07 |
| 26.04 | BRK-DEID | PLAN | Release as is | 2 |   | DC-016 covers it. |   | CBP2 |
| 26.04 | BRK-DEID | SVC\_MONTH | Release with a change | 2 | Send the year only. | 164.514(b)(2) allows the year and no other part of a service date. DC-008 allowed the month, which the law does not. | Extract field list: mask YYYY instead of YYYYMM; rename the field SVC\_YR. | Now: 2026-04<br>After: 2026 |
| 26.04 | BRK-DEID | PAID\_YR | Release as is | 2 |   | A year is allowed. DC-008 covers it. |   | 2026 |
| 26.04 | BRK-DEID | LOS\_DAYS | Release as is | 2 |   | A length of time, not a date. DC-011 covers it. |   | 4 |
| 26.04 | BRK-DEID | DX\_GROUP | Release with a change | 2 | Take SUD claims out of the file (see Whole file). The name then cannot appear. | "Behavioral health, other" holds only substance use diagnoses. D.6 applies whether the person is shown by name or by code. DC-014 was given before Exhibit D and for Class 3. | See finding BRK-1. | Diabetes, or Other |
| 26.04 | BRK-DEID | SVC\_CAT | Release with a change | 2 | Take SUD claims out of the file (see Whole file). The four codes then cannot appear. | Four of the codes are SUD treatment: IPD detoxification, IOP intensive outpatient for chemical dependency, RES residential, OTP opioid treatment. | See finding BRK-1. | OV (office visit) |
| 26.04 | BRK-DEID | CLM\_SEQ | Release as is | 2 |   | DC-011 covers it. The numbering must run after SUD claims come out, so that no gap shows. |   | 12 |
| 26.04 | BRK-DEID | ALLOWED\_AMT | Release as is | 2 |   | DC-016 covers it. |   | 142.50 |
| 26.04 | BRK-DEID | PAID\_AMT | Release as is | 2 |   | DC-016 covers it. |   | 114.00 |
| 26.04 | HR-ELIG | SUB\_SSN | Release as is | 4 |   | D.7 gives HR the subscriber's SSN. |   | 000123456 |
| 26.04 | HR-ELIG | BADGE\_NO | Release as is | 3 |   | The employer's own number. |   | 0000123 |
| 26.04 | HR-ELIG | LAST\_NAME | Release as is | 3 |   | Enrollment information. D.7. |   | Example |
| 26.04 | HR-ELIG | FIRST\_NAME | Release as is | 3 |   | Enrollment information. D.7. |   | Pat |
| 26.04 | HR-ELIG | BIRTH\_DT | Release as is | 3 |   | Enrollment information. D.7. |   | 1975-06-15 |
| 26.04 | HR-ELIG | REL | Release as is | 3 |   | Enrollment information. D.7. |   | C |
| 26.04 | HR-ELIG | PLAN | Release as is | 3 |   | Enrollment information. D.7. |   | CBMX |
| 26.04 | HR-ELIG | TIER | Release as is | 3 |   | Enrollment information. D.7. |   | FAM |
| 26.04 | HR-ELIG | EFF\_DT | Release as is | 3 |   | Enrollment information. D.7. |   | 2024-01-01 |
| 26.04 | HR-ELIG | TERM\_DT | Release as is | 3 |   | Enrollment information. D.7. |   | 2026-03-31; blank if still covered |
| 26.04 | HR-ELIG | TERM\_RSN | Release as is | 3 |   | Enrollment information. D.7. |   | VOL; for COBRA members, for example DEPAGE |
| 26.04 | HR-ELIG | DIV\_CD | Release as is | 3 |   | The employer's own code. Dropped in 26.05. |   | D07 |
| 26.04 | HR-ELIG | EE\_CONTRIB | Release as is | 1 |   | Contribution information. D.7. COBRA members show the employee rate, not the COBRA premium. |   | 142.50 |
| 26.04 | HR-ELIG | LAST\_ACTV\_DT | Release as is | 3 |   | Enrollment information: the date of the last eligibility change. |   | 2026-02-17 |
| 26.04 | SPN-SUM | RPT\_MONTH | Release as is | 2 |   | A total over at least 11 people once the cut-off is put right (see Whole file). |   | 2026-03 |
| 26.04 | SPN-SUM | PLAN | Release as is | 2 |   | A total over at least 11 people once the cut-off is put right (see Whole file). |   | CBP1 |
| 26.04 | SPN-SUM | SVC\_CAT | Release with a change | 2 | Put the four SUD categories, and any category with fewer than 11 people, together in one line called OTH. If OTH still has fewer than 11, the smallest category shown joins it. ALL keeps the full dollars. | IPD, IOP, RES and OTP are SUD treatment. D.6 lets totals include these claims only if nothing in the file shows that they do, and a line labelled OTP shows it. | mart.sp\_load\_sponsor\_summary: CASE WHEN l.svc\_cat IN ('IPD','IOP','RES','OTP') THEN 'OTH' ELSE l.svc\_cat END before grouping, then the two steps in finding SPN-1. | OV; after the change also OTH (all other services) |
| 26.04 | SPN-SUM | MBR\_CT | Release as is | 2 |   | A total over at least 11 people once the cut-off is put right (see Whole file). |   | 42 |
| 26.04 | SPN-SUM | LINE\_CT | Release as is | 2 |   | A total over at least 11 people once the cut-off is put right (see Whole file). |   | 118 |
| 26.04 | SPN-SUM | PAID\_AMT | Release as is | 2 |   | A total over at least 11 people once the cut-off is put right (see Whole file). |   | 10250.75 |
| 26.04 | SPN-SUM | PAID\_PER\_MBR | Release as is | 2 |   | A total over at least 11 people once the cut-off is put right (see Whole file). |   | 244.07 |
| 26.04 | CARE | MBR\_ID | Release as is | 3 |   | Identity. D.7. |   | TBA0000001-01 |
| 26.04 | CARE | LAST\_NAME | Release as is | 3 |   | Identity. D.7. |   | Example |
| 26.04 | CARE | FIRST\_NAME | Release as is | 3 |   | Identity. D.7. |   | Pat |
| 26.04 | CARE | BIRTH\_DT | Release as is | 3 |   | Identity. D.7. |   | 1975-06-15 |
| 26.04 | CARE | SEX | Release as is | 3 |   | Identity. D.7. |   | M |
| 26.04 | CARE | PHONE | Release as is | 3 |   | Contact details. D.7. |   | 504-555-0142 |
| 26.04 | CARE | EMAIL | Release as is | 3 |   | Contact details. D.7. |   | pat.example@example.com |

… (148 more rows in the original file)

**Sheet: file\_findings**

| from\_release | to\_release | file | finding\_no | problem | change\_required | change\_for\_programmers | covers\_fields |
|---|---|---|---|---|---|---|---|
| 26.05 |   | SL-50 | SL-1 | Two versions of the program are in the release. v2 counts every dollar, but shows SUD and can show an SSN. v3 takes SUD dollars out of the total, so people over the line drop off the notice and others are understated. The policy pays on everything, and the carrier has turned down a late notice … | Run v2 with the four field changes below. Keep v3 (JB-312) off. Turn the ID repair (JB-311) off. | Job control: JB-310 = Y, JB-311 = N, JB-312 = N. sp\_load\_stoploss\_v2 also starts from medical claims, so a person with pharmacy cost and no medical claim would be missed: use FULL JOIN between med and rx. |   |
| 26.05 |   | SL-50 | SL-2 | 24 claims of group 4170 belong to people who have no member record in the test, so their dollars are missing from this file and from SPN-SUM, BRK-DEID and BENCH. They look like the COBRA members who have not elected: the new load takes only those who elected. | Keep these people in the member table with the date their coverage ended, so that claims from before that date count. Priya Zhou to confirm who they are by June 2. | core.v\_elig\_all, COBRA part: WHERE q.elect\_ind = 'Y' drops them. core.v\_dq\_orphan\_claims lists the claims. |   |
| 26.04 |   | BRK-DEID | BRK-1 | The file has a row for each claim line and includes SUD claims. D.6 does not allow them in such a file. | Take out every line of a claim if any part of it shows SUD. Tell Teche Ridge that the rows no longer add up to total paid. | mart.sp\_load\_broker\_claim, inner query x: add AND NOT EXISTS (SELECT 1 FROM core.v\_sud\_claim z WHERE z.clm\_no = l.clm\_no). core.v\_sud\_claim (new view): a claim counts if any diagnosis on it is on the SUD list, if its service category is IPD, IOP, RES or OTP, or if the provider is on the SUD … |   |
| 26.05 |   | BRK-DEID | BRK-2 | D.3 lets a class be lowered only by a recorded approval that names the column, how it is made and the file. The eight fields that change are made in a new way, so each needs one. | Wanda Schultz to record the approvals by May 29. A field without one goes out blank on June 3; AGE\_BAND goes back to one 85+ band, which DC-007 covers. | None. |   |
| 26.05 |   | SPN-SUM | SPN-1 | The cut-off of 11 now counts claim lines, not people; the test file has a line for 3 people. The ALL line has never had a cut-off. And when one category is dropped, taking the others away from ALL gives it back. | Count people again, on every line including ALL. Put small categories in OTH as set out under SVC\_CAT. Drop a plan's month if fewer than 11 people had claims in it. | mart.sp\_load\_sponsor\_summary: HAVING count(DISTINCT l.mbr\_sk) &gt;= 11 on both halves. Step 1: categories under 11 people become OTH. Step 2: if OTH is under 11, the smallest category shown joins it. | RPT\_MONTH; PLAN; MBR\_CT; LINE\_CT; PAID\_AMT; PAID\_PER\_MBR; SVC\_CAT |
| 26.04 | 26.04 | SPN-SUM | SPN-1 | The ALL line has no cut-off. When one category is dropped, taking the others away from ALL gives it back. | Cut-off of 11 people on ALL. Put small categories in OTH. | As 26.05. | RPT\_MONTH; PLAN; MBR\_CT; LINE\_CT; PAID\_AMT; PAID\_PER\_MBR; SVC\_CAT |
| 26.04 |   | CARE | CARE-1 | A member whose only condition group is SUD is on the roster, with a 0 under all seven conditions. Being on the list tells Magnolia Bridge what is wrong. | List only members with at least one of the seven conditions. This file goes out every Monday on 26.04, so the fix is needed in production before May 18, not on June 1. | Comes right with the COND\_CT change to core.v\_mbr\_cond, which can be made in 26.04 on its own. |   |
| 26.04 |   | BENCH | BENCH-1 | The program keeps out claim lines coded F10 to F19. It lets through SUD claims coded another way, and other lines of the same claim. | Take out every line of a claim if any part of it shows SUD. | mart.sp\_load\_bench\_lds: replace l.cond\_grp IS DISTINCT FROM 'BH2' with NOT EXISTS (SELECT 1 FROM core.v\_sud\_claim z WHERE z.clm\_no = l.clm\_no). core.v\_sud\_claim (new view): a claim counts if any diagnosis on it is on the SUD list, if its service category is IPD, IOP, RES or OTP, or if the provider … |   |
| 26.04 |   | BENCH | BENCH-2 | The first-year program, which used the SSN as the member key, is still in the release. It is off (JB-350) and last ran October 10, 2024, before the data use agreement of January 20, 2025. | Remove the program and the job. Wanda Schultz to find out whether the October 2024 file was sent. | Drop mart.sp\_load\_bench\_lds\_2024 and JB-350. |   |

**Sheet: approval\_review**

| from\_release | approval\_no | columns | also\_covers | status | reason |
|---|---|---|---|---|---|
| 26.04 | DC-003 |   |   | Cannot be relied on | 45 CFR 164.514(b)(2) and (c) bar a code derived from information about the person, and an MD5 of an SSN can be undone by trying every SSN. |
| 26.04 | DC-005 |   |   | Cannot be relied on | Part of a member ID is still an identifier under 45 CFR 164.514(b)(2). |
| 26.04 | DC-006 |   |   | Cannot be relied on | Does not deal with areas of 20,000 people or fewer, which 45 CFR 164.514(b)(2) requires to read 000. |
| 26.04 | DC-008 | svc\_dt |   | Cannot be relied on | 45 CFR 164.514(b)(2) allows the year of a service date and no more. |
| 26.04 | DC-008 | paid\_dt | mart.broker\_claim.paid\_dt | Stands | Named in the note on DC-008: paid date goes as year only. |
| 26.04 | DC-009 | svc\_cat |   | Cannot be relied on | Lowers Class 3 to 2. Four of the category codes show substance use treatment, which is Class 4. |
| 26.04 | DC-014 |   |   | Cannot be relied on | Lowers Class 3 to 2. These columns carry substance use disorder information, which D.6 bars from a file with a row per claim. |

**Sheet: class\_rules**

| table | column | class | kind | why |
|---|---|---|---|---|
| stg.\* | \*ssn | 4 | SSN | Social Security number (D.2) |
| stg.clm\_hdr | prin\_dx | 4 | SUD | Diagnosis codes include substance use disorders (D.2, D.6) |
| stg.clm\_hdr | drg\_cd | 4 | SUD | Hospital payment group can show substance use treatment |
| stg.clm\_hdr | pos\_cd | 4 | SUD | Place of service 55 and 58 are substance use treatment sites |
| stg.clm\_hdr | prov\_npi | 4 | SUD | The provider treating a person may be a substance use treatment provider |
| stg.clm\_line | line\_dx | 4 | SUD | Diagnosis codes include substance use disorders (D.2, D.6) |
| stg.clm\_line | proc\_cd | 4 | SUD | Procedure codes include substance use treatment |
| stg.clm\_line | rev\_cd | 4 | SUD | Revenue codes include detoxification and chemical dependency programs |
| stg.cm\_note | note\_txt | 4 | SUD | Free text; may describe substance use treatment |
| stg.rx\_clm | drug\_nm | 4 | SUD | Drugs include treatments for substance use disorders |
| stg.rx\_clm | ndc | 4 | SUD | Drugs include treatments for substance use disorders |
| stg.\* | file\_id | 1 |   | Load information |
| stg.\* | rec\_no | 1 |   | Load information |
| stg.\* | load\_ts | 1 |   | Load information |
| stg.\* | grp\_no | 1 |   | Names the client, not a person |
| stg.prov | \* | 1 |   | Provider directory; nothing about a person |
| ref.\* | \* | 1 |   | Reference values |
| stg.\* | \* | 3 |   | Arrives on a record about a person (D.2) |
| mart.bench\_lds | grp\_nm | 3 | RAISE | In this file the employer's name is an identifier: 45 CFR 164.514(e)(2)(i) |
| mart.stoploss\_claimant | lines\_held\_ct | 4 | RAISE | Made to count substance use claim lines. Empty while v2 runs |
| mart.sponsor\_summary | mbr\_ct | 3 | RAISE | A count is Class 2 only when it covers at least 11 people; an approval has to say so |
| ref.\* | \* |   | LOOKUP TABLE | A value looked up here takes the class of the code used to find it, because the two say the same thing |
| core.dim\_provider | \* |   | LOOKUP TABLE | As above |
| ref.grp | \* |   | LEAVE OUT VALUES | Holds the names and terms of every Tortue client. D.4 does not ask for the values, so they stay out of a copy that one client receives. Columns are still recorded; a change in these values is not. |
| ref.plan | \* |   | LEAVE OUT VALUES | Holds the names and terms of every Tortue client. D.4 does not ask for the values, so they stay out of a copy that one client receives. Columns are still recorded; a change in these values is not. |
| ref.plan | spec\_ded\_amt |   | NOT INHERITED | Plan design figure, the same for everyone in the plan |
| ref.plan | rx\_bin |   | NOT INHERITED | As above |
| ref.plan | rx\_pcn |   | NOT INHERITED | As above |
| ref.plan | ee\_contrib\_amt |   | NOT INHERITED | As above |

**Sheet: sud\_values**

| kind | value | note |
|---|---|---|
| diagnosis prefix | F10 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F11 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F12 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F13 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F14 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F15 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F16 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F17 | ICD-10-CM F10-F19, substance use. F17 is nicotine; open item 3 |
| diagnosis prefix | F18 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | F19 | ICD-10-CM F10-F19, substance use |
| diagnosis prefix | Z71.41 | Alcohol abuse counseling. Draft; open item 3 |
| diagnosis prefix | Z71.42 | Counseling for family of a person with alcohol abuse. Draft |
| diagnosis prefix | Z71.51 | Drug abuse counseling. Draft; seen in the 26.05 test data |
| diagnosis prefix | Z71.52 | Counseling for family of a person with drug abuse. Draft |
| diagnosis prefix | O99.31 | Alcohol use complicating pregnancy. Draft |
| diagnosis prefix | O99.32 | Drug use complicating pregnancy. Draft |
| diagnosis prefix | K70 | Alcoholic liver disease. Draft |
| service category | IPD | Inpatient detoxification |
| service category | IOP | Intensive outpatient, chemical dependency |
| service category | RES | Residential, chemical dependency |
| service category | OTP | Opioid treatment program |
| provider specialty | 324 | Substance abuse rehabilitation facility. Draft; codes 101 and 261 need a look provider by provider |

**Sheet: source\_files**

| staging\_table | file | sent\_by | how\_we\_know |
|---|---|---|---|
| stg.elig\_med | BenTrak eligibility file | BenTrak | Job JB-100; file name in the 26.05 profile |
| stg.elig\_cobra | COBRA administrator's eligibility file | COBRA administrator | CHG-2288; file name in the 26.05 profile |
| stg.clm\_hdr | Claims file | Claims system | Job JB-100 |
| stg.clm\_line | Claims file | Claims system | Job JB-100 |
| stg.rx\_clm | Pharmacy claims file | Pharmacy benefit manager | Job JB-100 |
| stg.hr\_site | HR file | Cote Blanche HR and the other employers | Job JB-100; approval DC-010 |
| stg.cm\_note | Nurse note file | Case management | Job JB-100 |
| stg.prov | Provider file | Not stated | The staging table exists but the JB-100 job title does not name the file |

**Sheet: table\_stewards**

| table | steward | basis |
|---|---|---|
| stg.elig\_\* | Priya Zhou | Eligibility and member (register, Notes). Proposed: staging is not stewarded today |
| stg.hr\_site | Priya Zhou | As above |
| stg.\* | Lars Campbell | Claims, pharmacy, provider (register, Notes). Proposed |
| ref.plan | Priya Zhou | Eligibility and member. Proposed |
| ref.grp | Priya Zhou | As above |
| ref.site | Priya Zhou | As above |
| ref.\* | Lars Campbell | Claims codes. Proposed |
| core.v\_elig\_all | Priya Zhou | Eligibility and member (register, Notes) |
| core.v\_mbr\_active | Priya Zhou | As above |
| core.\* | Lars Campbell | Claims, pharmacy, provider (register, Notes) |
| mart.\* | Lars Campbell | All marts not listed as Priya's (register, Notes) |

**Sheet: file\_rules**

| file | ssn\_allowed | claims\_allowed | highest\_class | row\_for\_each | from\_D7 |
|---|---|---|---|---|---|
| SL-50 | N | Y | 3 | person | No SSN. |
| BRK-DEID | N | Y | 2 | claim line | De-identified data only |
| HR-ELIG | Y | N | 4 | person | Subscriber's SSN; nothing that comes from claims |
| SPN-SUM | N | Y | 2 | month, plan and category | Class 2 totals |
| CARE | N | Y | 3 | person | Seven conditions |
| IDCARD | N | N | 3 | person | No SSN. |
| BENCH | N | Y | 3 | claim line | Limited data set |

**Sheet: definitions**

| from\_release | table | column | business\_name | definition | replaces\_register |
|---|---|---|---|---|---|
| 26.04 | stg.clm\_hdr | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.clm\_line | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.cm\_note | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.elig\_med | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.hr\_site | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.prov | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.rx\_clm | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.05 | stg.elig\_cobra | load\_ts | Load time | When the row was loaded to staging. |   |
| 26.04 | stg.elig\_med | file\_id | Source file name | Name of the file the row came in. |   |
| 26.04 | stg.elig\_med | rec\_no | Record number | Position of the row in the source file. |   |
| 26.05 | stg.elig\_cobra | file\_id | Source file name | Name of the file the row came in. |   |
| 26.05 | stg.elig\_cobra | rec\_no | Record number | Position of the row in the source file. |   |
| 26.04 | stg.clm\_hdr | card\_no | Card number | Member ID printed on the card, without the person suffix. |   |
| 26.04 | stg.clm\_hdr | mbr\_seq | Person suffix | 01 subscriber, 02 and up dependents. |   |
| 26.04 | stg.cm\_note | card\_no | Card number | Member ID printed on the card, without the person suffix. |   |
| 26.04 | stg.cm\_note | mbr\_seq | Person suffix | 01 subscriber, 02 and up dependents. |   |
| 26.04 | stg.rx\_clm | card\_no | Card number | Member ID printed on the card, without the person suffix. |   |
| 26.04 | stg.rx\_clm | mbr\_seq | Person suffix | 01 subscriber, 02 and up dependents. |   |
| 26.04 | core.v\_dq\_orphan\_claims | card\_no | Card number | Member ID printed on the card, without the person suffix. |   |
| 26.04 | core.v\_dq\_orphan\_claims | mbr\_seq | Person suffix | 01 subscriber, 02 and up dependents. |   |
| 26.04 | core.v\_dq\_orphan\_claims | clm\_no | Claim number | A claim whose card number and suffix match no member. |   |
| 26.04 | core.v\_dq\_orphan\_claims | grp\_no | Group number | TBA client number. |   |
| 26.04 | mart.fin\_month | grp\_no | Group number | TBA client number. |   |
| 26.04 | mart.v\_paid\_lag | grp\_no | Group number | TBA client number. |   |
| 26.04 | stg.hr\_site | grp\_no | Group number | TBA client number. |   |
| 26.04 | ref.grp | grp\_no | Group number | TBA client number. |   |
| 26.04 | core.v\_dq\_orphan\_claims | recv\_dt | Received date | Date the claim was received. |   |
| 26.04 | stg.clm\_hdr | recv\_dt | Received date | Date the claim was received. |   |
| 26.04 | stg.clm\_hdr | clm\_stat | Claim status | P paid, D denied. Only P is loaded. |   |
| 26.04 | stg.clm\_hdr | drg\_cd | DRG | Hospital payment group. Not loaded past staging. |   |
| 26.04 | stg.clm\_hdr | prin\_dx | Principal diagnosis | ICD-10-CM code for the main reason for the claim. |   |
| 26.04 | stg.clm\_line | clm\_no | Claim number | Ties the line to its claim. |   |
| 26.04 | stg.clm\_line | line\_dx | Line diagnosis | ICD-10-CM code for the line. Blank on many lines; the principal diagnosis is used then. |   |
| 26.04 | stg.clm\_line | units | Units | Number of units billed. Not loaded past staging. |   |
| 26.04 | stg.clm\_line | adj\_rsn\_cd | Adjustment reason | Why the paid amount differs from the billed amount. Not loaded past staging. |   |
| 26.04 | stg.cm\_note | note\_id | Note number | Number of the note. |   |
| 26.04 | stg.cm\_note | note\_dt | Note date | Date the nurse wrote the note. |   |
| 26.04 | stg.cm\_note | author\_id | Nurse ID | Who wrote the note. |   |
| 26.04 | stg.cm\_note | note\_txt | Case management note | Free text written by the nurse. Can hold anything, including substance use treatment. |   |
| 26.04 | stg.elig\_med | cell\_ph | Cell phone | Used first when there is one. |   |
| 26.04 | stg.elig\_med | home\_ph | Home phone | Used when there is no cell phone. |   |
| 26.04 | stg.elig\_med | attr\_3 | Spare attribute 3 | Arrives from BenTrak. Not used in this release. |   |
| 26.04 | core.v\_elig\_all | attr\_3 | Spare attribute 3 | Arrives from BenTrak. Not used in this release. |   |
| 26.05 | stg.elig\_med | attr\_3 | Medicare beneficiary number | Medicare Beneficiary Identifier from CMS. Blank for most members. |   |
| 26.05 | core.v\_elig\_all | attr\_3 | Medicare beneficiary number | Medicare Beneficiary Identifier from CMS. Blank for COBRA members and most others. |   |
| 26.05 | core.dim\_member | mbr\_attr\_3 | Medicare beneficiary number | Medicare Beneficiary Identifier from CMS, sent by BenTrak since CHG-2296. Blank for most members. Until 26.04 this column held crew rotation. | Y |
| 26.05 | mart.bench\_lds | rotation | Medicare beneficiary number (meant to be crew rotation) | As built in 26.05 this field carries the Medicare number from mbr\_attr\_3. It should read rotation\_cd. | Y |
| 26.05 | core.mbr\_activity | last\_actv\_dt | Last activity | As built in 26.05: the latest of the eligibility change date, last medical service and last prescription. Should be the eligibility change date only. | Y |
| 26.05 | mart.v\_sponsor\_elig | last\_actv\_dt | Last activity | As built in 26.05: the latest of the eligibility change date, last medical service and last prescription. Should be the eligibility change date only. | Y |
| 26.04 | core.dim\_member | pers\_key | Person key made from SSN | MD5 of SSN, person suffix and birth date. Not anonymous: it can be undone by trying every SSN. | Y |
| 26.05 | core.dim\_member | mbr\_link\_key | Person key made from SSN | MD5 of SSN, person suffix and birth date. Not anonymous: it can be undone by trying every SSN. Was pers\_key until 26.04. |   |
| 26.04 | mart.broker\_claim | mbr\_ref | Person key made from SSN | MD5 of SSN, person suffix and birth date. Not anonymous: it can be undone by trying every SSN. | Y |
| 26.04 | stg.hr\_site | sub\_ssn | Subscriber SSN | Social Security number of the employee. Used to match the HR row to the member. |   |
| 26.04 | stg.hr\_site | hire\_dt | Hire date | Used to pick the newest HR row. |   |
| 26.04 | stg.hr\_site | site\_cd | Work site code | The employer's code for where the employee works. Loaded from 26.05. |   |
| 26.04 | stg.hr\_site | rotation | Crew rotation | Days on / days off, e.g. 14/14. DAY for shore staff. |   |
| 26.05 | core.dim\_member | site\_cd | Work site code | The employer's code for where the employee works, from the HR file. FLT is vessel crew. |   |
| 26.05 | mart.v\_sponsor\_elig | site\_cd | Work site code | The employer's code for where the employee works, from the HR file. FLT is vessel crew. |   |
| 26.05 | core.dim\_member | rotation\_cd | Crew rotation | Days on / days off, e.g. 14/14. DAY for shore staff. From the HR file. |   |

… (45 more rows in the original file)

**Sheet: open\_items**

| release | item\_no | question | who\_settles\_it | by\_when | if\_not\_settled |
|---|---|---|---|---|---|
| 26.05 | 1 | What has already been sent: which recipients, which dates, how many people, and whether any of it must be reported. Includes the October 2024 benchmark file. | Wanda Schultz, with you | 2026-05-19 | The D.8 notice stands on what the code shows. |
| 26.05 | 2 | CARE goes every Monday on 26.04. Can the fix go into production now? | Lars Campbell | 2026-05-15 | Send the May 18 file without COND\_CT and LAST\_PROV, and without members who have no condition marked. |
| 26.05 | 3 | What counts as SUD: codes outside F10 to F19, nicotine (F17), and which providers. | Wanda Schultz and Lars Campbell | 2026-05-27 | The wider draft list is used. |
| 26.05 | 4 | New class approvals for eight BRK-DEID fields and the SPN-SUM lines. | Wanda Schultz | 2026-05-29 | Those BRK-DEID fields go blank, except AGE\_BAND, which goes back to one 85+ band. SPN-SUM leaves out the ALL line in any month where a category was dropped. |
| 26.05 | 5 | Who writes the clinical outlook for SL-50 and who clears it. | Ama Perez, with the case management lead | 2026-05-29 | CM\_SUMMARY goes blank for every claimant on June 3. |
| 26.05 | 6 | Is the COBRA reference number the right number for the back of the card and for the carrier? | Priya Zhou | 2026-05-29 | ALT\_ID is blank for COBRA members, and the carrier gets the card number. |
| 26.05 | 7 | The people behind the 24 claims with no member record. | Priya Zhou | 2026-06-02 | The file goes; Ama Perez tells the carrier it may be short. |
| 26.05 | 8 | A claimant whose only diagnoses are SUD would have a blank TOP\_DX, and the blank would give it away. | Wanda Schultz | 2026-06-02 | If there is one, TOP\_DX and TOP\_DX\_DESC go blank for every claimant that month. |
| 26.05 | 9 | ZIP areas of 20,000 people or fewer, on the current Census. | Lars Campbell | 2026-05-29 | The 17 areas in HHS guidance are used. |
| 26.05 | 10 | D.7 does not list birth date, sex or relationship for the stop-loss carrier. May they stay? | Christine Bowman | 2026-05-29 | They stay. |
| 26.05 | 11 | A code for the Plan in place of its name in the benchmark file. | Christine Bowman, with the Collaborative | 2026-07-03 | GRP\_NM goes blank on July 10. |
| 26.05 | 12 | Proposed names and definitions for columns the register does not have. | Priya Zhou and Lars Campbell | 2026-06-19 | They stay marked as proposed. |
