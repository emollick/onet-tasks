# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Season\_record\_2026.xlsx

[Open the file](output/Season_record_2026.xlsx) · Excel workbook, 620 KB

**Sheet: Read me**

| Detection Dog Program: 2026 season record |   |
|---|---|
| Permanent record for Brisk, Huck, Moss, Pika and Tully, 1 May to 9 October 2026. Closed 20 October 2026. |   |
| How to trace a figure from the report |   |
| 1. Find the figure in the sheet Figures index. They are listed page by page. |   |
| 2. It names the sheet and cell that works it out, and the log rows behind that. |   |
| 3. Every count is a live formula over Trial data, Care data or Survey data. Those three sheets hold every line of the logs, with the original row number in the first columns. |   |
| 4. Dates, thresholds and the scale correction sit in Rules, once each. |   |
| Sheets |   |
| Sheet | What is in it |
| Status | One line per dog: test result, fitness, status, sign-off |
| Figures index | Every figure in the report, linked to its cell and source rows |
| Brisk, Huck, Moss, Pika, Tully | The permanent record for each dog: weight and condition, diet, health, detection and behavior |
| Detection | Every detection and false rate, with the filters used |
| Garrison rates | The rates for the Garrison Bench fatality estimate |
| Set aside | Which trials and readings are not counted, and why |
| Tin B-07 | The contaminated tin, run by run |
| Pika August surveys | The 23 searches while the drug was likely affecting her |
| Scale check | Why 1.8 kg comes off kennel weights from 6 July |
| Diet | Calories per cup and per day |
| Rules | Dates and thresholds |
| Gaps and conflicts | Where the source records are missing or disagree |
| Trial data, Care data, Survey data | The logs, complete |
| Source files |   |
| File | Used for |
| trial\_log\_2026.xlsx | 2,734 trial lines, 65 sessions |
| hide\_sheets\_2026.xlsx | Who set each session and what was at each position |
| aid\_and\_tin\_log\_2026.xlsx | Tin and training aid history |
| daily\_care\_log\_2026.xlsx | Food, weight, stool, medication, remarks: 162 days for each dog |
| survey\_log\_garrison\_bench\_2026.csv | 551 turbine searches, 155 carcasses |
| orchard\_homes\_vet\_histories\_2026.pdf | Clinic visits and vaccines |
| feed\_invoices\_and\_bag\_panels\_2026.pdf | Deliveries and calories per cup |
| dog\_roster\_2026.csv | Identity and working weight ranges |
| handler\_season\_comments\_2026.docx | Handlers' own accounts |
| SOP\_DDP-04\_testing\_records\_status.docx | Test rules and status definitions |
| hunt\_shirley\_rim\_dogs.eml | Shirley Rim dates and the Garrison Bench method |
| Words used |   |
| Target / blank | A tin or plot cell with a bat or bird in it / one without |
| Hit, miss, false, clear | Alert on a target / no alert on a target / alert on a blank / no alert on a blank |
| Blind in fact | Logged blind and the handler did not set the hides |
| 95% range | Where the true rate probably lies given how few targets there were (Wilson method) |
| BCS | Body condition score: 1 starved, 4 to 5 ideal, 9 obese |

**Sheet: Status**

| Status of each dog, 2026 season |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Period 11 August to 9 October 2026. Standard: at least 20 blind targets, 85% detection or better, 5% false or less, and fit to work (SOP DDP-04 section 6). |   |   |   |   |   |   |   |   |   |   |
| Dog | Status | Shirley Rim | Blind targets | Hits | Detection rate | False rate | Passes the test? | Weight 5 Oct, kg (corrected) | Working range, kg | Fitness and what happens next |
| Brisk | CONDITIONAL | No | 27 | 20 | 0.7407 | 0.0227 | No | 19.2 | 19 to 20 | Fit. Not to a client site until signed. 30 blind targets set by someone other than Arjun, 30 Nov to 18 Dec 2026. Needs 26 of 30 found and a false rate of 5% or less. Signed by the lead trainer by 18 December. |
| Huck | CLEARED | Yes | 52 | 49 | 0.9423 | 0.0127 | Yes | 31.2 | 30.5 to 32 | Fit. Rabies must be renewed by 30 October 2026 or he does not travel. |
| Moss | HOLD (medical) | No | 49 | 44 | 0.898 | 0.0133 | Yes | 25.8 | 28 to 29 | Not fit: lost about 2.7 kg, and weak hind legs on survey on 10 and 29 September. Lifted only by Dr. Mills and the lead trainer. Review 18 December 2026. |
| Pika | CLEARED | Yes | 37 | 35 | 0.9459 | 0 | Yes | 18.1 | 17.5 to 18.5 | Fit. |
| Tully | HOLD (medical) | No | 51 | 27 | 0.5294 | 0.0122 | No | 28.4 | 26.5 to 27.5 | Not fit: signs of pain in the hips or low back since mid June. Lifted only by Dr. Mills and the lead trainer. Review 11 December 2026. |
| Sign-off |   |   |   |   |   |   |   |   |   |   |
| Dog | Sign-off needed | By | Signature |   | Date |   |   |   |   |   |
| Brisk | Lead trainer | 18 Dec 2026 |   |   |   |   |   |   |   |   |
| Moss | Dr. Mills and lead trainer | Review 18 Dec 2026 |   |   |   |   |   |   |   |   |
| Tully | Dr. Mills and lead trainer | Review 11 Dec 2026 |   |   |   |   |   |   |   |   |
| Huck | Clinic: rabies renewed | 30 Oct 2026 |   |   |   |   |   |   |   |   |

**Sheet: Figures index**

| Figures index: where each figure in the report comes from |   |   |   |   |
|---|---|---|---|---|
| Value is live: it reads the cell named in "Worked out in". |   |   |   |   |
| Report page | Figure | Value | Worked out in | Source rows and method |
| 1 | Shirley Rim: Huck outdoor plots, false alerts since 10 July (0) | 0 | Detection!P55 | Trial log, field plot sessions from 13 July |
| 1 | Shirley Rim: Huck outdoor plots, empty cells since 10 July (65) | 65 | Detection!O55 | Same |
| 1, 2 | Brisk: detection rate, last 60 days | 0.7407 | Detection!N18 | Trial log + hide sheets, 11 Aug to 9 Oct |
| 1, 2 | Brisk: hits | 20 | Detection!M18 | Same |
| 1, 2 | Brisk: blind targets | 27 | Detection!L18 | Same |
| 1, 2 | Brisk: false rate | 0.0227 | Detection!Q18 | Same |
| 2 | Brisk: detection rate as logged | 0.8545 | Detection!N12 | Trial log, "Y" rows only, nothing set aside |
| 2 | Brisk: false rate as logged | 0.043 | Detection!Q12 | Same |
| 1, 2 | Huck: detection rate, last 60 days | 0.9423 | Detection!N19 | Trial log + hide sheets, 11 Aug to 9 Oct |
| 1, 2 | Huck: hits | 49 | Detection!M19 | Same |
| 1, 2 | Huck: blind targets | 52 | Detection!L19 | Same |
| 1, 2 | Huck: false rate | 0.0127 | Detection!Q19 | Same |
| 2 | Huck: detection rate as logged | 0.9423 | Detection!N13 | Trial log, "Y" rows only, nothing set aside |
| 2 | Huck: false rate as logged | 0.093 | Detection!Q13 | Same |
| 1, 2 | Moss: detection rate, last 60 days | 0.898 | Detection!N20 | Trial log + hide sheets, 11 Aug to 9 Oct |
| 1, 2 | Moss: hits | 44 | Detection!M20 | Same |
| 1, 2 | Moss: blind targets | 49 | Detection!L20 | Same |
| 1, 2 | Moss: false rate | 0.0133 | Detection!Q20 | Same |
| 2 | Moss: detection rate as logged | 0.898 | Detection!N14 | Trial log, "Y" rows only, nothing set aside |
| 2 | Moss: false rate as logged | 0.0741 | Detection!Q14 | Same |
| 1, 2 | Pika: detection rate, last 60 days | 0.9459 | Detection!N21 | Trial log + hide sheets, 11 Aug to 9 Oct |
| 1, 2 | Pika: hits | 35 | Detection!M21 | Same |
| 1, 2 | Pika: blind targets | 37 | Detection!L21 | Same |
| 1, 2 | Pika: false rate | 0 | Detection!Q21 | Same |
| 2 | Pika: detection rate as logged | 0.8235 | Detection!N15 | Trial log, "Y" rows only, nothing set aside |
| 2 | Pika: false rate as logged | 0.0575 | Detection!Q15 | Same |
| 1, 2 | Tully: detection rate, last 60 days | 0.5294 | Detection!N22 | Trial log + hide sheets, 11 Aug to 9 Oct |
| 1, 2 | Tully: hits | 27 | Detection!M22 | Same |
| 1, 2 | Tully: blind targets | 51 | Detection!L22 | Same |
| 1, 2 | Tully: false rate | 0.0122 | Detection!Q22 | Same |
| 2 | Tully: detection rate as logged | 0.5294 | Detection!N16 | Trial log, "Y" rows only, nothing set aside |
| 2 | Tully: false rate as logged | 0.0337 | Detection!Q16 | Same |
| 1 | Garrison Bench, Brisk: found | 30 | 'Garrison rates'!D5 | Survey log, Carcasses column |
| 1 | Garrison Bench, Brisk: rate | 0.73 | 'Garrison rates'!F5 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Brisk: found / rate | 41.0959 | 'Garrison rates'!G5 | Division |
| 1 | Garrison Bench, Huck: found | 36 | 'Garrison rates'!D6 | Survey log, Carcasses column |
| 1 | Garrison Bench, Huck: rate | 0.94 | 'Garrison rates'!F6 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Huck: found / rate | 38.2979 | 'Garrison rates'!G6 | Division |
| 1 | Garrison Bench, Moss: found | 33 | 'Garrison rates'!D7 | Survey log, Carcasses column |
| 1 | Garrison Bench, Moss: rate | 0.9 | 'Garrison rates'!F7 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Moss: found / rate | 36.6667 | 'Garrison rates'!G7 | Division |
| 1 | Garrison Bench, Pika, all but four days: found | 31 | 'Garrison rates'!D8 | Survey log, Carcasses column |
| 1 | Garrison Bench, Pika, all but four days: rate | 0.93 | 'Garrison rates'!F8 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Pika, all but four days: found / rate | 33.3333 | 'Garrison rates'!G8 | Division |
| 1 | Garrison Bench, Pika, 18 to 27 August: found | 1 | 'Garrison rates'!D9 | Survey log, Carcasses column |
| 1 | Garrison Bench, Pika, 18 to 27 August: rate | 0.5 | 'Garrison rates'!F9 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Pika, 18 to 27 August: found / rate | 2 | 'Garrison rates'!G9 | Division |
| 1 | Garrison Bench, Tully, to 9 June: found | 10 | 'Garrison rates'!D10 | Survey log, Carcasses column |
| 1 | Garrison Bench, Tully, to 9 June: rate | 0.94 | 'Garrison rates'!F10 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Tully, to 9 June: found / rate | 10.6383 | 'Garrison rates'!G10 | Division |
| 1 | Garrison Bench, Tully, from 16 June: found | 14 | 'Garrison rates'!D11 | Survey log, Carcasses column |
| 1 | Garrison Bench, Tully, from 16 June: rate | 0.57 | 'Garrison rates'!F11 | Trial log + hide sheets, truly blind, whole season |
| 1 | Garrison Bench, Tully, from 16 June: found / rate | 24.5614 | 'Garrison rates'!G11 | Division |
| 1 | Garrison Bench total, these rates (187) | 186.594 | 'Garrison rates'!G12 | Sum |
| 1 | Total with the trial log average (177) | 177.201 | 'Garrison rates'!G26 | Whole-log average, practice included |
| 1 | Brisk, trial log average (86%) | 0.8643 | Detection!N6 | All 548 Brisk rows |
| 1 | One rate only: Pika (91%) | 0.9057 | 'Garrison rates'!E16 | 32 found over the sum of her two lines |

… (105 more rows in the original file)

**Sheet: Brisk**

| Brisk: 2026 season record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 May to 9 October 2026. Border collie, MN, born 14 Mar 2022. Microchip 956000014402817. Handler Arjun Butler (AB), season 2. Trained signal: sit. |   |   |   |   |   |   |   |   |   |   |
| Status | CONDITIONAL |   | Not to a client site until signed. 30 blind targets set by someone other than Arjun, 30 Nov to 18 Dec 2026. Needs 26 of 30 found and a false rate of 5% or less. Signed by the lead trainer by 18 December. |   |   |   |   |   |   |   |
| Test result, 11 August to 9 October |   |   |   |   |   |   |   |   |   |   |
| Basis | Targets | Hits | Detection rate | Blanks | False alerts | False rate | Detection line |   |   |   |
| As logged | 55 | 47 | 0.8545 | 93 | 4 | 0.043 | 8 |   |   |   |
| Counted | 27 | 20 | 0.7407 | 44 | 1 | 0.0227 | 14 |   |   |   |
| 1. Weight and condition |   |   |   |   |   |   |   |   |   |   |
| Working range 19 to 20 kg (roster, set by Dr. Mills in April). Corrected = reading less 1.8 kg mat from 6 July. Body condition (BCS) is on a 9-point scale where 4 to 5 is ideal. |   |   |   |   |   |   |   |   |   |   |
| Date | Care log row | Scale reading, kg | Corrected, kg | Range low | Range high | In range? | BCS /9 |   |   |   |
| 2026-05-04 | 7 | 19.4 | 19.4 | 19 | 20 | yes | 5 |   |   |   |
| 2026-05-11 | 14 | 19.4 | 19.4 | 19 | 20 | yes |   |   |   |   |
| 2026-05-18 | 21 | 19.4 | 19.4 | 19 | 20 | yes |   |   |   |   |
| 2026-05-25 | 28 | 19.3 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-06-01 | 35 |   |   | 19 | 20 | no reading | 5 |   |   |   |
| 2026-06-08 | 42 | 19.2 | 19.2 | 19 | 20 | yes |   |   |   |   |
| 2026-06-15 | 49 | 19.3 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-06-22 | 56 | 19.3 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-06-29 | 63 | 19.3 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-07-06 | 70 | 21.2 | 19.4 | 19 | 20 | yes | 4 |   |   |   |
| 2026-07-13 | 77 | 21.1 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-07-20 | 84 | 21.2 | 19.4 | 19 | 20 | yes |   |   |   |   |
| 2026-07-27 | 91 | 21.1 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-08-03 | 98 | 21.2 | 19.4 | 19 | 20 | yes | 5 |   |   |   |
| 2026-08-10 | 105 | 21.2 | 19.4 | 19 | 20 | yes |   |   |   |   |
| 2026-08-17 | 112 | 21 | 19.2 | 19 | 20 | yes |   |   |   |   |
| 2026-08-24 | 119 | 21.1 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-08-31 | 126 | 21.1 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-09-07 | 133 | 21.1 | 19.3 | 19 | 20 | yes | 5 |   |   |   |
| 2026-09-14 | 140 | 20.9 | 19.1 | 19 | 20 | yes |   |   |   |   |
| 2026-09-21 | 147 | 21.1 | 19.3 | 19 | 20 | yes |   |   |   |   |
| 2026-09-28 | 154 | 20.9 | 19.1 | 19 | 20 | yes |   |   |   |   |
| 2026-10-05 | 161 | 21 | 19.2 | 19 | 20 | yes | 5 |   |   |   |
| May average |   |   | 19.375 |   |   |   |   |   |   |   |
| Change to 5 Oct |   |   | -0.175 | -0.009 |   |   |   |   |   |   |
| 2. Diet |   |   |   |   |   |   |   |   |   |   |
| Period |   | Food | Cups a day | kcal per cup | kcal a day | Change | Care log rows |   |   | Note |
| 1 May to 9 Oct |   | 26/16 | 2.75 | 385 | 1058.75 |   | 4 to 165 |   |   | No change all season |
| Appetite: ate all on 161 of 162 days, most on 1, some on 0. |   |   |   |   |   |   |   |   |   |   |
| 3. Health |   |   |   |   |   |   |   |   |   |   |
| Vaccines: Rabies to 2 May 2028. DHPP and leptospirosis to 20 Apr 2027 |   |   |   |   |   |   |   |   |   |   |
| Date | Clinic visit |   | Clinic kg | BCS | Finding and plan |   |   |   |   | Source |
| 2026-04-20 | Pre-season exam |   | 19.4 | 5/9 | Fit for field work. DHPP and leptospirosis vaccines given. |   |   |   |   | Clinic history PDF, page 1 |
| 2026-06-15 | Ear recheck |   | 19.3 | 5/9 | Mild yeast infection, left ear. Drops once daily for 10 days. No work restriction. |   |   |   |   | Clinic history PDF, page 1 |
| Date | Kennel record |   |   |   |   |   |   |   |   | Source |
| 2026-06-15 | Left ear drops, 15 to 24 June (10 days, rows 49 to 58) |   |   |   |   |   |   |   |   | Daily care log, Brisk row 49 |
| Stool: normal (2 to 3) all season. Monthly parasite chew given on the 1st of each month. |   |   |   |   |   |   |   |   |   |   |
| 4. Detection and behavior |   |   |   |   |   |   |   |   |   |   |
| Source | What was noted |   |   |   |   |   |   |   |   |   |
| Care 126 | 31 Aug, hides set by Ngozi: "A bit lost today, kept checking in with me." 1 of 3 found |   |   |   |   |   |   |   |   |   |
| Care 137 | 11 Sep, hides set by Arjun: "Perfect score" |   |   |   |   |   |   |   |   |   |
| Care 140 | 14 Sep, hides set by David, indoors: "Off day." He found 3 of 3 and sat at tin B-07 |   |   |   |   |   |   |   |   |   |
| Care 158 | 2 Oct, hides set by David: "Off day again, watched me the whole line" |   |   |   |   |   |   |   |   |   |
| Trial 337, 541, 2032 | Misses noted "looked to me for help" (22 May, 5 Jun, 31 Aug) |   |   |   |   |   |   |   |   |   |
| Trial 973, 1011, 1419 | Misses noted "checked, looked at me, moved on" (29 Jun, 1 Jul, 27 Jul) |   |   |   |   |   |   |   |   |   |
| Trial 1739, 1806, 2511 | At tin B-07 with the key known: "started to sit, told him leave it" |   |   |   |   |   |   |   |   |   |
| Session | Date | Setup | Hides set by | Logged blind | Blind in fact | Targets | Hits | Blanks | False alerts | Set aside? |
| T26-001 | 2026-05-04 | Field plot | DG | Y | Y | 3 | 2 | 5 | 0 |   |
| T26-002 | 2026-05-06 | Line-up | DG | N | N | 3 | 3 | 7 | 0 | Practice, never counted |
| T26-003 | 2026-05-08 | Line-up | DG | Y | Y | 3 | 3 | 7 | 0 |   |

… (79 more rows in the original file)

(1 chart on this sheet)

**Sheet: Huck**

| Huck: 2026 season record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 May to 9 October 2026. Labrador retriever, MN, born 2 May 2018. Microchip 956000011873350. Handler Terry Garza (TG), season 6. Trained signal: sit. |   |   |   |   |   |   |   |   |   |   |
| Status | CLEARED |   | Rabies must be renewed by 30 October 2026 or he does not travel. |   |   |   |   |   |   |   |
| Test result, 11 August to 9 October |   |   |   |   |   |   |   |   |   |   |
| Basis | Targets | Hits | Detection rate | Blanks | False alerts | False rate | Detection line |   |   |   |
| As logged | 52 | 49 | 0.9423 | 86 | 8 | 0.093 | 9 |   |   |   |
| Counted | 52 | 49 | 0.9423 | 79 | 1 | 0.0127 | 15 |   |   |   |
| 1. Weight and condition |   |   |   |   |   |   |   |   |   |   |
| Working range 30.5 to 32 kg (roster, set by Dr. Mills in April). Corrected = reading less 1.8 kg mat from 6 July. Body condition (BCS) is on a 9-point scale where 4 to 5 is ideal. |   |   |   |   |   |   |   |   |   |   |
| Date | Care log row | Scale reading, kg | Corrected, kg | Range low | Range high | In range? | BCS /9 |   |   |   |
| 2026-05-04 | 7 | 31.3 | 31.3 | 30.5 | 32 | yes | 5 |   |   |   |
| 2026-05-11 | 14 | 31.4 | 31.4 | 30.5 | 32 | yes |   |   |   |   |
| 2026-05-18 | 21 | 31.3 | 31.3 | 30.5 | 32 | yes |   |   |   |   |
| 2026-05-25 | 28 | 31.2 | 31.2 | 30.5 | 32 | yes |   |   |   |   |
| 2026-06-01 | 35 | 31.3 | 31.3 | 30.5 | 32 | yes | 5 |   |   |   |
| 2026-06-08 | 42 | 31.3 | 31.3 | 30.5 | 32 | yes |   |   |   |   |
| 2026-06-15 | 49 | 31.4 | 31.4 | 30.5 | 32 | yes |   |   |   |   |
| 2026-06-22 | 56 | 31.3 | 31.3 | 30.5 | 32 | yes |   |   |   |   |
| 2026-06-29 | 63 | 31.3 | 31.3 | 30.5 | 32 | yes |   |   |   |   |
| 2026-07-06 | 70 | 33.1 | 31.3 | 30.5 | 32 | yes | 5 |   |   |   |
| 2026-07-13 | 77 | 33 | 31.2 | 30.5 | 32 | yes |   |   |   |   |
| 2026-07-20 | 84 | 33 | 31.2 | 30.5 | 32 | yes |   |   |   |   |
| 2026-07-27 | 91 | 32.9 | 31.1 | 30.5 | 32 | yes |   |   |   |   |
| 2026-08-03 | 98 | 33 | 31.2 | 30.5 | 32 | yes | 5 |   |   |   |
| 2026-08-10 | 105 | 32.9 | 31.1 | 30.5 | 32 | yes |   |   |   |   |
| 2026-08-17 | 112 |   |   | 30.5 | 32 | no reading |   |   |   |   |
| 2026-08-24 | 119 | 32.8 | 31 | 30.5 | 32 | yes |   |   |   |   |
| 2026-08-31 | 126 | 32.9 | 31.1 | 30.5 | 32 | yes |   |   |   |   |
| 2026-09-07 | 133 | 32.9 | 31.1 | 30.5 | 32 | yes | 5 |   |   |   |
| 2026-09-14 | 140 | 32.8 | 31 | 30.5 | 32 | yes |   |   |   |   |
| 2026-09-21 | 147 | 33 | 31.2 | 30.5 | 32 | yes |   |   |   |   |
| 2026-09-28 | 154 | 33 | 31.2 | 30.5 | 32 | yes |   |   |   |   |
| 2026-10-05 | 161 | 33 | 31.2 | 30.5 | 32 | yes | 5 |   |   |   |
| May average |   |   | 31.3 |   |   |   |   |   |   |   |
| Change to 5 Oct |   |   | -0.1 | -0.0032 |   |   |   |   |   |   |
| 2. Diet |   |   |   |   |   |   |   |   |   |   |
| Period |   | Food | Cups a day | kcal per cup | kcal a day | Change | Care log rows |   |   | Note |
| 1 May to 12 Jul |   | 30/20 old | 3.5 | 478 | 1673 |   | 4 to 76 |   |   |   |
| 13 Jul to 9 Oct |   | 30/20 new | 4.25 | 391 | 1661.75 | -0.0067 | 77 to 165 |   |   | Terry raised the ration the day the new pallet was opened (row 77) |
| Appetite: ate all on 160 of 162 days, most on 2, some on 0. |   |   |   |   |   |   |   |   |   |   |
| 3. Health |   |   |   |   |   |   |   |   |   |   |
| Vaccines: RABIES EXPIRES 3 NOV 2026. DHPP and leptospirosis to 20 Apr 2027 |   |   |   |   |   |   |   |   |   |   |
| Date | Clinic visit |   | Clinic kg | BCS | Finding and plan |   |   |   |   | Source |
| 2026-04-20 | Pre-season exam |   | 31.4 | 5/9 | Fit for field work. Right elbow slightly stiff, no pain. Senior bloodwork suggested for fall. |   |   |   |   | Clinic history PDF, page 2 |
| 2026-09-22 | Senior wellness, ear |   | 31.2 | 5/9 | Mild right ear infection, drops 7 days. Told of the 6 August heat incident. Exam normal, gait normal. Bloods back 28 Sep: all within range, including CK 142 U/L, creatinine 1.1, ALT 48. |   |   |   |   | Clinic history PDF, page 2 |
| Date | Kennel record |   |   |   |   |   |   |   |   | Source |
| 2026-08-06 | Overheated on survey. 105.6 F at 12:15, 103.9 at 12:25, 102.4 at 12:35. Air 89 F. Cooled on site, alert throughout |   |   |   |   |   |   |   |   | Daily care log, Huck row 101 |
| 2026-08-07 | Rested. 101.4 F at 7 am, normal in himself |   |   |   |   |   |   |   |   | Daily care log, Huck row 102 |
| 2026-09-22 | Right ear drops, 22 to 28 September (7 days, rows 148 to 154) |   |   |   |   |   |   |   |   | Daily care log, Huck row 148 |
| Stool: normal (2 to 3) all season. Monthly parasite chew given on the 1st of each month. |   |   |   |   |   |   |   |   |   |   |
| 4. Detection and behavior |   |   |   |   |   |   |   |   |   |   |
| Source | What was noted |   |   |   |   |   |   |   |   |   |
| Care 77 | New 30/20 kibble noticed as lighter. Ration raised from 3.5 to 4.25 cups |   |   |   |   |   |   |   |   |   |
| Care 109 | First false alert of the late-season run (tin B-07) |   |   |   |   |   |   |   |   |   |
| Care 130 | "Another false in the line-up. Adamant about it" (tin B-07) |   |   |   |   |   |   |   |   |   |
| Care 147 | Terry set the hides, so ran Huck as practice and logged "N" |   |   |   |   |   |   |   |   |   |
| Session | Date | Setup | Hides set by | Logged blind | Blind in fact | Targets | Hits | Blanks | False alerts | Set aside? |
| T26-001 | 2026-05-04 | Field plot | DG | Y | Y | 3 | 3 | 5 | 1 |   |
| T26-002 | 2026-05-06 | Line-up | DG | N | N | 3 | 3 | 7 | 0 | Practice, never counted |
| T26-003 | 2026-05-08 | Line-up | DG | Y | Y | 3 | 2 | 7 | 0 |   |

… (80 more rows in the original file)

(1 chart on this sheet)

**Sheet: Moss**

| Moss: 2026 season record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 May to 9 October 2026. German shorthaired pointer, MN, born 20 Jun 2021. Microchip 956000013560924. Handler Ngozi Gordon (NG), season 3. Trained signal: sit. |   |   |   |   |   |   |   |   |   |   |
| Status | HOLD (medical) |   | Lifted only by Dr. Mills and the lead trainer. Review 18 December 2026. |   |   |   |   |   |   |   |
| Test result, 11 August to 9 October |   |   |   |   |   |   |   |   |   |   |
| Basis | Targets | Hits | Detection rate | Blanks | False alerts | False rate | Detection line |   |   |   |
| As logged | 49 | 44 | 0.898 | 81 | 6 | 0.0741 | 10 |   |   |   |
| Counted | 49 | 44 | 0.898 | 75 | 1 | 0.0133 | 16 |   |   |   |
| 1. Weight and condition |   |   |   |   |   |   |   |   |   |   |
| Working range 28 to 29 kg (roster, set by Dr. Mills in April). Corrected = reading less 1.8 kg mat from 6 July. Body condition (BCS) is on a 9-point scale where 4 to 5 is ideal. |   |   |   |   |   |   |   |   |   |   |
| Date | Care log row | Scale reading, kg | Corrected, kg | Range low | Range high | In range? | BCS /9 |   |   |   |
| 2026-05-04 | 7 | 28.4 | 28.4 | 28 | 29 | yes | 5 |   |   |   |
| 2026-05-11 | 14 | 28.5 | 28.5 | 28 | 29 | yes |   |   |   |   |
| 2026-05-18 | 21 | 28.4 | 28.4 | 28 | 29 | yes |   |   |   |   |
| 2026-05-25 | 28 | 28.6 | 28.6 | 28 | 29 | yes |   |   |   |   |
| 2026-06-01 | 35 | 28.6 | 28.6 | 28 | 29 | yes | 5 |   |   |   |
| 2026-06-08 | 42 | 28.6 | 28.6 | 28 | 29 | yes |   |   |   |   |
| 2026-06-15 | 49 | 28.5 | 28.5 | 28 | 29 | yes |   |   |   |   |
| 2026-06-22 | 56 | 28.3 | 28.3 | 28 | 29 | yes |   |   |   |   |
| 2026-06-29 | 63 | 28.4 | 28.4 | 28 | 29 | yes |   |   |   |   |
| 2026-07-06 | 70 | 30.2 | 28.4 | 28 | 29 | yes | 5 |   |   |   |
| 2026-07-13 | 77 | 30.3 | 28.5 | 28 | 29 | yes |   |   |   |   |
| 2026-07-20 | 84 | 30 | 28.2 | 28 | 29 | yes |   |   |   |   |
| 2026-07-27 | 91 | 29.8 | 28 | 28 | 29 | yes |   |   |   |   |
| 2026-08-03 | 98 | 29.6 | 27.8 | 28 | 29 | below | 4 |   |   |   |
| 2026-08-10 | 105 | 29.3 | 27.5 | 28 | 29 | below |   |   |   |   |
| 2026-08-17 | 112 | 29 | 27.2 | 28 | 29 | below |   |   |   |   |
| 2026-08-24 | 119 | 28.8 | 27 | 28 | 29 | below |   |   |   |   |
| 2026-08-31 | 126 | 28.8 | 27 | 28 | 29 | below |   |   |   |   |
| 2026-09-07 | 133 | 28.5 | 26.7 | 28 | 29 | below | 4 |   |   |   |
| 2026-09-14 | 140 | 28.2 | 26.4 | 28 | 29 | below |   |   |   |   |
| 2026-09-21 | 147 |   |   | 28 | 29 | no reading |   |   |   |   |
| 2026-09-28 | 154 | 27.9 | 26.1 | 28 | 29 | below |   |   |   |   |
| 2026-10-05 | 161 | 27.6 | 25.8 | 28 | 29 | below | 4 |   |   |   |
| May average |   |   | 28.475 |   |   |   |   |   |   |   |
| Change to 5 Oct |   |   | -2.675 | -0.0939 |   |   |   |   |   |   |
| 2. Diet |   |   |   |   |   |   |   |   |   |   |
| Period |   | Food | Cups a day | kcal per cup | kcal a day | Change | Care log rows |   |   | Note |
| 1 May to 12 Jul |   | 30/20 old | 4 | 478 | 1912 |   | 4 to 76 |   |   | Survey days: nothing in the morning, 4 cups at supper |
| 13 Jul to 9 Oct |   | 30/20 new | 4 | 391 | 1564 | -0.182 | 77 to 165 |   |   | Cups not changed when the food changed. Survey days still fed only at supper |
| Appetite: ate all on 162 of 162 days, most on 0, some on 0. |   |   |   |   |   |   |   |   |   |   |
| 3. Health |   |   |   |   |   |   |   |   |   |   |
| Vaccines: Rabies to 28 Apr 2028. DHPP and leptospirosis to 21 Apr 2027 |   |   |   |   |   |   |   |   |   |   |
| Date | Clinic visit |   | Clinic kg | BCS | Finding and plan |   |   |   |   | Source |
| 2026-04-21 | Pre-season exam |   | 28.6 | 5/9 | Fit for field work. Working weight 28 to 29 kg. |   |   |   |   | Clinic history PDF, page 3 |
| 2026-06-08 | Ear, foreign body |   | 28.5 | 5/9 | Grass awn removed from left ear under light sedation. |   |   |   |   | Clinic history PDF, page 3 |
| 2026-09-03 | Laceration |   | 26.9 | 3/9 | Cut pad, right front. Rest 7 days. "Body condition low for this dog." Ribs, spine and hip bones visible. Asked for kennel weights and a call if weight is dropping. |   |   |   |   | Clinic history PDF, page 3 |
| Date | Kennel record |   |   |   |   |   |   |   |   | Source |
| 2026-06-08 | Grass awn removed at clinic |   |   |   |   |   |   |   |   | Daily care log, Moss row 42 |
| 2026-09-02 | Cut right front pad on gravel |   |   |   |   |   |   |   |   | Daily care log, Moss row 128 |
| 2026-09-03 | Pad dressing 3 to 8 September, rest one week (rows 129 to 134) |   |   |   |   |   |   |   |   | Daily care log, Moss row 129 |
| 2026-09-10 | First weak episode, on survey. About 3 hours in: "went wobbly behind, glassy, sat down on me." 102.7 F. Carried to truck, given biscuit, well in 10 minutes |   |   |   |   |   |   |   |   | Daily care log, Moss row 136 |
| 2026-09-29 | Second weak episode, on survey. "Legs went again for a minute near the end, trembly. Better once he had some kibble." 102.1 F |   |   |   |   |   |   |   |   | Daily care log, Moss row 155 |
| Stool: normal (2 to 3) all season. Monthly parasite chew given on the 1st of each month. |   |   |   |   |   |   |   |   |   |   |
| 4. Detection and behavior |   |   |   |   |   |   |   |   |   |   |
| Source | What was noted |   |   |   |   |   |   |   |   |   |
| Care 79 | Licks the bowl and looks for more |   |   |   |   |   |   |   |   |   |
| Care 100 | Cleaned his bowl in a minute flat, then went round the others |   |   |   |   |   |   |   |   |   |
| Care 114 | Into the treat pouch again |   |   |   |   |   |   |   |   |   |
| Care 126 | "Hip bones easier to find than they were, weight holding though" |   |   |   |   |   |   |   |   |   |
| Care 140 | Took the harness in one hole |   |   |   |   |   |   |   |   |   |

… (86 more rows in the original file)

(1 chart on this sheet)

**Sheet: Pika**

| Pika: 2026 season record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 May to 9 October 2026. English springer spaniel, FS, born 8 Feb 2023. Microchip 956000015127746. Handler Logan Pruitt (LP), season 2. Trained signal: sit. |   |   |   |   |   |   |   |   |   |   |
| Status | CLEARED |   | No condition. |   |   |   |   |   |   |   |
| Test result, 11 August to 9 October |   |   |   |   |   |   |   |   |   |   |
| Basis | Targets | Hits | Detection rate | Blanks | False alerts | False rate | Detection line |   |   |   |
| As logged | 51 | 42 | 0.8235 | 87 | 5 | 0.0575 | 11 |   |   |   |
| Counted | 37 | 35 | 0.9459 | 60 | 0 | 0 | 17 |   |   |   |
| 1. Weight and condition |   |   |   |   |   |   |   |   |   |   |
| Working range 17.5 to 18.5 kg (roster, set by Dr. Mills in April). Corrected = reading less 1.8 kg mat from 6 July. Body condition (BCS) is on a 9-point scale where 4 to 5 is ideal. |   |   |   |   |   |   |   |   |   |   |
| Date | Care log row | Scale reading, kg | Corrected, kg | Range low | Range high | In range? | BCS /9 |   |   |   |
| 2026-05-04 | 7 | 18.2 | 18.2 | 17.5 | 18.5 | yes | 5 |   |   |   |
| 2026-05-11 | 14 | 18.2 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-05-18 | 21 | 18.1 | 18.1 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-05-25 | 28 | 18.2 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-06-01 | 35 | 18.1 | 18.1 | 17.5 | 18.5 | yes | 5 |   |   |   |
| 2026-06-08 | 42 | 18.2 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-06-15 | 49 | 18.2 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-06-22 | 56 | 18.2 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-06-29 | 63 | 18.2 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-07-06 | 70 | 20 | 18.2 | 17.5 | 18.5 | yes | 5 |   |   |   |
| 2026-07-13 | 77 | 19.9 | 18.1 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-07-20 | 84 | 20.1 | 18.3 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-07-27 | 91 | 20 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-08-03 | 98 | 19.9 | 18.1 | 17.5 | 18.5 | yes | 4 |   |   |   |
| 2026-08-10 | 105 | 19.9 | 18.1 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-08-17 | 112 | 19.7 | 17.9 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-08-24 | 119 | 19.5 | 17.7 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-08-31 | 126 | 19.7 | 17.9 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-09-07 | 133 | 19.8 | 18 | 17.5 | 18.5 | yes | 5 |   |   |   |
| 2026-09-14 | 140 | 20 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-09-21 | 147 | 20 | 18.2 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-09-28 | 154 | 19.9 | 18.1 | 17.5 | 18.5 | yes |   |   |   |   |
| 2026-10-05 | 161 | 19.9 | 18.1 | 17.5 | 18.5 | yes | 5 |   |   |   |
| May average |   |   | 18.175 |   |   |   |   |   |   |   |
| Change to 5 Oct |   |   | -0.075 | -0.0041 |   |   |   |   |   |   |
| 2. Diet |   |   |   |   |   |   |   |   |   |   |
| Period |   | Food | Cups a day | kcal per cup | kcal a day | Change | Care log rows |   |   | Note |
| 1 May to 9 Oct |   | 26/16 | 2.5 | 385 | 962.5 |   | 4 to 165 |   |   | Off her food 10 to 13 Aug (giardia) |
| Appetite: ate all on 154 of 162 days, most on 4, some on 4. |   |   |   |   |   |   |   |   |   |   |
| 3. Health |   |   |   |   |   |   |   |   |   |   |
| Vaccines: Rabies to 17 Jun 2027. DHPP and leptospirosis to 21 Apr 2027 |   |   |   |   |   |   |   |   |   |   |
| Date | Clinic visit |   | Clinic kg | BCS | Finding and plan |   |   |   |   | Source |
| 2026-04-21 | Pre-season exam |   | 18.1 | 5/9 | Fit for field work. |   |   |   |   | Clinic history PDF, page 4 |
| 2026-08-12 | Diarrhea 3 days |   | 18 | 5/9 | Giardia positive. Metronidazole 450 mg (25 mg/kg) every 12 hours for 7 days, fenbendazole 900 mg daily for 5 days. Off work until stool is formed. |   |   |   |   | Clinic history PDF, page 4 |
| 2026-08-26 | Recheck |   | 17.9 | 5/9 | Stool normal 10 days. Giardia negative. Resolved. |   |   |   |   | Clinic history PDF, page 4 |
| Date | Kennel record |   |   |   |   |   |   |   |   | Source |
| 2026-08-10 | Loose stool with mucus (score 6) |   |   |   |   |   |   |   |   | Daily care log, Pika row 105 |
| 2026-08-11 | Stool 7. Pulled from survey |   |   |   |   |   |   |   |   | Daily care log, Pika row 106 |
| 2026-08-12 | First metronidazole dose, evening. Fenbendazole 12 to 16 August |   |   |   |   |   |   |   |   | Daily care log, Pika row 107 |
| 2026-08-15 | Stool back to 3 |   |   |   |   |   |   |   |   | Daily care log, Pika row 110 |
| 2026-08-19 | Last metronidazole dose, morning |   |   |   |   |   |   |   |   | Daily care log, Pika row 114 |
| 2026-08-26 | Clinic recheck negative |   |   |   |   |   |   |   |   | Daily care log, Pika row 121 |
| Stool: 4 to 7 on 10 to 14 August (rows 105 to 109), otherwise 2 to 3. Monthly parasite chew given on the 1st of each month. |   |   |   |   |   |   |   |   |   |   |
| 4. Detection and behavior |   |   |   |   |   |   |   |   |   |   |
| Source | What was noted |   |   |   |   |   |   |   |   |   |
| Care 116 | 21 Aug: "Keen enough but not finding much" |   |   |   |   |   |   |   |   |   |
| Care 120 | 25 Aug survey: "Good energy today. Nothing to find out there" (a carcass was at T-29) |   |   |   |   |   |   |   |   |   |
| Trial 1794 | 19 Aug: "walked over the top of it" |   |   |   |   |   |   |   |   |   |
| Trial 2000 | 28 Aug: "no change in behavior at all" |   |   |   |   |   |   |   |   |   |
| Care 130 | 4 Sep: "That is more like her" |   |   |   |   |   |   |   |   |   |

… (85 more rows in the original file)

(1 chart on this sheet)

**Sheet: Tully**

| Tully: 2026 season record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 May to 9 October 2026. Labrador cross, FS, born 11 Apr 2020. Microchip 956000012984403. Handler Dakota Stewart (DS), season 4. Trained signal: sit. |   |   |   |   |   |   |   |   |   |   |
| Status | HOLD (medical) |   | Lifted only by Dr. Mills and the lead trainer. Review 11 December 2026. |   |   |   |   |   |   |   |
| Test result, 11 August to 9 October |   |   |   |   |   |   |   |   |   |   |
| Basis | Targets | Hits | Detection rate | Blanks | False alerts | False rate | Detection line |   |   |   |
| As logged | 51 | 27 | 0.5294 | 89 | 3 | 0.0337 | 12 |   |   |   |
| Counted | 51 | 27 | 0.5294 | 82 | 1 | 0.0122 | 18 |   |   |   |
| 1. Weight and condition |   |   |   |   |   |   |   |   |   |   |
| Working range 26.5 to 27.5 kg (roster, set by Dr. Mills in April). Corrected = reading less 1.8 kg mat from 6 July. Body condition (BCS) is on a 9-point scale where 4 to 5 is ideal. |   |   |   |   |   |   |   |   |   |   |
| Date | Care log row | Scale reading, kg | Corrected, kg | Range low | Range high | In range? | BCS /9 |   |   |   |
| 2026-05-04 | 7 | 27.2 | 27.2 | 26.5 | 27.5 | yes | 5 |   |   |   |
| 2026-05-11 | 14 | 27.3 | 27.3 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-05-18 | 21 | 27.4 | 27.4 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-05-25 | 28 | 27.4 | 27.4 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-06-01 | 35 | 27.4 | 27.4 | 26.5 | 27.5 | yes | 5 |   |   |   |
| 2026-06-08 | 42 | 27.5 | 27.5 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-06-15 | 49 | 27.5 | 27.5 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-06-22 | 56 | 27.5 | 27.5 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-06-29 | 63 | 27.5 | 27.5 | 26.5 | 27.5 | yes |   |   |   |   |
| 2026-07-06 | 70 | 29.4 | 27.6 | 26.5 | 27.5 | ABOVE | 5 |   |   |   |
| 2026-07-13 | 77 | 29.4 | 27.6 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-07-20 | 84 |   |   | 26.5 | 27.5 | no reading |   |   |   |   |
| 2026-07-27 | 91 | 29.5 | 27.7 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-08-03 | 98 | 29.8 | 28 | 26.5 | 27.5 | ABOVE | 5 |   |   |   |
| 2026-08-10 | 105 | 29.8 | 28 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-08-17 | 112 | 29.8 | 28 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-08-24 | 119 | 29.9 | 28.1 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-08-31 | 126 | 29.8 | 28 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-09-07 | 133 | 29.9 | 28.1 | 26.5 | 27.5 | ABOVE | 6 |   |   |   |
| 2026-09-14 | 140 | 30 | 28.2 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-09-21 | 147 | 30.2 | 28.4 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-09-28 | 154 | 30.1 | 28.3 | 26.5 | 27.5 | ABOVE |   |   |   |   |
| 2026-10-05 | 161 | 30.2 | 28.4 | 26.5 | 27.5 | ABOVE | 6 |   |   |   |
| May average |   |   | 27.325 |   |   |   |   |   |   |   |
| Change to 5 Oct |   |   | 1.075 | 0.0393 |   |   |   |   |   |   |
| 2. Diet |   |   |   |   |   |   |   |   |   |   |
| Period |   | Food | Cups a day | kcal per cup | kcal a day | Change | Care log rows |   |   | Note |
| 1 May to 9 Oct |   | 26/16 | 3.25 | 385 | 1251.25 |   | 4 to 165 |   |   | No change all season |
| Appetite: ate all on 161 of 162 days, most on 1, some on 0. |   |   |   |   |   |   |   |   |   |   |
| 3. Health |   |   |   |   |   |   |   |   |   |   |
| Vaccines: Rabies to 22 Apr 2029. DHPP and leptospirosis to 22 Apr 2027 |   |   |   |   |   |   |   |   |   |   |
| Date | Clinic visit |   | Clinic kg | BCS | Finding and plan |   |   |   |   | Source |
| 2026-04-22 | Pre-season exam |   | 27.1 | 5/9 | Fit for field work. Comfortable range all limbs. |   |   |   |   | Clinic history PDF, page 5 |
| 2026-07-17 | Torn dewclaw |   | 27.8 | 5/9 | Left front dewclaw removed. "Tense over rump, resents R hip extension and pressure over the low back." Not pursued that day. Carprofen 100 mg daily for 14 days. "Bring up hind end if handler sees anything." |   |   |   |   | Clinic history PDF, page 5 |
| 2026-07-31 | Recheck |   | 27.8 | 5/9 | Healed. Last carprofen the day before. "Hind limbs handled without complaint." Full duty. |   |   |   |   | Clinic history PDF, page 5 |
| Date | Kennel record |   |   |   |   |   |   |   |   | Source |
| 2026-06-16 | Needed a boost into the truck box |   |   |   |   |   |   |   |   | Daily care log, Tully row 50 |
| 2026-07-02 | Slow getting up after the drive home |   |   |   |   |   |   |   |   | Daily care log, Tully row 66 |
| 2026-07-09 | Boosted in again |   |   |   |   |   |   |   |   | Daily care log, Tully row 73 |
| 2026-07-14 | Bunny-hopped up the kennel steps |   |   |   |   |   |   |   |   | Daily care log, Tully row 78 |
| 2026-07-17 | Tore left front dewclaw. Carprofen 17 to 30 July (14 doses, rows 81 to 94) |   |   |   |   |   |   |   |   | Daily care log, Tully row 81 |
| 2026-07-24 | On carprofen: jumped into the truck box on her own |   |   |   |   |   |   |   |   | Daily care log, Tully row 88 |
| 2026-07-28 | On carprofen: "Full of beans, tearing round the yard" |   |   |   |   |   |   |   |   | Daily care log, Tully row 92 |
| 2026-08-20 | Would not jump up, lifted into the box |   |   |   |   |   |   |   |   | Daily care log, Tully row 115 |
| 2026-09-16 | Lies down with a thump. Stiff first thing |   |   |   |   |   |   |   |   | Daily care log, Tully row 142 |
| 2026-09-25 | Grumbled when her back end was tucked under |   |   |   |   |   |   |   |   | Daily care log, Tully row 151 |
| 2026-10-06 | Two feet on the bumper, waited for the lift |   |   |   |   |   |   |   |   | Daily care log, Tully row 162 |
| 2026-10-07 | Taking the steps one at a time |   |   |   |   |   |   |   |   | Daily care log, Tully row 163 |
| Stool: normal (2 to 3) all season. Monthly parasite chew given on the 1st of each month. |   |   |   |   |   |   |   |   |   |   |
| 4. Detection and behavior |   |   |   |   |   |   |   |   |   |   |

… (92 more rows in the original file)

(1 chart on this sheet)

**Sheet: Detection**

| Detection: every rate in the report, with the filters that produce it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line counts rows in Trial data that match the filters in columns C to J. \* means any. Hits and false alerts are the "Alert" calls. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | What it is | Dog | From | To | Logged blind | Blind in fact | Hides set by | Setup | Bad tin B-07 | Pika drug days | Targets | Hits | Detection rate | Blanks | False alerts |
| A. All trials in the log, practice included (what was used for the client last year) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | Whole log | Brisk | 2026-05-01 | 2026-10-09 | \* | \* | \* | \* | \* | \* | 199 | 172 | 0.8643 | 349 | 10 |
| 3 | Whole log | Huck | 2026-05-01 | 2026-10-09 | \* | \* | \* | \* | \* | \* | 197 | 188 | 0.9543 | 351 | 16 |
| 4 | Whole log | Moss | 2026-05-01 | 2026-10-09 | \* | \* | \* | \* | \* | \* | 198 | 184 | 0.9293 | 344 | 14 |
| 5 | Whole log | Pika | 2026-05-01 | 2026-10-09 | \* | \* | \* | \* | \* | \* | 200 | 180 | 0.9 | 352 | 12 |
| 6 | Whole log | Tully | 2026-05-01 | 2026-10-09 | \* | \* | \* | \* | \* | \* | 198 | 141 | 0.7121 | 346 | 7 |
| B. As logged "blind", last 60 days, nothing set aside |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | Logged blind, status period | Brisk | 2026-08-11 | 2026-10-09 | Y | \* | \* | \* | \* | \* | 55 | 47 | 0.8545 | 93 | 4 |
| 9 | Logged blind, status period | Huck | 2026-08-11 | 2026-10-09 | Y | \* | \* | \* | \* | \* | 52 | 49 | 0.9423 | 86 | 8 |
| 10 | Logged blind, status period | Moss | 2026-08-11 | 2026-10-09 | Y | \* | \* | \* | \* | \* | 49 | 44 | 0.898 | 81 | 6 |
| 11 | Logged blind, status period | Pika | 2026-08-11 | 2026-10-09 | Y | \* | \* | \* | \* | \* | 51 | 42 | 0.8235 | 87 | 5 |
| 12 | Logged blind, status period | Tully | 2026-08-11 | 2026-10-09 | Y | \* | \* | \* | \* | \* | 51 | 27 | 0.5294 | 89 | 3 |
| C. STATUS TEST: truly blind, last 60 days, bad tin and Pika's drug days set aside |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | Counted for status | Brisk | 2026-08-11 | 2026-10-09 | \* | Y | \* | \* | N | N | 27 | 20 | 0.7407 | 44 | 1 |
| 15 | Counted for status | Huck | 2026-08-11 | 2026-10-09 | \* | Y | \* | \* | N | N | 52 | 49 | 0.9423 | 79 | 1 |
| 16 | Counted for status | Moss | 2026-08-11 | 2026-10-09 | \* | Y | \* | \* | N | N | 49 | 44 | 0.898 | 75 | 1 |
| 17 | Counted for status | Pika | 2026-08-11 | 2026-10-09 | \* | Y | \* | \* | N | N | 37 | 35 | 0.9459 | 60 | 0 |
| 18 | Counted for status | Tully | 2026-08-11 | 2026-10-09 | \* | Y | \* | \* | N | N | 51 | 27 | 0.5294 | 82 | 1 |
| D. Whole season, truly blind, bad tin and Pika's drug days set aside |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | Counted, whole season | Brisk | 2026-05-01 | 2026-10-09 | \* | Y | \* | \* | N | N | 88 | 64 | 0.7273 | 149 | 7 |
| 21 | Counted, whole season | Huck | 2026-05-01 | 2026-10-09 | \* | Y | \* | \* | N | N | 124 | 117 | 0.9435 | 209 | 5 |
| 22 | Counted, whole season | Moss | 2026-05-01 | 2026-10-09 | \* | Y | \* | \* | N | N | 124 | 112 | 0.9032 | 206 | 5 |
| 23 | Counted, whole season | Pika | 2026-05-01 | 2026-10-09 | \* | Y | \* | \* | N | N | 112 | 104 | 0.9286 | 191 | 3 |
| 24 | Counted, whole season | Tully | 2026-05-01 | 2026-10-09 | \* | Y | \* | \* | N | N | 124 | 86 | 0.6935 | 209 | 4 |
| E. Same as D, outdoor field plots only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 | Counted, field plots | Brisk | 2026-05-01 | 2026-10-09 | \* | Y | \* | Field plot | N | N | 48 | 35 | 0.7292 | 72 | 3 |
| 27 | Counted, field plots | Huck | 2026-05-01 | 2026-10-09 | \* | Y | \* | Field plot | N | N | 64 | 60 | 0.9375 | 96 | 3 |
| 28 | Counted, field plots | Moss | 2026-05-01 | 2026-10-09 | \* | Y | \* | Field plot | N | N | 71 | 67 | 0.9437 | 105 | 2 |
| 29 | Counted, field plots | Pika | 2026-05-01 | 2026-10-09 | \* | Y | \* | Field plot | N | N | 67 | 62 | 0.9254 | 101 | 3 |
| 30 | Counted, field plots | Tully | 2026-05-01 | 2026-10-09 | \* | Y | \* | Field plot | N | N | 64 | 48 | 0.75 | 96 | 3 |
| F. Same as D, indoor line-ups only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 | Counted, line-ups | Brisk | 2026-05-01 | 2026-10-09 | \* | Y | \* | Line-up | N | N | 40 | 29 | 0.725 | 77 | 4 |
| 33 | Counted, line-ups | Huck | 2026-05-01 | 2026-10-09 | \* | Y | \* | Line-up | N | N | 60 | 57 | 0.95 | 113 | 2 |
| 34 | Counted, line-ups | Moss | 2026-05-01 | 2026-10-09 | \* | Y | \* | Line-up | N | N | 53 | 45 | 0.8491 | 101 | 3 |
| 35 | Counted, line-ups | Pika | 2026-05-01 | 2026-10-09 | \* | Y | \* | Line-up | N | N | 45 | 42 | 0.9333 | 90 | 0 |
| 36 | Counted, line-ups | Tully | 2026-05-01 | 2026-10-09 | \* | Y | \* | Line-up | N | N | 60 | 38 | 0.6333 | 113 | 1 |
| G. Brisk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 | Truly blind, May and June | Brisk | 2026-05-01 | 2026-06-30 | \* | Y | \* | \* | \* | \* | 45 | 32 | 0.7111 | 77 | 5 |
| 39 | Truly blind, since 1 July | Brisk | 2026-07-01 | 2026-10-09 | \* | Y | \* | \* | \* | \* | 43 | 32 | 0.7442 | 75 | 5 |
| 40 | As logged blind, since 1 July | Brisk | 2026-07-01 | 2026-10-09 | Y | \* | \* | \* | \* | \* | 83 | 71 | 0.8554 | 145 | 5 |
| 41 | Logged blind but Arjun set the hides | Brisk | 2026-05-01 | 2026-10-09 | Y | \* | AB | \* | \* | \* | 40 | 39 | 0.975 | 70 | 0 |
| 42 | Practice runs, layout known | Brisk | 2026-05-01 | 2026-10-09 | N | \* | \* | \* | \* | \* | 71 | 69 | 0.9718 | 127 | 0 |
| 43 | Huck, layouts Arjun set, since 1 July | Huck | 2026-07-01 | 2026-10-09 | \* | Y | AB | \* | \* | N | 40 | 39 | 0.975 | 70 | 6 |
| 44 | Huck, layouts others set, since 1 July | Huck | 2026-07-01 | 2026-10-09 | \* | Y | &lt;&gt;AB | \* | \* | N | 39 | 37 | 0.9487 | 69 | 4 |
| 45 | Moss, layouts Arjun set, since 1 July | Moss | 2026-07-01 | 2026-10-09 | \* | Y | AB | \* | \* | N | 37 | 33 | 0.8919 | 63 | 3 |
| 46 | Moss, layouts others set, since 1 July | Moss | 2026-07-01 | 2026-10-09 | \* | Y | &lt;&gt;AB | \* | \* | N | 43 | 38 | 0.8837 | 75 | 4 |
| 47 | Pika, layouts Arjun set, since 1 July | Pika | 2026-07-01 | 2026-10-09 | \* | Y | AB | \* | \* | N | 33 | 33 | 1 | 59 | 3 |
| 48 | Pika, layouts others set, since 1 July | Pika | 2026-07-01 | 2026-10-09 | \* | Y | &lt;&gt;AB | \* | \* | N | 35 | 30 | 0.8571 | 63 | 2 |
| H. Huck |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 | Before 11 August, truly blind | Huck | 2026-05-01 | 2026-08-10 | \* | Y | \* | \* | \* | \* | 72 | 68 | 0.9444 | 130 | 4 |
| 51 | Field plots after 10 July, all runs | Huck | 2026-07-11 | 2026-10-09 | \* | \* | \* | Field plot | \* | \* | 47 | 45 | 0.9574 | 65 | 0 |
| 52 | Line-ups from 8 Aug, every blank except B-07 | Huck | 2026-08-08 | 2026-10-09 | \* | \* | \* | Line-up | N | \* | 48 | 47 | 0.9792 | 82 | 1 |
| I. Pika |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 54 | Truly blind, before 12 August | Pika | 2026-05-01 | 2026-08-11 | \* | Y | \* | \* | \* | \* | 75 | 69 | 0.92 | 131 | 3 |
| 55 | Truly blind, drug days (17 to 28 Aug sessions) | Pika | 2026-05-01 | 2026-10-09 | \* | Y | \* | \* | \* | Y | 14 | 7 | 0.5 | 22 | 1 |
| 56 | Drug days, practice included | Pika | 2026-05-01 | 2026-10-09 | \* | \* | \* | \* | \* | Y | 22 | 12 | 0.5455 | 34 | 1 |
| 57 | Truly blind, from 30 August, bad tin set aside | Pika | 2026-08-30 | 2026-10-09 | \* | Y | \* | \* | N | \* | 37 | 35 | 0.9459 | 60 | 0 |

… (17 more rows and more columns in the original file)

**Sheet: Garrison rates**

| Garrison Bench: detection rates for the client estimate |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method is Robert Hunt's (email 12 Oct): carcasses found divided by the dog's detection rate. Truly blind trials, whole season, both setups. |   |   |   |   |   |   |   |   |   |   |   |   |
| Dog and survey dates | Period code | Searches | Found | Detection rate | Rate to use (whole %) | Found / rate | 95% range low | 95% range high | Estimate at high rate | Estimate at low rate | Detection line | Note |
| Brisk, all surveys | Brisk | 108 | 30 | 0.7273 | 0.73 | 41.0959 | 0.6262 | 0.8093 | 37.0669 | 47.9091 | 20 |   |
| Huck, all surveys | Huck | 114 | 36 | 0.9435 | 0.94 | 38.2979 | 0.8881 | 0.9724 | 37.0222 | 40.5382 | 21 |   |
| Moss, all surveys | Moss | 108 | 33 | 0.9032 | 0.9 | 36.6667 | 0.8384 | 0.9438 | 34.9661 | 39.3585 | 22 | 10 Sep, T-18 was cut short at 14 minutes |
| Pika, all except the four days below | Pika other | 84 | 31 | 0.9286 | 0.93 | 33.3333 | 0.8654 | 0.9634 | 32.1789 | 35.8235 | 23 |   |
| Pika, 18, 20, 25 and 27 August | Pika drug days | 23 | 1 | 0.5 | 0.5 | 2 | 0.268 | 0.732 | 1.3661 | 3.7315 | 55 | Only 14 test targets, so a rough figure |
| Tully, 5 May to 9 June | Tully early | 30 | 10 | 0.9355 | 0.94 | 10.6383 | 0.7928 | 0.9821 | 10.182 | 12.6134 | 59 |   |
| Tully, 16 June to 6 October | Tully late | 84 | 14 | 0.5714 | 0.57 | 24.5614 | 0.4648 | 0.6718 | 20.8382 | 30.1226 | 60 + 63 | Trials 15 Jun to 16 Jul plus 1 Aug on. No surveys fell in the carprofen fortnight, so it is left out |
| Total |   | 551 | 155 |   |   | 186.594 |   |   |   |   |   |   |
| If the method only takes one rate per dog |   |   |   |   |   |   |   |   |   |   |   |   |
| Dog |   |   | Found | Single rate |   |   |   |   |   |   |   |   |
| Pika |   |   | 32 | 0.9057 |   |   |   |   |   |   |   |   |
| Tully |   |   | 24 | 0.6818 |   |   |   |   |   |   |   |   |
| What last year's method would have given, and what field plots alone would give |   |   |   |   |   |   |   |   |   |   |   |   |
| Dog |   | Searches | Found | Whole-log average |   | Found / log average | Field plots only |   | Found / field rate |   |   | Note |
| Brisk |   | 108 | 30 | 0.8643 |   | 34.7093 | 0.7292 |   | 41.1429 |   |   |   |
| Huck |   | 114 | 36 | 0.9543 |   | 37.7234 | 0.9375 |   | 38.4 |   |   |   |
| Moss |   | 108 | 33 | 0.9293 |   | 35.5109 | 0.9437 |   | 34.9701 |   |   |   |
| Pika |   | 107 | 32 | 0.9 |   | 35.5556 | 0.9254 |   | 34.5806 |   |   | Pika: drug days set aside in the field column |
| Tully |   | 114 | 24 | 0.7121 |   | 33.7021 |   |   | 35.1997 |   |   | Her field plots show the same drop; the two-period figure above is carried here |
| Total |   | 551 | 155 |   |   | 177.201 |   |   | 184.293 |   |   |   |
| Why both setups are pooled: the field plots look more like a survey, but the pooled figures rest on about twice as many targets, and for Brisk, Huck and Pika the two setups agree within a few points. Moss is better outdoors than indoors (94% against 85%), so his pooled rate may slightly overstate … |   |   |   |   |   |   |   |   |   |   |   |   |
| What this does not cover: scavenging and unsearched area (Robert handles these separately), and any difference between a test plot and a real turbine pad. Carcasses that a second dog found later are in that dog's count and are not added again. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Set aside**

| Set aside: what is not counted, and why |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| SOP section 5 lets the lead trainer set trials or readings aside and requires the record to say which and why. Nothing has been deleted: it is all still in Trial data and Care data. |   |   |   |   |   |   |
| 1. Twelve "blind" sessions where Arjun set the hides and ran his own dog |   |   |   |   |   |   |
| Session | Date | Trial log rows | Setup | Targets | Hits | Why |
| T26-028 | 2026-07-10 | 1120 to 1127 | Field plot | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-031 | 2026-07-17 | 1232 to 1241 | Line-up | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-034 | 2026-07-24 | 1376 to 1385 | Line-up | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-038 | 2026-08-03 | 1536 to 1543 | Field plot | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-043 | 2026-08-17 | 1730 to 1739 | Line-up | 4 | 4 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-048 | 2026-08-28 | 2002 to 2009 | Field plot | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-051 | 2026-09-04 | 2092 to 2101 | Line-up | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-053 | 2026-09-11 | 2154 to 2163 | Line-up | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-056 | 2026-09-18 | 2328 to 2335 | Field plot | 4 | 4 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-059 | 2026-09-25 | 2448 to 2457 | Line-up | 3 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-060 | 2026-09-28 | 2508 to 2517 | Line-up | 4 | 4 | Handler knew the layout. SOP section 2: that is a coaching trial |
| T26-063 | 2026-10-05 | 2626 to 2633 | Field plot | 4 | 3 | Handler knew the layout. SOP section 2: that is a coaching trial |
| Total |   |   |   | 40 | 39 | Six other sessions where a handler set the hides for their own dog were logged "N" by that handler and were never counted: Tully T26-006, Huck T26-011 and T26-057, Pika T26-017, Moss T26-023 and T26-049 |
| 2. Pika's sessions from first metronidazole dose to ten days after the last |   |   |   |   |   |   |
| Session | Date | Trial log rows | Setup | Targets | Hits | Why |
| T26-043 | 2026-08-17 | 1740 to 1749 | Line-up | 4 | 2 | Drug likely dulled her sense of smell. Not a fair test of the dog |
| T26-044 | 2026-08-19 | 1790 to 1799 | Line-up (practice) | 4 | 3 | Drug likely dulled her sense of smell. Not a fair test of the dog |
| T26-045 | 2026-08-21 | 1854 to 1861 | Field plot | 4 | 2 | Drug likely dulled her sense of smell. Not a fair test of the dog |
| T26-046 | 2026-08-24 | 1880 to 1889 | Line-up | 3 | 1 | Drug likely dulled her sense of smell. Not a fair test of the dog |
| T26-047 | 2026-08-26 | 1940 to 1949 | Line-up (practice) | 4 | 2 | Drug likely dulled her sense of smell. Not a fair test of the dog |
| T26-048 | 2026-08-28 | 1994 to 2001 | Field plot | 3 | 2 | Drug likely dulled her sense of smell. Not a fair test of the dog |
| Total |   |   |   | 22 | 12 |   |
| 3. Tin B-07 from 8 August |   |   |   |   |   |   |
| All runs past tin B-07 in ten line-ups between 14 August and 2 October (48 dog-runs). The tin is listed as empty but had held four loose bats. See sheet Tin B-07. Only these positions are set aside; the rest of each line-up counts. |   |   |   |   |   |   |
| 4. Kennel weights from 6 July |   |   |   |   |   |   |
| Kept, but 1.8 kg is subtracted because the scale mat was weighed with the dog. See sheet Scale check. |   |   |   |   |   |   |
| What each decision does to status |   |   |   |   |   |   |
| Dog | Detection, as logged | Detection, counted | False, as logged | False, counted | Change? | Plainly |
| Brisk | 0.8545 | 0.7407 | 0.043 | 0.0227 | YES | Looks like a narrow pass as logged. Fails once the runs Arjun set are out |
| Huck | 0.9423 | 0.9423 | 0.093 | 0.0127 | YES | Fails on false alerts as logged. Passes once the bad tin is out |
| Moss | 0.898 | 0.898 | 0.0741 | 0.0133 | YES | Fails on false alerts as logged. Passes the test once the bad tin is out, but is not fit to work |
| Pika | 0.8235 | 0.9459 | 0.0575 | 0 | YES | Fails both as logged. Passes both once the drug days and the bad tin are out |
| Tully | 0.5294 | 0.5294 | 0.0337 | 0.0122 | no | Fails either way |

**Sheet: Tin B-07**

| Tin B-07: the source of the false alerts |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Aid and tin log, Movements row 14 (8 Aug): four loose bats put in B-07 when freezer 2 failed. Row 15 (10 Aug): washed in hot soapy water and returned to the blank rack. At the start of the season tins were baked 2 hours at 250 F (row 4). |   |   |   |   |   |   |   |   |   |   |
| Session | Date | Position | Set by | Logged | Brisk | Huck | Moss | Pika | Tully | Note |
| T26-042 | 2026-08-14 | 8 | DG | Blind | Alert | Alert | Alert | not run | No alert | Arjun did not know the key |
| T26-043 | 2026-08-17 | 10 | AB | Blind | No alert | Alert | Alert | No alert | Alert | Arjun knew the key |
| T26-044 | 2026-08-19 | 7 | DG | Coaching | No alert | Alert | Alert | No alert | No alert | Arjun knew the key |
| T26-051 | 2026-09-04 | 5 | AB | Blind | No alert | Alert | not run | Alert | Alert | Arjun knew the key |
| T26-053 | 2026-09-11 | 1 | AB | Blind | No alert | Alert | Alert | Alert | No alert | Arjun knew the key |
| T26-054 | 2026-09-14 | 7 | DG | Blind | Alert | Alert | Alert | No alert | No alert | Arjun did not know the key |
| T26-055 | 2026-09-16 | 3 | DS | Coaching | No alert | Alert | Alert | Alert | No alert | Arjun knew the key |
| T26-060 | 2026-09-28 | 4 | AB | Blind | No alert | Alert | Alert | Alert | No alert | Arjun knew the key |
| T26-061 | 2026-09-30 | 4 | DG | Coaching | No alert | Alert | Alert | Alert | No alert | Arjun knew the key |
| T26-062 | 2026-10-02 | 9 | DG | Blind | Alert | Alert | No alert | Alert | No alert | Arjun did not know the key |
| Alerts |   |   |   |   | 3 | 10 | 8 | 6 | 2 | after 8 August |
| Runs |   |   |   |   | 10 | 10 | 9 | 9 | 10 |   |
| Alerts before 8 Aug |   |   |   |   | 0 | 0 | 0 | 0 | 0 |   |
| Runs before 8 Aug |   |   |   |   | 10 | 10 | 10 | 10 | 9 |   |
| Reading the table |   |   |   |   |   |   |   |   |   |   |
| Position is not the cause: B-07 was in a different place each time, and the dogs followed the tin. |   |   |   |   |   |   |   |   |   |   |
| Brisk sat at B-07 in all three sessions where Arjun did not know the key (14 Aug, 14 Sep, 2 Oct). In the seven where he did, Brisk never alerted. Arjun's notes for 17 and 19 Aug and 28 Sep read "started to sit, told him leave it" (trial log rows 1739, 1806, 2511). |   |   |   |   |   |   |   |   |   |   |
| Pika ignored B-07 on 17 and 19 Aug, while on metronidazole, and alerted on it in six of seven later runs. |   |   |   |   |   |   |   |   |   |   |
| Tully sat at B-07 twice. In the other eight runs the handler's note says she stopped and stood there (rows 1727, 1786, 2174, 2230, 2266, 2471, 2561, 2596). |   |   |   |   |   |   |   |   |   |   |
| Other empty and distractor tins from 8 August, all dogs: 5 false alerts in 399 runs. |   |   |   |   |   |   |   |   |   |   |

… (8 more sheets in the original file: Pika August surveys, Scale check, Diet, Rules, Gaps and conflicts, Trial data, Care data, Survey data)

## Season\_report\_2026.docx

[Open the file](output/Season_report_2026.docx) · Word document, 272 KB

1 May to 9 October 2026. From the lead trainer, 20 October 2026, to Linh Johnston, Robert Hunt and the Animal Care Committee (meeting 22 October).

##### Shirley Rim: Robert gets Huck and Pika

Robert, no third dog can be ready by 9 November. **Please plan the four-day week, with the last turbines in early December, and tell the client by Friday 30 October.** There is no spare if one of the two is hurt.

**One condition on Huck:** his rabies vaccination runs out on 3 November. It must be renewed by Friday 30 October or he does not travel. I will confirm it to you that day.

**On your worry about Huck:** he overheated once, on an 89 F day, was normal by the next morning, and had a normal exam and blood tests in September. His false alerts came from one contaminated tin in our training room. In the outdoor test plots he has given none since 10 July, in 65 empty cells.

##### Status of each dog

| **Dog**   | **Status**    | **Shirley Rim** | **Why**                                                                                                                                                               |
|-----------|---------------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Huck**  | Cleared       | Yes             | Finds 94% of test targets. False alerts 1%.                                                                                                                           |
| **Pika**  | Cleared       | Yes             | Finds 95% now. Her poor spell in August fits the medicine she was on.                                                                                                 |
| **Brisk** | Conditional   | No              | Finds 74% when Arjun does not know where the targets are. The standard is 85%. The better scores in the log come from tests Arjun set himself. Retest by 18 December. |
| **Moss**  | Hold, medical | No              | Finds 90%, but has lost 2.7 kg (6 lb) since May and his back legs failed on two surveys.                                                                              |
| **Tully** | Hold, medical | No              | Finds the targets but will not sit to signal them, so only 53% count. I think sitting hurts.                                                                          |

##### Garrison Bench: the detection rates to use

| **Dog and survey dates**             | **Found** | **Rate** | **Found ÷ rate** |
|--------------------------------------|-----------|----------|------------------|
| Brisk, all                           | 30        | 73%      | 41               |
| Huck, all                            | 36        | 94%      | 38               |
| Moss, all                            | 33        | 90%      | 37               |
| Pika, all except the four days below | 31        | 93%      | 33               |
| Pika, 18, 20, 25 and 27 August       | 1         | 50%      | 2                |
| Tully, 5 May to 9 June               | 10        | 94%      | 11               |
| Tully, 16 June to 6 October          | 14        | 57%      | 25               |
| **Total**                            | **155**   |          | **187**          |

- **Do not use the trial log average this year.** It includes practice runs where the handler knew the answers. It would give Brisk 86% and a total of 177, about 10 too low.

- If you can only enter one rate per dog, use 91% for Pika and 68% for Tully.

- Pika’s 50% is rough (14 test targets). Moss and Huck later found five carcasses she had passed on those days. They are already in Moss’s and Huck’s counts, so do not add them.

- Treat turbine T-18 on 10 September as not fully searched. Moss was stopped after 14 minutes.

#### How to read the dog pages

Each dog is trained to search for dead bats and birds and to **sit** beside one when it finds it. We test them by hiding real specimens, called **targets**, in a row of ten tins indoors or in a marked plot outdoors.

- **Detection rate:** of the targets put out, the share the dog sat at. The standard is 85% or better.

- **False rate:** of the empty spots, the share the dog sat at by mistake. The standard is 5% or less.

- **Blind test:** the handler does not know where the targets are. Only these count, because a dog can read its handler. Other runs are practice.

- **Status** rests on the last 60 days, 11 August to 9 October, needs at least 20 blind targets, and the dog must be fit to work. Cleared means it can go to a client. Conditional means not until a named step is signed off. Hold means no work and no testing.

##### The test results, before and after I set some records aside

Our procedure lets the lead trainer set trials aside if the record says which and why. It matters here: taken as logged, Brisk would pass and Huck, Moss and Pika would fail.

| **Dog**   | **Detection as logged** | **Detection counted** | **False as logged** | **False counted** | **Weight 5 Oct, corrected** | **Working range** |
|-----------|-------------------------|-----------------------|---------------------|-------------------|-----------------------------|-------------------|
| **Brisk** | 47 of 55, 85%           | **20 of 27, 74%**     | 4.3%                | **2.3%**          | 19.2 kg                     | 19 to 20          |
| **Huck**  | 49 of 52, 94%           | **49 of 52, 94%**     | 9.3%                | **1.3%**          | 31.2 kg                     | 30.5 to 32        |
| **Moss**  | 44 of 49, 90%           | **44 of 49, 90%**     | 7.4%                | **1.3%**          | **25.8 kg**                 | 28 to 29          |
| **Pika**  | 42 of 51, 82%           | **35 of 37, 95%**     | 5.7%                | **0%**            | 18.1 kg                     | 17.5 to 18.5      |
| **Tully** | 27 of 51, 53%           | **27 of 51, 53%**     | 3.4%                | **1.2%**          | **28.4 kg**                 | 26.5 to 27.5      |

##### Three faults in our records, and one gap

| **What was wrong**                                                                                                                                                           | **What I did about it**                              | **The fix**                                                                                               |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **The kennel scale read 1.8 kg heavy from 6 July.** A new rubber mat was weighed with the dogs. All five “gained” 1.8 or 1.9 kg that week. Clinic weights confirm the error. | Took 1.8 kg off every kennel weight from 6 July.     | David weighs the mat and marks the log by 21 October. Scale is zeroed with the mat on.                    |
| **Tin B-07 smelled of bat.** It held four loose bats when the freezer failed on 8 August. It was washed, not baked, and went back among the empty tins.                      | Left out every run past B-07 after that date.        | David pulls B-07 now. Before it is thrown out, Huck and Pika run it once against new tins, by 30 October. |
| **Arjun’s own hides were logged as blind.** In 12 sessions he placed the targets and then ran Brisk.                                                                         | Counted those 12 as practice, as the procedure says. | From 20 October, whoever sets the hides cannot run a blind test that day. David checks the log weekly.    |
| **Nobody compared the logs during the season.** The signs on Moss and Tully were written down but not put together.                                                          | Read all logs side by side for this report.          | I review each dog’s weight, food, health and scores on the first Monday of each month, from 2 November.   |

Every figure here is traced to its log row in the season record workbook, sheet “Figures index”.

#### Brisk: Conditional. Not for client sites yet

Border collie, male, 4. Handler Arjun Butler. Second season.

##### What happened

When Arjun does not know where the targets are, Brisk finds about three in four. That has hardly moved all season: 71% in May and June, 74% since July. The log shows 86% since July because it includes 12 sessions, from 10 July to 5 October, that Arjun set himself. In those Brisk found 39 of 40 and gave no false alert.

Share of targets Brisk found in tests logged as blind, by who hid them

(picture: Brisk found 71 percent in May and June and 74 percent from July when others set the hides, and 98 percent when Arjun set them)

He has been healthy. A mild ear infection in June cleared with drops, and his weight is steady at 19.2 kg.

##### What I think is behind it

**Brisk is reading Arjun.** Dogs pick up tiny changes in a handler’s pace or posture, and the handler need not mean anything by it.

- On misses Arjun’s notes say “looked to me for help”. On 2 October he wrote “watched me the whole line”.

- Tin B-07 smelled of bat but was listed as empty. Brisk sat at it all three times Arjun did not know the list. He never did in the seven runs where Arjun knew. Three of those notes say “started to sit, told him leave it”.

- Arjun’s layouts were not much easier. Huck, Moss and Pika found 95% on them and 90% on other people’s.

**How sure I am:** certain that the 86% cannot be used. Fairly sure that cueing is the reason. His nose is good, as B-07 shows, so this is a training problem that can be worked on.

##### Where Arjun and I differ

Arjun calls Brisk the biggest improvement on the team and ready for a bigger job. I do not agree, because the improvement is only in the sessions he set. He puts the off days in September down to wind. The only two September tests that someone else set, on the 14th and 21st, were tin line-ups inside the training room. Wind cannot explain those. I do not think Arjun meant to mislead anyone, since the hide sheets say openly that he set them. He is right that the two of them read each other closely.

**Where he stands now:** healthy and fit, but short of the standard at 20 of 27 (74%). Conditional until he passes the retest below and I sign it.

##### What happens next

| **Action**                                                                                                               | **Who**             | **By**           |
|--------------------------------------------------------------------------------------------------------------------------|---------------------|------------------|
| Retrain. Arjun never knows the layout, and the person who set it stays out of sight.                                     | Arjun, David sets   | 26 Oct to 25 Nov |
| Retest: 30 blind targets, indoors and outdoors, set by anyone but Arjun. Pass is 26 or more found, and 5% or less false. | David sets, I watch | 30 Nov to 18 Dec |
| Sign Brisk off, or write a new plan.                                                                                     | Lead trainer        | 18 Dec           |

I am not retesting before Shirley Rim. After two weeks, a dog at his level would pass a 20-target test about one time in six by luck.

#### Huck: Cleared

Labrador, male, 8. Handler Terry Garza. Sixth season.

##### What happened

Huck was the most reliable dog this year. He found 94% of blind targets over the season (117 of 124), with no change after he overheated. His weight is steady at 31.2 kg, in range. Two things need explaining.

**The overheating.** On 6 August, in 89 F air at Garrison Bench, his temperature reached 105.6 F. Terry stopped him, wet him down and got him into shade with a fan. He was at 102.4 F in 20 minutes and normal the next morning. The clinic did not hear about it until 22 September. His exam and blood tests then were normal.

**The false alerts.** From 14 August he began sitting at “empty” tins indoors.

Times each dog sat at tin B-07, which held four loose bats from 8 to 10 August

|                     | **Huck**     | **Moss**   | **Pika** | **Brisk** | **Tully** |
|---------------------|--------------|------------|----------|-----------|-----------|
| **Before 8 August** | 0 of 10      | 0 of 10    | 0 of 10  | 0 of 10   | 0 of 9    |
| **After**           | **10 of 10** | **8 of 9** | 6 of 9   | 3 of 10   | 2 of 10   |

##### What I think is behind it

**Huck was right and our tin was wrong.** He sat at B-07 every time, wherever it stood in the row. Across all the other empty tins in those weeks he made one false alert in 82. Pika ignored the tin only once after her medicine wore off. Tully’s notes say she stopped and stood at it in the other eight runs. Brisk sat at it whenever Arjun did not know it was listed as empty.

**How sure I am:** very sure about the tin. The check with new tins in the next two weeks should settle it. On the heat, one hot day explains it well, but blood tests seven weeks later cannot show what happened that day.

##### Where Terry and I differ

Terry wondered whether the false alerts were age. I do not think so: they follow one tin, and Terry himself noticed they were not happening in the field plots. He says Huck was fine the next day, and he was, but the clinic should have heard the same day. He was right about the food. He was the only one to note that the new kibble was lighter, and he raised Huck’s ration to match. That kept Huck’s weight up, and it is how we worked out what happened to Moss (next page).

##### Where he stands now

Cleared: 49 of 52 found, 1 false alert in 79 empty spots, and fit. If the tin were left in, his false rate would be 9.3% and he would fail, so the case for clearing him rests on the tin.

##### What happens next

| **Action**                                                                                                                                                     | **Who**       | **By**     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|------------|
| Renew rabies vaccination. If it is not done, Huck does not travel.                                                                                             | Terry, clinic | 30 Oct     |
| Tell Robert that it is done, or that it is not.                                                                                                                | Lead trainer  | 30 Oct     |
| Test Huck and Pika on B-07 against new tins. Record only, not for status.                                                                                      | David         | 30 Oct     |
| At Shirley Rim: water and shade at every turbine. Stop for the day if hard panting does not settle in 10 minutes or he reaches 104 F, and call a vet that day. | Terry         | From 9 Nov |

#### Moss: Hold, medical. No field work, no testing

German shorthaired pointer, male, 5. Handler Ngozi Gordon. Third season.

##### What happened

Moss’s nose is fine: 44 of 49 targets found, 1 false alert in 75 empty spots. His body is not. He averaged 28.5 kg in May and was 25.8 kg on 5 October, a loss of 9%. Dr. Mills saw it on 3 September, when he came in with a cut pad: 26.9 kg, with ribs, spine and hip bones visible. The scale mat hid it from us.

Moss’s weight in kg. Grey is the scale as read. Green is corrected for the mat. Diamonds are the clinic’s scale.

(picture: Corrected weight holds near 28.5 kg until mid July then falls steadily to 25.8 kg on 5 October)

Twice on survey his back legs gave out. On 10 September, about three hours in, he went wobbly and glassy-eyed, sat down and had to be carried, and the log shows one more short search after that. On 29 September his legs trembled near the end. Both days he had eaten nothing since the evening before. Both times he recovered within minutes of getting food.

##### What I think is behind it

**He has been underfed since July, by accident.** The new recipe that came on 10 July has 391 calories a cup. The old one had 478. Moss stayed on four cups, so he dropped from about 1,910 calories a day to 1,560, or 18% less. Huck went onto the same food. Terry raised his cups, and Huck’s weight held.

**How sure I am:** very sure the food explains the weight loss. Only fairly sure about the legs. A thin dog working on an empty stomach can run out of fuel, and food helped. But nobody tested his blood, and heart, gland or muscle disease can look the same. That is for Dr. Mills to find out.

##### Where Ngozi and I differ

Ngozi reports that he tired on warm days, that his weight is back to about normal, that he travels better empty, and that he is good for November. I disagree on all four. Those days peaked at 61 F and 52 F, and his temperature (102.7 F and 102.1 F) was nowhere near Huck’s 105.6 F. The weight only looks normal because of the mat. Not feeding before work may settle his stomach, but I think it is part of the problem. She is right that the pad healed well, and her notes on both episodes are the reason we can see the pattern.

**Where he stands now:** he passes the finding test but is not fit to work. Hold, until Dr. Mills and I both lift it.

##### What happens next

| **Action**                                                                                                                                                          | **Who**                    | **By**      |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|-------------|
| Stop all search work. Leash walks only.                                                                                                                             | Ngozi                      | 20 Oct      |
| Raise food to 4½ cups on 21 October and 5 cups from 24 October (1,955 calories). Split morning and evening **every day**. Weigh Monday and Thursday.                | Ngozi, David on weekends   | From 21 Oct |
| Full exam: the weight loss, the weak legs, and a target weight and ration.                                                                                          | Dr. Mills (request)        | 30 Oct      |
| If he goes weak again: stop, offer food, and call the covering vet at once.                                                                                         | Whoever is with him        | Standing    |
| Review the hold. To lift it: Dr. Mills has explained the legs, Moss is at 28 kg or the weight Dr. Mills sets, and has done two full practice days without weakness. | Dr. Mills and lead trainer | 18 Dec      |

#### Pika: Cleared

English springer spaniel, female, 3. Handler Logan Pruitt. Second season.

##### What happened

Pika had a strong season with one bad fortnight. She caught giardia, a gut parasite, in August. Dr. Mills treated her from 12 August with two medicines, one of them the antibiotic metronidazole, twice a day to 19 August. Her gut was back to normal in days. Her scores were not.

Share of blind targets Pika found

(picture: Pika found 92 percent before 12 August, 50 percent from 17 to 28 August, and 95 percent from 31 August)

She also went out on survey on 18, 20, 25 and 27 August. In 23 turbine searches she found one carcass. Moss and Huck later found five more at those turbines. Going by how old they were, all five were there when Pika searched.

Her weight dipped in August and is back to 18.1 kg, in range.

##### What I think is behind it

**The metronidazole most likely dulled her sense of smell.** It is known to do this in some detection dogs, at about this dose, and the effect can last for around ten days after the last dose. That is my general knowledge, not something in our files, so I am asking Dr. Mills to confirm it. The timing fits. She was poor from the first session back until 28 August, nine days after the last dose, and has been sharp since 31 August. She was not being lazy: Logan wrote “walked over the top of it” and “no change in behavior at all”, which is what a dog does when it smells nothing.

**How sure I am:** fairly sure. The illness itself could have played a part, but her stool was normal from about 16 August and the poor scores went on for nearly two more weeks. I cannot prove it from one dog.

##### Where Logan and I differ

We agree that nothing was wrong with her training and that the scores came back on their own. Logan kept her on survey because she was bright and wanted to work, and he was following the clinic’s advice: off work until her stool was formed. I disagree that bright and willing was enough. She should have stayed home until a blind test showed that she could smell. Nobody had told Logan that, and it is now a rule.

##### Where she stands now

Cleared: 35 of 37 found since 31 August, and no false alerts in 60 empty spots. I left out her tests from 12 to 29 August because they measure the medicine, not the dog. With them in she would be at 82% and would fail. All her results are in the workbook.

##### What happens next

| **Action**                                                                                                                | **Who**                  | **By**       |
|---------------------------------------------------------------------------------------------------------------------------|--------------------------|--------------|
| New rule: after metronidazole, no survey for 10 days after the last dose, and then only once the dog passes a blind test. | Lead trainer             | In force now |
| Confirm the drug effect and the 10 days, and name other medicines to watch for.                                           | Dr. Mills (request)      | 30 Oct       |
| One blind session a week until departure, for Pika and Huck.                                                              | David sets, Logan, Terry | From 26 Oct  |
| Keep her out of the slough until after Shirley Rim, to avoid catching giardia again.                                      | Logan                    | From 20 Oct  |

#### Tully: Hold, medical. No field work, no testing, no sit drills

Labrador cross, female, 6. Handler Dakota Stewart. Fourth season.

##### What happened

Tully finds the target and then does not sit. The sit is the signal we count, so each one is scored as a miss. In the last 60 days she sat at 27 of 51 targets. In 20 of the 24 misses, Dakota’s notes say she was standing right at it.

What Tully did at each blind target

(picture: Tully sat at 94 percent to mid June, 62 percent to mid July, 100 percent on carprofen, and 55 percent from August, with most of the rest standing at the target without sitting)

The good spell in July matches two weeks on carprofen, a painkiller and anti-inflammatory given for a torn dewclaw. Other signs sit in the daily log:

- 16 June to 9 July: needed a boost into the truck twice, and was slow getting up after a drive.

- 17 July: Dr. Mills found her tense over the rump. She resented having her right hip and low back handled.

- 24 and 28 July, on carprofen: jumped into the truck on her own, “tearing round the yard”.

- From August: lifted into the truck, stiff first thing, steps one at a time. She grumbled on 25 September when her back end was tucked under.

She is 28.4 kg corrected, about a kilo over her range. If her joints are sore, that is extra load on them.

##### What I think is behind it

**I think sitting hurts, most likely in her hips or low back.** The painkiller fits closely: she sat at every target in those two weeks (16 of 16 with practice runs), then misses again four days after the last dose. **How sure I am:** fairly sure it is pain, but not where or why. She also had no surveys in that fortnight, so rest may have helped. Her clean check on 31 July was one day after the last dose, so it does not rule this out.

##### Where Dakota and I differ

Dakota is right that Tully knows her job, and her careful notes prove it. I do not agree that she is blowing off the sit. A dog that has learned to skip it does not start again because of a painkiller, and stubbornness does not explain the truck or the stiff mornings. The drills, up to 60 sits a day, made it worse: “worse by the third set”. So no sit boot camp in November. Keeping her on surveys also cost us finds, which is why her later rate is only 57%.

**Where she stands now:** at 53% she fails the test, and she is not fit to work. Hold, until Dr. Mills and I both lift it.

##### What happens next

| **Action**                                                                                                           | **Who**                       | **By**      |
|----------------------------------------------------------------------------------------------------------------------|-------------------------------|-------------|
| Stop sit drills, surveys and jumping. Leash walks. Lift her or use a ramp for the truck.                             | Dakota                        | 20 Oct      |
| Cut food from 3¼ to 3 cups a day. No painkillers unless Dr. Mills prescribes them.                                   | Dakota, David on weekends     | From 21 Oct |
| Exam of hips and low back, with X-rays if he sees fit. Advice on pain relief and weight.                             | Dr. Mills (request)           | 30 Oct      |
| Review the hold, with Dr. Mills’s findings. If she cannot sit in comfort, decide whether to train a standing signal. | Dr. Mills, lead trainer, Linh | 11 Dec      |

#### Requests and decisions

##### Requests for Dr. Mills (back 21 October)

On 3 September you asked for Moss’s kennel weights and a call if his weight was dropping. It was, and I find no record that anyone called. He comes first.

|       | **Dog**    | **Request**                                                                                                                                                                                                                             | **By** |
|-------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| **1** | Moss       | Exam for a 9% weight loss and two episodes of weak back legs at work (10 and 29 September). Both came on an empty stomach and eased with food. Please set a target weight and ration, and say whether 5 cups a day is right until then. | 30 Oct |
| **2** | Tully      | Exam of hips and low back, following your 17 July finding. Sits and jumps returned on carprofen and were lost within days of stopping. Is a supervised trial of pain relief worth doing?                                                | 30 Oct |
| **3** | Huck       | Rabies booster before 3 November. Please also confirm that he is fit for cool-weather work after the 6 August heat incident.                                                                                                            | 30 Oct |
| **4** | Huck, Pika | Tell us what travel papers Wyoming needs, and issue them. I have not been able to check this.                                                                                                                                           | 5 Nov  |
| **5** | Pika       | Confirm the effect of metronidazole on smell and the 10-day wait. Which other medicines should we treat the same way?                                                                                                                   | 30 Oct |
| **6** | All        | The name and number of a covering vet when you are away.                                                                                                                                                                                | 30 Oct |

##### Decisions for Linh

|       | **Decision**                                                                      | **My advice**                                                                         | **By**      |
|-------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|-------------|
| **1** | Write into the procedure that a test is blind only if someone else set the hides. | Yes. The rule is there but easy to misread.                                           | 4 Dec       |
| **2** | Set a heat limit. The procedure has none, and dogs were surveyed at up to 97 F.   | Yes. Ask Dr. Mills for the number. Report any overheating to the clinic the same day. | 4 Dec       |
| **3** | Log the food lot, and reset rations by calories when the recipe changes.          | Yes. David can do this when he opens a new pallet.                                    | From 20 Oct |
| **4** | Allow a signal other than a sit.                                                  | Wait for Dr. Mills’s findings on Tully.                                               | 11 Dec      |

##### What the records cannot tell us

- Whether the mat weighs exactly 1.8 kg. Two checks agree, and weighing it will settle it. It does not change any status: the clinic’s own scale had Moss at 26.9 kg on 3 September.

- Moss’s blood sugar during either episode. No one measured it.

- When the new food first went in Moss’s bowl. I have used 13 July, the day Terry noted the new pallet.

- Why Huck’s survey log on 6 August runs to 12:45 when his temperature was taken at 12:15. Terry should say which clock is right.

- How this year compares with last. The 2025 record is not in the folder, so if last year’s client figure used the log average, it may have the same fault.
