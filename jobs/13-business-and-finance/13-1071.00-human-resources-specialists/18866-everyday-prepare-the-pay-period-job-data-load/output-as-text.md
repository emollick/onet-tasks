# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PP2615\_HCM\_load.xlsx

[Open the file](output/PP2615_HCM_load.xlsx) · Excel workbook, 33 KB

**Sheet: LAYOUT**

| SHEET | FIELD | FORMAT | REQUIRED | CONTENT |
|---|---|---|---|---|
| JOB\_ACTION | LINE | Number | Y | 1, 2, 3 … in load order |
| JOB\_ACTION | SOURCE\_REF | Text | Y | PAF number or ATS candidate ID the row comes from |
| JOB\_ACTION | EMPLID | Text 7 | Y | Keep leading zeros. NEW for a first-time hire; the system assigns the ID |
| JOB\_ACTION | EMPL\_RCD | Number | Y | 0 |
| JOB\_ACTION | NAME | Text | Y | Last, First |
| JOB\_ACTION | EFFDT | Date | Y | mm/dd/yyyy |
| JOB\_ACTION | EFFSEQ | Number | Y | 0, unless the person already has a row on that date |
| JOB\_ACTION | ACTION | Text 3 | Y | Action-reason table |
| JOB\_ACTION | ACTION\_REASON | Text 3 | Y | Action-reason table |
| JOB\_ACTION | HR\_STATUS | Text 1 | Y | A or I |
| JOB\_ACTION | EMPL\_STATUS | Text 1 | Y | A, L, P, T or R |
| JOB\_ACTION | DEPTID | Text 6 | Y | Departments table |
| JOB\_ACTION | LOCATION | Text 3 | Y | From the department |
| JOB\_ACTION | TAX\_LOC | Text 6 | Y | From the location |
| JOB\_ACTION | JOBCODE | Text 6 | Y | Job codes table |
| JOB\_ACTION | GRADE | Text 3 | Y | From the job code |
| JOB\_ACTION | FLSA | Text 1 | Y | From the job code |
| JOB\_ACTION | SUPERVISOR\_ID | Text 7 | Y | EMPLID of the supervisor, leading zeros |
| JOB\_ACTION | REG\_TEMP | Text 1 | Y | R or T |
| JOB\_ACTION | FULL\_PART\_TIME | Text 1 | Y | F or P |
| JOB\_ACTION | STD\_HOURS | Number | Y | Weekly hours |
| JOB\_ACTION | FTE | Number 0.00 | Y | STD\_HOURS / 40 |
| JOB\_ACTION | COMP\_FREQ | Text 1 | Y | H or A, from the job code |
| JOB\_ACTION | COMPRATE | Number | Y | Base rate only, no differentials. Hourly to the cent, annual to the dollar |
| JOB\_ACTION | BILING\_CD | Text 3 | N | BSP or blank |
| JOB\_ACTION | SHIFT\_CD | Text 1 | Y | 1, 2 or 3 |
| JOB\_ACTION | BEN\_PROGRAM | Text 3 | Y | FTB, PTB or NOB |
| JOB\_ACTION | SERVICE\_DT | Date | Y | mm/dd/yyyy |
| JOB\_ACTION | LAST\_DATE\_WORKED | Date | Leave and separation rows | mm/dd/yyyy |
| JOB\_ACTION | EXPECTED\_RETURN\_DT | Date | Leave rows | mm/dd/yyyy |
| JOB\_ACTION | REHIRE\_ELIG | Text 1 | Separation rows | Y or N |
| JOB\_ACTION | RETRO\_FLAG | Text 1 | Y | Y or N |
| PERSON | SOURCE\_REF | Text | Y | ATS candidate ID |
| PERSON | EMPLID | Text 7 | Y | NEW, or the existing ID for a rehire |
| PERSON | LAST\_NAME | Text | Y | Proper case |
| PERSON | FIRST\_NAME | Text | Y | Proper case |
| PERSON | MIDDLE\_NAME | Text | N |   |
| PERSON | FORMER\_NAME | Text | N | Last, First, where the surname on the old record differs |
| PERSON | BIRTHDATE | Date | Y | mm/dd/yyyy |
| PERSON | SSN\_LAST4 | Text 4 | Y | Keep leading zeros |
| PERSON | ADDRESS1 | Text | Y | Proper case |
| PERSON | ADDRESS2 | Text | N |   |
| PERSON | CITY | Text | Y |   |
| PERSON | STATE | Text 2 | Y |   |
| PERSON | POSTAL | Text 5 | Y |   |
| PERSON | PHONE | Text 12 | Y | 999-999-9999 |
| PERSON | I9\_SEC2\_DT | Date | Y | mm/dd/yyyy |
| NOT\_LOADED | SOURCE\_REF | Text | Y | PAF number or ATS candidate ID |
| NOT\_LOADED | EMPLID | Text 7 | PAFs | Leading zeros |
| NOT\_LOADED | NAME | Text | Y | Last, First |
| NOT\_LOADED | ACTION\_REQUESTED | Text | Y | As on the form or ATS record |
| NOT\_LOADED | REQUESTED\_DATE | Date | Y | Effective date, last day worked or scheduled start, as on the source |
| NOT\_LOADED | HOLD\_CODE | Text 3 | Y | APR approval missing; DUP duplicate; NSH no-show |
| NOT\_LOADED | NEEDED\_TO\_RELEASE | Text | Y | One line: what is missing and from whom, or why it is closed |
| NOT\_LOADED | RETURN\_TO | Text | Y | Submitter of the PAF, or recruiter |

**Sheet: PERSON**

| SOURCE\_REF | EMPLID | LAST\_NAME | FIRST\_NAME | MIDDLE\_NAME | FORMER\_NAME | BIRTHDATE | SSN\_LAST4 | ADDRESS1 | ADDRESS2 | CITY | STATE | POSTAL | PHONE | I9\_SEC2\_DT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-118265 | NEW | Uribe | Hector |   |   | 1987-01-21 | 5568 | 14433 Desierto Bueno Ave |   | Horizon City | TX | 79928 | 915-555-0171 | 2026-07-08 |
| C-118345 | NEW | Carbajal | Lizbeth | A |   | 2003-04-18 | 7305 | 11208 Vista Lago Pl | Apt 214 | El Paso | TX | 79936 | 915-555-0142 | 2026-07-06 |
| C-118347 | NEW | Hollis | Tessa | R |   | 2004-07-25 | 2650 | 805 Farney Ln |   | Las Cruces | NM | 88005 | 575-555-0198 | 2026-07-14 |
| C-118866 | NEW | Becenti | Kendra | L |   | 2002-10-11 | 4076 | 1550 Missouri Ave | Apt 33 | Las Cruces | NM | 88001 | 575-555-0151 | 2026-07-13 |
| C-118944 | NEW | Escajeda | Ivonne |   |   | 1998-11-02 | 2291 | 748 Lomaland Dr |   | El Paso | TX | 79907 | 915-555-0117 | 2026-07-07 |
| C-118957 | 0061346 | Ortega | Maribel | S | Valles, Maribel | 1991-08-27 | 4417 | 3316 Tierra Humeda Dr |   | El Paso | TX | 79938 | 915-555-0163 | 2026-07-06 |
| C-119130 | NEW | Zubiate | Noemi | R |   | 1995-06-06 | 1849 | 9841 Montwood Dr | Apt 1102 | El Paso | TX | 79925 | 915-555-0129 | 2026-07-07 |
| C-119135 | NEW | Whitfield | Marcus | T |   | 1982-08-19 | 9470 | 3721 Hueco Valley Dr | Apt 905 | El Paso | TX | 79938 | 915-555-0102 | 2026-07-14 |
| C-119307 | 0063273 | Saucedo | Edgar | D |   | 2001-12-09 | 0836 | 620 McNutt Rd |   | Sunland Park | NM | 88063 | 575-555-0133 | 2026-07-13 |
| C-119600 | NEW | Gallardo | Anthony |   |   | 1999-03-03 | 8812 | 4310 Northrise Dr |   | Las Cruces | NM | 88011 | 575-555-0124 | 2026-07-15 |
| C-119765 | NEW | Raman | Priya |   |   | 1994-02-26 | 6027 | 6208 Los Robles Dr |   | El Paso | TX | 79912 | 915-555-0155 | 2026-07-07 |
| C-119787 | NEW | Tarin | Dulce | M |   | 2000-09-14 | 3827 | 1127 Pendale Rd | Apt 8 | El Paso | TX | 79907 | 915-555-0136 | 2026-07-06 |
| C-119825 | NEW | Natividad | Rodrigo |   |   | 2005-02-09 | 6150 | 209 Coronado Cir |   | Horizon City | TX | 79928 | 915-555-0188 | 2026-07-09 |
| C-119860 | NEW | Zamarripa | Viviana |   |   | 1990-05-08 | 3391 | 2204 Desert Dr |   | Las Cruces | NM | 88001 | 575-555-0147 | 2026-07-16 |

**Sheet: JOB\_ACTION**

| LINE | SOURCE\_REF | EMPLID | EMPL\_RCD | NAME | EFFDT | EFFSEQ | ACTION | ACTION\_REASON | HR\_STATUS | EMPL\_STATUS | DEPTID | LOCATION | TAX\_LOC | JOBCODE | GRADE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PAF-26-01239 | 0073657 | 0 | Quezada, Oscar | 2026-07-03 | 0 | TER | EOT | I | T | 410900 | WTX | TXEPSO | CS1090 | N10 |
| 2 | PAF-26-01215 | 0071028 | 0 | Aguilar, Keisha | 2026-07-05 | 0 | XFR | BUS | A | A | 410310 | EPZ | TXEPSO | CS1010 | N10 |
| 3 | PAF-26-01226 | 0071716 | 0 | Jaquez, Stephanie | 2026-07-05 | 0 | DTA | HRS | A | A | 410900 | WTX | TXEPSO | CS1010 | N10 |
| 4 | PAF-26-01206 | 0072483 | 0 | Reyes, Javier | 2026-07-05 | 1 | PRO | PRO | A | A | 410310 | EPZ | TXEPSO | CS1020 | N11 |
| 5 | PAF-26-01214 | 0072929 | 0 | Bustamante, Elizabeth | 2026-07-05 | 0 | DTA | CNV | A | A | 410310 | EPZ | TXEPSO | CS1010 | N10 |
| 6 | PAF-26-01217 | 0053329 | 0 | Sanchez, Felipe | 2026-07-06 | 0 | PLA | PAR | A | P | 420100 | EPG | TXEPSO | QA1010 | N13 |
| 7 | PAF-26-01184 | 0059855 | 0 | Luna, Jessica | 2026-07-06 | 0 | RFL | RFL | A | A | 410210 | EPG | TXEPSO | CS1020 | N11 |
| 8 | C-118957 | 0061346 | 0 | Ortega, Maribel | 2026-07-06 | 0 | REH | REH | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 9 | C-118265 | NEW | 0 | Uribe, Hector | 2026-07-06 | 0 | HIR | HIR | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 10 | C-118345 | NEW | 0 | Carbajal, Lizbeth | 2026-07-06 | 0 | HIR | HIR | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 11 | C-118944 | NEW | 0 | Escajeda, Ivonne | 2026-07-06 | 0 | HIR | HIR | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 12 | C-119130 | NEW | 0 | Zubiate, Noemi | 2026-07-06 | 0 | HIR | HIR | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 13 | C-119765 | NEW | 0 | Raman, Priya | 2026-07-06 | 0 | HIR | HIR | A | A | 420200 | EPG | TXEPSO | WF1010 | N14 |
| 14 | C-119787 | NEW | 0 | Tarin, Dulce | 2026-07-06 | 0 | HIR | HIR | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 15 | C-119825 | NEW | 0 | Natividad, Rodrigo | 2026-07-07 | 0 | HIR | HIR | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 16 | PAF-26-01233 | 0059474 | 0 | Limon, Rocio | 2026-07-08 | 0 | LOA | FML | A | L | 410210 | EPG | TXEPSO | CS1020 | N11 |
| 17 | PAF-26-01303 | 0073293 | 0 | Chavez, Valeria | 2026-07-09 | 0 | TER | ABN | I | T | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 18 | PAF-26-01237 | 0072808 | 0 | Hinojos, Keisha | 2026-07-10 | 0 | TER | SCH | I | T | 410410 | LCR | NMLASC | CS1010 | N10 |
| 19 | PAF-26-01193 | 0063518 | 0 | Thompson, Tomas | 2026-07-11 | 0 | TER | OTE | I | T | 410210 | EPG | TXEPSO | CS1020 | N11 |
| 20 | PAF-26-01271 | 0061085 | 0 | Leyva, Yvette | 2026-07-13 | 0 | RFL | RFL | A | A | 410420 | LCR | NMLASC | CS1020 | N11 |
| 21 | PAF-26-01248 | 0062701 | 0 | Velasquez, Efrain | 2026-07-13 | 0 | LOA | MIL | A | L | 410310 | EPZ | TXEPSO | CS1020 | N11 |
| 22 | C-119307 | 0063273 | 0 | Saucedo, Edgar | 2026-07-13 | 0 | REH | REH | A | A | 410410 | LCR | NMLASC | CS1010 | N10 |
| 23 | PAF-26-01342 | 0069232 | 0 | Ledesma, Hugo | 2026-07-13 | 0 | TER | FRL | I | T | 410330 | EPN | TXEPSO | CS1010 | N10 |
| 24 | C-118347 | NEW | 0 | Hollis, Tessa | 2026-07-13 | 0 | HIR | HIR | A | A | 410410 | LCR | NMLASC | CS1010 | N10 |
| 25 | C-118866 | NEW | 0 | Becenti, Kendra | 2026-07-13 | 0 | HIR | HIR | A | A | 410410 | LCR | NMLASC | CS1010 | N10 |
| 26 | C-119135 | NEW | 0 | Whitfield, Marcus | 2026-07-13 | 0 | HIR | HIR | A | A | 410330 | EPN | TXEPSO | CS3010 | E20 |
| 27 | C-119600 | NEW | 0 | Gallardo, Anthony | 2026-07-13 | 0 | HIR | HIR | A | A | 410410 | LCR | NMLASC | CS1010 | N10 |
| 28 | C-119860 | NEW | 0 | Zamarripa, Viviana | 2026-07-13 | 0 | HIR | HIR | A | A | 410410 | LCR | NMLASC | CS1010 | N10 |
| 29 | PAF-26-01294 | 0067056 | 0 | Chacon, Roberto | 2026-07-14 | 0 | RFL | RFL | A | A | 410220 | EPG | TXEPSO | CS1020 | N11 |
| 30 | PAF-26-01287 | 0071342 | 0 | Villalobos, Carlos | 2026-07-15 | 0 | TER | ATT | I | T | 410310 | EPZ | TXEPSO | CS1010 | N10 |
| 31 | PAF-26-01256 | 0013775 | 0 | Garcia, Andres | 2026-07-18 | 0 | RET | RET | I | R | 410420 | LCR | NMLASC | CS1030 | N12 |
| 32 | PAF-26-01199 | 0048367 | 0 | Villalobos, Janet | 2026-07-18 | 0 | TER | OTE | I | T | 410210 | EPG | TXEPSO | CS2010 | N14 |
| 33 | PAF-26-01199 | 0059474 | 0 | Limon, Rocio | 2026-07-18 | 0 | DTA | SUP | A | L | 410210 | EPG | TXEPSO | CS1020 | N11 |
| 34 | PAF-26-01199 | 0068757 | 0 | Ochoa, Teresa | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1020 | N11 |
| 35 | PAF-26-01199 | 0070099 | 0 | Flores, Rosa | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1010 | N10 |
| 36 | PAF-26-01199 | 0070591 | 0 | Diaz, Amanda | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1010 | N10 |
| 37 | PAF-26-01199 | 0070874 | 0 | Benavidez, Tanya | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1010 | N10 |
| 38 | PAF-26-01199 | 0072649 | 0 | Ponce, Alma | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1010 | N10 |
| 39 | PAF-26-01199 | 0072926 | 0 | Solis, Laura | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1010 | N10 |
| 40 | PAF-26-01199 | 0073079 | 0 | Zubia, Salvador | 2026-07-18 | 0 | DTA | SUP | A | A | 410210 | EPG | TXEPSO | CS1010 | N10 |
| 41 | PAF-26-01312 | 0043370 | 0 | Enriquez, Joshua | 2026-07-19 | 0 | PRO | PRO | A | A | 410225 | EPZ | TXEPSO | CS3010 | E20 |
| 42 | PAF-26-01312 | 0050235 | 0 | Delgado, Darnell | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1030 | N12 |
| 43 | PAF-26-01321 | 0054248 | 0 | Lucero, Brandon | 2026-07-19 | 0 | PRO | PRO | A | A | 410225 | EPZ | TXEPSO | CS2010 | N14 |
| 44 | PAF-26-01279 | 0057512 | 0 | Ruiz, Karina | 2026-07-19 | 0 | XFR | EMP | A | A | 420100 | EPG | TXEPSO | CS1030 | N12 |
| 45 | PAF-26-01279 | 0057512 | 0 | Ruiz, Karina | 2026-07-19 | 1 | PRO | PRO | A | A | 420100 | EPG | TXEPSO | QA1010 | N13 |
| 46 | PAF-26-01312 | 0058604 | 0 | Orozco, Xavier | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1020 | N11 |
| 47 | PAF-26-01293 | 0059855 | 0 | Luna, Jessica | 2026-07-19 | 0 | DTA | HRS | A | A | 410210 | EPG | TXEPSO | CS1020 | N11 |
| 48 | PAF-26-01312 | 0060461 | 0 | Gandara, Elena | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1030 | N12 |
| 49 | PAF-26-01330 | 0064712 | 0 | Anderson, Janet | 2026-07-19 | 0 | XFR | BUS | A | A | 410330 | EPN | TXEPSO | CS1020 | N11 |
| 50 | PAF-26-01264 | 0065034 | 0 | Quintana, Ricardo | 2026-07-19 | 0 | XFR | EMP | A | A | 410420 | LCR | NMLASC | CS1020 | N11 |
| 51 | PAF-26-01312 | 0065455 | 0 | Castañeda, Valeria | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1020 | N11 |
| 52 | PAF-26-01312 | 0065712 | 0 | Garza, Miguel | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1020 | N11 |
| 53 | PAF-26-01246 | 0065836 | 0 | Espinoza, Alfredo | 2026-07-19 | 0 | XFR | EMP | A | A | 410900 | WTX | TXEPSO | CS1020 | N11 |
| 54 | PAF-26-01312 | 0070945 | 0 | Anaya, Susana | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 55 | PAF-26-01261 | 0071556 | 0 | Salas, Benjamin | 2026-07-19 | 0 | PRO | PRO | A | A | 410220 | EPG | TXEPSO | CS1020 | N11 |
| 56 | PAF-26-01312 | 0072054 | 0 | Prieto, Vanessa | 2026-07-19 | 0 | DTA | SUP | A | A | 410225 | EPZ | TXEPSO | CS1010 | N10 |
| 57 | PAF-26-01327 | 0073089 | 0 | Lujan, Diana | 2026-07-19 | 0 | PAY | DIF | A | A | 410330 | EPN | TXEPSO | CS1010 | N10 |
| 58 | PAF-26-01334 | 0052383 | 0 | Rosales, Andre | 2026-07-20 | 0 | LOA | PER | A | L | 410410 | LCR | NMLASC | CS1030 | N12 |
| 59 | PAF-26-01217 | 0053329 | 0 | Sanchez, Felipe | 2026-08-03 | 0 | LOA | FML | A | L | 420100 | EPG | TXEPSO | QA1010 | N13 |

… (31 more rows and more columns in the original file)

**Sheet: NOT\_LOADED**

| SOURCE\_REF | EMPLID | NAME | ACTION\_REQUESTED | REQUESTED\_DATE | HOLD\_CODE | NEEDED\_TO\_RELEASE | RETURN\_TO |
|---|---|---|---|---|---|---|---|
| PAF-26-01335 | 0073293 | Chavez, Valeria | Separation – job abandonment | 2026-07-08 | DUP | Closed, nothing needed: same separation as PAF-26-01303 (received first, 07/14/2026), which is loaded. | Hector Pierce |
| PAF-26-01344 | 0060053 | Montoya, Susana | Promotion – CS1020 Customer Service Rep II to CS2010 Team Lead | 2026-07-19 | APR | Compensation approval (Kathryn Green) missing; required because the increase is 16.0%, over 10%. | Nathan Ibarra |
| PAF-26-01348 | 0066189 | Nevarez, Darnell | Transfer – employee request, 410420 to 410410 | 2026-07-19 | APR | Receiving manager approval missing: Alma Tarango, 410410 State Benefits Hotline. | Olivia Silva |
| C-119571 |   | Lerma, Ismael | New hire – CS1010 Customer Service Rep I, 410410, class LCR-0713 | 2026-07-13 | NSH | Closed, no-show: absent 07/13 and 07/14, no answer to 2 calls, dropped from class 07/14. | J. Pruitt |
| C-119706 |   | Saldaña, Brayan | New hire – CS1010 Customer Service Rep I, 410225, class ZAR-0706 | 2026-07-06 | NSH | Closed, no-show: absent 07/06 and 07/07, no answer to 2 calls, dropped from class 07/07. | B. Tovar |

**Sheet: BATCH\_CONTROL**

| Batch control |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pay period | PP2615 (07/05/2026 – 07/18/2026) |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |
| Date prepared | 2026-07-20 |   |   |   |   |   |
| 1. Source documents | PAFs | ATS starters | Total |   |   |   |
| Received | 31 | 16 | 47 |   |   |   |
| Loaded | 28 | 14 | 42 |   |   |   |
| Not loaded – APR | 2 | 0 | 2 |   |   |   |
| Not loaded – DUP | 1 | 0 | 1 |   |   |   |
| Not loaded – NSH | 0 | 2 | 2 |   |   |   |
| 2. JOB\_ACTION rows by ACTION | Rows |   |   |   |   |   |
| HIR | 12 |   |   |   |   |   |
| REH | 2 |   |   |   |   |   |
| PRO | 5 |   |   |   |   |   |
| XFR | 5 |   |   |   |   |   |
| PAY | 1 |   |   |   |   |   |
| DTA | 18 |   |   |   |   |   |
| LOA | 4 |   |   |   |   |   |
| PLA | 1 |   |   |   |   |   |
| RFL | 3 |   |   |   |   |   |
| TER | 7 |   |   |   |   |   |
| RET | 1 |   |   |   |   |   |
| Total rows | 59 |   |   |   |   |   |
| 3. JOB\_ACTION totals | Value |   |   |   |   |   |
| Sum of STD\_HOURS, all rows | 2312 |   |   |   |   |   |
| Sum of COMPRATE, COMP\_FREQ H | 964.56 |   |   |   |   |   |
| Sum of COMPRATE, COMP\_FREQ A | 111925 |   |   |   |   |   |
| Rows with RETRO\_FLAG Y | 1 |   |   |   |   |   |
| 4. Active headcount by department | Opening (extract) | Hires and rehires | Transfers in | Transfers out | Separations | Closing |
| 410210 | 42 | 0 | 0 | 1 | 2 | 39 |
| 410220 | 45 | 0 | 0 | 1 | 0 | 44 |
| 410225 | 44 | 7 | 0 | 1 | 1 | 49 |
| 410310 | 47 | 0 | 1 | 1 | 1 | 46 |
| 410330 | 44 | 1 | 1 | 1 | 1 | 44 |
| 410410 | 33 | 5 | 0 | 0 | 1 | 37 |
| 410420 | 32 | 0 | 1 | 0 | 1 | 32 |
| 410900 | 32 | 0 | 1 | 0 | 1 | 32 |
| 420100 | 15 | 0 | 1 | 0 | 0 | 16 |
| 420200 | 10 | 1 | 0 | 0 | 0 | 11 |
| 430100 | 11 | 0 | 0 | 0 | 0 | 11 |
| Total | 355 | 14 | 5 | 5 | 8 | 361 |
| Opening and closing count HR\_STATUS A, including people on leave. Closing is the count once every row in the batch has taken effect. |   |   |   |   |   |   |
