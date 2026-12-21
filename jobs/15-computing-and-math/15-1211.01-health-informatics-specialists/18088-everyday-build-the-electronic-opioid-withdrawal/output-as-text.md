# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FRM-0044\_COWS\_import.xlsx

[Open the file](output/FRM-0044_COWS_import.xlsx) · Excel workbook, 18 KB

**Sheet: Form**

| Form\_Code \* | Short\_Code \* | Form\_Title \* | Version \* | Visit\_Types \* | Sign\_Roles \* | Repeatable \* | Copy\_Forward \* | Replaces |
|---|---|---|---|---|---|---|---|---|
| FRM-0044 | COWS | Opiate Withdrawal Flowsheet (COWS) | 1.0 | MAT\_START | RN;PROV | Y | N | F-12 |

**Sheet: Sections**

| Section\_No \* | Section\_Title \* | Show\_If |
|---|---|---|
| 1 | This check |   |
| 2 | Vitals and alertness |   |
| 3 | Before the first dose | \[COWS\_PHASE\] = 'BEFORE' |
| 4 | After the first dose | \[COWS\_PHASE\] = 'AFTER' |
| 5 | COWS |   |

**Sheet: Fields**

| Seq \* | Section\_No \* | Field\_ID \* | Label \* | Type \* | Term\_Code | Option\_Set | Required \* | Min | Max | Decimals | Units | Default | Show\_If | Formula | Result\_Type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 1 | COWS\_CHECK\_DT | Date and time of this check | DateTime | SCR\_COWS\_DT |   | Y |   |   |   |   | NOW |   |   |   |
| 20 | 1 | COWS\_PHASE | Before or after the first dose | Calc |   |   | N |   |   |   |   |   |   | IF(ISBLANK(VISIT.FIRST\_DOSE\_DT('BUP\_SL')), 'BEFORE', 'AFTER') | Text |
| 30 | 2 | COWS\_RR | Respiratory rate | Number | VS\_RR |   | Y | 0 | 60 | 0 | /min |   |   |   |   |
| 40 | 2 | COWS\_SPO2 | SpO2 | Number | VS\_SPO2 |   | Y | 0 | 100 | 0 | % |   |   |   |   |
| 50 | 2 | COWS\_BP\_SYS | Blood pressure, systolic | Number | VS\_BP\_SYS |   | Y |   |   | 0 | mmHg |   |   |   |   |
| 60 | 2 | COWS\_BP\_DIA | Blood pressure, diastolic | Number | VS\_BP\_DIA |   | Y |   |   | 0 | mmHg |   |   |   |   |
| 70 | 2 | COWS\_ALERT | Alertness | Choice | VS\_ALERT | COWS\_ALERT | Y |   |   |   |   |   |   |   |   |
| 80 | 3 | COWS\_OPI\_KIND | Opioid used most recently | Choice | SU\_LAST\_OPI\_KIND | COWS\_OPI | Y |   |   |   |   |   |   |   |   |
| 90 | 3 | COWS\_LAST\_DT | Last use, date and time | DateTime | SU\_LAST\_OPI\_DT |   | Y |   |   |   |   |   |   |   |   |
| 100 | 3 | COWS\_LAST\_EST | Is the last use time an estimate? | YesNo | SU\_LAST\_OPI\_EST |   | Y |   |   |   |   |   |   |   |   |
| 110 | 3 | COWS\_MTD\_DOSE | Methadone daily dose | Number | SU\_MTD\_DOSE |   | Y |   |   | 1 | mg |   | \[COWS\_OPI\_KIND\] = 'MTD' |   |   |
| 120 | 3 | COWS\_ALC\_BZD | Alcohol or a benzodiazepine in the last 24 hours | YesNo | SU\_ALC\_BZD\_24H |   | Y |   |   |   |   |   |   |   |   |
| 130 | 3 | COWS\_UPT | Urine pregnancy test | Choice | LAB\_UPT | COWS\_UPT | Y |   |   |   |   |   |   |   |   |
| 140 | 3 | COWS\_HOURS | Hours since last use | Calc |   |   | N |   |   | 2 |   |   |   | HOURS(\[COWS\_LAST\_DT\], \[COWS\_CHECK\_DT\]) | Number |
| 150 | 3 | COWS\_WAIT | Hours to wait | Calc |   |   | N |   |   | 0 |   |   |   | IF(\[COWS\_OPI\_KIND\] = 'MTD', IF(\[COWS\_MTD\_DOSE\] &lt;= 30, SCORE(\[COWS\_OPI\_KIND\]), BLANK), SCORE(\[COWS\_OPI\_KIND\])) | Number |
| 160 | 3 | COWS\_READY\_DT | Wait is met at | Calc |   |   | N |   |   |   |   |   |   | ADDHOURS(\[COWS\_LAST\_DT\], \[COWS\_WAIT\]) | DateTime |
| 170 | 3 | COWS\_NEED | Starting score (COWS total, at least) | Calc |   |   | N |   |   | 0 |   |   |   | IF(\[COWS\_OPI\_KIND\] = 'MTD', IF(\[COWS\_MTD\_DOSE\] &lt;= 30, 13, BLANK), IF(\[COWS\_OPI\_KIND\] = 'FEN', 13, IF(\[COWS\_OPI\_KIND\] = 'SA' OR \[COWS\_OPI\_KIND\] = 'ER', 12, BLANK))) | Number |
| 180 | 4 | COWS\_FIRST\_DT | First buprenorphine dose charted at | Calc |   |   | N |   |   |   |   |   |   | VISIT.FIRST\_DOSE\_DT('BUP\_SL') | DateTime |
| 190 | 4 | COWS\_BASE | Last COWS total before the first dose | Calc |   |   | N |   |   | 0 |   |   |   | PRIORWHERE(\[COWS\_TOTAL\], \[COWS\_PHASE\] = 'BEFORE') | Number |
| 200 | 5 | COWS\_INFO1 | For each item, choose the number that best describes the patient's signs or symptom. Rate on just the apparent relationship to opiate withdrawal. | Static |   |   | N |   |   |   |   |   |   |   |   |
| 210 | 5 | COWS\_INFO2 | For example, if heart rate is increased because the patient was jogging just prior to assessment, the increase in pulse rate would not add to the score. | Static |   |   | N |   |   |   |   |   |   |   |   |
| 220 | 5 | COWS\_PULSE | 1. Resting pulse rate | Number | VS\_HR\_REST |   | Y |   |   | 0 | /min |   |   |   |   |
| 230 | 5 | COWS\_PULSE\_PTS | 1. Resting pulse rate, points | Calc |   |   | N |   |   | 0 |   |   |   | IF(ISBLANK(\[COWS\_PULSE\]), BLANK, IF(\[COWS\_PULSE\] &lt;= 80, 0, IF(\[COWS\_PULSE\] &lt;= 100, 1, IF(\[COWS\_PULSE\] &lt;= 120, 2, 4)))) | Number |
| 240 | 5 | COWS\_SWEAT | 2. Sweating | Choice | SCR\_COWS\_02 | COWS\_SWEAT | Y |   |   |   |   |   |   |   |   |
| 250 | 5 | COWS\_RESTLESS | 3. Restlessness | Choice | SCR\_COWS\_03 | COWS\_RESTLESS | Y |   |   |   |   |   |   |   |   |
| 260 | 5 | COWS\_PUPIL | 4. Pupil size | Choice | SCR\_COWS\_04 | COWS\_PUPIL | Y |   |   |   |   |   |   |   |   |
| 270 | 5 | COWS\_ACHES | 5. Bone or joint aches | Choice | SCR\_COWS\_05 | COWS\_ACHES | Y |   |   |   |   |   |   |   |   |
| 280 | 5 | COWS\_NOSE | 6. Runny nose or tearing | Choice | SCR\_COWS\_06 | COWS\_NOSE | Y |   |   |   |   |   |   |   |   |
| 290 | 5 | COWS\_GI | 7. GI upset | Choice | SCR\_COWS\_07 | COWS\_GI | Y |   |   |   |   |   |   |   |   |
| 300 | 5 | COWS\_TREMOR | 8. Tremor | Choice | SCR\_COWS\_08 | COWS\_TREMOR | Y |   |   |   |   |   |   |   |   |
| 310 | 5 | COWS\_YAWN | 9. Yawning | Choice | SCR\_COWS\_09 | COWS\_YAWN | Y |   |   |   |   |   |   |   |   |
| 320 | 5 | COWS\_ANXIETY | 10. Anxiety or irritability | Choice | SCR\_COWS\_10 | COWS\_ANXIETY | Y |   |   |   |   |   |   |   |   |
| 330 | 5 | COWS\_SKIN | 11. Gooseflesh skin | Choice | SCR\_COWS\_11 | COWS\_SKIN | Y |   |   |   |   |   |   |   |   |
| 340 | 5 | COWS\_TOTAL | TOTAL (add items 1 to 11) | Calc | SCR\_COWS\_TOT |   | N |   |   | 0 | points |   |   | IF(COUNT(\[COWS\_PULSE\_PTS\], \[COWS\_SWEAT\], \[COWS\_RESTLESS\], \[COWS\_PUPIL\], \[COWS\_ACHES\], \[COWS\_NOSE\], \[COWS\_GI\], \[COWS\_TREMOR\], \[COWS\_YAWN\], \[COWS\_ANXIETY\], \[COWS\_SKIN\]) = 11, SUM(\[COWS\_PULSE\_PTS\], SCORE(\[COWS\_SWEAT\]), SCORE(\[COWS\_RESTLESS\]), SCORE(\[COWS\_PUPIL\]), SCORE(\[COWS\_ACHES\]), … | Number |
| 350 | 5 | COWS\_NAME | Score name | Calc |   |   | N |   |   |   |   |   |   | IF(ISBLANK(\[COWS\_TOTAL\]), BLANK, IF(\[COWS\_TOTAL\] &lt; 5, 'minimal', IF(\[COWS\_TOTAL\] &lt;= 12, 'mild', IF(\[COWS\_TOTAL\] &lt;= 24, 'moderate', IF(\[COWS\_TOTAL\] &lt;= 36, 'moderately severe', 'severe'))))) | Text |
| 360 | 5 | COWS\_INFO3 | Score: under 5 = minimal; 5-12 = mild; 13-24 = moderate; 25-36 = moderately severe; more than 36 = severe withdrawal. Maximum 48. | Static |   |   | N |   |   |   |   |   |   |   |   |
| 370 | 5 | COWS\_INFO4 | Clinical Opiate Withdrawal Scale: Wesson DR, Ling W. J Psychoactive Drugs 2003;35(2):253-259. May be copied and used clinically. | Static |   |   | N |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Options**

| Option\_Set \* | Seq \* | Value \* | Display \* | Score |
|---|---|---|---|---|
| COWS\_ALERT | 1 | A | Alert |   |
| COWS\_ALERT | 2 | D | Drowsy, wakes to voice |   |
| COWS\_ALERT | 3 | U | Difficult to wake |   |
| COWS\_OPI | 1 | SA | Short-acting (heroin, oxycodone IR, hydrocodone, hydromorphone) | 12 |
| COWS\_OPI | 2 | ER | Extended-release (oxycodone ER, morphine ER) | 24 |
| COWS\_OPI | 3 | FEN | Fentanyl | 24 |
| COWS\_OPI | 4 | MTD | Methadone | 72 |
| COWS\_UPT | 1 | NEG | Negative |   |
| COWS\_UPT | 2 | POS | Positive |   |
| COWS\_UPT | 3 | ND | Not done |   |
| COWS\_UPT | 4 | NA | Not applicable |   |
| COWS\_SWEAT | 1 | 0 | 0 No report of chills or flushing | 0 |
| COWS\_SWEAT | 2 | 1 | 1 Subjective report of chills or flushing | 1 |
| COWS\_SWEAT | 3 | 2 | 2 Flushed or observable moistness on face | 2 |
| COWS\_SWEAT | 4 | 3 | 3 Beads of sweat on brow or face | 3 |
| COWS\_SWEAT | 5 | 4 | 4 Sweat streaming off face | 4 |
| COWS\_RESTLESS | 1 | 0 | 0 Able to sit still | 0 |
| COWS\_RESTLESS | 2 | 1 | 1 Reports difficulty sitting still, but is able to do so | 1 |
| COWS\_RESTLESS | 3 | 3 | 3 Frequent shifting or extraneous movements of legs/arms | 3 |
| COWS\_RESTLESS | 4 | 5 | 5 Unable to sit still for more than a few seconds | 5 |
| COWS\_PUPIL | 1 | 0 | 0 Pupils pinned or normal size for room light | 0 |
| COWS\_PUPIL | 2 | 1 | 1 Pupils possibly larger than normal for room light | 1 |
| COWS\_PUPIL | 3 | 2 | 2 Pupils moderately dilated | 2 |
| COWS\_PUPIL | 4 | 5 | 5 Pupils so dilated that only the rim of the iris is visible | 5 |
| COWS\_ACHES | 1 | 0 | 0 Not present | 0 |
| COWS\_ACHES | 2 | 1 | 1 Mild diffuse discomfort | 1 |
| COWS\_ACHES | 3 | 2 | 2 Patient reports severe diffuse aching of joints/muscles | 2 |
| COWS\_ACHES | 4 | 4 | 4 Patient is rubbing joints or muscles and is unable to sit still because of discomfort | 4 |
| COWS\_NOSE | 1 | 0 | 0 Not present | 0 |
| COWS\_NOSE | 2 | 1 | 1 Nasal stuffiness or unusually moist eyes | 1 |
| COWS\_NOSE | 3 | 2 | 2 Nose running or tearing | 2 |
| COWS\_NOSE | 4 | 4 | 4 Nose constantly running or tears streaming down cheeks | 4 |
| COWS\_GI | 1 | 0 | 0 No GI symptoms | 0 |
| COWS\_GI | 2 | 1 | 1 Stomach cramps | 1 |
| COWS\_GI | 3 | 2 | 2 Nausea or loose stool | 2 |
| COWS\_GI | 4 | 3 | 3 Vomiting or diarrhea | 3 |
| COWS\_GI | 5 | 5 | 5 Multiple episodes of diarrhea or vomiting | 5 |
| COWS\_TREMOR | 1 | 0 | 0 No tremor | 0 |
| COWS\_TREMOR | 2 | 1 | 1 Tremor can be felt, but not observed | 1 |
| COWS\_TREMOR | 3 | 2 | 2 Slight tremor observable | 2 |
| COWS\_TREMOR | 4 | 4 | 4 Gross tremor or muscle twitching | 4 |
| COWS\_YAWN | 1 | 0 | 0 No yawning | 0 |
| COWS\_YAWN | 2 | 1 | 1 Yawning once or twice during assessment | 1 |
| COWS\_YAWN | 3 | 2 | 2 Yawning three or more times during assessment | 2 |
| COWS\_YAWN | 4 | 4 | 4 Yawning several times/minute | 4 |
| COWS\_ANXIETY | 1 | 0 | 0 None | 0 |
| COWS\_ANXIETY | 2 | 1 | 1 Patient reports increasing irritability or anxiousness | 1 |
| COWS\_ANXIETY | 3 | 2 | 2 Patient obviously irritable or anxious | 2 |
| COWS\_ANXIETY | 4 | 4 | 4 Patient so irritable or anxious that participation in the assessment is difficult | 4 |
| COWS\_SKIN | 1 | 0 | 0 Skin is smooth | 0 |
| COWS\_SKIN | 2 | 3 | 3 Piloerection of skin can be felt or hairs standing up on arms | 3 |
| COWS\_SKIN | 3 | 5 | 5 Prominent piloerection | 5 |
| COWS\_ACK | 1 | ROOM | Provider in room |   |
| COWS\_ACK | 2 | COMING | Provider told, on the way |   |
| COWS\_ACK | 3 | 911 | 911 called |   |
| COWS\_ACK | 4 | WRONG | Reading rechecked and was wrong |   |

**Sheet: Rules**

| Rule\_ID \* | Priority \* | Trigger \* | Drug\_Class | Condition \* | Skip\_If\_Fired | Action \* | Message \* | Notify\_Role | Ack\_Set | Task\_Due\_Min | Task\_Close\_On | Source \* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COWS\_R01 | 1 | OnChange |   | \[COWS\_RR\] &lt; 10 OR \[COWS\_SPO2\] &lt; 92 OR \[COWS\_ALERT\] = 'U' |   | Stop | Breathing or alertness: respiratory rate below 10, SpO2 below 92%, or difficult to wake. Get the provider now. Give no buprenorphine. | PROV | COWS\_ACK |   |   | NP-07 rev. 4 sec. 5; sec. 6 A1 |
| COWS\_R02 | 2 | OnChange |   | \[COWS\_PHASE\] = 'AFTER' AND \[COWS\_TOTAL\] - \[COWS\_BASE\] &gt;= 5 AND HOURS(\[COWS\_FIRST\_DT\], \[COWS\_CHECK\_DT\]) &lt;= 4 AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01 | Stop | Precipitated withdrawal: the COWS total was {COWS\_BASE} at the last check before the first dose and is {COWS\_TOTAL} now. Get the provider now. | PROV | COWS\_ACK |   |   | NP-07 rev. 4 sec. 5; sec. 6 A2 |
| COWS\_R03 | 3 | OnChange |   | \[COWS\_TOTAL\] &gt;= 25 AND NOT (\[COWS\_PHASE\] = 'AFTER' AND \[COWS\_TOTAL\] - \[COWS\_BASE\] &gt;= 5 AND HOURS(\[COWS\_FIRST\_DT\], \[COWS\_CHECK\_DT\]) &lt;= 4) AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01;COWS\_R02 | Warn | Heavy withdrawal: the COWS total is {COWS\_TOTAL}, {COWS\_NAME}. Get the provider. | PROV |   |   |   | NP-07 rev. 4 sec. 5; sec. 6 A3 |
| COWS\_R06 | 4 | OnChange |   | \[COWS\_PHASE\] = 'BEFORE' AND \[COWS\_OPI\_KIND\] = 'MTD' AND \[COWS\_MTD\_DOSE\] &gt; 30 AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01 | Warn | Methadone {COWS\_MTD\_DOSE} mg a day is more than 30 mg. The provider decides. Not started by nursing at any score. | PROV |   |   |   | NP-07 rev. 4 sec. 3; sec. 6 A6 |
| COWS\_R04 | 5 | OnChange |   | \[COWS\_PHASE\] = 'BEFORE' AND HOURS(\[COWS\_LAST\_DT\], \[COWS\_CHECK\_DT\]) &lt; \[COWS\_WAIT\] AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01;COWS\_R06 | Warn | Too soon for the first dose. The wait is {COWS\_WAIT} hours since last use. It will be met at {COWS\_READY\_DT}. |   |   |   |   | NP-07 rev. 4 sec. 3; sec. 6 A4 |
| COWS\_R05 | 6 | OnChange |   | \[COWS\_PHASE\] = 'BEFORE' AND HOURS(\[COWS\_LAST\_DT\], \[COWS\_CHECK\_DT\]) &gt;= \[COWS\_WAIT\] AND \[COWS\_TOTAL\] &lt; \[COWS\_NEED\] AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01;COWS\_R06 | Warn | The wait is met, but the score is below the starting score. COWS total {COWS\_TOTAL}, needs at least {COWS\_NEED}. Repeat the check later in the visit. |   |   |   |   | NP-07 rev. 4 sec. 2 and 3; sec. 6 A5 |
| COWS\_R07 | 7 | OnChange |   | \[COWS\_PHASE\] = 'BEFORE' AND \[COWS\_UPT\] = 'POS' AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01 | Info | Pregnancy test is positive. This is not a reason to delay the start. | PROV |   |   |   | NP-07 rev. 4 sec. 6 A7 |
| COWS\_R08 | 8 | OnChange |   | \[COWS\_PHASE\] = 'BEFORE' AND HOURS(\[COWS\_LAST\_DT\], \[COWS\_CHECK\_DT\]) &gt;= \[COWS\_WAIT\] AND \[COWS\_TOTAL\] &gt;= \[COWS\_NEED\] AND \[COWS\_RR\] &gt;= 10 AND \[COWS\_SPO2\] &gt;= 92 AND (\[COWS\_ALERT\] = 'A' OR \[COWS\_ALERT\] = 'D') | COWS\_R01;COWS\_R06 | Info | Time and score are both met for the first dose. COWS total {COWS\_TOTAL}, needs at least {COWS\_NEED}. Sign this check before you chart the dose. |   |   |   |   | NP-07 rev. 4 sec. 3; sec. 6 A8 |
| COWS\_R09 | 9 | OnDose | BUP\_SL | TRUE |   | Task | COWS recheck, 60 minutes after buprenorphine dose | RN |   | 60 | NEXT\_RECORD | NP-07 rev. 4 sec. 4; sec. 6 A9 |

**Sheet: Terms**

| Term\_Code \* | Term\_Name \* | Data\_Type \* | Units | LOINC | Allowed\_Values |
|---|---|---|---|---|---|
| SCR\_COWS\_DT | COWS check, date and time | DateTime |   |   |   |
| SU\_LAST\_OPI\_KIND | Last opioid used, kind | Coded |   |   | SA\|ER\|FEN\|MTD |
| SU\_LAST\_OPI\_EST | Last opioid use, time is an estimate | YesNo |   |   |   |
| SU\_ALC\_BZD\_24H | Alcohol or benzodiazepine, last 24 hours | YesNo |   |   |   |
| SCR\_COWS\_02 | COWS item 2, sweating | Coded |   |   | 0\|1\|2\|3\|4 |
| SCR\_COWS\_03 | COWS item 3, restlessness | Coded |   |   | 0\|1\|3\|5 |
| SCR\_COWS\_04 | COWS item 4, pupil size | Coded |   |   | 0\|1\|2\|5 |
| SCR\_COWS\_05 | COWS item 5, bone or joint aches | Coded |   |   | 0\|1\|2\|4 |
| SCR\_COWS\_06 | COWS item 6, runny nose or tearing | Coded |   |   | 0\|1\|2\|4 |
| SCR\_COWS\_07 | COWS item 7, GI upset | Coded |   |   | 0\|1\|2\|3\|5 |
| SCR\_COWS\_08 | COWS item 8, tremor | Coded |   |   | 0\|1\|2\|4 |
| SCR\_COWS\_09 | COWS item 9, yawning | Coded |   |   | 0\|1\|2\|4 |
| SCR\_COWS\_10 | COWS item 10, anxiety or irritability | Coded |   |   | 0\|1\|2\|4 |
| SCR\_COWS\_11 | COWS item 11, gooseflesh skin | Coded |   |   | 0\|3\|5 |

## FRM-0044\_COWS\_test\_script.xlsx

[Open the file](output/FRM-0044_COWS_test_script.xlsx) · Excel workbook, 26 KB

**Sheet: Start here**

| FRM-0044 COWS flowsheet: test script |   |   |
|---|---|---|
| For Andrea Kelly, in the Larkfield training copy. The form follows NP-07 rev. 4. |   |   |
| Results |   |   |
|   | Tested by |   |
|   | Date tested |   |
|   | Cutoff tests | 0 passed, 0 failed, 97 to do, of 97 |
|   | February checks | 0 passed, 0 failed, 32 to do, of 32 (23 checks and 9 doses) |
| Before you start |   |   |
|   | Ask Frank for | FRM-0044 imported in the training copy; your nurse sign-in; and a test provider sign-in, open in a second window. The provider pop-ups only show there. |
|   | Orders | A sublingual buprenorphine-naloxone order on the MAR for ZZTEST-09, 10, 11, 12, 13, 14, 15, 17, 18, 19. Those patients get doses. |
|   | Visits | Book every visit as MAT\_START. The form is not offered in other visit types. |
| How to work through it |   |   |
|   | Order of cases | Go top to bottom. Within a visit, each row carries on from the row above. |
|   | "New check" | Open a new FRM-0044 in that visit. Set the date and time first, then go down the form in order. |
|   | "Same check" | Keep the form open and change only what the row names. |
|   | Answers | Each COWS answer starts with its points, as on F-12. "Sweating 2" means the answer that starts with 2. |
|   | When alerts show | They show as you type, not at signing. A2 to A8 wait until RR, SpO2 and alertness are all in, so that nothing else can show with A1. |
|   | "No longer applies" | A message you closed stays closed. A banner should go away by itself. |
|   | Pass | Everything in "What you should see" is there, and nothing else pops up on either screen. If not, mark Fail and write what you saw. |
| Good to know |   |   |
|   | Dates | Parts 1 to 11 use March 5, 2026. The February checks use their real dates. Part 12 uses today and the real time. |
|   | Recheck due time | Larkfield counts the 60 minutes from when the dose is charted. For back-dated doses, just check that the task appears. Check the due time in Part 12. |
|   | February sheets | Enter what is in the "What to enter" column. The pulse item on paper is not typed in, because the form scores it. |
|   | Alcohol/benzo on 26-018 | Yes, as on the sheet, though she told us only after the dose. It sets off no alert either way. |

**Sheet: Cutoff tests**

| Case | What it tests | Patient, visit | What to enter | Alerts | What you should see | What you saw | Pass / Fail | Initials |
|---|---|---|---|---|---|---|---|---|
| Part 1. The form opens, and pulse scoring |   |   |   |   |   |   |   |   |
| 1.1 | Form set-up | ZZTEST-01<br>Visit 1 | Open a new MAT\_START visit and start FRM-0044. | None | Date and time is filled with now. Everything else is empty. "Before or after the first dose" says BEFORE. The section "Before the first dose" shows; "After the first dose" does not. |   |   |   |
| 1.2 | Wording and points | ZZTEST-01<br>Visit 1 | Same check. Hold it beside F-12. Read items 1 to 11 and open each answer list. | None | Wording and points are the same as F-12 on all 11 items. There is no box to type points for item 1. |   |   |   |
| 1.3 | Pulse 80 or below scores 0 | ZZTEST-01<br>Visit 1, check 1 | Same check. Change the time of check to 03/05/2026 09:00. Enter pulse 80. Leave everything else empty. | None | Total and score name empty.  Pulse item scores 0.<br>No alert. |   |   |   |
| 1.4 | Pulse 81 scores 1 | ZZTEST-01<br>Visit 1, check 1 | Same check. Change pulse from 80 to 81. | None | Total and score name empty.  Pulse item scores 1.<br>No alert. |   |   |   |
| 1.5 | Pulse 100 scores 1 | ZZTEST-01<br>Visit 1, check 1 | Same check. Change pulse from 81 to 100. | None | Total and score name empty.  Pulse item scores 1.<br>No alert. |   |   |   |
| 1.6 | Pulse 101 scores 2 | ZZTEST-01<br>Visit 1, check 1 | Same check. Change pulse from 100 to 101. | None | Total and score name empty.  Pulse item scores 2.<br>No alert. |   |   |   |
| 1.7 | Pulse 120 scores 2 | ZZTEST-01<br>Visit 1, check 1 | Same check. Change pulse from 101 to 120. | None | Total and score name empty.  Pulse item scores 2.<br>No alert. |   |   |   |
| 1.8 | Pulse over 120 scores 4 | ZZTEST-01<br>Visit 1, check 1 | Same check. Change pulse from 120 to 121.<br>Close without signing. | None | Total and score name empty.  Pulse item scores 4.<br>No alert. |   |   |   |
| Part 2. Points and the total |   |   |   |   |   |   |   |   |
| 2.1 | No total with 10 of 11 items (pulse missing) | ZZTEST-02<br>Visit 1, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Leave the section "Before the first dose" empty.<br>Pulse left empty. Sweating 0, restlessness 0, pupils 0, aches 0, nose 0, GI 0, tremor 0, yawning 0, anxiety 0, gooseflesh 0. | None | Total and score name empty.  Pulse item empty.<br>No alert. |   |   |   |
| 2.2 | Total appears at 11 of 11. Zero shows as 0, not empty | ZZTEST-02<br>Visit 1, check 1 | Same check. Pulse: enter 70. | None | Total 0, minimal.  Pulse item scores 0.<br>No alert. |   |   |   |
| 2.3 | Points of every second answer | ZZTEST-02<br>Visit 1, check 1 | Same check. Change pulse from 70 to 90, sweating from 0 to 1, restlessness from 0 to 1, pupils from 0 to 1, aches from 0 to 1, nose from 0 to 1, GI from 0 to 1, tremor from 0 to 1, yawning from 0 to 1, anxiety from 0 to 1, gooseflesh from 0 to 3. | None | Total 13, moderate.  Pulse item scores 1.<br>No alert. |   |   |   |
| 2.4 | Points of every third answer | ZZTEST-02<br>Visit 1, check 1 | Same check. Change pulse from 90 to 110, sweating from 1 to 2, restlessness from 1 to 3, pupils from 1 to 2, aches from 1 to 2, nose from 1 to 2, GI from 1 to 2, tremor from 1 to 2, yawning from 1 to 2, anxiety from 1 to 2, gooseflesh from 3 to 5. | A3 | Total 26, moderately severe.  Pulse item scores 2.<br>Message box (A3): "Heavy withdrawal: the COWS total is 26, moderately severe. Get the provider."<br>No other alert.<br>Provider's screen: A3 pops up. |   |   |   |
| 2.5 | Points of every fourth answer | ZZTEST-02<br>Visit 1, check 1 | Same check. Change pulse from 110 to 130, sweating from 2 to 3, restlessness from 3 to 5, pupils from 2 to 5, aches from 2 to 4, nose from 2 to 4, GI from 2 to 3, tremor from 2 to 4, yawning from 2 to 4, anxiety from 2 to 4. | None | Total 45, severe.  Pulse item scores 4.<br>No second A3 message.<br>Nothing new pops up. |   |   |   |
| 2.6 | Highest total is 48 | ZZTEST-02<br>Visit 1, check 1 | Same check. Change sweating from 3 to 4, GI from 3 to 5.<br>Close without signing. | None | Total 48, severe.  Pulse item scores 4.<br>No second A3 message.<br>Nothing new pops up. |   |   |   |
| 2.7 | No total with 10 of 11 items (gooseflesh missing) | ZZTEST-02<br>Visit 2, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Fentanyl. Last use 03/04/2026 08:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh left empty. | None | Total and score name empty.  Pulse item scores 1.<br>No alert. |   |   |   |
| 2.8 | Cannot sign an unfinished check | ZZTEST-02<br>Visit 2 | Same check. Press Sign. | None | Larkfield refuses and points to item 11. |   |   |   |
| 2.9 | Total appears with the last item | ZZTEST-02<br>Visit 2, check 1 | Same check. Gooseflesh: enter 0.<br>Close without signing. | A8 | Total 13, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 13, needs at least 13. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| Part 3. Score names, both sides of each cutoff |   |   |   |   |   |   |   |   |
| 3.1 | 4 is minimal | ZZTEST-03<br>Visit 1, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Leave the section "Before the first dose" empty.<br>Pulse 72. Sweating 1, restlessness 1, pupils 1, aches 1, nose 0, GI 0, tremor 0, yawning 0, anxiety 0, gooseflesh 0. | None | Total 4, minimal.  Pulse item scores 0.<br>No alert. |   |   |   |
| 3.2 | 5 is mild | ZZTEST-03<br>Visit 1, check 1 | Same check. Change nose from 0 to 1. | None | Total 5, mild.  Pulse item scores 0.<br>No alert. |   |   |   |
| 3.3 | 12 is mild | ZZTEST-03<br>Visit 1, check 1 | Same check. Change sweating from 1 to 2, aches from 1 to 2, nose from 1 to 2, GI from 0 to 2, tremor from 0 to 1, anxiety from 0 to 1. | None | Total 12, mild.  Pulse item scores 0.<br>No alert. |   |   |   |
| 3.4 | 13 is moderate | ZZTEST-03<br>Visit 1, check 1 | Same check. Change yawning from 0 to 1. | None | Total 13, moderate.  Pulse item scores 0.<br>No alert. |   |   |   |
| 3.5 | 24 is moderate | ZZTEST-03<br>Visit 1, check 1 | Same check. Change sweating from 2 to 3, restlessness from 1 to 3, pupils from 1 to 2, aches from 2 to 4, GI from 2 to 3, tremor from 1 to 2, yawning from 1 to 2, anxiety from 1 to 2, pulse from 72 to 85. | None | Total 24, moderate.  Pulse item scores 1.<br>No alert. |   |   |   |
| 3.6 | 25 is moderately severe | ZZTEST-03<br>Visit 1, check 1 | Same check. Change pulse from 85 to 105. | A3 | Total 25, moderately severe.  Pulse item scores 2.<br>Message box (A3): "Heavy withdrawal: the COWS total is 25, moderately severe. Get the provider."<br>No other alert.<br>Provider's screen: A3 pops up. |   |   |   |
| 3.7 | 36 is moderately severe | ZZTEST-03<br>Visit 1, check 1 | Same check. Change pulse from 105 to 125, pupils from 2 to 5, nose from 2 to 4, anxiety from 2 to 4, yawning from 2 to 4. | None | Total 36, moderately severe.  Pulse item scores 4.<br>No second A3 message.<br>Nothing new pops up. |   |   |   |
| 3.8 | 37 is severe | ZZTEST-03<br>Visit 1, check 1 | Same check. Change sweating from 3 to 4.<br>Close without signing. | None | Total 37, severe.  Pulse item scores 4.<br>No second A3 message.<br>Nothing new pops up. |   |   |   |
| Part 4. Wait and starting score (A4, A5, A8) |   |   |   |   |   |   |   |   |
| 4.1 | A4: Short-acting, 1 minute short of 12 hours | ZZTEST-04<br>Visit 1, check 1 | New check. 03/05/2026 08:59. RR 16, SpO2 98, BP 128/80, Alert.<br>Short-acting. Last use 03/04/2026 21:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 1, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A4 | Total 12, mild.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 12 hours since last use. It will be met at 03/05 09:00."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.2 | A8: Short-acting, 12 hours exactly, score 12 exactly | ZZTEST-04<br>Visit 1, check 1 | Same check. Change time of check from 08:59 to 09:00. | A8 | Total 12, mild.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 12, needs at least 12. Sign this check before you chart the dose."<br>A4 no longer applies.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.3 | A5: Short-acting, time met, score 11 | ZZTEST-04<br>Visit 1, check 1 | Same check. Change pupils from 2 to 1.<br>Close without signing. | A5 | Total 11, mild.  Pulse item scores 1.<br>Message box (A5): "The wait is met, but the score is below the starting score. COWS total 11, needs at least 12. Repeat the check later in the visit."<br>A8 banner is gone.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.4 | A4: Extended-release, 1 minute short of 24 hours | ZZTEST-04<br>Visit 2, check 1 | New check. 03/05/2026 08:59. RR 16, SpO2 98, BP 128/80, Alert.<br>Extended-release. Last use 03/04/2026 09:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 1, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A4 | Total 12, mild.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 24 hours since last use. It will be met at 03/05 09:00."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.5 | A8: Extended-release, 24 hours exactly, score 12 exactly | ZZTEST-04<br>Visit 2, check 1 | Same check. Change time of check from 08:59 to 09:00. | A8 | Total 12, mild.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 12, needs at least 12. Sign this check before you chart the dose."<br>A4 no longer applies.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.6 | A5: Extended-release, time met, score 11 | ZZTEST-04<br>Visit 2, check 1 | Same check. Change pupils from 2 to 1.<br>Close without signing. | A5 | Total 11, mild.  Pulse item scores 1.<br>Message box (A5): "The wait is met, but the score is below the starting score. COWS total 11, needs at least 12. Repeat the check later in the visit."<br>A8 banner is gone.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.7 | A4: Fentanyl, 1 minute short of 24 hours | ZZTEST-04<br>Visit 3, check 1 | New check. 03/05/2026 08:59. RR 16, SpO2 98, BP 128/80, Alert.<br>Fentanyl. Last use 03/04/2026 09:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A4 | Total 13, moderate.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 24 hours since last use. It will be met at 03/05 09:00."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.8 | A8: Fentanyl, 24 hours exactly, score 13 exactly | ZZTEST-04<br>Visit 3, check 1 | Same check. Change time of check from 08:59 to 09:00. | A8 | Total 13, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 13, needs at least 13. Sign this check before you chart the dose."<br>A4 no longer applies.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.9 | A5: Fentanyl, time met, score 12 | ZZTEST-04<br>Visit 3, check 1 | Same check. Change nose from 2 to 1.<br>Close without signing. | A5 | Total 12, mild.  Pulse item scores 1.<br>Message box (A5): "The wait is met, but the score is below the starting score. COWS total 12, needs at least 13. Repeat the check later in the visit."<br>A8 banner is gone.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.10 | A4: Methadone 30 mg, 1 minute short of 72 hours | ZZTEST-04<br>Visit 4, check 1 | New check. 03/05/2026 08:59. RR 16, SpO2 98, BP 128/80, Alert.<br>Methadone 30 mg a day. Last use 03/02/2026 09:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A4 | Total 13, moderate.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 72 hours since last use. It will be met at 03/05 09:00."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.11 | A8: Methadone 30 mg, 72 hours exactly, score 13 exactly | ZZTEST-04<br>Visit 4, check 1 | Same check. Change time of check from 08:59 to 09:00. | A8 | Total 13, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 13, needs at least 13. Sign this check before you chart the dose."<br>A4 no longer applies.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.12 | A5: Methadone 30 mg, time met, score 12 | ZZTEST-04<br>Visit 4, check 1 | Same check. Change nose from 2 to 1.<br>Close without signing. | A5 | Total 12, mild.  Pulse item scores 1.<br>Message box (A5): "The wait is met, but the score is below the starting score. COWS total 12, needs at least 13. Repeat the check later in the visit."<br>A8 banner is gone.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.13 | A4 alone when time and score are both low. An estimated time still counts. Alcohol/benzo Yes has no alert | ZZTEST-04<br>Visit 5, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Fentanyl. Last use 03/04/2026 12:30. Estimate Yes. Alcohol/benzo Yes. Pregnancy test Negative.<br>Pulse 92. Sweating 1, restlessness 1, pupils 1, aches 1, nose 1, GI 1, tremor 1, yawning 0, anxiety 0, gooseflesh 0.<br>Close without … | A4 | Total 8, mild.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 24 hours since last use. It will be met at 03/05 12:30."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 4.14 | Alcohol/benzo Yes does not hold back A8 | ZZTEST-04<br>Visit 6, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Fentanyl. Last use 03/04/2026 08:00. Estimate No. Alcohol/benzo Yes. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 0, anxiety 1, gooseflesh 0.<br>Close without … | A8 | Total 14, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 14, needs at least 13. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| Part 5. Methadone over 30 mg a day (A6) |   |   |   |   |   |   |   |   |
| 5.1 | A6: 31 mg. Time and score are met, but no A8 | ZZTEST-05<br>Visit 1, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Methadone 31 mg a day. Last use 03/02/2026 08:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A6 | Total 13, moderate.  Pulse item scores 1.<br>Message box (A6): "Methadone 31 mg a day is more than 30 mg. The provider decides. Not started by nursing at any score."<br>No other alert.<br>Provider's screen: A6 pops up. |   |   |   |
| 5.2 | A6: score now low, but no A5 | ZZTEST-05<br>Visit 1, check 1 | Same check. Change nose from 2 to 1. | None | Total 12, mild.  Pulse item scores 1.<br>No second A6 message.<br>Nothing new pops up. |   |   |   |
| 5.3 | A6: time now short, but no A4 | ZZTEST-05<br>Visit 1, check 1 | Same check. Change time of check to 03/04/2026 09:00. | None | Total 12, mild.  Pulse item scores 1.<br>No second A6 message.<br>Nothing new pops up. |   |   |   |
| 5.4 | 30 mg is not over 30: A6 goes, the 72-hour wait comes back | ZZTEST-05<br>Visit 1, check 1 | Same check. Change methadone dose from 31 to 30. | A4 | Total 12, mild.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 72 hours since last use. It will be met at 03/05 08:00."<br>A6 no longer applies.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 5.5 | 30.5 mg is over 30 | ZZTEST-05<br>Visit 1, check 1 | Same check. Change methadone dose from 30 to 30.5.<br>Close without signing. | A6 | Total 12, mild.  Pulse item scores 1.<br>Message box (A6): "Methadone 30.5 mg a day is more than 30 mg. The provider decides. Not started by nursing at any score."<br>A4 no longer applies.<br>No other alert.<br>Provider's screen: A6 pops up. |   |   |   |
| Part 6. Pregnancy test (A7) |   |   |   |   |   |   |   |   |
| 6.1 | A7: Positive. It does not hold back A8 | ZZTEST-06<br>Visit 1, check 1 | New check. 03/05/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Fentanyl. Last use 03/04/2026 08:00. Estimate No. Alcohol/benzo No. Pregnancy test Positive.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A7, A8 | Total 14, moderate.  Pulse item scores 1.<br>Banner (A7): "Pregnancy test is positive. This is not a reason to delay the start."<br>Banner (A8): "Time and score are both met for the first dose. COWS total 14, needs at least 13. Sign this check before you chart the dose."<br>No other … |   |   |   |
| 6.2 | Negative: no A7 | ZZTEST-06<br>Visit 1, check 1 | Same check. Change pregnancy test from Positive to Negative. | None | Total 14, moderate.  Pulse item scores 1.<br>A7 banner is gone.<br>A8 banner stays.<br>Nothing new pops up. |   |   |   |
| 6.3 | Not done: no A7 | ZZTEST-06<br>Visit 1, check 1 | Same check. Change pregnancy test from Negative to Not done. | None | Total 14, moderate.  Pulse item scores 1.<br>A8 banner stays.<br>Nothing new pops up. |   |   |   |
| 6.4 | Not applicable: no A7 | ZZTEST-06<br>Visit 1, check 1 | Same check. Change pregnancy test from Not done to Not applicable.<br>Close without signing. | None | Total 14, moderate.  Pulse item scores 1.<br>A8 banner stays.<br>Nothing new pops up. |   |   |   |
| Part 7. Breathing and alertness before the first dose (A1) |   |   |   |   |   |   |   |   |
| 7.1 | RR 10, SpO2 92 and Drowsy are all on the safe side: no A1 | ZZTEST-07<br>Visit 1, check 1 | New check. 03/05/2026 09:00. RR 10, SpO2 92, BP 128/80, Drowsy.<br>Fentanyl. Last use 03/04/2026 08:00. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 0, anxiety 1, gooseflesh 0. | A8 | Total 14, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 14, needs at least 13. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 7.2 | A1: RR 9 | ZZTEST-07<br>Visit 1, check 1 | Same check. Change respiratory rate from 10 to 9. | A1 | Total 14, moderate.  Pulse item scores 1.<br>Must-answer box (A1): "Breathing or alertness: respiratory rate below 10, SpO2 below 92%, or difficult to wake. Get the provider now. Give no buprenorphine."<br>A8 banner is gone.<br>No other alert.<br>Provider's screen: A1 pops up.<br>You cannot get … |   |   |   |
| 7.3 | Corrected reading: the other alerts come back | ZZTEST-07<br>Visit 1, check 1 | Same check. Change respiratory rate from 9 to 10. | A8 | Total 14, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 14, needs at least 13. Sign this check before you chart the dose."<br>A1 no longer applies.<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 7.4 | A1: SpO2 91 | ZZTEST-07<br>Visit 1, check 1 | Same check. Change SpO2 from 92 to 91. | A1 | Total 14, moderate.  Pulse item scores 1.<br>Must-answer box (A1): "Breathing or alertness: respiratory rate below 10, SpO2 below 92%, or difficult to wake. Get the provider now. Give no buprenorphine."<br>A8 banner is gone.<br>No other alert.<br>Provider's screen: A1 pops up.<br>Pick any reason. |   |   |   |

… (50 more rows in the original file)

**Sheet: February checks**

| Sheet, check | Patient, visit | What to enter | Total on paper | Correct total | Was the paper total right? | Alerts | What you should see | What you saw | Pass / Fail | Initials |
|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 26-011, 02/03/2026. street supply, fentanyl |   |   |   |   |   |   |   |   |   |   |
| 26-011 check 1 | ZZTEST-13<br>Visit 1, check 1 | New check. 02/03/2026 09:05. RR 16, SpO2 98, BP 128/82, Alert.<br>Fentanyl. Last use 02/02/2026 02:30. Estimate No. Alcohol/benzo No. Pregnancy test Not applicable.<br>Pulse 92. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 1, anxiety 1, gooseflesh 0.<br>Sign. | 14 | 14 | Right | A8 | Total 14, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 14, needs at least 13. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-011 dose 1 | ZZTEST-13<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/03/2026 09:20. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-011 check 2<br>"feels better" | ZZTEST-13<br>Visit 1, check 2 | New check. 02/03/2026 10:20. RR 14, SpO2 98, BP 122/78, Alert.<br>Pulse 84. Sweating 1, restlessness 0, pupils 1, aches 1, nose 1, GI 1, tremor 0, yawning 0, anxiety 1, gooseflesh 0.<br>Sign. | 7 | 7 | Right | None | Total 7, mild.  Pulse item scores 1.<br>No alert. |   |   |   |
| Sheet 26-012, 02/05/2026. oxycodone IR 30 mg tabs, pharmacy bottle seen |   |   |   |   |   |   |   |   |   |   |
| 26-012 check 1<br>"early, will wait in obs room" | ZZTEST-14<br>Visit 1, check 1 | New check. 02/05/2026 08:45. RR 16, SpO2 97, BP 134/86, Alert.<br>Short-acting. Last use 02/04/2026 22:30. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 88. Sweating 1, restlessness 1, pupils 1, aches 1, nose 1, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0.<br>Sign. | 9 | 9 | Right | A4 | Total 9, mild.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 12 hours since last use. It will be met at 02/05 10:30."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-012 check 2 | ZZTEST-14<br>Visit 1, check 2 | New check. 02/05/2026 11:40. RR 16, SpO2 98, BP 136/88, Alert.<br>Short-acting. Last use 02/04/2026 22:30. Estimate No. Alcohol/benzo No. Pregnancy test Negative.<br>Pulse 104. Sweating 2, restlessness 1, pupils 1, aches 2, nose 1, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh 0.<br>Sign. | 11 | 12 | WRONG. Items as written add to 12. | A8 | Total 12, mild.  Pulse item scores 2.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 12, needs at least 12. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-012 dose 1 | ZZTEST-14<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/05/2026 11:55. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-012 check 3 | ZZTEST-14<br>Visit 1, check 3 | New check. 02/05/2026 12:55. RR 15, SpO2 98, BP 126/80, Alert.<br>Pulse 82. Sweating 1, restlessness 0, pupils 1, aches 1, nose 1, GI 0, tremor 0, yawning 0, anxiety 1, gooseflesh 0.<br>Sign. | 6 | 6 | Right | None | Total 6, mild.  Pulse item scores 1.<br>No alert. |   |   |   |
| Sheet 26-014, 02/10/2026. "dope", treat as fentanyl.  Note on sheet: Dr. M in room 11:45, 2nd dose on his order. |   |   |   |   |   |   |   |   |   |   |
| 26-014 check 1 | ZZTEST-15<br>Visit 1, check 1 | New check. 02/10/2026 08:50. RR 16, SpO2 98, BP 130/84, Alert.<br>Fentanyl. Last use 02/09/2026 06:30. Estimate Yes. Alcohol/benzo No. Pregnancy test Not applicable.<br>Pulse 96. Sweating 2, restlessness 1, pupils 1, aches 2, nose 1, GI 2, tremor 1, yawning 0, anxiety 1, gooseflesh 0.<br>Sign. | 12 | 12 | Right | A5 | Total 12, mild.  Pulse item scores 1.<br>Message box (A5): "The wait is met, but the score is below the starting score. COWS total 12, needs at least 13. Repeat the check later in the visit."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-014 check 2 | ZZTEST-15<br>Visit 1, check 2 | New check. 02/10/2026 10:30. RR 18, SpO2 98, BP 138/88, Alert.<br>Fentanyl. Last use 02/09/2026 06:30. Estimate Yes. Alcohol/benzo No. Pregnancy test Not applicable.<br>Pulse 102. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 1, anxiety 1, gooseflesh 0.<br>Sign. | 16 | 16 | Right | A8 | Total 16, moderate.  Pulse item scores 2.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 16, needs at least 13. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-014 dose 1 | ZZTEST-15<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/10/2026 10:40. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-014 check 3<br>"much worse since dose, called Dr. M" | ZZTEST-15<br>Visit 1, check 3 | New check. 02/10/2026 11:40. RR 20, SpO2 98, BP 146/92, Alert.<br>Pulse 112. Sweating 3, restlessness 3, pupils 2, aches 2, nose 2, GI 3, tremor 2, yawning 1, anxiety 2, gooseflesh 0.<br>Sign. | 22 | 22 | Right | A2 | Total 22, moderate.  Pulse item scores 2.<br>Must-answer box (A2): "Precipitated withdrawal: the COWS total was 16 at the last check before the first dose and is 22 now. Get the provider now."<br>No other alert.<br>Provider's screen: A2 pops up.<br>Pick any reason. |   |   |   |
| 26-014 dose 2 | ZZTEST-15<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/10/2026 11:50. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-014 check 4<br>"settling" | ZZTEST-15<br>Visit 1, check 4 | New check. 02/10/2026 12:45. RR 18, SpO2 98, BP 140/88, Alert.<br>Pulse 104. Sweating 3, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 1, anxiety 2, gooseflesh 0.<br>Sign. | 18 | 18 | Right | None | Total 18, moderate.  Pulse item scores 2.<br>No alert. |   |   |   |
| Sheet 26-015, 02/12/2026. methadone, OTP guest dose letter on file.  Note on sheet: To Dr. M. Not started by nursing. Back to OTP, see his note. |   |   |   |   |   |   |   |   |   |   |
| 26-015 check 1 | ZZTEST-16<br>Visit 1, check 1 | New check. 02/12/2026 09:10. RR 16, SpO2 97, BP 132/84, Alert.<br>Methadone 40 mg a day. Last use 02/09/2026 07:00. Estimate No. Alcohol/benzo No. Pregnancy test Not applicable.<br>Pulse 100. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 1, anxiety 2, gooseflesh … | 16 | 15 | WRONG. Pulse 100 scores 1, not 2. | A6 | Total 15, moderate.  Pulse item scores 1.<br>Message box (A6): "Methadone 40 mg a day is more than 30 mg. The provider decides. Not started by nursing at any score."<br>No other alert.<br>Provider's screen: A6 pops up. |   |   |   |
| Sheet 26-017, 02/17/2026. fentanyl, smoked.  Note on sheet: UPT pos, pt aware. CM called OB. 2nd dose 8 mg per CM. |   |   |   |   |   |   |   |   |   |   |
| 26-017 check 1<br>"miserable but too soon" | ZZTEST-17<br>Visit 1, check 1 | New check. 02/17/2026 09:00. RR 20, SpO2 98, BP 142/90, Alert.<br>Fentanyl. Last use 02/16/2026 13:15. Estimate No. Alcohol/benzo No. Pregnancy test Positive.<br>Pulse 118. Sweating 3, restlessness 3, pupils 2, aches 4, nose 2, GI 3, tremor 2, yawning 2, anxiety 2, gooseflesh 0.<br>Sign. | 25 | 25 | Right | A3, A4, A7 | Total 25, moderately severe.  Pulse item scores 2.<br>Message box (A3): "Heavy withdrawal: the COWS total is 25, moderately severe. Get the provider."<br>Message box (A4): "Too soon for the first dose. The wait is 24 hours since last use. It will be met at 02/17 13:15."<br>Banner (A7): "Pregnancy … |   |   |   |
| 26-017 check 2 | ZZTEST-17<br>Visit 1, check 2 | New check. 02/17/2026 13:25. RR 20, SpO2 98, BP 144/90, Alert.<br>Fentanyl. Last use 02/16/2026 13:15. Estimate No. Alcohol/benzo No. Pregnancy test Positive.<br>Pulse 116. Sweating 3, restlessness 3, pupils 2, aches 4, nose 2, GI 3, tremor 2, yawning 2, anxiety 4, gooseflesh 0.<br>Sign. | 27 | 27 | Right | A3, A7, A8 | Total 27, moderately severe.  Pulse item scores 2.<br>Message box (A3): "Heavy withdrawal: the COWS total is 27, moderately severe. Get the provider."<br>Banner (A7): "Pregnancy test is positive. This is not a reason to delay the start."<br>Banner (A8): "Time and score are both met for the first … |   |   |   |
| 26-017 dose 1 | ZZTEST-17<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/17/2026 13:35. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-017 check 3<br>"vomited x3" | ZZTEST-17<br>Visit 1, check 3 | New check. 02/17/2026 14:35. RR 22, SpO2 98, BP 150/94, Alert.<br>Pulse 124. Sweating 4, restlessness 3, pupils 5, aches 4, nose 2, GI 5, tremor 2, yawning 1, anxiety 4, gooseflesh 0.<br>Sign. | 34 | 34 | Right | A2 | Total 34, moderately severe.  Pulse item scores 4.<br>Must-answer box (A2): "Precipitated withdrawal: the COWS total was 27 at the last check before the first dose and is 34 now. Get the provider now."<br>No other alert.<br>Provider's screen: A2 pops up.<br>Pick any reason. |   |   |   |
| 26-017 dose 2 | ZZTEST-17<br>Visit 1 | Chart 8 mg buprenorphine-naloxone SL on the MAR at 02/17/2026 14:45. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-017 check 4 | ZZTEST-17<br>Visit 1, check 4 | New check. 02/17/2026 15:35. RR 18, SpO2 98, BP 138/86, Alert.<br>Pulse 108. Sweating 3, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 1, anxiety 2, gooseflesh 0.<br>Sign. | 18 | 18 | Right | None | Total 18, moderate.  Pulse item scores 2.<br>No alert. |   |   |   |
| Sheet 26-018, 02/19/2026. morphine ER 60.  Note on sheet: Told us after the dose she took alprazolam overnight. |   |   |   |   |   |   |   |   |   |   |
| 26-018 check 1<br>"tremor line left blank on sheet" | ZZTEST-18<br>Visit 1, check 1 | New check. 02/19/2026 09:15. RR 14, SpO2 96, BP 118/74, Alert.<br>Extended-release. Last use 02/18/2026 07:30. Estimate No. Alcohol/benzo Yes. Pregnancy test Negative.<br>Pulse 90. Sweating 2, restlessness 1, pupils 1, aches 2, nose 1, GI 2, tremor left empty, yawning 1, anxiety 1, gooseflesh … | 12 | None | WRONG. Item 8 was left blank, so there is no valid total. | None | Total and score name empty.  Pulse item scores 1.<br>No alert.<br>Sign is refused, because item 8 is empty. |   |   |   |
| 26-018 check 2<br>"redone in full" | ZZTEST-18<br>Visit 1, check 2 | New check. 02/19/2026 09:40. RR 14, SpO2 96, BP 118/74, Alert.<br>Extended-release. Last use 02/18/2026 07:30. Estimate No. Alcohol/benzo Yes. Pregnancy test Negative.<br>Pulse 90. Sweating 2, restlessness 1, pupils 1, aches 2, nose 1, GI 2, tremor 1, yawning 1, anxiety 1, gooseflesh 0.<br>Sign. | 13 | 13 | Right | A8 | Total 13, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 13, needs at least 12. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-018 dose 1 | ZZTEST-18<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/19/2026 09:50. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-018 check 3<br>"CM to room" | ZZTEST-18<br>Visit 1, check 3 | New check. 02/19/2026 10:50. RR 9, SpO2 93, BP 104/66, Drowsy.<br>Pulse 72. Sweating 0, restlessness 0, pupils 0, aches 1, nose 0, GI 0, tremor 0, yawning 0, anxiety 0, gooseflesh 0.<br>Sign. | 1 | 1 | Right | A1 | Total 1, minimal.  Pulse item scores 0.<br>Must-answer box (A1): "Breathing or alertness: respiratory rate below 10, SpO2 below 92%, or difficult to wake. Get the provider now. Give no buprenorphine."<br>No other alert.<br>Provider's screen: A1 pops up.<br>Pick any reason. |   |   |   |
| 26-018 check 4<br>"wide awake, ate" | ZZTEST-18<br>Visit 1, check 4 | New check. 02/19/2026 11:30. RR 14, SpO2 96, BP 110/70, Alert.<br>Pulse 76. Sweating 0, restlessness 0, pupils 0, aches 1, nose 0, GI 1, tremor 0, yawning 0, anxiety 0, gooseflesh 0.<br>Sign. | 2 | 2 | Right | None | Total 2, minimal.  Pulse item scores 0.<br>No alert. |   |   |   |
| Sheet 26-019, 02/24/2026. methadone, tapering, 30 mg.  Note on sheet: Stayed past lunch for obs. |   |   |   |   |   |   |   |   |   |   |
| 26-019 check 1 | ZZTEST-19<br>Visit 1, check 1 | New check. 02/24/2026 09:30. RR 16, SpO2 97, BP 130/82, Alert.<br>Methadone 30 mg a day. Last use 02/21/2026 06:45. Estimate No. Alcohol/benzo No. Pregnancy test Not applicable.<br>Pulse 98. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 1, tremor 1, yawning 0, anxiety 1, gooseflesh … | 13 | 13 | Right | A8 | Total 13, moderate.  Pulse item scores 1.<br>Banner (A8): "Time and score are both met for the first dose. COWS total 13, needs at least 13. Sign this check before you chart the dose."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |
| 26-019 dose 1 | ZZTEST-19<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/24/2026 09:45. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-019 check 2 | ZZTEST-19<br>Visit 1, check 2 | New check. 02/24/2026 10:45. RR 16, SpO2 97, BP 134/84, Alert.<br>Pulse 101. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 1, anxiety 2, gooseflesh 0.<br>Sign. | 17 | 17 | Right | None | Total 17, moderate.  Pulse item scores 2.<br>No alert. |   |   |   |
| 26-019 check 3 | ZZTEST-19<br>Visit 1, check 3 | New check. 02/24/2026 11:50. RR 18, SpO2 97, BP 138/86, Alert.<br>Pulse 106. Sweating 3, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 1, anxiety 2, gooseflesh 0.<br>Sign. | 17 | 18 | WRONG. Items as written add to 18. | A2 | Total 18, moderate.  Pulse item scores 2.<br>Must-answer box (A2): "Precipitated withdrawal: the COWS total was 13 at the last check before the first dose and is 18 now. Get the provider now."<br>No other alert.<br>Provider's screen: A2 pops up.<br>Pick any reason. |   |   |   |
| 26-019 dose 2 | ZZTEST-19<br>Visit 1 | Chart 4 mg buprenorphine-naloxone SL on the MAR at 02/24/2026 12:00. |   |   |   | A9 | Worklist task for the nurse (A9): "COWS recheck, 60 minutes after buprenorphine dose". Due 60 minutes after charting.<br>Provider's screen: nothing. |   |   |   |
| 26-019 check 4<br>"loose stool x2, says same as he felt all week" | ZZTEST-19<br>Visit 1, check 4 | New check. 02/24/2026 14:20. RR 18, SpO2 97, BP 136/86, Alert.<br>Pulse 104. Sweating 3, restlessness 1, pupils 2, aches 2, nose 2, GI 3, tremor 1, yawning 1, anxiety 2, gooseflesh 0.<br>Sign. | 19 | 19 | Right | None | Total 19, moderate.  Pulse item scores 2.<br>No alert. |   |   |   |
| Sheet 26-021, 02/26/2026. hydrocodone/APAP 10s.  Note on sheet: Could not stay. Rebooked 3/3. |   |   |   |   |   |   |   |   |   |   |
| 26-021 check 1 | ZZTEST-20<br>Visit 1, check 1 | New check. 02/26/2026 09:00. RR 16, SpO2 98, BP 128/80, Alert.<br>Short-acting. Last use 02/25/2026 21:15. Estimate Yes. Alcohol/benzo No. Pregnancy test Not applicable.<br>Pulse 94. Sweating 2, restlessness 1, pupils 2, aches 2, nose 2, GI 2, tremor 1, yawning 0, anxiety 1, gooseflesh 0.<br>Sign. | 14 | 14 | Right | A4 | Total 14, moderate.  Pulse item scores 1.<br>Message box (A4): "Too soon for the first dose. The wait is 12 hours since last use. It will be met at 02/26 09:15."<br>No other alert.<br>Provider's screen: nothing. |   |   |   |

**Sheet: Alerts and coverage**

| Alert | When it shows | How it appears | Wording on the screen | Provider pop-up | Cutoff cases that set it off | February checks that set it off | Rule in the form |
|---|---|---|---|---|---|---|---|
| A1 | RR below 10, SpO2 below 92%, or difficult to wake. Before and after the first dose | Must-answer box | Breathing or alertness: respiratory rate below 10, SpO2 below 92%, or difficult to wake. Get the provider now. Give no buprenorphine. | Yes | 7.2, 7.4, 7.6, 7.7, 7.9, 11.4, 11.6, 11.8, 11.9 | 26-018 check 3 | COWS\_R01 |
| A2 | After the first dose, up to and including 4 hours: total is 5 or more above the last check before it | Must-answer box | Precipitated withdrawal: the COWS total was \[score before\] at the last check before the first dose and is \[total\] now. Get the provider now. | Yes | 9.5, 9.7, 9.8, 10.6, 10.8, 11.10 | 26-014 check 3; 26-017 check 3; 26-019 check 3 | COWS\_R02 |
| A3 | Total 25 or more, before and after the first dose. Left off when A2 shows | Message box | Heavy withdrawal: the COWS total is \[total\], \[score name\]. Get the provider. | Yes | 2.4, 3.6, 7.8, 8.2, 8.3, 8.4, 10.4, 10.7 | 26-017 check 1, check 2 | COWS\_R03 |
| A4 | Before the first dose: wait is not met | Message box | Too soon for the first dose. The wait is \[hours\] hours since last use. It will be met at \[date and time\]. | No | 4.1, 4.4, 4.7, 4.10, 4.13, 5.4, 7.8, 8.1 | 26-012 check 1; 26-017 check 1; 26-021 check 1 | COWS\_R04 |
| A5 | Before the first dose: wait is met, total below the starting score | Message box | The wait is met, but the score is below the starting score. COWS total \[total\], needs at least \[starting score\]. Repeat the check later in the visit. | No | 4.3, 4.6, 4.9, 4.12, 9.1 | 26-014 check 1 | COWS\_R05 |
| A6 | Before the first dose: methadone over 30 mg a day. A4, A5 and A8 do not show | Message box | Methadone \[dose\] mg a day is more than 30 mg. The provider decides. Not started by nursing at any score. | Yes | 5.1, 5.5, 8.4 | 26-015 check 1 | COWS\_R06 |
| A7 | Before the first dose: pregnancy test Positive | Banner | Pregnancy test is positive. This is not a reason to delay the start. | Yes | 6.1, 7.8, 8.4, 11.1 | 26-017 check 1, check 2 | COWS\_R07 |
| A8 | Before the first dose: wait and starting score both met | Banner | Time and score are both met for the first dose. COWS total \[total\], needs at least \[starting score\]. Sign this check before you chart the dose. | No | 2.9, 4.2, 4.5, 4.8, 4.11, 4.14, 6.1, 7.1, 7.3, 7.5, 8.3, 9.2, 10.1, 11.1, 12.1, 12.7 | 26-011 check 1; 26-012 check 2; 26-014 check 2; 26-017 check 2; 26-018 check 2; 26-019 check 1 | COWS\_R08 |
| A9 | Every sublingual buprenorphine dose charted on the MAR | Worklist task, due in 60 minutes. Closes when the next check is signed | COWS recheck, 60 minutes after buprenorphine dose | No | 9.3, 9.6, 10.2, 11.2, 12.2, 12.5, 12.8 | 26-011 dose 1; 26-012 dose 1; 26-014 dose 1, dose 2; 26-017 dose 1, dose 2; 26-018 dose 1; 26-019 dose 1, dose 2 | COWS\_R09 |
|   | Cutoff | Case just short of it | Case at or past it |   |   |   |   |
|   | Pulse 80 / 81 | 1.3 | 1.4 |   |   |   |   |
|   | Pulse 100 / 101 | 1.5 | 1.6 |   |   |   |   |
|   | Pulse 120 / 121 | 1.7 | 1.8 |   |   |   |   |
|   | Total with 10 of 11 items / all 11 | 2.1, 2.7 | 2.2, 2.9 |   |   |   |   |
|   | Score name, 4 / 5 | 3.1 | 3.2 |   |   |   |   |
|   | Score name, 12 / 13 | 3.3 | 3.4 |   |   |   |   |
|   | Score name, 24 / 25 | 3.5 | 3.6 |   |   |   |   |
|   | Score name, 36 / 37 | 3.7 | 3.8 |   |   |   |   |
|   | RR 10 / 9 | 7.1 before the dose; 11.3 after | 7.2 before the dose; 11.4 after |   |   |   |   |
|   | SpO2 92 / 91 | 7.1 before; 11.3 after | 7.4 before; 11.6 after |   |   |   |   |
|   | Drowsy / Difficult to wake | 7.1 before; 11.3 after | 7.6 before; 11.8 after |   |   |   |   |
|   | Rise after the dose, 4 / 5 | 9.4, 10.5 | 9.5, 10.6 |   |   |   |   |
|   | A2 window, 4 hours exactly / 4 hours 1 minute | 9.8, 10.8 (A2 shows) | 9.9, 10.7 (A2 does not) |   |   |   |   |
|   | Total 24 / 25 for A3 | 8.1 before the dose; 10.3 after | 8.2 before; 10.4 after |   |   |   |   |
|   | Short-acting: wait of 12 hours | 4.1 | 4.2 |   |   |   |   |
|   | Short-acting: starting score 11 / 12 | 4.3 | 4.2 |   |   |   |   |
|   | Extended-release: wait of 24 hours | 4.4 | 4.5 |   |   |   |   |
|   | Extended-release: starting score 11 / 12 | 4.6 | 4.5 |   |   |   |   |
|   | Fentanyl: wait of 24 hours | 4.7 | 4.8 |   |   |   |   |
|   | Fentanyl: starting score 12 / 13 | 4.9 | 4.8 |   |   |   |   |
|   | Methadone 30 mg: wait of 72 hours | 4.10 | 4.11 |   |   |   |   |
|   | Methadone 30 mg: starting score 12 / 13 | 4.12 | 4.11 |   |   |   |   |
|   | Methadone 30 mg / over 30 mg | 4.11, 5.4 | 5.1, 5.5 |   |   |   |   |
|   | Pregnancy test: other answers / Positive | 6.2, 6.3, 6.4 | 6.1 |   |   |   |   |
