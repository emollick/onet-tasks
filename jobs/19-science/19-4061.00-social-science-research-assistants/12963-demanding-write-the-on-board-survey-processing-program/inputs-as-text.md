# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CVT\_OB\_codebook\_2025-26.docx

[Open the file](inputs/CVT_OB_codebook_2025-26.docx) · Word document, 38 KB

#### CVT On-Board Survey 2025-26: Codebook and Tablet Setup

Rillito Field Research. Job 25-117. Last changed November 10, 2025 (D. Tanaka).

##### Tablet setup

| **Item**            | **Setting**                                                                                      |
|---------------------|--------------------------------------------------------------------------------------------------|
| Devices             | T01 to T06, rented. T02 stays in the office as the demo and training unit. T06 is the spare.     |
| Survey app          | Offline forms, uploaded over wifi after the shift                                                |
| Clock               | Network time. Device zone: US Mountain (America/Denver), set by the rental company for all units |
| Route and direction | Picked by the surveyor at the start of each trip. Stays as picked until changed                  |
| Surveyor            | Picked at sign-in. TEST is used for bench checks                                                 |

If an upload stalls, the tablet sends the interview again when it next connects. The server gives each upload its own INTERVIEW_ID.

##### Fields in the export

| **Field**          | **Content**                                                                                                                                                                                            |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| INTERVIEW_ID       | Assigned by the server on upload                                                                                                                                                                       |
| FORM_VER           | 1.0 or 1.1. See form changes below                                                                                                                                                                     |
| DEVICE             | Tablet number                                                                                                                                                                                          |
| SURVEYOR           | Sign-in name                                                                                                                                                                                           |
| START_TS, END_TS   | Device clock at the first and last screen                                                                                                                                                              |
| SYNC_TS            | Device clock at upload                                                                                                                                                                                 |
| STATUS             | C = complete, P = partial                                                                                                                                                                              |
| LAST_Q             | Number of the last question the rider finished. 13 = end of form                                                                                                                                       |
| ROUTE_SEL, DIR_SEL | Route and direction picked on the tablet. IB = toward downtown, OB = away from downtown                                                                                                                |
| Q1_ORIG, Q2_DEST   | Where are you coming from / going to? 1 Home, 2 Work, 3 School or college, 4 Medical, 5 Shopping or errands, 6 Other                                                                                   |
| Q3_FARE            | 1 Cash, 2 Day pass, 3 Monthly pass, 4 Mobile app, 5 Free or employer pass                                                                                                                              |
| Q4_DAYS            | Days a week you ride, 1 to 7                                                                                                                                                                           |
| Q5_BEF             | On this one-way trip, how many buses did you ride before this one? 99 = does not know                                                                                                                  |
| Q5A_RT             | Which routes? Codes from the route list, separated by semicolons                                                                                                                                       |
| Q6_AFT             | How many more buses will you ride after this one? 99 = does not know                                                                                                                                   |
| Q6A_RT             | Which routes? Same coding as Q5A_RT                                                                                                                                                                    |
| Q7_VEH             | Working vehicles available to your household. 0, 1, 2, 3 = three or more, 9 = refused                                                                                                                  |
| Q8_HHSIZE          | People living in your household, counting you. Typed in. 99 = refused                                                                                                                                  |
| Q9_INC             | Household income before taxes last year. Codes depend on form version. 99 = refused                                                                                                                    |
| Q10_HISP           | Are you Hispanic or Latino? 1 Yes, 2 No, 9 = refused                                                                                                                                                   |
| Q11_RACE           | What is your race? Mark all that apply, separated by semicolons. 1 White, 2 Black or African American, 3 American Indian or Alaska Native, 4 Asian, 5 Native Hawaiian or Pacific Islander, 9 = refused |
| Q12_AGE            | Age in years                                                                                                                                                                                           |
| Q13_LANG           | Language spoken most at home. 1 English, 2 Spanish, 3 Other                                                                                                                                            |
| RAFFLE_KEY         | Code made from the phone number given for the gift card drawing. Same phone number, same code. Blank if the rider did not enter                                                                        |

##### Income codes

| **Band**             | **Form 1.0**       | **Form 1.1** |
|----------------------|--------------------|--------------|
| Under \$10,000       | 1 (under \$15,000) | 1            |
| \$10,000 to \$14,999 |                    | 2            |
| \$15,000 to \$24,999 | 2                  | 3            |
| \$25,000 to \$34,999 | 3                  | 4            |
| \$35,000 to \$49,999 | 4                  | 5            |
| \$50,000 to \$74,999 | 5                  | 6            |
| \$75,000 or more     | 6                  | 7            |

##### Form changes

| **Version** | **Released**     | **Change**                                                                                                                                             |
|-------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | October 20, 2025 | First field version. On questions 5 and 6 the answer "None" is stored as blank                                                                         |
| 1.1         | November 4, 2025 | Lowest income band split in two. "None" on questions 5 and 6 stored as 0. Each tablet changes over when it next updates. The April survey will use 1.1 |

##### Route list for questions 5A and 6A

| **Code** | **Route**                                                      |
|----------|----------------------------------------------------------------|
| 2        | Irvington / Kino                                               |
| 4        | Speedway                                                       |
| 6        | Alvernon                                                       |
| 8        | South Sixth                                                    |
| 11       | Valencia (11A and 11B)                                         |
| 14       | Silverbell                                                     |
| 17       | Grant                                                          |
| 19       | Pantano                                                        |
| 22       | Tanque Verde Shuttle                                           |
| 25       | Ajo Way                                                        |
| OPX      | Old Pueblo Express, commuter coach run by Pima Intercity Lines |

## CVT\_OB\_export\_fall2025.csv

[Open the file](inputs/CVT_OB_export_fall2025.csv) · CSV table, 310 KB

| INTERVIEW\_ID | FORM\_VER | DEVICE | SURVEYOR | START\_TS | END\_TS | SYNC\_TS | STATUS | LAST\_Q | ROUTE\_SEL | DIR\_SEL | Q1\_ORIG | Q2\_DEST | Q3\_FARE | Q4\_DAYS | Q5\_BEF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CVT25-10418 | 1.0 | T01 | TEST | 2025-10-17 11:00:00 | 2025-10-17 11:04:47 | 2025-10-17 12:56:40 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10419 | 1.0 | T02 | TEST | 2025-10-17 11:06:40 | 2025-10-17 11:11:27 | 2025-10-17 12:56:40 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10420 | 1.0 | T03 | TEST | 2025-10-17 11:13:20 | 2025-10-17 11:18:07 | 2025-10-17 12:56:40 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10421 | 1.0 | T04 | TEST | 2025-10-17 11:20:00 | 2025-10-17 11:24:47 | 2025-10-17 12:56:40 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10422 | 1.0 | T05 | TEST | 2025-10-17 11:26:40 | 2025-10-17 11:31:27 | 2025-10-17 12:56:40 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10423 | 1.0 | T06 | TEST | 2025-10-17 11:33:20 | 2025-10-17 11:38:07 | 2025-10-17 12:56:40 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10424 | 1.0 | T01 | Freeman T | 2025-10-20 09:37:16 | 2025-10-20 09:41:07 | 2025-10-20 13:49:58 | C | 13 | 4 | OB | 2 | 1 | 4 | 5 |   |
| CVT25-10426 | 1.0 | T01 | Freeman T | 2025-10-20 08:29:36 | 2025-10-20 08:34:52 | 2025-10-20 13:50:33 | C | 13 | 4 | OB | 3 | 4 | 4 | 6 |   |
| CVT25-10427 | 1.0 | T01 | Freeman T | 2025-10-20 09:40:22 | 2025-10-20 09:45:04 | 2025-10-20 13:53:03 | C | 13 | 4 | OB | 1 | 5 | 3 | 6 |   |
| CVT25-10428 | 1.0 | T01 | Freeman T | 2025-10-20 11:27:46 | 2025-10-20 11:32:48 | 2025-10-20 13:53:53 | C | 13 | 4 | OB | 2 | 3 | 3 | 7 | 1 |
| CVT25-10429 | 1.0 | T01 | Freeman T | 2025-10-20 09:52:51 | 2025-10-20 09:55:47 | 2025-10-20 13:54:58 | C | 13 | 4 | OB | 1 | 2 | 3 | 1 |   |
| CVT25-10430 | 1.0 | T01 | Freeman T | 2025-10-20 08:26:30 | 2025-10-20 08:29:11 | 2025-10-20 13:55:28 | C | 13 | 4 | OB | 6 | 6 | 2 | 5 | 1 |
| CVT25-10431 | 1.0 | T01 | Freeman T | 2025-10-20 08:20:05 | 2025-10-20 08:24:33 | 2025-10-20 13:56:02 | C | 13 | 4 | OB | 1 | 5 | 4 | 7 |   |
| CVT25-10432 | 1.0 | T01 | Freeman T | 2025-10-20 08:08:34 | 2025-10-20 08:12:19 | 2025-10-20 13:56:53 | C | 13 | 4 | OB | 1 | 6 | 2 | 4 |   |
| CVT25-10434 | 1.0 | T01 | Freeman T | 2025-10-20 11:26:55 | 2025-10-20 11:31:09 | 2025-10-20 13:59:03 | C | 13 | 4 | OB | 1 | 2 | 5 | 5 | 1 |
| CVT25-10435 | 1.0 | T01 | Freeman T | 2025-10-20 07:27:42 | 2025-10-20 07:31:38 | 2025-10-20 14:03:36 | C | 13 | 4 | IB | 2 | 2 | 3 | 4 |   |
| CVT25-10436 | 1.0 | T01 | Freeman T | 2025-10-20 08:49:30 | 2025-10-20 08:54:39 | 2025-10-20 14:04:39 | C | 13 | 4 | IB | 1 | 4 | 2 | 5 |   |
| CVT25-10437 | 1.0 | T01 | Freeman T | 2025-10-20 09:44:30 | 2025-10-20 09:48:38 | 2025-10-20 14:07:42 | C | 13 | 4 | OB | 3 | 5 | 1 | 5 |   |
| CVT25-10438 | 1.0 | T01 | Freeman T | 2025-10-20 10:46:07 | 2025-10-20 10:49:12 | 2025-10-20 14:10:23 | C | 13 | 4 | IB | 1 | 5 | 5 | 3 |   |
| CVT25-10439 | 1.0 | T01 | Freeman T | 2025-10-20 08:19:22 | 2025-10-20 08:24:12 | 2025-10-20 14:11:14 | C | 13 | 4 | OB | 1 | 4 | 4 | 4 |   |
| CVT25-10440 | 1.0 | T01 | Freeman T | 2025-10-20 07:55:12 | 2025-10-20 07:58:08 | 2025-10-20 14:14:15 | C | 13 | 4 | OB | 1 | 6 | 3 | 3 |   |
| CVT25-10442 | 1.0 | T01 | Freeman T | 2025-10-20 09:49:01 | 2025-10-20 09:51:50 | 2025-10-20 14:15:28 | C | 13 | 4 | OB | 4 | 1 | 4 | 5 |   |
| CVT25-10443 | 1.0 | T01 | Freeman T | 2025-10-20 11:18:23 | 2025-10-20 11:23:07 | 2025-10-20 14:17:37 | C | 13 | 4 | OB | 1 | 2 | 1 | 6 | 2 |
| CVT25-10444 | 1.0 | T01 | Freeman T | 2025-10-20 08:58:01 | 2025-10-20 09:02:21 | 2025-10-20 14:17:47 | C | 13 | 4 | IB | 3 | 1 | 4 | 5 |   |
| CVT25-10445 | 1.0 | T01 | Freeman T | 2025-10-20 09:59:14 | 2025-10-20 10:02:04 | 2025-10-20 14:18:47 | C | 13 | 4 | OB | 1 | 3 | 5 | 5 | 1 |
| CVT25-10446 | 1.0 | T01 | Freeman T | 2025-10-20 09:05:12 | 2025-10-20 09:09:25 | 2025-10-20 14:20:31 | C | 13 | 4 | IB | 4 | 6 | 2 | 5 | 2 |
| CVT25-10447 | 1.0 | T01 | Freeman T | 2025-10-20 08:52:45 | 2025-10-20 08:58:11 | 2025-10-20 14:22:08 | C | 13 | 4 | IB | 2 | 6 | 3 | 6 | 1 |
| CVT25-10448 | 1.0 | T01 | Freeman T | 2025-10-20 09:01:09 | 2025-10-20 09:04:13 | 2025-10-20 14:23:21 | C | 13 | 4 | IB | 3 | 2 | 4 | 6 | 1 |
| CVT25-10450 | 1.0 | T01 | Freeman T | 2025-10-20 09:59:55 | 2025-10-20 10:04:25 | 2025-10-20 14:23:42 | C | 13 | 4 | OB | 1 | 2 | 2 | 4 |   |
| CVT25-10451 | 1.0 | T01 | Freeman T | 2025-10-20 12:55:59 | 2025-10-20 13:00:35 | 2025-10-20 14:24:57 | C | 13 | 4 | OB | 3 | 2 | 4 | 6 | 1 |
| CVT25-10452 | 1.0 | T01 | Freeman T | 2025-10-20 12:15:18 | 2025-10-20 12:18:27 | 2025-10-20 14:25:13 | C | 13 | 4 | IB | 1 | 6 | 1 | 7 | 1 |
| CVT25-10453 | 1.0 | T01 | Freeman T | 2025-10-20 12:55:18 | 2025-10-20 12:58:40 | 2025-10-20 14:25:20 | C | 13 | 4 | OB | 1 | 3 | 5 | 5 |   |
| CVT25-10454 | 1.0 | T01 | Freeman T | 2025-10-20 09:41:59 | 2025-10-20 09:44:45 | 2025-10-20 14:26:10 | C | 13 | 4 | OB | 1 | 4 | 2 | 5 | 2 |
| CVT25-10455 | 1.0 | T01 | Freeman T | 2025-10-20 11:30:45 | 2025-10-20 11:35:01 | 2025-10-20 14:26:33 | C | 13 | 4 | OB | 5 | 3 | 4 | 2 | 1 |
| CVT25-10456 | 1.0 | T01 | Freeman T | 2025-10-20 11:33:16 | 2025-10-20 11:36:29 | 2025-10-20 14:30:17 | C | 13 | 4 | OB | 2 | 3 | 4 | 3 |   |
| CVT25-10458 | 1.0 | T01 | Freeman T | 2025-10-20 08:20:52 | 2025-10-20 08:25:52 | 2025-10-20 14:33:59 | C | 13 | 4 | OB | 1 | 6 | 1 | 3 | 1 |
| CVT25-10459 | 1.0 | T01 | Freeman T | 2025-10-20 12:16:44 | 2025-10-20 12:20:15 | 2025-10-20 14:34:53 | C | 13 | 4 | IB | 3 | 2 | 5 | 4 |   |
| CVT25-10460 | 1.0 | T01 | Freeman T | 2025-10-20 07:26:06 | 2025-10-20 07:30:09 | 2025-10-20 14:35:11 | C | 13 | 4 | IB | 4 | 3 | 3 | 1 |   |
| CVT25-10461 | 1.0 | T01 | Freeman T | 2025-10-20 09:14:28 | 2025-10-20 09:19:20 | 2025-10-20 14:35:28 | C | 13 | 4 | IB | 1 | 4 | 1 | 5 |   |
| CVT25-10462 | 1.0 | T01 | Freeman T | 2025-10-20 10:31:13 | 2025-10-20 10:35:21 | 2025-10-20 14:36:52 | C | 13 | 4 | IB | 1 | 5 | 5 | 5 | 1 |
| CVT25-10463 | 1.0 | T01 | Freeman T | 2025-10-20 13:21:00 | 2025-10-20 13:26:15 | 2025-10-20 14:37:44 | C | 13 | 4 | OB | 1 | 2 | 1 | 4 | 1 |
| CVT25-10464 | 1.0 | T01 | Freeman T | 2025-10-20 07:58:53 | 2025-10-20 08:04:02 | 2025-10-20 14:44:08 | C | 13 | 4 | OB | 2 | 6 | 5 | 2 |   |
| CVT25-10466 | 1.0 | T01 | Freeman T | 2025-10-20 07:59:52 | 2025-10-20 08:04:39 | 2025-10-20 14:44:08 | C | 13 | 4 | OB | 2 | 4 | 1 | 5 | 1 |
| CVT25-10467 | 1.0 | T01 | Freeman T | 2025-10-20 11:12:52 | 2025-10-20 11:17:40 | 2025-10-20 14:47:02 | C | 13 | 4 | OB | 3 | 3 | 1 | 5 | 1 |
| CVT25-10468 | 1.0 | T01 | Freeman T | 2025-10-20 09:45:46 | 2025-10-20 09:49:04 | 2025-10-20 14:48:49 | C | 13 | 4 | OB | 1 | 4 | 1 | 5 | 1 |
| CVT25-10469 | 1.0 | T01 | Freeman T | 2025-10-20 10:43:44 | 2025-10-20 10:48:48 | 2025-10-20 14:49:55 | C | 13 | 4 | IB | 1 | 3 | 4 | 7 | 1 |
| CVT25-10470 | 1.0 | T01 | Freeman T | 2025-10-20 08:45:41 | 2025-10-20 08:50:47 | 2025-10-20 14:53:18 | C | 13 | 4 | IB | 3 | 3 | 1 | 5 |   |
| CVT25-10471 | 1.0 | T01 | Freeman T | 2025-10-20 09:41:15 | 2025-10-20 09:46:29 | 2025-10-20 14:53:49 | C | 13 | 4 | OB | 1 | 5 | 5 | 7 |   |
| CVT25-10472 | 1.0 | T01 | Freeman T | 2025-10-20 09:39:32 | 2025-10-20 09:43:04 | 2025-10-20 14:55:57 | C | 13 | 4 | OB | 2 | 6 | 3 | 1 |   |
| CVT25-10474 | 1.0 | T01 | Freeman T | 2025-10-20 09:48:25 | 2025-10-20 09:52:48 | 2025-10-20 14:56:46 | C | 13 | 4 | OB | 1 | 4 | 4 | 4 | 1 |
| CVT25-10475 | 1.0 | T01 | Freeman T | 2025-10-20 07:55:58 | 2025-10-20 07:59:40 | 2025-10-20 14:57:00 | C | 13 | 4 | OB | 5 | 2 | 1 | 5 | 1 |
| CVT25-10476 | 1.0 | T01 | Freeman T | 2025-10-20 11:34:46 | 2025-10-20 11:38:42 | 2025-10-20 14:57:17 | C | 13 | 4 | OB | 1 | 5 | 1 | 4 |   |
| CVT25-10477 | 1.0 | T01 | Freeman T | 2025-10-20 11:35:44 | 2025-10-20 11:38:30 | 2025-10-20 14:59:17 | C | 13 | 4 | OB | 1 | 6 | 1 | 2 |   |
| CVT25-10478 | 1.0 | T01 | Freeman T | 2025-10-20 09:29:07 | 2025-10-20 09:33:24 | 2025-10-20 14:59:53 | C | 13 | 4 | OB | 2 | 6 | 5 | 3 |   |
| CVT25-10479 | 1.0 | T01 | Freeman T | 2025-10-20 10:47:39 | 2025-10-20 10:52:10 | 2025-10-20 15:02:51 | C | 13 | 4 | IB | 1 | 6 | 2 | 3 |   |
| CVT25-10480 | 1.0 | T01 | Freeman T | 2025-10-20 11:33:53 | 2025-10-20 11:38:41 | 2025-10-20 15:03:00 | C | 13 | 4 | OB | 3 | 6 | 2 | 5 | 1 |
| CVT25-10482 | 1.0 | T01 | Freeman T | 2025-10-20 10:37:44 | 2025-10-20 10:40:55 | 2025-10-20 15:03:05 | C | 13 | 4 | IB | 2 | 3 | 4 | 5 | 1 |
| CVT25-10483 | 1.0 | T01 | Freeman T | 2025-10-20 09:02:09 | 2025-10-20 09:05:47 | 2025-10-20 15:03:12 | C | 13 | 4 | IB | 1 | 5 | 3 | 7 |   |
| CVT25-10484 | 1.0 | T01 | Freeman T | 2025-10-20 09:10:37 | 2025-10-20 09:14:12 | 2025-10-20 15:04:16 | C | 13 | 4 | IB | 2 | 2 | 1 | 5 | 99 |

… (2,277 more rows and more columns in the original file)

## CVT\_SP-014\_expansion\_specification.docx

[Open the file](inputs/CVT_SP-014_expansion_specification.docx) · Word document, 37 KB

#### On-Board Survey Expansion Specification

Cienega Valley Transit, Service Planning. Document SP-014, revision 3, January 12, 2026. Applies to the fall 2025 and April 2026 weekday surveys.

##### 1. Purpose

Each usable survey record gets an expansion factor so that the records together stand for average weekday boardings in the boardings file.

##### 2. Usable records

A record is usable when the rider got at least through question 6 and the interview can be tied to a trip in the contractor's run log. The route, direction and scheduled start of that trip are used for expansion.

##### 3. Periods

Periods go by the scheduled start of the trip.

| **Period** | **Scheduled start** |
|------------|---------------------|
| Early AM   | Before 6:00         |
| AM Peak    | 6:00 to 8:59        |
| Midday     | 9:00 to 14:29       |
| PM Peak    | 14:30 to 17:59      |
| Evening    | 18:00 and later     |

##### 4. Expansion factor

Records are grouped into cells by route, direction and period. The factor for a cell is its average weekday boardings divided by its usable records.

##### 5. Small cells

A direction with fewer than 10 usable records in a period is combined with the opposite direction of the same route in the same period. If the two together still have fewer than 10, the period is combined, both directions, with the neighboring period of the same route that has fewer usable records. This is repeated until the cell has at least 10.

##### 6. Largest factor

No factor may be more than 3.0 times the average factor. The average factor is the weekday boardings on all surveyed routes divided by all usable records.

##### 7. Control totals

Expanded records must add up to the boardings file for each route, direction and period. Boardings are never moved from one route to another.

##### 8. Reporting

Route lines are percentages of boardings. The system line is percentages of one-way trips. A one-way trip is travel from one place to another, however many buses it takes. The table also gives the number of one-way trips on an average weekday.

Riders who did not answer an item are left out of the percentages for that item. Percentages and margins are shown to one decimal. Margins are at 90 percent confidence.

| **Measure**           | **Definition**                                                                                                                                                              |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Minority              | As defined in FTA Circular 4702.1B.                                                                                                                                         |
| Low-income            | Household income at or below 150 percent of the HHS poverty guideline for the household's size. Use the midpoint of the income band. The open top band is never low-income. |
| No vehicle            | No working vehicle available to the household.                                                                                                                              |
| Two or more CVT buses | The rider uses more than one CVT bus to make the one-way trip.                                                                                                              |

150 percent of the 2025 HHS poverty guidelines, 48 contiguous states:

| **Household size** | **1**    | **2**    | **3**    | **4**    | **5**    | **6**    | **7**    | **8**    |
|--------------------|----------|----------|----------|----------|----------|----------|----------|----------|
| Annual income      | \$23,475 | \$31,725 | \$39,975 | \$48,225 | \$56,475 | \$64,725 | \$72,975 | \$81,225 |

Add \$8,250 for each person above eight.

## CVT\_boardings\_fall2025.xlsx

[Open the file](inputs/CVT_boardings_fall2025.xlsx) · Excel workbook, 7 KB

**Sheet: Avg weekday boardings**

| Cienega Valley Transit - Average weekday boardings by route, direction and period |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Automatic passenger counters, October 6 - November 21, 2025. Report SP-APC-25-11, run December 4, 2025. |   |   |   |   |   |   |   |   |
| Route | Name | Dir | Early AM | AM Peak | Midday | PM Peak | Evening | Total |
| 2 | Irvington / Kino | IB | 51 | 253 | 266 | 107 | 52 | 729 |
| 2 | Irvington / Kino | OB | 21 | 118 | 237 | 242 | 73 | 691 |
| 2 | Irvington / Kino | Both | 72 | 371 | 503 | 349 | 125 | 1420 |
| 4 | Speedway | IB | 91 | 547 | 415 | 226 | 80 | 1359 |
| 4 | Speedway | OB | 36 | 239 | 390 | 604 | 152 | 1421 |
| 4 | Speedway | Both | 127 | 786 | 805 | 830 | 232 | 2780 |
| 6 | Alvernon | IB | 62 | 359 | 332 | 160 | 70 | 983 |
| 6 | Alvernon | OB | 31 | 172 | 322 | 415 | 127 | 1067 |
| 6 | Alvernon | Both | 93 | 531 | 654 | 575 | 197 | 2050 |
| 8 | South Sixth | IB | 91 | 423 | 347 | 212 | 85 | 1158 |
| 8 | South Sixth | OB | 35 | 187 | 381 | 486 | 113 | 1202 |
| 8 | South Sixth | Both | 126 | 610 | 728 | 698 | 198 | 2360 |
| 11 | Valencia | IB | 74 | 364 | 296 | 149 | 67 | 950 |
| 11 | Valencia | OB | 29 | 163 | 281 | 353 | 114 | 940 |
| 11 | Valencia | Both | 103 | 527 | 577 | 502 | 181 | 1890 |
| 14 | Silverbell | IB | 21 | 113 | 102 | 53 | 23 | 312 |
| 14 | Silverbell | OB | 9 | 50 | 87 | 119 | 33 | 298 |
| 14 | Silverbell | Both | 30 | 163 | 189 | 172 | 56 | 610 |
| 17 | Grant | IB | 52 | 294 | 252 | 170 | 53 | 821 |
| 17 | Grant | OB | 26 | 139 | 245 | 320 | 89 | 819 |
| 17 | Grant | Both | 78 | 433 | 497 | 490 | 142 | 1640 |
| 19 | Pantano | IB | 30 | 158 | 135 | 72 | 31 | 426 |
| 19 | Pantano | OB | 12 | 79 | 148 | 169 | 46 | 454 |
| 19 | Pantano | Both | 42 | 237 | 283 | 241 | 77 | 880 |
| 22 | Tanque Verde Shuttle | IB | 0 | 42 | 98 | 44 | 0 | 184 |
| 22 | Tanque Verde Shuttle | OB | 0 | 36 | 119 | 51 | 0 | 206 |
| 22 | Tanque Verde Shuttle | Both | 0 | 78 | 217 | 95 | 0 | 390 |
| 25 | Ajo Way | IB | 39 | 188 | 167 | 84 | 36 | 514 |
| 25 | Ajo Way | OB | 16 | 92 | 146 | 188 | 54 | 496 |
| 25 | Ajo Way | Both | 55 | 280 | 313 | 272 | 90 | 1010 |
| System |   |   | 726 | 4016 | 4766 | 4224 | 1298 | 15030 |
| Notes |   |   |   |   |   |   |   |   |
| 1. Average of weekdays with regular weekday service. November 11 (Saturday service) is not in the average. |   |   |   |   |   |   |   |   |
| 2. A boarding is counted in the period in which the trip was scheduled to leave its first timepoint. |   |   |   |   |   |   |   |   |
| 3. Branches 11A and 11B are reported together as Route 11. |   |   |   |   |   |   |   |   |
| 4. Route 22 is run by a contractor. Counts are from driver tally sheets, not counters. |   |   |   |   |   |   |   |   |

## field\_memo\_25-117.pdf

[Open the file](inputs/field_memo_25-117.pdf) · PDF, 3 KB

```
Rillito Field Research
Field memo, job 25-117
To: Ruben Nunez
From: Daniel Tanaka, field supervisor
Date: November 19, 2025
Subject: How the CVT fall weekday sample was drawn and worked
Drawing the sample
CVT gave us its weekday block list for the fall schedule. We cut each vehicle block at about 12:30 into
an AM half and a PM half. That gave 118 AM halves and 104 PM halves. We drew 23 AM halves and
24 PM halves at random, each list separately, and then gave each one a weekday between October 20
and November 14. Each half-block drawn is one assignment.
Some blocks change routes during the shift, so an assignment can cover two routes. The run log shows
the route of every trip.
Route 22 was not on the block list. The contractor runs it with cutaway vans and there is no room for a
surveyor.
Working an assignment
One surveyor stayed on the bus for the whole assignment and worked every trip. Riders were asked as
they boarded or once seated, including people who got on while the bus waited at the terminal before a
trip. Anyone who looked 16 or older could be asked on any boarding, whether or not they had done the
survey before. The run log was filled in on paper and typed up the same week. Its times come off the
bus clock.
What was done
AM
PM
Total
Assignments drawn
23
24
47
Assignments worked
23
23
46
One-way trips worked
184
184
368
Interviews started: about 2,270. Refusals: about 2,220. The run log has the count for each trip.
"Interviews" there means every interview started, finished or not.
Things that went differently
A-47 was cancelled when the bus was pulled from service. It was one of the two Route 14 assignments
drawn and there was no time to replace it. The other, A-02, was worked as planned.
A-38 and A-39 fell on Tuesday, November 11. They were worked as drawn. CVT ran the Saturday
schedule that day, so the trips in the log are the ones that actually ran.
On Route 4 outbound in the afternoon peak the buses were standing room only past the second stop.
The surveyors got few interviews there.
April will be drawn and worked the same way.
```

## route\_table\_fall2022.xlsx

[Open the file](inputs/route_table_fall2022.xlsx) · Excel workbook, 6 KB

**Sheet: Route table**

| Cienega Valley Transit - On-board survey, fall 2022 - Route table |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Weekday. Percent, with 90% margin of error (+/- points). |   |   |   |   |   |   |   |   |   |   |   |
| Route | Name | Usable records | Average weekday boardings | Minority % | +/- | Low-income % | +/- | No vehicle % | +/- | Two or more CVT buses % | +/- |
| 2 | Irvington / Kino | 171 | 1510 | 62.9 | 6.1 | 57 | 6.2 | 39 | 6.1 | 40.5 | 6.2 |
| 4 | Speedway | 248 | 3040 | 50.2 | 5.2 | 45.7 | 5.2 | 41.8 | 5.2 | 50 | 5.2 |
| 6 | Alvernon | 226 | 2190 | 52.7 | 5.5 | 52.4 | 5.5 | 42.4 | 5.4 | 44 | 5.4 |
| 8 | South Sixth | 219 | 2480 | 87.7 | 3.7 | 71.7 | 5 | 53.3 | 5.5 | 43.6 | 5.5 |
| 11 | Valencia | 203 | 1830 | 78.3 | 4.8 | 60.6 | 5.6 | 43.1 | 5.7 | 36.7 | 5.6 |
| 14 | Silverbell | 64 | 655 | 52.2 | 10.3 | 47.9 | 10.3 | 36.7 | 9.9 | 29.9 | 9.4 |
| 17 | Grant | 187 | 1755 | 47.5 | 6 | 44.4 | 6 | 39.6 | 5.9 | 45.1 | 6 |
| 19 | Pantano | 96 | 905 | 33.3 | 7.9 | 30.2 | 7.7 | 25.5 | 7.3 | 26.5 | 7.4 |
| 25 | Ajo Way | 138 | 985 | 78 | 5.8 | 62.1 | 6.8 | 44.1 | 7 | 36.1 | 6.7 |
| System | One-way trips: 11,960 | 1552 | 15350 | 59.7 | 2 | 52.1 | 2.1 | 40.2 | 2 | 28.3 | 1.9 |
| Route lines are percent of boardings. System line is percent of one-way trips. Route 22 was not surveyed. |   |   |   |   |   |   |   |   |   |   |   |

## run\_log\_fall2025.xlsx

[Open the file](inputs/run_log_fall2025.xlsx) · Excel workbook, 32 KB

**Sheet: Assignments**

| Assign | Date | Day | Half | Block | Surveyor | Trips | Status |
|---|---|---|---|---|---|---|---|
| A-01 | 2025-10-20 | Mon | AM | 16A | Freeman T | 8 | Done |
| A-02 | 2025-10-20 | Mon | PM | 48P | Castillo D | 8 | Done |
| A-03 | 2025-10-21 | Tue | AM | 44A | Whitfield P | 8 | Done |
| A-04 | 2025-10-21 | Tue | PM | 34P | Bell R | 8 | Done |
| A-05 | 2025-10-22 | Wed | AM | 59A | Whitfield P | 8 | Done |
| A-06 | 2025-10-22 | Wed | PM | 01P | Castillo D | 8 | Done |
| A-07 | 2025-10-22 | Wed | PM | 23P | Bell R | 8 | Done |
| A-08 | 2025-10-23 | Thu | AM | 40A | Castillo D | 8 | Done |
| A-09 | 2025-10-23 | Thu | PM | 59P | Freeman T | 8 | Done |
| A-10 | 2025-10-23 | Thu | PM | 08P | Bell R | 8 | Done |
| A-11 | 2025-10-24 | Fri | AM | 41A | Bell R | 8 | Done |
| A-12 | 2025-10-24 | Fri | PM | 16P | Freeman T | 8 | Done |
| A-13 | 2025-10-27 | Mon | AM | 05A | Whitfield P | 8 | Done |
| A-14 | 2025-10-27 | Mon | PM | 51P | Castillo D | 8 | Done |
| A-15 | 2025-10-28 | Tue | AM | 29A | Freeman T | 8 | Done |
| A-16 | 2025-10-28 | Tue | PM | 03P | Castillo D | 8 | Done |
| A-17 | 2025-10-29 | Wed | AM | 35A | Freeman T | 8 | Done |
| A-18 | 2025-10-29 | Wed | PM | 32P | Whitfield P | 8 | Done |
| A-19 | 2025-10-30 | Thu | AM | 40A | Castillo D | 8 | Done |
| A-20 | 2025-10-30 | Thu | AM | 51A | Bell R | 8 | Done |
| A-21 | 2025-10-30 | Thu | PM | 55P | Whitfield P | 8 | Done |
| A-22 | 2025-10-31 | Fri | AM | 43A | Whitfield P | 8 | Done |
| A-23 | 2025-10-31 | Fri | PM | 40P | Castillo D | 8 | Done |
| A-24 | 2025-11-03 | Mon | AM | 27A | Castillo D | 8 | Done |
| A-25 | 2025-11-03 | Mon | PM | 10P | Bell R | 8 | Done |
| A-26 | 2025-11-03 | Mon | PM | 21P | Whitfield P | 8 | Done |
| A-27 | 2025-11-04 | Tue | AM | 32A | Freeman T | 8 | Done |
| A-28 | 2025-11-04 | Tue | PM | 30P | Bell R | 8 | Done |
| A-29 | 2025-11-05 | Wed | AM | 19A | Bell R | 8 | Done |
| A-30 | 2025-11-05 | Wed | AM | 15A | Whitfield P | 8 | Done |
| A-31 | 2025-11-05 | Wed | PM | 19P | Freeman T | 8 | Done |
| A-32 | 2025-11-06 | Thu | AM | 49A | Freeman T | 8 | Done |
| A-33 | 2025-11-06 | Thu | PM | 48P | Castillo D | 8 | Done |
| A-34 | 2025-11-07 | Fri | AM | 49A | Whitfield P | 8 | Done |
| A-35 | 2025-11-07 | Fri | PM | 16P | Castillo D | 8 | Done |
| A-36 | 2025-11-10 | Mon | AM | 14A | Whitfield P | 8 | Done |
| A-37 | 2025-11-10 | Mon | PM | 57P | Bell R | 8 | Done |
| A-38 | 2025-11-11 | Tue | AM | 50A | Whitfield P | 8 | Done |
| A-39 | 2025-11-11 | Tue | PM | 55P | Freeman T | 8 | Done |
| A-40 | 2025-11-12 | Wed | AM | 03A | Bell R | 8 | Done |
| A-41 | 2025-11-12 | Wed | PM | 51P | Castillo D | 8 | Done |
| A-42 | 2025-11-13 | Thu | AM | 42A | Whitfield P | 8 | Done |
| A-43 | 2025-11-13 | Thu | PM | 34P | Freeman T | 8 | Done |
| A-44 | 2025-11-14 | Fri | AM | 10A | Bell R | 8 | Done |
| A-45 | 2025-11-14 | Fri | AM | 59A | Freeman T | 8 | Done |
| A-46 | 2025-11-14 | Fri | PM | 48P | Castillo D | 8 | Done |
| A-47 | 2025-11-13 | Thu | PM | 14P | Whitfield P | 0 | Cancelled 11/13, bus pulled from service. Route 14. Not replaced. |

**Sheet: Trips**

| Assign | Trip | Date | Block | Surveyor | Tablet | Route | Dir | Sched start | Actual start | Actual end | Boardings on trip | Interviews | Refused | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-01 | 1 | 2025-10-20 | 16A | Freeman T | T01 | 4 | IB | 05:55 | 05:57 | 06:38 | 25 | 2 | 2 |   |
| A-01 | 2 | 2025-10-20 | 16A | Freeman T | T01 | 4 | OB | 06:45 | 06:48 | 07:36 | 34 | 10 | 12 |   |
| A-01 | 3 | 2025-10-20 | 16A | Freeman T | T01 | 4 | IB | 07:40 | 07:44 | 08:24 | 75 | 9 | 13 |   |
| A-01 | 4 | 2025-10-20 | 16A | Freeman T | T01 | 4 | OB | 08:30 | 08:31 | 09:09 | 23 | 13 | 10 | Bus swapped at terminal |
| A-01 | 5 | 2025-10-20 | 16A | Freeman T | T01 | 4 | IB | 09:15 | 09:18 | 09:55 | 13 | 5 | 4 |   |
| A-01 | 6 | 2025-10-20 | 16A | Freeman T | T01 | 4 | OB | 10:00 | 10:05 | 10:48 | 24 | 9 | 7 |   |
| A-01 | 7 | 2025-10-20 | 16A | Freeman T | T01 | 4 | IB | 10:55 | 10:58 | 11:35 | 28 | 2 | 1 |   |
| A-01 | 8 | 2025-10-20 | 16A | Freeman T | T01 | 4 | OB | 11:45 | 11:49 | 12:38 | 27 | 3 | 4 |   |
| A-02 | 1 | 2025-10-20 | 48P | Castillo D | T05 | 14 | OB | 12:55 | 12:59 | 13:44 | 5 | 2 | 3 |   |
| A-02 | 2 | 2025-10-20 | 48P | Castillo D | T05 | 14 | IB | 13:55 | 13:55 | 14:32 | 8 | 0 | 1 |   |
| A-02 | 3 | 2025-10-20 | 48P | Castillo D | T05 | 14 | OB | 14:40 | 14:43 | 15:25 | 14 | 3 | 1 |   |
| A-02 | 4 | 2025-10-20 | 48P | Castillo D | T05 | 14 | IB | 15:30 | 15:35 | 16:12 | 13 | 6 | 5 |   |
| A-02 | 5 | 2025-10-20 | 48P | Castillo D | T05 | 14 | OB | 16:20 | 16:24 | 17:13 | 15 | 7 | 9 |   |
| A-02 | 6 | 2025-10-20 | 48P | Castillo D | T05 | 14 | IB | 17:25 | 17:27 | 18:09 | 7 | 2 | 2 |   |
| A-02 | 7 | 2025-10-20 | 48P | Castillo D | T05 | 14 | OB | 18:20 | 18:24 | 19:03 | 9 | 6 | 6 |   |
| A-02 | 8 | 2025-10-20 | 48P | Castillo D | T05 | 14 | IB | 19:10 | 19:14 | 20:02 | 5 | 1 | 3 |   |
| A-03 | 1 | 2025-10-21 | 44A | Whitfield P | T03 | 25 | IB | 05:15 | 05:19 | 05:56 | 16 | 1 | 3 |   |
| A-03 | 2 | 2025-10-21 | 44A | Whitfield P | T03 | 25 | OB | 06:05 | 06:10 | 06:55 | 12 | 6 | 10 |   |
| A-03 | 3 | 2025-10-21 | 44A | Whitfield P | T03 | 25 | IB | 07:05 | 07:08 | 07:47 | 30 | 12 | 11 |   |
| A-03 | 4 | 2025-10-21 | 44A | Whitfield P | T03 | 25 | OB | 07:55 | 07:58 | 08:35 | 14 | 7 | 4 |   |
| A-03 | 5 | 2025-10-21 | 44A | Whitfield P | T03 | 6 | IB | 08:45 | 08:46 | 09:31 | 55 | 6 | 8 |   |
| A-03 | 6 | 2025-10-21 | 44A | Whitfield P | T03 | 6 | OB | 09:40 | 09:44 | 10:23 | 34 | 8 | 7 |   |
| A-03 | 7 | 2025-10-21 | 44A | Whitfield P | T03 | 6 | IB | 10:30 | 10:34 | 11:21 | 24 | 10 | 10 |   |
| A-03 | 8 | 2025-10-21 | 44A | Whitfield P | T03 | 6 | OB | 11:30 | 11:30 | 12:13 | 19 | 8 | 7 |   |
| A-04 | 1 | 2025-10-21 | 34P | Bell R | T04 | 2 | IB | 13:05 | 13:09 | 13:47 | 17 | 7 | 8 |   |
| A-04 | 2 | 2025-10-21 | 34P | Bell R | T04 | 2 | OB | 13:55 | 13:55 | 14:33 | 11 | 4 | 12 | Detour at Broadway |
| A-04 | 3 | 2025-10-21 | 34P | Bell R | T04 | 2 | IB | 14:40 | 14:45 | 15:30 | 13 | 9 | 4 |   |
| A-04 | 4 | 2025-10-21 | 34P | Bell R | T04 | 2 | OB | 15:35 | 15:35 | 16:22 | 29 | 5 | 6 | Detour at Broadway |
| A-04 | 5 | 2025-10-21 | 34P | Bell R | T04 | 19 | IB | 16:30 | 16:30 | 17:09 | 11 | 6 | 5 |   |
| A-04 | 6 | 2025-10-21 | 34P | Bell R | T04 | 19 | OB | 17:20 | 17:24 | 18:10 | 17 | 10 | 7 |   |
| A-04 | 7 | 2025-10-21 | 34P | Bell R | T04 | 19 | IB | 18:20 | 18:24 | 19:12 | 6 | 2 | 3 |   |
| A-04 | 8 | 2025-10-21 | 34P | Bell R | T04 | 19 | OB | 19:20 | 19:20 | 20:08 | 11 | 6 | 3 |   |
| A-05 | 1 | 2025-10-22 | 59A | Whitfield P | T03 | 11B | IB | 06:00 | 06:02 | 06:39 | 42 | 5 | 4 |   |
| A-05 | 2 | 2025-10-22 | 59A | Whitfield P | T03 | 11A | OB | 06:45 | 06:47 | 07:35 | 19 | 10 | 7 |   |
| A-05 | 3 | 2025-10-22 | 59A | Whitfield P | T03 | 11B | IB | 07:45 | 07:45 | 08:30 | 27 | 11 | 7 |   |
| A-05 | 4 | 2025-10-22 | 59A | Whitfield P | T03 | 11A | OB | 08:40 | 08:44 | 09:24 | 23 | 10 | 12 |   |
| A-05 | 5 | 2025-10-22 | 59A | Whitfield P | T03 | 11B | IB | 09:35 | 09:38 | 10:27 | 17 | 9 | 11 |   |
| A-05 | 6 | 2025-10-22 | 59A | Whitfield P | T03 | 11A | OB | 10:40 | 10:42 | 11:28 | 22 | 3 | 5 |   |
| A-05 | 7 | 2025-10-22 | 59A | Whitfield P | T03 | 11B | IB | 11:35 | 11:37 | 12:24 | 21 | 4 | 5 |   |
| A-05 | 8 | 2025-10-22 | 59A | Whitfield P | T03 | 11A | OB | 12:35 | 12:36 | 13:20 | 22 | 9 | 12 |   |
| A-06 | 1 | 2025-10-22 | 01P | Castillo D | T05 | 6 | IB | 13:05 | 13:05 | 13:54 | 25 | 4 | 1 |   |
| A-06 | 2 | 2025-10-22 | 01P | Castillo D | T05 | 6 | OB | 14:00 | 14:04 | 14:47 | 35 | 9 | 17 |   |
| A-06 | 3 | 2025-10-22 | 01P | Castillo D | T05 | 6 | IB | 14:55 | 15:00 | 15:49 | 17 | 2 | 3 |   |
| A-06 | 4 | 2025-10-22 | 01P | Castillo D | T05 | 6 | OB | 15:55 | 15:55 | 16:35 | 46 | 3 | 3 |   |
| A-06 | 5 | 2025-10-22 | 01P | Castillo D | T05 | 6 | IB | 16:40 | 16:42 | 17:19 | 15 | 7 | 4 |   |
| A-06 | 6 | 2025-10-22 | 01P | Castillo D | T05 | 6 | OB | 17:25 | 17:25 | 18:14 | 38 | 3 | 2 |   |
| A-06 | 7 | 2025-10-22 | 01P | Castillo D | T05 | 6 | IB | 18:20 | 18:20 | 18:58 | 11 | 8 | 2 |   |
| A-06 | 8 | 2025-10-22 | 01P | Castillo D | T05 | 6 | OB | 19:05 | 19:07 | 19:52 | 20 | 6 | 5 |   |
| A-07 | 1 | 2025-10-22 | 23P | Bell R | T04 | 19 | OB | 13:05 | 13:09 | 13:52 | 12 | 5 | 5 |   |
| A-07 | 2 | 2025-10-22 | 23P | Bell R | T04 | 19 | IB | 14:00 | 14:02 | 14:40 | 15 | 10 | 4 |   |
| A-07 | 3 | 2025-10-22 | 23P | Bell R | T04 | 19 | OB | 14:45 | 14:45 | 15:27 | 18 | 9 | 10 |   |
| A-07 | 4 | 2025-10-22 | 23P | Bell R | T04 | 19 | IB | 15:35 | 15:37 | 16:13 | 16 | 10 | 6 |   |
| A-07 | 5 | 2025-10-22 | 23P | Bell R | T04 | 19 | OB | 16:20 | 16:25 | 17:07 | 22 | 4 | 4 |   |
| A-07 | 6 | 2025-10-22 | 23P | Bell R | T04 | 19 | IB | 17:15 | 17:18 | 17:54 | 8 | 5 | 4 |   |
| A-07 | 7 | 2025-10-22 | 23P | Bell R | T04 | 19 | OB | 18:00 | 18:03 | 18:39 | 9 | 3 | 5 | AC out |
| A-07 | 8 | 2025-10-22 | 23P | Bell R | T04 | 19 | IB | 18:50 | 18:55 | 19:40 | 9 | 3 | 4 |   |
| A-08 | 1 | 2025-10-23 | 40A | Castillo D | T05 | 6 | IB | 06:05 | 06:06 | 06:44 | 41 | 7 | 6 |   |
| A-08 | 2 | 2025-10-23 | 40A | Castillo D | T05 | 6 | OB | 06:50 | 06:55 | 07:42 | 16 | 8 | 5 |   |
| A-08 | 3 | 2025-10-23 | 40A | Castillo D | T05 | 6 | IB | 07:50 | 07:51 | 08:30 | 24 | 7 | 1 |   |

… (309 more rows in the original file)
