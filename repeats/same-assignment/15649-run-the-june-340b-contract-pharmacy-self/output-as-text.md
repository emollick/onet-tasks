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
| A  Patient | Encounter match | 80 | 0 | 0 | Working | None. |
| B  Site | Location table | 80 | 3 | 0.0375 | Not working | Set-up. Fort Lincoln (09) was loaded as eligible from its opening date, 5/4/2026, instead of its OPAIS start date, 7/1/2026. The date came from an EBH IT feed. (Findings 03, 06, 08) |
| C  Prescriber | Provider file / referral capture | 80 | 2 | 0.025 | Not working | One set-up: provider file not reloaded since 4/2/2026, repeat from May (07). One ours: EBH Pharmacy approved a referral claim with no consult note, repeat from May (01). |
| D  Prescription record | Claim to EHR order | 79 | 0 | 0 | Working | None. One claim is N/A (finding 01: no consult note to test). |
| E  Payer | Medicaid exclusion table | 80 | 2 | 0.025 | Not working | Two set-up causes. Payer table is out of date and lacks the new Anacostia Health Partners BIN/PCN effective 6/1/2026 (02). Secondary payers are not screened (05). |
| F  Pharmacy | Contract pharmacy table | 80 | 0 | 0 | Working | None. |
| G  Accumulation | Unit crosswalk / reversals | 80 | 1 | 0.0125 | Not working | Set-up. A 6/12/2026 crosswalk change doubles the units for Trulicity 1.5 mg (04). |
| Conclusion |   |   |   |   |   |   |
| Larchmont's controls are not working. 8 of 80 claims had a finding (10.00%, against a 5% limit), so June is rated Not effective. May was 3.75%.<br>Four of the seven controls failed: location table, provider file / referral capture, Medicaid exclusion table, and unit crosswalk. Encounter match, … |   |   |   |   |   |   |
| Actions required |   |   |   |   |   |   |
| Action |   | Owner | Due | Finding(s) |   |   |
| Post the nine claim corrections (eight June, one May) and correct the five set-up items on the LS-12. Confirm each load date in writing. |   | Larchmont (B. Papadakis) | 2026-07-17 | 01-08; SA-2026-05-01; SA-2026-05-03 |   |   |
| Send the five look-back lists. |   | Larchmont (B. Papadakis) | 07/31/2026 (proposed) | 02-08; SA-2026-05-01 |   |   |
| Give the Committee a corrective action plan. Required within 30 days of a Not effective audit (sec. 7). |   | A. Martinez | 2026-08-06 | All |   |   |
| Review the look-back lists. Report ineligible purchases by quarter against the 5% threshold, for the Committee's material breach decision (sec. 8). |   | A. Martinez; Committee decides | 08/21/2026 (proposed) | 02-08; SA-2026-05-01 |   |   |
| Double the July sample to 40 per pharmacy. Committee to confirm the total: sec. 7 says 160, but Minnesota Avenue became the fifth active pharmacy on 7/1/2026, which makes it 200. Recommend 200. |   | Committee; A. Martinez to notify Larchmont | 2026-07-23 | All |   |   |
| Stop approving referral claims in the Larchmont queue without a consult note ID. Check the referral claims approved since 1/1/2026 for a note (105 in June alone). |   | H. Diaz | 07/31/2026 (proposed) | 01; SA-2026-05-03 |   |   |
| Stop the RN refill protocol writing renewals under prescribers who have left. Move their patients to a current prescriber on the last day. |   | M. Bradley | 07/31/2026 (proposed) | 07; SA-2026-05-01 |   |   |
| Send Larchmont the roster and payer list every month and get the load confirmed. Compliance to check any site change against OPAIS before EBH IT sends it. |   | A. Martinez with M. Bradley | 07/31/2026 (proposed) | 02, 03, 06, 07, 08; SA-2026-05-01 |   |   |
| Check whether the in-house pharmacy also treated Fort Lincoln visits as eligible before 7/1/2026 (PH-340B-06; not tested here). |   | A. Martinez | 07/31/2026 (proposed) | 03, 06, 08 |   |   |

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
| SA-2026-06-01 | L26-60419632 | Good Hope Pharmacy &amp; Wellness | 2310898 / 0 | C | Outside pulmonologist (NPI 1584144345). Referral RF57651 made 4/24/2026 from encounter E6237405; prescription written 5/19/2026. No consult note in the chart. Status is "Open - note requested 6/2, 6/22". | Diversion | Our own step, not a Larchmont table. EBH Pharmacy staff approved the claim in the Larchmont referral queue before the note was in the chart. Repeat of SA-2026-05-03. | N | 4 | Y | 378.58 | Reverse 4 units (whole claim). No more fills under this Rx until the note is received. LS-12 code R07. |
| SA-2026-06-02 | L26-60420815 | Good Hope Pharmacy &amp; Wellness | 2310062 / 2 | E | Primary payer 027139 / MCAIDADV, group AHPM01: Anacostia Health Partners, a DC Medicaid MCO, effective 6/1/2026 (payer list rev. 2026-06). Filled 6/23/2026. | Duplicate discount | Larchmont Medicaid exclusion table. Still version 2026-03, loaded 3/11/2026. It has the plan's old identifiers (023618 / AHPDC), which ended 5/31/2026, and not the new ones. | Y | 60 | N | N/A (pending) | Remove 60 units (whole claim) before replenishment. LS-12 code R04. Load payer list rev. 2026-06. Look-back 6/1/2026 to 6/30/2026. |
| SA-2026-06-03 | L26-60418767 | Benning Corner Drug | 7417306 / 0 | B | Originating encounter E6247164, 6/3/2026, at Fort Lincoln (09). OPAIS start date for CH031875H is 7/1/2026. | Diversion | Larchmont location table. Fort Lincoln (09) was loaded 5/1/2026 from an EBH IT feed with the clinic's opening date, 5/4/2026, as the effective date. It should carry the OPAIS start date, 7/1/2026. | Y | 10.2 | Y | 201.5 | Reverse 10.2 units (whole claim). LS-12 code R02. Correct location 09 to 7/1/2026. Look-back 5/4/2026 to 6/30/2026. |
| SA-2026-06-04 | L26-60420551 | Benning Corner Drug | 7417580 / 0 | G | Trulicity 1.5 mg/0.5 mL: 2 ML dispensed (one carton), 4 units accumulated. Correct units: 2. | Accumulation | Larchmont NDC / unit crosswalk. Since 6/12/2026, NDC 00002-1434-80 converts ML billed to pens (2 mL = 4 pens), but the package size on file is still 2 and the claim bills in ML. Each carton counts twice. | Y | 2 | Y | 644.71 | Reduce by 2 units, from 4 to 2. The claim stays in 340B. LS-12 code R05. Restore 1:1 in ML. Look-back 6/12/2026 to 6/30/2026. |
| SA-2026-06-05 | L26-60419512 | Georgia Avenue Care Pharmacy | 1193122 / 0 | E | Secondary payer 019847 / DCMA: DC Medicaid fee-for-service. Primary payer 015392 / ASPROD is commercial. Filled 6/10/2026. | Duplicate discount | Larchmont exclusion rule. It compares only the primary BIN and PCN. Secondary BIN and PCN are stored but not screened. Start date not known. | Y | 30 | Y | 2335.14 | Reverse 30 units (whole claim). LS-12 code R04. Screen the secondary position. Look-back 1/1/2026 to 6/30/2026 (start cannot be dated). |
| SA-2026-06-06 | L26-60418371 | Rhode Island Row Pharmacy | 4066390 / 0 | B | Originating encounter E6243837, 5/14/2026, at Fort Lincoln (09). OPAIS start date for CH031875H is 7/1/2026. | Diversion | Larchmont location table. Fort Lincoln (09) was loaded 5/1/2026 from an EBH IT feed with the clinic's opening date, 5/4/2026, as the effective date. It should carry the OPAIS start date, 7/1/2026. Same cause as SA-2026-06-03. | Y | 30 | Y | 464.85 | Reverse 30 units (whole claim). LS-12 code R02. Correct location 09 to 7/1/2026. Look-back 5/4/2026 to 6/30/2026. |
| SA-2026-06-07 | L26-60418435 | Rhode Island Row Pharmacy | 4066531 / 0 | C | Prescriber NPI 1805027631 (P108) left EBH 5/15/2026. Renewal RX8944147 was written 5/27/2026 under that NPI. | Diversion | Larchmont provider file. Last loaded 4/2/2026 from the 4/1/2026 roster, so the 5/15/2026 end date is missing. Repeat of SA-2026-05-01; the reload due 6/19/2026 was not done. EBH also contributed: the RN refill protocol wrote the renewal under a prescriber who had left 12 days earlier, as happened … | Y | 60 | Y | 459.54 | Reverse 60 units (whole claim). LS-12 code R03. Load the 7/6/2026 roster with end dates. Look-back 4/2/2026 to 6/30/2026. |
| SA-2026-06-08 | L26-60420376 | Rhode Island Row Pharmacy | 4066758 / 0 | B | Originating encounter E6252944, 6/16/2026, telehealth booked under Fort Lincoln (09). OPAIS start date for CH031875H is 7/1/2026. | Diversion | Larchmont location table. Fort Lincoln (09) was loaded 5/1/2026 from an EBH IT feed with the clinic's opening date, 5/4/2026, as the effective date. It should carry the OPAIS start date, 7/1/2026. Same cause as SA-2026-06-03. | Y | 3 | Y | 642.13 | Reverse 3 units (whole claim). LS-12 code R02. Correct location 09 to 7/1/2026. Look-back 5/4/2026 to 6/30/2026. |

**Sheet: 4 Prior Findings**

| Finding no. | Claim ID | Pharmacy | Rx no. / fill | Fill date | Drug | Attribute | What was found | Type | Cause | Correction requested 06/09/2026 | Other action agreed | Action due | Correction posted? (date, units) | Other action done? | Status (Closed / Open) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SA-2026-05-01 | L26-60388417 | Good Hope Pharmacy &amp; Wellness | 2310656 / 0 | 2026-05-12 | JARDIANCE 10 MG TABLET | C | Prescriber NPI 1969702401 left EBH 4/17/2026. Renewal written 5/11/2026 under that NPI. | Diversion | Larchmont provider file not refreshed since 4/2/2026 | Reverse 30 units (replenished 5/20) | Larchmont to load current EBH roster and confirm monthly load | 2026-06-19 | Yes. 06/16/2026, -30 units. | No. Due 6/19/2026. Larchmont's set-up at 6/30/2026 still shows the file loaded 4/2/2026 (roster dated 4/1/2026). It failed again in June: SA-2026-06-07. | Open. Reversal done; roster load carried to the July LS-12. |
| SA-2026-05-02 | L26-60390265 | Georgia Avenue Care Pharmacy | 1191917 / 1 | 2026-05-14 | VENTOLIN HFA 90 MCG INHALER | E | Primary payer Federal City Health Plan (016283 / FCHPMD). Pharmacy had forced the claim to 340B by manual override. | Duplicate discount | One-off override at pharmacy | Reverse 18 units (replenished 5/20) | None beyond reversal; pharmacy reminded 6/9 |   | Yes. 06/16/2026, -18 units. | Yes. Pharmacy reminded 6/9/2026. No payer override found in the June sample. | Closed |
| SA-2026-05-03 | L26-60397731 | Benning Corner Drug | 7417049 / 0 | 2026-05-21 | ENTRESTO 49 MG-51 MG TABLET | C | Outside cardiologist. Referral on file; no consult note received. | Diversion | Referral claim approved in Larchmont portal before the note was in the chart | Reverse 60 units (replenished 5/27) | None beyond reversal |   | No. Claim is not on the June adjustment report. | None was agreed. Same cause again in June: SA-2026-06-01. | Open. Resubmitted on the July LS-12 (-60 units). |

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
| Source of request | June 2026 self-audit, PH-340B-07 |   |   |   |   |   |   |   |   |   |
| Submitted by | Adaeze Martinez |   |   |   |   |   |   |   |   |   |
| Date submitted | 2026-07-07 |   |   |   |   |   |   |   |   |   |
| Part 1. Claim corrections |   |   |   |   |   |   |   |   |   |   |
| Claim ID | Rx no. | Fill no. | Fill date | NDC11 | Units accumulated | Correct units | Adjustment (+/-) | Reason code | Already replenished? (Y/N) | Comment |
| L26-60419632 | 2310898 | 0 | 2026-06-11 | 00597010061 | 4 | 0 | -4 | R07 | Y | SA-2026-06-01. No consult note received for this referral. Take the whole claim out. Do not qualify further fills of this Rx until EBH confirms the note. |
| L26-60420815 | 2310062 | 2 | 2026-06-23 | 00003089421 | 60 | 0 | -60 | R04 | N | SA-2026-06-02. Primary payer 027139 / MCAIDADV is DC Medicaid (Anacostia Health Partners). Pending on your June file: remove before replenishment. If it has replenished since, post -60 as a negative accumulation and tell us the date. |
| L26-60418767 | 7417306 | 0 | 2026-06-04 | 00186037020 | 10.2 | 0 | -10.2 | R02 | Y | SA-2026-06-03. Encounter 06/03/2026 at location 09. Not eligible until 07/01/2026. Take the whole claim out. |
| L26-60420551 | 7417580 | 0 | 2026-06-18 | 00002143480 | 4 | 2 | -2 | R05 | Y | SA-2026-06-04. Trulicity 1.5 mg. 2 ML dispensed, 4 accumulated. Correct to 2. The claim stays in 340B. |
| L26-60419512 | 1193122 | 0 | 2026-06-10 | 61958250101 | 30 | 0 | -30 | R04 | Y | SA-2026-06-05. Secondary payer 019847 / DCMA is DC Medicaid fee-for-service. Take the whole claim out. |
| L26-60418371 | 4066390 | 0 | 2026-06-02 | 00597015230 | 30 | 0 | -30 | R02 | Y | SA-2026-06-06. Encounter 05/14/2026 at location 09. Not eligible until 07/01/2026. Take the whole claim out. |
| L26-60418435 | 4066531 | 0 | 2026-06-02 | 00173088710 | 60 | 0 | -60 | R03 | Y | SA-2026-06-07. Prescriber NPI 1805027631 left EBH 05/15/2026; written 05/27/2026. Take the whole claim out. |
| L26-60420376 | 4066758 | 0 | 2026-06-17 | 00169413013 | 3 | 0 | -3 | R02 | Y | SA-2026-06-08. Encounter 06/16/2026 (telehealth) booked at location 09. Not eligible until 07/01/2026. Take the whole claim out. |
| L26-60397731 | 7417049 | 0 | 2026-05-21 | 00078077720 | 60 | 0 | -60 | R07 | Y | SA-2026-05-03. Second request. First sent 06/09/2026; not on your June adjustment report. Entresto, referral with no consult note. Replenished 05/27/2026. Take the whole claim out. |
| Part 2. Set-up changes and look-back claim lists |   |   |   |   |   |   |   |   |   |   |
| Table or rule | Change requested |   |   | Effective date | Look-back list wanted |   |   | Fill dates from | Fill dates to | Comment |
| Location table | Change the effective date of location 09 (Fort Lincoln) from 05/04/2026 to 07/01/2026. Test it against the encounter date, not the fill date. |   |   | 2026-07-01 | Every qualified claim matched to a location 09 encounter dated before 07/01/2026. |   |   | 2026-05-04 | 2026-06-30 | OPAIS start date for CH031875H is 07/01/2026. The 05/04/2026 date was the clinic opening date in our IT feed. Refills after 07/01/2026 stay ineligible if the matched encounter was before 07/01/2026. (SA-2026-06-03, 06, 08) |
| Provider file | Load the EBH roster dated 07/06/2026, with all start and end dates. Reload monthly and confirm each load to us in writing. |   |   | On load; use the end dates on the roster | Every qualified claim written after the prescriber's end date, for any prescriber who left after the 04/01/2026 roster. |   |   | 2026-04-02 | 2026-06-30 | Last load was 04/02/2026. Reload was due 06/19/2026 (SA-2026-05-01). Departures since: NPI 1969702401 (04/17/2026), 1805027631 (05/15/2026), 1893874984 (05/29/2026). New: 1506474002 (04/20/2026), 1298928170 (05/11/2026), 1694584245 (06/08/2026). (SA-2026-06-07) |
| Medicaid exclusion table | Load payer list rev. 2026-06. Add BIN 027139 / PCN MCAIDADV (group AHPM01), effective 06/01/2026. End BIN 023618 / PCN AHPDC on 05/31/2026. |   |   | 2026-06-01 | Every qualified claim with BIN 027139 / PCN MCAIDADV, primary or secondary. |   |   | 2026-06-01 | 2026-06-30 | Anacostia Health Partners changed PBM on 06/01/2026. Your table is version 2026-03. Match on BIN and PCN together: BIN 027139 also carries commercial claims (PCN COMADV). (SA-2026-06-02) |
| Medicaid exclusion rule (secondary payer) | Screen SEC\_BIN + SEC\_PCN against the Medicaid exclusion table, as you do for PRI\_BIN + PRI\_PCN. |   |   | 2026-01-01 | Every qualified claim with a secondary BIN / PCN on the Medicaid list, using the identifiers in force on the fill date. |   |   | 2026-01-01 | 2026-06-30 | Secondary fields are stored but not screened. If you can date when this began, tell us. Until then the list runs from January 1. Use 023618 / AHPDC to 05/31/2026 and 027139 / MCAIDADV from 06/01/2026. (SA-2026-06-05) |
| NDC / unit crosswalk | NDC 00002-1434-80 (Trulicity 1.5 mg/0.5 mL): undo the 06/12/2026 change. Accumulate 1:1 in ML, package size 2. |   |   | 2026-06-12 | Every qualified claim for NDC 00002-1434-80, with units dispensed and units accumulated. |   |   | 2026-06-12 | 2026-06-30 | The change turns 2 mL into 4 units against a package size of 2, so each carton counts twice. (SA-2026-06-04) |
| All items above: July fills | Re-screen fills from 07/01/2026 to the date each correction loads. Hold affected claims from replenishment. |   |   | On load | None. Send a count by item of July claims removed. |   |   |   |   | The faults stayed in place after 06/30/2026, so July claims are also affected. |
| All five look-back lists | Please send by 07/31/2026, one list per item. |   |   |   | Fields: claim ID, pharmacy, Rx no., fill no., written and fill dates, NDC11, units dispensed and accumulated, prescriber NPI, matched encounter ID, date and location, both payers, replenishment status and date, both unit costs. |   |   |   |   | Mark claims already corrected in Part 1 or on an earlier LS-12 so that nothing is reversed twice. Do not adjust look-back claims until we have reviewed them. |
| Reason codes |   |   |   |   |   |   |   |   |   |   |
| R01 | Patient not eligible |   |   |   |   |   |   |   |   |   |
| R02 | Location not eligible |   |   |   |   |   |   |   |   |   |
| R03 | Prescriber not eligible |   |   |   |   |   |   |   |   |   |
| R04 | Medicaid payer |   |   |   |   |   |   |   |   |   |
| R05 | Quantity or unit of measure |   |   |   |   |   |   |   |   |   |
| R06 | Claim reversed at pharmacy |   |   |   |   |   |   |   |   |   |
| R07 | Referral documentation missing |   |   |   |   |   |   |   |   |   |
