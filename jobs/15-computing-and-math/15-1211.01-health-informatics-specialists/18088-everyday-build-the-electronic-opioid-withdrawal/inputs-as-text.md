# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-12\_COWS\_paper\_flowsheet.pdf

[Open the file](inputs/F-12_COWS_paper_flowsheet.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ECKINGTON RECOVERY MEDICINE,
PLLC
R Street NE, Washington, DC 20002
Opiate Withdrawal Flowsheet (COWS)
Form F-12, rev. 09/2022
Patient label
Date: ____________
Opioid used most recently: ______________________
Last use, date/time: ________________ est. [ ]
UPT: neg / pos / not done / NA
Methadone daily dose, if any: ________ mg
Alcohol or benzo in last 24 h: Y / N
Item (write the points for each check in the columns at right)
Check 1
Time:
Check 2
Time:
Check 3
Time:
Check 4
Time:
1. Resting pulse rate Measured after patient is sitting or lying for one minute
Rate, each check: ______ ______ ______ ______ beats/min
0  Pulse rate 80 or below
1  Pulse rate 81-100
2  Pulse rate 101-120
4  Pulse rate greater than 120
2. Sweating Over past 1/2 hour, not accounted for by room temperature or patient activity
0  No report of chills or flushing
1  Subjective report of chills or flushing
2  Flushed or observable moistness on face
3  Beads of sweat on brow or face
4  Sweat streaming off face
3. Restlessness Observation during assessment
0  Able to sit still
1  Reports difficulty sitting still, but is able to do so
3  Frequent shifting or extraneous movements of legs/arms
5  Unable to sit still for more than a few seconds
4. Pupil size
0  Pupils pinned or normal size for room light
1  Pupils possibly larger than normal for room light
2  Pupils moderately dilated
5  Pupils so dilated that only the rim of the iris is visible
5. Bone or joint aches If patient was having pain previously, only the additional component
attributed to opiate withdrawal is scored
0  Not present
1  Mild diffuse discomfort
2  Patient reports severe diffuse aching of joints/muscles
4  Patient is rubbing joints or muscles and is unable to sit still because of discomfort
6. Runny nose or tearing Not accounted for by cold symptoms or allergies
0  Not present
1  Nasal stuffiness or unusually moist eyes
2  Nose running or tearing
4  Nose constantly running or tears streaming down cheeks
7. GI upset Over last 1/2 hour
0  No GI symptoms
1  Stomach cramps
2  Nausea or loose stool
3  Vomiting or diarrhea
5  Multiple episodes of diarrhea or vomiting
8. Tremor Observation of outstretched hands
0  No tremor
1  Tremor can be felt, but not observed
2  Slight tremor observable
4  Gross tremor or muscle twitching
9. Yawning Observation during assessment
0  No yawning
1  Yawning once or twice during assessment
2  Yawning three or more times during assessment
4  Yawning several times/minute
10. Anxiety or irritability
0  None
1  Patient reports increasing irritability or anxiousness
2  Patient obviously irritable or anxious
4  Patient so irritable or anxious that participation in the assessment is difficult
11. Gooseflesh skin
0  Skin is smooth
3  Piloerection of skin can be felt or hairs standing up on arms
5  Prominent piloerection
TOTAL (add items 1 to 11)
RN initials
Vitals and doses on side 2

--- page 2 of 2 ---
Form F-12, side 2
Vitals
Check 1
Check 2
Check 3
Check 4
Resp rate /min
SpO2 % (room air)
BP
Alertness: A alert / D drowsy, wakes to voice / U difficult to wake
First bup dose: time ________ mg ______
2nd: ____
mg ____
3rd: ____
mg ____
Score: 5-12 = mild; 13-24 = moderate; 25-36 = moderately severe; more than 36 = severe withdrawal. Maximum 48.
For each item, choose the number that best describes the patient's signs or symptom. Rate on just the apparent relationship to opiate withdrawal. For example, if
heart rate is increased because the patient was jogging just prior to assessment, the increase in pulse rate would not add to the score.
Clinical Opiate Withdrawal Scale: Wesson DR, Ling W. J Psychoactive Drugs 2003;35(2):253-259. May be copied and used clinically.
```

## FRM-0031\_Naloxone\_kit\_export.xlsx

[Open the file](inputs/FRM-0031_Naloxone_kit_export.xlsx) · Excel workbook, 12 KB

**Sheet: Form**

| Form\_Code \* | Short\_Code \* | Form\_Title \* | Version \* | Visit\_Types \* | Sign\_Roles \* | Repeatable \* | Copy\_Forward \* | Replaces |
|---|---|---|---|---|---|---|---|---|
| FRM-0031 | NKD | Naloxone kit dispensing record | 1.2 | ALL | RN;PROV;PEER | N | N | F-19 |

**Sheet: Sections**

| Section\_No \* | Section\_Title \* | Show\_If |
|---|---|---|
| 1 | Kit given |   |
| 2 | Teaching |   |
| 3 | Refill | \[NKD\_REASON\] &lt;&gt; 'FIRST' |

**Sheet: Fields**

| Seq \* | Section\_No \* | Field\_ID \* | Label \* | Type \* | Term\_Code | Option\_Set | Required \* | Min | Max | Decimals | Units | Default | Show\_If | Formula | Result\_Type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 1 | NKD\_GIVEN\_DT | Date and time given | DateTime | MED\_NALOX\_DT |   | Y |   |   |   |   | NOW |   |   |   |
| 20 | 1 | NKD\_PRODUCT | Product | Choice | MED\_NALOX\_PROD | NKD\_PRODUCT | Y |   |   |   |   |   |   |   |   |
| 30 | 1 | NKD\_KITS | Number of kits | Number | MED\_NALOX\_QTY |   | Y | 1 | 4 | 0 | kits |   |   |   |   |
| 40 | 1 | NKD\_LOT | Lot number | Text | MED\_NALOX\_LOT |   | Y |   |   |   |   |   |   |   |   |
| 50 | 1 | NKD\_EXP\_DT | Expiration date | DateTime | MED\_NALOX\_EXP |   | Y |   |   |   |   |   |   |   |   |
| 60 | 1 | NKD\_DAYS\_LEFT | Days until it expires | Calc |   |   | N |   |   | 0 |   |   |   | HOURS(\[NKD\_GIVEN\_DT\], \[NKD\_EXP\_DT\]) / 24 | Number |
| 70 | 1 | NKD\_REASON | Reason for kit | Choice | MED\_NALOX\_RSN | NKD\_REASON | Y |   |   |   |   |   |   |   |   |
| 80 | 2 | NKD\_TAUGHT | Patient or family showed how to use it | YesNo | MED\_NALOX\_TEACH |   | Y |   |   |   |   |   |   |   |   |
| 90 | 2 | NKD\_TAUGHT\_WHO | Who was taught | Choice | MED\_NALOX\_WHO | NKD\_WHO | Y |   |   |   |   |   | \[NKD\_TAUGHT\] = 'Y' |   |   |
| 100 | 2 | NKD\_COMMENT | Comments | Text | MED\_NALOX\_CMT |   | N |   |   |   |   |   |   |   |   |
| 110 | 3 | NKD\_USED | Was the last kit used on someone? | YesNo | SU\_NALOX\_USED |   | Y |   |   |   |   |   |   |   |   |
| 120 | 3 | NKD\_USED\_NOTE | What happened | Text | SU\_NALOX\_NOTE |   | N |   |   |   |   |   | \[NKD\_USED\] = 'Y' |   |   |

… (more columns in the original file)

**Sheet: Options**

| Option\_Set \* | Seq \* | Value \* | Display \* | Score |
|---|---|---|---|---|
| NKD\_PRODUCT | 1 | NS4 | Nasal spray 4 mg, box of 2 |   |
| NKD\_PRODUCT | 2 | IM04 | Injection 0.4 mg/mL, 2 vials with syringes |   |
| NKD\_REASON | 1 | FIRST | First kit |   |
| NKD\_REASON | 2 | USED | Last kit was used |   |
| NKD\_REASON | 3 | LOST | Lost or stolen |   |
| NKD\_REASON | 4 | EXP | Expired |   |
| NKD\_WHO | 1 | PT | Patient |   |
| NKD\_WHO | 2 | FAM | Family or friend |   |
| NKD\_WHO | 3 | BOTH | Both |   |
| NKD\_ACK | 1 | SWAP | Swapped for an in-date kit |   |
| NKD\_ACK | 2 | TYPO | Date was typed wrong, corrected |   |

**Sheet: Rules**

| Rule\_ID \* | Priority \* | Trigger \* | Drug\_Class | Condition \* | Skip\_If\_Fired | Action \* | Message \* | Notify\_Role | Ack\_Set | Task\_Due\_Min | Task\_Close\_On | Source \* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NKD\_R01 | 1 | OnChange |   | \[NKD\_DAYS\_LEFT\] &lt; 0 |   | Stop | This kit is past its expiration date. Do not hand it out. Take another from the cabinet and put this one in the returns bin. |   | NKD\_ACK |   |   | MM-03 sec. 4 |
| NKD\_R02 | 2 | OnChange |   | \[NKD\_DAYS\_LEFT\] &lt; 90 | NKD\_R01 | Warn | This kit expires in {NKD\_DAYS\_LEFT} days. Use a later-dated one if there is one. |   |   |   |   | MM-03 sec. 4 |
| NKD\_R03 | 3 | OnSign |   | \[NKD\_TAUGHT\] = 'N' |   | Warn | No teaching charted. Offer it now or ask Peer Support to call the patient. | PEER |   |   |   | MM-03 sec. 6 |

**Sheet: Terms**

| Term\_Code \* | Term\_Name \* | Data\_Type \* | Units | LOINC | Allowed\_Values |
|---|---|---|---|---|---|
| MED\_NALOX\_RSN | Naloxone kit, reason given | Coded |   |   | FIRST\|USED\|LOST\|EXP |
| SU\_NALOX\_USED | Naloxone kit used on someone | YesNo |   |   |   |
| SU\_NALOX\_NOTE | Naloxone use, what happened | Text |   |   |   |

## Feb2026\_paper\_COWS\_checks.xlsx

[Open the file](inputs/Feb2026_paper_COWS_checks.xlsx) · Excel workbook, 10 KB

**Sheet: Visits**

| Sheet no. | Visit date | Opioid, as written | Kind (per NP-07) | Last use | Estimated? | Methadone mg/day | Alcohol/benzo 24 h | Dose 1 time | Dose 1 mg | Dose 2 time | Dose 2 mg | Notes on sheet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-011 | 2026-02-03 | street supply, fentanyl | Fentanyl | 2026-02-02 02:30 | N |   | N | 09:20 | 4 |   |   |   |
| 26-012 | 2026-02-05 | oxycodone IR 30 mg tabs, pharmacy bottle seen | Short-acting | 2026-02-04 22:30 | N |   | N | 11:55 | 4 |   |   |   |
| 26-014 | 2026-02-10 | "dope", treat as fentanyl | Fentanyl | 2026-02-09 06:30 | Y |   | N | 10:40 | 4 | 11:50 | 4 | Dr. M in room 11:45, 2nd dose on his order. |
| 26-015 | 2026-02-12 | methadone, OTP guest dose letter on file | Methadone | 2026-02-09 07:00 | N | 40 | N |   |   |   |   | To Dr. M. Not started by nursing. Back to OTP, see his note. |
| 26-017 | 2026-02-17 | fentanyl, smoked | Fentanyl | 2026-02-16 13:15 | N |   | N | 13:35 | 4 | 14:45 | 8 | UPT pos, pt aware. CM called OB. 2nd dose 8 mg per CM. |
| 26-018 | 2026-02-19 | morphine ER 60 | Extended-release | 2026-02-18 07:30 | N |   | Y | 09:50 | 4 |   |   | Told us after the dose she took alprazolam overnight. |
| 26-019 | 2026-02-24 | methadone, tapering, 30 mg | Methadone | 2026-02-21 06:45 | N | 30 | N | 09:45 | 4 | 12:00 | 4 | Stayed past lunch for obs. |
| 26-021 | 2026-02-26 | hydrocodone/APAP 10s | Short-acting | 2026-02-25 21:15 | Y |   | N |   |   |   |   | Could not stay. Rebooked 3/3. |

**Sheet: Checks**

| Sheet no. | Check | Time | Pulse rate | 1. Resting pulse rate | 2. Sweating | 3. Restlessness | 4. Pupil size | 5. Bone or joint aches | 6. Runny nose or tearing | 7. GI upset | 8. Tremor | 9. Yawning | 10. Anxiety or irritability | 11. Gooseflesh skin | Total as written |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-011 | 1 | 09:05 | 92 | 1 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 0 | 14 |
| 26-011 | 2 | 10:20 | 84 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 7 |
| 26-012 | 1 | 08:45 | 88 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 9 |
| 26-012 | 2 | 11:40 | 104 | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 0 | 11 |
| 26-012 | 3 | 12:55 | 82 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 6 |
| 26-014 | 1 | 08:50 | 96 | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 1 | 0 | 12 |
| 26-014 | 2 | 10:30 | 102 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 16 |
| 26-014 | 3 | 11:40 | 112 | 2 | 3 | 3 | 2 | 2 | 2 | 3 | 2 | 1 | 2 | 0 | 22 |
| 26-014 | 4 | 12:45 | 104 | 2 | 3 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 0 | 18 |
| 26-015 | 1 | 09:10 | 100 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 1 | 2 | 0 | 16 |
| 26-017 | 1 | 09:00 | 118 | 2 | 3 | 3 | 2 | 4 | 2 | 3 | 2 | 2 | 2 | 0 | 25 |
| 26-017 | 2 | 13:25 | 116 | 2 | 3 | 3 | 2 | 4 | 2 | 3 | 2 | 2 | 4 | 0 | 27 |
| 26-017 | 3 | 14:35 | 124 | 4 | 4 | 3 | 5 | 4 | 2 | 5 | 2 | 1 | 4 | 0 | 34 |
| 26-017 | 4 | 15:35 | 108 | 2 | 3 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 0 | 18 |
| 26-018 | 1 | 09:15 | 90 | 1 | 2 | 1 | 1 | 2 | 1 | 2 |   | 1 | 1 | 0 | 12 |
| 26-018 | 2 | 09:40 | 90 | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 0 | 13 |
| 26-018 | 3 | 10:50 | 72 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 26-018 | 4 | 11:30 | 76 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| 26-019 | 1 | 09:30 | 98 | 1 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 0 | 1 | 0 | 13 |
| 26-019 | 2 | 10:45 | 101 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 0 | 17 |
| 26-019 | 3 | 11:50 | 106 | 2 | 3 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 0 | 17 |
| 26-019 | 4 | 14:20 | 104 | 2 | 3 | 1 | 2 | 2 | 2 | 3 | 1 | 1 | 2 | 0 | 19 |
| 26-021 | 1 | 09:00 | 94 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 0 | 14 |

… (more columns in the original file)

**Sheet: Notes**

- Typed up from the paper F-12 sheets, February 2026, A. Kelly 3/5. Names and MRNs left off.
- Everything is as written on the sheet, including totals.
- 26-013, 26-016 and 26-020 were home starts and are not here.
- UPT was only written down before the first dose.
- Initials: AK Andrea Kelly, GJ Gregory Jones. In notes, CM is Cynthia, Dr. M is Dr. Morgan.

## Larkfield\_Form\_Import\_Guide\_8.3.pdf

[Open the file](inputs/Larkfield_Form_Import_Guide_8.3.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
Larkfield EHR  |  Form Builder Import Guide  |  Release 8.3  |  LF-DOC-2217 rev C, November 2025
Page 1
Form Builder Import Guide
Larkfield EHR, Release 8.3. For local administrators and clinical informatics staff.
1. What the import workbook does
A documentation form can be built on screen or loaded from a workbook. The workbook has six sheets: Form,
Sections, Fields, Options, Rules, Terms. Each has one header row and is read from row 2 down to the first empty
row. Do not rename sheets or reorder columns. Column headings marked * must be filled in. The import creates the
form in Draft in the training copy; a user with the Form Approver right moves it to Live.
2. Form and Sections
Column
What goes in it
Form_Code *
The form number, e.g. FRM-0031.
Short_Code *
2 to 5 letters. Starts every Field_ID, Option_Set and Rule_ID on the form, e.g. NKD.
Form_Title *, Version *
Title up to 60 characters. First import of a new form is 1.0.
Visit_Types *
Visit type codes the form is offered in, separated by semicolons, or ALL.
Sign_Roles *
Who can sign: RN, PROV (physician or NP), CNSL, PEER, ADMIN. Separate with
semicolons.
Repeatable *
Y if more than one record can be signed in one visit.
Copy_Forward *
Y opens a new record with the answers from the last one already filled in. N opens it
empty.
Replaces
Number of the paper or electronic form it replaces, if any.
Sections: Section_No *, Section_Title *,
Show_If
Sections display in number order. Show_If takes a condition (part 5). A section whose
condition is false is hidden, and its fields stay blank.
3. Fields and Options
One row per field, in display order (Seq). Field_ID: capitals, digits and underscore, 24 characters or fewer, unique on
the form, starting with the Short_Code and an underscore.
Type
Use
Columns that apply
Number
A typed number
Min, Max, Decimals, Units. Blank Min/Max takes the range held on the
term. A value outside the range is refused.
Choice
One answer from a list
Option_Set
YesNo
Yes or No. Stored as 'Y' or 'N'
-
DateTime
Date and time
Default may be NOW
Text
Free text to 500 characters
-
Calc
Worked out by the system, read only
Formula, Result_Type (Number, Text or DateTime), Decimals
Static
Words on the form, nothing stored
Label only, up to 250 characters
Label is up to 60 characters (Static: 250). Help_Text is up to 200 and prints in small type beneath the label. Required
is Y or N; a record cannot be signed while a visible field with Required = Y is blank. Static and Calc fields take N.
Show_If hides a single field in the same way as a section.
Options. One row per answer. Value is what is stored (up to 10 characters) and must be unique in the set. Display is
what the user sees (up to 120 characters). Score is an optional number that formulas can read with SCORE(). Scores
need not run in sequence, and they can be any number the form needs to look up from an answer. One set can serve
several fields.

--- page 2 of 3 ---
Larkfield EHR  |  Form Builder Import Guide  |  Release 8.3  |  LF-DOC-2217 rev C, November 2025
Page 2
4. Terms
Every Number, Choice, YesNo, DateTime and Text field stores to an observation term. A Calc needs a term only if it is
to be trended, reported or read by another form. Two fields on one form cannot share a term.
Where the site's term list already has an Active term with the same meaning and data type, use it: that keeps the
trend line in one piece. Retired terms are refused. A Choice field on an existing Coded term must use the
Allowed_Values held on the term; the Display wording is yours. If there is no suitable term, put a new one on the
Terms sheet. New Term_Codes are capitals, digits and underscore, 20 characters or fewer, beginning with one of the
site's group prefixes (VS_, SU_, SCR_, LAB_, MED_, ADM_). LOINC is optional and is used only by the lab and
registry interfaces; leave it blank if you do not have one.
Field type
Term Data_Type
Number, or Calc with Result_Type Number
Number
Choice
Coded
YesNo
YesNo
DateTime, or Calc with Result_Type DateTime
DateTime
Text, or Calc with Result_Type Text
Text
5. Formulas and conditions
Formula, Show_If and Condition share one language. Field names go in square brackets, text in single quotes.
Operators: + - * / = <> < <= > >= AND OR NOT and parentheses.
Function
Returns
SCORE([F])
The Score of the answer chosen in Choice field F. Blank if unanswered.
SUM(a, b, ...)
The total. Blanks are skipped, not treated as an error.
COUNT(a, b, ...)
How many of the items are not blank.
IF(condition, x, y)
x if the condition is true, otherwise y. IFs can be nested.
ISBLANK(x)
True if x is blank.
BLANK
An empty value, e.g. IF([A] = 1, [B], BLANK).
HOURS(a, b), MINUTES(a, b)
Time from a to b as a decimal, not rounded. Negative if b is earlier.
ADDHOURS(a, n)
The date and time n hours after a.
PRIOR([F])
F in the record of this form signed just before this one in the same visit.
PRIORWHERE([F], [G] = 'x')
F in the most recent earlier record of this form, same visit, in which G was x. G may be
a Calc. Only signed records are read.
VISIT.FIRST_DOSE_DT('class')
When the first dose of the drug class was charted on this visit's MAR. Blank if none.
VISIT.LAST_DOSE_DT('class')
As above, for the latest dose.
Drug classes: BUP_SL (sublingual buprenorphine, with or without naloxone), BUP_XR, NTX, NALOX, CLON,
ONDAN.
Blanks. Arithmetic on a blank gives a blank. A comparison with a blank is false, whichever way it points. NOT turns
that false into true, so NOT([X] >= 12) is true when X is empty; write [X] < 12 instead.
Example: a total that appears only when all three answers are in:
IF(COUNT([NKD_A], [NKD_B], [NKD_C]) = 3, SUM([NKD_A], [NKD_B], [NKD_C]), BLANK)

--- page 3 of 3 ---
Larkfield EHR  |  Form Builder Import Guide  |  Release 8.3  |  LF-DOC-2217 rev C, November 2025
Page 3
6. Rules
Column
What goes in it
Rule_ID *
Short_Code, underscore, R and two digits: NKD_R01.
Priority *
Whole number. Rules are tested from 1 upward.
Trigger *
OnChange: tested each time a field it uses changes. Fires once, and again only if the condition goes
false and then true. OnSign: tested when Sign is pressed, before the record is saved. OnDose: tested
when a dose of the class in Drug_Class is charted in the visit, whether or not the form is open.
Drug_Class
OnDose only.
Condition *
A condition as in part 5. For OnDose, TRUE means every dose of that class.
Skip_If_Fired
Rule_IDs separated by semicolons. If any of them is showing on the same record, this rule is not
shown. The rules named must have a lower Priority number.
Action *
Info: a banner on the form, no click needed. Warn: a message box closed with one click. Stop: a
message box that covers the form until the user picks a reason from Ack_Set; the reason is saved
with the record. Task: an item on the worklist of Notify_Role.
Message *
Up to 250 characters. {FIELD_ID} prints the field's current value; a DateTime prints as MM/DD
HH:MM. For a Task this is the task name.
Notify_Role
Info, Warn and Stop always show to the person charting. Roles listed here also get the message as a
pop-up on their own screen. For a Task, whose worklist.
Ack_Set
Stop only. An Option_Set from the Options sheet.
Task_Due_Min,
Task_Close_On
Task only. Minutes after the trigger, and NEXT_RECORD (closes when the next record of this form is
signed in the visit) or MANUAL.
Source *
The policy or order the rule comes from, with section number.
7. Checks made at import
The import stops and lists the row if: a starred column is empty; a Field_ID, Rule_ID, or Value within a set is repeated
or too long; a field in a formula does not exist; an Option_Set used on Fields or Rules has no rows on Options; a field's
type does not match its term; a term is neither Active in the site list nor on the Terms sheet; a Message is over 250
characters; or Skip_If_Fired names a rule with an equal or higher Priority number. The import does not check whether
a rule is clinically right. Test each rule in the training copy before asking for the form to be made Live.
```

## Larkfield\_form\_import\_TEMPLATE\_8.3.xlsx

[Open the file](inputs/Larkfield_form_import_TEMPLATE_8.3.xlsx) · Excel workbook, 9 KB

**Sheet: Form**

| Form\_Code \* | Short\_Code \* | Form\_Title \* | Version \* | Visit\_Types \* | Sign\_Roles \* | Repeatable \* | Copy\_Forward \* | Replaces |
|---|---|---|---|---|---|---|---|---|

**Sheet: Sections**

| Section\_No \* | Section\_Title \* | Show\_If |
|---|---|---|

**Sheet: Fields**

| Seq \* | Section\_No \* | Field\_ID \* | Label \* | Type \* | Term\_Code | Option\_Set | Required \* | Min | Max | Decimals | Units | Default | Show\_If | Formula | Result\_Type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Options**

| Option\_Set \* | Seq \* | Value \* | Display \* | Score |
|---|---|---|---|---|

**Sheet: Rules**

| Rule\_ID \* | Priority \* | Trigger \* | Drug\_Class | Condition \* | Skip\_If\_Fired | Action \* | Message \* | Notify\_Role | Ack\_Set | Task\_Due\_Min | Task\_Close\_On | Source \* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Terms**

| Term\_Code \* | Term\_Name \* | Data\_Type \* | Units | LOINC | Allowed\_Values |
|---|---|---|---|---|---|

## NP-07\_Office\_Buprenorphine\_Start\_rev4.docx

[Open the file](inputs/NP-07_Office_Buprenorphine_Start_rev4.docx) · Word document, 39 KB

| **Nursing protocol** | **NP-07, revision 4**                                                         |
|----------------------|-------------------------------------------------------------------------------|
| Effective            | March 2, 2026 (replaces revision 3, June 2024)                                |
| Approved by          | Dennis Morgan, MD, Medical Director                                           |
| Prepared by          | Brenda Russell, RN, Nurse Manager; Cynthia Mejia, NP                          |
| Applies to           | RNs Andrea Kelly and Gregory Jones; NP and MD when they do a check themselves |

#### 1. What this covers

The first doses of sublingual buprenorphine-naloxone given in the office to an adult with opioid use disorder, under a signed order. Visits are booked as type MAT_START. Home starts, low-dose overlap starts and monthly injections are not covered.

#### 2. Before the first dose

The nurse does a withdrawal check using the COWS. One check is done on arrival. If the patient is not ready, the check is repeated later in the visit, as many times as needed. At each check before the first dose, record:

- The opioid used most recently, as one of four kinds: short-acting (heroin, oxycodone IR, hydrocodone, hydromorphone); extended-release (oxycodone ER, morphine ER); fentanyl; methadone. If more than one was used in the last three days, chart the one with the longest wait in section 3. If two have the same wait, chart fentanyl. Street supply is charted as fentanyl unless the patient is sure it was not.

- Date and time of last use. If the patient is not sure, take the best estimate and mark it as estimated. The wait is still counted from it.

- If methadone, the daily dose in mg.

- Alcohol or a benzodiazepine in the last 24 hours, yes or no. The provider reads this before signing the order. It has no alert of its own.

- Urine pregnancy test: negative, positive, not done, or not applicable.

At every check, before or after a dose, record the time, resting pulse, respiratory rate, SpO2 on room air, blood pressure, alertness and the 11 COWS items.

#### 3. When the nurse can give the first dose

Both the time and the score must be reached. Reaching the number exactly counts.

| **Opioid used most recently**    | **Hours since last use, at least**                     | **COWS total, at least** |
|----------------------------------|--------------------------------------------------------|--------------------------|
| Short-acting                     | 12                                                     | 12                       |
| Extended-release                 | 24                                                     | 12                       |
| Fentanyl                         | 24                                                     | 13                       |
| Methadone, 30 mg a day or less   | 72                                                     | 13                       |
| Methadone, more than 30 mg a day | Provider decides. Not started by nursing at any score. |                          |

#### 4. Dosing and rechecks

First dose is 4 mg under the tongue. Repeat the COWS 60 minutes after the first dose and 60 minutes after each later dose. If the recheck total is 8 or more and the patient is not worse, give a further 4 mg. The order on the MAR carries the 16 mg limit for the day and stops at it, so the flowsheet does not need to.

A check counts as before the first dose until the first buprenorphine dose of the visit has been charted.

#### 5. When to get the provider

- Breathing or alertness: respiratory rate below 10, SpO2 below 92%, or the patient is difficult to wake. Give no buprenorphine. Drowsy but wakes to voice is not enough by itself.

- Precipitated withdrawal: the COWS total has gone up by 5 or more from the last check before the first dose. This applies at any check up to and including 4 hours after the first dose. After 4 hours a rise is handled as ordinary withdrawal.

- Heavy withdrawal: COWS total of 25 or more at any check.

#### 6. Alerts for the electronic flowsheet

Agreed with Dr. Morgan and C. Mejia on February 27, 2026. These nine and no others.

| **No.** | **When**                                              | **Checks**                  | **Who sees it**    | **How it appears**                                              |
|---------|-------------------------------------------------------|-----------------------------|--------------------|-----------------------------------------------------------------|
| A1      | Breathing or alertness finding in section 5           | Before and after first dose | Nurse and provider | Nurse must respond before going on. Nothing else shows with it. |
| A2      | Precipitated withdrawal, section 5                    | After first dose            | Nurse and provider | Nurse must respond before going on. Give both scores.           |
| A3      | COWS 25 or more                                       | Before and after first dose | Nurse and provider | Message. Leave it off if A2 is showing.                         |
| A4      | Time since last use is short                          | Before first dose           | Nurse              | Message. Give the earliest time the wait will be met.           |
| A5      | Time is met, score is below the starting score        | Before first dose           | Nurse              | Message. Give the score and the score needed.                   |
| A6      | Methadone, more than 30 mg a day                      | Before first dose           | Nurse and provider | Message. A4, A5 and A8 do not show for this patient.            |
| A7      | Pregnancy test positive                               | Before first dose           | Nurse and provider | Banner. It is not a reason to delay the start.                  |
| A8      | Time and score both met                               | Before first dose           | Nurse              | Banner.                                                         |
| A9      | Recheck due 60 minutes after every buprenorphine dose | After each dose             | Nurse              | Worklist task. Closes when the next check is signed.            |

Responses the nurse can choose from for A1 and A2: provider in room; provider told, on the way; 911 called; reading rechecked and was wrong.

#### 7. COWS wording and score names

The scale is used with the wording and points printed on form F-12. Do not reword it. Score names are those on F-12; a total under 5 is charted as "minimal".

## observation\_terms\_2026-03-06.csv

[Open the file](inputs/observation_terms_2026-03-06.csv) · CSV table, 8 KB

| Term\_Code | Term\_Name | Group | Data\_Type | Units | LOINC | Allowed\_Values | Range\_Low | Range\_High | Status | Created | Last\_Used | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADM\_COVID\_SCR | COVID-19 door screen | ADM | Coded |   |   | PASS\|FAIL |   |   | Retired | 2021-06-14 | 2023-05-11 |   |
| ADM\_INTERP | Interpreter needed | ADM | YesNo |   |   |   |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| ADM\_LANG | Preferred language | ADM | Coded |   |   | EN\|ES\|AM\|FR\|OTH |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| ADM\_ROI\_EXP | 42 CFR Part 2 consent, expiration | ADM | DateTime |   |   |   |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| ADM\_ROI\_SIGNED | 42 CFR Part 2 consent signed | ADM | YesNo |   |   |   |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| ADM\_TRANSPORT | How patient got here | ADM | Coded |   |   | WALK\|METRO\|CAR\|RIDE\|OTH |   |   | Active | 2021-06-14 | 2026-02-12 |   |
| LAB\_A1C | Hemoglobin A1c | LAB | Number | % | 4548-4 |   |   |   | Active | 2021-06-14 | 2026-02-20 |   |
| LAB\_ALT | ALT | LAB | Number | U/L | 1742-6 |   |   |   | Active | 2021-06-14 | 2026-02-27 |   |
| LAB\_AST | AST | LAB | Number | U/L | 1920-8 |   |   |   | Active | 2021-06-14 | 2026-02-27 |   |
| LAB\_CREAT | Creatinine | LAB | Number | mg/dL | 2160-0 |   |   |   | Active | 2021-06-14 | 2026-02-27 |   |
| LAB\_HCV\_AB | Hepatitis C antibody | LAB | Coded |   | 16128-1 | NR\|R |   |   | Active | 2021-06-14 | 2026-02-27 |   |
| LAB\_HIV\_AGAB | HIV 1/2 antigen and antibody | LAB | Coded |   | 56888-1 | NR\|R |   |   | Active | 2021-06-14 | 2026-02-27 |   |
| LAB\_UDS\_AMP | Urine drug screen, amphetamines | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_BUP | Urine drug screen, buprenorphine | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_BZO | Urine drug screen, benzodiazepines | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_COC | Urine drug screen, cocaine | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_FEN | Urine drug screen, fentanyl | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_MTD | Urine drug screen, methadone | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_OPI | Urine drug screen, opiates | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_OXY | Urine drug screen, oxycodone | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_TEMP | Urine specimen temperature | LAB | Number | degF |   |   | 60 | 110 | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UDS\_THC | Urine drug screen, cannabinoids | LAB | Coded |   |   | NEG\|POS\|INV |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| LAB\_UPT | Urine pregnancy test, point of care | LAB | Coded |   | 2106-3 | NEG\|POS\|ND\|NA |   |   | Active | 2021-06-14 | 2026-03-06 | ND = not done, NA = not applicable |
| MED\_BUP\_HOMEDOSE | Buprenorphine, current home dose | MED | Number | mg |   |   | 0 | 32 | Active | 2021-06-14 | 2026-03-06 |   |
| MED\_BUP\_XR\_LOT | Buprenorphine XR, lot number | MED | Text |   |   |   |   |   | Active | 2023-08-07 | 2026-03-04 |   |
| MED\_BUP\_XR\_SITE | Buprenorphine XR, injection site | MED | Coded |   |   | RUQ\|LUQ\|RLQ\|LLQ |   |   | Active | 2023-08-07 | 2026-03-04 |   |
| MED\_NALOX\_CMT | Naloxone kit, comments | MED | Text |   |   |   |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_DT | Naloxone kit, date and time given | MED | DateTime |   |   |   |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_EXP | Naloxone kit, expiration date | MED | DateTime |   |   |   |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_LOT | Naloxone kit, lot number | MED | Text |   |   |   |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_PROD | Naloxone kit, product | MED | Coded |   |   | NS4\|IM04 |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_QTY | Naloxone kit, number of kits | MED | Number |   |   |   |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_RSN | Naloxone kit, reason given | MED | Coded |   |   | FIRST\|USED\|LOST\|EXP |   |   | Active | 2025-12-03 | 2026-03-05 |   |
| MED\_NALOX\_TEACH | Naloxone kit, teaching done | MED | YesNo |   |   |   |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_NALOX\_WHO | Naloxone kit, who was taught | MED | Coded |   |   | PT\|FAM\|BOTH |   |   | Active | 2022-03-21 | 2026-03-05 |   |
| MED\_PDMP\_DT | PDMP checked, date and time | MED | DateTime |   |   |   |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| MED\_PILLCOUNT | Film or tablet count | MED | Number |   |   |   | 0 | 200 | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_AUDC\_TOT | AUDIT-C total | SCR | Number | points | 75626-2 |   | 0 | 12 | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_BAM\_PROT | BAM protective subscale | SCR | Number | points |   |   | 0 | 24 | Active | 2023-01-30 | 2026-03-03 |   |
| SCR\_BAM\_RISK | BAM risk subscale | SCR | Number | points |   |   | 0 | 24 | Active | 2023-01-30 | 2026-03-03 |   |
| SCR\_BAM\_USE | BAM use subscale | SCR | Number | points |   |   | 0 | 12 | Active | 2023-01-30 | 2026-03-03 |   |
| SCR\_COWS\_PRE | COWS total, pre-dose | SCR | Number | points |   |   | 0 | 48 | Retired | 2021-06-14 | 2022-09-09 | Merged into SCR\_COWS\_TOT |
| SCR\_COWS\_TOT | COWS total | SCR | Number | points |   |   | 0 | 48 | Active | 2022-09-12 | 2026-02-26 | Typed in from paper F-12 after the visit |
| SCR\_CSSRS\_RISK | C-SSRS screen, risk level | SCR | Coded |   |   | NONE\|LOW\|MOD\|HIGH |   |   | Active | 2023-01-30 | 2026-03-04 |   |
| SCR\_GAD7\_TOT | GAD-7 total | SCR | Number | points | 70274-6 |   | 0 | 21 | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_HOUSING | Housing status | SCR | Coded |   |   | STABLE\|TEMP\|SHELTER\|STREET |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ2\_TOT | PHQ-2 total | SCR | Number | points | 55758-7 |   | 0 | 6 | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_01 | PHQ-9 item 1 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_02 | PHQ-9 item 2 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_03 | PHQ-9 item 3 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_04 | PHQ-9 item 4 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_05 | PHQ-9 item 5 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_06 | PHQ-9 item 6 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_07 | PHQ-9 item 7 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_08 | PHQ-9 item 8 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_09 | PHQ-9 item 9 | SCR | Coded |   |   | 0\|1\|2\|3 |   |   | Active | 2021-06-14 | 2026-03-06 |   |
| SCR\_PHQ9\_TOT | PHQ-9 total | SCR | Number | points | 44261-6 |   | 0 | 27 | Active | 2021-06-14 | 2026-03-06 |   |
| SU\_ALC\_DAYS | Alcohol, days used in last 30 | SU | Number | days |   |   | 0 | 30 | Active | 2021-06-14 | 2026-03-06 |   |
| SU\_BZD\_DAYS | Benzodiazepine, days used in last 30 | SU | Number | days |   |   | 0 | 30 | Active | 2021-06-14 | 2026-03-06 |   |

… (32 more rows in the original file)
