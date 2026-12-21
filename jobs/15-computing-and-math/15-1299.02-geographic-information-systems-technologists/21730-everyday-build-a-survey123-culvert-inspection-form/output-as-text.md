# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CulvertInspection.xlsx

[Open the file](output/CulvertInspection.xlsx) · Excel workbook, 31 KB

**Sheet: survey**

| type | name | label | hint | required | required\_message | appearance | default | readonly | relevant | calculation | constraint | constraint\_message | choice\_filter | bind::type | bind::esri:fieldType |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| begin group | p1\_inspection | 1. Inspection |   |   |   | field-list |   |   |   |   |   |   |   |   |   |
| date | insp\_date | Date |   | yes |   |   | today() |   |   |   | int(decimal-date-time(.)) &lt;= int(decimal-date-time(today())) | The inspection date cannot be in the future. |   |   | esriFieldTypeDate |
| select\_one Inspector | inspector | Inspector |   | yes |   |   |   |   |   |   |   |   |   |   | esriFieldTypeString |
| select\_one InspType | insp\_type | Type of inspection |   | yes |   | horizontal |   |   |   |   |   |   |   |   | esriFieldTypeString |
| select\_one Flow | flow | Flow |   | yes |   | horizontal |   |   |   |   |   |   |   |   | esriFieldTypeString |
| end group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| begin group | p2\_culvert | 2. Culvert |   |   |   | field-list |   |   |   |   |   |   |   |   |   |
| select\_one Subdivision | sub | Subdivision |   | yes |   |   |   |   |   |   |   |   |   |   | esriFieldTypeString |
| select\_one Culvert | culvert\_id | Culvert | Milepost \| span x rise \| stream \| culvert no. If it is not on the list, call the office. | yes |   | minimal |   |   | string-length(\${sub}) &gt; 0 |   |   |   | sub\_code=\${sub} |   | esriFieldTypeString |
| calculate | inv\_type |   |   |   |   |   |   |   |   | pulldata('culverts','culv\_type','culvert\_id',\${culvert\_id}) |   |   |   |   | null |
| calculate | inv\_type\_name |   |   |   |   |   |   |   |   | pulldata('culverts','type\_name','culvert\_id',\${culvert\_id}) |   |   |   |   | null |
| calculate | inv\_rise |   |   |   |   |   |   |   |   | pulldata('culverts','rise\_in','culvert\_id',\${culvert\_id}) |   |   |   | int | null |
| calculate | inv\_year |   |   |   |   |   |   |   |   | pulldata('culverts','year\_built','culvert\_id',\${culvert\_id}) |   |   |   |   | null |
| calculate | inv\_last\_rating |   |   |   |   |   |   |   |   | pulldata('culverts','last\_rating','culvert\_id',\${culvert\_id}) |   |   |   |   | null |
| calculate | inv\_last\_date |   |   |   |   |   |   |   |   | pulldata('culverts','last\_date','culvert\_id',\${culvert\_id}) |   |   |   |   | null |
| calculate | inv\_remarks |   |   |   |   |   |   |   |   | pulldata('culverts','inv\_remarks','culvert\_id',\${culvert\_id}) |   |   |   |   | null |
| begin group | culvert\_info |   |   |   |   |   |   |   | string-length(\${culvert\_id}) &gt; 0 |   |   |   |   |   |   |
| note | n\_last | &lt;b&gt;Last rating: \${inv\_last\_rating}, on \${inv\_last\_date}&lt;/b&gt; |   |   |   |   |   |   | string-length(\${inv\_last\_date}) &gt; 0 |   |   |   |   |   | null |
| note | n\_last\_none | &lt;b&gt;Last rating: none in the inventory&lt;/b&gt; |   |   |   |   |   |   | string-length(\${culvert\_id}) &gt; 0 and string-length(\${inv\_last\_date}) = 0 |   |   |   |   |   | null |
| note | n\_year | Year built: \${inv\_year} |   |   |   |   |   |   | string-length(\${inv\_year}) &gt; 0 |   |   |   |   |   | null |
| note | n\_remarks | Inventory remarks: \${inv\_remarks} |   |   |   |   |   |   | string-length(\${inv\_remarks}) &gt; 0 |   |   |   |   |   | null |
| decimal | milepost | Milepost |   | yes |   |   |   | yes |   | pulldata('culverts','milepost','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeDouble |
| text | stream | Stream |   |   |   |   |   | yes |   | pulldata('culverts','stream','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeString |
| select\_one CulvertType | culv\_type | Type | Change it if this is not what is there. The barrel questions go by this. | yes |   | minimal |   |   |   | pulldata('culverts','culv\_type','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeString |
| integer | span\_in | Span (in) |   | yes |   |   |   | yes |   | pulldata('culverts','span\_in','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeInteger |
| integer | rise\_in | Rise, as built (in) | Change it if the pipe that is there was built to a different size. | yes |   |   |   |   |   | pulldata('culverts','rise\_in','culvert\_id',\${culvert\_id}) | . &gt; 0 | Has to be more than 0. |   |   | esriFieldTypeInteger |
| note | n\_changed | &lt;font color="#B45F06"&gt;&lt;b&gt;Changed from the inventory, which has: \${inv\_type\_name}, rise \${inv\_rise} in.&lt;/b&gt;&lt;/font&gt; If you did not mean to change it, set it back. |   |   |   |   |   |   | \${culv\_type} != \${inv\_type} or \${rise\_in} != \${inv\_rise} |   |   |   |   |   | null |
| integer | length\_ft | Length (ft) |   | yes |   |   |   | yes |   | pulldata('culverts','length\_ft','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeInteger |
| integer | barrels | Barrels |   | yes |   |   |   | yes |   | pulldata('culverts','barrels','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeSmallInteger |
| note | n\_barrels | Two barrels here. Report the worse one. |   |   |   |   |   |   | \${barrels} &gt; 1 |   |   |   |   |   | null |
| decimal | cover\_ft | Cover, base of rail to top (ft) |   |   |   |   |   | yes |   | pulldata('culverts','cover\_ft','culvert\_id',\${culvert\_id}) |   |   |   |   | esriFieldTypeDouble |
| select\_one YesNo | inv\_ok | Does the list match what is there? | If you changed the type or the rise above, answer No. | yes |   | horizontal |   |   |   |   |   |   |   |   | esriFieldTypeString |
| text | inv\_fix | What is different |   | yes |   | multiline |   |   | \${inv\_ok} = 'N' |   | string-length(.) &lt;= 255 | Keep it under 255 characters. |   |   | esriFieldTypeString |
| geopoint | location | Location | The pin starts where the inventory has the culvert. Leave it unless it is clearly in the wrong spot, then drag it. If you switch culverts after dragging it, check it again. | yes |   | press-to-locate |   |   |   | concat(pulldata('culverts','lat','culvert\_id',\${culvert\_id}), ' ', pulldata('culverts','lon','culvert\_id',\${culvert\_id})) |   |   |   |   |   |
| end group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| end group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| begin group | p3\_inlet | 3. Inlet |   |   |   | field-list |   |   |   |   |   |   |   |   |   |
| select\_one YesNo | inlet\_seen | Could the inlet be seen? | Answer No if it is under water, under ice or out of sight. | yes |   | horizontal |   |   |   |   |   |   |   |   | esriFieldTypeString |
| begin group | inlet\_items |   |   |   |   |   |   |   | \${inlet\_seen} = 'Y' |   |   |   |   |   |   |
| integer | inlet\_block | Blocked (%) | Enter 0 if it is clear. | yes |   |   |   |   |   |   | . &gt;= 0 and . &lt;= 100 | Enter a percent from 0 to 100. |   |   | esriFieldTypeSmallInteger |
| select\_multiple BlockMaterial | inlet\_matl | Blocked by what (all that apply) |   | yes |   | horizontal |   |   | \${inlet\_block} &gt; 0 |   |   |   |   |   | esriFieldTypeString |
| select\_one Headwall | inlet\_hw | Headwall |   | yes |   | horizontal |   |   |   |   |   |   |   |   | esriFieldTypeString |
| select\_one Rating | inlet\_rtg | Inlet rating |   | yes |   | horizontal |   |   |   |   |   |   |   | int | esriFieldTypeSmallInteger |
| end group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| end group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| begin group | p4\_barrel | 4. Barrel |   |   |   | field-list |   |   |   |   |   |   |   |   |   |
| select\_one YesNo | barrel\_seen | Could the barrel be seen? | Answer No if it is under water, under ice or out of sight. | yes |   | horizontal |   |   |   |   |   |   |   |   | esriFieldTypeString |
| begin group | barrel\_items |   |   |   |   |   |   |   | \${barrel\_seen} = 'Y' |   |   |   |   |   |   |
| note | n\_barrels2 | Two barrels here. Report the worse one. |   |   |   |   |   |   | \${barrels} &gt; 1 |   |   |   |   |   | null |
| decimal | rise\_meas | Rise, measured (in) | To the half inch, at the lowest spot. Leave blank if you cannot get to it with a rod. |   |   |   |   |   | \${culv\_type} = 'CMP' or \${culv\_type} = 'HDP' |   | . &gt; 0 | Has to be more than 0. |   |   | esriFieldTypeDouble |
| decimal | deflect\_pct | Deflection (%) |   |   |   |   |   | yes | (\${culv\_type} = 'CMP' or \${culv\_type} = 'HDP') and \${rise\_meas} &gt; 0 | if((\${rise\_in} - \${rise\_meas}) &gt; 0, round((\${rise\_in} - \${rise\_meas}) div \${rise\_in} \* 100, 1), 0) |   |   |   |   | esriFieldTypeDouble |
| decimal | joint\_gap | Widest joint gap (in) | Leave blank if you cannot get to it with a rod. |   |   |   |   |   | \${culv\_type} = 'CMP' or \${culv\_type} = 'RCP' or \${culv\_type} = 'CIP' or \${culv\_type} = 'HDP' |   | . &gt;= 0 | Cannot be less than 0. |   |   | esriFieldTypeDouble |
| select\_one Corrosion | corrosion | Corrosion |   | yes |   | horizontal |   |   | \${culv\_type} = 'CMP' or \${culv\_type} = 'CIP' |   |   |   |   |   | esriFieldTypeString |
| integer | stone\_disp | Stones shifted or missing (count) | Enter 0 if there are none. | yes |   |   |   |   | \${culv\_type} = 'SBX' |   | . &gt;= 0 | Cannot be less than 0. |   |   | esriFieldTypeSmallInteger |
| select\_one Cracking | cracking | Cracking / spalling |   | yes |   | horizontal |   |   | \${culv\_type} = 'RCP' or \${culv\_type} = 'CIP' or \${culv\_type} = 'CBX' |   |   |   |   |   | esriFieldTypeString |
| select\_one Decay | decay | Timber condition |   | yes |   | horizontal |   |   | \${culv\_type} = 'TBX' |   |   |   |   |   | esriFieldTypeString |
| note | n\_limit | &lt;b&gt;At \${deflect\_pct}% deflection, the highest barrel rating allowed is \${barrel\_max}.&lt;/b&gt; |   |   |   |   |   |   | \${deflect\_pct} &gt;= 5 |   |   |   |   |   | null |
| select\_one Rating | barrel\_rtg | Barrel rating |   | yes |   | horizontal |   |   |   |   | . &lt;= \${barrel\_max} | That is higher than the deflection table allows. Under 5.0%: 5. 5.0 to 9.9%: 4. 10.0 to 14.9%: 3. 15.0 to 19.9%: 2. 20.0% or more: 1. |   | int | esriFieldTypeSmallInteger |
| end group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (54 more rows and more columns in the original file)

**Sheet: choices**

| list\_name | name | label | sub\_code | at\_inl | at\_brl | at\_out | at\_emb |
|---|---|---|---|---|---|---|---|
| Inspector | GC | George Cunningham |   |   |   |   |   |
| Inspector | VA | Vernon Anderson |   |   |   |   |   |
| Inspector | MF | Mark Fisher |   |   |   |   |   |
| Inspector | CG | Christian Garrett |   |   |   |   |   |
| Inspector | KW | Kimberly Whitfield |   |   |   |   |   |
| InspType | ANN | Annual |   |   |   |   |   |
| InspType | HWE | After high water |   |   |   |   |   |
| InspType | FUP | Follow-up |   |   |   |   |   |
| Subdivision | SHM | Sherman Subdivision (Millinocket - Oakfield) |   |   |   |   |   |
| Subdivision | ASH | Ashland Subdivision (Oakfield - Ashland) |   |   |   |   |   |
| Subdivision | FSH | Fish River Subdivision (Ashland - Fort Kent) |   |   |   |   |   |
| Subdivision | HLT | Houlton Branch (Oakfield - Houlton) |   |   |   |   |   |
| CulvertType | CMP | Corrugated metal pipe |   |   |   |   |   |
| CulvertType | RCP | Reinforced concrete pipe |   |   |   |   |   |
| CulvertType | CIP | Cast iron pipe |   |   |   |   |   |
| CulvertType | HDP | Plastic pipe (HDPE) |   |   |   |   |   |
| CulvertType | CBX | Concrete box |   |   |   |   |   |
| CulvertType | SBX | Stone box |   |   |   |   |   |
| CulvertType | TBX | Timber box |   |   |   |   |   |
| YesNo | Y | Yes |   |   |   |   |   |
| YesNo | N | No |   |   |   |   |   |
| Flow | DRY | Dry |   |   |   |   |   |
| Flow | LOW | Low |   |   |   |   |   |
| Flow | NRM | Normal |   |   |   |   |   |
| Flow | HGH | High |   |   |   |   |   |
| Flow | SUB | Submerged |   |   |   |   |   |
| Flow | ICE | Iced in |   |   |   |   |   |
| BlockMaterial | SED | Sediment |   |   |   |   |   |
| BlockMaterial | DEB | Woody debris |   |   |   |   |   |
| BlockMaterial | BVR | Beaver work |   |   |   |   |   |
| BlockMaterial | ICE | Ice |   |   |   |   |   |
| BlockMaterial | BAL | Ballast / riprap |   |   |   |   |   |
| Headwall | NON | No headwall |   |   |   |   |   |
| Headwall | SND | Sound |   |   |   |   |   |
| Headwall | CRK | Cracked or settled |   |   |   |   |   |
| Headwall | FLD | Leaning or failed |   |   |   |   |   |
| Corrosion | NON | None |   |   |   |   |   |
| Corrosion | SRF | Surface rust |   |   |   |   |   |
| Corrosion | LOS | Section loss |   |   |   |   |   |
| Corrosion | PRF | Perforated |   |   |   |   |   |
| Cracking | NON | None |   |   |   |   |   |
| Cracking | HRL | Hairline |   |   |   |   |   |
| Cracking | OPN | Open cracks |   |   |   |   |   |
| Cracking | SPL | Spalled / steel or metal exposed |   |   |   |   |   |
| Decay | NON | Sound |   |   |   |   |   |
| Decay | SFT | Soft at surface |   |   |   |   |   |
| Decay | DCY | Decayed |   |   |   |   |   |
| Decay | BRK | Broken or crushed |   |   |   |   |   |
| Slope | STB | Stable |   |   |   |   |   |
| Slope | ERO | Eroding |   |   |   |   |   |
| Slope | SLD | Slide or slump |   |   |   |   |   |
| BeaverSide | UP | Upstream |   |   |   |   |   |
| BeaverSide | DN | Downstream |   |   |   |   |   |
| Rating | 5 | 5 - Good |   |   |   |   |   |
| Rating | 4 | 4 - Fair |   |   |   |   |   |
| Rating | 3 | 3 - Worn |   |   |   |   |   |
| Rating | 2 | 2 - Poor |   |   |   |   |   |
| Rating | 1 | 1 - Critical |   |   |   |   |   |
| Priority | P1 | P1 - Immediate |   |   |   |   |   |

… (451 more rows in the original file)

**Sheet: settings**

| form\_title | form\_id | submission\_url | style | instance\_name | version |
|---|---|---|---|---|---|
| Culvert Inspection CI-3 | CulvertInspection | https://gis.mattawamkeagnorthern.com/server/rest/services/Engineering/CulvertInspection/FeatureServer | pages | concat(\${culvert\_id}, ' ', \${priority}) | 1 |

## culverts.csv

[Open the file](output/culverts.csv) · CSV table, 46 KB

| culvert\_id | sub | milepost | stream | culv\_type | type\_name | span\_in | rise\_in | length\_ft | barrels | cover\_ft | year\_built | last\_rating | last\_date | inv\_remarks | lat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SHM-000.37 | SHM | 0.37 | Cross drain | SBX | Stone box | 36 | 36 | 48 | 1 | 6.1 | 1901 | 4 | 09/05/2025 |   | 45.660077 |
| SHM-000.88 | SHM | 0.88 | Schoodic Brook | CMP | Corrugated metal pipe | 48 | 48 | 80 | 1 | 14.9 | 1973 | 4 | 08/06/2025 |   | 45.664390 |
| SHM-001.38 | SHM | 1.38 | Unnamed | CIP | Cast iron pipe | 18 | 18 | 36 | 1 | 3.9 | 1910 | 2 | 10/07/2025 |   | 45.668624 |
| SHM-001.85 | SHM | 1.85 | Unnamed | CIP | Cast iron pipe | 20 | 20 | 36 | 1 | 4.9 |   | 3 | 09/09/2025 |   | 45.672561 |
| SHM-002.13 | SHM | 2.13 | Schoodic Brook | CMP | Corrugated metal pipe | 57 | 38 | 86 | 1 | 18.0 | 1994 | 5 | 06/19/2025 |   | 45.674896 |
| SHM-002.39 | SHM | 2.39 | Unnamed | CMP | Corrugated metal pipe | 24 | 24 | 38 | 1 | 3.8 | 1959 | 4 | 05/27/2025 |   | 45.677077 |
| SHM-002.52 | SHM | 2.52 | Schoodic Brook | CMP | Corrugated metal pipe | 48 | 48 | 94 | 1 | 18.9 | 2010 | 4 | 08/05/2025 |   | 45.678178 |
| SHM-002.64 | SHM | 2.64 | Cross drain | HDP | Plastic pipe (HDPE) | 30 | 30 | 58 | 1 | 11.2 | 2022 | 4 | 07/10/2025 |   | 45.679203 |
| SHM-002.86 | SHM | 2.86 | Unnamed | CMP | Corrugated metal pipe | 64 | 43 | 40 | 1 | 2.9 | 1986 | 4 | 07/25/2025 |   | 45.681111 |
| SHM-002.96 | SHM | 2.96 | Schoodic Brook | CMP | Corrugated metal pipe | 36 | 36 | 52 | 1 | 7.7 | 1997 | 5 | 10/22/2025 |   | 45.681992 |
| SHM-003.11 | SHM | 3.11 | Unnamed | CIP | Cast iron pipe | 16 | 16 | 38 | 1 | 4.8 | 1924 | 4 | 05/24/2025 |   | 45.683330 |
| SHM-003.45 | SHM | 3.45 | Schoodic Brook | CMP | Corrugated metal pipe | 42 | 42 | 50 | 1 | 7.1 | 1975 | 5 | 08/09/2025 |   | 45.686440 |
| SHM-003.72 | SHM | 3.72 | Schoodic Brook | CMP | Corrugated metal pipe | 64 | 43 | 42 | 1 | 3.6 | 1953 | 3 | 06/24/2024 |   | 45.688973 |
| SHM-004.73 | SHM | 4.73 | Unnamed | CBX | Concrete box | 48 | 36 | 74 | 1 | 15.0 | 1954 | 4 | 05/03/2025 |   | 45.698462 |
| SHM-005.03 | SHM | 5.03 | Salmon Stream | CBX | Concrete box | 48 | 36 | 50 | 1 | 7.1 | 1914 | 2 | 06/09/2025 |   | 45.701151 |
| SHM-005.42 | SHM | 5.42 | Unnamed | CIP | Cast iron pipe | 16 | 16 | 52 | 1 |   | 1899 | 4 | 05/08/2025 |   | 45.704540 |
| SHM-005.60 | SHM | 5.60 | Salmon Stream | RCP | Reinforced concrete pipe | 60 | 60 | 42 | 1 | 2.1 | 1975 | 4 | 06/25/2025 |   | 45.706082 |
| SHM-006.76 | SHM | 6.76 | Salmon Stream | CMP | Corrugated metal pipe | 57 | 38 | 54 | 1 | 8.4 | 1971 | 3 | 10/11/2025 |   | 45.716593 |
| SHM-006.90 | SHM | 6.90 | Cross drain | CMP | Corrugated metal pipe | 49 | 33 | 78 | 1 | 16.8 | 1997 | 5 | 06/21/2025 |   | 45.717993 |
| SHM-006.98 | SHM | 6.98 | Salmon Stream | RCP | Reinforced concrete pipe | 60 | 60 | 46 | 1 | 4.5 | 1956 | 4 | 09/15/2024 |   | 45.718807 |
| SHM-007.52 | SHM | 7.52 | Cross drain | HDP | Plastic pipe (HDPE) | 24 | 24 | 78 | 1 | 16.3 | 2013 | 4 | 10/19/2025 |   | 45.724476 |
| SHM-008.51 | SHM | 8.51 | Unnamed | CMP | Corrugated metal pipe | 36 | 36 | 50 | 1 | 7.3 | 1994 | 3 | 05/10/2025 |   | 45.734634 |
| SHM-008.67 | SHM | 8.67 | Swift Brook | CBX | Concrete box | 96 | 72 | 56 | 1 | 6.6 | 1939 | 3 | 07/18/2025 |   | 45.736147 |
| SHM-008.90 | SHM | 8.90 | Swift Brook | CMP | Corrugated metal pipe | 48 | 48 | 52 | 1 | 7.8 | 1990 | 5 | 08/02/2025 |   | 45.738280 |
| SHM-009.21 | SHM | 9.21 | Swift Brook | CMP | Corrugated metal pipe | 36 | 36 | 50 | 1 | 7.5 | 1989 | 3 | 09/23/2025 |   | 45.741123 |
| SHM-009.94 | SHM | 9.94 | Unnamed | CMP | Corrugated metal pipe | 24 | 24 | 32 | 1 | 3.1 | 1980 | 4 | 10/18/2025 |   | 45.748146 |
| SHM-010.41 | SHM | 10.41 | Unnamed | RCP | Reinforced concrete pipe | 24 | 24 | 38 | 1 | 4.5 |   | 4 | 05/27/2025 |   | 45.753290 |
| SHM-010.80 | SHM | 10.80 | Cross drain | SBX | Stone box | 24 | 24 | 56 | 1 | 9.4 | 1900 | 5 | 06/08/2025 |   | 45.757990 |
| SHM-011.35 | SHM | 11.35 | Unnamed | CMP | Corrugated metal pipe | 24 | 24 | 36 | 1 | 3.5 | 2001 | 5 | 06/23/2025 |   | 45.764998 |
| SHM-011.49 | SHM | 11.49 | Swift Brook | SBX | Stone box | 30 | 36 | 40 | 1 | 3.6 | 1898 | 2 | 07/23/2025 |   | 45.766786 |
| SHM-011.75 | SHM | 11.75 | Unnamed | CBX | Concrete box | 48 | 48 | 56 | 1 | 8.9 | 1922 | 4 | 08/24/2025 |   | 45.770047 |
| SHM-011.89 | SHM | 11.89 | Unnamed | RCP | Reinforced concrete pipe | 48 | 48 | 42 | 1 | 3.6 |   | 3 | 06/21/2025 |   | 45.771756 |
| SHM-011.99 | SHM | 11.99 | Mud Brook | CMP | Corrugated metal pipe | 36 | 36 | 74 | 1 | 14.5 | 2004 | 5 | 10/04/2025 |   | 45.772951 |
| SHM-012.09 | SHM | 12.09 | Mud Brook | CMP | Corrugated metal pipe | 48 | 48 | 38 | 1 | 2.6 | 1964 | 4 | 08/18/2025 |   | 45.774124 |
| SHM-012.24 | SHM | 12.24 | Mud Brook | CBX | Concrete box | 60 | 48 | 46 | 1 | 4.7 | 1975 | 3 | 07/07/2025 |   | 45.775842 |
| SHM-012.43 | SHM | 12.43 | Unnamed | RCP | Reinforced concrete pipe | 36 | 36 | 34 | 1 | 3.2 | 1970 | 3 | 08/20/2025 |   | 45.777948 |
| SHM-013.29 | SHM | 13.29 | Mud Brook | CMP | Corrugated metal pipe | 48 | 48 | 88 | 1 | 18.4 | 1988 | 5 | 07/10/2024 |   | 45.786981 |
| SHM-013.41 | SHM | 13.41 | Cross drain | CMP | Corrugated metal pipe | 36 | 36 | 40 | 1 | 4.4 | 1958 | 4 | 07/17/2025 |   | 45.788264 |
| SHM-013.91 | SHM | 13.91 | Mud Brook | CMP | Corrugated metal pipe | 42 | 42 | 42 | 1 | 4.5 | 1992 | 4 | 08/06/2025 |   | 45.793950 |
| SHM-014.25 | SHM | 14.25 | Unnamed | CMP | Corrugated metal pipe | 24 | 24 | 78 | 1 | 17.4 | 1982 | 4 | 05/05/2025 |   | 45.798188 |
| SHM-014.43 | SHM | 14.43 | Mud Brook | CMP | Corrugated metal pipe | 64 | 43 | 62 | 1 | 11.2 | 1995 |   |   |   | 45.800539 |
| SHM-014.78 | SHM | 14.78 | Mud Brook | CMP | Corrugated metal pipe | 60 | 60 | 74 | 1 | 13.6 | 1986 | 4 | 06/28/2025 |   | 45.805234 |
| SHM-015.13 | SHM | 15.13 | Unnamed | RCP | Reinforced concrete pipe | 60 | 60 | 42 | 1 | 3.4 | 1947 | 4 | 05/20/2025 |   | 45.809923 |
| SHM-015.29 | SHM | 15.29 | Unnamed | CIP | Cast iron pipe | 12 | 12 | 42 | 1 | 6.4 | 1931 | 4 | 05/11/2024 |   | 45.812007 |
| SHM-015.48 | SHM | 15.48 | Mud Brook | HDP | Plastic pipe (HDPE) | 48 | 48 | 34 | 1 | 1.6 | 2004 | 4 | 07/20/2025 | Access from farm crossing | 45.814400 |
| SHM-015.61 | SHM | 15.61 | Mud Brook | SBX | Stone box | 30 | 36 | 36 | 1 | 3.8 | 1901 | 3 | 09/01/2025 |   | 45.815975 |
| SHM-015.77 | SHM | 15.77 | Unnamed | CMP | Corrugated metal pipe | 48 | 48 | 58 | 1 | 8.9 | 1974 | 4 | 10/27/2025 |   | 45.817838 |
| SHM-015.87 | SHM | 15.87 | Davis Brook | CMP | Corrugated metal pipe | 48 | 48 | 44 | 1 | 3.7 | 2012 | 4 | 06/16/2025 |   | 45.818959 |
| SHM-016.04 | SHM | 16.04 | Cross drain | CMP | Corrugated metal pipe | 64 | 43 | 36 | 1 | 3.0 | 1953 | 2 | 06/17/2025 | Lined 2014 | 45.820788 |
| SHM-016.45 | SHM | 16.45 | Unnamed | SBX | Stone box | 36 | 48 | 36 | 1 | 2.6 | 1900 | 4 | 05/07/2025 |   | 45.824868 |
| SHM-016.60 | SHM | 16.60 | Cross drain | CMP | Corrugated metal pipe | 18 | 18 | 34 | 1 |   | 2008 | 4 | 06/06/2025 |   | 45.826280 |
| SHM-016.83 | SHM | 16.83 | Davis Brook | CMP | Corrugated metal pipe | 36 | 36 | 44 | 1 | 4.5 | 1961 | 4 | 08/13/2025 |   | 45.828416 |
| SHM-017.18 | SHM | 17.18 | Davis Brook | CMP | Corrugated metal pipe | 71 | 47 | 46 | 1 | 4.6 | 1973 | 4 | 08/16/2025 |   | 45.831722 |
| SHM-017.54 | SHM | 17.54 | Cross drain | SBX | Stone box | 24 | 24 | 42 | 1 | 5.4 | 1893 | 4 | 07/27/2025 |   | 45.835352 |
| SHM-017.84 | SHM | 17.84 | Davis Brook | TBX | Timber box | 36 | 36 | 36 | 1 | 3.4 | 1959 | 4 | 06/22/2025 |   | 45.838618 |
| SHM-018.17 | SHM | 18.17 | Davis Brook | CMP | Corrugated metal pipe | 60 | 60 | 52 | 1 |   | 1977 | 2 | 05/23/2025 |   | 45.842426 |
| SHM-018.28 | SHM | 18.28 | Davis Brook | CMP | Corrugated metal pipe | 71 | 47 | 50 | 1 |   | 1969 | 4 | 08/23/2025 |   | 45.843726 |
| SHM-019.40 | SHM | 19.40 | Davis Brook | CMP | Corrugated metal pipe | 71 | 47 | 42 | 1 | 4.4 | 2002 | 3 | 10/18/2025 |   | 45.855974 |
| SHM-019.87 | SHM | 19.87 | Fish Stream | CMP | Corrugated metal pipe | 42 | 42 | 72 | 1 | 14.3 | 1980 | 4 | 10/19/2024 |   | 45.859781 |

… (361 more rows and more columns in the original file)
