# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Accession\_file\_2026.031.pdf

[Open the file](inputs/Accession_file_2026.031.pdf) · PDF, 8 KB

```
--- page 1 of 6 ---
RILLITO ZOOLOGICAL SOCIETY, TUCSON
Accession file 2026.031. Contents
Leaf
Document
Date
1
This sheet
2
Deed of gift, R. Salazar
22 Sept 2026
3
Letter, CSMZ to W. Pruitt (from his papers)
19 Feb 1968
4
Letter of gift, W. Pruitt to the Society (copy from 1969.014)
3 Mar 1969
5
Loan invoice L-71-09, CSMZ (from his papers)
12 Apr 1971
6
Receipt of returned loan, CSMZ (from his papers)
30 May 1973
Source: estate of Wayne Pruitt (d. 4 June 2026). Two steel cases, one jar, two catalog books, three
pocket notebooks. Received at the loading dock 28 September 2026, frozen 14 days, moved to Range
4 alcove 12 October 2026.
Accession register entry opened by C. Friedman. Specimen count: to follow cataloging.

--- page 2 of 6 ---
DEED OF GIFT
I, Rachel Salazar, niece of the late Wayne Pruitt and executor of his estate, give to the Rillito
Zoological Society, without condition except as stated below, all right and title the estate holds in the
mammal specimens, catalogs, field notebooks and papers kept by him at 2218 E. Adelaide Drive,
Tucson.
1. The estate believes there are something over ninety animals. No list was made.
2. The Society may lend, exchange, sample or dispose of the specimens under its own policy.
3. My uncle took animals in May 1964 from old mine workings on land now owned by Mrs. Leilani
Moretti. Her family let him in on his word that the place would not be given out. The Society will not
publish the position of those workings, or any description from which a person could work it out, in
print or online, before 1 January 2040. This applies to whatever he took there and to the notebooks.
4. Copyright in the notebooks passes to the Society.
For the estate
For the Society
(signed) Rachel Salazar
(signed) Carolyn Friedman
Executor
Collections Manager
22 September 2026
22 September 2026

--- page 3 of 6 ---
CERRO SECO MUSEUM OF ZOOLOGY
Albuquerque, New Mexico
19 February 1968
Dear Wayne,
The box came through without a scratch. Four skins with skulls, and very
nice ones. They are entered as CSMZ 5120 through 5123, and I have put our
labels on next to yours. We had nothing from that side of the Chiricahuas,
and nothing at all from Sonora.
Your end of the bargain went off Monday by freight: two dozen museum
specials, the four Macabees and a case of cotton. I call that square. If
you ever want to look at them again, or at anything else of ours, write and
I will send them on the usual loan form.
Yours,
(initials, not legible)
Curator of Mammals

--- page 4 of 6 ---
3 March 1969
To the Rillito Zoological Society
Gentlemen:
I am sending with this forty small mammals, skins and skulls together, for
your new study collection. They are the Arizona animals from my first book
up through number 236, less those I have lost or traded, and eight cotton
rats from Hereford out of the second. Each carries my number. I will keep
the rest by me while I am still using them.
You may do as you please with them. Please let anyone look who asks.
Wayne Pruitt
[stamped] ACCESSION 1969.014 RECEIVED 5 MAR 1969
[pencil] nos. RZM 1161 - 1200

--- page 5 of 6 ---
CERRO SECO MUSEUM OF ZOOLOGY
INVOICE OF SPECIMENS LENT No. L-71-09
To: Mr. Wayne Pruitt, Tucson, Arizona
Date: 12 April 1971 For: 6 months Return by: 12 October 1971
Purpose: comparison with his own series
CSMZ no.
Species as labeled
Sex
Nature
4388
Microtus mexicanus
M
skin & skull
4391
Tamiasciurus hudsonicus
M
skin & skull
4402
Microtus mexicanus
F
skin & skull
4417
Microtus mexicanus
F
skin & skull
5121
Neotoma mexicana
F
skin & skull
5122
Eutamias dorsalis
M
skin & skull
These specimens remain the property of the Museum and may not be passed to
a third party.
Received in good order: W. Pruitt 20 Apr 71

--- page 6 of 6 ---
CERRO SECO MUSEUM OF ZOOLOGY
RECEIPT OF RETURNED LOAN
Invoice: L-71-09 Borrower: W. Pruitt Date: 30 May 1973
Returned this date: 4388, 4402. Condition good.
Balance outstanding: four. Extended to 30 May 1974 at borrower's request.
```

## Bulk\_load\_notes\_v3.2.docx

[Open the file](inputs/Bulk_load_notes_v3.2.docx) · Word document, 38 KB

#### Bulk load notes: vertebrate specimens

Rillito Zoological Society, Collections Data. Piotr Hamilton. Version 3.2, 11 August 2026.

The loader reads RZM_bulkload_template.xlsx, one sheet at a time, in the order of the tabs. It stops at the first thing it does not like. Column names and tab names must not change. Extra columns are ignored. The loader checks form, not sense. What goes in is what the public sees the next morning, except where an encumbrance says otherwise.

##### Numbers

- cat_num is RZM and a space and the number. It must be unique in the file and in the database. A specimen that has a number keeps it wherever that is possible.

- New numbers start at RZM 4412. Numbers are never reused, and gaps in the old series stay gaps.

- One cat_num per animal. The skin, skull and anything else from that animal are parts of it.

- The 1987 cards (CARDS87.csv) were never loaded into this database, so every Pruitt specimen is a new row whether or not it has an old number. Anything on the cards belongs to accession 1969.014. Everything else of his that we take in is 2026.031.

##### Sheets

| Sheet           | What goes in it                                                                                                                                                                                                                                                                                                                                                |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Localities      | One row per place. loc_key is yours to choose. country, state and county are the present ones. spec_locality is the cleaned-up wording. lat and lon in decimal degrees to 5 places, with datum = the datum those figures are in, uncertainty_m and how you got them. Elevation in metres, whole numbers, with the original beside it.                          |
| Specimens       | One row per animal. Dates as YYYY-MM-DD. collector_number as written, WP and the number. The same number can occur twice for one collector; the loader does not mind. verbatim_locality is what the collector wrote, including ditto marks resolved to the line they repeat.                                                                                   |
| Parts           | One row per physical part that is in the building, with its object_no from the shelf inventory. part_name and preservation from the Vocab tab.                                                                                                                                                                                                                 |
| Attributes      | One row per measurement or observation. Number in value, unit in units. attribute from the Vocab tab. The loader refuses a tail longer than the total length of the same animal.                                                                                                                                                                               |
| Identifications | At least one row per animal. Exactly one has accepted = 1 and its name must be in taxon_list_mammals.csv. Earlier names stay, with accepted = 0, spelled as the source has them. made_by, made_date and basis say who decided, when and on what. If the accepted name is today's decision, it is yours: put your own name or Collections staff, and the basis. |
| OtherIDs        | Former RZM numbers, other museums' numbers, GenBank numbers.                                                                                                                                                                                                                                                                                                   |
| Holdback        | Anything you are not loading, one row per object, with the reason and what would settle it. The loader skips this tab. Carolyn reads it.                                                                                                                                                                                                                       |
| Vocab           | Permitted values. Do not add to it.                                                                                                                                                                                                                                                                                                                            |

##### Names

The taxon list is the American mammal list we adopted in 2019. previously_listed_as is an index of old names that occur in our own files. basis gives the paper where we have it.

##### Coordinates

We follow the point-radius method in the GBIF Georeferencing Best Practices (Chapman and Wieczorek). Georef_starting_points.xlsx has the places and roads you will need. An uncertainty is required wherever there are coordinates.

##### Encumbrances

- none: everything is public.

- mask coordinates: the public page leaves out lat, lon and the map. The written locality and remarks still show.

- mask locality: the public page shows country and state only. Coordinates, county, written locality and locality remarks are hidden.

- mask record: the public does not see the specimen at all.

##### When sources disagree

Load what you judge to be right, keep what the source said in the verbatim field or in remarks, and say in remarks what you did. If it cannot be settled from what we have, do not guess.

## CARDS87.csv

[Open the file](inputs/CARDS87.csv) · CSV table, 4 KB

| RZMNO | FIELDNO | GENSP | SEX | COLLDATE | LOCAL | COUNTY | STATE | NATURE | COLLR | DET | DETYR | ACC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1161 | WP 201 | DIPODOMYS MERRIAMI | M | 11/03/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1162 | WP 202 | DIPODOMYS MERRIAMI | F | 11/03/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1163 | WP 203 | NEOTOMA ALBIGULA | M | 11/03/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1164 | WP 204 | PEROGNATHUS PENICILLAT | M | 11/03/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1165 | WP 205 | ONYCHOMYS TORRIDUS | F | 11/03/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1166 | WP 206 | PEROGNATHUS AMPLUS | F | 11/04/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | LINDQVIST T | 88 | 1969.014 |
| 1167 | WP 207 | DIPODOMYS MERRIAMI | M | 11/04/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1168 | WP 208 | PEROGNATHUS PENICILLAT | F | 11/04/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1169 | WP 209 | NEOTOMA ALBIGULA | F | 11/04/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1170 | WP 210 | PEROMYSCUS EREMICUS | M | 11/04/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1171 | WP 212 | ONYCHOMYS TORRIDUS | M | 11/05/62 | 5 MI S ROBLES JUNCTION | PIMA | AZ | SS | PRUITT W | PRUITT W | 62 | 1969.014 |
| 1172 | WP 213 | PEROMYSCUS BOYLEI | M | 04/19/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1173 | WP 214 | PEROMYSCUS BOYLEI | F | 04/19/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1174 | WP 215 | PEROMYSCUS LEUCOPUS | M | 04/19/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | LINDQVIST T | 88 | 1969.014 |
| 1175 | WP 216 | CITELLUS VARIEGATUS | F | 04/19/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1176 | WP 217 | NEOTOMA ALBIGULA | M | 04/19/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1177 | WP 281 | PEROGNATHUS INTERMEDIU | M | 04/20/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1178 | WP 219 | PEROGNATHUS INTERMEDIU | F | 04/20/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1179 | WP 220 | PEROMYSCUS BOYLEI | F | 04/20/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1180 | WP 221 | MYOTIS VELIFER | M | 04/20/63 | CAVE CREEK | MARICOPA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1181 | WP 223 | NEOTOMA MEXICANA | M | 04/21/63 | 13 MI W PORTAL | COCHISE | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1182 | WP 224 | EUTAMIAS DORSALIS | F | 04/21/63 | 13 MI W PORTAL | COCHISE | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1183 | WP 225 | EUTAMIAS DORSALIS | M | 04/21/63 | 13 MI W PORTAL | COCHISE | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1184 | WP 227 | PEROMYSCUS BOYLEI | M | 04/21/63 | 13 MI W PORTAL | COCHISE | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1185 | WP 228 | NEOTOMA MEXICANA | F | 04/22/63 | 13 MI W PORTAL | COCHISE | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1186 | WP 230 | PEROMYSCUS BOYLEI | F | 04/22/63 | 13 MI W PORTAL | COCHISE | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1187 | WP 231 | PEROGNATHUS INTERMEDIU | M | 10/12/63 | 9 MI S QUARTZSITE | YUMA | AZ | SS | PRUITT W | LINDQVIST T | 88 | 1969.014 |
| 1188 | WP 232 | DIPODOMYS MERRIAMI | F | 10/12/63 | 9 MI S QUARTZSITE | YUMA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1189 | WP 233 | DIPODOMYS DESERTI | M | 10/12/63 | 9 MI S QUARTZSITE | YUMA | AZ | SO | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1190 | WP 234 | PEROGNATHUS PENICILLAT | F | 10/12/63 | 9 MI S QUARTZSITE | YUMA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1191 | WP 235 | DIPODOMYS MERRIAMI | M | 10/12/63 | 9 MI S QUARTZSITE | YUMA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1192 | WP 236 | CITELLUS TERETICAUDUS | F | 10/13/63 | 9 MI S QUARTZSITE | YUMA | AZ | SS | PRUITT W | PRUITT W | 63 | 1969.014 |
| 1193 | WP 277 | SIGMODON HISPIDUS | M | 09/20/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1194 | WP 278 | SIGMODON HISPIDUS | F | 09/20/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1195 | WP 279 | SIGMODON HISPIDUS | M | 09/20/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1184 | WP 280 | SIGMODON HISPIDUS | F | 09/20/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1197 | WP 281 | SIGMODON HISPIDUS | M | 09/21/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1198 | WP 282 | SIGMODON HISPIDUS | F | 09/21/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1199 | WP 283 | SIGMODON HISPIDUS | M | 09/21/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |
| 1200 | WP 284 | SIGMODON HISPIDUS | F | 09/21/64 | 2 MI N HEREFORD | COCHISE | AZ | SS | PRUITT W | PRUITT W | 64 | 1969.014 |

## Georef\_starting\_points.xlsx

[Open the file](inputs/Georef_starting_points.xlsx) · Excel workbook, 10 KB

**Sheet: places**

| name | kind | state | lat | lon | datum | elev\_ft | extent\_m | source |
|---|---|---|---|---|---|---|---|---|
| Aguirre Spring | spring | NM | 32.3704 | -106.56 | WGS84 | 5640 | 400 | GNIS |
| Arivaca | town | AZ | 31.5773 | -111.331 | WGS84 | 3643 | 900 | GNIS |
| Box Canyon | canyon | AZ | 31.7985 | -110.779 | WGS84 | 4600 | 4500 | GNIS |
| Caborca | town | SON | 30.7167 | -112.15 | WGS84 | 940 | 3500 | map sheet |
| Cave Creek | town | AZ | 33.8333 | -111.951 | WGS84 | 2129 | 3800 | GNIS |
| Cave Creek | stream | AZ | 31.8836 | -109.177 | WGS84 | 5000 | 9000 | GNIS |
| Cave Creek | stream | AZ | 33.72 | -112.04 | WGS84 | 1600 | 30000 | GNIS |
| Colossal Cave | cave | AZ | 32.0627 | -110.634 | WGS84 | 3600 | 300 | GNIS |
| Continental | town | AZ | 31.8487 | -110.976 | WGS84 | 2860 | 900 | GNIS |
| Deming | town | NM | 32.2687 | -107.759 | WGS84 | 4335 | 3500 | GNIS |
| El Golfo de Santa Clara | town | SON | 31.6886 | -114.5 | WGS84 | 30 | 1500 | map sheet |
| Florida Station | locale | AZ | 31.7619 | -110.846 | NAD27 | 4320 | 350 | 7.5' quad |
| Gila Bend | town | AZ | 32.9478 | -112.717 | WGS84 | 735 | 2800 | GNIS |
| Grants | town | NM | 35.1473 | -107.851 | WGS84 | 6460 | 4500 | GNIS |
| Harshaw | locale | AZ | 31.4673 | -110.707 | WGS84 | 4850 | 500 | GNIS |
| Hereford | town | AZ | 31.4387 | -110.098 | WGS84 | 4180 | 800 | GNIS |
| Kilbourne Hole | crater | NM | 31.9723 | -106.964 | NAD27 | 4100 | 1600 | 7.5' quad |
| Las Cruces | town | NM | 32.3123 | -106.778 | WGS84 | 3900 | 9000 | GNIS |
| Madera Canyon | canyon | AZ | 31.725 | -110.88 | WGS84 | 4900 | 4800 | GNIS |
| Mexicali | town | BC | 32.6633 | -115.468 | WGS84 | 10 | 11000 | map sheet |
| Onion Saddle | gap | AZ | 31.933 | -109.263 | WGS84 | 7600 | 200 | GNIS |
| Patagonia | town | AZ | 31.5396 | -110.756 | WGS84 | 4050 | 1100 | GNIS |
| Portal | town | AZ | 31.9137 | -109.141 | WGS84 | 4773 | 600 | GNIS |
| Puerto Penasco | town | SON | 31.3172 | -113.537 | WGS84 | 20 | 4500 | map sheet |
| Quartzsite | town | AZ | 33.6639 | -114.23 | WGS84 | 876 | 3500 | GNIS |
| Robles Junction | locale | AZ | 32.0764 | -111.314 | WGS84 | 2560 | 500 | GNIS |
| Rustler Park | locale | AZ | 31.9056 | -109.279 | NAD27 | 8400 | 350 | 7.5' quad |
| San Agustin Pass | gap | NM | 32.427 | -106.565 | WGS84 | 5719 | 200 | GNIS |
| San Felipe | town | BC | 31.0248 | -114.835 | WGS84 | 30 | 2800 | map sheet |
| San Luis Rio Colorado | town | SON | 32.4561 | -114.772 | WGS84 | 130 | 6000 | map sheet |
| San Rafael | town | NM | 35.112 | -107.883 | WGS84 | 6470 | 1000 | GNIS |
| Santa Rita Experimental Range | reserve | AZ | 31.836 | -110.853 | WGS84 | 3600 | 14000 | GNIS |
| Sonoyta | town | SON | 31.8614 | -112.854 | WGS84 | 1280 | 2200 | map sheet |
| Sycamore Canyon | canyon | AZ | 31.42 | -111.19 | WGS84 | 3900 | 7000 | GNIS |
| Sycamore Canyon | canyon | AZ | 34.98 | -111.99 | WGS84 | 4800 | 25000 | GNIS |
| Tucson | town | AZ | 32.2217 | -110.927 | WGS84 | 2400 | 18000 | GNIS |
| Vail | town | AZ | 32.0479 | -110.712 | WGS84 | 3240 | 1500 | GNIS |

**Sheet: road\_log**

| route | miles\_from\_start | lat | lon | note |
|---|---|---|---|---|
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 0 | 31.9137 | -109.141 | Portal post office |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 1.5 | 31.8992 | -109.157 | ranger station |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 2.8 | 31.8864 | -109.171 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 3.5 | 31.8833 | -109.177 | South Fork turnoff |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 4.3 | 31.8819 | -109.19 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 5.3 | 31.8834 | -109.206 | research station gate |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 6.6 | 31.8918 | -109.22 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 8.1 | 31.9045 | -109.233 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 9.8 | 31.9189 | -109.244 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 11.2 | 31.9271 | -109.25 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 12.4 | 31.933 | -109.263 | Onion Saddle |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 13.6 | 31.9209 | -109.27 |   |
| R1 Portal - Cave Creek - Onion Saddle - Rustler Park | 15.2 | 31.9052 | -109.279 | Rustler Park |
| R2 Patagonia - Harshaw | 0 | 31.5396 | -110.756 | Patagonia, old depot |
| R2 Patagonia - Harshaw | 1.6 | 31.5348 | -110.733 |   |
| R2 Patagonia - Harshaw | 3.1 | 31.5279 | -110.715 |   |
| R2 Patagonia - Harshaw | 4.4 | 31.5176 | -110.703 |   |
| R2 Patagonia - Harshaw | 5.3 | 31.5083 | -110.698 |   |
| R2 Patagonia - Harshaw | 6.5 | 31.4932 | -110.694 |   |
| R2 Patagonia - Harshaw | 8.7 | 31.4673 | -110.707 | Harshaw |
| R3 Robles Junction - Sasabe road | 0 | 32.0764 | -111.314 | Robles Junction (Three Points) |
| R3 Robles Junction - Sasabe road | 2.7 | 32.0374 | -111.316 |   |
| R3 Robles Junction - Sasabe road | 6.2 | 31.9871 | -111.32 |   |
| R4 Quartzsite - Yuma road | 0 | 33.6639 | -114.23 | Quartzsite, main crossing |
| R4 Quartzsite - Yuma road | 4.1 | 33.6052 | -114.226 |   |
| R4 Quartzsite - Yuma road | 8.5 | 33.5427 | -114.219 |   |
| R4 Quartzsite - Yuma road | 10.9 | 33.5067 | -114.216 |   |
| R5 Sonoyta - Puerto Penasco road | 0 | 31.8614 | -112.854 | Sonoyta plaza |
| R5 Sonoyta - Puerto Penasco road | 3.3 | 31.8229 | -112.883 |   |
| R5 Sonoyta - Puerto Penasco road | 8.1 | 31.7647 | -112.925 |   |
| R6 San Felipe - Mexicali road | 0 | 31.0248 | -114.835 | San Felipe, arches |
| R6 San Felipe - Mexicali road | 6.2 | 31.1112 | -114.862 |   |
| R6 San Felipe - Mexicali road | 12.5 | 31.1999 | -114.877 |   |
| R6 San Felipe - Mexicali road | 16 | 31.2493 | -114.886 |   |
| R7 Vail - Colossal Cave road | 0 | 32.0479 | -110.712 | Vail, old P.O. |
| R7 Vail - Colossal Cave road | 2.4 | 32.0496 | -110.674 |   |
| R7 Vail - Colossal Cave road | 4.9 | 32.0538 | -110.643 |   |
| R7 Vail - Colossal Cave road | 6.1 | 32.0621 | -110.634 | cave turnoff |
| R8 Hereford, river road north | 0 | 31.4387 | -110.098 | Hereford bridge |
| R8 Hereford, river road north | 1.4 | 31.4577 | -110.103 |   |
| R8 Hereford, river road north | 2.9 | 31.478 | -110.109 |   |
| R9 Grants - San Rafael - El Morro road | 0 | 35.1473 | -107.851 | Grants, Santa Fe Ave |
| R9 Grants - San Rafael - El Morro road | 3.6 | 35.1116 | -107.883 | San Rafael |
| R9 Grants - San Rafael - El Morro road | 6.9 | 35.0687 | -107.899 |   |
| R9 Grants - San Rafael - El Morro road | 9.4 | 35.0331 | -107.904 |   |

**Sheet: read\_me**

- Starting points for old localities, vertebrate collections. Kept by the collections office, last touched June 2026.
- places: extent\_m is the distance from the point to the farthest edge of the place.
- road\_log: our own runs with a GPS on the dash (WGS84), odometer to 0.1 mile, zero at the point named in the first line of each route. These roads are still where they were in the 1960s. Between points the road runs near enough straight for our purposes.
- datum is whatever the source used. Nothing here has been converted.

## Pruitt\_field\_journal\_1962-67\_transcript.docx

[Open the file](inputs/Pruitt_field_journal_1962-67_transcript.docx) · Word document, 40 KB

#### Wayne Pruitt, field journal, 1962-1967

*Transcribed by Rachel Salazar from three pocket notebooks, September 2026. Days when he was not in the field are left out. I have kept his spelling and filled in a few abbreviations.*

##### 1962

**2 Nov 1962.** Left Tucson after lunch with the green truck. Forty-two museum specials, sixty Shermans, the good lantern. Stopped at Robles for gas and asked about the road south; the man said the county had bladed it in September and it was fine as far as anybody needed to go. Set two lines in the creosote and mesquite on the east side, five miles down. Wind all night.

**3 Nov.** Five in the traps and only one of them chewed. Put up all five by two in the afternoon on the tailgate. Testes small in the kangaroo rats, as they ought to be in November. Coyotes very close at dusk.

**4 Nov.** Moved the south line a quarter mile into the wash. Better for Peromyscus. A little pocket mouse I have called flavus, though it looks big to me. Tammy ought to see it when she is back from her fieldwork.

**5 Nov.** Two more, and lost one to ants before I could get to it. Started a catalog in the new form this trip and intend to stick to it. Home by dark.

##### 1963

**18 Apr 1963.** Long drive to Portal, arrived 6 p.m. Took the canyon road in and camped on a flat by the creek, about four miles up from the store by the speedometer. Sycamores just leafing. Set fifty along the rocks and the stream.

**19 Apr.** Five good ones, three of them brush mice, and a big rock squirrel that gave me trouble. Trogon calling upstream at seven, could not find it.

**20 Apr.** Rock pocket mice from the talus, a pair. The bat came out of a crack in the culvert. Packed after supper so as to get an early start up the mountain.

**21 Apr.** Up the switchbacks in second gear. Camp thirteen miles out from the store, in the pines, patches of snow on the north side of every log. Cold enough that the plaster would not set. Chipmunks came to us, no need to bait. Mexicana in the rock piles.

**22 Apr.** Three more. A camper from Illinois wanted to know whether I ate them. Broke camp at noon.

**11 Oct 1963.** To Quartzsite by way of Gila Bend and Hyder, which was a mistake. Nine miles south of the crossing on the Yuma road there is good sand against gravel and I set there. 98 degrees at four o'clock.

**12 Oct.** Desert kangaroo rats in the sand, merriami in the gravel, ten feet apart and never mixing. Ran the .410 for the big one at dusk and ruined the skull.

**13 Oct.** A hot day and I was slow. One spoiled before I reached it. I must get a tarp.

**14 Oct.** Last two. Nothing else in eighty traps. Home through Salome.

##### 1964

**25 Jan 1964.** Across at Lukeville with the permit in three copies, all of which were stamped, one of them twice. Camp seven miles down the Penasco road from Sonoyta. Organ pipe and lava.

**26 Jan.** Baileyi in the rocks, as hoped. Four animals put up. The customs man came by to look at the skins and stayed for coffee.

**27 Jan.** Four more here. One of the ground squirrels was up and about in the sun, in January. Packed for the long leg.

**28 Jan.** All day in the truck. West along the border road to San Luis, over the river on the bridge, Mexicali at three, and then down the gulf side in the dark. Stopped fourteen miles short of San Felipe because I could not keep my eyes open. No traps tonight.

**29 Jan.** Set at dawn and ran them at ten and again at four, which is no way to do it, but there were pocket mice moving on the bajada all day. Big baileyi-looking ones in the boulders and penicillatus on the sand below. Picked up a jackrabbit skull on the road.

**30 Jan.** Three more and that is my number on the permit. Swam. Start back tomorrow.

**7 May 1964.** Patagonia. Called on the Morettis, who have been very decent about the old workings above their well. He does not want people up there and I gave him my word it would go no further. Six miles out by the Harshaw road and then on foot. Put a net across the mouth at dusk.

**8 May.** Leaf-nosed bats, perhaps sixty, and a small cluster of lump-noses well back where the timbering stops, the females heavy. Took three. I do not like to take more than that out of a nursery.

**9 May.** Back into Moretti's adit in the forenoon for one more leaf-nose. One lump-nose in the net was nursing so I measured the wing, weighed her and let her go. A cactus mouse was living on the ledge just inside.

**10 May.** Moved down to a dirt tank two miles nearer town and netted over the water until midnight. A pallid bat and one pipistrelle. The tank is on the county road and anyone may stop there.

**26 Jun 1964.** Out past Vail on the cave road, six miles. Hot and dry, no sign of the rains. Set seventy.

**27 Jun.** Five, put up in the shade of the truck. One half-grown merriami that I would not have kept except that Tammy is after juveniles.

**28 Jun.** Five more. The trap bar came down across the skull of the baileyi and there was nothing worth saving. Roughed out the rest of the skulls, tied on number tags and put them in the drying can.

**3 Jul.** Moving house. Everything is in boxes, including this.

**19 Sep 1964.** Hereford. Camped two miles north of the bridge on the river road, in the sacaton. Started the new book; the old one is in a box somewhere. Seven this morning. Harvest mice are everywhere in the tall grass.

**20 Sep.** Seven again. Banner-tail mounds on the flat above the river, took one. The cotton rats have begun to come in, all in one line of thirty traps between the fence and the water.

**21 Sep.** Four cotton rats out of the same thirty traps. They are eating each other in the traps so I pulled the line at nine. Good series for somebody.

**4 Oct 1964.** The beetles at the University are working again. Took in both cans, June and September, and they put the lot through in one box. Back in two weeks, they say.

**19 Oct 1964.** Skulls back from the beetles, clean as a whistle. Put each in a vial with its number tag and the vials in the flat drawer. The skins are in the case already.

##### 1965

**16 Aug 1965.** Grants. Eight miles out by the San Rafael road, at the edge of the lava. Rained hard at four and everything I own is wet.

**17 Aug.** Four. Woodrats in the lava, ordii on the sand apron, pinyon mice in between.

**18 Aug.** Four more, among them the stephensi I came for, in a juniper. Skinned under the tarp in the rain.

##### 1966

**9 Apr 1966.** Drove straight through to Kilbourne Hole, 290 miles. The wind took the hat. Set ninety on the rim and on the sand inside it.

**10 Apr.** Six, and one of them already stripped by ants. The grasshopper mice here sound different to me, higher, but I have no way to show it. Woodrats in the basalt of the rim.

**11 Apr.** Two kangaroo rats and a grasshopper mouse from the last line. Put them up on the tailgate, pulled the traps and had the truck loaded by ten. Las Cruces for water and ice, then over San Agustin Pass and in by the ranch road to Aguirre Spring. Altimeter says 5600. A different world: oak and juniper under the Needles and water running. Set sixty before dark.

**12 Apr.** Three woodrats, one of them a mexicana, and two brush mice, out of sixty traps in the oaks and the big boulders. Turkey vultures on the Needles at first sun. Wrote up the catalog by lantern with my gloves on.

**13 Apr.** One woodrat, one brush mouse, a rock pocket mouse from the slabs, and a rock squirrel that had been into the bacon. Snow flurries at noon. Left at two and slept at Deming.

##### 1967

**2 Jun 1967.** To Florida Station with Steven Yoshida, who has come over from London for the year and wants to learn the desert kinds. He was trained in the mammal room at South Kensington and puts up a beautiful skin, better than mine. Set one hundred and ten between us.

**3 Jun.** Steven did two and I did one. He is quick.

**4 Jun.** Three. Banner-tail from the flat below the buildings.

**5 Jun.** No traps. Took Steven to Madera Canyon to see the birds.

**6 Jun.** Four, less one to the ants. Steven is delighted with gophers. He has never had one in the hand.

**7 Jun.** Four. A long hot afternoon. He puts up two to my one now and I am happy to let him.

**9 Jun.** Three. After supper I went over Steven's sheets with him by the lantern. He has been taking his lengths the way they taught him at home. Showed him how we do it here and he will do it so from now on. We agreed the book should stand as he wrote it and that I would see to it later.

**10 Jun.** Rest day. Trucks into Continental for ice.

**11 Jun.** Three. Humidity coming up from the south, the first clouds.

**12 Jun.** Two. Steven has the knack of the banner-tail mounds but nothing in them today.

**14 Jun.** Last two. Cottontail shot by the gate. Steven goes to Berkeley on Friday. I shall miss the company, and the skinning.

## Pruitt\_mammal\_catalog\_Books\_I-II\_scan.pdf

[Open the file](inputs/Pruitt_mammal_catalog_Books_I-II_scan.pdf) · PDF, 2.4 MB

10 drawn or scanned pages (2,427 KB).

## Pruitt\_shelf\_inventory\_Oct2026.xlsx

[Open the file](inputs/Pruitt_shelf_inventory_Oct2026.xlsx) · Excel workbook, 20 KB

**Sheet: objects**

| object\_no | case\_drawer | object | field\_tag | species\_on\_tag | sex\_on\_tag | RZM\_label | other\_tags | skull\_length\_mm | front\_teeth | condition | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P1-03 | study skin | WP 241 | Dipodomys deserti | F |   |   |   |   | good | tail tip gone |
| 2 | P1-03 | study skin | WP 237 | Dipodomys deserti | F |   |   |   |   | good, slight grease |   |
| 3 | P1-03 | study skin | WP 245 | Dipodomys merriami | M |   |   |   |   | good |   |
| 4 | P1-03 | study skin | WP 257 | Dipodomys merriami | M |   |   |   |   | feet brittle |   |
| 5 | P1-03 | study skin | WP 253 | Dipodomys merriami | F |   |   |   |   | good |   |
| 6 | P1-03 | study skin | WP 271 | Dipodomys merriami | F |   |   |   |   | good | small animal |
| 7 | P1-03 | study skin | WP 267 | Dipodomys merriami | M |   |   |   |   | good |   |
| 8 | P1-03 | study skin | WP 276 | Dipodomys merriami | M |   |   |   |   | good |   |
| 9 | P1-04 | study skin | WP 270 | Citellus harrisii | M |   |   |   |   | good |   |
| 10 | P1-04 | study skin | WP 250 | Citellus tereticaudus | M |   |   |   |   | good |   |
| 11 | P1-04 | study skin | WP 272 | Citellus variegatus | M |   |   |   |   | good, dusty |   |
| 12 | P1-04 | study skin | WP 244 | Perognathus baileyi | F |   |   |   |   | tail wired, loose |   |
| 13 | P1-04 | study skin | WP 256 | Perognathus baileyi | F |   |   |   |   | good |   |
| 14 | P1-04 | study skin | WP 274 | Perognathus baileyi | F |   |   |   |   | label detached, tied back on |   |
| 15 | P1-04 | study skin | WP 258 | Perognathus baileyi | M |   |   |   |   | good |   |
| 16 | P1-04 | study skin | WP 251 | Perognathus baileyi | M |   |   |   |   | good, dusty |   |
| 17 | P1-04 | study skin | WP 243 | Perognathus baileyi | M |   |   |   |   | good |   |
| 18 | P1-04 | study skin | WP 252 | Perognathus baileyi | F |   |   |   |   | tail wired, loose |   |
| 19 | P1-04 | study skin | WP 248 | Perognathus penicillatus | M |   |   |   |   | good |   |
| 20 | P1-04 | study skin | WP 238 | Perognathus penicillatus | M |   |   |   |   | good |   |
| 21 | P1-04 | study skin | WP 249 | Perognathus penicillatus | F |   |   |   |   | good |   |
| 22 | P1-04 | study skin | WP 255 | Perognathus penicillatus | M |   |   |   |   | good |   |
| 23 | P1-04 | study skin | WP 273 | Perognathus penicillatus | M |   |   |   |   | good, dusty |   |
| 24 | P1-04 | study skin | WP 242 | Peromyscus eremicus | F |   |   |   |   | good |   |
| 25 | P1-04 | study skin | WP 264 | Peromyscus eremicus | F |   |   |   |   | good, slight grease |   |
| 26 | P1-04 | study skin | WP 268 | Peromyscus eremicus | F |   |   |   |   | good |   |
| 27 | P1-04 | study skin | WP 269 | Peromyscus eremicus | M |   |   |   |   | good |   |
| 28 | P1-04 | study skin | WP 261 | Plecotus townsendii | F |   |   |   |   | good, dusty |   |
| 29 | P1-05 | study skin | WP 275 | Neotoma albigula | M |   |   |   |   | good |   |
| 30 | P1-05 | study skin | WP 247 | Neotoma albigula | F |   |   |   |   | good, slight grease |   |
| 31 | P1-05 | study skin | WP 239 | Neotoma albigula | M |   |   |   |   | good |   |
| 32 | P1-05 | study skin | WP 226 | Neotoma mexicana | F |   | CSMZ 5121 |   |   | good |   |
| 33 | P1-07 | study skin | WP 229 | Eutamias dorsalis | M |   | CSMZ 5122 |   |   | good |   |
| 34 | P1-09 | study skin | WP 265 | Antrozous pallidus | M |   |   |   |   | good |   |
| 35 | P1-09 | study skin | WP 259 | Macrotus waterhousii | F |   |   |   |   | feet brittle |   |
| 36 | P2-03 | study skin |   |   | ? |   |   |   |   | tag string only, no tag | kangaroo rat by the look of it |
| 37 | P2-03 | study skin | WP 300 | Dipodomys merriami | F |   |   |   |   | tail wired, loose |   |
| 38 | P2-03 | study skin | WP 276 | Dipodomys merriami | F |   |   |   |   | good |   |
| 39 | P2-03 | study skin | WP 312 | Dipodomys merriami | M |   |   |   |   | tail wired, loose |   |
| 40 | P2-03 | study skin | WP 299 | Dipodomys merriami | M |   |   |   |   | label detached, tied back on |   |
| 41 | P2-03 | study skin | WP 328 | Dipodomys merriami | M |   |   |   |   | good |   |
| 42 | P2-03 | study skin | WP 322 | Dipodomys merriami | F |   |   |   |   | good |   |
| 43 | P2-03 | study skin | WP 271 | Dipodomys merriami | M |   |   |   |   | good |   |
| 44 | P2-03 | study skin | WP 290 | Dipodomys ordii | F |   |   |   |   | good |   |
| 45 | P2-03 | study skin | WP 286 | Dipodomys ordii | M |   |   |   |   | good |   |
| 46 | P2-03 | study skin | WP 275 | Dipodomys spectabilis | F |   |   |   |   | label detached, tied back on |   |
| 47 | P2-03 | study skin | WP 315 | Dipodomys spectabilis | M |   |   |   |   | good |   |
| 48 | P2-03 | study skin | WP 327 | Dipodomys spectabilis | F |   |   |   |   | good |   |
| 49 | P2-04 | study skin | WP 333 | Citellus harrisii | M |   |   |   |   | good, slight grease |   |
| 50 | P2-04 | study skin | WP 313 | Citellus harrisii | F |   |   |   |   | good |   |
| 51 | P2-04 | study skin | WP 318 | Citellus variegatus | F |   |   |   |   | good |   |
| 52 | P2-04 | study skin | WP 309 | Citellus variegatus | M |   |   |   |   | tail wired, loose |   |
| 53 | P2-04 | study skin | WP 310 | Perognathus intermedius | M |   |   |   |   | feet brittle |   |
| 54 | P2-04 | study skin | WP 330 | Perognathus penicillatus | F |   |   |   |   | good |   |
| 55 | P2-04 | study skin | WP 298 | Perognathus penicillatus | M |   |   |   |   | good |   |
| 56 | P2-04 | study skin | WP 320 | Perognathus penicillatus | M |   |   |   |   | good |   |
| 57 | P2-04 | study skin | WP 294 | Perognathus penicillatus | F |   |   |   |   | good |   |
| 58 | P2-04 | study skin | WP 304 | Peromyscus boylei | F |   |   |   |   | tail wired, loose |   |
| 59 | P2-04 | study skin | WP 326 | Peromyscus boylei | M |   |   |   |   | good |   |

… (207 more rows in the original file)

**Sheet: about**

- Shelf inventory of the Pruitt mammals, all three cases (R4 = our range; P1, P2 = his cases, moved here 12 October 2026)
- Done by Alexis Castro with two volunteers, 14-28 October 2026. One row per object.
- Tags copied as they read. We did not try to match skulls to skins.
- Skull length = greatest length, front of nasals or incisors to back of braincase, dial calipers, nearest 0.1 mm. Lower jaws not measured.
- front\_teeth = face of the upper front teeth, seen with a hand lens: a groove down the face, or plain.
- If it isn't on this list we didn't find it.

## RZM\_bulkload\_template.xlsx

[Open the file](inputs/RZM_bulkload_template.xlsx) · Excel workbook, 10 KB

**Sheet: Localities**

| loc\_key | country | state | county | spec\_locality | verbatim\_elevation | elev\_m | lat | lon | datum | uncertainty\_m | georef\_method | georef\_remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Specimens**

| cat\_num | accession | collector | collector\_number | preparator | collected\_date | loc\_key | verbatim\_locality | sex | encumbrance | remarks |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Parts**

| cat\_num | object\_no | part\_name | preservation | case\_drawer | condition | remarks |
|---|---|---|---|---|---|---|

**Sheet: Attributes**

| cat\_num | attribute | value | units | measured\_by | remarks |
|---|---|---|---|---|---|

**Sheet: Identifications**

| cat\_num | scientific\_name | accepted | made\_by | made\_date | basis | remarks |
|---|---|---|---|---|---|---|

**Sheet: OtherIDs**

| cat\_num | id\_type | id\_value | remarks |
|---|---|---|---|

**Sheet: Holdback**

| object\_no | what\_it\_is | reason | what\_would\_settle\_it |
|---|---|---|---|

**Sheet: Vocab**

| part\_name | preservation | sex | attribute | units | basis | encumbrance | id\_type | datum |
|---|---|---|---|---|---|---|---|---|
| skin | dry | male | total length | mm | field identification | none | former catalog number | WGS84 |
| skull | ethanol, 70% | female | tail length | g | examination of specimen | mask coordinates | other museum number | NAD83 |
| whole organism |   | unknown | hind foot length (with claw) |   | molecular | mask locality | GenBank | NAD27 |
|   |   |   | ear length from notch |   | geographic range | mask record |   |   |
|   |   |   | forearm length |   | name change only |   |   |   |
|   |   |   | head and body length |   | published citation |   |   |   |
|   |   |   | weight |   |   |   |   |   |
|   |   |   | reproductive data |   |   |   |   |   |
|   |   |   | age class |   |   |   |   |   |

## Zhou\_2011\_Sigmodon\_San\_Pedro.pdf

[Open the file](inputs/Zhou_2011_Sigmodon_San_Pedro.pdf) · PDF, 4 KB

```
Southwestern Mammal Notes 14(2): 31-32. 2011.
Two cotton rats on the upper San Pedro River, Arizona: mitochondrial
identification of museum vouchers
Heather Zhou
Department of Biology, Cerro Seco College, Albuquerque, New Mexico
Sigmodon arizonae and S. hispidus were separated by Zimmerman (1970) on the strength of their
chromosomes, 2n = 22 in the first and 2n = 52 in the second. Skins collected before then are almost always
labeled S. hispidus, and in southeastern Arizona that label tells the reader little. I sequenced part of the
cytochrome b gene from dried tissue on seven museum skins from the upper San Pedro River to see which
species they were.
Methods
A clip of skin 2 x 3 mm was taken from the ventral incision of each study skin. Extraction followed an
ancient DNA protocol with blanks. A 412 base pair fragment was amplified in three overlapping pieces,
and sequences were compared with reference sequences from karyotyped animals of both species. Each
specimen was sampled twice. Sequences are deposited in GenBank under the accessions in Table 1.
Results and discussion
Four of the seven were S. arizonae and three S. hispidus (Table 1). All reference assignments had support
above 98 percent and repeat samples agreed.
The Hereford skins deserve a remark. The collector, W. Pruitt, took eight cotton rats there in two days, and
his notes (T. Lindqvist, pers. comm.) have them all from one line of traps. I was allowed to sample four.
Two were of each species. The two lived within a few meters of each other in 1964. External
measurements of the two species in my sample overlapped entirely.
Table 1. Specimens sequenced. RZM, Rillito Zoological Society; CSMZ, Cerro Seco Museum of Zoology. All from Cochise
County, Arizona.
Specimen
Sex
Date
Locality
Label name
Cytochrome b
GenBank
RZM 1184
F
20 Sept 1964
2 mi N Hereford
S. hispidus
S. arizonae
JF917203
RZM 1193
M
20 Sept 1964
2 mi N Hereford
S. hispidus
S. hispidus
JF917204
RZM 1198
F
21 Sept 1964
2 mi N Hereford
S. hispidus
S. hispidus
JF917205
RZM 1199
M
21 Sept 1964
2 mi N Hereford
S. hispidus
S. arizonae
JF917206
CSMZ 9014
M
8 Aug 1979
St. David
S. hispidus
S. arizonae
JF917207
CSMZ 9015
F
8 Aug 1979
St. David
S. hispidus
S. arizonae
JF917208
CSMZ 9022
F
11 Aug 1979
Palominas
S. hispidus
S. hispidus
JF917209
Acknowledgments
I thank T. Lindqvist for access to the RZM skins and for her patience with the scalpel.
Literature cited
Zimmerman, E. G. 1970. Karyology, systematics and chromosomal evolution in the rodent genus
Sigmodon. Publications of the Museum, Michigan State University, Biological Series 4: 385-454.
```

## taxon\_list\_mammals.csv

[Open the file](inputs/taxon_list_mammals.csv) · CSV table, 5 KB

| taxon\_id | accepted\_name | authority | family | previously\_listed\_as | basis |
|---|---|---|---|---|---|
| M100 | Ammospermophilus harrisii | (Audubon &amp; Bachman, 1854) | Sciuridae | Citellus harrisii; Spermophilus harrisii |   |
| M101 | Ammospermophilus interpres | (Merriam, 1890) | Sciuridae | Citellus interpres |   |
| M102 | Ammospermophilus leucurus | (Merriam, 1889) | Sciuridae | Citellus leucurus |   |
| M103 | Antrozous pallidus | (Le Conte, 1856) | Vespertilionidae |   |   |
| M104 | Baiomys taylori | (Thomas, 1887) | Cricetidae |   |   |
| M105 | Bassariscus astutus | (Lichtenstein, 1830) | Procyonidae |   |   |
| M106 | Canis latrans | Say, 1823 | Canidae |   |   |
| M107 | Chaetodipus baileyi | (Merriam, 1894) | Heteromyidae | Perognathus baileyi | Hafner &amp; Hafner 1983 |
| M108 | Chaetodipus eremicus | (Mearns, 1898) | Heteromyidae |   | Lee, Riddle &amp; Lee 1996 |
| M109 | Chaetodipus formosus | (Merriam, 1889) | Heteromyidae | Perognathus formosus | Hafner &amp; Hafner 1983 |
| M110 | Chaetodipus hispidus | (Baird, 1858) | Heteromyidae | Perognathus hispidus | Hafner &amp; Hafner 1983 |
| M111 | Chaetodipus intermedius | (Merriam, 1889) | Heteromyidae | Perognathus intermedius | Hafner &amp; Hafner 1983 |
| M112 | Chaetodipus nelsoni | (Merriam, 1894) | Heteromyidae | Perognathus nelsoni | Hafner &amp; Hafner 1983 |
| M113 | Chaetodipus penicillatus | (Woodhouse, 1852) | Heteromyidae | Perognathus penicillatus | Hafner &amp; Hafner 1983 |
| M114 | Chaetodipus rudinoris | (Elliot, 1903) | Heteromyidae |   | Riddle, Hafner &amp; Alexander 2000 |
| M115 | Chaetodipus spinatus | (Merriam, 1889) | Heteromyidae | Perognathus spinatus | Hafner &amp; Hafner 1983 |
| M116 | Corynorhinus townsendii | (Cooper, 1837) | Vespertilionidae | Plecotus townsendii | Tumlison &amp; Douglas 1992 |
| M117 | Dipodomys deserti | Stephens, 1887 | Heteromyidae |   |   |
| M118 | Dipodomys merriami | Mearns, 1890 | Heteromyidae |   |   |
| M119 | Dipodomys ordii | Woodhouse, 1853 | Heteromyidae |   |   |
| M120 | Dipodomys spectabilis | Merriam, 1890 | Heteromyidae |   |   |
| M121 | Eptesicus fuscus | (Beauvois, 1796) | Vespertilionidae |   |   |
| M122 | Leptonycteris yerbabuenae | Martinez &amp; Villa-R., 1940 | Phyllostomidae | Leptonycteris sanborni |   |
| M123 | Lepus alleni | Mearns, 1890 | Leporidae |   |   |
| M124 | Lepus californicus | Gray, 1837 | Leporidae |   |   |
| M125 | Macrotus californicus | Baird, 1858 | Phyllostomidae | Macrotus waterhousii | Davis &amp; Baker 1974 |
| M126 | Microtus mexicanus | (Saussure, 1861) | Cricetidae |   |   |
| M127 | Mus musculus | Linnaeus, 1758 | Muridae |   |   |
| M128 | Myotis californicus | (Audubon &amp; Bachman, 1842) | Vespertilionidae |   |   |
| M129 | Myotis thysanodes | Miller, 1897 | Vespertilionidae |   |   |
| M130 | Myotis velifer | (J. A. Allen, 1890) | Vespertilionidae |   |   |
| M131 | Neotamias cinereicollis | (J. A. Allen, 1890) | Sciuridae | Eutamias cinereicollis |   |
| M132 | Neotamias dorsalis | (Baird, 1855) | Sciuridae | Eutamias dorsalis; Tamias dorsalis |   |
| M133 | Neotamias quadrivittatus | (Say, 1823) | Sciuridae | Eutamias quadrivittatus |   |
| M134 | Neotoma albigula | Hartley, 1894 | Cricetidae |   |   |
| M135 | Neotoma leucodon | Merriam, 1894 | Cricetidae |   | Edwards, Fulhorst &amp; Bradley 2001 |
| M136 | Neotoma mexicana | Baird, 1855 | Cricetidae |   |   |
| M137 | Neotoma micropus | Baird, 1855 | Cricetidae |   |   |
| M138 | Neotoma stephensi | Goldman, 1905 | Cricetidae |   |   |
| M139 | Notiosorex crawfordi | (Coues, 1877) | Soricidae |   |   |
| M140 | Onychomys arenicola | Mearns, 1896 | Cricetidae |   | Hinesley 1979 |
| M141 | Onychomys leucogaster | (Wied-Neuwied, 1841) | Cricetidae |   |   |
| M142 | Onychomys torridus | (Coues, 1874) | Cricetidae |   |   |
| M143 | Otospermophilus variegatus | (Erxleben, 1777) | Sciuridae | Citellus variegatus; Spermophilus variegatus | Helgen et al. 2009 |
| M144 | Parastrellus hesperus | (H. Allen, 1864) | Vespertilionidae | Pipistrellus hesperus | Hoofer et al. 2006 |
| M145 | Perognathus amplus | Osgood, 1900 | Heteromyidae |   |   |
| M146 | Perognathus flavus | Baird, 1855 | Heteromyidae |   |   |
| M147 | Perognathus longimembris | (Coues, 1875) | Heteromyidae |   |   |
| M148 | Peromyscus boylii | (Baird, 1855) | Cricetidae | Peromyscus boylei |   |
| M149 | Peromyscus eremicus | (Baird, 1858) | Cricetidae |   |   |
| M150 | Peromyscus leucopus | (Rafinesque, 1818) | Cricetidae |   |   |
| M151 | Peromyscus merriami | Mearns, 1896 | Cricetidae |   |   |
| M152 | Peromyscus nasutus | (J. A. Allen, 1891) | Cricetidae | Peromyscus difficilis nasutus |   |
| M153 | Peromyscus truei | (Shufeldt, 1885) | Cricetidae |   |   |
| M154 | Reithrodontomys fulvescens | J. A. Allen, 1894 | Cricetidae |   |   |
| M155 | Reithrodontomys megalotis | (Baird, 1858) | Cricetidae |   |   |
| M156 | Reithrodontomys montanus | (Baird, 1855) | Cricetidae |   |   |
| M157 | Sciurus arizonensis | Coues, 1867 | Sciuridae |   |   |
| M158 | Sigmodon arizonae | Mearns, 1890 | Cricetidae |   | Zimmerman 1970 |

… (13 more rows in the original file)
