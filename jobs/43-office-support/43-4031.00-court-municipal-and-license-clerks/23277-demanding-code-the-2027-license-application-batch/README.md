# Code the 2027 license application batch

[All jobs](../../../README.md) › [Office support](../../README.md) › [Court, Municipal, and License Clerks](../README.md) › demanding assignment for O\*NET task 23277

> **O\*NET task:** Code information on license applications for entry into computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 69 business license applications from four small cities into a coded file for the licensing system, with a memo on holds and changes. |
|:---|:---|
| Employer (invented) | Maline Creek Municipal Services Cooperative, St. Louis, MO |
| To hand over | Excel load file and Word memo of up to two pages |
| Time a person needs from scratch | **17 hours** (three estimates: 14, 17, 18) |
| Left for a person after the AI | **15 minutes**, so 98.5% of a person's time is saved (three judges: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Moore, License Services Manager <wmoore@malinecreekcoop.org>  
> **To:** Janet George <jgeorge@malinecreekcoop.org>  
> **Cc:** Pedro Pruitt  
> **Date:** Monday, November 23, 2026, 7:52 AM  
> **Subject:** Batch 26118, coding for Wednesday's load
>
> Janet,
>
> Batch 26118 is yours. 69 applications for 2027 licenses, all four cities, taken in November 2 through 20. The load runs Wednesday at 6:00 p.m. and I want the file before I leave that day.
>
> Two things back from you:
>
> 1. **The load file**, in Excel, on the load_template layout. Every application coded under Rev. 7 of the manual, ready for Dana Medina to run. Name it batch_26118_coded.xlsx.
>
> 2. **A memo to me**, in Word, two pages at most. I will be working from it when the city clerks start calling, so I need:
>    - record count by action code, and total GR units
>    - each hold, and the exact question Pedro should ask the applicant
>    - each renewal or changed account where the license class or the exemption is different from what is on the account now, or where the NAICS was wrong before (not just renumbered), with the reason in a few words
>    - each application that landed in a different city from the one ticked
>    - old accounts the cities need to close
>    - anything you coded against what an applicant or a city asked for, and why
>
> Give both application and SEQ numbers so I can pull the form.
>
> This is the first batch on the 2022 codes for most of these accounts. What goes in Wednesday is what the cities bill from in December, and it stays on the account until somebody complains. Please don't carry last year's codes forward without looking.
>
> Keep holds to the ones you truly can't settle. Pedro has put everything that came in with the batch in the folder: the forms, his counter log, three emails, the street index, the city schedules, the manual, the NAICS table and Friday's account extract.
>
> Thanks,  
> Winona

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-11-06\_rivertown\_machine\_list.eml](inputs/2026-11-06_rivertown_machine_list.eml) · email, 1 KB
- [2026-11-17\_harnett\_yoga.eml](inputs/2026-11-17_harnett_yoga.eml) · email, 1 KB
- [2026-11-19\_marlowe\_park\_thrift.eml](inputs/2026-11-19_marlowe_park_thrift.eml) · email, 1 KB
- [accounts\_extract\_2026-11-20.csv](inputs/accounts_extract_2026-11-20.csv) · CSV table, 8 KB
- [batch\_26118\_applications.pdf](inputs/batch_26118_applications.pdf) · PDF, 219 KB
- [city\_license\_schedules.pdf](inputs/city_license_schedules.pdf) · PDF, 11 KB
- [counter\_log\_batch\_26118.csv](inputs/counter_log_batch_26118.csv) · CSV table, 4 KB
- [license\_coding\_manual\_rev7.docx](inputs/license_coding_manual_rev7.docx) · Word document, 39 KB
- [load\_template.xlsx](inputs/load_template.xlsx) · Excel workbook, 12 KB
- [naics22\_table.csv](inputs/naics22_table.csv) · CSV table, 13 KB
- [street\_index\_oct2026.xlsx](inputs/street_index_oct2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [batch\_26118\_coded.xlsx](output/batch_26118_coded.xlsx) · Excel workbook, 18 KB
- [batch\_26118\_memo.docx](output/batch_26118_memo.docx) · Word document, 41 KB

batch\_26118\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="batch_26118_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="batch_26118_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Winona,
>
> The load file for batch 26118 and your two-page memo are done. All 69 applications are coded, making 76 records and 10,077 GR units. Two are on hold, three are not loaded, and the rest are ready for Dana Medina to run.
>
> **Holds for Pedro** (exact questions are in the memo)
> - **26-4433 / 019, Frosty Peak:** there is no street number, and the city line runs down the middle of that block. He needs to find out which side of the street it is on.
> - **26-4474 / 044, Lopez Multiservicios:** he gave one receipts figure for several kinds of business, so it needs splitting.
>
> **Calls you are most likely to get**
> - **26-4463 / 037, Second Blessing Thrift:** I did not code them exempt as Timothy Carroll asked. Marlowe Park's ordinance does not exempt a store selling to the public. I'd tell him before the bill goes out.
> - **26-4448 / 028, Halls Mill Fuel & Mart:** the hot deli moves the whole place to a higher class, from about \$979 to \$2,176.
> - **26-4425 / 013, Dr. Rao's animal clinic:** it loses its exemption and goes from nothing to about \$694.
>
> **Please check**
> 1. **Should working owners of an LLC count as employees for workers' compensation?** I assumed not. Seven loading LLCs have exactly four employees; if owners count, their WC changes from N to Y. They are listed in memo section 7. License class and bill do not change.
> 2. **Are you comfortable with the state-law points?** The text of RSMo 71.620 and the workers' compensation law was not in the folder, so I worked from my knowledge of them. The exemption calls that rest on it:
>    - exempt: the podiatrist (26-4435 / 020) and the real estate broker with no village office (26-4483 / 048)
>    - not exempt: Dr. Rao and the physical therapists (26-4455 / 031)
>
> **Not coding, but needs someone**
> - Harnett Street Yoga (26-4467 / 040) withdrew and is asking how to get its filing fee back.
> - Rivertown Vending (26-4427 / 015) has seven machines in Hanley Grove and Carsonwood, and nothing in this batch licenses them.
>
> Files are in output/:
> - batch_26118_coded.xlsx
> - batch_26118_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The licence coding, counts and memo are sound and usable. But eight insurance answers are wrong in a file that loads as is, and one question to be read to an applicant could bring back a wrong figure.
  - Change workers' compensation from no to yes for the seven listed businesses and the held Frosty Peak application, then rewrite memo section 7 and the message to match. (12 minutes)
  - Reword Pedro's question to Lopez Multiservicios so it asks for total shirt and gift sales before costs, less sales tax, instead of what he will "keep". (3 minutes)
- **15 minutes** (counts). The cities, license classes and bills can be relied on. But eight insurance marks are wrong and would stay on the accounts, and one scripted question could bring back a wrong figure. Both are quick to fix.
  - Change the workers' compensation mark from no to yes for the seven listed businesses and the held ice cream shop, then correct the memo's section on it. (12 minutes)
  - Reword the question for Lopez Multiservicios so it asks for total sales of shirts and gifts, before sales tax, not what he keeps. (3 minutes)
- **20 minutes**. The licence classes, cities, holds and bills are sound and the memo is usable. But eight insurance marks are wrong, so certificates would not be requested, and one scripted question could bring back a misleading figure.
  - Change the workers' compensation mark from no to yes for seven businesses and one held application, since Missouri counts working LLC owners, and correct the memo and cover note to match. (15 minutes)
  - Reword the question for Lopez Multiservicios so it asks for total sales of shirts and gifts before costs, not what he will "keep". (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Seven businesses are marked as not needing workers' compensation insurance because working LLC owners were left out of the head count. Missouri counts them, so each reaches five and should be marked yes, as should one held application. The memo flags the doubt but loads the wrong answer. *(fact or figure)*

Slips that would do no harm:

1. The scripted question for Lopez Multiservicios asks how much he will "keep" from shirts and gifts. The city counts total sales less sales tax, not profit, so a literal answer could understate that line. It should ask for total sales. *(wording)*
2. The cover message lists the exemptions resting on the writer's memory of state law but names only the podiatrist and the broker. The accountant, optometrist and chiropractor rest on the same law. Their coding is correct; only the list is short. *(missing)*

The verdict: The licence coding is accurate throughout: cities, classes, billing units, exemptions and holds all check out, and the two-page memo covers everything asked. One real error: seven businesses are wrongly marked as not needing workers' compensation insurance, though the memo openly flags the doubt.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | City, class, units and exemption follow each city's own rules across 69 tricky applications, with only two holds and a short reason for each change. | It codes city, class, units and exemption correctly across 69 tricky applications, catching annexed blocks, mixed businesses and lost exemptions, with short reasons the manager can use. | It codes nearly every trap in 69 applications correctly and explains each change with application and sequence numbers in a usable two-page memo. |
| What holds it back | Seven businesses are loaded as not needing workers' compensation insurance because working LLC owners were not counted, though the memo lists every one. | Seven LLCs are loaded as not needing workers' compensation insurance because working owners were not counted, though the memo names each one for correction. | Seven businesses are loaded as not needing workers' compensation insurance because working LLC owners were left out of the count. |
| Why this grade | Nearly every billing decision is right, where most clerks would miss several traps. The one real error, an insurance flag on seven businesses, changes no bill and is listed for the manager to fix before loading. | The codes that set the bills hold up, and the two-page memo answers every question asked. The insurance flag is wrong on seven records but openly listed, changes no bill, and takes minutes to fix. | City, class, units and exemption coding holds up across 76 records, where most clerks would miscode several. The insurance error is real, but it is flagged, every affected account is listed, and no bill changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded all 69 forms independently from the manual, city schedules, street index, emails and account extract, then compared every field with the 76 load records: no coding errors found
- City: checked every address against the street index, including odd/even sides, the 2027 annexation of 8600 St Cyprian, and 7712 Old Bridge (not a member). All agree, and the 8 city changes in memo section 4 are complete
- GR units: recomputed, including sales tax, fuel tax, lottery and consignment/pass-through money, annualizing (Iron Lotus 170, Hollis counter 94) and rounding. All agree
- Class thresholds: recomputed the 5%, 10%, 25% and half-of-receipts tests (Halls Mill deli 5.42%, Tansy check cashing 11.96%, Kolache drinks 8.2%, Keystone showroom 24.8%, Cyprian landscaping 39%, Muddy Paws products 22%). All agree
- EM, HC, SE, SF, BY, VH, CP, ST, DU and MA units: recomputed. Rivertown comes to 16 machines in Marlowe Park, 5 in Hanley Grove and 2 in Carsonwood, as stated
- Handwritten corrections on SEQ 014, 017, 058 and 063: checked on the form images (64 seats, \$388,000, capacity 38, 10 stations). All were used
- ACTION, ACCT and PRED: checked against the extract by script. R, C, S and N choices, predecessors and the three accounts to close are right
- NAICS: every code is in naics22\_table. The S, V and R flags were checked against the old codes and are right
- State-law exemptions: read RSMo 71.620 on the Revisor site. CPA, chiropodist, optometrist, chiropractor and no-office broker are exempt; a vet with an office and physical therapists are not. The coding agrees
- Workers' compensation: read RSMo 287.020, 287.030 and 287.037. The thresholds used are right. The open question about LLC members is disclosed, and the list of LLCs with exactly four employees is complete
- Memo counts and totals: recomputed by script. 33/2/2/27/2/3 applications, 36/3/2/30/2/3 records, 10,077 GR (CW 8,436, MP 1,641). All agree
- Memo section 3: compared with the extract. Every changed class, exemption or wrong NAICS is listed, and the dollar figures recompute correctly
- Workbook: columns match the template, codes are stored as text with leading zeros, and no field is over its length limit. The memo is two pages and readable

Inspector 2:

- Coded all 69 applications independently from the forms, counter log, emails, street index, city schedules and manual, then compared field by field with the 76 records. The only coding difference was WC on LLCs with exactly four employees.
- Recounted records: R 36, C 3, S 2, N 30, H 2, X 3 = 76. By application: 33/2/2/27/2/3 = 69. Both match the memo.
- Re-added GR units: Carsonwood 8,436 + Marlowe Park 1,641 = 10,077. Matches.
- Checked every street number against the odd/even sides and the 2027 annexation in the street index. All cities are right, and the eight city changes in memo section 4 are complete.
- Reworked the mixed-business tests: 5% Carsonwood, 10% Marlowe Park, 25% Oakfield Terrace, largest line in Hanley Grove. Classes and units are right, including fuel tax, lottery commission, sales tax and the annualized part-year receipts.
- Rivertown machine list: 16 in Marlowe Park, 5 in Hanley Grove, 2 in Carsonwood. Matches.
- Compared R and C records with the account extract: accounts, owners, NCHG, class and exemption changes agree with memo section 3. The three accounts to close are right.
- All NAICS codes are in naics22\_table. OWNER, DBA and SITUS are within 40 characters with no barred punctuation. Template headers, text format and LAYOUT sheet are intact.
- Read RSMo 71.620 on the Revisor's site: the P exemptions (CPA, podiatrist, optometrist, chiropractor, broker with no village office) and the refusals (vet with an office, physical therapists) are right.
- Checked the workers' compensation count rule on the Missouri Division of Workers' Compensation employer insurance page and RSMo 287.030 and 287.037: LLC members count toward the five. The submission assumed they do not.
- Viewed both memo pages: two pages, readable, all requested sections present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS. 76 records from 69 applications: R 36, N 30, C 3, S 2, H 2, X 3. Total UNITS on basis GR: 10,077. By application: R 33, N 27, C 2, S 2, H 2, X 3.
   - The work **agrees**
2. HOW THE KEY FIGURES ARE REACHED<br>SEQ 028 Halls Mill Fuel & Mart: fuel 1,840,000 less 301,400 fuel tax = 1,538,600; store 508,000; lottery commission 10,700 in place of 214,000 tickets; deli 118,000. Net 2,175,300, so 2176. The deli is 5.4% of net receipts (it would look like 4.4% of the gross total), so it counts and Class 300 at \$1.00 beats 700 and 100.<br>SEQ 002 Tansy Food Mart: groceries 486,200 less 21,900 sales tax = 464,300, plus incidental lottery commission 7,000 = 471,300, so 472. Check cashing 64,000 is 12.0% of net 535,300 (9.3% of the unadjusted total), so it takes its own line, Class 51.<br>SEQ 036 Signal Point Wireless: 148,300 + 121,900 = 270,200, so 271. Plan payments of 612,000 belong to the carriers.<br>SEQ 021 Iron Lotus: 98,700 / 7 months x 12 = 169,200, so 170.<br>SEQ 024 Hollis Pie Company place B: 31,250 / 4 x 12 = 93,750, so 94. Place A EM: 4 + 1.5 + 1 = 6.5, so 7.<br>SEQ 065 Mesa Roja Cantina: 742,000 less 58,300 = 683,700, so 684.<br>SEQ 008 Kolache Haus: 231,300 less 9,640 = 221,660, so 222. Drinks are under 10%, so there is one line.<br>SEQ 015 Rivertown Vending: 2 (6820 Old Bridge) + 1 (7044) + 2 (7188) + 3 (7305) + 1 (3852 Kessler) + 2 (3990) + 4 (210 Marlowe) + 1 (2650 Tansy) = 16. The machines at 6835 Old Bridge and 3750 Kessler are in Hanley Grove, 7406 Old Bridge is in Carsonwood, and spares do not count.<br>SEQ 053 ScreenDoc: the November 12 form governs. 2 + 0.5 + 1 = 3.5, so 4. SEQ 003 ScreenDoc is X, DUP. SEQ 040 Harnett Street Yoga is X, WDN (email of November 17).
   - The work **agrees**
3. WHY THE HARD NAICS CODES ARE RIGHT<br>Hollis kitchen is a commercial bakery; its counter resells goods not baked there, so baked goods retailer. Signal Point earns most from carrier commissions, so wireless agent, not electronics store. Shade Lab: tinting vehicle glass belongs with automotive glass shops. Penny Barrel and Smokehouse Nine are coded for what is done at the address (warehouse, head office), not for the stores or restaurants. Crane & Cue places machines in other people's premises, so not an arcade. Ready Bench supplies its own employees, so temporary help. Big Rig trains commercial truck drivers, which is trade school, not automobile driving school. Curt's odd jobs on houses are residential remodeling. Velvet Room earns 75% at the bar. Villa Rosalind's own staff serve the meals, so caterer. Gentle Hands gives no medical care. CareRide is special needs transport. Ostermann makes the cabinets it installs. SentryLine monitors as well as installs. Switchyard earns 70% from coffee it roasts.
   - The work **agrees**
4. STATE LAW USED. RSMo 71.620 bars a city license tax on ministers, teachers, lawyers, CPAs, dentists, chiropractors, optometrists, chiropodists (podiatrists), physicians and surgeons. It protects insurance agents, veterinarians, architects, engineers, surveyors, auctioneers and real estate brokers only where they have no business office in the city. Physical therapists, enrolled agents and bookkeepers are not listed. Missouri workers' compensation (RSMo 287.030) applies at five employees, or at one in construction; part-timers count. Sole owners, partners and LLC members are not counted as employees.
   - The work **agrees**
5. CITY CHANGES THE MEMO SHOULD LIST: SEQ 042 Shade Lab HG to MP; SEQ 016 Askew Mobile Detail CW to OT; SEQ 027 Penny Barrel CW to HG; SEQ 007 Big Rig CDL Academy MP to HG; SEQ 021 Iron Lotus HG to CW; SEQ 009 Crown & Glory OT to CW; SEQ 059 Petals on Verneuil HG to CW; SEQ 024 Hollis Pie Company kitchen MP to HG; SEQ 056 Eastgate Nutrition CW to no member city.<br>CODED AGAINST A REQUEST: SEQ 037 Second Blessing Thrift (city clerk asked for exemption); SEQ 014 The Velvet Room (asked for the hall rental code); SEQ 013 Halls Mill Animal Clinic (says vets do not pay); SEQ 015 Rivertown Vending (claims 23 machines, 16 counted); SEQ 063 Golden Petal Nails (asked for renewal); SEQ 026 Keystone Lock & Safe (asked for a new license); SEQ 059 Petals on Verneuil (asked for a change of address).
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. Small differences in OWNER, DBA or SITUS spelling do not matter to any criterion. On SEQ 019 Frosty Peak the CITY must be blank; SITUS may be blank or show the block. On X records filled-in CITY or names are harmless. SEQ may be stored as text or number. Counts in the memo may be by record (as asked) with application counts added. A short memo table is as good as prose.
   - The work **agrees**
7. EXPECTED RECORDS. SEQ | PLACE | LINE | APPNO | DBA | CITY | ACTION | ACCT | PRED | OWNTYPE | NAICS | NCHG | CLASS | BASIS | UNITS | EXEMPT | HOME | WC | NTD | REASON (a dash is blank)<br>001 | A | 01 | 26-4405 | MOW & PLOW | MP | N | - | - | LC | 561730 | - | 99 | EM | 5 | - | N | N | N | -<br>002 | A | 01 | 26-4408 | TANSY FOOD MART | MP | R | MP-01420 | - | CO | 445131 | V | 11 | GR | 472 | - | N | Y | Y | -<br>002 | A | 02 | 26-4408 | TANSY FOOD MART | MP | R | MP-01420 | - | CO | 445131 | V | 51 | FL | 1 | - | N | Y | Y | -<br>003 | A | 01 | 26-4410 | - | - | X | - | - | - | - | - | - | - | - | - | - | - | - | DUP<br>004 | A | 01 | 26-4411 | SMOKEHOUSE NINE | HG | R | HG-01566 | - | CO | 551114 | R | K | SF | 27 | - | N | Y | N | -<br>005 | A | 01 | 26-4412 | KOWALCZYK CPA | CW | N | - | - | IN | 541211 | - | 900 | GR | 165 | P | N | N | N | -<br>006 | A | 01 | 26-4414 | TEMPLER FLATS | OT | R | OT-00198 | - | LC | 531110 | S | 5 | DU | 6 | - | N | N | N | -<br>007 | A | 01 | 26-4415 | BIG RIG CDL ACADEMY | HG | N | - | - | LC | 611519 | - | J | CP | 16 | - | N | N | N | -<br>008 | A | 01 | 26-4416 | KOLACHE HAUS | MP | R | MP-03118 | - | LC | 311811 | S | 12 | GR | 222 | - | N | Y | Y | -<br>009 | A | 01 | 26-4417 | CROWN & GLORY | CW | N | - | - | LC | 456120 | - | 100 | GR | 240 | - | N | N | Y | -<br>010 | A | 01 | 26-4419 | HONEST CURT HANDYMAN | MP | N | - | - | IN | 236118 | - | 41 | FL | 1 | - | Y | Y | N | -<br>011 | A | 01 | 26-4420 | BEACON HOME HEALTH | CW | R | CW-00871 | - | CO | 621610 | S | 400 | GR | 1285 | - | N | Y | N | -<br>012 | A | 01 | 26-4423 | VERNEUIL HALL | HG | R | HG-01904 | - | NP | 531120 | S | L | EM | 1 | - | N | N | N | -<br>013 | A | 01 | 26-4425 | HALLS MILL ANIMAL CLINIC | CW | R | CW-00590 | - | IN | 541940 | S | 400 | GR | 555 | - | N | Y | Y | -<br>014 | A | 01 | 26-4426 | VELVET ROOM | HG | N | - | - | LC | 722410 | - | B | SE | 64 | - | N | Y | Y | -<br>015 | A | 01 | 26-4427 | RIVERTOWN VENDING | MP | R | MP-02431 | - | LC | 445132 | V | 71 | MA | 16 | - | N | N | Y | -<br>016 | A | 01 | 26-4429 | ASKEW MOBILE DETAIL | OT | N | - | - | IN | 811192 | - | 6 | FL | 1 | - | Y | N | N | -<br>017 | A | 01 | 26-4430 | DELGADO TIRE | CW | R | CW-00633 | - | LC | 441340 | V | 400 | GR | 564 | - | N | N | Y | -<br>018 | A | 01 | 26-4431 | FADE THEORY | HG | R | HG-02130 | - | LC | 812111 | S | E | EM | 5 | - | N | Y | N | -<br>019 | A | 01 | 26-4433 | FROSTY PEAK | - | H | - | - | LC | 722515 | - | - | - | - | - | N | N | Y | ADR<br>020 | A | 01 | 26-4435 | MARLOWE FOOT & ANKLE | MP | R | MP-02515 | - | IN | 621391 | S | 61 | EM | 4 | P | N | N | N | -<br>021 | A | 01 | 26-4436 | IRON LOTUS | CW | N | - | - | LC | 812199 | - | 400 | GR | 170 | - | N | N | Y | -<br>022 | A | 01 | 26-4437 | OSTERMANN CABINET | HG | R | HG-01489 | - | CO | 337110 | R | D | EM | 8 | - | N | Y | Y | -<br>023 | A | 01 | 26-4438 | VILLA ROSALIND | MP | R | MP-02760 | - | LC | 722320 | R | 22 | FL | 1 | - | N | Y | Y | -<br>024 | A | 01 | 26-4441 | HOLLIS PIE COMPANY | HG | N | - | - | LC | 311812 | - | D | EM | 7 | - | N | Y | N | -<br>024 | B | 01 | 26-4441 | HOLLIS PIE COMPANY | MP | N | - | - | LC | 445291 | - | 11 | GR | 94 | - | N | Y | Y | -<br>025 | A | 01 | 26-4444 | ARTEAGA PAINTING | OT | R | OT-00291 | - | IN | 238320 | S | 4 | VH | 1 | - | N | N | N | -<br>026 | A | 01 | 26-4445 | KEYSTONE LOCK & SAFE | MP | C | MP-02390 | - | LC | 561622 | S | 99 | EM | 3 | - | N | N | Y | -<br>026 | A | 02 | 26-4445 | KEYSTONE LOCK & SAFE | MP | C | MP-02390 | - | LC | 561622 | S | 11 | GR | 52 | - | N | N | Y | -<br>027 | A | 01 | 26-4447 | PENNY BARREL | HG | N | - | - | CO | 493110 | - | K | SF | 183 | - | N | Y | N | -<br>028 | A | 01 | 26-4448 | HALLS MILL FUEL & MART | CW | R | CW-00655 | - | CO | 457110 | V | 300 | GR | 2176 | - | N | Y | Y | -<br>029 | A | 01 | 26-4449 | MUDDY PAWS | OT | N | - | - | LC | 812910 | - | 3 | HC | 4 | - | N | N | Y | -<br>030 | A | 01 | 26-4452 | SWEET MARGUERITE | HG | N | - | - | LC | 311811 | - | A | SF | 4 | - | N | N | Y | -<br>031 | A | 01 | 26-4455 | STRIDE PT | MP | R | MP-02844 | - | LC | 621340 | S | 61 | EM | 6 | - | N | N | N | -<br>032 | A | 01 | 26-4457 | ILEANAS ALTERATIONS | HG | N | - | HG-01377 | IN | 811490 | - | E | EM | 1 | - | N | N | N | -<br>033 | A | 01 | 26-4458 | PRECISION TRANSMISSION | HG | S | - | HG-01655 | LC | 811114 | - | F | BY | 4 | - | N | N | N | -<br>034 | A | 01 | 26-4459 | BOATENG TAX & BOOKS | CW | N | - | - | IN | 541213 | - | 900 | GR | 110 | - | N | N | N | -<br>035 | A | 01 | 26-4460 | PLUS BY RENEE | OT | R | OT-00418 | - | IN | 458110 | V | 6 | FL | 1 | - | Y | N | Y | -<br>036 | A | 01 | 26-4461 | SIGNAL POINT WIRELESS | CW | N | - | - | LC | 517122 | - | 400 | GR | 271 | - | N | Y | Y | -<br>037 | A | 01 | 26-4463 | SECOND BLESSING THRIFT | MP | R | MP-02266 | - | NP | 459510 | V | 11 | GR | 149 | - | N | N | Y | -<br>038 | A | 01 | 26-4464 | READY BENCH | HG | N | - | - | LC | 561320 | - | H | EM | 4 | - | N | Y | N | -<br>039 | A | 01 | 26-4466 | CYPRIAN GARDEN CENTER | OT | R | OT-00266 | - | LC | 444240 | V | 1 | HC | 6 | - | N | Y | Y | -<br>039 | A | 02 | 26-4466 | CYPRIAN GARDEN CENTER | OT | R | OT-00266 | - | LC | 444240 | V | 3 | HC | 6 | - | N | Y | Y | -<br>040 | A | 01 | 26-4467 | - | - | X | - | - | - | - | - | - | - | - | - | - | - | - | WDN<br>041 | A | 01 | 26-4469 | FIRST GEAR | HG | R | HG-02077 | - | LC | 611692 | S | J | CP | 12 | - | N | Y | N | -<br>042 | A | 01 | 26-4470 | SHADE LAB | MP | N | - | - | LC | 811122 | - | 32 | BY | 3 | - | N | Y | N | -<br>042 | A | 02 | 26-4470 | SHADE LAB | MP | N | - | - | LC | 811122 | - | 41 | FL | 1 | - | N | Y | N | -<br>043 | A | 01 | 26-4473 | BROUSSARD INSURANCE | OT | R | OT-00377 | - | IN | 524210 | S | 3 | HC | 1 | - | N | N | N | -<br>044 | A | 01 | 26-4474 | LOPEZ MULTISERVICIOS | MP | H | - | - | LC | - | - | - | - | - | - | N | N | Y | LIN<br>045 | A | 01 | 26-4476 | BUBBLE & SPIN NO 2 | CW | N | - | - | LC | 812310 | - | 400 | GR | 179 | - | N | N | N | -<br>046 | A | 01 | 26-4478 | KESSLER PAWN | HG | R | HG-01733 | - | LC | 522299 | V | H | EM | 5 | - | N | N | Y | -<br>047 | A | 01 | 26-4481 | SWITCHYARD COFFEE | MP | R | MP-02871 | - | LC | 311920 | R | 12 | GR | 301 | - | N | Y | Y | -<br>047 | A | 02 | 26-4481 | SWITCHYARD COFFEE | MP | R | MP-02871 | - | LC | 311920 | R | 21 | SE | 14 | - | N | Y | Y | -<br>048 | A | 01 | 26-4483 | BRANDT REALTY | OT | N | - | - | IN | 531210 | - | 4 | VH | 1 | P | N | N | N | -<br>049 | A | 01 | 26-4484 | CARERIDE | OT | R | OT-00342 | - | LC | 485991 | R | 3 | HC | 7 | - | N | Y | N | -<br>050 | A | 01 | 26-4485 | SENTRYLINE | CW | R | CW-00768 | - | LC | 561621 | R | 400 | GR | 510 | - | N | Y | N | -<br>051 | A | 01 | 26-4486 | TWICE AROUND | HG | N | - | - | LC | 459510 | - | A | SF | 12 | - | N | N | Y | -<br>052 | A | 01 | 26-4487 | GENTLE HANDS | MP | R | MP-02988 | - | LC | 624120 | R | 99 | EM | 18 | - | N | Y | N | -<br>053 | A | 01 | 26-4489 | SCREENDOC | HG | R | HG-02215 | - | LC | 811210 | V | E | EM | 4 | - | N | N | Y | -<br>054 | A | 01 | 26-4490 | NORTHWIND HEATING & COOLING | CW | R | CW-00744 | - | LC | 238220 | S | 500 | FL | 1 | - | N | Y | Y | -<br>055 | A | 01 | 26-4491 | OVERLAND CLEANERS - OLD BRIDGE | MP | R | MP-01877 | - | CO | 812320 | S | 99 | EM | 3 | - | N | Y | N | -<br>056 | A | 01 | 26-4494 | - | - | X | - | - | - | - | - | - | - | - | - | - | - | - | NJ<br>057 | A | 01 | 26-4496 | CLEARVIEW FAMILY EYE CARE | MP | N | - | - | IN | 621320 | - | 61 | EM | 5 | P | N | N | Y | -<br>057 | A | 02 | 26-4496 | CLEARVIEW FAMILY EYE CARE | MP | N | - | - | IN | 621320 | - | 11 | GR | 194 | - | N | N | Y | -<br>058 | A | 01 | 26-4497 | LITTLE OAKS | OT | R | OT-00305 | - | LC | 624410 | S | 7 | CP | 38 | - | N | Y | N | -<br>059 | A | 01 | 26-4498 | PETALS ON VERNEUIL | CW | N | - | HG-01998 | LC | 459310 | - | 100 | GR | 132 | - | N | N | Y | -<br>060 | A | 01 | 26-4500 | PELL STREET AUTO | CW | R | CW-00702 | - | LC | 441120 | S | 700 | GR | 1208 | - | N | N | Y | -<br>061 | A | 01 | 26-4503 | INKWELL TEES | MP | N | - | - | LC | 323113 | - | 12 | GR | 157 | - | N | N | Y | -<br>062 | A | 01 | 26-4504 | HADDAD CHIROPRACTIC | HG | R | HG-01810 | - | IN | 621310 | S | H | EM | 3 | P | N | N | N | -<br>063 | A | 01 | 26-4507 | GOLDEN PETAL NAILS | MP | S | - | MP-02902 | LC | 812113 | - | 31 | ST | 10 | - | N | Y | Y | -<br>064 | A | 01 | 26-4510 | TWIN SPIRES ROOFING | OT | N | - | - | LC | 238160 | - | 4 | VH | 3 | - | N | Y | N | -<br>065 | A | 01 | 26-4511 | MESA ROJA CANTINA | CW | C | CW-00726 | - | LC | 722511 | S | 300 | GR | 684 | - | N | Y | Y | -<br>066 | A | 01 | 26-4514 | CRANE & CUE | CW | N | - | - | LC | 713990 | - | 400 | GR | 187 | - | N | N | N | -<br>067 | A | 01 | 26-4515 | GOLDEN LADLE | MP | R | MP-02054 | - | CO | 722513 | S | 21 | SE | 1 | - | N | Y | Y | -<br>068 | A | 01 | 26-4516 | SMASH WAGON | OT | N | - | - | LC | 722330 | - | 4 | VH | 1 | - | N | N | Y | -<br>069 | A | 01 | 26-4517 | COMMUNITY PANTRY | MP | N | - | - | NP | 624210 | - | 99 | EM | 2 | C | N | N | N | -
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Addresses all say St. Louis and several applicants tick the wrong city. The street index splits streets by side and block. SEQ 059 Petals on Verneuil moved one block and crossed a city line, so a change of address becomes a new account. SEQ 009 Crown & Glory sits on a block annexed from January 1, 2027. City then decides class, basis and units.
- NAICS is coded for what is done at the address and by 2022 definitions that the files do not give (titles only). Seven renewals carry codes that were wrong before, hidden among nine that were only renumbered. A professional tells the two apart and reports only the first kind as errors.
- The four ordinances treat mixed businesses four ways: highest rate, principal line, every line over 10%, every class over 25%. Percentages must be taken after leaving out fuel tax, sales tax and agency money. At SEQ 028 Halls Mill Fuel & Mart and SEQ 002 Tansy Food Mart that changes the answer.
- The exemption code cites RSMo 71.620 without its text. The podiatrist has been wrongly charged and the veterinarian wrongly exempted. The physical therapist is not covered, the out-of-town broker is, and the optometrist is exempt for exams but not for eyewear.
- Legal owner decides the action code. A sole owner who forms an LLC is a new owner even with the same tax number (SEQ 063 Golden Petal Nails). A buyer of all the shares is not (SEQ 002 Tansy Food Mart), though the form says NEW OWNER.
- A city clerk emails asking that SEQ 037 Second Blessing Thrift stay exempt. The city's own ordinance excludes stores open to the public. The professional codes by the ordinance and tells the manager.
- Facts sit outside the form's typed boxes: initialed pen corrections on four forms, a machine list by email with some addresses in other cities, a later duplicate form, a withdrawal by email.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are ten hard-to-classify new businesses given the right 2022 NAICS code? | NAICS column shows all ten: SEQ 024 Hollis Pie Company place A (kitchen) 311812 and place B (counter) 445291; SEQ 036 Signal Point Wireless 517122; SEQ 042 Shade Lab 811122; SEQ 027 Penny Barrel 493110; SEQ 066 Crane & Cue 713990; SEQ 038 Ready Bench 561320; SEQ 007 Big Rig CDL Academy 611519; SEQ 010 Honest Curt Handyman 236118; SEQ 014 The Velvet Room 722410. (Hollis counts as two.) |
| c2 | 11 | Are the seven renewals that carried a wrong NAICS recoded and marked R, and no others? | NAICS and NCHG = R on: SEQ 023 Villa Rosalind 531120 to 722320; SEQ 004 Smokehouse Nine 722511 to 551114; SEQ 052 Gentle Hands 621610 to 624120; SEQ 049 CareRide 485310 to 485991; SEQ 022 Ostermann Cabinet 238350 to 337110; SEQ 050 SentryLine 238210 to 561621; SEQ 047 Switchyard Coffee 722515 to 311920. No other renewal is marked R. |
| c3 | 4 | Are the nine dropped 2017 codes converted to the right 2022 code and marked V? | NCHG = V with: SEQ 053 ScreenDoc 811210; SEQ 015 Rivertown Vending 445132; SEQ 035 Plus by Renee 458110; SEQ 028 Halls Mill Fuel & Mart 457110; SEQ 002 Tansy Food Mart 445131; SEQ 046 Kessler Pawn 522299; SEQ 037 Second Blessing Thrift 459510; SEQ 017 Delgado Tire 441340; SEQ 039 Cyprian Garden Center 444240. |
| c4 | 8 | Is the city taken from the street index where the applicant ticked the wrong one? | CITY column: SEQ 042 Shade Lab MP; SEQ 016 Askew Mobile Detail OT; SEQ 027 Penny Barrel HG; SEQ 007 Big Rig CDL Academy HG; SEQ 021 Iron Lotus CW; SEQ 009 Crown & Glory CW (block annexed January 1, 2027); SEQ 059 Petals on Verneuil CW; SEQ 024 Hollis Pie Company place A HG, place B MP. SEQ 056 Eastgate Nutrition is action X, reason NJ (unincorporated county). |
| c5 | 8 | Are the eight tricky ownership, move and reopening cases given the right action and account links? | SEQ 063 Golden Petal Nails S, PRED MP-02902 (new LLC is a new owner); SEQ 033 Precision Transmission S, PRED HG-01655 (bought the assets); SEQ 002 Tansy Food Mart R, ACCT MP-01420 (shares sold, same corporation); SEQ 065 Mesa Roja Cantina C, ACCT CW-00726; SEQ 026 Keystone Lock & Safe C, ACCT MP-02390; SEQ 059 Petals on Verneuil N, PRED HG-01998 (crossed a city line); SEQ 032 Ileana's Alterations N, PRED HG-01377 (closed account); SEQ 045 Bubble & Spin No. 2 N, PRED blank (second store). |
| c6 | 8 | Do exactly the right seven applications produce two records, and all others one? | Two records each, in these classes: SEQ 024 Hollis Pie Company (A: D; B: 11); SEQ 042 Shade Lab (32, 41); SEQ 002 Tansy Food Mart (11, 51); SEQ 057 Clearview Family Eye Care (61, 11); SEQ 047 Switchyard Coffee (12, 21); SEQ 039 Cyprian Garden Center (1, 3); SEQ 026 Keystone Lock & Safe (99, 11). Every other application has one record, including SEQ 008 Kolache Haus; SEQ 023 Villa Rosalind; SEQ 063 Golden Petal Nails; SEQ 029 Muddy Paws. 76 records in all. |
| c7 | 9 | Do seven mixed Carsonwood businesses carry the class the ordinance requires? | CLASS: SEQ 028 Halls Mill Fuel & Mart 300; SEQ 013 Halls Mill Animal Clinic 400; SEQ 017 Delgado Tire 400; SEQ 050 SentryLine 400; SEQ 036 Signal Point Wireless 400; SEQ 054 Northwind Heating & Cooling 500; SEQ 060 Pell Street Auto 700. The rule is the highest-rate class bringing in 5% or more of net receipts, except that contracting over half is 500. |
| c8 | 5 | Do eight businesses carry the ordinance class where it departs from what the NAICS code suggests? | CLASS: SEQ 004 Smokehouse Nine K; SEQ 027 Penny Barrel K; SEQ 030 Sweet Marguerite A; SEQ 008 Kolache Haus 12; SEQ 024 Hollis Pie Company place B 11; SEQ 022 Ostermann Cabinet D; SEQ 035 Plus by Renee 6; SEQ 068 Smash Wagon 4. |
| c9 | 8 | Are six adjusted gross-receipts figures right in UNITS? | UNITS, basis GR: SEQ 028 Halls Mill Fuel & Mart 2176; SEQ 002 Tansy Food Mart line 01 472; SEQ 036 Signal Point Wireless 271; SEQ 021 Iron Lotus 170; SEQ 024 Hollis Pie Company place B 94; SEQ 065 Mesa Roja Cantina 684. Workings are in the answers. |
| c10 | 5 | Are eight counts that need a correction, an outside list or a city rule right in UNITS? | UNITS: SEQ 015 Rivertown Vending 16 (only listed machines whose address is in Marlowe Park); SEQ 053 ScreenDoc 4; SEQ 052 Gentle Hands 18; SEQ 014 The Velvet Room 64; SEQ 063 Golden Petal Nails 10; SEQ 058 Little Oaks 38; SEQ 017 Delgado Tire 564; SEQ 038 Ready Bench 4. |
| c11 | 9 | Is EXEMPT right on the eleven applications where an exemption is in play? | P on: SEQ 020 Marlowe Foot & Ankle; SEQ 062 Haddad Chiropractic; SEQ 057 Clearview Family Eye Care (line 01 only, line 02 blank); SEQ 005 Kowalczyk CPA; SEQ 048 Brandt Realty. C on: SEQ 069 Community Pantry. Blank on: SEQ 013 Halls Mill Animal Clinic (office in the city); SEQ 043 Broussard Insurance (office in the village); SEQ 031 Stride PT; SEQ 034 Boateng Tax & Books; SEQ 037 Second Blessing Thrift (store open to the public). |
| c12 | 4 | Does WC follow Missouri law: five employees generally, one in construction, whole employer counted? | Y on: SEQ 010 Honest Curt Handyman (one employee, construction); SEQ 054 Northwind Heating & Cooling (four, construction); SEQ 038 Ready Bench (85 workers on its payroll); SEQ 055 Overland Cleaners - Old Bridge (14 more at the plant); SEQ 008 Kolache Haus (five counting part-timers). N on: SEQ 001 Mow & Plow (four); SEQ 025 Arteaga Painting (none); SEQ 057 Clearview Family Eye Care (four). |
| c13 | 3 | Are only two applications held, each with a question that would settle it? | Action H on only SEQ 044 Lopez Multiservicios (LIN: ask for receipts of each line separately) and SEQ 019 Frosty Peak (ADR: ask for the assigned number, or which side of the street). Even side is Carsonwood, odd side is Oakfield Terrace. |
| c14 | 7 | Does the memo give Winona every class change, exemption change and account to close, with reasons? | Names at least 10 of these 11 class changes: SEQ 008 Kolache Haus 11 to 12; SEQ 004 Smokehouse Nine B to K; SEQ 028 Halls Mill Fuel & Mart 700 to 300; SEQ 002 Tansy Food Mart adds 51; SEQ 013 Halls Mill Animal Clinic 900 to 400; SEQ 022 Ostermann Cabinet G to D; SEQ 050 SentryLine 500 to 400; SEQ 017 Delgado Tire 100 to 400; SEQ 047 Switchyard Coffee 21 to 12 plus 21; SEQ 039 Cyprian Garden Center adds 3; SEQ 026 Keystone Lock & Safe adds 11. Names all three exemption changes: SEQ 020 Marlowe Foot & Ankle gains P; SEQ 013 Halls Mill Animal Clinic loses P; SEQ 037 Second Blessing Thrift loses C, against Timothy Carroll's request. Names all three accounts to close: MP-02902, HG-01655, HG-01998. Reasons are correct. |

Fatal mistakes:

- More than five of the 69 applications are missing from the load file.
- The load file cannot be loaded: the template columns are not followed, or ten or more records carry NAICS codes that are not in naics22\_table.
- The city is taken from the box ticked on the form throughout, so licenses would be billed by the wrong cities.
- More than eight applications are put on hold, leaving the batch substantially uncoded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
