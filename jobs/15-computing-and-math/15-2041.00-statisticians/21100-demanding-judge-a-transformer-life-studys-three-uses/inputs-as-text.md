# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-09\_Stewart\_comments\_on\_Corliss\_study.eml

[Open the file](inputs/2026-07-09_Stewart_comments_on_Corliss_study.eml) · email, 2 KB

```
From: Mark Stewart <mark.stewart@knickerbockerlp.com>
To: Hannah Flores <hannah.flores@knickerbockerlp.com>
Cc: Lori Alvarado <lori.alvarado@knickerbockerlp.com>, Stephanie Carr <stephanie.carr@knickerbockerlp.com>
Date: Thu, 09 Jul 2026 08:47:00 -0400
Subject: Comments on the Corliss transformer study

Hannah,

I read the Corliss report over the weekend. Three comments before anybody builds a plan on it.

1. Seven out of eight units in the study never failed. I don't see what you learn about failure from transformers that didn't fail. I would have expected the analysis to use the 2,226 that did.

2. If you do that, you get something much simpler. I worked out the average age at failure in the registry and it is 31 years. So anything past 31 is living on borrowed time, and that could be Stephanie's list. No scores needed.

3. The forecast in section 4.2 treats the units we pulled for reinforcement as if they were still out there waiting to fail. They aren't. They're scrap. I did some reading and the right way to handle this is competing risks, with a cumulative incidence curve in place of Kaplan-Meier. Corliss did it that way for the supplier section and not for the forecast. The two should match. Please have the forecast redone with cumulative incidence before Lori locks her number.

Happy to talk it through.

Mark

Mark Stewart, P.E.
Principal Engineer, Network Engineering
Knickerbocker Light & Power Company
```

## AD-207\_Registry\_Data\_Dictionary\_rev7.docx

[Open the file](inputs/AD-207_Registry_Data_Dictionary_rev7.docx) · Word document, 39 KB

#### Network Transformer Registry: data dictionary

Document AD-207, revision 7, 2 February 2026. Owner: Alejandra Boyd, Asset Data Steward, Electric Operations.

##### 1. What the registry holds

The registry has one record for each network transformer. A record is opened when a unit is energized in a vault and closed when the unit is taken out. A replacement unit gets its own record and number. Units are not refurbished and returned to service.

The registry went live on 1 January 2008. It was loaded that winter from the district vault sheets, which listed every transformer energized on that day. Retirement cards for units taken out before then are in paper files at the transformer shop and were not keyed. Every installation and removal since has been entered by the districts, normally within a week.

##### 2. Fields in transformer_registry_2025-12-31.csv

| **Field**      | **Meaning**                                                                                                                                                              |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| UNIT_ID        | Unit number. Assigned roughly in order of installation.                                                                                                                  |
| VAULT_ID       | Vault position, with the network code in the middle. Stays the same when the unit is replaced.                                                                           |
| NETWORK        | Network code. See section 5.                                                                                                                                             |
| MANUFACTURER   | Maker on the nameplate. Ostrander and Keystone Apparatus no longer supply us.                                                                                            |
| KVA            | Nameplate rating.                                                                                                                                                        |
| VAULT_TYPE     | SW sidewalk vault, RD roadway vault, BL building vault.                                                                                                                  |
| INSTALL_DATE   | Date energized. The vault sheets gave only month and year for units installed before 1980; those are entered as the 15th.                                                |
| LOAD_BAND      | Peak load as a share of nameplate, average of the three most recent summers in service. L under 60%, M 60% to 90%, H over 90%. Bands seldom change during a unit's life. |
| LAST_COND      | Most recent condition score on file, 1 (good) to 5 (poor). Blank if the unit has never been scored. See section 4.                                                       |
| LAST_COND_DATE | Date of that score.                                                                                                                                                      |
| STATUS         | IS in service, RM removed.                                                                                                                                               |
| REMOVAL_DATE   | Date de-energized for removal. For code F, the date of failure.                                                                                                          |
| REMOVAL_CODE   | See section 3.                                                                                                                                                           |

##### 3. Removal codes

| **Code** | **Meaning**                                                                                        |
|----------|----------------------------------------------------------------------------------------------------|
| F        | Failed in service. The unit tripped, faulted or was found dead and could not be re-energized.      |
| R1       | Removed under the Network Reinforcement Program and replaced with a larger unit. Unit was working. |
| R2       | Removed for relocation, demolition or customer work. Unit was working.                             |

##### 4. Condition scores

Field crews score each unit on a five-year inspection cycle, from oil level, oil sample, corrosion and tank temperature. The first field score usually comes within five years of installation.

When a unit is taken out for any reason it goes to the transformer shop, which scores it on the bench, usually one to eight weeks after removal. The shop uses the same 1 to 5 scale and scores the unit as it arrives. A unit removed near the extract date may not have its shop score yet.

inspection_history_2008-2025.csv holds every score since the registry went live:

| **Field** | **Meaning**                                                        |
|-----------|--------------------------------------------------------------------|
| UNIT_ID   | Unit number, as in the registry.                                   |
| INSP_DATE | Date scored.                                                       |
| TYPE      | FIELD for a crew inspection, SHOP for a bench score after removal. |
| COND      | Condition score, 1 to 5.                                           |
| CREW      | Field crew, or SHOP.                                               |

##### 5. Network codes

| **Code** | **Network**        | **Borough** |
|----------|--------------------|-------------|
| M01      | Battery Park       | Manhattan   |
| M02      | Fulton             | Manhattan   |
| M03      | City Hall          | Manhattan   |
| M04      | Canal              | Manhattan   |
| M05      | Greenwich          | Manhattan   |
| M06      | Cooper Square      | Manhattan   |
| M07      | Madison Square     | Manhattan   |
| M08      | Chelsea            | Manhattan   |
| M09      | Penn Plaza         | Manhattan   |
| M10      | Herald Square      | Manhattan   |
| M11      | Kips Bay           | Manhattan   |
| M12      | Turtle Bay         | Manhattan   |
| M13      | Grand Central      | Manhattan   |
| M14      | Times Square       | Manhattan   |
| M15      | Hudson Yards       | Manhattan   |
| M16      | Columbus Circle    | Manhattan   |
| M17      | Lenox Hill         | Manhattan   |
| M18      | Yorkville          | Manhattan   |
| M19      | Lincoln Square     | Manhattan   |
| M20      | Morningside        | Manhattan   |
| M21      | Harlem             | Manhattan   |
| M22      | Washington Heights | Manhattan   |
| B01      | Borough Hall       | Brooklyn    |
| B02      | Williamsburg       | Brooklyn    |
| B03      | Greenpoint         | Brooklyn    |
| B04      | Prospect Park      | Brooklyn    |
| B05      | Gowanus            | Brooklyn    |
| B06      | Flatbush           | Brooklyn    |
| B07      | Bay Ridge          | Brooklyn    |
| B08      | Crown Heights      | Brooklyn    |
| B09      | Sheepshead Bay     | Brooklyn    |
| B10      | Bushwick           | Brooklyn    |
| Q01      | Long Island City   | Queens      |
| Q02      | Astoria            | Queens      |
| Q03      | Sunnyside          | Queens      |
| Q04      | Jackson Heights    | Queens      |
| Q05      | Flushing           | Queens      |
| Q06      | Jamaica            | Queens      |
| Q07      | Rego Park          | Queens      |
| X01      | Mott Haven         | Bronx       |
| X02      | Concourse          | Bronx       |
| X03      | Fordham            | Bronx       |
| X04      | Hunts Point        | Bronx       |
| X05      | Riverdale          | Bronx       |

##### 6. Revision notes

- Rev 7, 2 February 2026: extract date rolled to 31 December 2025. Networks table checked against the district maps.

- Rev 6, 30 January 2024: CREW added to the inspection history.

- Rev 5, 11 March 2021: load band limits restated as a share of nameplate.

## Corliss\_Replacement\_List\_2027-2031.xlsx

[Open the file](inputs/Corliss_Replacement_List_2027-2031.xlsx) · Excel workbook, 566 KB

**Sheet: About**

| Corliss Reliability Consultants, LLC |   |
|---|---|
| CRC-2611 rev 1: risk scores and replacement list, 12 May 2026 |   |
| Sheet | Contents |
| Replacement list | The 1,250 units with the highest risk scores, 250 per program year, 2027 to 2031 |
| Fleet scores | All in-service units with a condition score at 31 December 2025, in score order |
| Score = exp(b'x). Reference unit: load band M, sidewalk vault, condition score 0. |   |
| Term | Coefficient b |
| Load band L | -0.3753 |
| Load band H | 0.3105 |
| Roadway vault (RD) | 0.1901 |
| Building vault (BL) | -0.2411 |
| Condition score, per point | 1.214 |
| Units with equal scores are in unit-number order. Age is at 31 December 2025. |   |

**Sheet: Replacement list**

| Rank | Program year | Unit ID | Vault ID | Network | Vault type | Load band | Last cond. | Age | Risk score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2027 | NT21772 | V-M22-08765 | M22 | SW | H | 5 | 32.4 | 590.34 |
| 2 | 2027 | NT20196 | V-B06-08503 | B06 | RD | M | 5 | 35.9 | 523.4 |
| 3 | 2027 | NT17436 | V-B07-05503 | B07 | BL | H | 5 | 42.8 | 463.88 |
| 4 | 2027 | NT14129 | V-M19-08001 | M19 | SW | M | 5 | 53 | 432.77 |
| 5 | 2027 | NT17760 | V-M17-12573 | M17 | SW | M | 5 | 42.1 | 432.77 |
| 6 | 2027 | NT29349 | V-M09-12188 | M09 | SW | M | 5 | 19.1 | 432.77 |
| 7 | 2027 | NT39133 | V-M03-12495 | M03 | SW | M | 5 | 7.8 | 432.77 |
| 8 | 2027 | NT27802 | V-M11-03166 | M11 | RD | L | 5 | 21.6 | 359.64 |
| 9 | 2027 | NT24298 | V-M05-11331 | M05 | BL | M | 5 | 27.5 | 340.07 |
| 10 | 2027 | NT16841 | V-X01-11227 | X01 | SW | L | 5 | 44.4 | 297.37 |
| 11 | 2027 | NT18782 | V-M03-04179 | M03 | SW | L | 5 | 39 | 297.37 |
| 12 | 2027 | NT15202 | V-M22-07244 | M22 | BL | L | 5 | 49.3 | 233.66 |
| 13 | 2027 | NT15409 | V-M07-06354 | M07 | BL | L | 5 | 48.6 | 233.66 |
| 14 | 2027 | NT24391 | V-M04-12433 | M04 | BL | L | 5 | 27.1 | 233.66 |
| 15 | 2027 | NT12586 | V-M06-08297 | M06 | RD | H | 4 | 56.5 | 212.05 |
| 16 | 2027 | NT18596 | V-M02-01822 | M02 | RD | H | 4 | 39.4 | 212.05 |
| 17 | 2027 | NT21794 | V-M10-10905 | M10 | RD | H | 4 | 32.3 | 212.05 |
| 18 | 2027 | NT21837 | V-M08-04035 | M08 | RD | H | 4 | 32.2 | 212.05 |
| 19 | 2027 | NT23387 | V-M10-06363 | M10 | RD | H | 4 | 29.1 | 212.05 |
| 20 | 2027 | NT24683 | V-X02-06171 | X02 | RD | H | 4 | 26.5 | 212.05 |
| 21 | 2027 | NT28413 | V-M02-10154 | M02 | RD | H | 4 | 20.5 | 212.05 |
| 22 | 2027 | NT31496 | V-B06-02246 | B06 | RD | H | 4 | 14.3 | 212.05 |
| 23 | 2027 | NT32396 | V-X05-09954 | X05 | RD | H | 4 | 13.2 | 212.05 |
| 24 | 2027 | NT10410 | V-M11-05212 | M11 | SW | H | 4 | 63.1 | 175.33 |
| 25 | 2027 | NT11000 | V-B07-13062 | B07 | SW | H | 4 | 61.2 | 175.33 |
| 26 | 2027 | NT11014 | V-B08-09067 | B08 | SW | H | 4 | 60.9 | 175.33 |
| 27 | 2027 | NT11163 | V-Q06-08677 | Q06 | SW | H | 4 | 60.8 | 175.33 |
| 28 | 2027 | NT13156 | V-X02-10474 | X02 | SW | H | 4 | 55.4 | 175.33 |
| 29 | 2027 | NT13814 | V-M18-04143 | M18 | SW | H | 4 | 53.7 | 175.33 |
| 30 | 2027 | NT15935 | V-M07-11646 | M07 | SW | H | 4 | 47 | 175.33 |
| 31 | 2027 | NT16084 | V-M13-03014 | M13 | SW | H | 4 | 46.5 | 175.33 |
| 32 | 2027 | NT16157 | V-M10-07512 | M10 | SW | H | 4 | 46.5 | 175.33 |
| 33 | 2027 | NT16204 | V-M03-07474 | M03 | SW | H | 4 | 46.2 | 175.33 |
| 34 | 2027 | NT17557 | V-Q06-01671 | Q06 | SW | H | 4 | 42.4 | 175.33 |
| 35 | 2027 | NT20487 | V-B09-06752 | B09 | SW | H | 4 | 35 | 175.33 |
| 36 | 2027 | NT20781 | V-M20-01882 | M20 | SW | H | 4 | 34.3 | 175.33 |
| 37 | 2027 | NT21237 | V-M16-08827 | M16 | SW | H | 4 | 33.6 | 175.33 |
| 38 | 2027 | NT21824 | V-X05-09618 | X05 | SW | H | 4 | 32.2 | 175.33 |
| 39 | 2027 | NT22073 | V-B05-07944 | B05 | SW | H | 4 | 31.7 | 175.33 |
| 40 | 2027 | NT22204 | V-Q03-05870 | Q03 | SW | H | 4 | 31.5 | 175.33 |
| 41 | 2027 | NT22515 | V-B10-12455 | B10 | SW | H | 4 | 30.7 | 175.33 |
| 42 | 2027 | NT23986 | V-M18-01178 | M18 | SW | H | 4 | 28.1 | 175.33 |
| 43 | 2027 | NT24819 | V-Q04-01078 | Q04 | SW | H | 4 | 26.5 | 175.33 |
| 44 | 2027 | NT26531 | V-M07-06914 | M07 | SW | H | 4 | 23.5 | 175.33 |
| 45 | 2027 | NT26740 | V-M18-04267 | M18 | SW | H | 4 | 23.2 | 175.33 |
| 46 | 2027 | NT26858 | V-M03-12776 | M03 | SW | H | 4 | 23.1 | 175.33 |
| 47 | 2027 | NT27014 | V-B10-04094 | B10 | SW | H | 4 | 22.8 | 175.33 |
| 48 | 2027 | NT28343 | V-Q06-04117 | Q06 | SW | H | 4 | 20.8 | 175.33 |
| 49 | 2027 | NT30668 | V-M13-09301 | M13 | SW | H | 4 | 16.4 | 175.33 |
| 50 | 2027 | NT32910 | V-M10-10020 | M10 | SW | H | 4 | 12.6 | 175.33 |
| 51 | 2027 | NT37248 | V-M20-07585 | M20 | SW | H | 4 | 9.3 | 175.33 |
| 52 | 2027 | NT37422 | V-M10-03186 | M10 | SW | H | 4 | 9.2 | 175.33 |
| 53 | 2027 | NT39836 | V-M22-11771 | M22 | SW | H | 4 | 7.2 | 175.33 |
| 54 | 2027 | NT43153 | V-M05-02501 | M05 | SW | H | 4 | 3.1 | 175.33 |
| 55 | 2027 | NT10168 | V-M03-02424 | M03 | RD | M | 4 | 64.9 | 155.45 |
| 56 | 2027 | NT11189 | V-X05-06003 | X05 | RD | M | 4 | 60.3 | 155.45 |
| 57 | 2027 | NT11671 | V-M09-09270 | M09 | RD | M | 4 | 59 | 155.45 |
| 58 | 2027 | NT11965 | V-B07-06139 | B07 | RD | M | 4 | 58.3 | 155.45 |
| 59 | 2027 | NT13433 | V-M18-01916 | M18 | RD | M | 4 | 54.6 | 155.45 |

… (1,191 more rows in the original file)

**Sheet: Fleet scores**

| Rank | Unit ID | Vault ID | Network | Vault type | Load band | Last cond. | Age | Risk score |
|---|---|---|---|---|---|---|---|---|
| 1 | NT21772 | V-M22-08765 | M22 | SW | H | 5 | 32.4 | 590.34 |
| 2 | NT20196 | V-B06-08503 | B06 | RD | M | 5 | 35.9 | 523.4 |
| 3 | NT17436 | V-B07-05503 | B07 | BL | H | 5 | 42.8 | 463.88 |
| 4 | NT14129 | V-M19-08001 | M19 | SW | M | 5 | 53 | 432.77 |
| 5 | NT17760 | V-M17-12573 | M17 | SW | M | 5 | 42.1 | 432.77 |
| 6 | NT29349 | V-M09-12188 | M09 | SW | M | 5 | 19.1 | 432.77 |
| 7 | NT39133 | V-M03-12495 | M03 | SW | M | 5 | 7.8 | 432.77 |
| 8 | NT27802 | V-M11-03166 | M11 | RD | L | 5 | 21.6 | 359.64 |
| 9 | NT24298 | V-M05-11331 | M05 | BL | M | 5 | 27.5 | 340.07 |
| 10 | NT16841 | V-X01-11227 | X01 | SW | L | 5 | 44.4 | 297.37 |
| 11 | NT18782 | V-M03-04179 | M03 | SW | L | 5 | 39 | 297.37 |
| 12 | NT15202 | V-M22-07244 | M22 | BL | L | 5 | 49.3 | 233.66 |
| 13 | NT15409 | V-M07-06354 | M07 | BL | L | 5 | 48.6 | 233.66 |
| 14 | NT24391 | V-M04-12433 | M04 | BL | L | 5 | 27.1 | 233.66 |
| 15 | NT12586 | V-M06-08297 | M06 | RD | H | 4 | 56.5 | 212.05 |
| 16 | NT18596 | V-M02-01822 | M02 | RD | H | 4 | 39.4 | 212.05 |
| 17 | NT21794 | V-M10-10905 | M10 | RD | H | 4 | 32.3 | 212.05 |
| 18 | NT21837 | V-M08-04035 | M08 | RD | H | 4 | 32.2 | 212.05 |
| 19 | NT23387 | V-M10-06363 | M10 | RD | H | 4 | 29.1 | 212.05 |
| 20 | NT24683 | V-X02-06171 | X02 | RD | H | 4 | 26.5 | 212.05 |
| 21 | NT28413 | V-M02-10154 | M02 | RD | H | 4 | 20.5 | 212.05 |
| 22 | NT31496 | V-B06-02246 | B06 | RD | H | 4 | 14.3 | 212.05 |
| 23 | NT32396 | V-X05-09954 | X05 | RD | H | 4 | 13.2 | 212.05 |
| 24 | NT10410 | V-M11-05212 | M11 | SW | H | 4 | 63.1 | 175.33 |
| 25 | NT11000 | V-B07-13062 | B07 | SW | H | 4 | 61.2 | 175.33 |
| 26 | NT11014 | V-B08-09067 | B08 | SW | H | 4 | 60.9 | 175.33 |
| 27 | NT11163 | V-Q06-08677 | Q06 | SW | H | 4 | 60.8 | 175.33 |
| 28 | NT13156 | V-X02-10474 | X02 | SW | H | 4 | 55.4 | 175.33 |
| 29 | NT13814 | V-M18-04143 | M18 | SW | H | 4 | 53.7 | 175.33 |
| 30 | NT15935 | V-M07-11646 | M07 | SW | H | 4 | 47 | 175.33 |
| 31 | NT16084 | V-M13-03014 | M13 | SW | H | 4 | 46.5 | 175.33 |
| 32 | NT16157 | V-M10-07512 | M10 | SW | H | 4 | 46.5 | 175.33 |
| 33 | NT16204 | V-M03-07474 | M03 | SW | H | 4 | 46.2 | 175.33 |
| 34 | NT17557 | V-Q06-01671 | Q06 | SW | H | 4 | 42.4 | 175.33 |
| 35 | NT20487 | V-B09-06752 | B09 | SW | H | 4 | 35 | 175.33 |
| 36 | NT20781 | V-M20-01882 | M20 | SW | H | 4 | 34.3 | 175.33 |
| 37 | NT21237 | V-M16-08827 | M16 | SW | H | 4 | 33.6 | 175.33 |
| 38 | NT21824 | V-X05-09618 | X05 | SW | H | 4 | 32.2 | 175.33 |
| 39 | NT22073 | V-B05-07944 | B05 | SW | H | 4 | 31.7 | 175.33 |
| 40 | NT22204 | V-Q03-05870 | Q03 | SW | H | 4 | 31.5 | 175.33 |
| 41 | NT22515 | V-B10-12455 | B10 | SW | H | 4 | 30.7 | 175.33 |
| 42 | NT23986 | V-M18-01178 | M18 | SW | H | 4 | 28.1 | 175.33 |
| 43 | NT24819 | V-Q04-01078 | Q04 | SW | H | 4 | 26.5 | 175.33 |
| 44 | NT26531 | V-M07-06914 | M07 | SW | H | 4 | 23.5 | 175.33 |
| 45 | NT26740 | V-M18-04267 | M18 | SW | H | 4 | 23.2 | 175.33 |
| 46 | NT26858 | V-M03-12776 | M03 | SW | H | 4 | 23.1 | 175.33 |
| 47 | NT27014 | V-B10-04094 | B10 | SW | H | 4 | 22.8 | 175.33 |
| 48 | NT28343 | V-Q06-04117 | Q06 | SW | H | 4 | 20.8 | 175.33 |
| 49 | NT30668 | V-M13-09301 | M13 | SW | H | 4 | 16.4 | 175.33 |
| 50 | NT32910 | V-M10-10020 | M10 | SW | H | 4 | 12.6 | 175.33 |
| 51 | NT37248 | V-M20-07585 | M20 | SW | H | 4 | 9.3 | 175.33 |
| 52 | NT37422 | V-M10-03186 | M10 | SW | H | 4 | 9.2 | 175.33 |
| 53 | NT39836 | V-M22-11771 | M22 | SW | H | 4 | 7.2 | 175.33 |
| 54 | NT43153 | V-M05-02501 | M05 | SW | H | 4 | 3.1 | 175.33 |
| 55 | NT10168 | V-M03-02424 | M03 | RD | M | 4 | 64.9 | 155.45 |
| 56 | NT11189 | V-X05-06003 | X05 | RD | M | 4 | 60.3 | 155.45 |
| 57 | NT11671 | V-M09-09270 | M09 | RD | M | 4 | 59 | 155.45 |
| 58 | NT11965 | V-B07-06139 | B07 | RD | M | 4 | 58.3 | 155.45 |
| 59 | NT13433 | V-M18-01916 | M18 | RD | M | 4 | 54.6 | 155.45 |

… (11,273 more rows in the original file)

## Corliss\_Transformer\_Life\_Study\_Final\_Rev1.pdf

[Open the file](inputs/Corliss_Transformer_Life_Study_Final_Rev1.pdf) · PDF, 200 KB

```
--- page 1 of 8 ---
Network Transformer Life Study
Final report
Prepared for Knickerbocker Light & Power Company, New York, NY
Prepared by Corliss Reliability Consultants, LLC
Project CRC-2611, revision 1, 12 May 2026
Principal investigator: Anita Long
Purchase order 4500-718824
Rev
Date
Description
0
24 April 2026
Draft for client comment
1
12 May 2026
Final. Table 5 relabelled; Appendix A added at client request

--- page 2 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
2
1. Summary
Knickerbocker Light & Power (the Company) operates 12,083 network transformers in underground and
building vaults. Corliss was engaged to estimate how long they last and to turn that estimate into three
working results:
Forecast. We expect 533 in-service failures over 2027 to 2031, with a 95% confidence interval of 476 to
601.
Suppliers. Among units installed since 2008, Halvard transformers show a 27% lower risk of in-service
failure than Marlowe transformers (hazard ratio 0.73, 95% confidence interval 0.55 to 0.96, p = 0.024).
Priorities. A risk score built from load, vault type and condition separates failing from surviving units well
(concordance 0.88). The 1,250 highest-scoring units are supplied as a five-year replacement list.
2. Data
The Company supplied its transformer registry as of 31 December 2025, with 17,501 unit records.
Installation dates run from August 1958 to December 2025. Of these units, 12,083 were in service at the
extract date, 2,226 had failed in service (removal code F), 2,544 had been removed under the Network
Reinforcement Program (R1) and 648 had been removed for relocation or customer work (R2). Removal
dates run from 4 January 2008. We found no duplicate unit numbers and no removals dated before
installation.
Records carry the network, manufacturer, nameplate rating, vault type, load band and last condition score.
We used the registry as supplied. The inspection history file was received but was not needed, since the
registry already holds each unit's latest score.
Figure 1. Age of units in service

--- page 3 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
3
3. Methods
3.1 Time scale and censoring
Life was measured in years from the installation date. Each unit was followed from installation until it
failed, was removed for another reason, or reached 31 December 2025. Units still in service, and units
removed under codes R1 and R2, were treated as censored at their last date in service. About 87% of
records are censored in this way. Survival methods are designed for data of this kind.
3.2 Life curve and forecast
The share of units failing by each age was estimated with the Kaplan-Meier (product-limit) method on all
17,501 records. For the forecast, each in-service unit was aged to 1 January 2027, and its chance of failing
in the following five years was read from the curve, given that it had survived to its age on that date. The
forecast is the sum of those chances. No allowance was made for units leaving service during 2026. The
confidence interval was obtained by resampling units with replacement 1,000 times and repeating the
calculation.
3.3 Supplier comparison
Halvard units have been bought only since 2012, so the comparison was limited to units of both current
suppliers installed on or after 1 January 2008. Many of these units left service through reinforcement rather
than failure. These removals compete with failure, so we used the Fine-Gray model for the subdistribution
hazard, with code F as the event of interest and codes R1 and R2 as competing events. The model adjusts
for load band and vault type. Censoring weights were estimated from the pooled data.
3.4 Risk score
A Cox proportional hazards model was fitted to in-service failure, with load band, vault type and condition
score as covariates. Condition was taken from the registry field LAST_COND. Because age is the time
scale of the model, it is accounted for in the baseline hazard and does not appear among the covariates. The
risk score for a unit is its relative hazard, exp(b'x), where b holds the fitted coefficients and x the unit's load
band, vault type and condition. A score of 10 means ten times the hazard of a unit with a score of 1. The
751 in-service units with no score yet were left out of the list. Units with equal scores were taken in
unit-number order.
4. Results
4.1 Life curve
Failures are uncommon in the first twenty years and become steadily more frequent after about age 30. By
age 60 just under half of units are expected to have failed (Table 1 and Figure 2).

--- page 4 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
4
Table 1. Cumulative failure by age, Kaplan-Meier
Age (years)
Units followed to this age
Failures by this age
Failed, %
Std. error, %
5
14,918
203
1.2
0.09
10
11,680
350
2.3
0.12
15
10,025
468
3.4
0.16
20
8,719
621
4.9
0.20
25
7,182
786
6.9
0.25
30
5,825
980
9.6
0.31
35
4,689
1,149
12.5
0.37
40
3,654
1,393
17.5
0.47
45
2,692
1,650
24.0
0.58
50
1,849
1,893
31.8
0.70
55
1,055
2,096
40.5
0.84
60
398
2,193
48.2
1.05
Figure 2. Share of units failed in service, with 95% confidence band
4.2 Failure forecast, 2027 to 2031
The expected number of in-service failures over the five years is 533. Nearly three in five come from units
now aged 40 or more.

--- page 5 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
5
Table 2. Forecast by age group
Age at 31 Dec 2025
Units in service
Expected failures 2027-2031
0 to 9
3,947
43
10 to 19
2,139
35
20 to 29
2,097
59
30 to 39
1,466
87
40 to 49
1,048
114
50 to 59
1,028
141
60 and over
358
55
All units
12,083
533
Table 3. Forecast by year
2027
2028
2029
2030
2031
Total
Expected failures
104
105
108
108
108
533
95% confidence interval for the five-year total: 476 to 601. Rows may not add because of rounding.
4.3 Suppliers
Table 4. Units of the two current suppliers
Marlowe
Halvard
Units installed since 1 January 2008
5,252
2,112
In-service failures (F)
217
74
Reinforcement removals (R1)
401
901
Relocation and customer removals (R2)
133
44
In service at 31 December 2025
4,501
1,093
Cumulative incidence of failure at 10 years
5.0%
3.8%
Table 5. Fine-Gray model, subdistribution hazard ratios
Term
Hazard ratio
95% confidence interval
Halvard (against Marlowe)
0.73
0.55 to 0.96
Load band L (against M)
0.56
0.39 to 0.80
Load band H (against M)
1.07
0.82 to 1.38
Roadway vault (against sidewalk)
1.32
1.03 to 1.68
Building vault (against sidewalk)
0.59
0.39 to 0.89
Supplier term p = 0.024.

--- page 6 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
6
Figure 3. Cumulative incidence of in-service failure by supplier
Halvard units fail at a rate about 27% below Marlowe units after allowing for load and vault type. The
interval excludes 1.00 and the result is statistically significant at the 5% level. We see no reason to expect
the advantage to fade as the units age.
4.4 Risk score
Table 6. Cox model for in-service failure
Term
Hazard ratio
95% confidence interval
Load band L (against M)
0.69
0.62 to 0.77
Load band H (against M)
1.36
1.24 to 1.50
Roadway vault (against sidewalk)
1.21
1.10 to 1.33
Building vault (against sidewalk)
0.79
0.69 to 0.89
Condition score (per point)
3.37
3.22 to 3.52
16,749 units with a condition score; 2,226 failures. Harrell's concordance 0.88.
Condition dominates. Each extra point multiplies the hazard by more than three. The raw counts tell the
same story: nearly every unit whose last score was 5 had failed, against well under 1% of those scored 1 or
2 (Table 7 and Figure 4).
Table 7. Outcome by last condition score
Last condition score
In service
Failed in service
Removed R1 or R2
Failed, %
1
3,607
8
852
0.2
2
4,959
25
1,430
0.4
3
2,416
238
761
7.0
4
336
846
140
64.0
5
14
1,109
8
98.1

--- page 7 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
7
Figure 4. Share of units that failed, by last condition score
Table 8. Replacement list by year
Program year
Units
Score range
Median age
2027
250
88.3 to 590.3
32
2028
250
52.1 to 88.3
39
2029
250
46.2 to 52.1
32
2030
250
40.9 to 46.2
14
2031
250
38.2 to 40.9
48
Unit-level list and fleet scores are in the workbook supplied with this report. Median age is age at 31 December 2025.
5. Recommended uses
Capital planning. Use 533 as the planning figure for run-to-failure replacements in 2027 to 2031. Where a
prudent upper figure is needed, use 601, the top of the 95% interval.
Equipment standards. The evidence supports Halvard as the lower-risk supplier. The 27% reduction may
be applied over the normal evaluation period.
Network reliability. Replace units in score order, starting with the first 250 in 2027.
6. Limits of the study
Few units have been followed beyond age 60, so the far end of the life curve is uncertain. Failure causes
were not examined. The results describe the fleet under the loading and maintenance practices reflected in
the registry. Cost was outside our scope.

--- page 8 of 8 ---
Corliss Reliability Consultants, LLC   |   CRC-2611 rev 1   |   Network Transformer Life Study
8
Appendix A. Records by network
Code
Network
Records
In service
F
R1
R2
Unit-years
B01
Borough Hall
834
437
35
338
24
9,414
B02
Williamsburg
828
402
50
356
20
9,359
B03
Greenpoint
1,044
511
76
430
27
11,990
B04
Prospect Park
313
190
44
71
8
6,933
B05
Gowanus
216
172
33
0
11
6,127
B06
Flatbush
338
264
50
0
24
9,618
B07
Bay Ridge
515
394
90
0
31
14,372
B08
Crown Heights
279
231
34
0
14
8,553
B09
Sheepshead Bay
380
304
56
0
20
11,363
B10
Bushwick
463
377
71
0
15
13,323
M01
Battery Park
310
259
40
0
11
9,647
M02
Fulton
499
386
89
0
24
14,017
M03
City Hall
336
263
51
0
22
9,355
M04
Canal
224
175
37
0
12
6,705
M05
Greenwich
321
258
53
0
10
8,579
M06
Cooper Square
240
197
30
0
13
6,834
M07
Madison Square
361
297
55
0
9
10,665
M08
Chelsea
211
172
28
0
11
6,220
M09
Penn Plaza
595
368
56
161
10
13,337
M10
Herald Square
468
362
80
0
26
13,401
M11
Kips Bay
282
225
42
0
15
8,252
M12
Turtle Bay
203
162
34
0
7
5,792
M13
Grand Central
282
222
49
0
11
8,086
M14
Times Square
437
262
41
113
21
9,228
M15
Hudson Yards
771
377
45
336
13
7,804
M16
Columbus Circle
400
319
66
0
15
11,339
M17
Lenox Hill
543
312
67
146
18
10,920
M18
Yorkville
507
406
84
0
17
14,764
M19
Lincoln Square
152
122
25
0
5
4,119
M20
Morningside
297
230
52
0
15
8,397
M21
Harlem
210
166
37
0
7
6,224
M22
Washington Heights
234
185
41
0
8
6,649
Q01
Long Island City
878
440
45
366
27
10,404
Q02
Astoria
295
174
41
76
4
6,471
Q03
Sunnyside
266
214
40
0
12
7,791
Q04
Jackson Heights
400
318
61
0
21
11,684
Q05
Flushing
263
166
30
59
8
5,777
Q06
Jamaica
272
221
47
0
4
8,095
Q07
Rego Park
325
252
58
0
15
9,173
X01
Mott Haven
338
196
38
92
12
7,069
X02
Concourse
351
279
61
0
11
10,051
X03
Fordham
291
238
37
0
16
8,493
X04
Hunts Point
248
195
43
0
10
7,138
X05
Riverdale
481
383
84
0
14
13,825
All networks
17,501
12,083
2,226
2,544
648
407,358
Unit-years are counted from installation to removal or 31 December 2025.
```

## NRP-118\_Reinforcement\_Closeout\_Notice.pdf

[Open the file](inputs/NRP-118_Reinforcement_Closeout_Notice.pdf) · PDF, 4 KB

```
Knickerbocker Light & Power Company
Network Reinforcement Program: close-out notice
Notice NRP-118, 9 June 2026
From: Latoya Sandoval, Program Manager, Network Reinforcement
To: District managers, Outage Scheduling, Transformer Shop, Stores
The program finishes this year. This notice records what was done, what is left, and what happens
afterwards.
How units were chosen
The program began in 2013 to relieve networks where the forecast summer peak was above what the
installed transformers could carry. Planning picked the networks from the load forecast. Within each one,
every transformer in load band H when work began there was removed and replaced with a larger unit. Age,
maker and condition score played no part in the choice, and units in bands L and M were left alone.
Work completed through 31 December 2025
Network
First removal
Last removal
Units removed
M09 Penn Plaza
May 2013
November 2014
161
M14 Times Square
July 2014
March 2016
113
B01 Borough Hall
March 2015
November 2016
338
Q01 Long Island City
October 2015
August 2017
366
M15 Hudson Yards
July 2016
May 2018
336
B02 Williamsburg
April 2017
April 2019
356
B03 Greenpoint
March 2018
August 2020
430
B04 Prospect Park
January 2019
November 2020
71
M17 Lenox Hill
March 2020
November 2021
146
Q05 Flushing
March 2021
November 2022
59
X01 Mott Haven
January 2022
March 2024
92
Q02 Astoria
August 2023
December 2025
76
Total
2,544
Final tranche, 2026
Two networks remain. Work runs from January and the last unit is due out by 18 December 2026.
Network
Band H units in service at 31 December 2025
M10 Herald Square
161
Q06 Jamaica
104
Total
265
After 2026
There is no successor program. The 2027 to 2031 capital plan has no reinforcement removals in it. Load
growth after this year will be met with feeder work and customer-side programs that leave the transformers
in place. Removal code R1 will be closed to new entries on 4 January 2027.
Removals for relocation and customer work (code R2) are separate from this program. They will go on as
they arise, at about the rate of recent years.
Thank you to the crews. Moving more than 2,800 transformers through city streets in thirteen years took
patience from everyone, and from the neighbors too.
```

## SS-14\_2026-031\_Capital\_Planning.docx

[Open the file](inputs/SS-14_2026-031_Capital_Planning.docx) · Word document, 38 KB

#### Statement of intended use

Complete this form before results from a statistical study are used in a company decision. Use your own words. Return to Statistical Services, 11th floor.

[TABLE]

## SS-14\_2026-032\_Equipment\_Standards.docx

[Open the file](inputs/SS-14_2026-032_Equipment_Standards.docx) · Word document, 38 KB

#### Statement of intended use

Complete this form before results from a statistical study are used in a company decision. Use your own words. Return to Statistical Services, 11th floor.

| **Request no.**                         | SS14-2026-032                                                                                                                                                                                                                                                                           |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requested by**                        | George Rice, Manager, Equipment Standards                                                                                                                                                                                                                                               |
| **Department**                          | Network Engineering                                                                                                                                                                                                                                                                     |
| **Date**                                | 7 July 2026                                                                                                                                                                                                                                                                             |
| **Study**                               | Corliss Reliability Consultants, Network Transformer Life Study, CRC-2611 rev 1                                                                                                                                                                                                         |
| **What decision will the result feed?** | Award of the 2027 to 2031 blanket order for network transformers, about 2,100 units. Today we buy from Marlowe and, in smaller numbers, from Halvard. Halvard has offered a price for the whole order. Award recommendation goes to Purchasing on 14 August 2026.                       |
| **What do you need to know?**           | Is a Halvard transformer less likely to fail in service than a Marlowe transformer put in the same kind of vault with the same load? Standards judges equipment over its first 15 years in service.                                                                                     |
| **What will you take from the study?**  | The 27% lower risk of failure. I would like to quote it to Purchasing as "Halvard units fail 27% less often over 15 years."                                                                                                                                                             |
| **How will you use it?**                | Halvard costs more. At the offered price the premium pays for itself if Halvard units avoid at least one in four of the in-service failures we would have had with Marlowe. 27% clears that, so I would recommend Halvard as sole supplier.                                             |
| **What is your fallback?**              | Keep both suppliers on the order and look again in a few years.                                                                                                                                                                                                                         |
| **Anything else we should know?**       | The Halvards came in under a 2012 pilot agreement. Most of the pilot units went into Borough Hall, Long Island City, Hudson Yards, Williamsburg and Greenpoint, because that is where we were adding vaults. Nothing about how or where we install them differs from Marlowe otherwise. |

## SS-14\_2026-033\_Network\_Reliability.docx

[Open the file](inputs/SS-14_2026-033_Network_Reliability.docx) · Word document, 38 KB

#### Statement of intended use

Complete this form before results from a statistical study are used in a company decision. Use your own words. Return to Statistical Services, 11th floor.

| **Request no.**                         | SS14-2026-033                                                                                                                                                                                                                                                           |
|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requested by**                        | Stephanie Carr, Director, Network Reliability                                                                                                                                                                                                                           |
| **Department**                          | Electric Operations                                                                                                                                                                                                                                                     |
| **Date**                                | 7 July 2026                                                                                                                                                                                                                                                             |
| **Study**                               | Corliss Reliability Consultants, Network Transformer Life Study, CRC-2611 rev 1                                                                                                                                                                                         |
| **What decision will the result feed?** | Which transformers to take out under the new Proactive Replacement Program. The board approved and funded it on 17 June 2026: 250 units a year for five years, 2027 through 2031, 1,250 in all. The 2027 units have to reach the outage schedulers by 1 September 2026. |
| **What do you need to know?**           | Which 1,250 in-service units should come out, and in what order, so that we prevent as many in-service failures as we can by the end of 2031. Every failure counts the same for this program, whatever the network.                                                     |
| **What will you take from the study?**  | The Corliss replacement list as it stands, top 250 first. The report gives the score a concordance of 0.88, which I am told is very good.                                                                                                                               |
| **How will you use it?**                | A unit on the list is replaced in its program year whether or not anything is visibly wrong with it. Replacements are spread evenly through the year. If a listed unit fails before its turn, we take the next one down.                                                |
| **What is your fallback?**              | Oldest units first.                                                                                                                                                                                                                                                     |
| **Anything else we should know?**       | This is new for us. Until now we have run network transformers to failure. No unit has ever been taken out because of its age or its condition score; the only planned removals have been for reinforcement and for relocation or customer work.                        |

## inspection\_history\_2008-2025.csv

[Open the file](inputs/inspection_history_2008-2025.csv) · CSV table, 1.3 MB

| UNIT\_ID | INSP\_DATE | TYPE | COND | CREW |
|---|---|---|---|---|
| NT10747 | 2008-01-01 | FIELD | 3 | C03 |
| NT12385 | 2008-01-01 | FIELD | 2 | C14 |
| NT13670 | 2008-01-01 | FIELD | 3 | C07 |
| NT19532 | 2008-01-01 | FIELD | 2 | C14 |
| NT23150 | 2008-01-01 | FIELD | 1 | C20 |
| NT25531 | 2008-01-01 | FIELD | 2 | C18 |
| NT25671 | 2008-01-01 | FIELD | 2 | C08 |
| NT10443 | 2008-01-02 | FIELD | 2 | C08 |
| NT20518 | 2008-01-02 | FIELD | 1 | C13 |
| NT21168 | 2008-01-02 | FIELD | 1 | C21 |
| NT22368 | 2008-01-02 | FIELD | 1 | C08 |
| NT27117 | 2008-01-02 | FIELD | 3 | C04 |
| NT28526 | 2008-01-02 | FIELD | 2 | C14 |
| NT11385 | 2008-01-03 | FIELD | 3 | C01 |
| NT13498 | 2008-01-03 | FIELD | 4 | C20 |
| NT15603 | 2008-01-03 | FIELD | 2 | C11 |
| NT18980 | 2008-01-03 | FIELD | 3 | C13 |
| NT22653 | 2008-01-03 | FIELD | 3 | C09 |
| NT25746 | 2008-01-03 | FIELD | 1 | C21 |
| NT28834 | 2008-01-03 | FIELD | 2 | C14 |
| NT28962 | 2008-01-03 | FIELD | 1 | C16 |
| NT29073 | 2008-01-03 | FIELD | 1 | C08 |
| NT14039 | 2008-01-04 | FIELD | 1 | C05 |
| NT14586 | 2008-01-04 | FIELD | 2 | C13 |
| NT14973 | 2008-01-04 | FIELD | 3 | C03 |
| NT15462 | 2008-01-04 | FIELD | 1 | C09 |
| NT21257 | 2008-01-04 | FIELD | 1 | C05 |
| NT23895 | 2008-01-04 | FIELD | 3 | C07 |
| NT29330 | 2008-01-04 | FIELD | 1 | C12 |
| NT13281 | 2008-01-05 | FIELD | 3 | C10 |
| NT14347 | 2008-01-05 | FIELD | 1 | C16 |
| NT24202 | 2008-01-05 | FIELD | 3 | C18 |
| NT24214 | 2008-01-05 | FIELD | 1 | C10 |
| NT24581 | 2008-01-05 | FIELD | 1 | C18 |
| NT24677 | 2008-01-05 | FIELD | 3 | C10 |
| NT14485 | 2008-01-06 | FIELD | 3 | C18 |
| NT26275 | 2008-01-06 | FIELD | 1 | C14 |
| NT27444 | 2008-01-06 | FIELD | 1 | C03 |
| NT29022 | 2008-01-06 | FIELD | 2 | C19 |
| NT12708 | 2008-01-07 | FIELD | 3 | C02 |
| NT14645 | 2008-01-07 | FIELD | 3 | C16 |
| NT17783 | 2008-01-07 | FIELD | 2 | C15 |
| NT22113 | 2008-01-07 | FIELD | 1 | C01 |
| NT23454 | 2008-01-07 | FIELD | 2 | C19 |
| NT18433 | 2008-01-08 | FIELD | 2 | C09 |
| NT20416 | 2008-01-08 | FIELD | 2 | C07 |
| NT20983 | 2008-01-08 | FIELD | 1 | C14 |
| NT21181 | 2008-01-08 | FIELD | 1 | C02 |
| NT24426 | 2008-01-08 | FIELD | 2 | C18 |
| NT28039 | 2008-01-08 | FIELD | 1 | C18 |
| NT28271 | 2008-01-08 | FIELD | 3 | C12 |
| NT15173 | 2008-01-09 | FIELD | 2 | C15 |
| NT17352 | 2008-01-09 | FIELD | 2 | C12 |
| NT23457 | 2008-01-09 | FIELD | 2 | C09 |
| NT25913 | 2008-01-09 | FIELD | 3 | C18 |
| NT10271 | 2008-01-10 | FIELD | 3 | C13 |
| NT10386 | 2008-01-10 | FIELD | 2 | C18 |
| NT10700 | 2008-01-10 | FIELD | 4 | C17 |
| NT10980 | 2008-01-10 | FIELD | 2 | C18 |

… (45,372 more rows in the original file)

## transformer\_registry\_2025-12-31.csv

[Open the file](inputs/transformer_registry_2025-12-31.csv) · CSV table, 1.3 MB

| UNIT\_ID | VAULT\_ID | NETWORK | MANUFACTURER | KVA | VAULT\_TYPE | INSTALL\_DATE | LOAD\_BAND | LAST\_COND | LAST\_COND\_DATE | STATUS | REMOVAL\_DATE | REMOVAL\_CODE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NT10001 | V-M18-01684 | M18 | Ostrander | 500 | SW | 1959-03-15 | L | 5 | 2025-10-10 | RM | 2025-08-31 | F |
| NT10004 | V-M10-10548 | M10 | Keystone Apparatus | 2000 | BL | 1959-08-15 | L | 3 | 2022-05-10 | IS |   |   |
| NT10005 | V-B04-11687 | B04 | Keystone Apparatus | 500 | SW | 1959-10-15 | M | 4 | 2022-12-24 | RM | 2022-11-26 | F |
| NT10006 | V-B08-04765 | B08 | Ostrander | 1000 | SW | 1959-06-15 | M | 1 | 2024-04-11 | IS |   |   |
| NT10008 | V-B08-07397 | B08 | Keystone Apparatus | 2000 | BL | 1959-12-15 | M | 5 | 2011-09-10 | RM | 2011-08-06 | F |
| NT10010 | V-B02-09249 | B02 | Ostrander | 500 | SW | 1959-09-15 | M | 5 | 2012-03-26 | RM | 2012-02-08 | F |
| NT10012 | V-M16-03993 | M16 | Ostrander | 500 | SW | 1960-01-15 | M | 5 | 2009-09-16 | RM | 2009-07-28 | F |
| NT10013 | V-X05-01753 | X05 | Ostrander | 1000 | SW | 1959-05-15 | M | 5 | 2014-02-25 | RM | 2014-01-30 | F |
| NT10015 | V-M10-09082 | M10 | Keystone Apparatus | 500 | SW | 1958-08-15 | H | 1 | 2023-07-18 | IS |   |   |
| NT10016 | V-Q02-06461 | Q02 | Keystone Apparatus | 2500 | BL | 1959-04-15 | L | 4 | 2016-07-26 | RM | 2016-07-11 | F |
| NT10019 | V-X05-05064 | X05 | Ostrander | 1000 | BL | 1960-04-15 | L | 5 | 2017-12-26 | RM | 2017-11-02 | F |
| NT10022 | V-M15-10976 | M15 | Ostrander | 2000 | BL | 1959-06-15 | H | 5 | 2012-08-26 | RM | 2012-07-15 | F |
| NT10023 | V-B09-13071 | B09 | Keystone Apparatus | 500 | SW | 1958-10-15 | M | 3 | 2025-03-13 | IS |   |   |
| NT10024 | V-Q06-01780 | Q06 | Ostrander | 1000 | SW | 1960-02-15 | L | 5 | 2021-01-04 | RM | 2020-12-23 | F |
| NT10025 | V-X02-12876 | X02 | Keystone Apparatus | 500 | SW | 1960-07-15 | M | 2 | 2025-12-15 | IS |   |   |
| NT10027 | V-M14-06950 | M14 | Ostrander | 1000 | BL | 1959-07-15 | L | 2 | 2012-02-16 | RM | 2012-01-21 | R2 |
| NT10030 | V-M18-04344 | M18 | Ostrander | 2000 | BL | 1959-03-15 | M | 2 | 2023-08-30 | IS |   |   |
| NT10032 | V-M09-07202 | M09 | Keystone Apparatus | 1000 | SW | 1958-10-15 | H | 3 | 2014-05-13 | RM | 2014-04-19 | R1 |
| NT10033 | V-M22-01494 | M22 | Ostrander | 500 | BL | 1959-06-15 | M | 2 | 2023-10-13 | IS |   |   |
| NT10034 | V-M14-06864 | M14 | Ostrander | 2000 | RD | 1959-09-15 | L | 4 | 2023-04-14 | IS |   |   |
| NT10037 | V-X02-06296 | X02 | Ostrander | 1000 | SW | 1959-11-15 | M | 2 | 2023-02-22 | IS |   |   |
| NT10038 | V-M16-01598 | M16 | Ostrander | 500 | BL | 1959-06-15 | M | 2 | 2021-09-30 | RM | 2021-09-09 | R2 |
| NT10039 | V-Q06-09715 | Q06 | Ostrander | 500 | SW | 1960-01-15 | H | 4 | 2011-03-30 | RM | 2011-02-21 | F |
| NT10041 | V-M20-02963 | M20 | Ostrander | 1000 | SW | 1960-01-15 | M | 4 | 2009-06-09 | RM | 2009-04-30 | F |
| NT10042 | V-B02-01936 | B02 | Keystone Apparatus | 1000 | SW | 1959-12-15 | H | 2 | 2017-08-25 | RM | 2017-08-16 | R1 |
| NT10045 | V-B10-09376 | B10 | Keystone Apparatus | 500 | SW | 1959-09-15 | L | 5 | 2015-09-15 | RM | 2015-07-25 | F |
| NT10046 | V-M04-08469 | M04 | Keystone Apparatus | 2000 | BL | 1959-11-15 | H | 2 | 2021-10-01 | IS |   |   |
| NT10047 | V-M07-01651 | M07 | Keystone Apparatus | 2500 | BL | 1959-06-15 | L | 2 | 2022-10-28 | IS |   |   |
| NT10049 | V-M02-06273 | M02 | Ostrander | 1000 | SW | 1959-12-15 | M | 5 | 2017-08-06 | RM | 2017-06-16 | F |
| NT10052 | V-M03-07233 | M03 | Keystone Apparatus | 500 | RD | 1959-11-15 | M | 5 | 2020-04-09 | RM | 2020-03-23 | F |
| NT10055 | V-B01-08068 | B01 | Keystone Apparatus | 500 | BL | 1958-09-15 | M | 3 | 2025-06-12 | IS |   |   |
| NT10056 | V-Q04-06545 | Q04 | Ostrander | 500 | SW | 1959-11-15 | M | 5 | 2017-09-05 | RM | 2017-08-27 | F |
| NT10059 | V-M17-03102 | M17 | Ostrander | 1000 | BL | 1959-11-15 | L | 3 | 2025-04-16 | IS |   |   |
| NT10062 | V-B09-09179 | B09 | Ostrander | 1000 | BL | 1959-04-15 | H | 2 | 2024-07-27 | IS |   |   |
| NT10064 | V-M16-05608 | M16 | Ostrander | 2500 | BL | 1959-01-15 | L | 1 | 2021-04-02 | IS |   |   |
| NT10067 | V-M02-07638 | M02 | Keystone Apparatus | 1000 | RD | 1960-05-15 | M | 3 | 2024-04-13 | IS |   |   |
| NT10068 | V-B10-09770 | B10 | Ostrander | 500 | BL | 1960-01-15 | L | 2 | 2025-04-05 | IS |   |   |
| NT10070 | V-M10-08976 | M10 | Ostrander | 2000 | SW | 1960-03-15 | M | 5 | 2009-11-15 | RM | 2009-10-14 | F |
| NT10071 | V-M10-03849 | M10 | Ostrander | 2000 | SW | 1960-10-15 | H | 5 | 2019-05-05 | RM | 2019-04-26 | F |
| NT10074 | V-M13-03593 | M13 | Keystone Apparatus | 2000 | RD | 1959-09-15 | M | 2 | 2024-08-03 | IS |   |   |
| NT10076 | V-Q03-11516 | Q03 | Keystone Apparatus | 1000 | BL | 1959-08-15 | L | 2 | 2023-01-24 | IS |   |   |
| NT10079 | V-M02-02750 | M02 | Ostrander | 1000 | SW | 1960-10-15 | M | 5 | 2012-08-08 | RM | 2012-07-03 | F |
| NT10080 | V-M18-07680 | M18 | Ostrander | 1000 | RD | 1960-03-15 | L | 2 | 2025-10-17 | IS |   |   |
| NT10081 | V-M18-08927 | M18 | Ostrander | 500 | SW | 1961-01-15 | M | 2 | 2024-12-27 | IS |   |   |
| NT10082 | V-B09-06744 | B09 | Keystone Apparatus | 2000 | SW | 1959-03-15 | M | 4 | 2020-09-06 | RM | 2020-08-04 | F |
| NT10083 | V-M09-04268 | M09 | Ostrander | 2000 | BL | 1959-09-15 | M | 5 | 2008-10-10 | RM | 2008-08-31 | F |
| NT10084 | V-M18-03114 | M18 | Keystone Apparatus | 1000 | SW | 1960-01-15 | L | 4 | 2023-03-03 | RM | 2023-01-20 | F |
| NT10086 | V-B03-13028 | B03 | Keystone Apparatus | 1000 | SW | 1960-05-15 | H | 5 | 2010-10-23 | RM | 2010-09-09 | F |
| NT10088 | V-B08-07691 | B08 | Ostrander | 2000 | SW | 1960-04-15 | L | 1 | 2025-06-20 | IS |   |   |
| NT10089 | V-M21-06366 | M21 | Ostrander | 500 | SW | 1960-07-15 | M | 2 | 2021-01-26 | IS |   |   |
| NT10091 | V-M18-05739 | M18 | Keystone Apparatus | 500 | SW | 1960-09-15 | M | 5 | 2017-07-01 | RM | 2017-06-09 | F |
| NT10093 | V-B09-11801 | B09 | Ostrander | 2500 | BL | 1960-11-15 | M | 5 | 2024-07-23 | RM | 2024-07-05 | F |
| NT10096 | V-M03-05908 | M03 | Ostrander | 500 | RD | 1961-01-15 | M | 2 | 2008-07-26 | RM | 2008-07-16 | R2 |
| NT10098 | V-M05-12365 | M05 | Ostrander | 1000 | SW | 1960-05-15 | L | 2 | 2025-07-24 | IS |   |   |
| NT10099 | V-M18-02636 | M18 | Ostrander | 500 | RD | 1960-07-15 | L | 5 | 2009-10-07 | RM | 2009-08-15 | F |
| NT10101 | V-M20-10634 | M20 | Keystone Apparatus | 2000 | SW | 1960-11-15 | L | 5 | 2019-09-14 | RM | 2019-08-13 | F |
| NT10102 | V-Q05-12246 | Q05 | Ostrander | 2000 | RD | 1961-02-15 | H | 1 | 2022-09-22 | RM | 2022-08-22 | R1 |
| NT10104 | V-M02-02580 | M02 | Keystone Apparatus | 2500 | RD | 1960-12-15 | L | 2 | 2025-02-03 | RM | 2025-01-09 | R2 |
| NT10107 | V-B01-11987 | B01 | Keystone Apparatus | 2000 | BL | 1959-11-15 | H | 2 | 2015-08-15 | RM | 2015-07-06 | R1 |

… (17,442 more rows in the original file)
