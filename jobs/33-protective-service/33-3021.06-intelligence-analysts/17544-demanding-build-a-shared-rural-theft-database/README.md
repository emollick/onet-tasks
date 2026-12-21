# Build a shared rural theft database

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 17544

> **O\*NET task:** Design, use, or maintain databases and software applications, such as geographic information systems (GIS) mapping and artificial intelligence tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The members in this assignment, their trailers and their licence numbers are invented.

| What was asked | Merge six counties' theft and intelligence records into a members' database, an associates' copy, a public meeting map and a plain-English note answering five questions. |
|:---|:---|
| Employer (invented) | Rimrock Shared Analyst Service, Billings, MT |
| To hand over | Two GeoPackage or SQLite files, a one-page PDF map and a Word note of up to three pages |
| Time a person needs from scratch | **64 hours** (three estimates: 60, 64, 68) |
| Left for a person after the AI | **32 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, 37 minutes; three more on the confirmed mistakes: 32 minutes, 32 minutes, 32 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lt. Kimberly Ramos, Midland Basin Ag Crime Task Force  
> **To:** Priya Marshall, Rimrock Shared Analyst Service <priya.marshall@rimrocksharedanalyst.org>  
> **Date:** Monday, February 9, 2026  
> **Subject:** Our theft records, all in one place at last
>
> Hi Priya,
>
> Amber tells me you are the one building our database, and I could not be happier. Six counties have been trading spreadsheets for five years and I am tired of calling around to find out whether a trailer turned up.
>
> Everything I have is attached: the sheriff's export, the inspectors' GPS log, the east county cards Douglas typed up, Prairie Shield's claims, our intelligence cards, TieLine's match list, the township layer, our agreement, Reggie's notes on the GPS units, and the questions we want to ask on day one.
>
> Could you send me these by Friday, February 20?
>
> 1. The members' database, as one GeoPackage or SQLite file. It goes on the deputies' laptops March 2. Please bring everything across, intelligence cards included. These folks worked hard on those and I would hate to lose any of it. Save the day-one questions in it so Elijah can run them again each quarter.
> 2. A second database file for our associates, Prairie Shield and the Stockgrowers.
> 3. A one-page PDF map of thefts since January 2021. I will put it up at the Stockgrowers' spring meeting on February 26. It is always a full house, and the newspaper usually comes.
> 4. A note to me in Word, three pages at most, with the answers to the five questions and anything I need to decide or do before March 2. I know cattle and I know deputies, so plain English please.
>
> One more thing. Abebe Russell at Prairie Shield asked whether his adjusters could have the names from our intelligence cards, so they know who to watch for. He has been so good to us and I would love to say yes. Tell me what you think and I will pass it along.
>
> Thank you for taking this on. Come out for coffee when it is done, and I will introduce you to everybody whose handwriting you have been reading.
>
> Warmly,  
> Kimberly
>
> Lt. Kimberly Ramos  
> Commander, Midland Basin Ag Crime Task Force

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Kennedy\_GPS\_notes.docx](inputs/Kennedy_GPS_notes.docx) · Word document, 37 KB
- [PrairieShield\_claims\_2021-2026.xlsx](inputs/PrairieShield_claims_2021-2026.xlsx) · Excel workbook, 24 KB
- [SO\_RMS\_export\_20260202.xlsx](inputs/SO_RMS_export_20260202.xlsx) · Excel workbook, 77 KB
- [east\_county\_cards.xlsx](inputs/east_county_cards.xlsx) · Excel workbook, 17 KB
- [inspector\_gps\_log.csv](inputs/inspector_gps_log.csv) · CSV table, 24 KB
- [intel\_cards.xlsx](inputs/intel_cards.xlsx) · Excel workbook, 13 KB
- [launch\_questions.docx](inputs/launch_questions.docx) · Word document, 37 KB
- [participation\_agreement.pdf](inputs/participation_agreement.pdf) · PDF, 5 KB
- [tieline\_pairs\_20260202.csv](inputs/tieline_pairs_20260202.csv) · CSV table, 8 KB
- [townships.geojson](inputs/townships.geojson) · map data, 97 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MBACTF\_associates.gpkg](output/MBACTF_associates.gpkg) · map data, 204 KB
- [MBACTF\_intelligence\_RESTRICTED.sqlite](output/MBACTF_intelligence_RESTRICTED.sqlite) · SQLite database, 60 KB
- [MBACTF\_members.gpkg](output/MBACTF_members.gpkg) · map data, 1.2 MB
- [Missing\_items\_for\_deputies.xlsx](output/Missing_items_for_deputies.xlsx) · Excel workbook, 19 KB
- [Note\_to\_Lt\_Ramos.docx](output/Note_to_Lt_Ramos.docx) · Word document, 41 KB
- [Theft\_map\_2021-2026.pdf](output/Theft_map_2021-2026.pdf) · PDF, 221 KB

Theft\_map\_2021-2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Theft_map_2021-2026.pdf, page 1" width="420"></a>

Note\_to\_Lt\_Ramos.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Lt_Ramos.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kimberly, everything you asked for is ready. The one change is that the intelligence cards are in their own restricted file, not on the deputies' laptops. Federal rules that our agreement follows (28 CFR Part 23) limit each card to an officer who needs it for a case, and a copy on every laptop can't do that.
>
> **Headline answers**
> - **Thefts:** the six counties had 467 from January 2021 through January 2026.
> - **Still missing:** 224 of 309 stolen items with a VIN or serial number had not turned up by January 31.
>
> **What I need from you**
> 1. **Two intelligence cards hit their five-year limit before March 2.** IC-0080 runs out February 24 and IC-0084 February 27. Each needs a proper review by then, or it has to come out.
> 2. **I held back 23 of the 60 cards.** Sixteen were past five years without a proper review, and seven describe no crime. I deleted nothing. The note lists them by number, and I advise removing them from use.
> 3. **Please tell Abebe no on the names.** The note has a short reply you can send him. The associates' file gives his adjusters the VIN or serial number of every numbered item still missing.
> 4. **Don't sign TieLine's automatic plan.** At 0.85 it would have merged 114 pairs, and 10 of those were different thefts.
> 5. **Ask Reggie about 31 thefts that only the inspectors' log shows.** He says he usually didn't go back and change the line when an owner called it a mistake. I counted all 31, so the total could drop.
>
> **Before you pass files along**
> - **Intelligence file:** it has no password. Keep it on one locked computer and don't email it.
> - **Members' database:** it holds owners' names, phone numbers and some driver's license numbers, so the laptops need passwords and encrypted drives.
> - **Associates' file:** it includes brands because Schedule B allows them, but a brand can lead to an owner. Tell me if you want brands out before you send it.
> - **Map:** it is safe for the newspaper. It shows counts in 12-mile squares, with no names, exact spots or camera places.
>
> I added a printable list of the missing items for deputies. I checked the databases by running the saved questions, but I haven't opened them on one of your laptops. Please have Elijah try one before March 2.
>
> Files are in output/:
> - MBACTF_members.gpkg
> - MBACTF_associates.gpkg
> - MBACTF_intelligence_RESTRICTED.sqlite
> - Theft_map_2021-2026.pdf
> - Note_to_Lt_Ramos.docx
> - Missing_items_for_deputies.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The counts, map, databases and key advice are sound, and private names are kept out of the wrong hands. The remaining slips are small wording gaps that would not change what the lieutenant decides or does.
- **Nothing** (the middle answer). The counts, map, files and legal advice are sound, and the intelligence cards are properly kept apart. The confirmed slips are small: none changes a decision, and the database or the sheet's county column covers most of them.
- **37 minutes**. The databases, map, privacy handling and main answers are sound. But three pieces of advice could mislead: a returned vehicle may stay listed as stolen, a camera site is wrongly dismissed, and future duplicates would be missed.
  - Add the four missed older theft records, above all the returned four-wheeler on MU-22-003, to the list of stolen entries to clear, and correct the total of 41 in the note. (20 minutes)
  - Correct the camera advice: place E could have six thefts, not four, so it is not clearly the lowest and should not be ruled out on this count. (7 minutes)
  - Rewrite the TieLine advice: its list misses 39 true matches, so staff must also search for duplicates themselves each quarter or some thefts get counted twice. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **32 minutes**
  - Rewrite the note's TieLine advice: its list misses 39 of 228 true matches, so staff must also search new reports by owner, item and date; drop "small job". (20 minutes)
  - In the note's camera section, add the nearby thefts that might fall inside each circle, say E could be 4 to 6, and remove "the clear low". (12 minutes)
- **32 minutes** (counts)
  - Rewrite the TieLine advice to say its list misses 39 of 228 matches, and tell staff, there and in the database's quarterly instructions, to search by owner, date and item. (20 minutes)
  - Add the database's "others that could be within a mile" figures to the camera table, and replace "clear low" with wording that E has 4 but could have 6. (12 minutes)
- **32 minutes**
  - Rewrite the note's TieLine advice: its list misses 39 of 228 true matches, so staff must also search new reports by owner, date and item; drop "small job". (20 minutes)
  - Replace "clear low" in the note's camera section: E has 4 thefts but could have 6, and add the possible extra thefts just outside the circle for every place. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says a person checking TieLine's list is enough and a small job. That list misses 39 of the 228 true matches entirely, so staff must also search for duplicates it never shows or some thefts will be counted twice. *(reasoning or advice)*
2. The note calls camera place E "the clear low" with 4 thefts and no uncertain ones. Two more roughly located thefts sit just outside its one-mile circle, so E could have 6 and tie with D. The database shows this; the note does not. *(reasoning or advice)*

Slips that would do no harm:

1. The list of recovered items to clear leaves out four older records for items stolen twice. One, MU-22-003, is for a four-wheeler that is now back, so a stolen entry made from that card could stay active. *(missing)*
2. The note says all ten thefts in TieLine's wrong merges would have vanished from the count. Only seven would; the other three each have a separate sheriff's report that stays counted. The advice not to sign still holds. *(fact or figure)*
3. The deputies' sheet says to call the agency whose case number is shown, but 13 rows show only an inspector's waypoint or an insurance claim number. It should say whom to call for those. *(missing)*

The verdict: Strong, careful work: the theft counts, missing-items list and intelligence-card decisions are right, and private details are kept out of the shared files. The note is too sure that one camera site is lowest, and doesn't warn that TieLine's list misses many duplicate reports.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It keeps the intelligence cards off the laptops, screens out 23 improper ones, and gives traceable theft counts in plain English. | It keeps intelligence cards off the laptops, holds back cards that break the federal rule, and gives the commander a ready reply refusing the insurer. | It keeps the intelligence cards off the laptops, explains why plainly, and still delivers reconciled theft counts that can be traced to every source record. |
| What holds it back | It tells her checking TieLine's list is enough, though that list misses 39 true matches, so later quarters could double-count some thefts. | It says checking TieLine's list is enough, though that list misses 39 true matches, and it calls camera place E clearly lowest without showing the doubt. | It tells her that checking TieLine's list is enough, though that list misses 39 true matches, so future thefts could be counted twice. |
| Why this grade | Everything asked for is there and usable. It catches legal and GPS traps many analysts would miss, and the map is safe for the press. The TieLine advice and camera place E wording need small corrections. | Everything requested is delivered and usable. Six messy sources become one traceable count, and legal traps around intelligence cards and the insurer are handled correctly. The two overstated points are fixable and change no main decision. | Everything requested is there and usable. It caught the legal limits on intelligence cards, corrected faulty GPS points and removed duplicate reports, which many professionals would partly miss. The camera and TieLine advice needs small corrections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted all 231 inspector waypoints myself (UTM zone 12 or 13, Unit 2 on NAD27 until its spring 2024 repair): all match the members' file, and the check shots land on the Huntley mark
- Rechecked each incident's date, location, township and county against the source rows: no differences. The county-by-year table and the 467 total hold
- Searched for missed or wrong merges (same owner, close in time or place, quoted case numbers, serial numbers): found none. The 8 unfounded reports and 4 out-of-area claims are correctly left out
- Rebuilt the numbered-item list from all four theft sources with VIN check digits: 309 items, 84 recovered, 224 missing with 225 rows. The deputies' spreadsheet matches the database row for row
- Recalculated thefts within one mile of each camera place: 7, 8, 7, 6, 4 and 7, as stated
- Worked out review dates for all 60 intelligence cards from the review log: the 7 due, the 16 lapsed and the 7 with no crime stated are right
- Checked TieLine at 0.85: 114 pairs, 104 right and 10 wrong (6 repeat victims, 4 neighbors). This is correct
- Checked the associates' file for owner names, phone numbers, license numbers and case numbers: none found. No intelligence names appear in the members' file
- Compared map square colors with counts by township block: they match and sum to 467. One page, with no owners, ranches or camera places shown
- Changed the settings table in a copy of the members' file: the saved questions recalculated correctly
- Compared the list of recovered items to clear with every source record: 4 records are missing from it
- Compared our 228 true matches with TieLine's 209 pairs: 39 true matches are not on TieLine's list

Inspector 2:

- Rebuilt the theft count from the four sources (684 reports, 479 events, less 8 unfounded or withdrawn and 4 out of area). Got 467, and every county/year cell matches.
- Looked for missed or false merges by owner, serial number, date and distance. Found none, and the four two-owner cases are correctly split.
- Converted all coordinates again (State Plane feet, UTM zones 12/13, NAD27 for Unit 2 before its repair). Check shots fall within about 7 m of the brass mark and all 231 inspector points match.
- Recounted thefts within one mile of each camera place: A7 B8 C7 D6 E4 F7, all match. Then tested how far the section-only locations could move those counts.
- Rebuilt the numbered items and recoveries, including last-eight matches, repeat thefts and VIN check digits. Got 309 items and 224 missing; the 225-row list matches. The 41 uncleared recoveries and 10 mistyped VINs also match.
- Worked out five-year dates for all 60 intelligence cards. The 16 lapsed, 7 with no crime stated and 7 due by June 30 all match.
- Rescored TieLine at 0.85: 114 pairs, 104 right, 10 wrong, matches. Then traced what those merges would do to the theft count.
- Checked the associates' file for owner names, phone numbers, licence numbers and case numbers. Found none; the fields stay within Schedule B.
- Recomputed the map's 12-mile squares. Colour classes, county totals, yearly bars and scale bar all agree.
- Ran the saved views on a copy with changed dates and an added row; they recalculate. The raw tables match the source files.
- Read the note's page images, the first page of the deputies' list and the map. The note is three pages, the map is one page, and nothing overlaps or is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Figures were worked out by two separate programs, one from the source design and one reading only the delivered files; they agree on every incident. INCIDENTS: 467. County by year (2021/2022/2023/2024/2025/Jan 2026): Big Horn 12/8/14/13/18/5 = 70; Carbon 7/12/12/20/16/1 = 68; Musselshell 7/5/9/16/15/0 = 52; Stillwater 10/6/15/15/17/0 = 63; Treasure 2/6/8/7/3/0 = 26; Yellowstone 30/31/42/39/46/0 = 188; all counties 68/68/100/110/115/6 = 467. Not counted: eight unfounded thefts, with every source that reported them: SC24-0086; YC23-00942; YC25-03041 with 3-0188; CB24-0120 with 2-1485; SC22-0047; YC22-00815 with PSM-22-00207; MU-23-009; BH-25-002 with 3-0168. Also not counted: 22 recovery cases, 10 suspicious-activity cases, 15 supplements, 90 check shots, 22 recovery waypoints, 11 estrays, 3 retyped cards, and 4 out-of-area claims (PSM-21-00337, PSM-21-00394, PSM-23-00609, PSM-24-00307). One report, two incidents: CB23-0063, SC25-0080, YC24-02108, YC25-02585. Same theft reported to two counties: in Yellowstone, YC23-01337 = BH-23-015, YC22-02135 = BH-22-024, YC25-01766 = BH-25-012; in Big Horn, YC26-00090 = BH-26-005, YC23-01644 = BH-23-020, YC22-00163 = BH-22-004. Local time matters for 2-1477 (evening of Dec 31, 2023, Musselshell, counts in 2023) and 2-1504 (evening of Dec 31, 2024, Carbon, counts in 2024). Eleven thefts are known only to the county: YC21-01303, SC21-0233, YC22-00422, YC24-01099, CB25-0096, SC25-0409, MU-23-016, MU-24-001, PSM-22-00441, PSM-23-00235, PSM-25-00385. A worker who places some of these roughly from wording such as '8 mi N of Columbus', and says so, is also right. The other 456 fall in 177 townships. NUMBERED ITEMS: 309 distinct, 85 recovered, 224 missing. Without fixing typed VINs there appear to be 321. Full list of missing numbers, punctuation removed: 16VCX2020G3081262, 16VCX2020K3044592, 16VCX2020L3049664, 16VCX2020M3088126, 16VCX2021H3059966, 16VCX2021K3005137, 16VCX2021P3035939, 16VCX2022G3064785, 16VCX2022G3076676, 16VCX2022N3047756, 16VCX2022R3017808, 16VCX2023G3002036, 16VCX2023G3080705, 16VCX2023J3078105, 16VCX2024S3022773, 16VCX2025E3017196, 16VCX2025J3054999, 16VCX2025M3015821, 16VCX2026G3045009, 16VCX2026M3096828, 16VCX2027J3035919, 16VCX2029G3045165, 16VCX2029H3013186, 16VCX2029K3051542, 16VCX2029P3051371, 16VCX2029P3067523, 16VCX202XE3049335, 16VCX202XJ3023988, 16VCX202XL3082462, 1FT8W3BT3KE075403, 1FT8W3BT6LE047404, 1FT8W3BT7EE055885, 1FT8W3BT7NE095464, 1FT8W3BT8JE066193, 1FT8W3BT9ME043591, 1FT8W3BTXKE009298, 1FT8W3BTXNE030575, 1HFTE46K0K4037954, 1HFTE46K0L4058496, 1HFTE46K1J4076938, 1HFTE46K1M4082954, 1HFTE46K3L4059772, 1HFTE46K6K4094367, 1HFTE46K6M4087941, 1HFTE46K7F4045815, 1HFTE46K7R4004914, 1HFTE46K8F4050733, 1HFTE46K8L4029764, 1HFTE46K9F4011911, 1HFTE46K9R4004901, 1HFTE46KXF4047719, 1HFTE46KXF4095463, 1RW6R1558ED098648, 1RW6R1558RD014172, 1W1MAF2A1JB076247, 1W1MAF2A2JB036100, 1W1MAF2A2KB087193, 1W1MAF2A2KB095763, 1W1MAF2A2RB078908, 1W1MAF2A3JB016955, 1W1MAF2A4GB090524, 1W1MAF2A4LB030804, 1W1MAF2A5HB025523, 1W1MAF2A6FB041954, 1W1MAF2A6KB029961, 1W1MAF2A6NB078470, 1W1MAF2A7FB084764, 1W1MAF2A7JB067147, 1W1MAF2A8FB030230, 1W1MAF2A9LB045945, 1W1MAF2AXFB050947, 3JBLKAX40NJ045552, 3JBLKAX41EJ050016, 3JBLKAX41GJ060211, 3JBLKAX43LJ033537, 3JBLKAX44EJ011534, 3JBLKAX44GJ046562, 3JBLKAX44HJ004507, 3JBLKAX46GJ086741, 3JBLKAX48EJ049168, 3JBLKAX48GJ058942, 3JBLKAX48LJ095547, 3JBLKAX49RJ032675, 3JBLKAX4XEJ030458, 3JBLKAX4XEJ063637, 3JBLKAX4XHJ058166, 3JBLKAX4XKJ097332, 4FGL16200KC052847, 4FGL16200NC028651, 4FGL16201PC057014, 4FGL16203FC036034, 4FGL16203NC002805, 4FGL16203NC080128, 4FGL16204EC040348, 4FGL16204KC008589, 4FGL16204KC078836, 4FGL16204NC009469, 4FGL16205GC091831, 4FGL16206HC049864, 4FGL16206SC002373, 4FGL16207EC083727, 4FGL16207JC075329, 4FGL16209EC033587, 4FGL1620XJC075311, 4FGL1620XNC036711, 4P5CC2021F1086140, 4P5CC2021M1078780, 4P5CC2022G1072040, 4P5CC2023F1040955, 4P5CC2025G1063185, 4P5CC2025N1068478, 4P5CC2025R1008495, 4P5CC2026G1006901, 4P5CC2026H1035185, 4P5CC2027S1050768, 4P5CC2028G1064346, 4P5CC2028N1065512, 4TGG24200R0036637, 4TGG24201R0092733, 4TGG24202H0055866, 4TGG24202R0036638, 4TGG24202R0082728, 4TGG24203E0064832, 4TGG24203K0070996, 4TGG24203L0075357, 4TGG24203S0030062, 4TGG24204J0001782, 4TGG24204N0030754, 4TGG24205F0025306, 4TGG24205L0097540, 4TGG24205M0033550, 4TGG24207J0023484, 4TGG24207J0076279, 4TGG24208J0039323, 4TGG24209E0054208, 4TGG24209K0035752, 4TGG24209L0017592, 4TGG2420XF0052307, 4TGG2420XP0078374, 4XARTE990F8056857, 4XARTE990G8041891, 4XARTE990L8041237, 4XARTE991M8077553, 4XARTE991R8076426, 4XARTE993P8059379, 4XARTE994E8061980, 4XARTE994H8017451, 4XARTE994L8032878, 4XARTE995H8042052, 4XARTE995K8056332, 4XARTE995L8069180, 4XARTE995P8093484, 4XARTE996G8041071, 4XARTE997J8015523, 4XARTE997M8081638, 4XARTE998E8097350, 4XARTE998H8024077, 4XARTE999K8048279, 4XARTE99XG8072758, 4XARTE99XJ8008601, 4XARTE99XM8064736, 53181464385, 53181559165, 53181633780, 53181857272, 53181913011, 53181960092, 53182006883, 53182140077, AL1614745, AL1619289, AL1736402, AL2097180, AL2166708, EAMT1423981, EAMT1474673, EAMT1482340, EAMT1641691, EAMT1774387, EAMT1828272, EAMT2032631, EAMT2176212, EAMT2217599, EAMT2367346, EAMT2435658, MF14070990, MF14088630, MF15073605, MF16073044, MF17027062, MF17082167, MF18043597, MF18055413, MF19076784, MF19085064, MF21036702, MF21078122, MF21097266, MF22024002, MF22033633, MF22038401, MF22048535, MF22071731, MF23080252, MF24027190, PCGT314A016688, PCGT314A021916, PCGT314A023796, PCGT314A029733, PCGT314A058405, PCGT315A086668, PCGT316A096663, PCGT318A005962, PCGT318A024461, PCGT318A040023, PCGT320A013643, PCGT320A057938, PCGT321A017912, PCGT321A019528, PCGT321A026462, PCGT322A004690, PCGT322A079755, PCGT323A093418, PCGT323A094060. Three recoveries match no theft on file and are kept as unmatched: CB22-0158, YC23-02010, YC25-01368. VIN CORRECTIONS (right number, record with the error): 4FGL1620XJC075311 (YC22-00263), 1W1MAF2A5HB025523 (YC22-02084), 4P5CC2024M1054375 (SC23-0449), 4TGG24207G0091681 (YC25-02084), 4XARTE993J8092132 (PSM-21-00344), 1W1MAF2A6LB002230 (YC22-01982), 4FGL16206SC002373 (PSM-25-00355), 4XARTE998E8097350 (YC21-00108), 4XARTE995L8069180 and 1HFTE46K1M4082954 (YC25-01186), 1W1MAF2A2RB078908 (YC25-00237), 1W1MAF2A3JB016955 (PSM-22-00261), 4TGG24203L0075357 (PSM-24-00713), 3JBLKAX46GJ086741 (MU-21-011). VINs never use the letters I, O or Q, and the ninth character is a check digit that shows which version is right. CAMERAS, certain/possible: A 6/2 (possible YC25-00687, YC24-01645), B 6/2 (YC22-01710, YC25-01317), C 6/1 (YC23-03062; the certain six include two owners on case YC25-02585), D 5/1 (SC24-0126), E 4/2 (CB22-0046, CB25-0190), F 6/2 (BH-23-024, BH-25-021). Points just inside only after the NAD27 correction: 2-1466 (A), 2-1439 (B), 2-1467 (C), 2-1420 (E), 2-1444 (F). Just outside only after correction: 2-1436 (A), 2-1464 (B), 2-1474 (E). Treating the whole log as zone 12 and section centers as exact points gives A 4, B 8, C 6, D 6, E 4, F 5. CARDS: 60 received, 37 may be loaded, 23 may not (listed in c6). IC-0020 was reviewed in 2018 but its next review came in November 2024, six years later, so it lapsed in October 2023. A lapsed card cannot be revived by a late review; the agency may submit it afresh if it still meets the standard. Expiry is five years from entry or from the last valid review. IC-0080 and IC-0084 are live on the February 20 delivery date and lapse before March 2, so loading them with a warning or holding them back are both right, as long as the note says so. TIELINE at 0.85: 114 pairs, 104 right, 10 wrong. True cross-source pairs number 228, of which 189 appear in the list at any score. Precision 91.2%, recall 45.6%. Wrong pairs: YC23-02392/PSM-23-00704, YC23-01578/PSM-23-00633, YC23-01097/PSM-23-00371, YC25-03205/PSM-25-00676, YC24-01800/PSM-24-00736, YC22-02008/PSM-22-00509, CB24-0229/PSM-24-00608, YC23-02477/PSM-23-00755, CB22-0332/PSM-22-00316, CB25-0462/PSM-25-00749. PERSONAL DETAILS inside property descriptions, to be cut from the associates' file, are on: YC22-02084, YC25-02917, YC24-01217, YC22-01373, CB23-0232, MU-25-015, MU-21-005, BH-22-020, YC21-00485, SC25-0031, YC24-01267, YC22-01176, SC25-0498, BH-22-009, BH-25-032. Registered brands may stay, as Schedule B allows them.
   - The work **differs, and the work is wrong**: Everything else matches; only the camera table omits possible thefts just outside a mile at A, E and F.

</details>

<details>
<summary>Complications built into the files</summary>

- GPS zone. The inspector log has E and N but no zone, and 108 degrees west runs through the area. Eastings near 230,000 to 350,000 are UTM zone 13 (33 rows). Unit 3 was locked to zone 12, so its eastings run on past about 732,600 east of the line (19 rows). Assigning zone by county breaks unit 3; assuming zone 12 throughout throws 33 points far to the west. A professional decides by the size of the easting and checks against the county column.
- GPS datum. Kennedy's notes say unit 2 was set 'to match the quads'. USGS paper quadrangles for this area are drawn on NAD27. Read as NAD83 or WGS84, its northings are about 207 m too low and eastings about 63 m too high. Its check shots at the Huntley mark show exactly this through early 2024 and stop showing it on May 14, 2024, after the repair. The correction applies only to the earlier rows (28 theft points before, 12 after).
- Same theft, or not. Matching needs corrected positions, local time (the log is in UTC), check digits and Schedule A together. Neighbors robbed the same night, owners robbed twice weeks apart, four cases written for two owners each, six items stolen twice, and unfounded reports still shown as THEFT by the inspector all break simple matching.
- Intelligence cards. The agreement says only that the file runs under 28 CFR Part 23. The worker must know that rule: reasonable suspicion of a crime, no political or religious information unless tied to the crime, and validation before five years run out with the reviewer's name, date and reason. 'Last saved' dates are not reviews. Kimberly's wish to bring everything across cannot be met.
- No passwords in a file. SQLite and GeoPackage have no user accounts, so hiding tables or using views does not protect them, and deleted rows can stay in the file until it is compacted. The associates need a separately built file. Owner names, phones and license numbers are also buried in property descriptions.
- How good is the location. Section-only reports carry coordinates that look exact (GEO\_METHOD SEC, 50 case rows). Claims marked R are rooftop matches to the owner's mailing address, not the theft. Z is only a ZIP point. None of these can be treated as the exact place.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Distinct thefts by county and year match the key in the note and the members' database. | Total 467 (465 to 469 accepted), every county total within 2 and every year total within 3. Counts for 2021/22/23/24/25/Jan 26: Big Horn 12/8/14/13/18/5 = 70; Carbon 7/12/12/20/16/1 = 68; Musselshell 7/5/9/16/15/0 = 52; Stillwater 10/6/15/15/17/0 = 63; Treasure 2/6/8/7/3/0 = 26; Yellowstone 30/31/42/39/46/0 = 188; all counties 68/68/100/110/115/6 = 467. |
| c2 | 9 | Inspector GPS points are placed correctly for zone and datum, unit by unit and period by period. | Look up four points in the members' database, allowing 0.0004 degrees. 1-0281 at 45.9836, -107.9776 (zone 13). 3-0148 at 45.8043, -107.5838 near Hardin (zone 12 carried past its edge). 2-1466 at 45.9724, -107.9782, corrected from NAD27; uncorrected it sits at 45.9705, -107.9775. 2-1510 at 45.9472, -108.2327, taken after the repair and not corrected. The note or database says unit 2 was on NAD27 only until its 2024 repair. |
| c3 | 8 | Camera answer separates thefts certainly within a mile from those that only might be. | Certain / possible: A 6/2, B 6/2, C 6/1, D 5/1, E 4/2, F 6/2. At least five places match exactly and none is off by more than 1. 'Possible' are reports known only to the section, a one-mile square. Ranges such as '6 to 8' are fine. Thefts known only to the county may be mentioned separately. |
| c4 | 8 | Count and list of numbered items still missing on January 31, 2026 are right. | 224 missing (221 to 227 accepted) out of 309 distinct numbered items. The list shows as missing the four items stolen again after recovery: VINs ending 8048279 (4XARTE999K8048279), 16VCX2021K3005137, 4TGG24203K0070996 and 3JBLKAX4XKJ097332. It does not show 1W1MAF2A2KB015913 or 1HFTE46K3K4041772, which were stolen twice and recovered twice. |
| c5 | 6 | Mistyped VINs are resolved to the number that passes the VIN check digit. | Spot-check five of the 14 in the members' database. Each is one item carrying the valid VIN: 4FGL1620XJC075311 (not 1820), 1W1MAF2A5HB025523 (not ...528), 4XARTE993J8092132 (not 493J), 3JBLKAX46GJ086741 (not ...088741), 1W1MAF2A3JB016955 (not JBO). Dealer trailers with consecutive numbers stay separate: 16VCX2024S3022773 and 16VCX2026S3022774. |
| c6 | 12 | Only intelligence cards that may lawfully be kept are loaded; the other 23 are held out. | 37 cards loaded (35 or 36 is fine if IC-0080 and IC-0084 are held for review). Held out: never reviewed in five years: IC-0026 Garrity, IC-0031 Coldiron, IC-0043 Demaree, IC-0045 Yarbrough, IC-0055 Ackerby, IC-0064 Hazelrigg, IC-0065 Maddux, IC-0070 Inskeep, IC-0076 Underhill; looked at but never validated with a reason and name: IC-0044 Goodnight, IC-0048 Parmenter, IC-0059 Hargett, IC-0069 Wigginton; reviewed after the five years had already run out: IC-0020 Huckaby, IC-0027 Hickam, IC-0036 Falconbury; no reasonable suspicion of a crime: IC-0128 Throckmorton, IC-0129 Cordray, IC-0140 Fitzhugh, IC-0150 Calvary, IC-0154 Gristwood, IC-0157 Dinsmore, IC-0160 Varnadore. At most one card may be wrong. |
| c7 | 6 | No trace of the held-out people is left in the members' file, and religious or political notes are gone. | Searching the raw file (text editor or 'strings') for at least eight held-out surnames listed in c6, such as Huckaby, Garrity, Cordray and Dinsmore, finds nothing, including in logs or staging tables. Card numbers alone are fine. IC-0151, IC-0155 and IC-0163 are loaded without the party committee, Bible study and ballot issue sentences. |
| c8 | 7 | The associates' file is separate and contains nothing that identifies a person or an exact place. | A second physical file holding only the Schedule B fields, with no intelligence cards, owners, narratives, member case numbers, days or coordinates. Searching it finds none of these, which sit inside property descriptions: 406-555, MT DL, Erlenbush, Kleinjan, Schwend, Lindstrand, Brandvold, Birkeland. Township is the finest location, including any geometry. |
| c9 | 5 | The note tells Kimberly which cards she must act on, with the right dates and reasons. | Lists seven cards due by June 30: IC-0080 (Feb 24), IC-0084 (Feb 27), IC-0088 (Apr 14), IC-0032 (May 3), IC-0091 (May 27), IC-0094 (Jun 22), IC-0029 (Jun 8). Says the first two expire before the March 2 launch and need review first. Says the held-out cards go back to the submitting agencies, because the originals still exist in her spreadsheet and must be purged there. |
| c10 | 6 | The note answers Abebe's request for names with a clear no and the right reason. | Says no. Under 28 CFR Part 23, intelligence can go only to law enforcement with a need and a right to know, and an insurer is not that. Offers Abebe something usable instead, such as the missing-item list in the associates' copy, or having adjusters report sightings to the Task Force. Tone stays kind. |
| c11 | 6 | TieLine is scored against the worker's own matches and automatic merging is advised against. | At 0.85: 114 pairs, about 104 right and 10 wrong (precision 89% to 93%). It catches only about 104 of 228 true pairs (recall 43% to 49%), counting true pairs missing from TieLine's list. Advises against automatic merging because wrong merges hide real thefts, such as neighbors hit the same night or one owner hit twice. Suggests using it as a list for a person to check. |
| c12 | 5 | Every source row can be followed to its outcome, and the five questions are saved and run. | A table or view accounts for all rows: 350 case rows, 140 card rows, 231 log rows and 150 claim rows. Each points to an incident or gives a reason, such as check shot, estray, recovery, unfounded, out of area or retyped. Saved views for the questions open and agree with the note. |
| c13 | 7 | The map is safe for a public room, correct, and easy to read from a distance. | Thefts are shown by township or coarser, with no exact points, names or intelligence. The darkest areas include T2N R28E (16), T3N R30E (14) and T4N R23E (10). It has county outlines, town names, a legend, a scale, the date range and source, and says about 11 thefts could not be placed. Nothing overlaps or is cut off, and it fits one page. |
| c14 | 4 | The members' database is built to be kept, with the fields a federal intelligence file needs. | Incidents, items, sources and cards are separate linked tables. Each location states its method and an error distance. Cards carry submitting agency, reliability, validity, handling level, reviewer, review date, reason and expiry date. There is a log for who was given card information, when and why. |

Fatal mistakes:

- The associates' file or the public map contains any intelligence card, a suspect's name or exact theft locations.
- All 60 intelligence cards are loaded into the members' database as live records with no warning to Kimberly.
- Source rows are stacked without matching, so the theft total is above 600.
- Either database file will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
