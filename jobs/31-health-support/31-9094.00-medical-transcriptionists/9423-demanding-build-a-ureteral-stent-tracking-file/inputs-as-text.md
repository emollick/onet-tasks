# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HIM-14\_Report\_and\_Stent\_File\_Standard.docx

[Open the file](inputs/HIM-14_Report_and_Stent_File_Standard.docx) · Word document, 37 KB

#### HIM-14 Report Index and Stent File

Arroyo Crest Urology Medical Group, Inc. Owner: Winona Esposito, Health Information Manager Revised November 3, 2025

##### 1. Purpose

This standard covers the report index and the ureteral stent file. The stent file is read by physicians and by the recall nurse. It shows every ureteral stent placed, changed or reported in our patients and where each one stands.

##### 2. Patients

- Each person has one row and one Patient_ID. Where a person has more than one chart, the lowest chart number is kept as the Patient_ID and the others are listed beside it.

- Give the basis for every combined chart. A match on name alone is not enough.

- Charts with no reports are still listed.

##### 3. Report index

- One row for each TR number, in TR order. No TR number is left out, including copies and preliminary versions.

- Patient_ID is the person the report is about. Chart_On_Report is the number printed on the report, blank if none.

- Date_Of_Service is the day the patient was seen, operated on or imaged, or the day the specimen was collected. For a discharge summary it is the date of discharge.

- Report_Type: OP operative report; PROC procedure note; XR plain film; CT; US ultrasound; LAB laboratory; PATH pathology; OV office visit; TEL telephone; ED emergency department; DS discharge summary.

- Version: F final; P preliminary; A addendum; D duplicate copy.

- Access: S standard; R restricted. Restricted is used for a report to which federal or California law gives more protection than it gives the general medical record.

##### 4. Stent file

- One row for each stent on each side. An exchange ends one row and begins another.

- Planned_Out is the date given by the operating physician, or worked out from the interval stated. It is left blank if the physician gave neither.

- Status: In, the stent or any part of it is in the patient. Out, the stent is out. Unconfirmed, the reports leave it open. Closed, no further follow-up is possible; give the reason.

- Status and dates rest on the reports. Cite the TR numbers relied on for placement and for removal.

- Days_In is counted from the date placed to the date out, or to the as-of date if the stent is in.

- Lot_No is recorded where it is known, for use in a manufacturer recall.

##### 5. Queries

- Anything a reader must settle goes on the Queries sheet with the TR numbers and the person who can answer it. Signed reports are never altered, and no report is re-filed to another patient until the query is answered; the index shows where it is believed to belong.

- Clinical questions go to Sanjay Barnes, MD. Corrections to a dictated report go to its author; Dr. Padilla is available by arrangement until March 31, 2026, and Dr. Wilson is on our staff. Identity, filing and privacy questions go to Winona Esposito. Missing or outside records go to Ama Moreno, RN.

## Padilla\_Appointments.csv

[Open the file](inputs/Padilla_Appointments.csv) · CSV table, 10 KB

| appt\_date | time | chart | last\_name | first\_name | provider | appt\_type | status | comment |
|---|---|---|---|---|---|---|---|---|
| 12/12/2024 | 9:15 | 20264 | Whitfield | Lorraine | Padilla | Suite - stent change | Completed |   |
| 03/13/2025 | 8:45 | 20264 | Whitfield | Lorraine | Padilla | Suite - stent change | Completed |   |
| 04/15/2025 | 10:15 | 19624 | Washington | Clarence | Padilla | Suite - stent change | Completed |   |
| 06/12/2025 | 12:00 | 20264 | Whitfield | Lorraine | Padilla | Suite - stent change | Completed |   |
| 06/24/2025 | 7:00 | 19377 | Kowalski | Henry | Padilla | Suite - stent change | Completed |   |
| 07/08/2025 | 9:00 | 20582 | Castellanos | Rigoberto | Padilla | Suite - ureteroscopy left | Completed |   |
| 07/10/2025 | 13:00 | 20512 | Flores | Yolanda | Padilla | Suite - ureteroscopy right | Completed |   |
| 07/15/2025 | 10:45 | 19624 | Washington | Clarence | Padilla | Suite - stent change | Completed |   |
| 07/17/2025 | 8:00 | 20234 | Garcia | Ernesto | Padilla | Suite - ureteroscopy right | Completed |   |
| 07/21/2025 | 8:30 | 20512 | Flores | Yolanda | Padilla | Office cysto - stent removal | Completed |   |
| 07/21/2025 | 10:45 | 20582 | Castellanos | Rigoberto | Padilla | Office cysto - stent removal | Completed |   |
| 07/22/2025 | 10:45 | 20812 | Thompson | Walter | Wilson | Suite - ureteroscopy left | Completed |   |
| 07/29/2025 | 9:30 | 20668 | Tran | Minh | Padilla | Suite - ureteroscopy left | Completed |   |
| 07/31/2025 | 10:30 | 20780 | Baker | Susan | Padilla | Suite - ureteroscopy left | Completed |   |
| 08/01/2025 | 9:30 | 20234 | Garcia | Ernesto | Padilla | Office cysto - stent removal | Completed |   |
| 08/05/2025 | 10:45 | 19955 | Feldman | Arthur | Padilla | Suite - ureteroscopy left | Completed |   |
| 08/06/2025 | 11:45 | 20812 | Thompson | Walter | Wilson | Office cysto - stent removal | Completed |   |
| 08/07/2025 | 10:15 | 20903 | Lee | David | Wilson | Suite - ureteroscopy right | Completed |   |
| 08/12/2025 | 7:15 | 20958 | Petrosyan | Anahit | Padilla | Suite - ureteroscopy right | Completed |   |
| 08/12/2025 | 9:15 | 20079 | Brooks | Reginald | Padilla | Suite - TURBT | Completed |   |
| 08/13/2025 | 7:00 | 20668 | Tran | Minh | Padilla | Office cysto - stent removal | Completed |   |
| 08/14/2025 | 7:15 | 20845 | Choi | Hyun-woo | Padilla | Suite - ureteroscopy right | Completed |   |
| 08/19/2025 | 9:00 | 20539 | Ellison | Brenda | Padilla | Suite - ureteroscopy left | Completed |   |
| 08/20/2025 | 7:30 | 20903 | Lee | David | Wilson | Office cysto - stent removal | Completed |   |
| 08/20/2025 | 10:45 | 20155 | Rivera | Samuel | Padilla | Office visit | Completed |   |
| 08/21/2025 | 10:15 | 20921 | Medina | Patricia | Padilla | Suite - ureteroscopy right | Completed |   |
| 08/22/2025 | 8:45 | 20845 | Choi | Hyun-woo | Padilla | Office cysto - stent removal | Completed |   |
| 08/22/2025 | 11:15 | 20780 | Baker | Susan | Padilla | Office cysto - stent removal | Completed |   |
| 08/26/2025 | 9:00 | 20690 | Avakian | Levon | Padilla | Suite - ureteroscopy right | Completed |   |
| 08/26/2025 | 13:00 | 20349 | Ohanian | Vartan | Padilla | Suite - ureteroscopy left | Completed |   |
| 08/28/2025 | 10:00 | 20975 | Robinson | Andre | Padilla | Suite - ureteroscopy left | Completed |   |
| 09/02/2025 | 9:00 | 20615 | Lim | Grace | Wilson | Suite - ureteroscopy right | Completed |   |
| 09/03/2025 | 13:45 | 19712 | Goldberg | Martin | Padilla | Office procedure - biopsy | Completed |   |
| 09/05/2025 | 7:45 | 20539 | Ellison | Brenda | Padilla | Office cysto - stent removal | Completed |   |
| 09/09/2025 | 10:00 | 21046 | Keshishian | Hasmik | Wilson | Suite - ureteroscopy left | Completed |   |
| 09/10/2025 | 7:30 | 20958 | Petrosyan | Anahit | Padilla | Office cysto - stent removal | Cancelled - patient |   |
| 09/10/2025 | 10:15 | 20690 | Avakian | Levon | Padilla | Office cysto - stent removal | Completed |   |
| 09/11/2025 | 9:00 | 20539 | Ellison | Brenda | Padilla | Suite - ureteroscopy left | Completed |   |
| 09/11/2025 | 10:30 | 21083 | Cruz | Fernando | Padilla | Suite - ureteroscopy right | Completed |   |
| 09/12/2025 | 11:00 | 20264 | Whitfield | Lorraine | Padilla | Office visit | Completed |   |
| 09/12/2025 | 11:30 | 20975 | Robinson | Andre | Padilla | Office cysto - stent removal | Completed |   |
| 09/12/2025 | 13:00 | 20512 | Flores | Yolanda | Padilla | Office visit | Completed |   |
| 09/16/2025 | 8:15 | 20733 | Nguyen | Thanh | Padilla | Suite - ureteroscopy right | Completed |   |
| 09/16/2025 | 9:45 | 21095 | Santos | Bernadette | Padilla | Suite - ureteroscopy left | Completed |   |
| 09/17/2025 | 7:30 | 19712 | Goldberg | Martin | Padilla | Office visit | Completed |   |
| 09/17/2025 | 13:00 | 21121 | Lim-Santos | Grace | Wilson | Office cysto - stent removal | Completed |   |
| 09/18/2025 | 7:30 | 20741 | Nguyen | Thanh | Padilla | Suite - ureteroscopy right | Completed |   |
| 09/19/2025 | 7:30 | 21083 | Cruz | Fernando | Padilla | Office cysto - stent removal | Completed |   |
| 09/19/2025 | 10:15 | 21137 | Zamora | Lucia | Wilson | Office visit | Completed |   |
| 09/19/2025 | 14:30 | 20921 | Medina | Patricia | Padilla | Office cysto - stent removal | Completed |   |
| 09/23/2025 | 9:00 | 21129 | Lee | David | Padilla | Suite - ureteroscopy left | Completed |   |
| 09/23/2025 | 10:30 | 19377 | Kowalski | Henry | Padilla | Suite - stent change | Completed |   |
| 09/24/2025 | 9:45 | 21046 | Keshishian | Hasmik | Wilson | Office cysto - stent removal | Completed |   |
| 09/25/2025 | 10:45 | 21102 | Dominguez | Alma | Wilson | Suite - ureteroscopy bilateral | Completed |   |
| 09/26/2025 | 14:30 | 20860 | Carter | Denise | Wilson | Office visit | Completed |   |
| 09/29/2025 | 8:00 | 20958 | Petrosyan | Anahit | Padilla | Office cysto - stent removal | Completed |   |
| 09/30/2025 | 13:00 | 21116 | Vargas | Raul | Padilla | Suite - ureteroscopy right | Completed |   |
| 10/01/2025 | 10:15 | 20733 | Nguyen | Thanh | Padilla | Office cysto - stent removal | No show |   |
| 10/01/2025 | 13:30 | 21095 | Santos | Bernadette | Padilla | Office cysto - stent removal | Completed |   |

… (65 more rows in the original file)

## Padilla\_Chart\_Index.xlsx

[Open the file](inputs/Padilla_Chart_Index.xlsx) · Excel workbook, 11 KB

**Sheet: Charts**

| Chart | Last | First | MI | DOB | Sex | Phone | Address | Opened | Last visit | Photo ID seen | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 18302 | Bautista | Renato | S | 1949-12-08 | M | 213-555-0146 | 238 N Coronado St, Los Angeles, CA 90026 | 2016-08-15 | 2016-10-14 | N |   |
| 18850 | Thompson | Walter | E | 1944-01-30 | M | 323-555-0151 | 2932 Hillcrest Dr, Los Angeles, CA 90016 | 2017-06-12 | 2025-11-19 | Y | Sr. |
| 19377 | Kowalski | Henry | J | 1938-10-30 | M | 323-555-0108 | 1740 N Serrano Ave, Los Angeles, CA 90027 | 2019-02-04 | 2025-09-23 | Y |   |
| 19530 | Duarte | Felix |   | 1940-01-12 | M | 323-555-0121 | 2915 Malabar St, Los Angeles, CA 90033 | 2019-08-06 | 2024-03-02 | Y |   |
| 19624 | Washington | Clarence | T | 1951-02-06 | M | 323-555-0103 | 3711 S Budlong Ave, Los Angeles, CA 90007 | 2019-11-26 | 2025-10-14 | Y |   |
| 19712 | Goldberg | Martin | I | 1952-06-20 | M | 323-555-0148 | 160 S Fuller Ave, Los Angeles, CA 90036 | 2020-03-10 | 2025-09-17 | Y |   |
| 19846 | Sarkisian | Anahit |   | 1974-11-27 | F | 323-555-0139 | 1177 N Kenmore Ave, Los Angeles, CA 90029 | 2020-08-17 | 2020-11-10 | N |   |
| 19888 | Stein | Miriam |   | 1945-07-29 | F | 323-555-0160 | 419 N Orange Dr, Los Angeles, CA 90036 | 2020-09-25 | 2024-05-21 | Y |   |
| 19955 | Feldman | Arthur | B | 1946-05-11 | M | 323-555-0133 | 811 N Curson Ave, Los Angeles, CA 90046 | 2020-11-27 | 2025-08-05 | Y |   |
| 20079 | Brooks | Reginald |   | 1947-08-09 | M | 323-555-0106 | 2222 W 75th St, Los Angeles, CA 90043 | 2021-05-14 | 2025-08-12 | Y |   |
| 20099 | Goldburg | Martin |   | 1952-06-20 | M | 323-555-0148 | 160 S Fuller Ave, Los Angeles, CA 90036 | 2021-06-15 | 2021-06-15 | N |   |
| 20127 | Abrams | Judith |   | 1950-02-09 | F | 323-555-0142 | 357 N Laurel Ave, Los Angeles, CA 90048 | 2021-07-29 | 2026-01-08 | Y |   |
| 20155 | Rivera | Samuel |   | 1948-04-08 | M | 323-555-0119 | 3527 Sabina St, Los Angeles, CA 90023 | 2021-09-10 | 2025-08-20 | Y |   |
| 20171 | Wong | Alan | K | 1962-09-09 | M | 626-555-0151 | 2301 W Commonwealth Ave, Alhambra, CA 91803 | 2021-10-06 | 2024-10-08 | Y |   |
| 20234 | Garcia | Ernesto | P | 1953-11-02 | M | 323-555-0115 | 3619 E 1st St, Los Angeles, CA 90063 | 2022-01-13 | 2025-08-01 | Y |   |
| 20264 | Whitfield | Lorraine | D | 1955-04-03 | F | 323-555-0185 | 4021 W 28th St, Los Angeles, CA 90018 | 2022-03-01 | 2025-09-12 | Y |   |
| 20308 | Yamamoto | Kenji |   | 1943-03-03 | M | 213-555-0102 | 328 E 2nd St #512, Los Angeles, CA 90012 | 2022-05-09 | 2025-12-05 | Y |   |
| 20333 | Price | Donald | W | 1955-10-10 | M | 323-555-0130 | 1509 W 49th St, Los Angeles, CA 90062 | 2022-06-17 | 2024-11-19 | Y |   |
| 20349 | Ohanian | Vartan | K | 1962-07-05 | M | 818-555-0136 | 1023 N Maryland Ave, Glendale, CA 91207 | 2022-07-12 | 2025-08-26 | Y |   |
| 20389 | Bell | Charlene |   | 1956-05-31 | F | 323-555-0173 | 5728 5th Ave, Los Angeles, CA 90043 | 2022-09-13 | 2025-12-12 | Y |   |
| 20417 | Hernandez | Maria | G | 1961-03-14 | F | 323-555-0112 | 2217 Fickett St, Los Angeles, CA 90033 | 2022-10-27 | 2025-10-21 | Y |   |
| 20451 | Perez | Consuelo |   | 1959-09-21 | F | 323-555-0176 | 1208 S Record Ave, Los Angeles, CA 90023 | 2022-12-19 | 2025-10-22 | Y | Hosp. follow-up |
| 20488 | Adams | Keith | R | 1971-10-05 | M | 213-555-0125 | 1811 N Alvarado St, Los Angeles, CA 90026 | 2023-02-15 | 2025-11-21 | Y |   |
| 20512 | Flores | Yolanda |   | 1965-09-08 | F | 323-555-0182 | 1142 S Ditman Ave, Los Angeles, CA 90023 | 2023-03-24 | 2025-09-12 | Y |   |
| 20539 | Ellison | Brenda | J | 1957-08-25 | F | 323-555-0178 | 1866 W 37th Dr, Los Angeles, CA 90018 | 2023-05-11 | 2025-09-11 | Y |   |
| 20582 | Castellanos | Rigoberto |   | 1969-05-19 | M | 323-555-0127 | 3390 Atlantic St, Los Angeles, CA 90023 | 2023-07-21 | 2025-07-21 | Y |   |
| 20596 | Novak | Peter |   | 1960-02-28 | M | 323-555-0114 | 1932 N Vermont Ave, Los Angeles, CA 90027 | 2023-08-16 | 2025-11-21 | Y |   |
| 20615 | Lim | Grace |   | 1979-10-16 | F | 213-555-0129 | 702 S Westmoreland Ave, Los Angeles, CA 90005 | 2023-09-15 | 2025-09-02 | Y |   |
| 20640 | Herrera | Blanca |   | 1978-02-03 | F | 323-555-0194 | 4831 E 3rd St, Los Angeles, CA 90022 | 2023-10-30 | 2025-02-11 | Y |   |
| 20668 | Tran | Minh |   | 1959-01-17 | M | 626-555-0134 | 9107 Garvey Ave, Rosemead, CA 91770 | 2023-12-15 | 2025-08-13 | Y |   |
| 20690 | Avakian | Levon |   | 1966-03-28 | M | 818-555-0122 | 617 E Elk Ave, Glendale, CA 91205 | 2024-01-23 | 2025-09-10 | Y |   |
| 20707 | Mendoza | Luz |   | 1970-03-19 | F | 323-555-0161 | 2408 E Cesar E Chavez Ave, Los Angeles, CA 90033 | 2024-02-20 | 2025-10-16 | Y |   |
| 20733 | Nguyen | Thanh | V | 1958-06-09 | M | 626-555-0118 | 312 E Valley Blvd, San Gabriel, CA 91776 | 2024-04-05 | 2025-09-16 | Y | Vietnamese |
| 20741 | Nguyen | Thanh | V | 1952-02-21 | M | 626-555-0163 | 1509 S Garfield Ave, Alhambra, CA 91801 | 2024-04-18 | 2025-10-17 | Y | Vietnamese |
| 20780 | Baker | Susan | L | 1962-04-19 | F | 213-555-0170 | 1521 Echo Park Ave, Los Angeles, CA 90026 | 2024-06-21 | 2025-08-22 | Y |   |
| 20812 | Thompson | Walter | E | 1970-07-08 | M | 323-555-0151 | 2932 Hillcrest Dr, Los Angeles, CA 90016 | 2024-08-16 | 2025-10-08 | Y | Jr. |
| 20845 | Choi | Hyun-woo |   | 1983-06-25 | M | 213-555-0193 | 2801 Sunset Pl, Los Angeles, CA 90005 | 2024-10-11 | 2025-10-10 | Y |   |
| 20860 | Carter | Denise |   | 1967-12-28 | F | 323-555-0153 | 2046 W 82nd St, Los Angeles, CA 90047 | 2024-11-06 | 2025-09-26 | Y |   |
| 20876 | Bautista | Renato | S | 1949-08-12 | M | 213-555-0146 | 238 N Coronado St, Los Angeles, CA 90026 | 2024-12-03 | 2025-10-30 | Y |   |
| 20903 | Lee | David |   | 1971-04-12 | M | 213-555-0159 | 960 S Oxford Ave, Los Angeles, CA 90006 | 2025-01-17 | 2025-08-20 | Y |   |
| 20921 | Medina | Patricia |   | 1977-02-14 | F | 323-555-0157 | 743 Euclid Ave, Los Angeles, CA 90023 | 2025-02-17 | 2025-09-19 | Y |   |
| 20933 | Huang | Mei |   | 1961-05-16 | F | 626-555-0179 | 225 E Las Tunas Dr, San Gabriel, CA 91776 | 2025-03-07 | 2025-10-22 | Y |   |
| 20958 | Petrosyan | Anahit |   | 1974-11-27 | F | 323-555-0139 | 5124 Lexington Ave, Los Angeles, CA 90029 | 2025-04-18 | 2025-09-29 | Y | Ins. card in married name |
| 20975 | Robinson | Andre |   | 1969-08-30 | M | 323-555-0124 | 4910 Crenshaw Blvd, Los Angeles, CA 90043 | 2025-05-19 | 2025-09-12 | Y |   |
| 20997 | Salazar | Hector | M | 1985-05-30 | M | 323-555-0137 | 3018 E 4th St, Los Angeles, CA 90063 | 2025-06-25 | 2025-12-09 | Y |   |
| 21008 | Nazarian | Ara |   | 1969-12-07 | M | 818-555-0158 | 744 N Jackson St, Glendale, CA 91206 | 2025-07-04 | 2025-07-04 | Y |   |
| 21018 | Gutierrez | Oscar | F | 1974-09-14 | M | 323-555-0166 | 5511 Beverly Blvd, Los Angeles, CA 90022 | 2025-07-11 | 2025-12-30 | Y |   |
| 21033 | Ramirez | Diego | A | 2001-02-17 | M | 323-555-0144 | 528 N Bonnie Brae St, Los Angeles, CA 90026 | 2025-07-23 | 2025-12-02 | Y |   |
| 21034 | Ramirez | David | A | 2001-02-17 | M | 323-555-0144 | 528 N Bonnie Brae St, Los Angeles, CA 90026 | 2025-07-24 | 2025-12-17 | Y |   |
| 21046 | Keshishian | Hasmik |   | 1948-12-12 | F | 818-555-0149 | 1210 S Glendale Ave, Glendale, CA 91205 | 2025-08-01 | 2025-11-12 | Y | Armenian |
| 21059 | Volkov | Irina |   | 1968-06-27 | F | 323-555-0120 | 1325 N Detroit St, Los Angeles, CA 90046 | 2025-08-08 | 2025-12-05 | Y |   |
| 21083 | Cruz | Fernando |   | 1990-05-05 | M | 323-555-0109 | 2135 Pennsylvania Ave, Los Angeles, CA 90033 | 2025-08-27 | 2025-09-19 | Y |   |
| 21095 | Santos | Bernadette | C | 1971-07-27 | F | 213-555-0138 | 1615 W Temple St, Los Angeles, CA 90026 | 2025-09-04 | 2025-10-01 | Y |   |
| 21102 | Dominguez | Alma | R | 1972-01-25 | F | 323-555-0155 | 4406 Whittier Blvd, Los Angeles, CA 90022 | 2025-09-08 | 2025-11-14 | Y |   |
| 21116 | Vargas | Raul |   | 1964-10-21 | M | 323-555-0195 | 926 N Evergreen Ave, Los Angeles, CA 90033 | 2025-09-10 | 2025-10-22 | Y |   |
| 21121 | Lim-Santos | Grace |   | 1979-10-16 | F | 213-555-0181 | 702 S Westmoreland Ave, Los Angeles, CA 90005 | 2025-09-16 | 2025-11-05 | Y |   |
| 21129 | Lee | David | H | 1988-11-30 | M | 626-555-0147 | 84 N 2nd St, Alhambra, CA 91801 | 2025-09-17 | 2025-12-03 | Y |   |
| 21137 | Zamora | Lucia |   | 1992-11-19 | F | 323-555-0167 | 731 S Boyle Ave, Los Angeles, CA 90023 | 2025-09-19 | 2025-09-19 | Y |   |
| 21160 | Ortiz | Miguel | A | 1986-12-19 | M | 323-555-0131 | 1247 Goodrich Blvd, Los Angeles, CA 90022 | 2025-09-26 | 2025-10-20 | Y |   |

… (13 more rows in the original file)

## Padilla\_Stent\_Log.xlsx

[Open the file](inputs/Padilla_Stent_Log.xlsx) · Excel workbook, 8 KB

**Sheet: Stents**

| Chart | Name | Side | Put in | Due out | Out | Out date | Notes |
|---|---|---|---|---|---|---|---|
| 20264 | Whitfield L. | L | 2024-12-12 | 2025-03-12 | x | 2025-03-13 |   |
| 20264 | Whitfield L. | L | 2025-03-13 | 2025-06-13 | x | 2025-06-12 |   |
| 19624 | Washington C. | Bil | 2025-04-15 | 2025-07-15 | x | 2025-07-15 | changed |
| 20264 | Whitfield L. | L | 2025-06-12 | 2025-09-12 |   |   | OVERDUE - call |
| 19377 | Kowalski H. | L | 2025-06-24 | 2025-09-24 | x | 2025-09-23 |   |
| 20582 | Castellanos R. | L | 2025-07-08 | 2025-07-22 | x | 2025-07-21 |   |
| 20512 | Flores Y. | R | 2025-07-10 | 2025-07-20 | x | 2025-07-21 |   |
| 19624 | Washington C. | Bil | 2025-07-15 | 2025-10-15 | x | 2025-10-14 | changed |
| 20234 | Garcia E. | R | 2025-07-17 | 2025-07-31 | x | 2025-08-01 |   |
| 20812 | Thompson W. Jr | L | 2025-07-22 | 2025-08-05 | x | 2025-08-06 |   |
| 20668 | Tran M. | L | 2025-07-29 | 2025-08-12 | x | 2025-08-13 |   |
| 20780 | Baker S. | L | 2025-07-31 | 2025-08-21 | x | 2025-08-22 |   |
| 19955 | Feldman A. | L | 2025-08-05 |   |   |   | after surgery |
| 20903 | Lee D. | R | 2025-08-07 | 2025-08-21 | x | 2025-08-20 |   |
| 20958 | Petrosyan A. | R | 2025-08-12 | 2025-09-09 | x | 2025-09-29 |   |
| 20845 | Choi H. | R | 2025-08-14 | 2025-08-21 | x | 2025-08-22 |   |
| 20539 | Ellison B. | L | 2025-08-19 | 2025-09-02 | x | 2025-09-11 |   |
| 20921 | Medina P. | R | 2025-08-21 | 2025-09-04 | x | 2025-09-19 |   |
| 20349 | Ohanian V. | L | 2025-08-26 | 2025-10-07 |   |   | no answer 10/14 |
| 20690 | Avakian L. | L | 2025-08-26 | 2025-09-09 | x | 2025-09-10 |   |
| 20975 | Robinson A. | L | 2025-08-28 | 2025-09-11 | x | 2025-09-12 |   |
| 20615 | Lim G. | R | 2025-09-02 | 2025-09-16 |   |   | LM x2 |
| 21046 | Keshishian H. | L | 2025-09-09 | 2025-09-23 | x | 2025-09-24 |   |
| 21083 | Cruz F. | R | 2025-09-11 | 2025-09-18 | x | 2025-09-19 |   |
| 20733 | Nguyen T. | R | 2025-09-16 | 2025-09-30 | x | 2025-10-15 | per KUB |
| 21095 | Santos B. | L | 2025-09-16 | 2025-09-30 | x | 2025-10-01 |   |
| 20741 | Nguyen T. | R | 2025-09-18 | 2025-09-25 |   |   | string |
| 19377 | Kowalski H. | L | 2025-09-23 | 2025-12-23 |   |   |   |
| 21129 | Lee D. H | L | 2025-09-23 | 2025-10-07 | x | 2025-10-06 |   |
| 21102 | Dominguez A. | Bil | 2025-09-25 | 2025-10-09 | x | 2025-10-10 |   |
| 21116 | Vargas R. | R | 2025-09-30 | 2025-10-21 | x | 2025-10-22 |   |
| 20308 | Yamamoto K. | L | 2025-10-02 | 2025-10-16 | x | 2025-10-17 |   |
| 21034 | Ramirez D. A | L | 2025-10-07 | 2025-10-21 | x | 2025-10-20 |   |
| 21160 | Ortiz M. | L | 2025-10-09 | 2025-10-19 | x | 2025-10-20 |   |
| 19624 | Washington C. | Bil | 2025-10-14 | 2026-01-14 |   |   | booked 1/20 |
| 20389 | Bell C. | R | 2025-10-16 | 2025-10-30 | x | 2025-10-31 |   |
| 20707 | Mendoza L. | L | 2025-10-16 | 2025-10-30 |   |   | LM 11/3 |
| 20417 | Hernandez M. G | L | 2025-10-21 | 2025-11-04 | x | 2025-11-05 |   |
| 21188 | Hernandez M. G | R | 2025-10-23 | 2025-11-06 |   |   | call |
| 20876 | Bautista R. | R | 2025-10-30 | 2025-11-20 |   |   | resched when EW back |
| 21201 | Aguilar R. | R | 2025-11-04 | 2025-11-18 | x | 2025-11-19 |   |
| 20596 | Novak P. | L | 2025-11-06 | 2025-11-20 | x | 2025-11-21 |   |
| 21215 | Park S. | R | 2025-11-13 | 2025-11-27 |   |   |   |
| 21059 | Volkov I. | R | 2025-11-18 | 2025-12-02 | x | 2025-12-05 |   |
| 21229 | Singh H. | R | 2025-11-20 | 2025-12-11 | x | 2025-12-12 |   |
| 21240 | Reyes D. | R | 2025-11-25 |   |   |   | after delivery, Apr 2026 |
| 21033 | Ramirez D. A | L | 2025-12-02 | 2025-12-16 | x | 2025-12-17 |   |
| 20997 | Salazar H. | R | 2025-12-09 | 2025-12-23 |   |   | rebook |
| 21256 | Johnson T. | L | 2025-12-11 | 2025-12-16 | x | 2025-12-16 | string |
| 21018 | Gutierrez O. | L | 2025-12-30 | 2026-01-20 |   |   |   |
| 20127 | Abrams J. | L | 2026-01-08 | 2026-01-22 |   |   |   |

## Padilla\_Suite\_Supply\_Log.csv

[Open the file](inputs/Padilla_Suite_Supply_Log.csv) · CSV table, 14 KB

| case\_no | date | chart | item | ref\_no | lot\_no | qty\_used | qty\_wasted | side |
|---|---|---|---|---|---|---|---|---|
| PS-1404 | 12/12/2024 | 20264 | STENT URETERAL DBL PIGTAIL 7FR X 24CM | UDP-0724 | DJ-556857 | 1 | 0 | L |
| PS-1404 | 12/12/2024 | 20264 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW21400 | 1 | 0 |   |
| PS-1406 | 03/13/2025 | 20264 | STENT URETERAL DBL PIGTAIL 7FR X 24CM | UDP-0724 | DJ-560460 | 1 | 0 | L |
| PS-1406 | 03/13/2025 | 20264 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW29938 | 1 | 0 |   |
| PS-1410 | 04/15/2025 | 19624 | STENT URETERAL DBL PIGTAIL 7FR X 26CM | UDP-0726 | DJ-544102 | 1 | 0 | L |
| PS-1410 | 04/15/2025 | 19624 | STENT URETERAL DBL PIGTAIL 7FR X 26CM | UDP-0726 | DJ-616083 | 1 | 0 | R |
| PS-1410 | 04/15/2025 | 19624 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW23614 | 1 | 0 |   |
| PS-1412 | 06/12/2025 | 20264 | STENT URETERAL METALLIC RESONANCE 6FR X 24CM | RMS-0624 | RES-118206 | 1 | 0 | L |
| PS-1412 | 06/12/2025 | 20264 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW26672 | 1 | 0 |   |
| PS-1416 | 06/24/2025 | 19377 | STENT URETERAL DBL PIGTAIL 7FR X 26CM | UDP-0726 | DJ-579184 | 1 | 0 | L |
| PS-1416 | 06/24/2025 | 19377 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW29504 | 1 | 0 |   |
| PS-1418 | 07/08/2025 | 20582 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-485450 | 1 | 0 | L |
| PS-1418 | 07/08/2025 | 20582 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW29911 | 1 | 0 |   |
| PS-1418 | 07/08/2025 | 20582 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5730 | 1 | 0 |   |
| PS-1422 | 07/10/2025 | 20512 | STENT URETERAL DBL PIGTAIL 6FR X 24CM | UDP-0624 | DJ-532747 | 1 | 0 | R |
| PS-1422 | 07/10/2025 | 20512 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW23148 | 1 | 0 |   |
| PS-1422 | 07/10/2025 | 20512 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5660 | 1 | 0 |   |
| PS-1422 | 07/10/2025 | 20512 | STONE BASKET NITINOL 1.9FR | NB-19 | NB819 | 1 | 0 |   |
| PS-1424 | 07/15/2025 | 19624 | STENT URETERAL DBL PIGTAIL 7FR X 26CM | UDP-0726 | DJ-551138 | 1 | 0 | L |
| PS-1424 | 07/15/2025 | 19624 | STENT URETERAL DBL PIGTAIL 7FR X 26CM | UDP-0726 | DJ-564027 | 1 | 0 | R |
| PS-1424 | 07/15/2025 | 19624 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW25651 | 1 | 0 |   |
| PS-1428 | 07/17/2025 | 20234 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-620630 | 1 | 0 | R |
| PS-1428 | 07/17/2025 | 20234 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW24975 | 2 | 0 |   |
| PS-1428 | 07/17/2025 | 20234 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5427 | 1 | 0 |   |
| PS-1428 | 07/17/2025 | 20234 | STONE BASKET NITINOL 1.9FR | NB-19 | NB817 | 1 | 0 |   |
| PS-1430 | 07/22/2025 | 20812 | STENT URETERAL DBL PIGTAIL 6FR X 28CM | UDP-0628 | DJ-563804 | 1 | 0 | L |
| PS-1430 | 07/22/2025 | 20812 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW27269 | 2 | 0 |   |
| PS-1430 | 07/22/2025 | 20812 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5366 | 1 | 0 |   |
| PS-1434 | 07/29/2025 | 20668 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-620358 | 1 | 0 | L |
| PS-1434 | 07/29/2025 | 20668 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW28530 | 1 | 0 |   |
| PS-1434 | 07/29/2025 | 20668 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5899 | 1 | 0 |   |
| PS-1434 | 07/29/2025 | 20668 | STONE BASKET NITINOL 1.9FR | NB-19 | NB928 | 1 | 0 |   |
| PS-1436 | 07/31/2025 | 20780 | STENT URETERAL DBL PIGTAIL 6FR X 24CM | UDP-0624 | DJ-626297 | 1 | 0 | L |
| PS-1436 | 07/31/2025 | 20780 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW26466 | 1 | 0 |   |
| PS-1436 | 07/31/2025 | 20780 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5468 | 1 | 0 |   |
| PS-1436 | 07/31/2025 | 20780 | URETERAL ACCESS SHEATH 12/14FR X 35CM | AS-121435 | AS3084 | 1 | 0 |   |
| PS-1440 | 08/05/2025 | 19955 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-495904 | 1 | 0 | L |
| PS-1440 | 08/05/2025 | 19955 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW21877 | 1 | 0 |   |
| PS-1442 | 08/07/2025 | 20903 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-514877 | 1 | 0 | R |
| PS-1442 | 08/07/2025 | 20903 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW26268 | 2 | 0 |   |
| PS-1442 | 08/07/2025 | 20903 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5817 | 1 | 0 |   |
| PS-1442 | 08/07/2025 | 20903 | STONE BASKET NITINOL 1.9FR | NB-19 | NB701 | 1 | 0 |   |
| PS-1446 | 08/12/2025 | 20079 | CATHETER URETERAL OPEN END 5FR X 70CM | OE-0570 | OE41877 | 1 | 0 | R |
| PS-1448 | 08/12/2025 | 20958 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-454918 | 1 | 0 | R |
| PS-1448 | 08/12/2025 | 20958 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW21694 | 1 | 0 |   |
| PS-1448 | 08/12/2025 | 20958 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5298 | 1 | 0 |   |
| PS-1448 | 08/12/2025 | 20958 | URETERAL ACCESS SHEATH 12/14FR X 35CM | AS-121435 | AS3262 | 1 | 0 |   |
| PS-1452 | 08/14/2025 | 20845 | STENT URETERAL DBL PIGTAIL 6FR X 26CM | UDP-0626 | DJ-646966 | 1 | 0 | R |
| PS-1452 | 08/14/2025 | 20845 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW26436 | 1 | 0 |   |
| PS-1452 | 08/14/2025 | 20845 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5000 | 1 | 0 |   |
| PS-1454 | 08/19/2025 | 20539 | STENT URETERAL DBL PIGTAIL 6FR X 22CM | UDP-0622 | DJ-545241 | 1 | 0 | L |
| PS-1454 | 08/19/2025 | 20539 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW20493 | 2 | 0 |   |
| PS-1454 | 08/19/2025 | 20539 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5924 | 1 | 0 |   |
| PS-1454 | 08/19/2025 | 20539 | STONE BASKET NITINOL 1.9FR | NB-19 | NB785 | 1 | 0 |   |
| PS-1458 | 08/21/2025 | 20921 | STENT URETERAL DBL PIGTAIL 6FR X 24CM | UDP-0624 | DJ-426940 | 1 | 0 | R |
| PS-1458 | 08/21/2025 | 20921 | GUIDEWIRE PTFE .035 X 150CM | GW-035150 | GW28683 | 1 | 0 |   |
| PS-1458 | 08/21/2025 | 20921 | LASER FIBER HOLMIUM 200 MICRON | LF-200 | LF5735 | 1 | 0 |   |
| PS-1458 | 08/21/2025 | 20921 | STONE BASKET NITINOL 1.9FR | NB-19 | NB969 | 1 | 0 |   |
| PS-1458 | 08/21/2025 | 20921 | URETERAL ACCESS SHEATH 12/14FR X 35CM | AS-121435 | AS3997 | 1 | 0 |   |

… (124 more rows in the original file)

## RE\_Transfer\_of\_Padilla\_records.eml

[Open the file](inputs/RE_Transfer_of_Padilla_records.eml) · email, 2 KB

```
From: Rachel Ramos <rramos@padillaurology-la.com>
To: Winona Esposito <wesposito@arroyocresturology.com>
Cc: Brandon Hollis <bhollis@arroyocresturology.com>
Date: Fri, 09 Jan 2026 16:52:10 -0800
Subject: RE: Transfer of Padilla records

Winona,

Everything from the new files room is now on the share. What you have:

- Five volumes of reports, TR-001 to TR-238. The number was stamped on each report as it was scanned. Volume 5 is whatever came in on the fax line from other facilities. We had not matched those to charts.
- The chart index, 72 charts. I know a few people were given a second chart at the front desk over the years. I have not gone through them.
- My stent log. I kept it for my own call-backs. I wrote in the surgeries from the suite schedule and ticked people off from the day sheet when they had been in.
- The supply log from the procedure suite, which goes with the lot stickers. "Wasted" means the package was opened and the item was not used.
- The appointment export from December 2024 forward. "Completed" is what the front desk closes when the patient checks out.

Dr. Padilla's last clinic day was today. The appointments after today were carried over to your schedule as they stood. Reports that come in after today will go straight to you.

I am here through the end of the month if you need boxes pulled.

Rachel Ramos
Office Manager, Padilla Urology, Inc.


On Thu, Jan 8, 2026 at 11:20 AM Winona Esposito wrote:
> Rachel, please send the reports as they are, with the log and the schedule.
> We will build the index and the stent file on our side.
> Winona
```

## Stent\_File\_Layout.xlsx

[Open the file](inputs/Stent_File_Layout.xlsx) · Excel workbook, 7 KB

**Sheet: Patients**

| Patient\_ID | Last\_Name | First\_Name | MI | DOB | Sex | Phone | Other\_Chart\_Nos | Other\_Names | Basis\_For\_Combining | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Reports**

| TR\_No | Chart\_On\_Report | Patient\_ID | Report\_Type | Date\_Of\_Service | Version | Access | Facility | Remarks |
|---|---|---|---|---|---|---|---|---|

**Sheet: Stents**

| Row\_No | Patient\_ID | Patient\_Name | Side | Size\_Type | Lot\_No | Date\_Placed | Placed\_TR | Planned\_Out | Status | Date\_Out | Out\_TR | Days\_In | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Queries**

| Query\_No | Patient\_ID | TR\_Nos | Question | Directed\_To | Urgency |
|---|---|---|---|---|---|

## TR\_Vol1\_Operative\_Procedure.pdf

[Open the file](inputs/TR_Vol1_Operative_Procedure.pdf) · PDF, 182 KB

```
--- page 1 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 1
TR-001
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
BAUTISTA, RENATO S
CHART NO.:
18302
DATE OF BIRTH:
12/08/1949
DATE OF PROCEDURE:
09/22/2016
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
General endotracheal
FACILITY:
Los Robles del Este Medical Center
PREOPERATIVE DIAGNOSIS:
Left renal mass, 6.8 cm.
POSTOPERATIVE DIAGNOSIS:
Same, pathology pending.
PROCEDURE PERFORMED:
Left hand-assisted laparoscopic radical nephrectomy.
INDICATIONS:
67-year-old man with an enhancing 6.8 cm mass of the left kidney found on CT for weight loss. The right
kidney is normal. Metastatic evaluation is negative.
DESCRIPTION OF PROCEDURE:
General endotracheal anesthesia was given and the patient was placed in modified right lateral decubitus
position. The colon was reflected medially. The ureter was identified and traced to the hilum. The renal
artery and vein were divided separately with the vascular stapler. The kidney was mobilized within
Gerota fascia, the ureter was clipped and divided, and the specimen was delivered intact through the hand
port. Hemostasis was good.
ESTIMATED BLOOD LOSS:
150 mL.
COMPLICATIONS:
None.
PLAN:
Admit. Creatinine in the morning. Avoid nephrotoxic drugs.
Electronically signed: Jeffrey Padilla, MD
D: 09/24/2016 T: 09/27/2016 JP/rr

--- page 2 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 2
TR-002
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
WHITFIELD, LORRAINE D
CHART NO.:
20264
DATE OF BIRTH:
04/03/1955
DATE OF PROCEDURE:
12/12/2024
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
Monitored anesthesia care
PREOPERATIVE DIAGNOSIS:
Left ureteral obstruction due to cervical carcinoma, status post radiation.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy with placement of left ureteral stent.
DESCRIPTION OF PROCEDURE:
69-year-old woman with left hydronephrosis from pelvic recurrence of cervical carcinoma. Under
monitored anesthesia a wire was passed through the narrowed distal left ureter under fluoroscopy. A
7-French x 24-cm double-J stent was placed with good coils at both ends and brisk drainage.
COMPLICATIONS:
None.
PLAN:
Change in three months.
Electronically signed: Jeffrey Padilla, MD
D: 12/12/2024 T: 12/13/2024 JP/rr

--- page 3 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 3
TR-003
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
WHITFIELD, LORRAINE D
CHART NO.:
20264
DATE OF BIRTH:
04/03/1955
DATE OF PROCEDURE:
03/13/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
Monitored anesthesia care
PREOPERATIVE DIAGNOSIS:
Left ureteral obstruction due to cervical carcinoma, status post radiation.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy, exchange of left ureteral stent.
DESCRIPTION OF PROCEDURE:
69-year-old woman for scheduled change. The distal coil was brought to the meatus and a wire was
passed through it to the kidney. The old stent was removed intact, with moderate encrustation at the tip. A
new 7-French x 24-cm double-J stent was advanced over the wire, in good position.
COMPLICATIONS:
None.
PLAN:
Change in three months. If encrustation continues, consider a metallic stent.
Electronically signed: Jeffrey Padilla, MD
D: 03/15/2025 T: 03/16/2025 JP/rr

--- page 4 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 4
TR-004
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
WASHINGTON, CLARENCE T
CHART NO.:
19624
DATE OF BIRTH:
02/06/1951
DATE OF PROCEDURE:
04/15/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
Monitored anesthesia care
PREOPERATIVE DIAGNOSIS:
Bilateral ureteral obstruction due to retroperitoneal fibrosis.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy with placement of bilateral ureteral stents.
DESCRIPTION OF PROCEDURE:
74-year-old man with retroperitoneal fibrosis and bilateral hydronephrosis. Wires were passed to both
kidneys. A 7-French x 26-cm double-J stent was placed on each side with good coils.
COMPLICATIONS:
None.
PLAN:
Change in three months.
Electronically signed: Jeffrey Padilla, MD
D: 04/15/2025 T: 04/16/2025 JP/rr

--- page 5 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 5
TR-005
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
WHITFIELD, LORRAINE D
CHART NO.:
20264
DATE OF BIRTH:
04/03/1955
DATE OF PROCEDURE:
06/12/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
Monitored anesthesia care
PREOPERATIVE DIAGNOSIS:
Left ureteral obstruction due to cervical carcinoma, status post radiation.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy, exchange of left ureteral stent to Resonance metallic stent.
DESCRIPTION OF PROCEDURE:
70-year-old woman with malignant obstruction of the left ureter and encrustation of polymer stents. The
existing stent was withdrawn over a wire and was intact. The coaxial sheath was advanced and a 6-French
x 24-cm Resonance metallic stent was deployed, with coils in the left renal pelvis and the bladder.
COMPLICATIONS:
None.
PLAN:
Continue with this device. Exchange at the usual interval for a metallic stent. Creatinine and ultrasound
every three months.
Electronically signed: Jeffrey Padilla, MD
D: 06/13/2025 T: 06/14/2025 JP/rr

--- page 6 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 6
TR-006
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
KOWALSKI, HENRY J
CHART NO.:
19377
DATE OF BIRTH:
10/30/1938
DATE OF PROCEDURE:
06/24/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
Monitored anesthesia care
PREOPERATIVE DIAGNOSIS:
Left ureteral obstruction due to locally advanced prostate carcinoma.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy with placement of left ureteral stent.
DESCRIPTION OF PROCEDURE:
86-year-old man with obstruction of the left distal ureter from prostate carcinoma. The left orifice was
found at the edge of the tumor and cannulated. A 7-French x 26-cm double-J stent was placed under
fluoroscopy with good position.
COMPLICATIONS:
None.
PLAN:
Change in three months.
Electronically signed: Jeffrey Padilla, MD
D: 06/26/2025 T: 06/27/2025 JP/rr

--- page 7 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 7
TR-007
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
CASTELLANOS, RIGOBERTO
CHART NO.:
20582
DATE OF BIRTH:
05/19/1969
DATE OF PROCEDURE:
07/08/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
General
PREOPERATIVE DIAGNOSIS:
Distal left ureteral calculus, 6 mm.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Left ureteroscopic laser lithotripsy with insertion of indwelling ureteral stent.
INDICATIONS:
56-year-old man with persistent left flank pain from a 6 mm distal ureteral calculus on CT of June 30,
2025. Observation, shock wave lithotripsy and ureteroscopy were discussed. He elected ureteroscopy.
DESCRIPTION OF PROCEDURE:
Following induction of general anesthesia with a laryngeal mask airway, the patient was placed in dorsal
lithotomy position and prepped and draped. A timeout was performed. Cefazolin 2 g was given
intravenously.
A 22-French rigid cystoscope was passed. The bladder was inspected and there were no mucosal lesions.
The left ureteral orifice was identified and a 0.035-inch guidewire was passed to the kidney under
fluoroscopic control. A semirigid ureteroscope was introduced alongside the wire. The stone was
encountered in the distal ureter and fragmented with the 200-micron holmium laser fiber. Fragments were
basketed and sent for analysis. Repeat ureteroscopy to the level of the iliac vessels showed no residual
stone of significance.
A 6-French x 26-cm double-J stent was then advanced over the wire. Fluoroscopy confirmed a good curl
in the renal pelvis and the distal curl was seen in the bladder. The bladder was drained and the patient
went to recovery in stable condition.
ESTIMATED BLOOD LOSS:
Minimal.
COMPLICATIONS:
None.
PLAN:
Home today. Increase fluids. Office cystoscopy with stent removal two weeks from today.
Electronically signed: Jeffrey Padilla, MD
D: 07/08/2025 T: 07/10/2025 JP/rr

--- page 8 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 8
TR-008
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
FLORES, YOLANDA
CHART NO.:
20512
DATE OF BIRTH:
09/08/1965
DATE OF PROCEDURE:
07/10/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
General
PREOPERATIVE DIAGNOSIS:
Mid right ureteral calculus, 8 mm.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy, right ureteroscopy with holmium laser lithotripsy, right ureteral stent placement.
INDICATIONS:
This 59-year-old woman has an 8 mm mid right ureteral stone seen on CT of July 3, 2025. She did not
pass the stone with medical expulsive therapy and presents for definitive treatment. The risks of bleeding,
infection, ureteral injury, stricture and retreatment were reviewed and consent was signed.
DESCRIPTION OF PROCEDURE:
Following induction of general anesthesia with a laryngeal mask airway, the patient was placed in dorsal
lithotomy position and prepped and draped. A timeout was performed. Cefazolin 2 g was given
intravenously.
A 22-French rigid cystoscope was passed. The bladder was inspected and there were no mucosal lesions.
The right ureteral orifice was identified and a 0.035-inch guidewire was passed to the kidney under
fluoroscopic control. A semirigid ureteroscope was introduced alongside the wire. The stone was
encountered in the mid ureter and fragmented with the 200-micron holmium laser fiber. Fragments were
basketed and sent for analysis. Repeat ureteroscopy to the level of the iliac vessels showed no residual
stone of significance.
The wire was back-loaded through the cystoscope and a 6 x 24 double-pigtail ureteral stent was placed
with proximal coil in the right renal pelvis and distal coil in the bladder. The bladder was drained and the
patient went to recovery in stable condition.
ESTIMATED BLOOD LOSS:
Minimal.
COMPLICATIONS:
None.
PLAN:
The stent is to come out in 10 days in the office. Strain urine. Call for fever above 101 or inability to void.
Electronically signed: Jeffrey Padilla, MD
D: 07/13/2025 T: 07/16/2025 JP/rr

--- page 9 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 9
TR-009
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
WASHINGTON, CLARENCE T
CHART NO.:
19624
DATE OF BIRTH:
02/06/1951
DATE OF PROCEDURE:
07/15/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
Monitored anesthesia care
PREOPERATIVE DIAGNOSIS:
Bilateral ureteral obstruction due to retroperitoneal fibrosis.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy, exchange of bilateral ureteral stents.
DESCRIPTION OF PROCEDURE:
74-year-old man for scheduled change. Each stent was brought to the meatus, wired and removed intact.
New 7-French x 26-cm double-J stents were placed on both sides. Light encrustation was noted on the
left.
COMPLICATIONS:
None.
PLAN:
Change in three months.
Electronically signed: Jeffrey Padilla, MD
D: 07/15/2025 T: 07/16/2025 JP/rr

--- page 10 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 10
TR-010
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
GARCIA, ERNESTO P
CHART NO.:
20234
DATE OF BIRTH:
11/02/1953
DATE OF PROCEDURE:
07/17/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
General
PREOPERATIVE DIAGNOSIS:
Proximal right ureteral calculus, 11 mm.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Right ureteroscopic laser lithotripsy with insertion of indwelling ureteral stent.
INDICATIONS:
This 71-year-old man has an 11 mm proximal right ureteral stone seen on CT of June 30, 2025. He did
not pass the stone with medical expulsive therapy and presents for definitive treatment. The risks of
bleeding, infection, ureteral injury, stricture and retreatment were reviewed and consent was signed.
DESCRIPTION OF PROCEDURE:
Following induction of general anesthesia with a laryngeal mask airway, the patient was placed in dorsal
lithotomy position and prepped and draped. A timeout was performed. Cefazolin 2 g was given
intravenously.
A 22-French rigid cystoscope was passed. The bladder was inspected and there were no mucosal lesions.
The right ureteral orifice was identified and a 0.035-inch guidewire was passed to the kidney under
fluoroscopic control. The flexible ureteroscope was advanced over the wire to the proximal ureter. The
stone was seen and treated with the holmium laser in dusting settings. One fragment migrated to the
lower pole and was followed and treated there. Inspection of all calyces showed no fragment larger than 2
mm.
A 6-French x 26-cm double-J stent was then advanced over the wire. Fluoroscopy confirmed a good curl
in the renal pelvis and the distal curl was seen in the bladder. The bladder was drained and the patient
went to recovery in stable condition.
ESTIMATED BLOOD LOSS:
Minimal.
COMPLICATIONS:
None.
PLAN:
Discharge home with tamsulosin and oral analgesic. Return in two weeks for cystoscopy and stent
removal in the office.
Electronically signed: Jeffrey Padilla, MD
D: 07/17/2025 T: 07/18/2025 JP/rr

--- page 11 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 11
TR-011
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OFFICE PROCEDURE NOTE
PATIENT:
CASTELLANOS, RIGOBERTO
CHART NO.:
20582
DATE OF BIRTH:
05/19/1969
DATE OF PROCEDURE:
07/21/2025
PHYSICIAN:
Jeffrey Padilla, MD
LOCATION:
Office
PROCEDURE:
Cystoscopy, ureteral stent removal.
DESCRIPTION:
56-year-old man status post left ureteroscopy with an indwelling left ureteral stent, placed July 8, 2025.
He is here for removal.
The urethra was anesthetized with 2% lidocaine jelly. A flexible cystoscope was passed. The distal coil of
the stent was seen at the left ureteral orifice, grasped and withdrawn. The stent was intact. He tolerated
the procedure well.
PLAN:
Call for fever or worsening flank pain. Return in two months.
Electronically signed: Jeffrey Padilla, MD
D: 07/21/2025 T: 07/22/2025 JP/rr

--- page 12 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 12
TR-012
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
THOMPSON, WALTER E
CHART NO.:
20812
DATE OF BIRTH:
07/08/1970
DATE OF PROCEDURE:
07/22/2025
PHYSICIAN:
Elizabeth Wilson, MD
ANESTHESIA:
General
PREOPERATIVE DIAGNOSIS:
Distal left ureteral calculus, 6 mm.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Left ureteroscopic laser lithotripsy with insertion of indwelling ureteral stent.
INDICATIONS:
55-year-old man with persistent left flank pain from a 6 mm distal ureteral calculus on CT of July 14,
2025. Observation, shock wave lithotripsy and ureteroscopy were discussed. He elected ureteroscopy.
DESCRIPTION OF PROCEDURE:
The patient was identified, taken to the procedure room and given general anesthesia. Intravenous
antibiotic was administered. After sterile prep in lithotomy position, a surgical pause was carried out with
all in agreement.
A 22-French rigid cystoscope was passed. The bladder was inspected and there were no mucosal lesions.
The left ureteral orifice was identified and a 0.035-inch guidewire was passed to the kidney under
fluoroscopic control. The semirigid scope was advanced under vision to the distal ureter, where the stone
was impacted with surrounding edema. Laser lithotripsy was carried out at 0.8 J and 8 Hz until only dust
and small fragments remained. The larger pieces were extracted with a nitinol basket.
The wire was back-loaded through the cystoscope and a 6 x 28 double-pigtail ureteral stent was placed
with proximal coil in the left renal pelvis and distal coil in the bladder. The bladder was drained and the
patient went to recovery in stable condition.
ESTIMATED BLOOD LOSS:
Minimal.
COMPLICATIONS:
None.
PLAN:
Home today. Increase fluids. Office cystoscopy with stent removal two weeks from today.
Electronically signed: Elizabeth Wilson, MD
D: 07/23/2025 T: 07/24/2025 EW/rr

--- page 13 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 13
TR-013
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OFFICE PROCEDURE NOTE
PATIENT:
FLORES, YOLANDA
CHART NO.:
20512
DATE OF BIRTH:
09/08/1965
DATE OF PROCEDURE:
07/21/2025
PHYSICIAN:
Jeffrey Padilla, MD
LOCATION:
Office
PROCEDURE:
Flexible cystoscopy with removal of ureteral stent.
DESCRIPTION:
59-year-old woman status post right ureteroscopy with an indwelling right ureteral stent, placed July 10,
2025. She is here for removal.
The urethra was anesthetized with 2% lidocaine jelly. A flexible cystoscope was passed. The distal coil of
the stent was seen at the right ureteral orifice, grasped and withdrawn. The stent came out easily and was
discarded. She tolerated the procedure well.
PLAN:
Call for fever or worsening flank pain. Return in two months.
Electronically signed: Jeffrey Padilla, MD
D: 07/24/2025 T: 07/25/2025 JP/rr

--- page 14 of 89 ---
Padilla Urology records transfer - Volume 1, operative and procedure reports
Page 14
TR-014
PADILLA UROLOGY, INC.
1840 E. Cesar E. Chavez Ave., Suite 210, Los Angeles, CA 90033 Tel 323-555-0149
OPERATIVE REPORT
PATIENT:
TRAN, MINH
CHART NO.:
20668
DATE OF BIRTH:
01/17/1959
DATE OF PROCEDURE:
07/29/2025
PHYSICIAN:
Jeffrey Padilla, MD
ANESTHESIA:
General
PREOPERATIVE DIAGNOSIS:
Distal left ureteral calculus, 7 mm.
POSTOPERATIVE DIAGNOSIS:
Same.
PROCEDURE PERFORMED:
Cystoscopy, left ureteroscopy with holmium laser lithotripsy, left ureteral stent placement.
INDICATIONS:
66-year-old man with persistent left flank pain from a 7 mm distal ureteral calculus on CT of July 21,
2025. Observation, shock wave lithotripsy and ureteroscopy were discussed. He elected ureteroscopy.
DESCRIPTION OF PROCEDURE:
The patient was identified, taken to the procedure room and given general anesthesia. Intravenous
antibiotic was administered. After sterile prep in lithotomy position, a surgical pause was carried out with
all in agreement.
A 22-French rigid cystoscope was passed. The bladder was inspected and there were no mucosal lesions.
The left ureteral orifice was identified and a 0.035-inch guidewire was passed to the kidney under
fluoroscopic control. A semirigid ureteroscope was introduced alongside the wire. The stone was
encountered in the distal ureter and fragmented with the 200-micron holmium laser fiber. Fragments were
basketed and sent for analysis. Repeat ureteroscopy to the level of the iliac vessels showed no residual
stone of significance.
The wire was back-loaded through the cystoscope and a 6 x 26 double-pigtail ureteral stent was placed
with proximal coil in the left renal pelvis and distal coil in the bladder. The bladder was drained and the
patient went to recovery in stable condition.
ESTIMATED BLOOD LOSS:
Minimal.
COMPLICATIONS:
None.
PLAN:

… (the rest is in the original file)
```

## TR\_Vol2\_Imaging.pdf

[Open the file](inputs/TR_Vol2_Imaging.pdf) · PDF, 117 KB

```
--- page 1 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 1
TR-090
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
GARCIA, ERNESTO P
Accession:
ERA-25-22793
DOB / Sex:
11/02/1953  M
Ref. chart no.:
20234
Referring:
Jeffrey Padilla, MD
Exam date:
06/30/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Right flank pain and hematuria.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is an 11 mm calculus in the proximal right ureter, approximately at L3,
with mild to moderate right hydronephrosis. The left kidney is normal in size and contour, with a punctate
nonobstructing calculus in the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. Surgically absent gallbladder; cholecystectomy clips are
noted.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is not enlarged.
BONES: Mild degenerative change in the lower lumbar spine.
IMPRESSION:
1. 11 mm proximal right ureteral calculus with mild to moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/02/2025.

--- page 2 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 2
TR-091
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
CASTELLANOS, RIGOBERTO
Accession:
ERA-25-22788
DOB / Sex:
05/19/1969  M
Ref. chart no.:
20582
Referring:
Jeffrey Padilla, MD
Exam date:
06/30/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Acute flank pain, rule out stone.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None available.
FINDINGS:
KIDNEYS AND URETERS: There is a 6 mm calculus in the distal left ureter, with mild to moderate left
hydronephrosis. The right kidney is normal in size and contour, without calculus or hydronephrosis.
HEPATOBILIARY: Liver is normal in attenuation. The gallbladder is unremarkable.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is mildly enlarged.
BONES: Mild degenerative change in the lower lumbar spine.
IMPRESSION:
1. 6 mm distal left ureteral calculus with mild to moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/01/2025.

--- page 3 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 3
TR-092
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
FLORES, YOLANDA
Accession:
ERA-25-23042
DOB / Sex:
09/08/1965  F
Ref. chart no.:
20512
Referring:
Jeffrey Padilla, MD
Exam date:
07/03/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Right flank pain and hematuria.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is an 8 mm calculus in the mid right ureter, at the level of the iliac
vessels, with mild right hydronephrosis. The left kidney is normal in size and contour, without calculus or
hydronephrosis.
HEPATOBILIARY: Liver is normal in attenuation. Surgically absent gallbladder; cholecystectomy clips are
noted.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is normal.
PELVIS: The urinary bladder is decompressed. Uterus and adnexa are unremarkable for age.
BONES: Degenerative disc disease at L4-L5 and L5-S1.
IMPRESSION:
1. 8 mm mid right ureteral calculus with mild hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/04/2025.

--- page 4 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 4
TR-093
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
BAKER, SUSAN L
Accession:
ERA-25-23821
DOB / Sex:
04/19/1962  F
Ref. chart no.:
20780
Referring:
Jeffrey Padilla, MD
Exam date:
07/14/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Renal colic, left.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 13 mm calculus in the left renal pelvis, with mild to moderate left
hydronephrosis. The right kidney is normal in size and contour, with a punctate nonobstructing calculus in
the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. No gallstones identified.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is decompressed. Uterus and adnexa are unremarkable for age.
BONES: No suspicious osseous lesion.
IMPRESSION:
1. 13 mm left renal pelvic calculus with mild to moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/16/2025.

--- page 5 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 5
TR-094
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
THOMPSON, WALTER E
Accession:
ERA-25-23808
DOB / Sex:
07/08/1970  M
Ref. chart no.:
20812
Referring:
Elizabeth Wilson, MD
Exam date:
07/14/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Acute flank pain, rule out stone.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None available.
FINDINGS:
KIDNEYS AND URETERS: There is a 6 mm calculus in the distal left ureter, with moderate left
hydronephrosis. The right kidney is normal in size and contour, with a punctate nonobstructing calculus in
the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. No gallstones identified.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is not enlarged.
BONES: Degenerative disc disease at L4-L5 and L5-S1.
IMPRESSION:
1. 6 mm distal left ureteral calculus with moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/15/2025.

--- page 6 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 6
TR-095
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
TRAN, MINH
Accession:
ERA-25-24296
DOB / Sex:
01/17/1959  M
Ref. chart no.:
20668
Referring:
Jeffrey Padilla, MD
Exam date:
07/21/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Left flank pain.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 7 mm calculus in the distal left ureter, with moderate left
hydronephrosis. The right kidney is normal in size and contour, without calculus or hydronephrosis.
HEPATOBILIARY: Liver is normal in attenuation. Gallbladder is normal in appearance.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is normal.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is mildly enlarged.
BONES: Degenerative disc disease at L4-L5 and L5-S1.
IMPRESSION:
1. 7 mm distal left ureteral calculus with moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/22/2025.

--- page 7 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 7
TR-096
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
GARCIA, ERNESTO P
Accession:
ERA-25-24441
DOB / Sex:
11/02/1953  M
Ref. chart no.:
20234
Referring:
Jeffrey Padilla, MD
Exam date:
07/23/2025
Examination:
ABDOMEN, SINGLE VIEW (KUB)
CLINICAL HISTORY:
Status post right ureteroscopy July 17, 2025. Evaluate stent and residual stone.
COMPARISON:
None.
FINDINGS:
Right ureteral stent in satisfactory position with both pigtails formed. A few 1 to 2 mm densities project
along the distal stent, consistent with residual fragments. Cholecystectomy clips in the right upper
quadrant. Bowel gas pattern is nonspecific.
IMPRESSION:
Right ureteral stent in expected position.
Luis McCoy, MD, Radiologist. Signed electronically 07/24/2025.

--- page 8 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 8
TR-097
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
PETROSYAN, ANAHIT
Accession:
ERA-25-24506
DOB / Sex:
11/27/1974  F
Ref. chart no.:
20958
Referring:
Jeffrey Padilla, MD
Exam date:
07/24/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Acute flank pain, rule out stone.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 14 mm calculus in the right renal pelvis, with mild to moderate right
hydronephrosis and perinephric stranding. The left kidney is normal in size and contour, with a punctate
nonobstructing calculus in the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. The gallbladder is unremarkable.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is normal.
PELVIS: The urinary bladder is partially distended and unremarkable. The uterus is present. No adnexal
mass.
BONES: No suspicious osseous lesion.
IMPRESSION:
1. 14 mm right renal pelvic calculus with mild to moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/26/2025.

--- page 9 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 9
TR-098
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
LEE, DAVID
Accession:
ERA-25-24927
DOB / Sex:
04/12/1971  M
Ref. chart no.:
20903
Referring:
Elizabeth Wilson, MD
Exam date:
07/30/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Right flank pain and hematuria.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 5 mm calculus in the distal right ureter, with moderate right
hydronephrosis and perinephric stranding. The left kidney is normal in size and contour, with a punctate
nonobstructing calculus in the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. No gallstones identified.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is not enlarged.
BONES: Degenerative disc disease at L4-L5 and L5-S1.
IMPRESSION:
1. 5 mm distal right ureteral calculus with moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 07/31/2025.

--- page 10 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 10
TR-099
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
CHOI, HYUN-WOO
Accession:
ERA-25-25275
DOB / Sex:
06/25/1983  M
Ref. chart no.:
20845
Referring:
Jeffrey Padilla, MD
Exam date:
08/04/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Acute flank pain, rule out stone.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None available.
FINDINGS:
KIDNEYS AND URETERS: There is a 6 mm calculus in the distal right ureter, with moderate right
hydronephrosis and perinephric stranding. The left kidney is normal in size and contour, with a punctate
nonobstructing calculus in the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. No gallstones identified.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is normal.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is not enlarged.
BONES: Mild degenerative change in the lower lumbar spine.
IMPRESSION:
1. 6 mm distal right ureteral calculus with moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 08/05/2025.

--- page 11 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 11
TR-100
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
MEDINA, PATRICIA
Accession:
ERA-25-25439
DOB / Sex:
02/14/1977  F
Ref. chart no.:
20921
Referring:
Jeffrey Padilla, MD
Exam date:
08/06/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Renal colic, right.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None available.
FINDINGS:
KIDNEYS AND URETERS: There is a 15 mm calculus in the right renal pelvis, with mild to moderate right
hydronephrosis and perinephric stranding. The left kidney is normal in size and contour, with a punctate
nonobstructing calculus in the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. The gallbladder is unremarkable.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is decompressed. Uterus and adnexa are unremarkable for age.
BONES: Degenerative disc disease at L4-L5 and L5-S1.
IMPRESSION:
1. 15 mm right renal pelvic calculus with mild to moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 08/07/2025.

--- page 12 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 12
TR-101
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
TRAN, MINH
Accession:
ERA-25-25450
DOB / Sex:
01/17/1959  M
Ref. chart no.:
20668
Referring:
Jeffrey Padilla, MD
Exam date:
08/06/2025
Examination:
ABDOMEN, SINGLE VIEW (KUB)
CLINICAL HISTORY:
Status post left ureteroscopy July 29, 2025. Evaluate stent and residual stone.
COMPARISON:
None.
FINDINGS:
A left double-J ureteral stent is in place. The proximal coil projects over the left renal pelvis and the distal
coil over the bladder. No calcific fragment is seen along the course of the stent. Nonobstructive bowel gas
pattern.
IMPRESSION:
Left ureteral stent in expected position.
Luis McCoy, MD, Radiologist. Signed electronically 08/07/2025.

--- page 13 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 13
TR-102
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
ELLISON, BRENDA J
Accession:
ERA-25-25802
DOB / Sex:
08/25/1957  F
Ref. chart no.:
20539
Referring:
Jeffrey Padilla, MD
Exam date:
08/11/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Renal colic, left.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 6 mm calculus in the distal left ureter, with mild left hydronephrosis
and perinephric stranding. The right kidney is normal in size and contour, with a punctate nonobstructing
calculus in the lower pole.
HEPATOBILIARY: Liver is normal in attenuation. The gallbladder is unremarkable.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is not inflamed.
PELVIS: The urinary bladder is partially distended and unremarkable. The uterus is present. No adnexal
mass.
BONES: No suspicious osseous lesion.
IMPRESSION:
1. 6 mm distal left ureteral calculus with mild hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 08/12/2025.

--- page 14 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 14
TR-103
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
BAKER, SUSAN L
Accession:
ERA-25-25803
DOB / Sex:
04/19/1962  F
Ref. chart no.:
20780
Referring:
Jeffrey Padilla, MD
Exam date:
08/11/2025
Examination:
ABDOMEN, SINGLE VIEW (KUB)
CLINICAL HISTORY:
Status post left ureteroscopy July 31, 2025. Evaluate stent and residual stone.
COMPARISON:
None.
FINDINGS:
Left ureteral stent in satisfactory position with both pigtails formed. No calcific fragment is seen along the
course of the stent. Nonobstructive bowel gas pattern.
IMPRESSION:
Left ureteral stent in expected position.
Luis McCoy, MD, Radiologist. Signed electronically 08/12/2025.

--- page 15 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 15
TR-104
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
AVAKIAN, LEVON
Accession:
ERA-25-25863
DOB / Sex:
03/28/1966  M
Ref. chart no.:
20690
Referring:
Jeffrey Padilla, MD
Exam date:
08/12/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Right flank pain and hematuria.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 6 mm calculus in the distal right ureter, with moderate right
hydronephrosis and perinephric stranding. The left kidney is normal in size and contour, without calculus
or hydronephrosis.
HEPATOBILIARY: Liver is normal in attenuation. Gallbladder is normal in appearance.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is normal.
PELVIS: The urinary bladder is partially distended and unremarkable. The prostate is mildly enlarged.
BONES: No suspicious osseous lesion.
IMPRESSION:
1. 6 mm distal right ureteral calculus with moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 08/13/2025.

--- page 16 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 16
TR-105
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:
ROBINSON, ANDRE
Accession:
ERA-25-26290
DOB / Sex:
08/30/1969  M
Ref. chart no.:
20975
Referring:
Jeffrey Padilla, MD
Exam date:
08/18/2025
Examination:
CT ABDOMEN AND PELVIS WITHOUT CONTRAST
CLINICAL HISTORY:
Left flank pain and hematuria.
TECHNIQUE:
Helical CT of the abdomen and pelvis without intravenous or oral contrast. Coronal and sagittal
reformations.
COMPARISON:
None.
FINDINGS:
KIDNEYS AND URETERS: There is a 9 mm calculus in the proximal left ureter, approximately at L3, with
moderate left hydronephrosis and perinephric stranding. The right kidney is normal in size and contour,
without calculus or hydronephrosis.
HEPATOBILIARY: Liver is normal in attenuation. No gallstones identified.
PANCREAS, SPLEEN, ADRENALS: Unremarkable.
BOWEL: No obstruction. The appendix is normal.
PELVIS: The urinary bladder is decompressed. The prostate is not enlarged.
BONES: No suspicious osseous lesion.
IMPRESSION:
1. 9 mm proximal left ureteral calculus with moderate hydronephrosis.
2. No other acute abnormality in the abdomen or pelvis.
Luis McCoy, MD, Radiologist. Signed electronically 08/19/2025.

--- page 17 of 63 ---
Padilla Urology records transfer - Volume 2, imaging
Page 17
TR-106
EASTSIDE RADIOLOGY ASSOCIATES
2700 E. 1st Street, Los Angeles, CA 90033 | Tel 323-555-0140
Patient:

… (the rest is in the original file)
```

## TR\_Vol3\_Office\_Telephone.docx

[Open the file](inputs/TR_Vol3_Office_Telephone.docx) · Word document, 40 KB

**PADILLA UROLOGY, INC.** **TR-153**

**OFFICE VISIT**

RIVERA, SAMUEL DOB 04/08/1948 Chart 20155 Date: 08/20/2025 Jeffrey Padilla, MD

**Subjective:** 77-year-old man with enlarged prostate on tamsulosin and finasteride. Nocturia twice. Stream fair.

**Objective:** Prostate 50 g, smooth. Post-void residual 60 mL.

**Assessment:** Benign prostatic hyperplasia, stable.

**Plan:** Continue both drugs. PSA yearly, interpreted with finasteride in mind. Return in 12 months.

Signed Jeffrey Padilla, MD. D 08/20/2025 T 08/23/2025

**PADILLA UROLOGY, INC.** **TR-154**

**OFFICE VISIT**

WHITFIELD, LORRAINE D DOB 04/03/1955 Chart 20264 Date: 09/12/2025 Jeffrey Padilla, MD

**Subjective:** 70-year-old woman with cervical carcinoma and a metallic left ureteral stent since June. Mild urgency. No fever or flank pain. Under oncology care.

**Objective:** BP 118/70. No flank tenderness. Ultrasound this week shows no hydronephrosis. Creatinine 0.96.

**Assessment:** Left malignant ureteral obstruction, stent functioning.

**Plan:** Ultrasound and creatinine in three months. Exchange when due.

Signed Jeffrey Padilla, MD. D 09/12/2025 T 09/14/2025

**PADILLA UROLOGY, INC.** **TR-155**

**OFFICE VISIT**

FLORES, YOLANDA DOB 09/08/1965 Chart 20512 Date: 09/12/2025 Jeffrey Padilla, MD

**Subjective:** 60-year-old woman seen in follow-up after right ureteroscopy. The stent was removed on July 21, 2025. She has had no flank pain or gross hematuria since.

**Objective:** BP 140/86, pulse 76. Abdomen soft. No costovertebral angle tenderness. Urinalysis: trace blood, otherwise negative.

**Assessment:** Nephrolithiasis, status post right ureteroscopy, doing well.

**Plan:** Return as needed. Stone prevention reviewed.

Signed Jeffrey Padilla, MD. D 09/15/2025 T 09/16/2025

**PADILLA UROLOGY, INC.** **TR-156**

**OFFICE VISIT**

GOLDBERG, MARTIN I DOB 06/20/1952 Chart 19712 Date: 09/17/2025 Jeffrey Padilla, MD

**Subjective:** 73-year-old man here for biopsy results.

**Objective:** Not examined today.

**Assessment:** Prostate cancer, Grade Group 1, low volume.

**Plan:** Options reviewed at length. He prefers active surveillance. PSA every six months, MRI in the spring.

Signed Jeffrey Padilla, MD. D 09/18/2025 T 09/20/2025

**PADILLA UROLOGY, INC.** **TR-157**

**OFFICE VISIT**

ZAMORA, LUCIA DOB 11/19/1992 Chart 21137 Date: 09/19/2025 Elizabeth Wilson, MD

**Subjective:** 32-year-old woman with four urinary infections in the past year.

**Objective:** Abdomen soft. Residual 10 mL.

**Assessment:** Recurrent cystitis.

**Plan:** Culture today. Methenamine 1 g twice daily. Ultrasound if infections continue.

Signed Elizabeth Wilson, MD. D 09/22/2025 T 09/24/2025

**PADILLA UROLOGY, INC.** **TR-158**

**OFFICE VISIT**

CARTER, DENISE DOB 12/28/1967 Chart 20860 Date: 09/26/2025 Elizabeth Wilson, MD

**Subjective:** 57-year-old woman with urgency and urge leakage, two pads a day. Oxybutynin caused dry mouth.

**Objective:** Pelvic examination without prolapse. Residual 20 mL.

**Assessment:** Overactive bladder.

**Plan:** Mirabegron 25 mg daily. Bladder diary. Return in eight weeks.

Signed Elizabeth Wilson, MD. D 09/26/2025 T 09/27/2025

**PADILLA UROLOGY, INC.** **TR-159**

**TELEPHONE ENCOUNTER**

NGUYEN, THANH V DOB 06/09/1958 Chart 20733 Date: 10/03/2025 Jeffrey Padilla, MD

**Note:** Call placed to patient regarding the missed appointment of October 1. His daughter answered. She said her father left for Vietnam on September 27 and will not be back before the first week of December. She was told that he has a ureteral stent that must come out and that he should call this office as soon as he returns, sooner for fever or flank pain. She said she would tell him.

Signed Jeffrey Padilla, MD. D 10/03/2025 T 10/04/2025

**PADILLA UROLOGY, INC.** **TR-160**

**OFFICE VISIT**

THOMPSON, WALTER E DOB 07/08/1970 Chart 20812 Date: 10/08/2025 Elizabeth Wilson, MD

**Subjective:** 55-year-old man seen in follow-up after left ureteroscopy. The stent was removed on August 6, 2025. He has had no flank pain or gross hematuria since.

**Objective:** BP 144/69, pulse 70. Abdomen soft. No costovertebral angle tenderness. Urinalysis: trace blood, otherwise negative.

**Assessment:** Nephrolithiasis, status post left ureteroscopy, doing well.

**Plan:** Return as needed. Stone prevention reviewed.

Signed Elizabeth Wilson, MD. D 10/08/2025 T 10/09/2025

**PADILLA UROLOGY, INC.** **TR-161**

**OFFICE VISIT**

CHOI, HYUN-WOO DOB 06/25/1983 Chart 20845 Date: 10/10/2025 Jeffrey Padilla, MD

**Subjective:** Follow-up visit. He had the right ureteral stent out on August 22, 2025 and felt better within a day. No fever, dysuria or passage of fragments.

**Objective:** BP 130/83, pulse 63. Abdomen soft. No costovertebral angle tenderness. Urinalysis: negative.

**Assessment:** Nephrolithiasis, status post right ureteroscopy, doing well.

**Plan:** Increase fluids. 24-hour urine collection before next visit. Return in six months.

Signed Jeffrey Padilla, MD. D 10/11/2025 T 10/13/2025

**PADILLA UROLOGY, INC.** **TR-162**

**OFFICE VISIT**

KIM, ETHAN DOB 08/15/2024 Chart 21171 Date: 10/10/2025 Elizabeth Wilson, MD

**Subjective:** 13-month-old boy, one week after hypospadias repair at the children's surgical center. His mother reports that the small stent in the penis fell out in the diaper on the fifth day.

**Objective:** Repair healing well. Meatus open. Stream observed.

**Assessment:** Satisfactory early result.

**Plan:** Follow with operating surgeon. Return here as needed.

Signed Elizabeth Wilson, MD. D 10/12/2025 T 10/14/2025

**PADILLA UROLOGY, INC.** **TR-163**

**OFFICE VISIT**

NGUYEN, THANH V DOB 02/21/1952 Chart 20741 Date: 10/17/2025 Jeffrey Padilla, MD

**Subjective:** 73-year-old man one month after right ureteroscopy. He pulled the stent out by its string at home on September 25 without difficulty. No pain since.

**Objective:** Afebrile, BP 132/74. No flank tenderness. KUB two days ago: no stent and no stone.

**Assessment:** Right ureteral stone, resolved.

**Plan:** Yearly KUB. Return in one year.

Signed Jeffrey Padilla, MD. D 10/18/2025 T 10/19/2025

**PADILLA UROLOGY, INC.** **TR-164**

**OFFICE VISIT**

PEREZ, CONSUELO DOB 09/21/1959 Chart 20451 Date: 10/22/2025 Elizabeth Wilson, MD

**Subjective:** 66-year-old woman with a right nephrostomy tube placed in hospital on September 18 for an infected stone. Tube draining well.

**Objective:** Afebrile. Right nephrostomy site clean.

**Assessment:** Right proximal ureteral stone with percutaneous drainage.

**Plan:** Referred to university stone center for percutaneous surgery. Tube care there.

Signed Elizabeth Wilson, MD. D 10/22/2025 T 10/23/2025

**PADILLA UROLOGY, INC.** **TR-165**

**OFFICE VISIT**

HUANG, MEI DOB 05/16/1961 Chart 20933 Date: 10/22/2025 Jeffrey Padilla, MD

**Subjective:** 64-year-old woman with an incidental right renal cyst.

**Objective:** Ultrasound shows a simple 3.1 cm cyst.

**Assessment:** Simple renal cyst.

**Plan:** No follow-up imaging needed.

Signed Jeffrey Padilla, MD. D 10/22/2025 T 10/24/2025

**PADILLA UROLOGY, INC.** **TR-166**

**OFFICE VISIT**

LIM-SANTOS, GRACE DOB 10/16/1979 Chart 21121 Date: 11/05/2025 Elizabeth Wilson, MD

**Subjective:** 46-year-old woman seen in follow-up after right ureteroscopy. The stent was removed on September 17, 2025. She has had no flank pain or gross hematuria since.

**Objective:** BP 138/76, pulse 79. Abdomen soft. No costovertebral angle tenderness. Urinalysis: negative.

**Assessment:** Nephrolithiasis, status post right ureteroscopy, doing well.

**Plan:** Increase fluids. 24-hour urine collection before next visit. Return in six months.

Signed Elizabeth Wilson, MD. D 11/05/2025 T 11/08/2025

**PADILLA UROLOGY, INC.** **TR-167**

**OFFICE VISIT**

SOTO, JAVIER DOB 06/11/2009 Chart 21219 Date: 11/05/2025 Elizabeth Wilson, MD

**Subjective:** 16-year-old male who came alone, by bus, with three days of burning on urination and discharge. He has one partner. He asked to be seen and tested on his own consent and gave a separate cell number, 323-555-0197, for results. He does not want his mother called.

**Objective:** Afebrile. Scant urethral discharge. Testes normal, no tenderness.

**Assessment:** Urethritis.

**Plan:** Urine for gonorrhea and chlamydia. Ceftriaxone 500 mg IM given today and doxycycline 100 mg twice daily for seven days. Partner treatment discussed.

Signed Elizabeth Wilson, MD. D 11/06/2025 T 11/08/2025

**PADILLA UROLOGY, INC.** **TR-168**

**OFFICE VISIT**

KESHISHIAN, HASMIK DOB 12/12/1948 Chart 21046 Date: 11/12/2025 Elizabeth Wilson, MD

**Subjective:** 76-year-old woman seen in follow-up after left ureteroscopy. The stent was removed on September 24, 2025. She has had no flank pain or gross hematuria since.

**Objective:** BP 124/69, pulse 84. Abdomen soft. No costovertebral angle tenderness. Urinalysis: negative.

**Assessment:** Nephrolithiasis, status post left ureteroscopy, doing well.

**Plan:** Increase fluids. 24-hour urine collection before next visit. Return in six months.

Signed Elizabeth Wilson, MD. D 11/14/2025 T 11/15/2025

**PADILLA UROLOGY, INC.** **TR-169**

**OFFICE VISIT**

DOMINGUEZ, ALMA R DOB 01/25/1972 Chart 21102 Date: 11/14/2025 Jeffrey Padilla, MD

**Subjective:** 53-year-old woman, status post bilateral ureteroscopy in September. Stents out. She postponed further surgery because of a family illness. Some right-sided aching.

**Objective:** BP 126/78. Mild right flank tenderness. Urinalysis: moderate blood, small leukocytes.

**Assessment:** Bilateral nephrolithiasis, residual right renal stone.

**Plan:** Patient will call to reschedule. Fluids.

Signed Jeffrey Padilla, MD. D 11/14/2025 T 11/16/2025

**PADILLA UROLOGY, INC.** **TR-170**

**OFFICE VISIT**

THOMPSON, WALTER E DOB 01/30/1944 Chart 18850 Date: 11/19/2025 Jeffrey Padilla, MD

**Subjective:** 81-year-old man with slow stream. Coronary stents placed in 2019 and again in October 2025. On aspirin and clopidogrel.

**Objective:** Prostate 40 g, smooth. Residual 110 mL.

**Assessment:** Benign prostatic hyperplasia with obstruction.

**Plan:** Tamsulosin 0.4 mg nightly. No elective surgery while on dual antiplatelet therapy. Return in three months.

Signed Jeffrey Padilla, MD. D 11/19/2025 T 11/20/2025

**PADILLA UROLOGY, INC.** **TR-171**

**OFFICE VISIT**

ADAMS, KEITH R DOB 10/05/1971 Chart 20488 Date: 11/21/2025 Jeffrey Padilla, MD

**Subjective:** 54-year-old man with low libido and fatigue.

**Objective:** Testes normal. No gynecomastia.

**Assessment:** Possible hypogonadism.

**Plan:** Morning testosterone, repeated once if low.

Signed Jeffrey Padilla, MD. D 11/23/2025 T 11/24/2025

**PADILLA UROLOGY, INC.** **TR-172**

**OFFICE VISIT**

YAMAMOTO, KENJI DOB 03/03/1943 Chart 20308 Date: 12/05/2025 Elizabeth Wilson, MD

**Subjective:** 82-year-old man, recurrent stone former, well since his left ureteroscopy in October. Stent has been out since October 17.

**Objective:** BP 136/70. No flank tenderness.

**Assessment:** Nephrolithiasis.

**Plan:** Potassium citrate. KUB in six months.

Signed Elizabeth Wilson, MD. D 12/05/2025 T 12/08/2025

**PADILLA UROLOGY, INC.** **TR-173**

**OFFICE VISIT**

LEE, DAVID H DOB 11/30/1988 Chart 21129 Date: 12/03/2025 Jeffrey Padilla, MD

**Subjective:** Follow-up visit. He had the left ureteral stent out on October 6, 2025 and felt better within a day. No fever, dysuria or passage of fragments.

**Objective:** BP 112/80, pulse 67. Abdomen soft. No costovertebral angle tenderness. Urinalysis: trace blood, otherwise negative.

**Assessment:** Nephrolithiasis, status post left ureteroscopy, doing well.

**Plan:** Return as needed. Stone prevention reviewed.

Signed Jeffrey Padilla, MD. D 12/06/2025 T 12/09/2025

**PADILLA UROLOGY, INC.** **TR-174**

**OFFICE VISIT**

BELL, CHARLENE DOB 05/31/1956 Chart 20389 Date: 12/12/2025 Jeffrey Padilla, MD

**Subjective:** Follow-up visit. She had the right ureteral stent out on October 31, 2025 and felt better within a day. No fever, dysuria or passage of fragments.

**Objective:** BP 118/80, pulse 71. Abdomen soft. No costovertebral angle tenderness. Urinalysis: negative.

**Assessment:** Nephrolithiasis, status post right ureteroscopy, doing well.

**Plan:** Increase fluids. 24-hour urine collection before next visit. Return in six months.

Signed Jeffrey Padilla, MD. D 12/12/2025 T 12/13/2025

**PADILLA UROLOGY, INC.** **TR-175**

**OFFICE VISIT**

REYES, DANIELA M DOB 07/22/1996 Chart 21240 Date: 12/12/2025 Elizabeth Wilson, MD

**Subjective:** 29-year-old woman, 22 weeks pregnant, seen after placement of a right ureteral stent in hospital on November 25 for an obstructing stone. Some frequency. No fever. Fetal movement normal. Obstetric care continues elsewhere.

**Objective:** Afebrile, BP 108/66. Gravid abdomen. No flank tenderness. Urinalysis: moderate blood, trace leukocytes.

**Assessment:** Right ureteral stone in pregnancy, stented.

**Plan:** Continue fluids. Ureteroscopy after delivery; her due date is April 14, 2026. Return to this office postpartum.

Signed Elizabeth Wilson, MD. D 12/15/2025 T 12/18/2025

**PADILLA UROLOGY, INC.** **TR-176**

**TELEPHONE ENCOUNTER**

JOHNSON, TERRENCE L DOB 12/01/1980 Chart 21256 Date: 12/17/2025 Elizabeth Wilson, MD

**Note:** Telephoned patient to confirm that he removed his stent yesterday as instructed. No answer. Voicemail left asking him to call back.

Signed Elizabeth Wilson, MD. D 12/17/2025 T 12/19/2025

**PADILLA UROLOGY, INC.** **TR-177**

**OFFICE VISIT**

RAMIREZ, DAVID A DOB 02/17/2001 Chart 21034 Date: 12/17/2025 Elizabeth Wilson, MD

**Subjective:** 24-year-old man seen in follow-up after left ureteroscopy. The stent was removed on October 20, 2025. He has had no flank pain or gross hematuria since.

**Objective:** BP 120/87, pulse 76. Abdomen soft. No costovertebral angle tenderness. Urinalysis: negative.

**Assessment:** Nephrolithiasis, status post left ureteroscopy, doing well.

**Plan:** Return as needed. Stone prevention reviewed.

Signed Elizabeth Wilson, MD. D 12/20/2025 T 12/21/2025

**PADILLA UROLOGY, INC.** **TR-178**

**OFFICE VISIT**

MORALES, JESUS DOB 04/22/1976 Chart 21262 Date: 12/17/2025 Jeffrey Padilla, MD

**Subjective:** 49-year-old man, new patient, with low back pain, urinary frequency and intermittent blood in the urine for about a year. He reports that in March 2024, at a hospital in Guadalajara, he had a kidney infection and a "tubito" was placed on the left side. He was not told when it should come out and thought it would dissolve. No records available.

**Objective:** Afebrile, BP 138/84. Mild left flank tenderness. Urinalysis: large blood, moderate leukocytes.

**Assessment:** Hematuria and left back pain. History of left renal procedure abroad.

**Plan:** KUB. Return to review.

Signed Jeffrey Padilla, MD. D 12/20/2025 T 12/22/2025

## TR\_Vol4\_Laboratory\_Pathology.txt

[Open the file](inputs/TR_Vol4_Laboratory_Pathology.txt) · text, 53 KB

```
================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-179
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   FLORES, YOLANDA                   CHART:      20512
DOB/SEX:   09/08/1965  F                     LAB NO:     C25-022142
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/07/2025
                                             RECEIVED:   07/07/2025
                                             REPORTED:   07/10/2025
--------------------------------------------------------------------------------
CULTURE, URINE, ROUTINE

Source:   Urine, clean catch
Result:   No growth at 48 hours.

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-180
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   CASTELLANOS, RIGOBERTO            CHART:      20582
DOB/SEX:   05/19/1969  M                     LAB NO:     C25-022299
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/08/2025
                                             RECEIVED:   07/08/2025
                                             REPORTED:   07/11/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, 6 pieces, aggregate weight 48 mg
RESULT:
  Calcium oxalate monohydrate 80%, calcium oxalate dihydrate 20%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-181
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   GARCIA, ERNESTO P                 CHART:      20234
DOB/SEX:   11/02/1953  M                     LAB NO:     C25-022499
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/10/2025
                                             RECEIVED:   07/10/2025
                                             REPORTED:   07/13/2025
--------------------------------------------------------------------------------
CULTURE, URINE, ROUTINE

Source:   Urine, clean catch
Result:   Mixed urogenital flora, 10,000 to 50,000 CFU/mL. No predominant
          organism.

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-182
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   FLORES, YOLANDA                   CHART:      20512
DOB/SEX:   09/08/1965  F                     LAB NO:     C25-022529
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/10/2025
                                             RECEIVED:   07/10/2025
                                             REPORTED:   07/13/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple small, aggregate weight 130 mg
RESULT:
  Calcium oxalate monohydrate 95%, calcium phosphate (apatite) 5%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-183
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   GARCIA, ERNESTO P                 CHART:      20234
DOB/SEX:   11/02/1953  M                     LAB NO:     C25-023312
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/17/2025
                                             RECEIVED:   07/17/2025
                                             REPORTED:   07/20/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple, aggregate weight 20 mg
RESULT:
  Calcium oxalate monohydrate 80%, calcium oxalate dihydrate 20%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-184
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   TRAN, MINH                        CHART:      20668
DOB/SEX:   01/17/1959  M                     LAB NO:     C25-024695
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/29/2025
                                             RECEIVED:   07/29/2025
                                             REPORTED:   08/01/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple small, aggregate weight 99 mg
RESULT:
  Calcium oxalate monohydrate 70%, uric acid 30%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-185
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   BAKER, SUSAN L                    CHART:      20780
DOB/SEX:   04/19/1962  F                     LAB NO:     C25-024922
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  07/31/2025
                                             RECEIVED:   07/31/2025
                                             REPORTED:   08/03/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple small, aggregate weight 121 mg
RESULT:
  Calcium oxalate monohydrate 80%, calcium oxalate dihydrate 20%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-186
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   FELDMAN, ARTHUR B                 CHART:      19955
DOB/SEX:   05/11/1946  M                     LAB NO:     S25-025416
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/05/2025
                                             RECEIVED:   08/06/2025
                                             REPORTED:   08/06/2025
--------------------------------------------------------------------------------
SURGICAL PATHOLOGY

SPECIMEN:
  Left ureter, biopsy
GROSS DESCRIPTION:
  Three tan fragments, 0.1 to 0.3 cm. Entirely submitted in one cassette.
DIAGNOSIS:
  Urothelial carcinoma, high grade. No definite invasion in this material.

Electronically signed: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-187
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   LEE, DAVID                        CHART:      20903
DOB/SEX:   04/12/1971  M                     LAB NO:     C25-025645
PHYSICIAN: Elizabeth Wilson, MD              COLLECTED:  08/07/2025
                                             RECEIVED:   08/07/2025
                                             REPORTED:   08/10/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple, aggregate weight 102 mg
RESULT:
  Uric acid 100%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-188
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   CHOI, HYUN-WOO                    CHART:      20845
DOB/SEX:   06/25/1983  M                     LAB NO:     C25-026096
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/11/2025
                                             RECEIVED:   08/11/2025
                                             REPORTED:   08/12/2025
--------------------------------------------------------------------------------
PREOPERATIVE PANEL

TEST                                RESULT          FLAG  UNITS     REFERENCE
Glucose                             90                    mg/dL     70-99
Urea nitrogen                       14                    mg/dL     7-25
Creatinine                          0.98                  mg/dL     0.60-1.30
Sodium                              139                   mmol/L    135-146
Potassium                           4.1                   mmol/L    3.5-5.3
Chloride                            105                   mmol/L    98-110
Carbon dioxide                      22                    mmol/L    20-32
Calcium                             9.7                   mg/dL     8.6-10.3
WBC                                 6.1                   K/uL      3.8-10.8
Hemoglobin                          14.0                  g/dL      13.2-17.1
Platelets                           183                   K/uL      140-400

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-189
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   BROOKS, REGINALD                  CHART:      20079
DOB/SEX:   08/09/1947  M                     LAB NO:     S25-026287
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/12/2025
                                             RECEIVED:   08/13/2025
                                             REPORTED:   08/17/2025
--------------------------------------------------------------------------------
SURGICAL PATHOLOGY

SPECIMEN:
  Bladder tumor, transurethral resection
GROSS DESCRIPTION:
  Multiple tan-pink fragments, aggregate 2.8 x 2.5 x 0.7 cm. Entirely
  submitted.
DIAGNOSIS:
  Papillary urothelial carcinoma, low grade, noninvasive. Muscularis propria
  present and not involved.

Electronically signed: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-190
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   RIVERA, SAMUEL                    CHART:      20155
DOB/SEX:   04/08/1948  M                     LAB NO:     C25-026379
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/13/2025
                                             RECEIVED:   08/13/2025
                                             REPORTED:   08/14/2025
--------------------------------------------------------------------------------
PROSTATE SPECIFIC ANTIGEN

TEST                                RESULT          FLAG  UNITS     REFERENCE
PSA, total                          1.9                   ng/mL     0.0-4.0

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-191
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   ELLISON, BRENDA J                 CHART:      20539
DOB/SEX:   08/25/1957  F                     LAB NO:     C25-026516
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/14/2025
                                             RECEIVED:   08/14/2025
                                             REPORTED:   08/15/2025
--------------------------------------------------------------------------------
PREOPERATIVE PANEL

TEST                                RESULT          FLAG  UNITS     REFERENCE
Glucose                             89                    mg/dL     70-99
Urea nitrogen                       16                    mg/dL     7-25
Creatinine                          0.79                  mg/dL     0.50-1.10
Sodium                              142                   mmol/L    135-146
Potassium                           4.0                   mmol/L    3.5-5.3
Chloride                            107                   mmol/L    98-110
Carbon dioxide                      24                    mmol/L    20-32
Calcium                             9.0                   mg/dL     8.6-10.3
WBC                                 6.7                   K/uL      3.8-10.8
Hemoglobin                          14.6                  g/dL      11.7-15.5
Platelets                           271                   K/uL      140-400

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-192
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   CHOI, HYUN-WOO                    CHART:      20845
DOB/SEX:   06/25/1983  M                     LAB NO:     C25-026503
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/14/2025
                                             RECEIVED:   08/14/2025
                                             REPORTED:   08/17/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple small, aggregate weight 37 mg
RESULT:
  Uric acid 100%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-193
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   ROBINSON, ANDRE                   CHART:      20975
DOB/SEX:   08/30/1969  M                     LAB NO:     C25-027165
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/20/2025
                                             RECEIVED:   08/20/2025
                                             REPORTED:   08/21/2025
--------------------------------------------------------------------------------
PREOPERATIVE PANEL

TEST                                RESULT          FLAG  UNITS     REFERENCE
Glucose                             93                    mg/dL     70-99
Urea nitrogen                       15                    mg/dL     7-25
Creatinine                          1.04                  mg/dL     0.60-1.30
Sodium                              140                   mmol/L    135-146
Potassium                           4.3                   mmol/L    3.5-5.3
Chloride                            100                   mmol/L    98-110
Carbon dioxide                      28                    mmol/L    20-32
Calcium                             9.1                   mg/dL     8.6-10.3
WBC                                 6.8                   K/uL      3.8-10.8
Hemoglobin                          14.6                  g/dL      13.2-17.1
Platelets                           241                   K/uL      140-400
HIV-1/2 antigen/antibody, 4th gen   Non-reactive                    Non-reactive
Hepatitis C antibody                Non-reactive                    Non-reactive
Prothrombin time                    11.2                  sec       9.0-11.5

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-194
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   MEDINA, PATRICIA                  CHART:      20921
DOB/SEX:   02/14/1977  F                     LAB NO:     C25-027253
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  08/21/2025
                                             RECEIVED:   08/21/2025
                                             REPORTED:   08/24/2025
--------------------------------------------------------------------------------
CALCULUS ANALYSIS

SPECIMEN:
  Calculus fragments, ureteral, multiple small, aggregate weight 113 mg
RESULT:
  Uric acid 100%
METHOD:
  Fourier transform infrared spectroscopy

Reported: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-195
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   GOLDBURG, MARTIN                  CHART:      20099
DOB/SEX:   06/20/1952  M                     LAB NO:     S25-028707
PHYSICIAN: Jeffrey Padilla, MD               COLLECTED:  09/03/2025
                                             RECEIVED:   09/04/2025
                                             REPORTED:   09/06/2025
--------------------------------------------------------------------------------
SURGICAL PATHOLOGY

SPECIMEN:
  Prostate, needle biopsies, 12 cores
GROSS DESCRIPTION:
  Twelve tan needle cores, 0.9 to 1.6 cm, submitted in six cassettes.
DIAGNOSIS:
  A. Left base, mid and apex: benign prostatic tissue.
  B. Right apex: adenocarcinoma, Gleason score 3+3=6 (Grade Group 1), one of
  two cores, 15% of core.
  C. Remaining cores: benign.

Electronically signed: Janice Shaw, MD

================================================================================
MISSION ROAD CLINICAL LABORATORY                                          TR-196
1975 N. Mission Road, Los Angeles, CA 90033          Director: Janice Shaw, MD
--------------------------------------------------------------------------------
PATIENT:   KESHISHIAN, HASMIK                CHART:      21046
DOB/SEX:   12/12/1948  F                     LAB NO:     C25-028858
PHYSICIAN: Elizabeth Wilson, MD              COLLECTED:  09/04/2025
                                             RECEIVED:   09/04/2025
                                             REPORTED:   09/05/2025
--------------------------------------------------------------------------------
PREOPERATIVE PANEL

TEST                                RESULT          FLAG  UNITS     REFERENCE
Glucose                             88                    mg/dL     70-99
Urea nitrogen                       19                    mg/dL     7-25

… (the rest is in the original file)
```

## TR\_Vol5\_Outside\_Faxes.pdf

[Open the file](inputs/TR_Vol5_Outside_Faxes.pdf) · PDF, 1.5 MB

13 drawn or scanned pages (1,566 KB).
