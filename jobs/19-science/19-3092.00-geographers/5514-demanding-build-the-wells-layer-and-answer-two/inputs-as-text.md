# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DLSA\_drywell\_sites\_R2.dxf

[Open the file](inputs/DLSA_drywell_sites_R2.dxf) · CAD drawing (DXF), 22 KB

```
Drawing with 40 objects on the layers 0, Defpoints, SITE-BNDY-R2, SITE-BNDY-R1, DRYWELL, SITE-TEXT, STREET-CL
Text in the drawing:
DL-1
DL-2
DL-3
DL-4
DL-5
DL-6
DL-2 (R1)
DL-6 (R1)
```

## GIS\_data\_standard\_3.docx

[Open the file](inputs/GIS_data_standard_3.docx) · Word document, 37 KB

#### GIS Data Standard 3: Wells

Harbor Plain Water Users Association. Adopted September 9, 2025.

##### 1. The layer

- GeoPackage, one point layer named wells, EPSG:2229 (NAD83, California Zone 5, US survey feet).

- One record for each well that has ever been drilled. Each casing of a nest is its own record. A well appears once however many sources mention it.

- A well keeps its record after it is destroyed.

- Leave a field null where there is nothing to support a value.

##### 2. Fields

| Field                                      | Type         | Content                                                                                                                       |
|--------------------------------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------|
| WELL_ID                                    | text         | State Well Number in the 13-character form, as 04S13W08J001S. Where the State has issued none, the owner's name for the well. |
| ALT_IDS                                    | text         | Every other number or name the well goes by in our sources, separated by semicolons                                           |
| OWNER, OWNER_WELL                          | text         | Present or last known owner, and the owner's name for the well                                                                |
| STATUS                                     | text         | ACTIVE, MONITORING, IDLE (kept for future use), ABANDONED (out of use, not destroyed), DESTROYED                              |
| YEAR, DEPTH, CASING_IN, PERF_TOP, PERF_BOT | number       | Year drilled; feet below ground; inches                                                                                       |
| AQUIFER                                    | text         | Gaspur, Gage, Lynwood, Silverado, or a combination                                                                            |
| E_FT, N_FT                                 | number       | Same position as the geometry                                                                                                 |
| POS_SRC                                    | text         | Where the position came from                                                                                                  |
| POS_CLASS                                  | integer      | See section 3                                                                                                                 |
| GSE_88, RPE_88                             | number       | Ground and present reference point elevation, feet NAVD88                                                                     |
| EL_SRC, EL_ACC                             | text, number | Where the elevation came from; accuracy, plus or minus feet                                                                   |
| PUBLIC_SUPPLY                              | Y / N        | Y for a well that feeds a drinking water system                                                                               |
| SOURCES                                    | text         | Card, visit, survey point and permit numbers used                                                                             |
| NOTES                                      | text         | Anything the next person has to know                                                                                          |

##### 3. Position classes

| Class | Position is good to |
|-------|---------------------|
| 1     | 3 feet              |
| 2     | 25 feet             |
| 3     | 100 feet            |
| 4     | worse than 100 feet |

##### 4. Who may have what

- Well construction, status, ownership and water levels may go to anyone who asks.

- The position of an active public supply well goes only to holders of a signed data sharing agreement. For everyone else give the section, township and range and nothing closer: no coordinates, no street, no tract letter, no distance or bearing.

- Agreements in force: Dominguez Lateral Stormwater Authority (DSA-24-07), Harbor Plain Municipal Utilities (DSA-23-02), Bixby Slough Mutual Water Co. (DSA-23-03). Membership in the Association is not an agreement.

## control\_and\_bench\_marks.pdf

[Open the file](inputs/control_and_bench_marks.pdf) · PDF, 4 KB

```
HPWUA CB-1, Control and Bench Marks
Page 1
Control and Bench Marks, Harbor Plain
HPWUA reference sheet CB-1, rev. March 2016. Compiled from county and agency data sheets by Logan
Drummond.
Horizontal
US survey feet. NAD83 values are NAD83(2011) epoch 2010.00.
Mark
NAD27 Zone 7 E
NAD27 Zone 7 N
NAD83 Zone 5 E
NAD83 Zone 5 N
NAD83 latitude
NAD83 longitude
CARSON 3
4212510.58
4049869.54
6485971.63
1759928.05
33.8281287
-118.2492237
BIXBY 2
4220677.30
4040636.38
6494108.25
1750667.48
33.8027350
-118.2223668
DEL AMO
4222564.48
4060269.32
6496060.29
1770295.08
33.8566795
-118.2160806
LOMITA
4201719.55
4040299.16
6475148.45
1750392.89
33.8018490
-118.2847696
ALAMEDA RR
4228649.98
4050840.45
6502114.96
1760845.75
33.8307486
-118.1960783
PCH 14
4208517.75
4036210.14
6481933.47
1746281.18
33.7906017
-118.2624019
SLIP 5
4208440.23
4029410.25
6481833.47
1739481.18
33.7719160
-118.2626725
ANAHEIM 7
4215727.86
4033034.13
6489133.47
1743081.18
33.7818581
-118.2386818
Vertical
Feet. The 1946, 1955, 1969 and 1978 columns are the levelled elevations of those years on the sea level datum of
1929 (NGVD29). The 2015 columns are NAVD88 by levelling and NAD83(2011) ellipsoid height by static GNSS.
Mark
1946
1955
1969
1978
NAVD88 (2015)
Ellipsoid ht (2015)
CARSON 3
27.23
27.25
27.22
27.23
29.76
-87.90
BIXBY 2
20.25
20.06
19.83
19.80
22.34
-95.60
DEL AMO
34.53
34.53
34.52
34.53
37.11
-80.39
LOMITA
21.06
21.05
21.05
21.07
23.56
-94.24
ALAMEDA RR
26.04
26.05
26.02
26.04
28.60
-89.17
PCH 14
13.13
12.75
12.23
12.20
14.71
-103.24
SLIP 5
11.12
10.19
8.94
8.92
11.41
-106.70
ANAHEIM 7
25.87
22.79
18.60
18.58
21.08
-97.00
Descriptions
Mark
Setting
CARSON 3
Brass disk in curb, NE return, stamped 1939
BIXBY 2
Brass disk in headwall of storm drain
DEL AMO
Punched bolt in base of signal pole
LOMITA
Disk in monument well, centerline
ALAMEDA RR
Disk in west abutment, grade separation
PCH 14
Disk in bridge rail, south side
SLIP 5
Disk in wharf apron, 40 ft from bulkhead
ANAHEIM 7
Disk in step of pump station
```

## county\_well\_permits\_extract.csv

[Open the file](inputs/county_well_permits_extract.csv) · CSV table, 3 KB

| PERMIT | TYPE | ISSUED | FINAL\_INSP | STATUS | STATE\_WELL\_NO | APPLICANT\_OWNER | LOCATION | CASINGS | CASING\_IN | DEPTH\_FT | YR\_DRILLED |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WD-88-0228 | DESTROY | 1988-06-13 | 1988-09-26 | FINALED | 4S/14W-12J01 | Warehouse developer | APN on file | 1 | 8 | 196 | 1959 |
| WD-89-0107 | DESTROY | 1989-02-14 | 1989-08-21 | FINALED | 5S/13W-02D01 | Redevelopment parcel | APN on file | 1 | 8 | 250 | 1968 |
| WD-91-0093 | DESTROY | 1991-04-02 | 1991-05-20 | FINALED | 4S/13W-32J01 | Cerritos Slip Terminals LLC | Terminal tank farm, SW corner | 1 | 12 | 255 | 1934 |
| WD-91-0285 | DESTROY | 1991-01-18 | 1991-07-23 | FINALED | 4S/13W-04P01 | Harbor freeway widening | APN on file | 1 | 10 | 212 | 1935 |
| WD-92-0145 | DESTROY | 1992-04-14 | 1992-07-23 | FINALED | 4S/13W-13Q01 | Redevelopment parcel | APN on file | 1 | 10 | 370 | 1950 |
| WD-95-0197 | DESTROY | 1995-01-10 | 1995-09-23 | FINALED | 4S/14W-13Q01 | Warehouse developer | APN on file | 1 | 10 | 402 | 1968 |
| WD-96-0202 | DESTROY | 1996-05-15 | 1996-07-20 | FINALED | 4S/13W-05C01 | Warehouse developer | APN on file | 1 | 14 | 590 | 1929 |
| WD-98-0211 | DESTROY | 1998-03-16 | 1998-04-29 | FINALED | 4S/13W-05G02 | Figueroa Trailer Storage | Figueroa St n/o Del Amo, trailer yard | 1 | 14 | 410 | 1951 |
| WD-01-0264 | DESTROY | 2001-02-19 | 2001-07-24 | FINALED | 4S/14W-36K01 | Redevelopment parcel | APN on file | 1 | 12 | 250 | 1943 |
| WD-01-0313 | DESTROY | 2001-05-15 | 2001-08-20 | FINALED | 4S/13W-16C01 | Warehouse developer | APN on file | 1 | 8 | 214 | 1953 |
| WC-02-0054 | CONSTRUCT | 2002-01-22 | 2002-04-12 | FINALED | 4S/13W-01H02 | Sepulveda Growers Cooperative | SGC Block 9 | 1 | 16 | 234 | 2002 |
| WD-02-0132 | DESTROY | 2002-03-11 | 2002-08-22 | FINALED | 5S/13W-01F01 | Harbor freeway widening | APN on file | 1 | 14 | 338 | 1927 |
| WD-02-0204 | DESTROY | 2002-02-11 | 2002-09-24 | FINALED | 4S/13W-07N02 | School district | APN on file | 1 | 8 | 358 | 1963 |
| WD-02-0234 | DESTROY | 2002-03-15 | 2002-08-28 | FINALED | 4S/13W-02F01 | Warehouse developer | APN on file | 1 | 12 | 206 | 1958 |
| WC-03-0166 | CONSTRUCT | 2003-02-11 | 2003-06-30 | FINALED | 4S/14W-36C01 | Watson Junction Refining Co. | Refinery, west field | 1 | 10 | 768 | 2003 |
| WD-03-0088 | DESTROY | 2003-02-10 | 2003-03-07 | FINALED | 4S/13W-11L01 | Sepulveda Growers Cooperative | SGC Block 5, near old house | 1 | 10 | 240 | 1929 |
| WD-03-0138 | DESTROY | 2003-05-19 | 2003-09-21 | FINALED | 4S/13W-04N01 | School district | APN on file | 1 | 14 | 190 | 1953 |
| WD-05-0379 | DESTROY | 2005-06-18 | 2005-07-24 | FINALED | 5S/13W-05H01 | Harbor freeway widening | APN on file | 1 | 12 | 194 | 1968 |
| WD-08-0190 | DESTROY | 2008-06-10 | 2008-08-26 | FINALED | 4S/13W-35K01 | School district | APN on file | 1 | 8 | 228 | 1928 |
| WD-09-0417 | DESTROY | 2009-06-22 |   | EXPIRED | 4S/13W-05G01 | Figueroa Trailer Storage | Figueroa St n/o Del Amo, trailer yard | 1 | 12 | 286 | 1936 |
| WD-16-0162 | DESTROY | 2016-03-11 | 2016-07-22 | FINALED | 4S/13W-29D01 | Warehouse developer | APN on file | 1 | 14 | 216 | 1964 |
| WD-17-0302 | DESTROY | 2017-05-08 | 2017-06-14 | FINALED |   | Lomita Dye Works (in dissolution) | Normandie Ave plant, rear lot | 1 | 8 | 310 | 1971 |
| WC-22-0140 | CONSTRUCT | 2022-04-10 | 2022-06-02 | FINALED |   | HPWUA | MW-8 | 1 | 4 | 208 | 2022 |
| WC-22-0157 | CONSTRUCT | 2022-04-11 | 2022-06-03 | FINALED |   | HPWUA | MW-9 | 1 | 4 | 118 | 2022 |
| WC-22-0174 | CONSTRUCT | 2022-04-12 | 2022-06-04 | FINALED |   | HPWUA | MW-10 | 1 | 4 | 234 | 2022 |
| WD-22-0129 | DESTROY | 2022-08-15 | 2022-09-21 | FINALED | 4S/13W-24F01 thru F03 | HPWUA | Alameda St easement, MW-4 nest (3 casings) | 3 | 2 | 110/220/370 | 1996 |
| WC-23-0191 | CONSTRUCT | 2023-04-13 | 2023-06-05 | FINALED |   | HPWUA | MW-11 | 1 | 4 | 136 | 2023 |
| WD-25-0201 | DESTROY |   |   | APPLIED | 4S/13W-33B01 | Wilmington Salvage &amp; Scrap | Salvage yard, wash rack | 1 | 10 | 342 | 1963 |

## field\_visits\_2023-2025.xlsx

[Open the file](inputs/field_visits_2023-2025.xlsx) · Excel workbook, 10 KB

**Sheet: Visits**

| VISIT | DATE | UNIT | WELL AS TAGGED | LAT | LON | EST\_ACC\_FT | STICKUP\_FT | CASING\_IN | SOUNDED\_FT | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|
| V001 | 2023-05-16 | A | Bixby Mut Well 6 | 33.7851 | -118.2 | 7.4 | 0.92 | 10 |   | Pump running. |
| V002 | 2023-05-16 | A | DH Golf No. 2 | 33.8477 | -118.226 | 3.5 | 1.2 | 12 |   | Submersible, flow meter ok. |
| V003 | 2023-09-20 | A | Harbor Cold Cooling well | 33.7869 | -118.252 | 5.8 | 1 | 10 |   | Not pumping. Access through dock 3. |
| V004 | 2023-09-20 | A | Harbor Cold Deep well | 33.7773 | -118.262 | 5.2 | 1.1 | 14 |   | Standby. Sounding port ok. |
| V005 | 2023-09-20 | A | Harbor Cold Old ice plant well | 33.775 | -118.259 | 4.5 | 0.8 | 12 |   | Sounding tube only, pump gone. |
| V006 | 2023-09-21 | A | 4/13-33B1 | 33.785 | -118.24 | 5.1 | 0.6 | 10 |   | Casing bent, cap rusted on. Cannot sound. |
| V007 | 2023-09-21 | A | Wilmington Salvage MW-1 | 33.7853 | -118.26 | 7 | 1.9 | 4 |   | Locking cap, good. |
| V008 | 2024-03-11 | B | 4/13-17J1 | 33.82 | -118.254 | 4.7 | 0.3 | 8 |   | Open casing, rag stuffed in top. |
| V009 | 2024-03-11 | B | Bixby Mut Well 3 | 33.8334 | -118.297 | 7.7 | 2 | 10 |   | Locked, no access to sounding port. |
| V010 | 2024-03-11 | B | Green Mdws GM-1 | 33.8073 | -118.243 | 5.2 | 1.01 | 16 |   | Locked, no access to sounding port. |
| V011 | 2024-03-11 | B | MW-8 | 33.7957 | -118.274 | 6.4 | 2 | 4 |   | New well, State number applied for. |
| V012 | 2024-03-11 | B | Refinery WJ-6 | 33.8364 | -118.226 | 6.3 | 1.45 | 12 |   | Oil on the pad. |
| V013 | 2024-03-11 | B | SGC Block 3 | 33.7862 | -118.292 | 5.1 | 2.24 | 12 |   | Oil on the pad. |
| V014 | 2024-03-12 | B | 4/13-16E1 | 33.8242 | -118.249 | 3.9 | 0.3 | 8 | 88 | Open casing, rag stuffed in top. |
| V015 | 2024-03-12 | B | HPMU L-05 | 33.8262 | -118.263 | 5.7 | 1.63 | 14 |   | Gate code changed, see office. |
| V016 | 2024-03-12 | B | Refinery WJ-1 | 33.8364 | -118.261 | 4.4 | 2.56 | 16 |   | Locked, no access to sounding port. |
| V017 | 2024-03-12 | B | no tag | 33.8539 | -118.256 | 6.7 | 0.9 | 12 |   | Old 12 in. steel csg in weeds behind trailer storage, plate tack-welded over top. No tag. Matches card for 5G1. |
| V018 | 2024-03-13 | B | 4/13-25F1 | 33.7961 | -118.191 | 7.8 | 0.3 | 12 | 88 | Cap bolted on, not sealed. |
| V019 | 2024-03-13 | B | SGC Block 6 | 33.8358 | -118.212 | 6.1 | 1.8 | 12 |   | Vertical turbine, running. SGC Block 6. |
| V020 | 2024-03-14 | B | 4/13-20L1 | 33.808 | -118.261 | 6.1 | 0.3 | 12 | 88 | Cap bolted on, not sealed. |
| V021 | 2024-03-14 | B | 4/13-22H1 | 33.8104 | -118.22 | 4.9 | 0.3 | 8 | 143 | Casing at grade under steel plate. |
| V022 | 2024-03-14 | B | Bixby Mut Well 8 | 33.7981 | -118.2 | 3.4 | 0.96 | 16 |   | Sounding port ok. |
| V023 | 2024-03-14 | B | HPMU L-02 obs | 33.779 | -118.237 | 7.4 | 1.7 | 6 |   | Obs well in L-02 yard. Locked. |
| V024 | 2024-03-14 | B | SGC South 1 | 33.7711 | -118.205 | 4.1 | 1.63 | 10 |   | Good condition. |
| V025 | 2024-03-14 | B | SGC South 2 | 33.7795 | -118.263 | 4.3 | 1.5 | 12 |   | Running. SGC South 2. |
| V026 | 2024-03-27 | B | SGC Block 9 | 33.853 | -118.186 | 3.2 | 0.98 | 16 |   | Sounding port ok. |
| V027 | 2024-07-18 | A | Bixby Mut Well 10 | 33.7659 | -118.189 | 3.1 | 1.09 | 10 |   | Gate code changed, see office. |
| V028 | 2024-07-18 | A | CST-5 | 33.7758 | -118.252 | 7.8 | 0.35 | 5 |   | Wellhead rebuilt since last visit, new traffic box. Casing much shorter than on the survey sheet. |
| V029 | 2024-07-18 | A | Green Mdws GM-4 | 33.7713 | -118.226 | 7 | 2.37 | 12 |   | Pump off. |
| V030 | 2024-10-08 | A | HPMU L-01 | 33.8343 | -118.241 | 4.7 | 2.49 | 16 |   | Pump off. |
| V031 | 2024-10-08 | A | MW-9 | 33.7663 | -118.214 | 3.8 | 2.1 | 4 |   | New well, State number applied for. |
| V032 | 2025-02-19 | A | Refinery WJ-5 | 33.7844 | -118.296 | 4 | 1.24 | 10 |   | New paint on discharge. |
| V033 | 2025-02-19 | A | old dye works well | 33.8089 | -118.276 | 6.8 | 0.4 | 12 | 212 | 12 in. steel csg, loose steel plate on top, open below. Sounded to 212, soft bottom. Dye works bldg is gone. |
| V034 | 2025-02-20 | B | MW-10 | 33.7977 | -118.271 | 6.2 | 2.2 | 4 |   | New well, State number applied for. |
| V035 | 2025-06-11 | A | CST-6 | 33.7753 | -118.247 | 5.3 |   | 5 |   | Contractor had just cut csg down for new pad and box. Concrete wet, could not get at it. No stickup taken. |
| V036 | 2025-06-11 | A | MW-11 | 33.8306 | -118.213 | 6.6 | 2.3 | 4 |   | New well, State number applied for. |

**Sheet: Daily log**

| DATE | CREW | UNIT | CHECK MARK | CHECK LAT | CHECK LON | WELLS VISITED | REMARKS |
|---|---|---|---|---|---|---|---|
| 2023-05-16 | Austin / Baker | A | BIXBY 2 | 33.8027 | -118.222 | 2 | Parked at pro shop. |
| 2023-09-20 | Austin / Baker | A | CARSON 3 | 33.8281 | -118.249 | 3 | Cold storage escort 45 min late. |
| 2023-09-21 | Austin / Baker | A | BIXBY 2 | 33.8027 | -118.222 | 2 | Dogs at salvage yard. |
| 2024-03-11 | Austin / Baker | B | BIXBY 2 | 33.8027 | -118.222 | 6 | Unit B first day back from the dealer. |
| 2024-03-12 | Austin / Baker | B | CARSON 3 | 33.8281 | -118.248 | 4 |   |
| 2024-03-13 | Austin / Baker | B | CARSON 3 | 33.8281 | -118.248 | 2 | Rain till 10. |
| 2024-03-14 | Austin / Baker | B | BIXBY 2 | 33.8027 | -118.222 | 6 | Long day, two gates locked. |
| 2024-03-27 | Austin / Baker | B | CARSON 3 | 33.8281 | -118.249 | 1 | Data dictionary reloaded on B from A before leaving office. |
| 2024-07-18 | Austin / Alvarado | A | CARSON 3 | 33.8281 | -118.249 | 3 | Hot. Tanker traffic. |
| 2024-10-08 | Austin / Alvarado | A | CARSON 3 | 33.8281 | -118.249 | 2 |   |
| 2025-02-19 | Austin / Alvarado | A | BIXBY 2 | 33.8027 | -118.222 | 2 | Flat tire. |
| 2025-02-20 | Austin / Alvarado | B | BIXBY 2 | 33.8027 | -118.222 | 1 |   |
| 2025-06-11 | Austin / Alvarado | A | CARSON 3 | 33.8281 | -118.249 | 2 | Terminal safety briefing 1 hr. |

## member\_well\_lists\_2025.xlsx

[Open the file](inputs/member_well_lists_2025.xlsx) · Excel workbook, 13 KB

**Sheet: Bixby Slough Mutual**

| Well | State Well No. | Yr drilled | Depth ft | Casing in | Status | Notes |
|---|---|---|---|---|---|---|
| Well 11 | 4S/13W-33C01S | 1994 | 780 | 16 | Active | 3 shifts in summer |
| Well 3 | 4S/14W-12P01S | 1940 | 884 | 10 | Active |   |
| Well 5 | 4S/13W-02H01S | 1952 | 340 | 12 | Active |   |
| Well 6 | 4S/13W-35A01S | 1971 | 624 | 10 | Standby |   |
| Well 8 | 4S/13W-26A01S | 1943 | 582 | 16 | Active |   |
| Well 9 | 4S/13W-24J01S | 1988 | 896 | 14 | Active |   |
| Well 10 | 5S/13W-01G01S | 1978 | 344 | 10 | Active |   |

**Sheet: HP Municipal Utilities**

| Facility | SWN | TD | Perfs | In service | Comments |
|---|---|---|---|---|---|
| L-07 | 4S/13W-29Q01S | 842 | 520-820 | Y |   |
| L-02 obs | 4S/13W-33J01S | 210 | 160-198 | obs |   |
| L-01 | 4S/13W-09K01S | 826 | 664-814 | N |   |
| L-03 | 4S/13W-19Q01S | 370 | 235-350 | N | Number is off by a tract, State will not change it |
| L-04 | 4S/13W-04L01S | 778 | 571-756 | Y |   |
| L-05 | 4S/13W-17F01S | 616 | 384-594 | Y |   |
| L-06 | 4S/13W-29C01S | 382 | 324-374 | Y |   |

**Sheet: Sepulveda Growers**

| Well | Drilled | Depth | Casing | State no. | Running? |
|---|---|---|---|---|---|
| Block 6 | 1987 | 360 | 12 | 4S/13W-11L2 | Y |
| South 2 | 1979 | 366 | 12 | 4S/13W-32F1 | Y |
| Block 1 | 1997 | 880 | 10 | 4S/13W-25B1 | Y |
| Block 3 | 1941 | 408 | 12 |   | Y |
| Block 9 | 2002 | 234 | 16 | 4S/13W-1H2 | Y |
| North 1 | 1978 | 200 | 12 |   | N |
| South 1 | 1994 | 202 | 10 | 5S/13W-2B1 | Y |

**Sheet: Green Meadows**

| Well ID | State Well No. | Year | Depth | Use |
|---|---|---|---|---|
| GM-2 | 4S/13W-24G1 | 1974 | 590 | Irrigation |
| GM-1 | 4S/13W-21L1 | 1975 | 352 | Irrigation |
| GM-3 | 4S/13W-25O1 | 1948 | 330 | Irrigation |
| GM-4 | 4S/13W-3C1 | 1953 | 640 | Irrigation |

**Sheet: Dominguez Hills Golf**

| Well | Depth | Year | State number | Remarks |
|---|---|---|---|---|
| No. 2 | 402 | 1981 | 4S/13W-03Q01 | in use |
| No. 1 | 202 | 1935 | 4S/13W-26H01 | in use |
| No. 3 | 414 | 1952 | 4S/13W-13F01 | in use |

**Sheet: Watson Junction Refining**

| Unit | State Well Number | Year | TD ft | Csg in | Top perf | Bottom perf | Status |
|---|---|---|---|---|---|---|---|
| WJ-4 | 4S/13W-16H01 | 1968 | 640 | 16 | 430 | 620 | Active |
| WJ-9 | 4S/13W-33K01 | 1966 | 388 | 12 | 280 | 372 | Standby |
| WJ-2 | 5S/13W-04D01 | 1957 | 468 | 14 | 180 | 450 | Standby |
| WJ-1 | 4S/13W-08L01 | 1941 | 386 | 16 | 328 | 368 | Active |
| WJ-3 | 4S/13W-11J01 | 1942 | 368 | 16 | 280 | 350 | Active |
| WJ-5 | 4S/14W-36C01 | 2003 | 768 | 10 | 540 | 750 | Active |
| WJ-6 | 4S/13W-10L01 | 1950 | 576 | 12 | 419 | 564 | Standby |
| WJ-7 |   | 1948 | 368 | 14 | 263 | 348 | Active |
| WJ-8 | 4S/13W-31Q01 | 1998 | 604 | 14 | 409 | 584 | Standby |

**Sheet: Cerritos Slip Terminals**

| Well | State Well Number | Installed | Depth ft | Screen top | Screen bottom | Zone |
|---|---|---|---|---|---|---|
| CST-1 | 4S/13W-32A01S | 1988 | 148 | 118 | 138 | Gaspur |
| CST-2 | 4S/13W-33E01S | 1988 | 236 | 196 | 226 | Gage |
| CST-3 | 4S/13W-32G01S | 1990 | 140 | 105 | 130 | Gaspur |
| CST-4 | 4S/13W-33F01S | 1991 | 132 | 98 | 122 | Gaspur |
| CST-5 | 4S/13W-33M01S | 1992 | 228 | 190 | 218 | Gage |
| CST-6 | 4S/13W-33P01S | 1993 | 142 | 108 | 132 | Gaspur |

**Sheet: HPWUA monitoring**

| Well | State Well Number | Installed | Depth ft | Screen top | Screen bottom | Zone | Status |
|---|---|---|---|---|---|---|---|
| MW-4A | 4S/13W-24F01S | 1996 | 110 | 80 | 105 | Gaspur | Destroyed |
| MW-4B | 4S/13W-24F02S | 1996 | 220 | 190 | 215 | Gage | Destroyed |
| MW-4C | 4S/13W-24F03S | 1996 | 370 | 340 | 365 | Lynwood | Destroyed |
| MW-7A | 4S/13W-33D01S | 1998 | 125 | 100 | 120 | Gaspur | Monitoring |
| MW-7B | 4S/13W-33D02S | 1998 | 232 | 205 | 225 | Gage | Monitoring |
| MW-7C | 4S/13W-33D03S | 1998 | 640 | 600 | 630 | Silverado | Monitoring |
| MW-1A | 4S/13W-04K01S | 1997 | 142 | 106 | 126 | Gaspur | Monitoring |
| MW-1B | 4S/13W-04K02S | 1997 | 220 | 190 | 210 | Gage | Monitoring |
| MW-1C | 4S/13W-04K03S | 1997 | 370 | 330 | 350 | Lynwood | Monitoring |
| MW-2A | 4S/13W-05Q01S | 1998 | 148 | 106 | 126 | Gaspur | Monitoring |
| MW-2B | 4S/13W-05Q02S | 1998 | 198 | 164 | 184 | Gage | Monitoring |
| MW-2C | 4S/13W-05Q03S | 1998 | 330 | 296 | 316 | Lynwood | Monitoring |
| MW-5A | 4S/13W-03G01S | 1999 | 122 | 84 | 104 | Gaspur | Monitoring |
| MW-5B | 4S/13W-03G02S | 1999 | 200 | 166 | 186 | Gage | Monitoring |
| MW-5C | 4S/13W-03G03S | 1999 | 352 | 320 | 340 | Lynwood | Monitoring |
| MW-3 | 4S/13W-31C01S | 2000 | 216 | 182 | 202 | Gage | Monitoring |
| MW-6 | 4S/13W-14B01S | 2001 | 194 | 156 | 176 | Gage | Monitoring |
| MW-8 |   | 2022 | 208 | 94 | 194 | Gage | Monitoring |
| MW-9 |   | 2022 | 118 | 55 | 110 | Gaspur | Monitoring |
| MW-10 |   | 2022 | 234 | 159 | 214 | Gage | Monitoring |
| MW-11 |   | 2023 | 136 | 74 | 114 | Gaspur | Monitoring |

**Sheet: Others**

| Owner | Well | State no. | Year | Depth | Casing | What owner told us, 2025 |
|---|---|---|---|---|---|---|
| Lomita Dye Works | Plant well 1 | 4S/13W-19G1 | 1938 | 640 | 12 | Well destroyed 2017 under county permit |
| Harbor Cold Storage Co. | Cooling well | 4S/13W-28N1 | 1978 | 252 | 10 | Standby |
| Harbor Cold Storage Co. | Old ice plant well | 4S/13W-32Q1 | 1939 | 246 | 12 | Measured by HPWUA |
| Wilmington Salvage &amp; Scrap | MW-1 | 4S/13W-32B1 | 1984 | 138 | 4 | Monitoring |
| Harbor Cold Storage Co. | Deep well | 4S/13W-32L1 | 1941 | 612 | 14 | Standby, keep |
| Wilmington Salvage &amp; Scrap | Wash rack | 4S/13W-33B1 | 1963 | 342 | 10 | Not used, would like it gone |

## projected\_sections.geojson

[Open the file](inputs/projected_sections.geojson) · map data, 14 KB

```
{"type": "FeatureCollection", "name": "Projected sections, NAD83", "features": [{"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 1, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2001097, 33.859188], [-118.2000615, 33.8446002], [-118.1826987, 33.8445073], [-118.1826717, 33.8591176], [-118.2001097, 33.859188]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 2, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2174044, 33.8591501], [-118.2173408, 33.8445091], [-118.2000615, 33.8446002], [-118.2001097, 33.859188], [-118.2174044, 33.8591501]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 3, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2348884, 33.8591932], [-118.2347067, 33.8446364], [-118.2173408, 33.8445091], [-118.2174044, 33.8591501], [-118.2348884, 33.8591932]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 4, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2521212, 33.8591913], [-118.2521424, 33.8446859], [-118.2347067, 33.8446364], [-118.2348884, 33.8591932], [-118.2521212, 33.8591913]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 5, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.269489, 33.8591464], [-118.2695442, 33.8446674], [-118.2521424, 33.8446859], [-118.2521212, 33.8591913], [-118.269489, 33.8591464]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 6, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2869985, 33.8591646], [-118.287073, 33.8445655], [-118.2695442, 33.8446674], [-118.269489, 33.8591464], [-118.2869985, 33.8591646]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 7, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.287073, 33.8445655], [-118.2870953, 33.8301534], [-118.2696933, 33.8300923], [-118.2695442, 33.8446674], [-118.287073, 33.8445655]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 8, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2695442, 33.8446674], [-118.2696933, 33.8300923], [-118.2521927, 33.830046], [-118.2521424, 33.8446859], [-118.2695442, 33.8446674]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 9, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2521424, 33.8446859], [-118.2521927, 33.830046], [-118.2349023, 33.8300943], [-118.2347067, 33.8446364], [-118.2521424, 33.8446859]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 10, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2347067, 33.8446364], [-118.2349023, 33.8300943], [-118.2175131, 33.8300206], [-118.2173408, 33.8445091], [-118.2347067, 33.8446364]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 11, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2173408, 33.8445091], [-118.2175131, 33.8300206], [-118.2000281, 33.8301926], [-118.2000615, 33.8446002], [-118.2173408, 33.8445091]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 12, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2000615, 33.8446002], [-118.2000281, 33.8301926], [-118.1826825, 33.830021], [-118.1826987, 33.8445073], [-118.2000615, 33.8446002]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 13, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2000281, 33.8301926], [-118.1999512, 33.8156195], [-118.1825128, 33.8156021], [-118.1826825, 33.830021], [-118.2000281, 33.8301926]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 14, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2175131, 33.8300206], [-118.217302, 33.8155258], [-118.1999512, 33.8156195], [-118.2000281, 33.8301926], [-118.2175131, 33.8300206]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 15, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2349023, 33.8300943], [-118.2347555, 33.8155222], [-118.217302, 33.8155258], [-118.2175131, 33.8300206], [-118.2349023, 33.8300943]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 16, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2521927, 33.830046], [-118.2522065, 33.8156458], [-118.2347555, 33.8155222], [-118.2349023, 33.8300943], [-118.2521927, 33.830046]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 17, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2696933, 33.8300923], [-118.2696971, 33.8156539], [-118.2522065, 33.8156458], [-118.2521927, 33.830046], [-118.2696933, 33.8300923]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 18, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2870953, 33.8301534], [-118.286992, 33.8155433], [-118.2696971, 33.8156539], [-118.2696933, 33.8300923], [-118.2870953, 33.8301534]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 19, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.286992, 33.8155433], [-118.2870708, 33.8010192], [-118.269591, 33.8010243], [-118.2696971, 33.8156539], [-118.286992, 33.8155433]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 20, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2696971, 33.8156539], [-118.269591, 33.8010243], [-118.2521381, 33.8010779], [-118.2522065, 33.8156458], [-118.2696971, 33.8156539]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 21, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2522065, 33.8156458], [-118.2521381, 33.8010779], [-118.2348463, 33.8010214], [-118.2347555, 33.8155222], [-118.2522065, 33.8156458]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 22, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2347555, 33.8155222], [-118.2348463, 33.8010214], [-118.2174253, 33.8010953], [-118.217302, 33.8155258], [-118.2347555, 33.8155222]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 23, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.217302, 33.8155258], [-118.2174253, 33.8010953], [-118.2000023, 33.8010553], [-118.1999512, 33.8156195], [-118.217302, 33.8155258]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 24, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.1999512, 33.8156195], [-118.2000023, 33.8010553], [-118.1825589, 33.8011537], [-118.1825128, 33.8156021], [-118.1999512, 33.8156195]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 25, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2000023, 33.8010553], [-118.1999217, 33.7865238], [-118.1826773, 33.7866867], [-118.1825589, 33.8011537], [-118.2000023, 33.8010553]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 26, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2174253, 33.8010953], [-118.2173114, 33.7865301], [-118.1999217, 33.7865238], [-118.2000023, 33.8010553], [-118.2174253, 33.8010953]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 27, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2348463, 33.8010214], [-118.2347211, 33.78668], [-118.2173114, 33.7865301], [-118.2174253, 33.8010953], [-118.2348463, 33.8010214]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 28, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2521381, 33.8010779], [-118.2520967, 33.7865108], [-118.2347211, 33.78668], [-118.2348463, 33.8010214], [-118.2521381, 33.8010779]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 29, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.269591, 33.8010243], [-118.2696129, 33.7866532], [-118.2520967, 33.7865108], [-118.2521381, 33.8010779], [-118.269591, 33.8010243]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 30, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2870708, 33.8010192], [-118.2870691, 33.7866114], [-118.2696129, 33.7866532], [-118.269591, 33.8010243], [-118.2870708, 33.8010192]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 31, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2870691, 33.7866114], [-118.2870145, 33.7721393], [-118.2695878, 33.7720272], [-118.2696129, 33.7866532], [-118.2870691, 33.7866114]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 32, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2696129, 33.7866532], [-118.2695878, 33.7720272], [-118.2522007, 33.7720114], [-118.2520967, 33.7865108], [-118.2696129, 33.7866532]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 33, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2520967, 33.7865108], [-118.2522007, 33.7720114], [-118.2347026, 33.7721484], [-118.2347211, 33.78668], [-118.2520967, 33.7865108]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 34, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2347211, 33.78668], [-118.2347026, 33.7721484], [-118.2174551, 33.7721522], [-118.2173114, 33.7865301], [-118.2347211, 33.78668]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 35, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.2173114, 33.7865301], [-118.2174551, 33.7721522], [-118.1999719, 33.7720606], [-118.1999217, 33.7865238], [-118.2173114, 33.7865301]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R13W", "SEC": 36, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.1999217, 33.7865238], [-118.1999719, 33.7720606], [-118.1826266, 33.7720923], [-118.1826773, 33.7866867], [-118.1999217, 33.7865238]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R14W", "SEC": 1, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.3043309, 33.8590667], [-118.30446, 33.8446619], [-118.287073, 33.8445655], [-118.2869985, 33.8591646], [-118.3043309, 33.8590667]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R14W", "SEC": 12, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.30446, 33.8446619], [-118.3044887, 33.8300952], [-118.2870953, 33.8301534], [-118.287073, 33.8445655], [-118.30446, 33.8446619]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R14W", "SEC": 13, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.3044887, 33.8300952], [-118.3043867, 33.8156214], [-118.286992, 33.8155433], [-118.2870953, 33.8301534], [-118.3044887, 33.8300952]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R14W", "SEC": 24, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.3043867, 33.8156214], [-118.3044818, 33.8011249], [-118.2870708, 33.8010192], [-118.286992, 33.8155433], [-118.3043867, 33.8156214]]]}}, {"type": "Feature", "properties": {"TWP": "T4S", "RNG": "R14W", "SEC": 25, "MER": "San Bernardino"}, "geometry": {"type": "Polygon", "coordinates": [[[-118.3044818, 33.8011249], [-118.3044001, 33.7866675], [-118.2870691

… (the rest is in the original file)
```

## request\_Cerritos\_Slip\_2026-01-08.eml

[Open the file](inputs/request_Cerritos_Slip_2026-01-08.eml) · email, 1 KB

```
From: Beatriz Esposito <besposito@cerritosslip.com>
To: Susan Sorensen <ssorensen@harborplainwua.org>
Date: Thu, 08 Jan 2026 15:17:33 -0800
Subject: Groundwater around the terminal

Hi Susan,

We are setting our 2026 sampling budget and need to understand groundwater
levels around the terminal. Could the Association send us a table of every
well within half a mile (2,640 feet) of our property line that has a water
level from fall 2025? For each one I would like:

- well name or number, owner, and which aquifer it is open to
- coordinates, so we can drop them on our site plan
- the fall 2025 static water level as an elevation, NAVD88
- whether the water is standing above or below sea level

The last one matters most. We will pay for chloride sampling at every well
that is standing below sea level and leave the others alone this year.

Our property corners (latitude, longitude, NAD83), going around in order:

   1   33.777740   -118.254507
   2   33.777643   -118.248090
   3   33.778911   -118.246514
   4   33.782098   -118.246622
   5   33.782280   -118.251658
   6   33.781147   -118.254583

We have been a member since 1988, so I hope this is easy. I need it by
January 23 to make our budget meeting.

Thanks,
Beatriz Esposito
Environmental Manager
Cerritos Slip Terminals LLC
```

## request\_DLSA\_2026-01-07.eml

[Open the file](inputs/request_DLSA_2026-01-07.eml) · email, 1 KB

```
From: Danielle Lewis <dlewis@dominguezlateral.org>
To: Susan Sorensen <ssorensen@harborplainwua.org>
Date: Wed, 07 Jan 2026 09:42:10 -0800
Subject: Wells near the drywell sites (DSA-24-07)

Susan,

We have six candidate sites for the drywell program, DL-1 through DL-6. The
boundaries are in the DXF your office already has (DLSA_drywell_sites_R2.dxf).
It is state plane, NAD83 Zone 5, US survey feet. R2 replaces R1.

Our permit will not let us put stormwater into the ground within 500 feet of
a well unless that well has been destroyed. The 500 feet runs from the site
boundary, not from the drywells.

For each site please give us:

1. every well inside the 500 feet, with its State number, owner, depth, top
   perforation, status, coordinates and distance from the boundary
2. whether the site is clear

I have to name three sites to our board on February 19 and the packet closes
on February 12. Once they are named we order the rig, so I need to be able to
rely on what you send.

Our agreement number is DSA-24-07.

Danielle Lewis, PE
Program Engineer
Dominguez Lateral Stormwater Authority
```

## water\_levels\_2025.csv

[Open the file](inputs/water_levels_2025.csv) · CSV table, 4 KB

| WELL | DATE | DTW\_FT\_BELOW\_MP | CODE | REMARK |
|---|---|---|---|---|
| 04S13W03G001S | 2025-04-07 | 37.85 | S |   |
| 04S13W04K003S | 2025-04-07 | 63.05 | S |   |
| 04S13W04L001S | 2025-04-07 | 93.3 | S |   |
| 04S13W08L001S | 2025-04-07 | 50.72 | S |   |
| 04S13W09K001S | 2025-04-07 | 93.9 | S |   |
| 04S13W13F001S | 2025-04-07 | 52.3 | S |   |
| 04S13W26H001S | 2025-04-07 | 32.2 | S |   |
| 04S13W31Q001S | 2025-04-07 | 67.23 | S |   |
| 04S13W32F001S | 2025-04-07 | 35.3 | S |   |
| 04S13W32G001S | 2025-04-07 | 13.9 | S |   |
| 04S13W32Q001S | 2025-04-07 | 9.79 | S |   |
| 04S13W33D003S | 2025-04-07 | 48.17 | S |   |
| 04S13W33J001S | 2025-04-07 | 27.25 | S |   |
| 04S13W33M001S | 2025-04-07 | 13.27 | S |   |
| 05S13W02B001S | 2025-04-07 | 24.4 | S |   |
| 04S13W03G002S | 2025-04-08 | 49.83 | S |   |
| 04S13W03G003S | 2025-04-08 | 72.47 | S |   |
| 04S13W03Q001S | 2025-04-08 | 62.3 | S |   |
| 04S13W16H001S | 2025-04-08 | 76.59 | S |   |
| 04S13W24G001S | 2025-04-08 | 67.7 | S |   |
| 04S13W28N001S | 2025-04-08 | 17.24 | S |   |
| 04S13W29Q001S | 2025-04-08 | 44.3 | S |   |
| 04S13W32L001S | 2025-04-08 | 52.42 | S |   |
| 04S13W33C001S | 2025-04-08 | 50.0 | S |   |
| 04S13W33E001S | 2025-04-08 | 18.86 | S |   |
| 04S14W12P001S | 2025-04-08 | 81.1 | S |   |
| 04S13W01H002S | 2025-04-09 | 54.5 | S |   |
| 04S13W02H001S | 2025-04-09 | 65.2 | S |   |
| 04S13W05Q003S | 2025-04-09 | 59.15 | S |   |
| 04S13W07F001S | 2025-04-09 | 44.7 | S |   |
| 04S13W17F001S | 2025-04-09 | 76.2 | S |   |
| 04S13W21M001S | 2025-04-09 | 54.5 | S |   |
| 04S13W26A001S | 2025-04-09 | 67.7 | S |   |
| 04S13W31C001S | 2025-04-09 | 33.51 | S |   |
| 05S13W01G001S | 2025-04-09 | 48.9 | S |   |
| MW-10 | 2025-04-09 | 26.16 | S |   |
| MW-8 | 2025-04-09 | 27.44 | S |   |
| MW-9 | 2025-04-09 | 14.18 | S |   |
| 04S13W04K001S | 2025-04-10 | 39.08 | S |   |
| 04S13W05Q001S | 2025-04-10 | 38.74 | S |   |
| 04S13W11J001S | 2025-04-10 | 61.74 | S |   |
| 04S13W11L002S | 2025-04-10 | 57.4 | S |   |
| 04S13W14B001S | 2025-04-10 | 33.54 | S |   |
| 04S13W19Q001S | 2025-04-10 | 37.4 | S |   |
| 04S13W25B001S | 2025-04-10 | 76.0 | S |   |
| 04S13W29C001S | 2025-04-10 | 52.3 | S |   |
| 04S13W32A001S | 2025-04-10 | 18.02 | S |   |
| 04S13W32B001S | 2025-04-10 | 14.56 | S |   |
| 04S13W33D002S | 2025-04-10 | 26.09 | S |   |
| 04S13W33F001S | 2025-04-10 | 17.87 | S |   |
| 05S13W03C001S | 2025-04-10 | 60.1 | S |   |
| 04S13W04K002S | 2025-04-11 | 59.67 | S |   |
| 04S13W05Q002S | 2025-04-11 | 41.28 | S |   |
| 04S13W10L001S | 2025-04-11 | 66.54 | S |   |
| 04S13W21L001S | 2025-04-11 | 55.7 | S |   |
| 04S13W24J001S | 2025-04-11 | 66.7 | S |   |
| 04S13W25Q001S | 2025-04-11 | 39.6 | S |   |
| 04S13W33D001S | 2025-04-11 | 14.47 | S |   |
| 04S13W33K001S | 2025-04-11 | 31.85 | S |   |

… (74 more rows in the original file)

## well\_card\_index.xlsx

[Open the file](inputs/well_card_index.xlsx) · Excel workbook, 15 KB

**Sheet: Cards**

| CARD NO | STATE WELL NO | OWNER | OWNERS WELL | DRILLED | DEPTH FT | CSG IN | PERF FROM | PERF TO | AQUIFER | COORD E | COORD N | LOC | GND ELEV | ELEV BY | ELEV DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 4S/13W-26H1 | Dominguez Hills Country Club | No. 1 | 1935 | 202 | 10 | 103 | 188 | Gage | 4226292 | 4037529 | M | 13.4 | L | 1935 |
| 102 | 4S/14W-12P1 | Bixby Slough Mutual Water Co. | Well 3 | 1940 | 884 | 10 | 810 | 870 | Silverado | 4197546 | 4051799 | Q | 28.7 | L | 1940 |
| 103 | 4S/14W-36B1 | Sepulveda Growers Cooperative | Block 3 | 1941 | 408 | 12 | 326 | 386 | Lynwood | 4199245 | 4034584 | M | 19 | L | 1941 |
| 104 | 4S/13W-8L1 | Watson Land &amp; Cattle Co. | WL 11 | 1941 | 386 | 16 | 328 | 368 | Lynwood | 4208592 | 4052886 | M | 25.6 | L | 1941 |
| 105 | 4S/13W-26A1 | Bixby Slough Mutual Water Co. | Well 8 | 1943 | 582 | 16 | 367 | 562 | Silverado | 4227156 | 4038945 | M | 15 | Q | 1943 |
| 106 | 4S/13W-32J1 | Pacific Creosoting Co. | No. 1 | 1934 | 255 | 12 | 160 | 244 | Gage | 4211255 | 4031044 | M | 16.9 | L | 1934 |
| 107 | 4S/13W-11J1 | Watson Land &amp; Cattle Co. | WL 13 | 1942 | 368 | 16 | 280 | 350 | Lynwood | 4227002 | 4052119 | Q | 25 | Q | 1942 |
| 108 | 4S/13W-21M1 | Watson Land &amp; Cattle Co. | WL 17 | 1948 | 368 | 14 | 263 | 348 | Lynwood | 4212877 | 4041572 | Q | 21.2 | L | 1948 |
| 109 | 4S/13W-4H1 | Rancho Seco Nursery | House well | 1924 | 340 | 12 | 261 | 326 | Lynwood | 4216226 | 4059189 |   | 40 | Q | 1924 |
| 110 | 4S/13W-4L1 | City Dept. of Water | Lot 4 | 1948 | 778 | 10 | 571 | 756 | Silverado | 4214019 | 4058393 | M | 37.4 | L | 1948 |
| 111 | 4S/13W-32L1 | Harbor Cold Storage Co. | Deep well | 1941 | 612 | 14 | 440 | 596 | Silverado | 4208678 | 4031370 | M | 13 | L | 1941 |
| 112 | 4S/13W-1H1 | Sepulveda Growers Cooperative | Block 9 (old) | 1931 | 204 | 10 | 120 | 190 | Gage | 4231623 | 4058926 | M | 38.1 | L | 1931 |
| 113 | 4S/13W-4P1 | Watson Land &amp; Cattle Co. | No. 1 | 1935 | 212 | 10 | 144 | 194 | Gage | 4213860 | 4056364 | M | 35 | Q | 1935 |
| 114 | 4S/13W-25C1 | Weston Dairy | No. 3 | 1928 | 212 | 8 | 138 | 198 | Gage | 4228886 | 4039956 | M | 17.6 | L | 1928 |
| 115 | 4S/13W-22H1 | Weston Dairy | No. 1 | 1935 | 198 | 8 | 71 | 176 | Gage | 4221028 | 4043433 |   | 20 | Q | 1935 |
| 116 | 4S/13W-13Q1 | Carson Brick &amp; Tile | House well | 1950 | 370 | 10 | 240 | 350 | Lynwood | 4230365 | 4045411 | M | 27.5 | L | 1950 |
| 117 | 4S/13W-32Q1 | Harbor Cold Storage Co. | Old ice plant well | 1939 | 246 | 12 | 165 | 230 | Gage | 4209611 | 4030544 | M | 12.8 | L | 1946 |
| 118 | 5S/13W-3C1 | Green Meadows Cemetery Assn. | GM-4 | 1953 | 640 | 12 | 565 | 630 | Silverado | 4219484 | 4029173 | M | 15.3 | L | 1953 |
| 119 | 4S/13W-2H1 | Bixby Slough Mutual Water Co. | Well 5 | 1952 | 340 | 12 | 258 | 328 | Lynwood | 4226267 | 4058994 | M | 35 | Q | 1952 |
| 120 | 4S/13W-11L1 | Weston Dairy | House well | 1929 | 240 | 10 | 150 | 228 | Gage | 4224328 | 4052996 | M | 25 | Q | 1929 |
| 121 | 5S/13W-4D1 | Watson Junction Refining Co. | WJ-2 | 1957 | 468 | 14 | 180 | 450 | Gage/Lynwood | 4212633 | 4029460 | M | 13.7 | L | 1957 |
| 122 | 4S/13W-13F3 | Dominguez Hills Country Club |   | 1952 | 414 | 14 | 296 | 406 | Lynwood | 4229207 | 4048864 | M | 26 | L | 1952 |
| 123 | 4S/13W-25F1 | Rancho Seco Nursery |   | 1947 | 190 | 12 | 114 | 174 | Gage | 4229926 | 4038308 | Q | 15 | Q | 1947 |
| 124 | 4S/13W-10L1 | Watson Land &amp; Cattle Co. | WL 16 | 1950 | 576 | 12 | 419 | 564 | Silverado | 4219253 | 4052880 | Q | 29.5 | L | 1950 |
| 125 | 4S/13W-4G1 | Pacific Creosoting Co. | House well | 1920 | 410 | 12 | 338 | 388 | Lynwood | 4215271 | 4059666 |   | 40 | Q | 1920 |
| 126 | 4S/13W-27K1 | Pacific Creosoting Co. | Well | 1941 | 194 | 8 | 74 | 174 | Gage | 4220602 | 4037293 | M | 15 | Q | 1941 |
| 127 | 4S/13W-16K1 | Watson Land &amp; Cattle Co. | Field well | 1926 | 265 | 12 | 160 | 250 | Gage | 4214908 | 4047275 |   | 30 | Q | 1926 |
| 128 | 4S/13W-7N1 | Harbor Lumber Yards | Corral well | 1922 | 236 | 8 | 179 | 214 | Gage | 4201665 | 4051249 | T | 30 | Q | 1922 |
| 129 | 4S/13W-13F1 | Dominguez Hills Country Club | No. 3 | 1952 | 414 | 14 | 296 | 406 | Lynwood | 4229201 | 4048863 | M | 26 | L | 1952 |
| 130 |   | Moneta Poultry Assn. | No. 4 |   | 300 | 10 |   |   |   | 4203928 | 4045492 | M |   |   |   |
| 131 | 4S/14W-36K1 | Perry Street School Dist. | No. 1 | 1943 | 250 | 12 | 200 | 230 | Gage | 4199301 | 4031531 | Q | 16.9 | L | 1943 |
| 132 | 4S/13W-5C1 | Perry Street School Dist. | No. 2 | 1929 | 590 | 14 | 459 | 574 | Silverado | 4202818 | 4060847 | M | 31.7 | L | 1929 |
| 133 | 4S/13W-24N1 | Watson Land &amp; Cattle Co. | Well | 1936 | 242 | 8 | 149 | 234 | Gage | 4228192 | 4040723 | Q | 18 | L | 1936 |
| 134 | 4S/13W-25F1 | Moneta Poultry Assn. | Well | 1947 | 190 | 12 | 114 | 174 | Gage | 4229930 | 4038299 | Q | 15 | Q | 1947 |
| 135 | 4S/14W-12J1 | Del Amo Truck Farms | No. 1 | 1959 | 196 | 8 | 87 | 182 | Gage | 4199919 | 4052043 | M | 30.1 | L | 1959 |
| 136 | 4S/13W-35K1 | Harbor Lumber Yards | Plant well | 1928 | 228 | 8 | 156 | 216 | Gage | 4225353 | 4031041 | Q | 10 | Q | 1928 |
| 137 | 5S/13W-1F1 | Carson Brick &amp; Tile | No. 2 | 1927 | 338 | 14 | 243 | 328 | Lynwood | 4229435 | 4027959 | M | 10 | Q | 1927 |
| 138 | 4S/13W-5G1 | Sunny Acres Dairy | No. 1 | 1936 | 286 | 12 | 180 | 270 | Gage | 4210110 | 4059249 | M | 33.2 | L | 1936 |
| 139 | 4S/13W-25F2 | Keystone Carpet Mills | Well | 1954 | 232 | 12 | 156 | 216 | Gage | 4229468 | 4038066 | T | 16.3 | L | 1954 |
| 140 | 4S/13W-20C1 | Carson Brick &amp; Tile | Field well | 1936 | 208 | 8 | 135 | 200 | Gage | 4208290 | 4044665 |   | 21.8 | L | 1936 |
| 141 | 4S/13W-8L1 | Watson Junction Refining Co. |   | 1941 | 386 | 16 | 328 | 368 | Lynwood | 4208593 | 4052879 | M | 25.6 | L | 1941 |
| 145 | 4S/13W-17F1 | City Dept. of Water | Lot 5 | 1961 | 616 | 14 | 384 | 594 | Silverado | 4208162 | 4049159 | M | 22 | L | 1961 |
| 146 | 4S/13W-20L1 | Watson Land &amp; Cattle Co. | Well | 1953 | 380 | 12 | 310 | 360 | Lynwood | 4208730 | 4042568 | Q | 19.1 | L | 1953 |
| 147 | 4S/13W-13E1 | Union Packing Co. | Well | 1931 | 204 | 12 | 116 | 196 | Gage | 4228122 | 4048651 | T | 25 | Q | 1931 |
| 148 | 4S/13W-5G2 | Sunny Acres Dairy | No. 2 | 1951 | 410 | 14 | 330 | 396 | Lynwood | 4209455 | 4058949 | M | 32.8 | L | 1951 |
| 149 | 4S/13W-4N1 | Del Amo Truck Farms | No. 2 | 1953 | 190 | 14 | 142 | 172 | Gage | 4212778 | 4055961 | M | 35 | Q | 1953 |
| 150 | 4S/13W-4C1 | Sunny Acres Dairy | No. 1 | 1937 | 246 | 12 | 131 | 226 | Gage | 4213586 | 4060512 | T | 36.2 | L | 1937 |
| 151 | 4S/13W-11A1 | Watson Land &amp; Cattle Co. | House well | 1964 | 190 | 10 | 70 | 170 | Gage | 4227142 | 4055493 | M | 31.8 | L | 1964 |
| 152 | 4S/13W-17J1 | Weston Dairy | House well | 1936 | 194 | 8 | 136 | 176 | Gage | 4210707 | 4046918 | M | 25 | Q | 1936 |
| 153 | 4S/13W-25C2 | Keystone Carpet Mills |   | 1928 | 212 | 8 | 138 | 198 | Gage | 4228889 | 4039948 | M | 17.6 | L | 1928 |
| 154 | 4S/13W-9K1 | Harbor Plain Municipal Utilities | L-01 | 1966 | 826 | 16 | 664 | 814 | Silverado | 4215150 | 4052110 | M | 29.9 | L | 1966 |
| 155 | 4S/13W-20G1 | Union Packing Co. | Corral well | 1925 | 238 | 8 | 125 | 220 | Gage | 4209629 | 4043330 |   | 20 | Q | 1925 |
| 156 | 5S/13W-2D1 | Watson Land &amp; Cattle Co. | No. 2 | 1968 | 250 | 8 | 129 | 234 | Gage | 4222354 | 4028436 | M | 5.9 | L | 1968 |
| 157 | 4S/13W-2F1 | Watson Land &amp; Cattle Co. | House well | 1958 | 206 | 12 | 95 | 190 | Gage | 4224495 | 4058625 | Q | 32.3 | L | 1958 |
| 158 | 4S/13W-33K1 | Watson Junction Refining Co. | WJ-9 | 1966 | 388 | 12 | 280 | 372 | Lynwood | 4214745 | 4031378 | M | 16.1 | L | 1966 |
| 159 | 4S/13W-35A1 | Bixby Slough Mutual Water Co. | Well 6 | 1971 | 624 | 10 | 554 | 614 | Silverado | 4227432 | 4034208 | M | 15 | Q | 1971 |
| 160 | 4S/13W-7N2 | Harbor Lumber Yards |   | 1963 | 358 | 8 | 288 | 338 | Lynwood | 4201364 | 4051619 | M | 28.9 | L | 1963 |
| 161 | 4S/13W-16H1 | Watson Junction Refining Co. | WJ-4 | 1968 | 640 | 16 | 430 | 620 | Silverado | 4216721 | 4047985 | M | 28.2 | L | 1968 |
| 162 | 4S/13W-6K1 | Perry Street School Dist. | Field well | 1950 | 388 | 8 | 325 | 370 | Lynwood | 4204343 | 4057854 | T | 34.6 | L | 1950 |

… (26 more rows and more columns in the original file)

**Sheet: Key**

| Well card index, typed from the steel cabinet |   |
|---|---|
| Transcribed by Judy Bennett, March to June 2022. Typed as on the card, nothing corrected. |   |
| Column | What it is |
| COORD E, COORD N | California Coordinate System, Lambert, feet. Cards written before 1992 are on Zone 7. The last few (MW-4) are on the new system, Zone 5. |
| LOC | How the point was got. S = surveyed. M = scaled off the parcel maps, 1 inch = 200 feet. Q = scaled off the USGS 7.5-minute sheets. T = tract only. Blank = nothing written on the card. |
| GND ELEV | Ground at the well, feet, U.S.C. &amp; G.S. sea level datum of 1929 |
| ELEV BY | L = levelled from a bench mark. Q = read off the contours on the USGS 7.5-minute sheet. |
| ELEV DATE | Year the elevation was got |
| MP ABV GND | Measuring point above ground, feet. Blank = not on card. |
| PERF FROM, PERF TO | Top and bottom of perforations, feet below ground |
| CARD DATE | Year on the card. When land changed hands the office sometimes wrote a new card and left the old one in the drawer. |

## wellhead\_survey\_2019.pdf

[Open the file](inputs/wellhead_survey_2019.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Wellhead Survey 2019, Job 19-044
Page 1
Wellhead Survey 2019
Prepared for: Harbor Plain Water Users Association
Prepared by: Watkins Land Surveying, San Pedro
Job 19-044, report dated June 7, 2019
1. What was done
RTK GNSS position and height on 44 casings, May 13 to 17, 2019. Each casing was occupied twice, at least two
hours apart. Nested casings were shot separately. The mean of the two shots is reported. Agreement between shots
was 0.06 ft horizontal and 0.09 ft vertical or better.
2. Horizontal
NAD83(2011) epoch 2010.00, California Coordinate System of 1983, Zone 5, US survey feet. Grid values.
3. Vertical
Project heights are NAVD88, feet. Days 1, 2 and 4 were run from a base on CARSON 3 with the geoid model loaded.
Day 3 was run from a second base on BIXBY 2 in its own job file because of radio range. The table for each day is
the export from that day's job file.
4. What was measured
GS is natural ground or pad beside the casing. RP is the reference point for water-level measurements: the north side
of the casing lip or of the sounding tube, marked with a file notch. RP is below GS for casings finished in a flush vault.
5. Tables
Day 1, May 13, 2019
Pt
Well
Description
Northing
Easting
GS ht
RP ht
100
CARSON 3
check in, tablet
1759928.08
6485971.59
29.79
101
4/13-11J1
Watson WJ-3
1762186.28
6500492.48
28.21
30.21
102
4/13-16H1
Watson WJ-4
1758022.86
6490188.21
30.69
32.79
103
4/13-29Q1
Harbor L-07
1744967.74
6483363.11
16.28
18.68
104
4/13-33C1
Bixby Well 11
1744498.97
6487310.49
20.42
22.42
105
4/13-33D1
MW-7A
1744279.76
6485533.46
18.51
18.16
106
4/13-33D2
MW-7B
1744279.77
6485533.47
18.54
18.12
107
4/13-33D3
MW-7C
1744279.80
6485533.47
18.54
18.04
108
4/13-35A1
Bixby Well 6
1744219.02
6500837.69
17.36
18.28
199
CARSON 3
check out
1759928.03
6485971.68
29.72
Day 2, May 14, 2019
Pt
Well
Description
Northing
Easting
GS ht
RP ht
200
CARSON 3
check in, tablet
1759928.08
6485971.59
29.79
201
4/13-3G1
MW-5A
1769548.68
6493929.32
37.40
37.10
202
4/13-3G2
MW-5B
1769548.69
6493929.33
37.37
37.00
203
4/13-3G3
MW-5C
1769548.69
6493929.37
37.35
36.91
204
4/13-2H1
Bixby Well 5
1769009.52
6499762.60
35.66
36.93
205
4/13-1H2
Sepulveda Block 9
1768942.92
6505082.46
40.66
41.64
206
4/13-4K1
MW-1A
1768111.67
6487987.13
40.34
40.04
207
4/13-4K2
MW-1B
1768111.67
6487987.17
40.35
39.98
208
4/13-4K3
MW-1C
1768111.65
6487987.19
40.37
39.93
209
4/13-7F1
Sepulveda North 1
1764413.85
6476705.09
34.53
35.55

--- page 2 of 2 ---
Wellhead Survey 2019, Job 19-044
Page 2
Pt
Well
Description
Northing
Easting
GS ht
RP ht
210
4/13-14B1
MW-6
1759836.33
6499248.55
25.03
24.73
211
4/13-24G1
Green GM-2
1753519.89
6504006.60
28.19
29.79
212
4/13-21L1
Green GM-1
1752358.40
6487494.39
25.97
26.98
213
4/13-21M1
Watson WJ-7
1751668.79
6486298.19
23.48
25.76
214
4/13-29C1
Harbor L-06
1749483.91
6481991.08
16.03
18.42
215
4/14-36C1
Watson WJ-5
1744051.11
6471691.60
20.97
22.21
216
4/13-32A1
Cerritos CST-1
1743718.32
6484761.53
17.57
19.92
217
4/13-33E1
Cerritos CST-2
1743451.07
6485922.93
18.74
20.94
218
4/13-32G1
Cerritos CST-3
1743023.58
6483135.89
15.62
18.22
219
4/13-33M1
Cerritos CST-5
1740877.49
6485130.58
14.64
17.39
220
4/13-33P1
Cerritos CST-6
1740687.04
6486511.57
15.85
18.45
221
5/13-1G1
Bixby Well 10
1737248.08
6504112.91
11.19
12.28
299
CARSON 3
check out
1759928.03
6485971.68
29.72
Day 3, May 16, 2019
Pt
Well
Description
Northing
Easting
GS ht
RP ht
300
BIXBY 2
check in, tablet
1750667.51
6494108.21
-95.57
301
4/13-13F1
Dominguez No. 3
1758867.02
6502672.01
-89.26
-87.63
302
4/13-26H1
Dominguez No. 1
1747530.07
6499701.95
-102.44
-101.69
303
4/13-33F1
Cerritos CST-4
1742920.86
6487547.56
-98.03
-95.93
304
4/13-33K1
Watson WJ-9
1741434.56
6488134.09
-99.53
-98.13
305
5/13-4D1
Watson WJ-2
1739508.47
6486040.02
-105.12
-103.82
399
BIXBY 2
check out
1750667.46
6494108.30
-95.64
Day 4, May 17, 2019
Pt
Well
Description
Northing
Easting
GS ht
RP ht
400
CARSON 3
check in, tablet
1759928.08
6485971.59
29.79
401
4/13-4L1
Harbor L-04
1768435.61
6487513.98
39.97
41.77
402
4/13-5Q1
MW-2A
1766290.10
6482783.50
34.22
33.92
403
4/13-5Q2
MW-2B
1766290.14
6482783.56
34.24
33.87
404
4/13-5Q3
MW-2C
1766290.13
6482783.52
34.21
33.77
405
4/13-24J1
Bixby Well 9
1752251.83
6505502.61
26.63
27.98
406
4/13-19Q1
Harbor L-03
1751125.62
6478958.80
19.76
20.68
407
4/13-25B1
Sepulveda Block 1
1749727.77
6504027.11
21.47
22.97
408
4/13-25Q1
Green GM-3
1745992.74
6504082.98
20.43
22.55
409
4/13-31C1
MW-3
1743813.62
6476686.68
19.13
18.83
410
4/13-31Q1
Watson WJ-8
1740376.24
6477183.12
14.29
15.43
499
CARSON 3
check out
1759928.03
6485971.68
29.72
Alexander Watkins, PLS
Watkins Land Surveying
```
