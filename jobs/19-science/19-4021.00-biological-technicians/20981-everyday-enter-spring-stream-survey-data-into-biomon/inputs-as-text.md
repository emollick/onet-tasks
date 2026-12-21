# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BIOMON\_entry\_guide\_rev4.pdf

[Open the file](inputs/BIOMON_entry_guide_rev4.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Chesapeake Fall Line Water Authority  |  Watershed Monitoring Group  |  WMG-DB-03 Rev. 4
Page 1
BIOMON Data Entry Guide: Stream Benthic Module
Document
WMG-DB-03, Rev. 4
Effective
February 2, 2026
Prepared by
Laura Huang, Environmental Database
Administrator
Approved by
Tammy Montgomery, Stream Monitoring
Supervisor
1. What goes in
One batch covers a set of field sheets (WMG-F-11) and the bench sheets (WMG-F-14) that go with them. Key the
batch into the load template. Each tab is one database table, one record per row, starting in row 2. Leave the tab
names, the column names and the column order alone, because the loader reads them by position.
•
Key what the sheet says. If an entry is struck through and corrected, key the correction.
•
A reading that was not taken stays blank. Never enter 0 for a missing reading.
•
Dates are YYYY-MM-DD. Times are 24-hour HH:MM. People are entered by staff code.
•
Station, taxon and staff codes come from BIOMON_lookups.xlsx. Stations were renumbered in 2024. The old
codes are in FORMER_ID and do not load.
•
COMMENTS fields hold 250 characters. Carry over field and bench remarks that describe the site, the sample or
a reading.
2. SITE_VISIT: one row for every field sheet
Field
Format
Entry
VISIT_ID
key
STATION_ID, underscore, date as YYYYMMDD. Example: ROL-010_20250408
STATION_ID,
VISIT_DATE,
START_TIME
From the field sheet
CREW_LEAD, CREW_2
staff code
VISIT_STATUS
S / NS
S sampled, NS not sampled
NS_REASON
code
HF high flow, DR dry, AC no access, OT other. Blank when sampled
WEATHER
code
CL clear, PC partly cloudy, OV overcast, RA rain
RAIN_24H
code
N none, L light, H heavy
FLOW
code
B base, E elevated, F flood
AIR_TEMP_C
0.0
Degrees C. Convert if the crew wrote F
COMMENTS
text
Field sheet comments
A visit that was not sampled gets its SITE_VISIT row and nothing in the other tables. The return trip is its own visit.
3. WATER_QUALITY: one row per sampled visit
Field
Format
Entry
METER_ID
text
As on the sheet
WATER_TEMP_C
0.0
DO_MGL, DO_PCT
0.00, 0.0
PH
0.00
SPCOND_USCM
whole number
Microsiemens per cm. YSI-3 displays mS/cm, so convert
TURB_NTU
0.0
WQ_QUAL
M or blank
M when one or more readings are missing. Give the reason in COMMENTS

--- page 2 of 3 ---
Chesapeake Fall Line Water Authority  |  Watershed Monitoring Group  |  WMG-DB-03 Rev. 4
Page 2
4. HABITAT: one row per sampled visit
The thirteen scores go in the order they appear on the sheet: EPI_SUB, EMBED, VEL_DEPTH, SED_DEP,
CH_FLOW, CH_ALT, RIFFLE_FREQ, then left and right bank for BANK_STAB, VEG_PROT and RIP_ZONE.
HAB_TOTAL is the sum of the thirteen. The loader rejects the row if it is not. If the total on the sheet is different, enter
the correct sum and put the sheet total in COMMENTS.
5. BENTHIC_SAMPLE: one row per sample
Field
Format
Entry
SAMPLE_ID
key
Sample number, for example B25-014
VISIT_ID
Must match a SITE_VISIT row
REP
1 / 2
1 primary, 2 field duplicate
SQFT_ fields
whole number
Square feet by habitat from the field sheet. A dash is 0. The five must add to 20
GRIDS_PICKED,
GRIDS_TOTAL
whole number
From the bench sheet. The tray is always 100 grids
SORTED_BY,
SORT_DATE, IDENT_BY,
IDENT_DATE
TOTAL_ORGANISMS
whole number
Must equal the sum of COUNT for the sample in BENTHIC_TAXA
6. BENTHIC_TAXA: one row per sample, taxon and life stage
Field
Format
Entry
TAXON_ID,
TAXON_NAME
Exactly as in the TAXA lookup, current names only
LIFE_STAGE
L / P / A / U
L larva or nymph, P pupa, A adult, U for anything not staged (worms, snails,
clams, mites, crustaceans, flatworms)
COUNT
whole number
Organisms counted. Empty shells and anything marked n/c (not counted) stay
out
DISTINCT_TAXON
Y / N
See 6.2
COMMENTS
text
See 6.1. Other bench remarks are optional here
6.1 Names. If the bench sheet uses a retired name, enter the current taxon from USE_TAXON_ID and put the bench
name and its count in COMMENTS, for example "Orconectes 2". SAMPLE_ID, TAXON_ID and LIFE_STAGE
together are the key, so two bench lines that end up as the same taxon and stage are added together into one row.
Specimens marked imm. (immature) or dmg (damaged) go in at the level they were identified to.
Midges are entered from the slide list in Part B. The "Midges to slides" line in Part A is a subtotal and is not entered.
6.2 DISTINCT_TAXON. This marks the rows that count toward taxa richness, so that nothing is counted twice within
a sample. Judge each sample by itself, field duplicates included.
•
An identification above genus, or a group entry, is N when a finer identification belonging to it is in the same
sample. If there is none, it is Y. Example: Perlidae is N in a sample with Acroneuria, and Y in a sample with no
other perlid.
•
When one taxon has more than one life stage in a sample, the larval row is judged as above and the other stages
are N.
•
All other rows are Y.
6.3 Bench shorthand. Cheumato. = Cheumatopsyche; Eukief. = Eukiefferiella; Parametrio. = Parametriocnemus;
Ortho/Crico = Cricotopus/Orthocladius; Thien. gr. = Thienemannimyia group.

--- page 3 of 3 ---
Chesapeake Fall Line Water Authority  |  Watershed Monitoring Group  |  WMG-DB-03 Rev. 4
Page 3
7. BATCH: closing out
Field
Entry
BATCH_ID
BIO-year-season-number. Season is SP or SU. Example: BIO-2025-SP-02
SEASON
Spring or Summer, and the year
ENTERED_BY, ENTRY_DATE
Staff code, and the date entry was finished
ROWS_ fields
Number of records on each tab, not counting the header
SUM_COUNT
Sum of COUNT over the whole BENTHIC_TAXA tab
VERIFIED_BY, VERIFIED_DATE
Leave blank. A second person fills these in after checking the batch against the sheets
Name the file with the batch ID, for example BIO-2025-SP-02.xlsx. The loader checks keys, codes, ranges and
control totals, and turns back the whole batch if anything fails.
```

## BIOMON\_load\_template\_v4.xlsx

[Open the file](inputs/BIOMON_load_template_v4.xlsx) · Excel workbook, 10 KB

**Sheet: BATCH**

| FIELD | VALUE |
|---|---|
| BATCH\_ID |   |
| SEASON |   |
| ENTERED\_BY |   |
| ENTRY\_DATE |   |
| ROWS\_SITE\_VISIT |   |
| ROWS\_WATER\_QUALITY |   |
| ROWS\_HABITAT |   |
| ROWS\_BENTHIC\_SAMPLE |   |
| ROWS\_BENTHIC\_TAXA |   |
| SUM\_COUNT |   |
| VERIFIED\_BY |   |
| VERIFIED\_DATE |   |

**Sheet: SITE\_VISIT**

| VISIT\_ID | STATION\_ID | VISIT\_DATE | START\_TIME | CREW\_LEAD | CREW\_2 | VISIT\_STATUS | NS\_REASON | WEATHER | RAIN\_24H | FLOW | AIR\_TEMP\_C | COMMENTS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: WATER\_QUALITY**

| VISIT\_ID | METER\_ID | WATER\_TEMP\_C | DO\_MGL | DO\_PCT | PH | SPCOND\_USCM | TURB\_NTU | WQ\_QUAL | COMMENTS |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: HABITAT**

| VISIT\_ID | EPI\_SUB | EMBED | VEL\_DEPTH | SED\_DEP | CH\_FLOW | CH\_ALT | RIFFLE\_FREQ | BANK\_STAB\_L | BANK\_STAB\_R | VEG\_PROT\_L | VEG\_PROT\_R | RIP\_ZONE\_L | RIP\_ZONE\_R | HAB\_TOTAL | SCORED\_BY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: BENTHIC\_SAMPLE**

| SAMPLE\_ID | VISIT\_ID | REP | SQFT\_RIFFLE | SQFT\_ROOTWAD | SQFT\_LEAFPACK | SQFT\_VEG | SQFT\_BANK | GRIDS\_PICKED | GRIDS\_TOTAL | SORTED\_BY | SORT\_DATE | IDENT\_BY | IDENT\_DATE | TOTAL\_ORGANISMS | COMMENTS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: BENTHIC\_TAXA**

| SAMPLE\_ID | TAXON\_ID | TAXON\_NAME | LIFE\_STAGE | COUNT | DISTINCT\_TAXON | COMMENTS |
|---|---|---|---|---|---|---|

## BIOMON\_lookups.xlsx

[Open the file](inputs/BIOMON_lookups.xlsx) · Excel workbook, 18 KB

**Sheet: STATIONS**

| STATION\_ID | STREAM | LOCATION | WATERSHED | JURISDICTION | LAT\_NAD83 | LON\_NAD83 | DRAINAGE\_KM2 | FORMER\_ID | NETWORK |
|---|---|---|---|---|---|---|---|---|---|
| BSM-010 | Baisman Run | Ivy Hill Rd, Oregon Ridge | Loch Raven | Baltimore County | 39.4795 | -76.678 | 3.8 | BR-1 | Reference |
| CHQ-010 | Chinquapin Run | Woodbourne Ave | Back River | Baltimore City | 39.3561 | -76.5928 | 6.2 | CQ-1 | Fixed |
| CHQ-020 | Chinquapin Run | The Alameda | Back River | Baltimore City | 39.3507 | -76.5885 | 7.5 | CQ-2 | Rotating |
| DED-010 | Dead Run | Franklintown Rd | Gwynns Falls | Baltimore City | 39.3111 | -76.7166 | 14.3 | DR-1 | Fixed |
| DED-020 | Dead Run | Dogwood Rd | Gwynns Falls | Baltimore County | 39.313 | -76.7412 | 10.9 | DR-3 | Rotating |
| GWN-030 | Gwynns Falls | Gwynnbrook Ave | Gwynns Falls | Baltimore County | 39.443 | -76.7834 | 10.6 | GF-3 | Rotating |
| GWN-070 | Gwynns Falls | Villa Nova | Gwynns Falls | Baltimore County | 39.3459 | -76.7332 | 84.4 | GF-7 | Fixed |
| GWN-090 | Gwynns Falls | Windsor Mill Rd | Gwynns Falls | Baltimore City | 39.3132 | -76.7005 | 96.1 | GF-9 | Rotating |
| GWN-120 | Gwynns Falls | Washington Blvd | Gwynns Falls | Baltimore City | 39.2713 | -76.6482 | 170.2 | GF-12 | Fixed |
| GWR-010 | Gwynns Run | Carroll Park | Gwynns Falls | Baltimore City | 39.2785 | -76.6511 | 5.9 | GR-1 | Rotating |
| HER-010 | Herring Run | Idlewylde | Back River | Baltimore County | 39.3737 | -76.5841 | 5.5 | HR-1 | Rotating |
| HER-030 | Herring Run | Harford Rd | Back River | Baltimore City | 39.3322 | -76.5737 | 31.6 | HR-3 | Fixed |
| HER-040 | Herring Run | Sinclair La | Back River | Baltimore City | 39.3178 | -76.5553 | 42 | HR-5 | Rotating |
| JNF-020 | Jones Falls | Sorrento | Jones Falls | Baltimore County | 39.3917 | -76.6609 | 65.3 | JF-2 | Fixed |
| JNF-050 | Jones Falls | Smith Ave | Jones Falls | Baltimore City | 39.3668 | -76.6472 | 92.7 | JF-5 | Rotating |
| JNF-080 | Jones Falls | Maryland Ave | Jones Falls | Baltimore City | 39.3092 | -76.6184 | 143.5 | JF-8 | Rotating |
| MBR-020 | Minebank Run | Cromwell Valley Park | Loch Raven | Baltimore County | 39.4127 | -76.5561 | 7.4 | MB-2 | Fixed |
| MCR-010 | Maidens Choice Run | Frederick Ave | Gwynns Falls | Baltimore City | 39.2822 | -76.6797 | 9.1 | MC-1 | Fixed |
| MOR-010 | Moores Run | Todd Ave | Back River | Baltimore City | 39.33 | -76.5305 | 4.7 | MR-1 | Rotating |
| MOR-020 | Moores Run | Radecke Ave | Back River | Baltimore City | 39.3215 | -76.5369 | 9.1 | MR-2 | Fixed |
| PWM-010 | Powder Mill Run | Wabash Ave | Gwynns Falls | Baltimore City | 39.3363 | -76.6871 | 9.4 | PM-1 | Rotating |
| RED-010 | Redhouse Run | Kenwood Ave | Back River | Baltimore County | 39.3381 | -76.5122 | 6.8 | RH-1 | Rotating |
| ROL-010 | Roland Run | Ruxton Rd | Jones Falls | Baltimore County | 39.3996 | -76.6443 | 12.7 | RR-1 | Rotating |
| SLB-010 | Scotts Level Branch | Rockdale | Gwynns Falls | Baltimore County | 39.3616 | -76.7618 | 8.4 | SL-1 | Fixed |
| STN-010 | Stony Run | Ridgemede Rd | Jones Falls | Baltimore City | 39.3421 | -76.6272 | 5.1 | SR-1 | Fixed |
| STN-020 | Stony Run | Wyman Park Dr | Jones Falls | Baltimore City | 39.3237 | -76.6269 | 8.1 | SR-2 | Rotating |
| WST-020 | Western Run | Kelly Ave | Jones Falls | Baltimore City | 39.3679 | -76.6523 | 14 | WR-2 | Rotating |

**Sheet: TAXA**

| TAXON\_ID | TAXON\_NAME | TAXON\_LEVEL | PHYLUM | CLASS | ORDER | FAMILY | SUBFAMILY | STATUS | USE\_TAXON\_ID | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|
| 2003 | Dugesiidae | Family | Platyhelminthes | Rhabditophora | Tricladida | Dugesiidae |   | Current |   |   |
| 2010 | Girardia | Genus | Platyhelminthes | Rhabditophora | Tricladida | Dugesiidae |   | Current |   |   |
| 2014 | Dugesia | Genus | Platyhelminthes | Rhabditophora | Tricladida | Dugesiidae |   | Retired | 2010 | Retired Jan 2024. Merged into Girardia |
| 2021 | Prostoma | Genus | Nemertea | Hoplonemertea | Hoplonemertea | Tetrastemmatidae |   | Current |   |   |
| 2028 | Nematoda | Phylum | Nematoda |   |   |   |   | Current |   | Not identified further |
| 2032 | Clitellata | Class | Annelida | Clitellata |   |   |   | Current |   |   |
| 2039 | Lumbriculidae | Family | Annelida | Clitellata | Lumbriculida | Lumbriculidae |   | Current |   |   |
| 2046 | Naididae | Family | Annelida | Clitellata | Tubificida | Naididae |   | Current |   | Includes former Tubificidae. Worms are not taken past family |
| 2050 | Tubificidae | Family | Annelida | Clitellata | Tubificida | Tubificidae |   | Retired | 2046 | Retired Jan 2024. Merged into Naididae |
| 2057 | Enchytraeidae | Family | Annelida | Clitellata | Enchytraeida | Enchytraeidae |   | Current |   |   |
| 2064 | Lumbricidae | Family | Annelida | Clitellata | Crassiclitellata | Lumbricidae |   | Current |   |   |
| 2068 | Glossiphoniidae | Family | Annelida | Clitellata | Rhynchobdellida | Glossiphoniidae |   | Current |   |   |
| 2075 | Helobdella | Genus | Annelida | Clitellata | Rhynchobdellida | Glossiphoniidae |   | Current |   |   |
| 2082 | Placobdella | Genus | Annelida | Clitellata | Rhynchobdellida | Glossiphoniidae |   | Current |   |   |
| 2086 | Erpobdellidae | Family | Annelida | Clitellata | Arhynchobdellida | Erpobdellidae |   | Current |   |   |
| 2093 | Erpobdella | Genus | Annelida | Clitellata | Arhynchobdellida | Erpobdellidae |   | Current |   |   |
| 2100 | Ancylidae | Family | Mollusca | Gastropoda | Basommatophora | Ancylidae |   | Current |   |   |
| 2104 | Ferrissia | Genus | Mollusca | Gastropoda | Basommatophora | Ancylidae |   | Current |   |   |
| 2111 | Physidae | Family | Mollusca | Gastropoda | Basommatophora | Physidae |   | Current |   |   |
| 2118 | Physa | Genus | Mollusca | Gastropoda | Basommatophora | Physidae |   | Current |   |   |
| 2122 | Physella | Genus | Mollusca | Gastropoda | Basommatophora | Physidae |   | Retired | 2118 | Retired Jan 2024. Merged into Physa |
| 2129 | Planorbidae | Family | Mollusca | Gastropoda | Basommatophora | Planorbidae |   | Current |   |   |
| 2136 | Gyraulus | Genus | Mollusca | Gastropoda | Basommatophora | Planorbidae |   | Current |   |   |
| 2140 | Menetus | Genus | Mollusca | Gastropoda | Basommatophora | Planorbidae |   | Current |   |   |
| 2147 | Lymnaeidae | Family | Mollusca | Gastropoda | Basommatophora | Lymnaeidae |   | Current |   |   |
| 2154 | Pseudosuccinea | Genus | Mollusca | Gastropoda | Basommatophora | Lymnaeidae |   | Current |   |   |
| 2158 | Hydrobiidae | Family | Mollusca | Gastropoda | Neotaenioglossa | Hydrobiidae |   | Current |   |   |
| 2165 | Amnicola | Genus | Mollusca | Gastropoda | Neotaenioglossa | Hydrobiidae |   | Current |   |   |
| 2172 | Corbicula | Genus | Mollusca | Bivalvia | Veneroida | Corbiculidae |   | Current |   |   |
| 2176 | Sphaeriidae | Family | Mollusca | Bivalvia | Veneroida | Sphaeriidae |   | Current |   |   |
| 2183 | Musculium | Genus | Mollusca | Bivalvia | Veneroida | Sphaeriidae |   | Current |   |   |
| 2190 | Pisidium | Genus | Mollusca | Bivalvia | Veneroida | Sphaeriidae |   | Current |   |   |
| 2194 | Sphaerium | Genus | Mollusca | Bivalvia | Veneroida | Sphaeriidae |   | Current |   |   |
| 2201 | Hydracarina | Order | Arthropoda | Arachnida | Trombidiformes |   |   | Current |   | Water mites, not identified further |
| 2208 | Amphipoda | Order | Arthropoda | Malacostraca | Amphipoda |   |   | Current |   |   |
| 2212 | Crangonyctidae | Family | Arthropoda | Malacostraca | Amphipoda | Crangonyctidae |   | Current |   |   |
| 2219 | Crangonyx | Genus | Arthropoda | Malacostraca | Amphipoda | Crangonyctidae |   | Current |   |   |
| 2226 | Stygobromus | Genus | Arthropoda | Malacostraca | Amphipoda | Crangonyctidae |   | Current |   |   |
| 2230 | Gammaridae | Family | Arthropoda | Malacostraca | Amphipoda | Gammaridae |   | Current |   |   |
| 2237 | Gammarus | Genus | Arthropoda | Malacostraca | Amphipoda | Gammaridae |   | Current |   |   |
| 2244 | Hyalella | Genus | Arthropoda | Malacostraca | Amphipoda | Hyalellidae |   | Current |   |   |
| 2248 | Asellidae | Family | Arthropoda | Malacostraca | Isopoda | Asellidae |   | Current |   |   |
| 2255 | Caecidotea | Genus | Arthropoda | Malacostraca | Isopoda | Asellidae |   | Current |   |   |
| 2262 | Asellus | Genus | Arthropoda | Malacostraca | Isopoda | Asellidae |   | Retired | 2255 | Retired Jan 2024. Merged into Caecidotea |
| 2266 | Cambaridae | Family | Arthropoda | Malacostraca | Decapoda | Cambaridae |   | Current |   |   |
| 2273 | Cambarus | Genus | Arthropoda | Malacostraca | Decapoda | Cambaridae |   | Current |   |   |
| 2280 | Faxonius | Genus | Arthropoda | Malacostraca | Decapoda | Cambaridae |   | Current |   |   |
| 2284 | Orconectes | Genus | Arthropoda | Malacostraca | Decapoda | Cambaridae |   | Retired | 2280 | Retired Jan 2024. Merged into Faxonius |
| 2291 | Ephemeroptera | Order | Arthropoda | Insecta | Ephemeroptera |   |   | Current |   |   |
| 2298 | Ameletus | Genus | Arthropoda | Insecta | Ephemeroptera | Ameletidae |   | Current |   |   |
| 2302 | Baetidae | Family | Arthropoda | Insecta | Ephemeroptera | Baetidae |   | Current |   |   |
| 2309 | Acentrella | Genus | Arthropoda | Insecta | Ephemeroptera | Baetidae |   | Current |   |   |
| 2316 | Acerpenna | Genus | Arthropoda | Insecta | Ephemeroptera | Baetidae |   | Current |   |   |
| 2320 | Baetis | Genus | Arthropoda | Insecta | Ephemeroptera | Baetidae |   | Current |   |   |
| 2327 | Centroptilum | Genus | Arthropoda | Insecta | Ephemeroptera | Baetidae |   | Current |   |   |
| 2334 | Plauditus | Genus | Arthropoda | Insecta | Ephemeroptera | Baetidae |   | Current |   |   |
| 2338 | Caenis | Genus | Arthropoda | Insecta | Ephemeroptera | Caenidae |   | Current |   |   |
| 2345 | Ephemerellidae | Family | Arthropoda | Insecta | Ephemeroptera | Ephemerellidae |   | Current |   |   |
| 2352 | Drunella | Genus | Arthropoda | Insecta | Ephemeroptera | Ephemerellidae |   | Current |   |   |

… (146 more rows in the original file)

**Sheet: STAFF**

| STAFF\_CODE | NAME | ROLE |
|---|---|---|
| JE | Juan Estrada | Biological Technician III, field crew lead |
| AH | Aaron Hill | Field Technician |
| OD | Olga Delgado | Biological Technician III, field crew lead |
| GB | Gerald Begay | Laboratory Technician, sorting |
| WL | Willie Luna | Taxonomist |
| JP | Jin Petrov | Taxonomist |
| SA | Samir Alvarez | Biological Technician II |
| TM | Tammy Montgomery | Stream Monitoring Supervisor |
| LH | Laura Huang | Environmental Database Administrator |

## bench\_sheets\_spring2026.pdf

[Open the file](inputs/bench_sheets_spring2026.pdf) · PDF, 419 KB

11 drawn or scanned pages (419 KB).

## field\_sheets\_spring2026.pdf

[Open the file](inputs/field_sheets_spring2026.pdf) · PDF, 446 KB

11 drawn or scanned pages (446 KB).
