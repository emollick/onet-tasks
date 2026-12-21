# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## case\_extract\_data\_dictionary.docx

[Open the file](inputs/case_extract_data_dictionary.docx) · Word document, 38 KB

Release LVSE-2026-0417 to the Valley Safe Table Coalition, August 21, 2026. Prepared by Russell Andrews, data manager.

#### What the file holds

One row per person investigated for cyclosporiasis who lived in Cameron, Hidalgo, Starr or Willacy County. Years 2021 to 2025 are closed and final. The 2026 season is still being investigated and will be released after year-end close.

Use onset date to place a case in time. Where onset was never obtained, use specimen date. Persons ruled out after review stay in the file with status "Not a case" so that case numbers run without gaps. They are not counted in published totals.

#### Fields

| **Field**                                                                        | **Meaning and codes**                                                                                                                                                                                                                              |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| case_id                                                                          | LRGV, two-digit year, sequence by report date.                                                                                                                                                                                                     |
| status                                                                           | Confirmed: compatible illness with laboratory detection of Cyclospora. Probable: compatible illness and an epidemiologic link to a confirmed case, no laboratory detection. Not a case: ruled out on review.                                       |
| county, age_group, sex                                                           | County of residence. Age at onset in five groups.                                                                                                                                                                                                  |
| onset_date                                                                       | First day of diarrhea or other symptoms. Blank if not obtained.                                                                                                                                                                                    |
| specimen_date, report_date                                                       | Date the stool was collected. Date the local health department received the report.                                                                                                                                                                |
| lab, test_method                                                                 | Laboratory that made the detection. "Out of area" covers all reference laboratories outside the Valley. Blank for probable cases.                                                                                                                  |
| hospitalized                                                                     | Y or N. Overnight stay for this illness.                                                                                                                                                                                                           |
| interview_status, interview_date                                                 | Complete: all six food items answered Y or N. Partial: one or more answered U. Lost to follow-up or Refused: no interview. Not attempted: ruled out first.                                                                                         |
| travel_14d                                                                       | Any time outside the United States and Canada in the 14 days before onset. Y, N or U. Same-day trips to Mexico count as Y. Cases coded N are classed as domestically acquired.                                                                     |
| travel_dest, travel_nights                                                       | Main destination, and nights away. 0 is a same-day trip.                                                                                                                                                                                           |
| cilantro_raw, bagged_salad, green_onion_raw, raspberries, basil_fresh, snow_peas | Ate the item in the 14 days before onset. Y, N, or U for cannot recall. Blank if not interviewed. All six are asked about raw or uncooked food. Bagged salad means any packaged salad mix or chopped romaine, at home or in a restaurant.          |
| cluster_id                                                                       | Blank for sporadic cases. 22-CAM-01 was a household cluster with no food identified. 24-HID-02 was a catered event on June 29, 2024. A packaged salad was served to everyone there. The salad was the suspected source, but none was left to test. |

#### Release terms

- Publish totals only. Do not print case numbers or describe individuals.

- Do not publish a count of 1 to 4 for any single county or county grouping. Combine years or counties, or show "\<5", and make sure the hidden figure cannot be worked out from the totals. Figures for the four counties together are not restricted.

- Credit the source as "Lower Valley Surveillance Exchange, release LVSE-2026-0417".

## cyclo\_case\_extract\_2021-2025.csv

[Open the file](inputs/cyclo_case_extract_2021-2025.csv) · CSV table, 45 KB

| case\_id | status | county | age\_group | sex | onset\_date | specimen\_date | report\_date | lab | test\_method | hospitalized | interview\_status | interview\_date | travel\_14d | travel\_dest | travel\_nights |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LRGV-21-001 | Confirmed | Cameron | 50-64 | M | 2021-01-03 | 2021-01-14 | 2021-01-18 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-21-002 | Confirmed | Hidalgo | 50-64 | F | 2021-01-16 | 2021-01-25 | 2021-01-29 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-02-09 | N |   |   |
| LRGV-21-003 | Confirmed | Hidalgo | 35-49 | M | 2021-03-21 | 2021-04-05 | 2021-04-08 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Partial | 2021-04-20 | N |   |   |
| LRGV-21-004 | Confirmed | Hidalgo | 65+ | F | 2021-04-02 | 2021-04-12 | 2021-04-15 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-04-21 | N |   |   |
| LRGV-21-005 | Confirmed | Hidalgo | 50-64 | M | 2021-05-03 | 2021-05-13 | 2021-05-17 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-05-24 | N |   |   |
| LRGV-21-006 | Confirmed | Cameron | 0-17 | F | 2021-04-07 | 2021-05-12 | 2021-05-17 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-05-24 | N |   |   |
| LRGV-21-007 | Confirmed | Hidalgo | 50-64 | M | 2021-04-05 | 2021-05-17 | 2021-05-20 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Partial | 2021-05-26 | N |   |   |
| LRGV-21-008 | Confirmed | Cameron | 18-34 | F | 2021-05-07 | 2021-05-31 | 2021-06-03 | Out of area | GI PCR panel | N | Partial | 2021-06-07 | N |   |   |
| LRGV-21-009 | Confirmed | Hidalgo | 65+ | F | 2021-05-21 | 2021-05-31 | 2021-06-04 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-06-14 | Y | Mexico - Nuevo Leon | 2 |
| LRGV-21-010 | Confirmed | Starr | 35-49 | F | 2021-06-11 | 2021-06-18 | 2021-06-21 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-21-011 | Confirmed | Hidalgo | 18-34 | F | 2021-05-23 | 2021-06-19 | 2021-06-22 | Out of area | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-06-28 | Y | Mexico - other | 10 |
| LRGV-21-012 | Confirmed | Cameron | 35-49 | F | 2021-06-09 | 2021-06-22 | 2021-06-24 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-06-30 | N |   |   |
| LRGV-21-013 | Confirmed | Cameron | 65+ | M | 2021-05-25 | 2021-06-23 | 2021-06-26 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Partial | 2021-07-06 | U |   |   |
| LRGV-21-014 | Confirmed | Hidalgo | 50-64 | M | 2021-06-20 | 2021-06-28 | 2021-06-29 | Palm Crossing | O&amp;P, modified acid-fast/safranin | Y | Complete | 2021-07-12 | Y | Mexico - Tamaulipas | 1 |
| LRGV-21-015 | Confirmed | Hidalgo | 35-49 | F | 2021-06-12 | 2021-07-01 | 2021-07-02 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Partial | 2021-07-07 | N |   |   |
| LRGV-21-016 | Confirmed | Hidalgo | 50-64 | F | 2021-06-23 | 2021-07-02 | 2021-07-08 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-07-15 | N |   |   |
| LRGV-21-017 | Confirmed | Starr | 35-49 | F | 2021-06-07 | 2021-07-06 | 2021-07-08 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-07-19 | N |   |   |
| LRGV-21-018 | Confirmed | Hidalgo | 50-64 | M | 2021-06-14 | 2021-07-09 | 2021-07-10 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-07-19 | Y | Mexico - other | 14 |
| LRGV-21-019 | Confirmed | Hidalgo | 65+ | F | 2021-07-02 | 2021-07-15 | 2021-07-16 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-07-21 | N |   |   |
| LRGV-21-020 | Confirmed | Starr | 35-49 | F | 2021-06-25 | 2021-07-15 | 2021-07-19 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-21-021 | Not a case | Hidalgo | 18-34 | F | 2021-07-11 | 2021-07-19 | 2021-07-21 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Not attempted |   |   |   |   |
| LRGV-21-022 | Confirmed | Cameron | 50-64 | M | 2021-07-14 | 2021-07-26 | 2021-07-29 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-08-06 | Y | Mexico - Tamaulipas | 0 |
| LRGV-21-023 | Confirmed | Cameron | 50-64 | F |   | 2021-07-27 | 2021-07-30 | Out of area | GI PCR panel | N | Lost to follow-up |   |   |   |   |
| LRGV-21-024 | Confirmed | Hidalgo | 50-64 | F | 2021-06-20 | 2021-08-02 | 2021-08-05 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-08-17 | N |   |   |
| LRGV-21-025 | Confirmed | Hidalgo | 65+ | F | 2021-07-23 | 2021-08-09 | 2021-08-11 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Partial | 2021-08-30 | Y | Mexico - Tamaulipas | 0 |
| LRGV-21-026 | Confirmed | Hidalgo | 65+ | F | 2021-08-03 | 2021-08-19 | 2021-08-21 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-08-27 | U |   |   |
| LRGV-21-027 | Confirmed | Hidalgo | 65+ | M | 2021-08-02 | 2021-08-13 | 2021-08-21 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-08-24 | N |   |   |
| LRGV-21-028 | Confirmed | Cameron | 65+ | F | 2021-08-09 | 2021-08-23 | 2021-08-27 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Refused |   |   |   |   |
| LRGV-21-029 | Confirmed | Hidalgo | 35-49 | F | 2021-08-13 | 2021-09-24 | 2021-09-29 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Partial | 2021-10-06 | N |   |   |
| LRGV-21-030 | Confirmed | Hidalgo | 35-49 | F | 2021-08-05 | 2021-10-04 | 2021-10-06 | Palm Crossing | O&amp;P, modified acid-fast/safranin | Y | Partial | 2021-10-11 | Y | Mexico - Tamaulipas | 0 |
| LRGV-21-031 | Confirmed | Hidalgo | 35-49 | F | 2021-09-14 | 2021-09-30 | 2021-10-06 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-21-032 | Confirmed | Cameron | 18-34 | F | 2021-10-03 | 2021-11-24 | 2021-11-27 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Complete | 2021-12-02 | Y | Mexico - Tamaulipas | 0 |
| LRGV-22-001 | Confirmed | Hidalgo | 65+ | F | 2022-01-07 | 2022-02-07 | 2022-02-13 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-02-21 | N |   |   |
| LRGV-22-002 | Confirmed | Starr | 18-34 | F | 2022-02-11 | 2022-02-19 | 2022-02-22 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-03-03 | N |   |   |
| LRGV-22-003 | Confirmed | Hidalgo | 50-64 | M | 2022-03-01 | 2022-03-31 | 2022-04-04 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-04-18 | Y | Mexico - Nuevo Leon | 5 |
| LRGV-22-004 | Confirmed | Willacy | 35-49 | F | 2022-05-04 | 2022-05-25 | 2022-05-27 | Out of area | GI PCR panel | N | Partial | 2022-05-31 | Y | Mexico - Tamaulipas | 0 |
| LRGV-22-005 | Confirmed | Hidalgo | 18-34 | M | 2022-05-05 | 2022-05-24 | 2022-05-28 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-05-31 | Y | Mexico - Nuevo Leon | 7 |
| LRGV-22-006 | Confirmed | Hidalgo | 50-64 | F | 2022-05-21 | 2022-06-02 | 2022-06-03 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-06-07 | N |   |   |
| LRGV-22-007 | Confirmed | Cameron | 18-34 | F | 2022-05-23 | 2022-06-07 | 2022-06-12 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-06-20 | Y | Mexico - Tamaulipas | 0 |
| LRGV-22-008 | Confirmed | Hidalgo | 50-64 | F | 2022-05-24 | 2022-06-13 | 2022-06-16 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-22-009 | Confirmed | Hidalgo | 65+ | F | 2022-06-02 | 2022-06-20 | 2022-06-23 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-06-27 | N |   |   |
| LRGV-22-010 | Confirmed | Hidalgo | 50-64 | F | 2022-06-06 | 2022-06-17 | 2022-06-23 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-07-04 | N |   |   |
| LRGV-22-011 | Confirmed | Cameron | 65+ | F | 2022-06-15 | 2022-06-24 | 2022-06-25 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-07-07 | Y | Mexico - Tamaulipas | 0 |
| LRGV-22-012 | Confirmed | Hidalgo | 0-17 | F | 2022-06-12 | 2022-06-27 | 2022-06-29 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-07-04 | N |   |   |
| LRGV-22-013 | Confirmed | Hidalgo | 35-49 | M |   | 2022-06-28 | 2022-06-29 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-22-014 | Confirmed | Hidalgo | 35-49 | M | 2022-06-15 | 2022-06-24 | 2022-07-02 | Out of area | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-07-11 | U |   |   |
| LRGV-22-015 | Confirmed | Willacy | 18-34 | F | 2022-05-07 | 2022-06-30 | 2022-07-04 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Refused |   |   |   |   |
| LRGV-22-016 | Confirmed | Hidalgo | 18-34 | M | 2022-06-25 | 2022-07-04 | 2022-07-05 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-07-13 | N |   |   |
| LRGV-22-017 | Confirmed | Hidalgo | 50-64 | M | 2022-06-25 | 2022-07-04 | 2022-07-07 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-07-25 | N |   |   |
| LRGV-22-018 | Confirmed | Cameron | 50-64 | F | 2022-07-02 | 2022-07-08 | 2022-07-09 | Out of area | GI PCR panel | N | Complete | 2022-07-14 | Y | Mexico - Tamaulipas | 3 |
| LRGV-22-019 | Confirmed | Hidalgo | 50-64 | F | 2022-06-21 | 2022-07-11 | 2022-07-12 | Tepeguaje | O&amp;P, modified acid-fast/safranin | Y | Complete | 2022-07-15 | N |   |   |
| LRGV-22-020 | Confirmed | Cameron | 0-17 | F | 2022-06-06 | 2022-07-11 | 2022-07-14 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-07-20 | N |   |   |
| LRGV-22-021 | Confirmed | Hidalgo | 35-49 | F | 2022-06-27 | 2022-07-13 | 2022-07-15 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Lost to follow-up |   |   |   |   |
| LRGV-22-022 | Confirmed | Cameron | 50-64 | F | 2022-06-24 | 2022-07-15 | 2022-07-20 | Tepeguaje | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-08-02 | N |   |   |
| LRGV-22-023 | Probable | Cameron | 35-49 | F | 2022-06-26 |   | 2022-07-20 |   |   | Y | Complete | 2022-08-01 | N |   |   |
| LRGV-22-024 | Probable | Cameron | 35-49 | F | 2022-06-23 |   | 2022-07-21 |   |   | N | Complete | 2022-08-01 | N |   |   |
| LRGV-22-025 | Confirmed | Cameron | 50-64 | F | 2022-06-24 | 2022-07-19 | 2022-07-23 | Arroyo | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-08-01 | N |   |   |
| LRGV-22-026 | Confirmed | Hidalgo | 65+ | F | 2022-06-17 | 2022-07-20 | 2022-07-23 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Partial | 2022-07-26 | Y | Honduras | 3 |
| LRGV-22-027 | Confirmed | Hidalgo | 50-64 | M | 2022-07-04 | 2022-07-21 | 2022-07-24 | Palm Crossing | O&amp;P, modified acid-fast/safranin | N | Complete | 2022-08-03 | Y | Mexico - other | 10 |

… (259 more rows and more columns in the original file)

## import\_lot\_sampling\_2023-2025.xlsx

[Open the file](inputs/import_lot_sampling_2023-2025.xlsx) · Excel workbook, 10 KB

**Sheet: Lot sampling**

| Member sampling of imported produce for Cyclospora, 2023-2025 |   |   |   |   |
|---|---|---|---|---|
| One composite sample per lot, taken at member cold storage in Pharr and McAllen. Real-time PCR. |   |   |   |   |
| Year | Month | Commodity | Lots sampled | Lots positive |
| 2023 | 1 | Cilantro | 33 | 0 |
| 2023 | 1 | Green onion | 12 | 0 |
| 2023 | 1 | Romaine / leaf lettuce | 9 | 0 |
| 2023 | 1 | Basil | 6 | 0 |
| 2023 | 2 | Cilantro | 37 | 0 |
| 2023 | 2 | Green onion | 12 | 0 |
| 2023 | 2 | Romaine / leaf lettuce | 8 | 0 |
| 2023 | 2 | Basil | 6 | 0 |
| 2023 | 3 | Cilantro | 34 | 0 |
| 2023 | 3 | Green onion | 11 | 0 |
| 2023 | 3 | Romaine / leaf lettuce | 9 | 0 |
| 2023 | 3 | Basil | 5 | 0 |
| 2023 | 4 | Cilantro | 39 | 0 |
| 2023 | 4 | Green onion | 15 | 0 |
| 2023 | 4 | Romaine / leaf lettuce | 9 | 0 |
| 2023 | 4 | Basil | 7 | 0 |
| 2023 | 5 | Cilantro | 43 | 0 |
| 2023 | 5 | Green onion | 14 | 0 |
| 2023 | 5 | Romaine / leaf lettuce | 9 | 0 |
| 2023 | 5 | Basil | 8 | 0 |
| 2023 | 6 | Cilantro | 43 | 2 |
| 2023 | 6 | Green onion | 15 | 0 |
| 2023 | 6 | Romaine / leaf lettuce | 11 | 1 |
| 2023 | 6 | Basil | 6 | 0 |
| 2023 | 7 | Cilantro | 38 | 1 |
| 2023 | 7 | Green onion | 14 | 0 |
| 2023 | 7 | Romaine / leaf lettuce | 10 | 0 |
| 2023 | 7 | Basil | 6 | 0 |
| 2023 | 8 | Cilantro | 32 | 0 |
| 2023 | 8 | Green onion | 15 | 0 |
| 2023 | 8 | Romaine / leaf lettuce | 12 | 0 |
| 2023 | 8 | Basil | 6 | 0 |
| 2023 | 9 | Cilantro | 26 | 0 |
| 2023 | 9 | Green onion | 12 | 0 |
| 2023 | 9 | Romaine / leaf lettuce | 8 | 0 |
| 2023 | 9 | Basil | 6 | 0 |
| 2023 | 10 | Cilantro | 36 | 0 |
| 2023 | 10 | Green onion | 14 | 0 |
| 2023 | 10 | Romaine / leaf lettuce | 8 | 0 |
| 2023 | 10 | Basil | 6 | 0 |
| 2023 | 11 | Cilantro | 28 | 0 |
| 2023 | 11 | Green onion | 12 | 0 |
| 2023 | 11 | Romaine / leaf lettuce | 8 | 0 |
| 2023 | 11 | Basil | 6 | 0 |
| 2023 | 12 | Cilantro | 43 | 0 |
| 2023 | 12 | Green onion | 15 | 0 |
| 2023 | 12 | Romaine / leaf lettuce | 9 | 0 |
| 2023 | 12 | Basil | 6 | 0 |
| 2024 | 1 | Cilantro | 34 | 0 |
| 2024 | 1 | Green onion | 12 | 0 |
| 2024 | 1 | Romaine / leaf lettuce | 9 | 0 |
| 2024 | 1 | Basil | 5 | 0 |
| 2024 | 2 | Cilantro | 34 | 0 |
| 2024 | 2 | Green onion | 11 | 0 |
| 2024 | 2 | Romaine / leaf lettuce | 9 | 0 |
| 2024 | 2 | Basil | 6 | 0 |
| 2024 | 3 | Cilantro | 25 | 0 |

… (87 more rows in the original file)

**Sheet: Cilantro lots 2025**

| Cilantro lots entering through the Pharr, Progreso and Los Indios bridges, 2025 |   |
|---|---|
| All importers, not only coalition members. Counted from entry filings. |   |
| Month | Lots |
| 1 | 1790 |
| 2 | 1640 |
| 3 | 1830 |
| 4 | 1760 |
| 5 | 1810 |
| 6 | 1720 |
| 7 | 1690 |
| 8 | 1740 |
| 9 | 1650 |
| 10 | 1720 |
| 11 | 1780 |
| 12 | 1910 |
| Total | 21040 |

**Sheet: Notes**

- Notes on the sampling program
- Nine member importers take part. Sampling is voluntary and runs all year. Warehouse staff pull lots from each week's arrivals on a fixed rotation.
- A positive means Cyclospora cayetanensis DNA was found and confirmed by sequencing. PCR cannot tell whether the oocysts were alive or able to infect.
- Positive lots were held and destroyed, and the supplier was notified.
- Packaged salad mixes are not sampled. Nearly all of those sold in the Valley come by truck from processors in California and Arizona and do not cross the bridges.
- Program contact: Denise Wang.

## lab\_testing\_volumes\_2021-2025.xlsx

[Open the file](inputs/lab_testing_volumes_2021-2025.xlsx) · Excel workbook, 11 KB

**Sheet: Monthly volumes**

| Patients tested for Cyclospora, by laboratory and month, 2021-2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Residents of Cameron, Hidalgo, Starr and Willacy counties only. Month is month of specimen collection. |   |   |   |   |   |
| Laboratory | Year | Month | Method | Patients tested | Patients positive |
| Palm Crossing | 2021 | 1 | O&amp;P, modified acid-fast/safranin | 36 | 1 |
| Palm Crossing | 2021 | 2 | O&amp;P, modified acid-fast/safranin | 36 | 0 |
| Palm Crossing | 2021 | 3 | O&amp;P, modified acid-fast/safranin | 38 | 0 |
| Palm Crossing | 2021 | 4 | O&amp;P, modified acid-fast/safranin | 46 | 2 |
| Palm Crossing | 2021 | 5 | O&amp;P, modified acid-fast/safranin | 50 | 2 |
| Palm Crossing | 2021 | 6 | O&amp;P, modified acid-fast/safranin | 60 | 2 |
| Palm Crossing | 2021 | 7 | O&amp;P, modified acid-fast/safranin | 73 | 3 |
| Palm Crossing | 2021 | 8 | O&amp;P, modified acid-fast/safranin | 56 | 2 |
| Palm Crossing | 2021 | 9 | O&amp;P, modified acid-fast/safranin | 47 | 1 |
| Palm Crossing | 2021 | 10 | O&amp;P, modified acid-fast/safranin | 43 | 1 |
| Palm Crossing | 2021 | 11 | O&amp;P, modified acid-fast/safranin | 43 | 0 |
| Palm Crossing | 2021 | 12 | O&amp;P, modified acid-fast/safranin | 37 | 0 |
| Palm Crossing | 2022 | 1 | O&amp;P, modified acid-fast/safranin | 37 | 0 |
| Palm Crossing | 2022 | 2 | O&amp;P, modified acid-fast/safranin | 35 | 1 |
| Palm Crossing | 2022 | 3 | O&amp;P, modified acid-fast/safranin | 47 | 0 |
| Palm Crossing | 2022 | 4 | O&amp;P, modified acid-fast/safranin | 44 | 0 |
| Palm Crossing | 2022 | 5 | O&amp;P, modified acid-fast/safranin | 50 | 0 |
| Palm Crossing | 2022 | 6 | O&amp;P, modified acid-fast/safranin | 60 | 4 |
| Palm Crossing | 2022 | 7 | O&amp;P, modified acid-fast/safranin | 64 | 8 |
| Palm Crossing | 2022 | 8 | O&amp;P, modified acid-fast/safranin | 56 | 3 |
| Palm Crossing | 2022 | 9 | O&amp;P, modified acid-fast/safranin | 46 | 0 |
| Palm Crossing | 2022 | 10 | O&amp;P, modified acid-fast/safranin | 45 | 0 |
| Palm Crossing | 2022 | 11 | O&amp;P, modified acid-fast/safranin | 32 | 0 |
| Palm Crossing | 2022 | 12 | O&amp;P, modified acid-fast/safranin | 34 | 1 |
| Palm Crossing | 2023 | 1 | O&amp;P, modified acid-fast/safranin | 38 | 0 |
| Palm Crossing | 2023 | 2 | O&amp;P, modified acid-fast/safranin | 36 | 1 |
| Palm Crossing | 2023 | 3 | GI PCR panel | 215 | 0 |
| Palm Crossing | 2023 | 4 | GI PCR panel | 193 | 1 |
| Palm Crossing | 2023 | 5 | GI PCR panel | 201 | 5 |
| Palm Crossing | 2023 | 6 | GI PCR panel | 261 | 10 |
| Palm Crossing | 2023 | 7 | GI PCR panel | 252 | 11 |
| Palm Crossing | 2023 | 8 | GI PCR panel | 230 | 7 |
| Palm Crossing | 2023 | 9 | GI PCR panel | 207 | 4 |
| Palm Crossing | 2023 | 10 | GI PCR panel | 210 | 2 |
| Palm Crossing | 2023 | 11 | GI PCR panel | 180 | 0 |
| Palm Crossing | 2023 | 12 | GI PCR panel | 171 | 0 |
| Palm Crossing | 2024 | 1 | GI PCR panel | 194 | 0 |
| Palm Crossing | 2024 | 2 | GI PCR panel | 203 | 0 |
| Palm Crossing | 2024 | 3 | GI PCR panel | 228 | 1 |
| Palm Crossing | 2024 | 4 | GI PCR panel | 204 | 1 |
| Palm Crossing | 2024 | 5 | GI PCR panel | 253 | 5 |
| Palm Crossing | 2024 | 6 | GI PCR panel | 265 | 10 |
| Palm Crossing | 2024 | 7 | GI PCR panel | 266 | 18 |
| Palm Crossing | 2024 | 8 | GI PCR panel | 246 | 4 |
| Palm Crossing | 2024 | 9 | GI PCR panel | 231 | 4 |
| Palm Crossing | 2024 | 10 | GI PCR panel | 225 | 0 |
| Palm Crossing | 2024 | 11 | GI PCR panel | 221 | 0 |
| Palm Crossing | 2024 | 12 | GI PCR panel | 198 | 0 |
| Palm Crossing | 2025 | 1 | GI PCR panel | 202 | 0 |
| Palm Crossing | 2025 | 2 | GI PCR panel | 197 | 1 |
| Palm Crossing | 2025 | 3 | GI PCR panel | 207 | 2 |
| Palm Crossing | 2025 | 4 | GI PCR panel | 214 | 2 |
| Palm Crossing | 2025 | 5 | GI PCR panel | 234 | 2 |
| Palm Crossing | 2025 | 6 | GI PCR panel | 270 | 8 |
| Palm Crossing | 2025 | 7 | GI PCR panel | 310 | 21 |
| Palm Crossing | 2025 | 8 | GI PCR panel | 264 | 9 |
| Palm Crossing | 2025 | 9 | GI PCR panel | 246 | 1 |

… (123 more rows in the original file)

**Sheet: Notes**

- Notes from the three laboratories
- Compiled August 2026 by Monique Ortiz, Valley Safe Table Coalition, from reports run by each laboratory.
- Counts are patients, not specimens. A patient with more than one specimen in the same illness is counted once, in the month of the first positive, or of the first specimen if all were negative.
- Positives were matched to the regional case file. Every positive in this workbook is a confirmed case there under the same laboratory name.
- Palm Crossing (McAllen) serves hospitals and clinics in Hidalgo and Starr counties. Until February 2023 it ran the modified acid-fast/safranin stain only when the ordering clinician wrote in Cyclospora. Since March 1, 2023 every stool sent for a GI PCR panel is tested for Cyclospora, whether or not the clinician asked.
- Arroyo (Harlingen) serves Cameron and Willacy counties. It made the same change on February 1, 2024.
- Tepeguaje (Edinburg) takes outpatient work from all four counties. It has used stain on request for the whole period and has no plans to change.
- Reference laboratories outside the Valley ("Out of area" in the case file) could not give us numbers tested.
- A routine ova and parasite exam without the special stain does not look for Cyclospora. Routine O&amp;P exams are not counted here.

## policy\_options\_for\_vote.docx

[Open the file](inputs/policy_options_for_vote.docx) · Word document, 37 KB

Valley Safe Table Coalition policy working group. Compiled by Lorraine Jones, September 29, 2026. For the steering committee vote on November 12, 2026.

The committee will carry no more than two of these to Austin. Members put each one forward. The working group has tidied the wording and gathered the costs, and has taken no position.

#### Option 1. Summer testing in clinics

From May 1 to August 31, member clinics and urgent care centers order a Cyclospora-capable test for any patient with diarrhea lasting seven days or more. The state reimburses the test for uninsured patients.

| **Item**       | **Detail**                                                                           |
|----------------|--------------------------------------------------------------------------------------|
| Who pays       | State general revenue                                                                |
| Cost           | \$118 per test. About 1,400 uninsured patients tested each season, \$165,200 a year. |
| Put forward by | Clinic members                                                                       |

#### Option 2. Faster case interviews

The state funds two seasonal interviewers, May through September, shared by the four county health departments. Every reported case is interviewed within five calendar days of the report, using the standard national questionnaire.

| **Item**       | **Detail**                                       |
|----------------|--------------------------------------------------|
| Who pays       | State general revenue                            |
| Cost           | \$96,000 a year for salaries, mileage and phones |
| Put forward by | County health department members                 |

#### Option 3. Test and hold on imported cilantro

State law requires every lot of cilantro entering through the Valley bridges to be sampled, tested for Cyclospora and held until the result is back, in every month of the year.

| **Item**       | **Detail**                                                                                                                     |
|----------------|--------------------------------------------------------------------------------------------------------------------------------|
| Who pays       | Importers                                                                                                                      |
| Cost           | \$310 per lot for sampling, testing and about two days of cold storage. Yearly lot counts are in the import sampling workbook. |
| Put forward by | Two school nutrition directors                                                                                                 |

#### Option 4. Wash-your-produce campaign

A bilingual radio, social media and grocery store campaign from April through August. The main message is that washing fresh produce well at home prevents Cyclospora infection.

| **Item**       | **Detail**                         |
|----------------|------------------------------------|
| Who pays       | State grant, with donated air time |
| Cost           | \$60,000 a year                    |
| Put forward by | Two retail members                 |

## population\_estimates\_2021-2025.xlsx

[Open the file](inputs/population_estimates_2021-2025.xlsx) · Excel workbook, 8 KB

**Sheet: County totals**

| Lower Rio Grande Valley resident population, July 1 estimates |   |   |   |   |   |
|---|---|---|---|---|---|
| Planning estimates rounded to the nearest 100. Valley Regional Data Cooperative, release 2026-B (June 2026). |   |   |   |   |   |
| County | 2021 | 2022 | 2023 | 2024 | 2025 |
| Cameron | 423200 | 425900 | 427700 | 430600 | 432900 |
| Hidalgo | 880900 | 889000 | 898500 | 909300 | 918600 |
| Starr | 65900 | 65900 | 66000 | 66200 | 66300 |
| Willacy | 20300 | 20200 | 20100 | 20100 | 20000 |
| Four-county total | 1390300 | 1401000 | 1412300 | 1426200 | 1437800 |

**Sheet: By age group**

| Resident population by county, year and age group |   |   |   |
|---|---|---|---|
| Same release. Age groups sum to the county totals. |   |   |   |
| County | Year | Age group | Population |
| Cameron | 2021 | 0-17 | 127400 |
| Cameron | 2021 | 18-34 | 98200 |
| Cameron | 2021 | 35-49 | 78700 |
| Cameron | 2021 | 50-64 | 63900 |
| Cameron | 2021 | 65+ | 55000 |
| Cameron | 2022 | 0-17 | 127100 |
| Cameron | 2022 | 18-34 | 98900 |
| Cameron | 2022 | 35-49 | 79200 |
| Cameron | 2022 | 50-64 | 64500 |
| Cameron | 2022 | 65+ | 56200 |
| Cameron | 2023 | 0-17 | 126600 |
| Cameron | 2023 | 18-34 | 99200 |
| Cameron | 2023 | 35-49 | 79600 |
| Cameron | 2023 | 50-64 | 65000 |
| Cameron | 2023 | 65+ | 57300 |
| Cameron | 2024 | 0-17 | 126400 |
| Cameron | 2024 | 18-34 | 99800 |
| Cameron | 2024 | 35-49 | 80100 |
| Cameron | 2024 | 50-64 | 65700 |
| Cameron | 2024 | 65+ | 58600 |
| Cameron | 2025 | 0-17 | 126000 |
| Cameron | 2025 | 18-34 | 100500 |
| Cameron | 2025 | 35-49 | 80500 |
| Cameron | 2025 | 50-64 | 66200 |
| Cameron | 2025 | 65+ | 59700 |
| Hidalgo | 2021 | 0-17 | 281000 |
| Hidalgo | 2021 | 18-34 | 212300 |
| Hidalgo | 2021 | 35-49 | 167400 |
| Hidalgo | 2021 | 50-64 | 124200 |
| Hidalgo | 2021 | 65+ | 96000 |
| Hidalgo | 2022 | 0-17 | 281400 |
| Hidalgo | 2022 | 18-34 | 214200 |
| Hidalgo | 2022 | 35-49 | 168900 |
| Hidalgo | 2022 | 50-64 | 125800 |
| Hidalgo | 2022 | 65+ | 98700 |
| Hidalgo | 2023 | 0-17 | 282100 |
| Hidalgo | 2023 | 18-34 | 216600 |
| Hidalgo | 2023 | 35-49 | 170700 |
| Hidalgo | 2023 | 50-64 | 127600 |
| Hidalgo | 2023 | 65+ | 101500 |
| Hidalgo | 2024 | 0-17 | 283200 |
| Hidalgo | 2024 | 18-34 | 219100 |
| Hidalgo | 2024 | 35-49 | 172800 |
| Hidalgo | 2024 | 50-64 | 129600 |
| Hidalgo | 2024 | 65+ | 104600 |
| Hidalgo | 2025 | 0-17 | 283800 |
| Hidalgo | 2025 | 18-34 | 221400 |
| Hidalgo | 2025 | 35-49 | 174500 |
| Hidalgo | 2025 | 50-64 | 131400 |
| Hidalgo | 2025 | 65+ | 107500 |
| Starr | 2021 | 0-17 | 21500 |
| Starr | 2021 | 18-34 | 15300 |
| Starr | 2021 | 35-49 | 11600 |
| Starr | 2021 | 50-64 | 9400 |
| Starr | 2021 | 65+ | 8100 |
| Starr | 2022 | 0-17 | 21400 |
| Starr | 2022 | 18-34 | 15300 |

… (43 more rows in the original file)

## valley\_food\_habits\_survey\_2024\_topline.pdf

[Open the file](inputs/valley_food_habits_survey_2024_topline.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Valley Food Habits Survey 2024: topline results
Prepared for the Valley Safe Table Coalition by Natalie Brooks, survey manager, Citrus Belt Survey
Research, Edinburg. Report CBSR-24-31, October 7, 2024.
How the survey was done
Adults aged 18 and over living in Cameron, Hidalgo, Starr and Willacy counties were interviewed by phone
or text-to-web, in English or Spanish, from May 6 to August 25, 2024. Numbers were drawn at random
from cell and landline frames. There were 604 completed interviews and the response rate was 17
percent. Results are weighted by county, age, sex and education. The confidence intervals allow for the
weighting (average design effect 1.4).
Table 1. Foods eaten raw or uncooked in the past 14 days
Q
Item as read
Weighted %
95% CI
Q7a
Fresh cilantro, including in salsa or on tacos
81
77 to 85
Q7b
Packaged salad mix or chopped romaine, at home or in a
restaurant
44
39 to 49
Q7c
Green onions, not cooked
38
33 to 43
Q7d
Fresh raspberries
17
13 to 21
Q7e
Fresh basil, not cooked
9
6 to 12
Q7f
Snow peas or sugar snap peas, not cooked
6
4 to 8
The wording and the 14-day window match the food questions in the regional cyclosporiasis interview.
"Don't know" was 2 percent or less on every item and is left out of the base.
Table 2. Travel and handling of produce
Q
Item
Weighted %
95% CI
Q11
Spent any time in Mexico or another country outside the US and
Canada in the past 14 days, same-day trips included
21
17 to 25
Q14
Always or usually rinse fresh produce under running water before
eating it raw
88
85 to 91
Q15
Soak leafy greens or herbs in disinfectant drops, vinegar or diluted
bleach at least some of the time
36
31 to 41

--- page 2 of 2 ---
Table 3. Diarrheal illness and care
Q
Item
Base
(unweighted)
Weighted %
95% CI
Q18
Had diarrhea lasting 7 days or more in the past 12
months
604
4
2 to 6
Q19
Of those, saw a doctor, nurse or clinic about it
27
41
19 to 63
Q20
Of those who saw someone, gave a stool sample
11
*
*
* Base too small to report. Treat Q19 with caution for the same reason.
Who took part
Group
Interviews
Weighted share %
Hidalgo County
371
63
Cameron County
187
31
Starr County
33
5
Willacy County
13
1
Aged 18 to 34
142
34
Aged 35 to 49
158
27
Aged 50 to 64
169
21
Aged 65 and over
135
18
Interviewed in Spanish
229
36
Using these results
The survey describes adults only. All answers are self-reported. County-level food results are not
published because the Starr and Willacy samples are too small.
```
