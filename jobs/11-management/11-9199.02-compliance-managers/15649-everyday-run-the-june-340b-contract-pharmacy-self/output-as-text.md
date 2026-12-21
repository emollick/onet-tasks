# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 340B\_SelfAudit\_Workbook\_2026-06.xlsx

[Open the file](output/340B_SelfAudit_Workbook_2026-06.xlsx) · Excel workbook, 31 KB

**Sheet: 1 Summary**

| 340B Contract Pharmacy Self-Audit |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Eastern Branch Health Centers  \|  340B ID CH031875  \|  Procedure PH-340B-07 |   |   |   |   |   |   |
| Audit month | June 2026 |   |   |   |   |   |
| Prepared by | Adaeze Martinez, 340B Compliance Manager |   |   |   |   |   |
| Date completed | 2026-07-07 |   |   |   |   |   |
| Claims in population | 2913 |   |   |   |   |   |
| Claims tested | 80 |   |   |   |   |   |
| Claims with no finding | 72 |   |   |   |   |   |
| Claims with a finding | 8 |   |   |   |   |   |
| Claim error rate | 0.1 |   |   |   |   |   |
| Overall rating (sec. 7) | Not effective |   |   |   |   |   |
| Price difference on replenished claims | 5126.45 |   |   |   |   |   |
| Results by control |   |   |   |   |   |   |
| Attribute | Control it tests | Tested | Failed | Failure rate | Control status (sec. 7) | Cause of failures |
| A  Patient | Encounter match | 80 | 0 | 0 | Working | No failures. |
| B  Site | Location table | 80 | 3 | 0.0375 | Not working | Fort Lincoln was loaded with a 05/04/2026 start date from our own IT feed. OPAIS registration starts 07/01/2026. (3 claims) |
| C  Prescriber | Provider file / referral capture | 80 | 2 | 0.025 | Not working | Larchmont: provider file not refreshed since 04/02/2026 (1 claim, repeat of May).<br>Eastern Branch: Pharmacy approved a referral claim with no consult note (1 claim, repeat of May). |
| D  Prescription record | Claim to EHR order | 79 | 0 | 0 | Working | No failures. One claim is N/A because there is no consult note to test against. |
| E  Payer | Medicaid exclusion table | 80 | 2 | 0.025 | Not working | Exclusion table is the March version and lacks a Medicaid plan's new payer ID from 06/01/2026 (1 claim).<br>Secondary payers are not screened at all (1 claim). |
| F  Pharmacy | Contract pharmacy table | 80 | 0 | 0 | Working | No failures. |
| G  Accumulation | Unit crosswalk / reversals | 80 | 1 | 0.0125 | Not working | Larchmont's 06/12/2026 change to the Trulicity 1.5 mg conversion doubles the units. (1 claim) |
| Conclusion |   |   |   |   |   |   |
| Larchmont's controls are not effective for June. 8 of the 80 claims tested (10%) had a finding, against 3.75% in May. Above 5% is rated Not effective.<br>What is working: the patient, prescription record and pharmacy controls had no failures.<br>What is not: the site, prescriber, payer and … |   |   |   |   |   |   |
| Actions required |   |   |   |   |   |   |
| Action |   | Owner | Due | Finding(s) |   |   |
| Post the June corrections (8 claims) and the May reversal that did not post, from the LS-12. |   | E. Contreras to send; Larchmont to post | 2026-07-17 | SA-2026-06-01 to -08; SA-2026-05-03 |   |   |
| Make the five set-up changes on the LS-12: Fort Lincoln date, provider roster, Medicaid list, secondary payer screening, Trulicity 1.5 mg conversion. |   | Larchmont (B. Papadakis) | 2026-07-17 | SA-2026-06-02 to -08; SA-2026-05-01 |   |   |
| Send the five look-back lists. Compliance reviews them and reports to the Committee for its material breach decision. |   | Larchmont, then A. Martinez | 2026-07-24 | SA-2026-06-02 to -08 |   |   |
| Stop approving referral claims until the consult note is in the chart. Check referral claims already approved this year (105 qualified in June alone). |   | H. Diaz | 2026-07-17 | SA-2026-06-01; SA-2026-05-03 |   |   |
| Stop renewals, including refill-protocol renewals, going out under providers who have left. Route them to the covering provider. |   | M. Bradley | 2026-07-31 | SA-2026-06-07; SA-2026-05-01 |   |   |
| Correct the Fort Lincoln date in the EBH IT feed. Send Larchmont every site, roster and payer list change when issued, checked to OPAIS, and get each load confirmed. |   | A. Martinez, with EBH IT | 2026-07-31 | SA-2026-06-02, -03, -06, -07, -08 |   |   |
| Give the Committee a corrective action plan, required within 30 days of a Not effective audit (sec. 7). |   | A. Martinez | 2026-08-06 | All |   |   |
| Double the July sample to 40 claims per pharmacy. That is 200 claims, not 160, if Minnesota Avenue Pharmacy (active 07/01/2026) is included. |   | A. Martinez | 2026-08-03 | All |   |   |

**Sheet: 2 Claim Test**

| Line | Claim ID | Pharmacy | Rx no. | Fill | Written | Filled | MRN | Drug | Prescriber NPI | Order or referral ID | Originating encounter ID | Encounter date | Site code | A | B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | L26-60418243 | Good Hope Pharmacy &amp; Wellness | 2309147 | 2 | 2026-03-24 | 2026-06-01 | 4249347 | ENTRESTO 49 MG-51 MG TABLET | 1886034058 | RF56817 | E6211910 | 2026-02-18 | 05 | P | P |
| 2 | L26-60418249 | Good Hope Pharmacy &amp; Wellness | 2310419 | 1 | 2026-05-04 | 2026-06-02 | 4373820 | TRULICITY 0.75 MG/0.5 ML PEN | 1430360608 | RX8932546 | E6241118 | 2026-05-04 | 08 | P | P |
| 3 | L26-60418485 | Good Hope Pharmacy &amp; Wellness | 2311335 | 0 | 2026-06-02 | 2026-06-03 | 4260235 | VENTOLIN HFA 90 MCG INHALER | 1912137037 | RX8947399 | E6245964 | 2026-06-02 | 05 | P | P |
| 4 | L26-60418699 | Good Hope Pharmacy &amp; Wellness | 2311370 | 0 | 2026-06-03 | 2026-06-04 | 4276307 | BIKTARVY 50-200-25 MG TABLET | 1287459178 | RX8952149 | E6247618 | 2026-06-03 | 04 | P | P |
| 5 | L26-60418717 | Good Hope Pharmacy &amp; Wellness | 2310313 | 1 | 2026-04-30 | 2026-06-04 | 4180684 | LANTUS SOLOSTAR 100 UNIT/ML | 1157222545 | RX8930405 | E6163620 | 2025-09-23 | 01 | P | P |
| 6 | L26-60419105 | Good Hope Pharmacy &amp; Wellness | 2308519 | 3 | 2026-03-03 | 2026-06-08 | 4214333 | ELIQUIS 5 MG TABLET | 1780813082 | RX8901645 | E6217521 | 2026-03-03 | 01 | P | P |
| 7 | L26-60419175 | Good Hope Pharmacy &amp; Wellness | 2311502 | 0 | 2026-06-08 | 2026-06-08 | 4194495 | JANUVIA 100 MG TABLET | 1443530918 | RX8958438 | E6219321 | 2026-03-09 | 06 | P | P |
| 8 | L26-60419312 | Good Hope Pharmacy &amp; Wellness | 2309606 | 2 | 2026-04-07 | 2026-06-09 | 4144207 | DESCOVY 200-25 MG TABLET | 1287459178 | RX8921057 | E6231542 | 2026-04-07 | 04 | P | P |
| 9 | L26-60419417 | Good Hope Pharmacy &amp; Wellness | 2306946 | 5 | 2026-01-12 | 2026-06-10 | 4163666 | TRULICITY 0.75 MG/0.5 ML PEN | 1430360608 | RX8879915 | E6196725 | 2026-01-12 | 08 | P | P |
| 10 | L26-60419632 | Good Hope Pharmacy &amp; Wellness | 2310898 | 0 | 2026-05-19 | 2026-06-11 | 4216618 | SPIRIVA RESPIMAT 2.5 MCG | 1584144345 | RF57651 | E6237405 | 2026-04-24 | 02 | P | P |
| 11 | L26-60419688 | Good Hope Pharmacy &amp; Wellness | 2307920 | 4 | 2026-02-12 | 2026-06-12 | 4128367 | LANTUS SOLOSTAR 100 UNIT/ML | 1969702401 | RX8890014 | E6209785 | 2026-02-12 | 06 | P | P |
| 12 | L26-60419695 | Good Hope Pharmacy &amp; Wellness | 2311606 | 0 | 2026-06-11 | 2026-06-12 | 4215808 | JARDIANCE 10 MG TABLET | 1409086487 | RX8960946 | E6149219 | 2025-07-08 | 02 | P | P |
| 13 | L26-60419864 | Good Hope Pharmacy &amp; Wellness | 2310743 | 1 | 2026-05-14 | 2026-06-15 | 4229345 | JANUVIA 100 MG TABLET | 1430360608 | RX8939715 | E6243262 | 2026-05-14 | 08 | P | P |
| 14 | L26-60420027 | Good Hope Pharmacy &amp; Wellness | 2311762 | 0 | 2026-06-16 | 2026-06-16 | 4336080 | ELIQUIS 5 MG TABLET | 1937840329 | RX8965381 | E6252850 | 2026-06-16 | 06 | P | P |
| 15 | L26-60420175 | Good Hope Pharmacy &amp; Wellness | 2311809 | 0 | 2026-06-17 | 2026-06-17 | 4286462 | TRELEGY ELLIPTA 100-62.5-25 | 1346965685 | RX8971228 | E6254993 | 2026-06-17 | 04 | P | P |
| 16 | L26-60420567 | Good Hope Pharmacy &amp; Wellness | 2303183 | 9 | 2025-09-12 | 2026-06-20 | 4162627 | BIKTARVY 50-200-25 MG TABLET | 1287459178 | RX8845786 | E6161262 | 2025-09-12 | 04 | P | P |
| 17 | L26-60420660 | Good Hope Pharmacy &amp; Wellness | 2311941 | 0 | 2026-06-22 | 2026-06-22 | 4114880 | ELIQUIS 5 MG TABLET | 1346965685 | RX8973006 | E6255476 | 2026-06-22 | 04 | P | P |
| 18 | L26-60420815 | Good Hope Pharmacy &amp; Wellness | 2310062 | 2 | 2026-04-22 | 2026-06-23 | 4331004 | ELIQUIS 5 MG TABLET | 1260348935 | RX8924536 | E6236042 | 2026-04-22 | 03 | P | P |
| 19 | L26-60420983 | Good Hope Pharmacy &amp; Wellness | 2311104 | 1 | 2026-05-26 | 2026-06-26 | 4339299 | JARDIANCE 10 MG TABLET | 1157222545 | RX8943641 | E6244836 | 2026-05-26 | 01 | P | P |
| 20 | L26-60421186 | Good Hope Pharmacy &amp; Wellness | 2312171 | 0 | 2026-06-29 | 2026-06-29 | 4294054 | SPIRIVA RESPIMAT 2.5 MCG | 1798833837 | RX8979525 | E6257716 | 2026-06-29 | 02 | P | P |
| 21 | L26-60418767 | Benning Corner Drug | 7417306 | 0 | 2026-06-03 | 2026-06-04 | 4187433 | SYMBICORT 160-4.5 MCG INHALER | 1103651439 | RX8951139 | E6247164 | 2026-06-03 | 09 | P | F |
| 22 | L26-60418984 | Benning Corner Drug | 7412036 | 9 | 2025-08-29 | 2026-06-06 | 4373369 | ENTRESTO 49 MG-51 MG TABLET | 1660093407 | RX8843729 | E6159920 | 2025-08-29 | 05 | P | P |
| 23 | L26-60419016 | Benning Corner Drug | 7416775 | 1 | 2026-05-06 | 2026-06-06 | 4294491 | ENTRESTO 49 MG-51 MG TABLET | 1459466784 | RX8935314 | E6241655 | 2026-05-06 | 04 | P | P |
| 24 | L26-60419211 | Benning Corner Drug | 7417347 | 0 | 2026-06-05 | 2026-06-08 | 4391576 | XARELTO 20 MG TABLET | 1601979468 | RF57683 | E6238688 | 2026-04-24 | 02 | P | P |
| 25 | L26-60419458 | Benning Corner Drug | 7412117 | 9 | 2025-09-03 | 2026-06-10 | 4152409 | SYMBICORT 160-4.5 MCG INHALER | 1884133952 | RX8844296 | E6160561 | 2025-09-03 | 02 | P | P |
| 26 | L26-60419652 | Benning Corner Drug | 7417432 | 0 | 2026-06-09 | 2026-06-11 | 4391939 | XARELTO 20 MG TABLET | 1884133952 | RX8959522 | E6229791 | 2026-04-03 | 02 | P | P |
| 27 | L26-60419901 | Benning Corner Drug | 7416889 | 1 | 2026-05-12 | 2026-06-15 | 4125716 | HUMALOG KWIKPEN 100 UNIT/ML | 1805027631 | RX8938109 | E6242555 | 2026-05-12 | 03 | P | P |
| 28 | L26-60419922 | Benning Corner Drug | 7412899 | 8 | 2025-10-14 | 2026-06-15 | 4302384 | FARXIGA 10 MG TABLET | 1260348935 | RX8856637 | E6168022 | 2025-10-14 | 07 | P | P |
| 29 | L26-60420207 | Benning Corner Drug | 7417565 | 0 | 2026-06-16 | 2026-06-17 | 4366903 | HUMALOG KWIKPEN 100 UNIT/ML | 1225773612 | RX8969302 | E6253651 | 2026-06-16 | 05 | P | P |
| 30 | L26-60420259 | Benning Corner Drug | 7417577 | 0 | 2026-06-17 | 2026-06-17 | 4274611 | BIKTARVY 50-200-25 MG TABLET | 1287459178 | RX8970987 | E6254269 | 2026-06-17 | 04 | P | P |
| 31 | L26-60420446 | Benning Corner Drug | 7417555 | 0 | 2026-06-16 | 2026-06-18 | 4114675 | SYMBICORT 160-4.5 MCG INHALER | 1225773612 | RX8963552 | E6252691 | 2026-06-16 | 05 | P | P |
| 32 | L26-60420484 | Benning Corner Drug | 7417055 | 1 | 2026-05-20 | 2026-06-18 | 4222637 | OZEMPIC 4 MG/3 ML PEN (1 MG) | 1157222545 | RX8942467 | E6244119 | 2026-05-20 | 01 | P | P |
| 33 | L26-60420551 | Benning Corner Drug | 7417580 | 0 | 2026-06-17 | 2026-06-18 | 4191286 | TRULICITY 1.5 MG/0.5 ML PEN | 1798833837 | RX8970000 | E6253750 | 2026-06-17 | 02 | P | P |
| 34 | L26-60420615 | Benning Corner Drug | 7417557 | 0 | 2026-06-16 | 2026-06-20 | 4195899 | LINZESS 145 MCG CAPSULE | 1430360608 | RX8964557 | E6179502 | 2025-11-14 | 08 | P | P |
| 35 | L26-60420711 | Benning Corner Drug | 7417678 | 0 | 2026-06-22 | 2026-06-22 | 4241483 | BIKTARVY 50-200-25 MG TABLET | 1556551447 | RX8975110 | E6256288 | 2026-06-22 | 01 | P | P |
| 36 | L26-60420862 | Benning Corner Drug | 7416215 | 3 | 2026-04-06 | 2026-06-24 | 4368351 | VENTOLIN HFA 90 MCG INHALER | 1260348935 | RX8920322 | E6230865 | 2026-04-06 | 03 | P | P |
| 37 | L26-60420924 | Benning Corner Drug | 7416543 | 2 | 2026-04-24 | 2026-06-25 | 4247083 | ELIQUIS 5 MG TABLET | 1780813082 | RX8927979 | E6237797 | 2026-04-24 | 01 | P | P |
| 38 | L26-60421001 | Benning Corner Drug | 7415353 | 4 | 2026-02-20 | 2026-06-26 | 4192379 | FARXIGA 10 MG TABLET | 1066734613 | RX8894588 | E6214017 | 2026-02-20 | 01 | P | P |
| 39 | L26-60421220 | Benning Corner Drug | 7417755 | 0 | 2026-06-26 | 2026-06-29 | 4355068 | TRELEGY ELLIPTA 100-62.5-25 | 1260348935 | RX8978732 | E6169728 | 2025-10-17 | 07 | P | P |
| 40 | L26-60421464 | Benning Corner Drug | 7415584 | 4 | 2026-03-04 | 2026-06-30 | 4135119 | TRULICITY 0.75 MG/0.5 ML PEN | 1409086487 | RX8903117 | E6218077 | 2026-03-04 | 02 | P | P |
| 41 | L26-60418316 | Georgia Avenue Care Pharmacy | 1192969 | 0 | 2026-06-02 | 2026-06-02 | 4261607 | OZEMPIC 4 MG/3 ML PEN (1 MG) | 1295034451 | RX8949816 | E6246531 | 2026-06-02 | 02 | P | P |
| 42 | L26-60418352 | Georgia Avenue Care Pharmacy | 1192290 | 1 | 2026-05-01 | 2026-06-02 | 4301635 | JARDIANCE 10 MG TABLET | 1805027631 | RX8930793 | E6240156 | 2026-05-01 | 03 | P | P |
| 43 | L26-60418551 | Georgia Avenue Care Pharmacy | 1192263 | 1 | 2026-04-30 | 2026-06-03 | 4260471 | LINZESS 145 MCG CAPSULE | 1026356613 | RF57564 | E6227420 | 2026-03-27 | 06 | P | P |
| 44 | L26-60418934 | Georgia Avenue Care Pharmacy | 1192391 | 1 | 2026-05-06 | 2026-06-05 | 4232980 | VENTOLIN HFA 90 MCG INHALER | 1780813082 | RX8935124 | E6161371 | 2025-09-16 | 01 | P | P |
| 45 | L26-60419083 | Georgia Avenue Care Pharmacy | 1193032 | 0 | 2026-06-05 | 2026-06-06 | 4381868 | OZEMPIC 4 MG/3 ML PEN (1 MG) | 1912137037 | RX8957436 | E6249972 | 2026-06-05 | 05 | P | P |
| 46 | L26-60419229 | Georgia Avenue Care Pharmacy | 1193039 | 0 | 2026-06-05 | 2026-06-08 | 4239989 | ELIQUIS 5 MG TABLET | 1066734613 | RX8955283 | E6189579 | 2025-12-12 | 01 | P | P |
| 47 | L26-60419252 | Georgia Avenue Care Pharmacy | 1191110 | 3 | 2026-03-06 | 2026-06-08 | 4292576 | LANTUS SOLOSTAR 100 UNIT/ML | 1103651439 | RX8906726 | E6218702 | 2026-03-06 | 03 | P | P |
| 48 | L26-60419319 | Georgia Avenue Care Pharmacy | 1192497 | 1 | 2026-05-11 | 2026-06-09 | 4105427 | TRULICITY 0.75 MG/0.5 ML PEN | 1066734613 | RX8937192 | E6200067 | 2026-01-15 | 01 | P | P |
| 49 | L26-60419373 | Georgia Avenue Care Pharmacy | 1190343 | 4 | 2026-01-28 | 2026-06-09 | 4279355 | TRELEGY ELLIPTA 100-62.5-25 | 1582177650 | RF55983 | E6194027 | 2025-12-30 | 06 | P | P |
| 50 | L26-60419512 | Georgia Avenue Care Pharmacy | 1193122 | 0 | 2026-06-09 | 2026-06-10 | 4287054 | BIKTARVY 50-200-25 MG TABLET | 1287459178 | RX8958751 | E6251099 | 2026-06-09 | 04 | P | P |
| 51 | L26-60419725 | Georgia Avenue Care Pharmacy | 1190530 | 4 | 2026-02-06 | 2026-06-12 | 4273859 | DESCOVY 200-25 MG TABLET | 1287459178 | RX8887228 | E6175865 | 2025-11-04 | 04 | P | P |
| 52 | L26-60419781 | Georgia Avenue Care Pharmacy | 1187299 | 9 | 2025-09-05 | 2026-06-13 | 4225903 | ELIQUIS 5 MG TABLET | 1430360608 | RX8844505 | E6134035 | 2025-04-04 | 08 | P | P |
| 53 | L26-60419812 | Georgia Avenue Care Pharmacy | 1191248 | 3 | 2026-03-12 | 2026-06-13 | 4223807 | BIKTARVY 50-200-25 MG TABLET | 1556551447 | RX8910919 | E6221666 | 2026-03-12 | 01 | P | P |
| 54 | L26-60420063 | Georgia Avenue Care Pharmacy | 1191363 | 1 | 2026-03-18 | 2026-06-16 | 4115796 | ELIQUIS 5 MG TABLET | 1225773612 | RX8914741 | E6225074 | 2026-03-18 | 05 | P | P |
| 55 | L26-60420909 | Georgia Avenue Care Pharmacy | 1193394 | 0 | 2026-06-22 | 2026-06-24 | 4218257 | LANTUS SOLOSTAR 100 UNIT/ML | 1260348935 | RX8974378 | E6255744 | 2026-06-22 | 03 | P | P |
| 56 | L26-60420945 | Georgia Avenue Care Pharmacy | 1191496 | 3 | 2026-03-24 | 2026-06-25 | 4105917 | LINZESS 145 MCG CAPSULE | 1459466784 | RX8915801 | E6226205 | 2026-03-24 | 04 | P | P |
| 57 | L26-60421017 | Georgia Avenue Care Pharmacy | 1190387 | 5 | 2026-01-30 | 2026-06-26 | 4113756 | TRULICITY 0.75 MG/0.5 ML PEN | 1443530918 | RX8884609 | E6205018 | 2026-01-30 | 06 | P | P |
| 58 | L26-60421272 | Georgia Avenue Care Pharmacy | 1188914 | 7 | 2025-11-21 | 2026-06-29 | 4311113 | BIKTARVY 50-200-25 MG TABLET | 1287459178 | RX8872117 | E6184525 | 2025-11-21 | 04 | P | P |
| 59 | L26-60421335 | Georgia Avenue Care Pharmacy | 1193470 | 0 | 2026-06-26 | 2026-06-29 | 4191012 | ENTRESTO 49 MG-51 MG TABLET | 1937840329 | RX8975808 | E6257452 | 2026-06-26 | 06 | P | P |

… (21 more rows and more columns in the original file)

**Sheet: 3 Findings**

| Finding no. | Claim ID | Pharmacy | Rx no. / fill | Attribute failed | What was found | Type | Cause | Set-up cause? (Y/N) | Units to adjust | Replenished? (Y/N) | Price difference (\$) | Correction |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SA-2026-06-01 | L26-60419632 | Good Hope Pharmacy &amp; Wellness | 2310898 / 0 | C | Outside pulmonologist, NPI 1584144345 (Takoma Lung &amp; Sleep). Referral RF57651 dated 04/24/2026 is on file. No consult note had been received at 07/06/2026; it was requested 06/02 and 06/22. Claim was approved and filled 06/11/2026 anyway. | Diversion | EBH Pharmacy staff approved the claim in the Larchmont portal before the note was in the chart. Same cause as SA-2026-05-03. Process failure at EBH, not a Larchmont table or rule. | N | 4 | Y | 378.58 | Reverse 4 units (replenished 06/17/2026) by negative accumulation. LS-12 reason R07. |
| SA-2026-06-02 | L26-60420815 | Good Hope Pharmacy &amp; Wellness | 2310062 / 2 | E | Primary payer 027139 / MCAIDADV / AHPM01 is Anacostia Health Partners, a DC Medicaid MCO. Listed on payer list rev. 2026-06, effective 06/01/2026. Filled 06/23/2026. | Duplicate discount | Larchmont Medicaid exclusion table is version 2026-03, loaded 03/11/2026. It still has the plan's old payer ID (023618 / AHPDC), which ended 05/31/2026. | Y | 60 | N | N/A (pending) | Remove 60 units before replenishment. LS-12 reason R04. |
| SA-2026-06-03 | L26-60418767 | Benning Corner Drug | 7417306 / 0 | B | Encounter E6247164 on 06/03/2026 was at Fort Lincoln (09). OPAIS shows site CH031875H active from 07/01/2026. | Diversion | Larchmont location table has Fort Lincoln effective 05/04/2026, the date in the EBH IT feed. The OPAIS start date is 07/01/2026. | Y | 10.2 | Y | 201.5 | Reverse 10.2 units (replenished 06/10/2026) by negative accumulation. LS-12 reason R02. |
| SA-2026-06-04 | L26-60420551 | Benning Corner Drug | 7417580 / 0 | G | 2 mL dispensed (one package of 4 pens, billed in mL); 4 units accumulated. Correct units: 2. Passes A to F. | Accumulation | Larchmont changed the crosswalk for NDC 00002-1434-80 on 06/12/2026 to convert mL to pens (2 mL = 4). The claim is billed in mL and should stay 1:1. | Y | 2 | Y | 644.71 | Correct 4 units to 2 (-2) (replenished 06/24/2026) by negative accumulation. Claim stays in 340B. LS-12 reason R05. |
| SA-2026-06-05 | L26-60419512 | Georgia Avenue Care Pharmacy | 1193122 / 0 | E | Secondary payer 019847 / DCMA is DC Medicaid fee-for-service. Primary 015392 / ASPROD is commercial. | Duplicate discount | Larchmont compares only the primary payer with the exclusion table. Secondary payer IDs are stored but not screened. | Y | 30 | Y | 2335.14 | Reverse 30 units (replenished 06/17/2026) by negative accumulation. LS-12 reason R04. |
| SA-2026-06-06 | L26-60418371 | Rhode Island Row Pharmacy | 4066390 / 0 | B | Encounter E6243837 on 05/14/2026 was at Fort Lincoln (09). OPAIS shows site CH031875H active from 07/01/2026. | Diversion | Same as SA-2026-06-03: Fort Lincoln effective date in the location table. | Y | 30 | Y | 464.85 | Reverse 30 units (replenished 06/10/2026) by negative accumulation. LS-12 reason R02. |
| SA-2026-06-07 | L26-60418435 | Rhode Island Row Pharmacy | 4066531 / 0 | C | Prescriber NPI 1805027631 left EBH 05/15/2026 (roster P108). Renewal RX8944147 was written 05/27/2026 under that NPI. | Diversion | Larchmont provider file not refreshed since 04/02/2026 (roster dated 04/01/2026). Same cause as SA-2026-05-01. Contributing at EBH: the RN refill protocol entered the renewal under a provider who had left. | Y | 60 | Y | 459.54 | Reverse 60 units (replenished 06/10/2026) by negative accumulation. LS-12 reason R03. |
| SA-2026-06-08 | L26-60420376 | Rhode Island Row Pharmacy | 4066758 / 0 | B | Encounter E6252944 on 06/16/2026 was telehealth booked under Fort Lincoln (09). OPAIS shows site CH031875H active from 07/01/2026. | Diversion | Same as SA-2026-06-03: Fort Lincoln effective date in the location table. | Y | 3 | Y | 642.13 | Reverse 3 units (replenished 06/24/2026) by negative accumulation. LS-12 reason R02. |

**Sheet: 4 Prior Findings**

| Finding no. | Claim ID | Pharmacy | Rx no. / fill | Fill date | Drug | Attribute | What was found | Type | Cause | Correction requested 06/09/2026 | Other action agreed | Action due | Correction posted? (date, units) | Other action done? | Status (Closed / Open) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SA-2026-05-01 | L26-60388417 | Good Hope Pharmacy &amp; Wellness | 2310656 / 0 | 2026-05-12 | JARDIANCE 10 MG TABLET | C | Prescriber NPI 1969702401 left EBH 4/17/2026. Renewal written 5/11/2026 under that NPI. | Diversion | Larchmont provider file not refreshed since 4/2/2026 | Reverse 30 units (replenished 5/20) | Larchmont to load current EBH roster and confirm monthly load | 2026-06-19 | Yes. 06/16/2026, -30 units | No. Larchmont's set-up as of 06/30/2026 still shows the 04/02/2026 load. The same outdated file let through SA-2026-06-07. Back on the July LS-12. | Open - carried forward |
| SA-2026-05-02 | L26-60390265 | Georgia Avenue Care Pharmacy | 1191917 / 1 | 2026-05-14 | VENTOLIN HFA 90 MCG INHALER | E | Primary payer Federal City Health Plan (016283 / FCHPMD). Pharmacy had forced the claim to 340B by manual override. | Duplicate discount | One-off override at pharmacy | Reverse 18 units (replenished 5/20) | None beyond reversal; pharmacy reminded 6/9 |   | Yes. 06/16/2026, -18 units | Yes. Pharmacy reminded 06/09/2026. No claim for that plan in the June sample. | Closed |
| SA-2026-05-03 | L26-60397731 | Benning Corner Drug | 7417049 / 0 | 2026-05-21 | ENTRESTO 49 MG-51 MG TABLET | C | Outside cardiologist. Referral on file; no consult note received. | Diversion | Referral claim approved in Larchmont portal before the note was in the chart | Reverse 60 units (replenished 5/27) | None beyond reversal |   | No. Not on the June adjustment report. -60 units still outstanding | None was agreed. Reversal is back on the July LS-12. The same cause recurred in June (SA-2026-06-01). | Open - carried forward |

**Sheet: 5 Trend**

| Month | Claims tested | Claims with a finding | Error rate | Diversion | Duplicate discount | Accumulation | Rating |
|---|---|---|---|---|---|---|---|
| Jan 2026 | 80 | 1 | 0.0125 | 1 | 0 | 0 | Effective |
| Feb 2026 | 80 | 2 | 0.025 | 1 | 0 | 1 | Effective |
| Mar 2026 | 80 | 1 | 0.0125 | 0 | 1 | 0 | Effective |
| Apr 2026 | 80 | 3 | 0.0375 | 2 | 1 | 0 | Needs improvement |
| May 2026 | 80 | 3 | 0.0375 | 2 | 1 | 0 | Needs improvement |
| Jun 2026 | 80 | 8 | 0.1 | 5 | 2 | 1 | Not effective |

## Larchmont\_Correction\_Request\_LS-12\_2026-06.xlsx

[Open the file](output/Larchmont_Correction_Request_LS-12_2026-06.xlsx) · Excel workbook, 11 KB

**Sheet: Correction Request**

| Larchmont 340B Services - Covered Entity Correction Request |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Form LS-12, rev. 01/2026. Return to your account manager as .xlsx. Forms received by noon on the cutoff date post in that cycle. |   |   |   |   |   |   |   |   |   |   |
| Covered entity | Eastern Branch Health Centers |   |   |   |   |   |   |   |   |   |
| 340B ID | CH031875 |   |   |   |   |   |   |   |   |   |
| Source of request | June 2026 self-audit, plus one May correction that did not post |   |   |   |   |   |   |   |   |   |
| Submitted by | Adaeze Martinez, 340B Compliance Manager |   |   |   |   |   |   |   |   |   |
| Date submitted | 2026-07-07 |   |   |   |   |   |   |   |   |   |
| Part 1. Claim corrections |   |   |   |   |   |   |   |   |   |   |
| Claim ID | Rx no. | Fill no. | Fill date | NDC11 | Units accumulated | Correct units | Adjustment (+/-) | Reason code | Already replenished? (Y/N) | Comment |
| L26-60419632 | 2310898 | 0 | 2026-06-11 | 00597010061 | 4 | 0 | -4 | R07 | Y | SA-2026-06-01. Outside prescriber; no consult note received. Remove whole claim. |
| L26-60420815 | 2310062 | 2 | 2026-06-23 | 00003089421 | 60 | 0 | -60 | R04 | N | SA-2026-06-02. Primary 027139 / MCAIDADV is a DC Medicaid MCO from 06/01/2026. Remove before replenishment. If it has been replenished since your June file, post as a negative accumulation and tell us the date. |
| L26-60418767 | 7417306 | 0 | 2026-06-04 | 00186037020 | 10.2 | 0 | -10.2 | R02 | Y | SA-2026-06-03. Encounter at location 09 before its OPAIS start date, 07/01/2026. Remove whole claim. |
| L26-60420551 | 7417580 | 0 | 2026-06-18 | 00002143480 | 4 | 2 | -2 | R05 | Y | SA-2026-06-04. Units doubled by the 06/12/2026 crosswalk change. Correct to 2 mL. Claim stays in 340B. |
| L26-60419512 | 1193122 | 0 | 2026-06-10 | 61958250101 | 30 | 0 | -30 | R04 | Y | SA-2026-06-05. Secondary 019847 / DCMA is DC Medicaid fee-for-service. Remove whole claim. |
| L26-60418371 | 4066390 | 0 | 2026-06-02 | 00597015230 | 30 | 0 | -30 | R02 | Y | SA-2026-06-06. Encounter at location 09 before its OPAIS start date, 07/01/2026. Remove whole claim. |
| L26-60418435 | 4066531 | 0 | 2026-06-02 | 00173088710 | 60 | 0 | -60 | R03 | Y | SA-2026-06-07. Prescriber NPI 1805027631 left 05/15/2026; written 05/27/2026. Remove whole claim. |
| L26-60420376 | 4066758 | 0 | 2026-06-17 | 00169413013 | 3 | 0 | -3 | R02 | Y | SA-2026-06-08. Encounter at location 09 before its OPAIS start date, 07/01/2026. Remove whole claim. |
| L26-60397731 | 7417049 | 0 | 2026-05-21 | 00078077720 | 60 | 0 | -60 | R07 | Y | SA-2026-05-03. Second request. First sent 06/09/2026; not on your June adjustment report. Outside prescriber, no consult note. Please tell us why it did not post. |
| Part 2. Set-up changes and look-back claim lists |   |   |   |   |   |   |   |   |   |   |
| Table or rule | Change requested |   |   | Effective date | Look-back list wanted |   |   | Fill dates from | Fill dates to | Comment |
| Location table | Location 09 (Fort Lincoln): change the effective date from 05/04/2026 to 07/01/2026. Test it against the encounter date, so refills from visits before 07/01/2026 stay out. |   |   | 2026-07-01 | All claims qualified on a location 09 encounter dated before 07/01/2026. |   |   | 2026-05-04 | 2026-06-30 | SA-2026-06-03, -06, -08. OPAIS start date is 07/01/2026. The 05/04/2026 date came from our IT feed; we are correcting it. |
| Provider file | Replace the 04/01/2026 roster with ours of 07/06/2026 (attached), with all start and end dates. NPI 1225773612 has two date ranges. Then load monthly and confirm each load to us. |   |   | 2026-07-17 | All claims written after the end date for NPI 1969702401 (left 04/17/2026), 1805027631 (05/15/2026) and 1893874984 (05/29/2026). |   |   | 2026-04-02 | 2026-06-30 | SA-2026-06-07, repeat of SA-2026-05-01. Second request: the reload was due 06/19/2026. Please also confirm your file has end dates for the roster providers who left before 04/01/2026. If any is missing, add that NPI to the list. |
| Medicaid exclusion table | Load payer list rev. 2026-06 (attached). It adds Anacostia Health Partners 027139 / MCAIDADV / AHPM01 from 06/01/2026 and ends 023618 / AHPDC on 05/31/2026. Match on BIN and PCN; 027139 / COMADV is commercial. |   |   | 2026-06-01 | All claims with 027139 / MCAIDADV as primary or secondary payer. |   |   | 2026-06-01 | 2026-06-30 | SA-2026-06-02. Your table is version 2026-03. |
| Medicaid exclusion rule | Compare SEC\_BIN + SEC\_PCN with the exclusion table as well as PRI\_BIN + PRI\_PCN. A match in either position excludes the claim. |   |   | 2026-07-17 | All claims whose secondary BIN and PCN were on the Medicaid list on the fill date. |   |   | 2026-01-01 | 2026-06-30 | SA-2026-06-05. Your set-up sheet does not date this rule, so the list goes back to January 1. |
| NDC / unit crosswalk | NDC 00002-1434-80 (Trulicity 1.5 mg/0.5 mL): remove the mL-to-EA conversion and restore 1:1 in mL. Package size stays 2. |   |   | 2026-06-12 | All claims for NDC 00002143480, showing units dispensed and units accumulated. |   |   | 2026-06-12 | 2026-06-30 | SA-2026-06-04. Please confirm no other NDC was changed the same way. |
| All five above | Re-run fills from 07/01/2026 to the load date under the corrected tables, before replenishment where possible. |   |   | 2026-07-17 | Claims the re-run removes or corrects. |   |   | 2026-07-01 | 2026-07-17 | These fills are after our audit month. We ask so that the July sample does not repeat the same errors. Please send all six lists by 07/24/2026. |
| Reason codes |   |   |   |   |   |   |   |   |   |   |
| R01 | Patient not eligible |   |   |   |   |   |   |   |   |   |
| R02 | Location not eligible |   |   |   |   |   |   |   |   |   |
| R03 | Prescriber not eligible |   |   |   |   |   |   |   |   |   |
| R04 | Medicaid payer |   |   |   |   |   |   |   |   |   |
| R05 | Quantity or unit of measure |   |   |   |   |   |   |   |   |   |
| R06 | Claim reversed at pharmacy |   |   |   |   |   |   |   |   |   |
| R07 | Referral documentation missing |   |   |   |   |   |   |   |   |   |
