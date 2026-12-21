# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DrugFile\_Build\_Standard\_v4.2.pdf

[Open the file](inputs/DrugFile_Build_Standard_v4.2.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
Neponset Hill Hospital Pharmacy   Drug File Build Standard v4.2
Page 1
Drug File Build Standard
Neponset Hill Hospital Pharmacy. Version 4.2, effective March 2, 2026. Owner: Ingrid Watson, PharmD, Director of
Pharmacy
1. The load file
Every change to the drug file goes in through the load template. Pharmacy fills it in and IT loads it. One file per load,
named DrugFile_Load_ and the load date (year-month-day).
ACTION
Use it for
What to fill in
ADD
A row that is not in the file yet
Every field that applies. A blank goes in as blank.
CHG
A row that exists
The key, plus only the fields that change. Blanks are skipped. To empty
a field, enter ~NULL~.
INA
Turning a row off
The key only. Rows are never deleted.
•  Keys: ITEM_ID; NDC11; SENT_ID; LIMIT_ID; and for order sets, SET_ID with LINE_NO.
•  REF is required on every row: the P&T action number, the ticket number, or CONTRACT for a buying change.
•  EFF_DATE is required on every row and is the load date.
•  New ITEM_ID, SENT_ID and LIMIT_ID: go up by one from the highest number in the current export, active or not.
Keep the S and L prefixes.
•  Do not rename, reorder or add columns on the five load tabs. NDC and CDM numbers are text.
•  Each NDC11 points to one item only. To move an NDC, CHG it with the new ITEM_ID.
2. ITEM fields
Field
Rule
GENERIC_NAME
Generic name with house tall man letters (Appendix D). No release or form words.
BRAND_NAME
Reference brand, whether or not we buy it.
STRENGTH
Number, space, unit. Liquids and injections as total per total volume (300 mg/1.5 mL). Combinations in
product order with a hyphen (8 mg-2 mg). No trailing zeros; always a leading zero.
FORM
TAB, TABER, TABDR, TABODT, TABSL, CHEW, CAP, CAPER, CAPDR, FILM, SOLN, SUSP, INJ,
INJER (depot injection), PKT (powder packet), PATCH, SPRAY, INHAL, GUM, LOZ, SUPP
DISPLAY_NAME
See section 3. 64 characters at most.
ROUTES
PO, SL, BUC, IM, SC, IV, NA, TD, INH, PR. Separate with a comma. Approved routes only.
CLASS
Appendix C.
CS_SCHED
2 to 5 for federal Schedules II to V. 6 for every other prescription drug (Massachusetts Schedule VI). 0
for OTC. The cabinets ask for a count on 2 to 5.
FORM_STATUS
F formulary, FR formulary restricted, NF nonformulary
RESTRICT_TXT
FR items only. Who may order and when. 80 characters at most; the prescriber sees it at order entry.
REMS
Y if an FDA REMS requires certification or enrollment before we can dispense, else N
HIGH_ALERT, HAZ
Y or N, from Appendices A and B
STORAGE
RT room temperature, RF refrigerator
DOSE_UNIT
The unit doses are ordered in. Combination products are ordered by the unit (cap, tab), except
buprenorphine-naloxone, which is in mg of buprenorphine.
UD_SOURCE
M if the maker packs it in unit dose, R if we repackage
CDM_NO
Charge number, from Finance
ADC
Y if kept in any unit cabinet
ADMIN_NOTE
What the nurse must know at the bedside. Prints on the MAR. 80 characters at most. Optional if there is
nothing special.

--- page 2 of 3 ---
Neponset Hill Hospital Pharmacy   Drug File Build Standard v4.2
Page 2
3. Display names
•  Order: generic name, release or form word, (Brand), strength, tab or cap.
•  Release and form words are never left off: ER, XL, XR, SR, DR, ODT, SL, inj, ER inj. Examples: QUEtiapine XR
300 mg tab; LORazepam inj 2 mg/1 mL; naltrexone ER inj (Vivitrol) 380 mg vial.
•  Show the brand only when the brand is what we stock.
•  No error-prone abbreviations: no U, QD, MS, or trailing zeros.
4. NDC links
•  NDC10_PRINTED is the number as it is on the package, with hyphens. NDC11 is the same number in 5-4-2 form
with no hyphens. The scanner reads the package bar code and looks for the NDC.
•  PKG_DESC is in capitals: drug, strength, form, pack (SERTRALINE 50MG TB UD 100).
•  Only one active link per item is PRIMARY = Y, the one we are buying now.
•  New maker: ADD the new NDC as primary. The old one changes to N and stays active while its stock is on the
shelf. INA it once the stock is gone.
5. Order sentences
•  Every active item has at least one sentence, and exactly one is DEFAULT = Y.
•  Build what prescribers will really order, including each step of a titration or taper. DURATION_D is in days; leave it
blank if the order is open-ended.
•  INSTRUCTIONS: 60 characters at most. PRN = Y needs a PRN_REASON.
•  Unit meals are at 0800, 1200 and 1730. Pick the frequency whose times fit the drug.
Code
Times
Code
Times
ONCE
One dose
TID
0900 1400 2100
DAILY
0900
TIDWM
0800 1200 1730 (with meals)
QAM
0700
QID
0900 1300 1700 2100
DAILYAC
0630 (before breakfast)
Q2H, Q4H, Q8H
Around the clock
DAILYWM
1730 (with supper)
Q6H
0000 0600 1200 1800
BID
0900 2100
BEDTIME
2100
BIDAC
0630 1630 (before meals)
Q14D, Q28D
Every 14 or 28 days, 0900
BIDWM
0800 1730 (with meals)
6. Dose limits
•  Limits are in the item's DOSE_UNIT. They follow the drug, so every strength of a drug gets the same limit unless
P&T says otherwise.
•  Adult band is 18 to 120. Ages are whole years, both ends included. Bands for the same item must not overlap or
leave a gap.
•  To alert on any dose in an age band, enter 0 for both limits.
•  ALERT is SOFT (can be overridden with a reason) unless P&T calls for HARD. If P&T gives no number, use the
label maximum.
7. Order sets
•  To swap a drug, CHG the line with the new ITEM_ID and SENT_ID. The sentence must belong to the item.
•  Lines are numbered by tens so that a new line can go between two others.
•  No active line may point to an inactive item or sentence.

--- page 3 of 3 ---
Neponset Hill Hospital Pharmacy   Drug File Build Standard v4.2
Page 3
8. Taking an item off
•  INA the item and, with it, all of its sentences, dose limits and NDC links. Fix or turn off any order set line that uses it.
•  Duplicate items: keep the one with the CDM number and the cabinet stock. Move the NDC links of the other one
over (check that only one is primary), point its order set lines to the kept item, then take it off as above.
•  The cabinet pull is separate. The lead technician works from the INA rows after the load.
9. Tickets
Every open ticket gets a line on the TICKETS tab: the cause, what was done, and the load rows that fix it. CLOSE = Y
if the load fixes it. If the fix is not in the drug file, put who has to act in SEND_TO and leave CLOSE = N.
Appendix A. High-alert list
All opioids, any route, including buprenorphine and methadone. Insulins. Anticoagulants. Lithium. Clozapine.
Concentrated electrolytes.
Appendix B. Hazardous drug list (house list, reviewed January 2026)
carBAMazepine, clonazePAM, divalproex and valproic acid, OXcarbazepine, PARoxetine, spironolactone, topiramate.
Products added during the year are N until the January review, unless P&T says otherwise.
Appendix C. Class codes
Code
Class
Code
Class
PSY-SGA
Second-generation antipsychotic, oral or
short-acting IM
SUD-MISC
Other substance use
PSY-FGA
First-generation antipsychotic, oral or
short-acting IM
PAIN-NON
Non-opioid analgesic, muscle relaxant
PSY-APO
Antipsychotic, other mechanism
GI-LAX
Laxative
PSY-LAI
Long-acting injectable antipsychotic
GI-ACID
Acid reduction
PSY-ADP
Antidepressant
GI-MISC
Other GI
PSY-MOOD
Mood stabilizer
CV-HTN
Blood pressure, heart failure
PSY-ANX
Anxiolytic, benzodiazepine
CV-LIP
Lipid
PSY-HYP
Sleep aid
CV-ANTC
Anticoagulant
PSY-STIM
ADHD agent
CV-MISC
Other cardiovascular
NEU-AED
Anticonvulsant, other
END-DM
Diabetes
NEU-EPS
Antiparkinson, EPS
END-THY
Thyroid
SUD-OPI
Opioid agonist or partial agonist for OUD
NUT-VIT
Vitamin
SUD-WD
Withdrawal, non-opioid
NUT-LYTE
Electrolyte
SUD-REV
Opioid reversal
RESP
Respiratory, allergy
SUD-NIC
Nicotine replacement
ANTI-INF
Anti-infective
Appendix D. House tall man list
amLODIPine, ARIPiprazole, buPROPion, busPIRone, carBAMazepine, chlordiazePOXIDE, chlorproMAZINE,
clonazePAM, cloNIDine, cloZAPine, diazePAM, diphenhydrAMINE, DULoxetine, FLUoxetine, hydroCHLOROthiazide,
hydrOXYzine, lamoTRIgine, levETIRAcetam, LORazepam, metFORMIN, OLANZapine, OXcarbazepine, PARoxetine,
QUEtiapine, raNITIdine, risperiDONE, traZODone. Any drug not listed is in lower case.
```

## DrugFile\_Export\_2026-11-19.xlsx

[Open the file](inputs/DrugFile_Export_2026-11-19.xlsx) · Excel workbook, 79 KB

**Sheet: ITEM**

| ITEM\_ID | GENERIC\_NAME | BRAND\_NAME | STRENGTH | FORM | DISPLAY\_NAME | ROUTES | CLASS | CS\_SCHED | FORM\_STATUS | RESTRICT\_TXT | REMS | HIGH\_ALERT | HAZ | STORAGE | DOSE\_UNIT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100023 | zaleplon | Sonata | 10 mg | CAP | zaleplon 10 mg cap | PO | PSY-HYP | 4 | F |   | N | N | N | RT | mg |
| 100032 | loxapine | Loxitane | 10 mg | CAP | loxapine 10 mg cap | PO | PSY-FGA | 6 | F |   | N | N | N | RT | mg |
| 100038 | raNITIdine | Zantac | 150 mg | TAB | raNITIdine 150 mg tab | PO | GI-ACID | 0 | F |   | N | N | N | RT | mg |
| 100045 | ARIPiprazole | Abilify Maintena | 300 mg | INJER | ARIPiprazole ER inj (Abilify Maintena) 300 mg | IM | PSY-LAI | 6 | F |   | N | N | N | RT | mg |
| 100059 | gabapentin | Neurontin | 100 mg | CAP | gabapentin 100 mg cap | PO | NEU-AED | 6 | F |   | N | N | N | RT | mg |
| 100070 | lithium carbonate | Lithobid | 450 mg | TABER | lithium carbonate ER 450 mg tab | PO | PSY-MOOD | 6 | F |   | N | Y | N | RT | mg |
| 100074 | ziprasidone | Geodon | 20 mg | CAP | ziprasidone 20 mg cap | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100094 | divalproex | Depakote Sprinkle | 125 mg | CAPDR | divalproex sprinkle 125 mg cap | PO | PSY-MOOD | 6 | F |   | N | N | Y | RT | mg |
| 100104 | traZODone | Desyrel | 100 mg | TAB | traZODone 100 mg tab | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100120 | insulin lispro | HumaLOG | 100 units/1 mL | INJ | insulin lispro vial (HumaLOG) 100 units/1 mL | SC | END-DM | 6 | F |   | N | Y | N | RF | units |
| 100133 | hydroCHLOROthiazide | Microzide | 25 mg | TAB | hydroCHLOROthiazide 25 mg tab | PO | CV-HTN | 6 | F |   | N | N | N | RT | mg |
| 100157 | acamprosate | Campral | 333 mg | TABDR | acamprosate DR 333 mg tab | PO | SUD-MISC | 6 | F |   | N | N | N | RT | mg |
| 100185 | citalopram | CeleXA | 40 mg | TAB | citalopram 40 mg tab | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100200 | famotidine | Pepcid | 20 mg | TAB | famotidine 20 mg tab | PO | GI-ACID | 6 | F |   | N | N | N | RT | mg |
| 100229 | ziprasidone | Geodon | 60 mg | CAP | ziprasidone 60 mg cap | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100233 | nicotine | Nicoderm CQ | 14 mg/24 h | PATCH | nicotine patch 14 mg/24 h | TD | SUD-NIC | 0 | F |   | N | N | N | RT | patch |
| 100254 | OLANZapine | Zyprexa | 10 mg vial | INJ | OLANZapine inj 10 mg vial | IM | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100278 | DULoxetine | Cymbalta | 30 mg | CAPDR | DULoxetine DR 30 mg cap | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100296 | ARIPiprazole | Abilify | 5 mg | TAB | ARIPiprazole 5 mg tab | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100321 | carBAMazepine | TEGretol XR | 200 mg | TABER | carBAMazepine ER 200 mg tab | PO | PSY-MOOD | 6 | F |   | N | N | Y | RT | mg |
| 100341 | risperiDONE | RisperDAL | 1 mg/1 mL | SOLN | risperiDONE soln 1 mg/1 mL | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100344 | perphenazine | Trilafon | 4 mg | TAB | perphenazine 4 mg tab | PO | PSY-FGA | 6 | F |   | N | N | N | RT | mg |
| 100349 | citalopram | CeleXA | 10 mg | TAB | citalopram 10 mg tab | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100354 | benztropine | Cogentin | 1 mg/1 mL | INJ | benztropine inj 1 mg/1 mL | IM,IV | NEU-EPS | 6 | F |   | N | N | N | RT | mg |
| 100381 | QUEtiapine | SEROquel XR | 300 mg | TABER | QUEtiapine XR 300 mg tab | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100394 | ziprasidone | Geodon | 40 mg | CAP | ziprasidone 40 mg cap | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100410 | perphenazine | Trilafon | 8 mg | TAB | perphenazine 8 mg tab | PO | PSY-FGA | 6 | F |   | N | N | N | RT | mg |
| 100421 | methadone | Dolophine | 10 mg | TAB | methadone 10 mg tab | PO | SUD-OPI | 2 | F |   | N | Y | N | RT | mg |
| 100446 | zolpidem | Ambien | 5 mg | TAB | zolpidem 5 mg tab | PO | PSY-HYP | 4 | F |   | N | N | N | RT | mg |
| 100454 | buPROPion | Wellbutrin XL | 300 mg | TABER | buPROPion XL 300 mg tab | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100465 | LORazepam | Ativan | 0.5 mg | TAB | LORazepam 0.5 mg tab | PO | PSY-ANX | 4 | F |   | N | N | N | RT | mg |
| 100475 | propranolol | Inderal | 10 mg | TAB | propranolol 10 mg tab | PO | CV-MISC | 6 | F |   | N | N | N | RT | mg |
| 100483 | FLUoxetine | PROzac | 20 mg | CAP | FLUoxetine 20 mg cap | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100492 | dicyclomine | Bentyl | 20 mg | TAB | dicyclomine 20 mg tab | PO | GI-MISC | 6 | F |   | N | N | N | RT | mg |
| 100517 | ARIPiprazole | Abilify | 10 mg | TAB | ARIPiprazole 10 mg tab | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100528 | lamoTRIgine | LaMICtal | 200 mg | TAB | lamoTRIgine 200 mg tab | PO | PSY-MOOD | 6 | F |   | N | N | N | RT | mg |
| 100544 | bisacodyl | Dulcolax | 5 mg | TABDR | bisacodyl DR 5 mg tab | PO | GI-LAX | 0 | F |   | N | N | N | RT | mg |
| 100549 | atomoxetine | Strattera | 40 mg | CAP | atomoxetine 40 mg cap | PO | PSY-STIM | 6 | F |   | N | N | N | RT | mg |
| 100570 | cloNIDine | Catapres | 0.1 mg | TAB | cloNIDine 0.1 mg tab | PO | SUD-WD | 6 | F |   | N | N | N | RT | mg |
| 100592 | chlorproMAZINE | Thorazine | 25 mg | TAB | chlorproMAZINE 25 mg tab | PO | PSY-FGA | 6 | F |   | N | N | N | RT | mg |
| 100621 | albuterol | Ventolin HFA | 90 mcg/puff | INHAL | albuterol HFA 90 mcg/puff | INH | RESP | 6 | F |   | N | N | N | RT | puff |
| 100639 | senna-docusate | Senokot-S | 8.6 mg-50 mg | TAB | senna-docusate 8.6 mg-50 mg tab | PO | GI-LAX | 0 | F |   | N | N | N | RT | tab |
| 100666 | risperiDONE | RisperDAL | 0.5 mg | TAB | risperiDONE 0.5 mg tab | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100683 | methylphenidate | Ritalin | 5 mg | TAB | methylphenidate 5 mg tab | PO | PSY-STIM | 2 | F |   | N | N | N | RT | mg |
| 100693 | LORazepam | Ativan | 2 mg/1 mL | INJ | LORazepam inj 2 mg/1 mL | IM,IV | PSY-ANX | 6 | F |   | N | N | N | RF | mg |
| 100719 | acetaminophen | Tylenol | 500 mg | TAB | acetaminophen 500 mg tab | PO | PAIN-NON | 0 | F |   | N | N | N | RT | mg |
| 100734 | benztropine | Cogentin | 1 mg | TAB | benztropine 1 mg tab | PO | NEU-EPS | 6 | F |   | N | N | N | RT | mg |
| 100760 | disulfiram | Antabuse | 250 mg | TAB | disulfiram 250 mg tab | PO | SUD-MISC | 6 | F |   | N | N | N | RT | mg |
| 100771 | cloZAPine | Clozaril | 25 mg | TAB | cloZAPine 25 mg tab | PO | PSY-SGA | 6 | FR | Psychiatry attending; ANC on file | Y | Y | N | RT | mg |
| 100788 | busPIRone | BuSpar | 10 mg | TAB | busPIRone 10 mg tab | PO | PSY-ANX | 6 | F |   | N | N | N | RT | mg |
| 100808 | ARIPiprazole | Abilify | 15 mg | TAB | ARIPiprazole 15 mg tab | PO | PSY-SGA | 6 | F |   | N | N | N | RT | mg |
| 100832 | OXcarbazepine | Trileptal | 300 mg | TAB | OXcarbazepine 300 mg tab | PO | PSY-MOOD | 6 | F |   | N | N | Y | RT | mg |
| 100837 | naltrexone | Vivitrol | 380 mg vial | INJER | naltrexone ER inj (Vivitrol) 380 mg vial | IM | SUD-MISC | 6 | F |   | N | N | N | RF | mg |
| 100851 | lithium carbonate |   | 300 mg | CAP | lithium carbonate 300 mg cap | PO | PSY-MOOD | 6 | F |   | N | Y | N | RT | mg |
| 100868 | nicotine | Nicoderm CQ | 7 mg/24 h | PATCH | nicotine patch 7 mg/24 h | TD | SUD-NIC | 0 | F |   | N | N | N | RT | patch |
| 100872 | FLUoxetine | PROzac | 10 mg | CAP | FLUoxetine 10 mg cap | PO | PSY-ADP | 6 | F |   | N | N | N | RT | mg |
| 100890 | metoprolol succinate | Toprol-XL | 50 mg | TABER | metoprolol succinate ER 50 mg tab | PO | CV-HTN | 6 | F |   | N | N | N | RT | mg |
| 100918 | methylphenidate | Ritalin | 10 mg | TAB | methylphenidate 10 mg tab | PO | PSY-STIM | 2 | F |   | N | N | N | RT | mg |
| 100926 | cloZAPine | Fazaclo | 100 mg | TABODT | cloZAPine ODT 100 mg tab | PO | PSY-SGA | 6 | FR | Psychiatry attending; ANC on file | Y | Y | N | RT | mg |

… (163 more rows and more columns in the original file)

**Sheet: NDC\_LINK**

| NDC11 | NDC10\_PRINTED | ITEM\_ID | MFR | PKG\_DESC | PRIMARY | STATUS | EFF\_DATE |
|---|---|---|---|---|---|---|---|
| 00489478030 | 0489-4780-30 | 100023 | Merrivale Pharma | ZALEPLON 10MG CP BT 90 | Y | I | 2022-09-26 |
| 63817678205 | 63817-6782-5 | 100032 | Penhallow Labs | LOXAPINE 10MG CP BT 100 | Y | I | 2023-05-22 |
| 70618051361 | 70618-513-61 | 100038 | Tarn Valley | RANITIDINE 150MG TB UD 100 | N | I | 2020-04-06 |
| 00489384011 | 0489-3840-11 | 100038 | Merrivale Pharma | RANITIDINE 150MG TB UD 100 | Y | I | 2020-04-06 |
| 59148042261 | 59148-422-61 | 100045 | Otsuka | ARIPIPRAZOLE ER 300MG INJ EA 1 | Y | A | 2024-02-21 |
| 68133513201 | 68133-5132-1 | 100059 | Brightwell Mfg | GABAPENTIN 100MG CP UD 100 | N | A | 2019-10-04 |
| 00627954310 | 0627-9543-10 | 100059 | Ostrander Rx | GABAPENTIN 100MG CP UD 100 | Y | A | 2025-04-25 |
| 70618048211 | 70618-482-11 | 100070 | Tarn Valley | LITHIUM CARB ER 450MG TB UD 100 | N | A | 2019-05-15 |
| 71904070110 | 71904-701-10 | 100070 | Corliss Generics | LITHIUM CARB ER 450MG TB UD 100 | Y | A | 2025-06-30 |
| 71904075990 | 71904-759-90 | 100074 | Corliss Generics | ZIPRASIDONE 20MG CP UD 100 | N | A | 2021-06-17 |
| 68133782901 | 68133-7829-1 | 100074 | Brightwell Mfg | ZIPRASIDONE 20MG CP UD 100 | Y | A | 2025-03-06 |
| 63817707405 | 63817-7074-5 | 100094 | Penhallow Labs | DIVALPROEX SPRINKLE 125MG CP UD 100 | Y | A | 2024-08-22 |
| 00489402090 | 0489-4020-90 | 100104 | Merrivale Pharma | TRAZODONE 100MG TB UD 100 | Y | A | 2024-02-28 |
| 00002201311 | 0002-2013-11 | 100120 | Lilly | INSULIN LISPRO VIAL 100UNITS/1ML INJ SDV 25 | Y | A | 2024-03-28 |
| 70618079590 | 70618-795-90 | 100133 | Tarn Valley | HYDROCHLOROTHIAZIDE 25MG TB UD 100 | N | A | 2022-06-24 |
| 00489526810 | 0489-5268-10 | 100133 | Merrivale Pharma | HYDROCHLOROTHIAZIDE 25MG TB UD 100 | Y | A | 2023-06-23 |
| 70618096901 | 70618-969-01 | 100157 | Tarn Valley | ACAMPROSATE DR 333MG TB UD 100 | Y | A | 2024-02-27 |
| 00627349030 | 0627-3490-30 | 100185 | Ostrander Rx | CITALOPRAM 40MG TB BT 100 | Y | A | 2025-07-15 |
| 70618086211 | 70618-862-11 | 100200 | Tarn Valley | FAMOTIDINE 20MG TB UD 100 | Y | A | 2025-07-25 |
| 68133926301 | 68133-9263-1 | 100229 | Brightwell Mfg | ZIPRASIDONE 60MG CP UD 100 | Y | A | 2025-11-03 |
| 00627646111 | 0627-6461-11 | 100233 | Ostrander Rx | NICOTINE PATCH 14MG/24H BX 14 | Y | A | 2023-01-24 |
| 70618072601 | 70618-726-01 | 100254 | Tarn Valley | OLANZAPINE 10MGVIAL INJ SDV 25 | Y | A | 2024-01-09 |
| 71904070211 | 71904-702-11 | 100278 | Corliss Generics | DULOXETINE DR 30MG CP UD 100 | Y | A | 2023-02-22 |
| 70618018011 | 70618-180-11 | 100296 | Tarn Valley | ARIPIPRAZOLE 5MG TB BT 100 | Y | A | 2023-09-25 |
| 00627528010 | 0627-5280-10 | 100321 | Ostrander Rx | CARBAMAZEPINE ER 200MG TB UD 100 | Y | A | 2023-02-27 |
| 00489917290 | 0489-9172-90 | 100341 | Merrivale Pharma | RISPERIDONE SOLN 1MG/1ML BT 1 | N | A | 2019-09-03 |
| 63817892309 | 63817-8923-9 | 100341 | Penhallow Labs | RISPERIDONE SOLN 1MG/1ML BT 1 | Y | A | 2024-02-12 |
| 63817332409 | 63817-3324-9 | 100344 | Penhallow Labs | PERPHENAZINE 4MG TB UD 100 | Y | A | 2025-11-17 |
| 63817720001 | 63817-7200-1 | 100349 | Penhallow Labs | CITALOPRAM 10MG TB BT 500 | Y | A | 2025-12-10 |
| 68133855401 | 68133-8554-1 | 100354 | Brightwell Mfg | BENZTROPINE MES 1MG/1ML INJ SDV 25 | N | A | 2021-02-11 |
| 71904081961 | 71904-819-61 | 100354 | Corliss Generics | BENZTROPINE MES 1MG/1ML INJ SDV 25 | Y | A | 2023-08-17 |
| 00627776390 | 0627-7763-90 | 100381 | Ostrander Rx | QUETIAPINE XR 300MG TB UD 100 | N | A | 2022-09-23 |
| 68133421909 | 68133-4219-9 | 100381 | Brightwell Mfg | QUETIAPINE XR 300MG TB UD 100 | Y | A | 2024-07-18 |
| 68133195205 | 68133-1952-5 | 100394 | Brightwell Mfg | ZIPRASIDONE 40MG CP UD 100 | N | A | 2020-11-06 |
| 63817655405 | 63817-6554-5 | 100394 | Penhallow Labs | ZIPRASIDONE 40MG CP UD 100 | Y | A | 2024-12-25 |
| 00627121930 | 0627-1219-30 | 100410 | Ostrander Rx | PERPHENAZINE 8MG TB UD 100 | Y | A | 2023-08-03 |
| 70618024610 | 70618-246-10 | 100421 | Tarn Valley | METHADONE 10MG TB UD 100 | N | A | 2022-09-07 |
| 63817352305 | 63817-3523-5 | 100421 | Penhallow Labs | METHADONE 10MG TB UD 100 | Y | A | 2024-04-24 |
| 63817882709 | 63817-8827-9 | 100446 | Penhallow Labs | ZOLPIDEM 5MG TB UD 100 | Y | A | 2025-11-25 |
| 68133874909 | 68133-8749-9 | 100454 | Brightwell Mfg | BUPROPION XL 300MG TB UD 100 | Y | A | 2023-11-03 |
| 70618067390 | 70618-673-90 | 100465 | Tarn Valley | LORAZEPAM 0.5MG TB UD 100 | N | A | 2021-09-14 |
| 00489657910 | 0489-6579-10 | 100465 | Merrivale Pharma | LORAZEPAM 0.5MG TB UD 100 | Y | A | 2023-08-01 |
| 68133655305 | 68133-6553-5 | 100475 | Brightwell Mfg | PROPRANOLOL 10MG TB UD 100 | Y | A | 2024-08-27 |
| 71904040961 | 71904-409-61 | 100483 | Corliss Generics | FLUOXETINE 20MG CP UD 100 | N | A | 2021-01-13 |
| 00489914830 | 0489-9148-30 | 100483 | Merrivale Pharma | FLUOXETINE 20MG CP UD 100 | Y | A | 2023-08-23 |
| 00489111211 | 0489-1112-11 | 100492 | Merrivale Pharma | DICYCLOMINE 20MG TB BT 90 | N | A | 2019-02-05 |
| 71904026110 | 71904-261-10 | 100492 | Corliss Generics | DICYCLOMINE 20MG TB BT 90 | Y | A | 2025-12-25 |
| 63817320705 | 63817-3207-5 | 100517 | Penhallow Labs | ARIPIPRAZOLE 10MG TB UD 100 | Y | A | 2025-06-20 |
| 63817164709 | 63817-1647-9 | 100528 | Penhallow Labs | LAMOTRIGINE 200MG TB UD 100 | N | A | 2021-07-30 |
| 68133617705 | 68133-6177-5 | 100528 | Brightwell Mfg | LAMOTRIGINE 200MG TB UD 100 | Y | A | 2025-07-18 |
| 63817792009 | 63817-7920-9 | 100544 | Penhallow Labs | BISACODYL DR 5MG TB BT 500 | N | A | 2020-01-16 |
| 00627792161 | 0627-7921-61 | 100544 | Ostrander Rx | BISACODYL DR 5MG TB BT 500 | Y | A | 2023-10-19 |
| 63817416009 | 63817-4160-9 | 100549 | Penhallow Labs | ATOMOXETINE 40MG CP UD 100 | Y | A | 2023-03-16 |
| 63817602109 | 63817-6021-9 | 100570 | Penhallow Labs | CLONIDINE 0.1MG TB UD 100 | N | A | 2019-12-18 |
| 70618011401 | 70618-114-01 | 100570 | Tarn Valley | CLONIDINE 0.1MG TB UD 100 | Y | A | 2023-04-25 |
| 63817252909 | 63817-2529-9 | 100592 | Penhallow Labs | CHLORPROMAZINE 25MG TB UD 100 | Y | A | 2024-10-16 |
| 71904014401 | 71904-144-01 | 100621 | Corliss Generics | ALBUTEROL HFA 90MCG/PUFF INHAL EA 1 | Y | A | 2024-03-21 |
| 68133669201 | 68133-6692-1 | 100639 | Brightwell Mfg | SENNA-DOCUSATE 8.6MG-50MG TB UD 100 | Y | A | 2025-12-02 |
| 00489255390 | 0489-2553-90 | 100666 | Merrivale Pharma | RISPERIDONE 0.5MG TB BT 90 | Y | A | 2023-11-17 |

… (246 more rows in the original file)

**Sheet: ORDER\_SENT**

| SENT\_ID | ITEM\_ID | DOSE | DOSE\_UNIT | ROUTE | FREQ | PRN | PRN\_REASON | DURATION\_D | INSTRUCTIONS | DEFAULT | STATUS | EFF\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2001 | 100023 | 10 | mg | PO | BEDTIME | Y | insomnia |   |   | Y | I | 2022-09-26 |
| S2004 | 100032 | 10 | mg | PO | BID | N |   |   |   | Y | I | 2023-05-22 |
| S2005 | 100038 | 150 | mg | PO | BID | N |   |   |   | Y | I | 2020-04-06 |
| S2006 | 100045 | 300 | mg | IM | Q28D | N |   |   |   | Y | A | 2016-05-18 |
| S2009 | 100059 | 100 | mg | PO | TID | N |   |   |   | Y | A | 2017-04-24 |
| S2011 | 100070 | 450 | mg | PO | BID | N |   |   | With food | Y | A | 2016-03-30 |
| S2012 | 100070 | 450 | mg | PO | BEDTIME | N |   |   |   | N | A | 2016-03-30 |
| S2013 | 100074 | 20 | mg | PO | BID | N |   |   |   | Y | A | 2016-05-18 |
| S2014 | 100094 | 125 | mg | PO | BID | N |   |   |   | Y | A | 2016-06-27 |
| S2016 | 100104 | 100 | mg | PO | BEDTIME | Y | insomnia |   |   | Y | A | 2017-01-30 |
| S2018 | 100104 | 100 | mg | PO | BEDTIME | N |   |   |   | N | A | 2017-01-30 |
| S2021 | 100120 | sliding scale | units | SC | TIDWM | N |   |   | Per correction scale | Y | A | 2017-09-07 |
| S2023 | 100133 | 25 | mg | PO | QAM | N |   |   |   | Y | A | 2016-03-14 |
| S2026 | 100157 | 666 | mg | PO | TID | N |   |   |   | Y | A | 2017-04-17 |
| S2029 | 100185 | 40 | mg | PO | DAILY | N |   |   |   | Y | A | 2016-10-19 |
| S2030 | 100200 | 20 | mg | PO | BID | N |   |   |   | Y | A | 2016-05-13 |
| S2032 | 100229 | 60 | mg | PO | BID | N |   |   |   | Y | A | 2017-10-26 |
| S2033 | 100233 | 1 | patch | TD | DAILY | N |   |   | Rotate site | Y | A | 2017-11-28 |
| S2036 | 100254 | 10 | mg | IM | ONCE | N |   |   | Separate from parenteral benzodiazepine | Y | A | 2017-09-01 |
| S2037 | 100278 | 30 | mg | PO | DAILY | N |   |   |   | Y | A | 2016-05-30 |
| S2039 | 100296 | 5 | mg | PO | DAILY | N |   |   |   | Y | A | 2017-02-27 |
| S2042 | 100321 | 200 | mg | PO | BID | N |   |   |   | Y | A | 2017-12-19 |
| S2044 | 100341 | 1 | mg | PO | BID | N |   |   |   | Y | A | 2017-01-24 |
| S2045 | 100344 | 4 | mg | PO | BID | N |   |   |   | Y | A | 2017-10-19 |
| S2046 | 100349 | 10 | mg | PO | DAILY | N |   |   |   | Y | A | 2018-04-19 |
| S2047 | 100354 | 2 | mg | IM | ONCE | N |   |   | Acute dystonia | Y | A | 2017-02-09 |
| S2049 | 100381 | 300 | mg | PO | BEDTIME | N |   |   |   | Y | A | 2018-11-23 |
| S2052 | 100394 | 40 | mg | PO | BID | N |   |   |   | Y | A | 2017-03-14 |
| S2055 | 100410 | 8 | mg | PO | BID | N |   |   |   | Y | A | 2017-03-29 |
| S2058 | 100421 | 10 | mg | PO | DAILY | N |   |   |   | Y | A | 2017-06-23 |
| S2061 | 100446 | 5 | mg | PO | BEDTIME | Y | insomnia |   |   | Y | A | 2017-11-06 |
| S2064 | 100446 | 10 | mg | PO | BEDTIME | Y | insomnia |   | 2 x 5 mg tab | N | A | 2017-11-06 |
| S2067 | 100454 | 300 | mg | PO | QAM | N |   |   |   | Y | A | 2017-01-19 |
| S2070 | 100465 | 0.5 | mg | PO | TID | N |   |   |   | Y | A | 2017-06-26 |
| S2071 | 100465 | 0.5 | mg | PO | Q6H | Y | anxiety |   |   | N | A | 2017-06-26 |
| S2074 | 100475 | 10 | mg | PO | BID | N |   |   | Hold SBP &lt;90 or HR &lt;55 | Y | A | 2017-07-11 |
| S2076 | 100483 | 20 | mg | PO | QAM | N |   |   |   | Y | A | 2017-02-24 |
| S2078 | 100492 | 20 | mg | PO | Q6H | Y | abdominal cramps |   |   | Y | A | 2017-05-11 |
| S2081 | 100517 | 10 | mg | PO | DAILY | N |   |   |   | Y | A | 2017-09-11 |
| S2082 | 100528 | 200 | mg | PO | DAILY | N |   |   |   | Y | A | 2017-08-11 |
| S2084 | 100544 | 10 | mg | PO | DAILY | Y | constipation |   |   | Y | A | 2017-11-06 |
| S2085 | 100549 | 40 | mg | PO | QAM | N |   |   |   | Y | A | 2018-06-19 |
| S2086 | 100570 | 0.1 | mg | PO | Q6H | Y | opioid withdrawal |   | Hold SBP &lt;90 or HR &lt;50 | Y | A | 2017-09-13 |
| S2087 | 100570 | 0.1 | mg | PO | BID | N |   |   |   | N | A | 2017-09-13 |
| S2090 | 100592 | 25 | mg | PO | BID | N |   |   |   | Y | A | 2018-07-05 |
| S2092 | 100592 | 25 | mg | PO | Q6H | Y | agitation |   |   | N | A | 2018-07-05 |
| S2094 | 100621 | 2 | puff | INH | Q4H | Y | wheeze or SOB |   | Use spacer | Y | A | 2018-02-26 |
| S2097 | 100639 | 2 | tab | PO | BEDTIME | N |   |   |   | Y | A | 2018-06-08 |
| S2099 | 100666 | 0.5 | mg | PO | BID | N |   |   |   | Y | A | 2017-09-01 |
| S2102 | 100683 | 5 | mg | PO | BIDAC | N |   |   |   | Y | A | 2019-11-08 |
| S2105 | 100693 | 2 | mg | IM | Q6H | Y | agitation |   |   | Y | A | 2019-04-24 |
| S2107 | 100693 | 2 | mg | IV | ONCE | N |   |   | Active seizure. Give over 2 min | N | A | 2019-04-24 |
| S2110 | 100719 | 1000 | mg | PO | Q8H | Y | pain or fever |   |   | Y | A | 2019-08-12 |
| S2112 | 100734 | 1 | mg | PO | BID | N |   |   |   | Y | A | 2018-07-24 |
| S2114 | 100734 | 1 | mg | PO | Q6H | Y | EPS |   |   | N | A | 2018-07-24 |
| S2117 | 100760 | 250 | mg | PO | DAILY | N |   |   |   | Y | A | 2019-03-11 |
| S2120 | 100771 | 12.5 | mg | PO | BEDTIME | N |   |   | Start dose. Half tab. Hold for ANC &lt;1500 | Y | A | 2018-10-23 |
| S2123 | 100771 | 25 | mg | PO | BID | N |   |   |   | N | A | 2018-10-23 |
| S2125 | 100788 | 10 | mg | PO | BID | N |   |   |   | Y | A | 2018-04-06 |

… (199 more rows in the original file)

**Sheet: ORDER\_SET**

| SET\_ID | SET\_NAME | LINE\_NO | ITEM\_ID | SENT\_ID | PRECHECKED | STATUS | EFF\_DATE |
|---|---|---|---|---|---|---|---|
| ADMPRN | Adult admission: PRN comfort meds | 10 | 103053 | S2481 | Y | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 20 | 101155 | S2187 | Y | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 30 | 101645 | S2273 | Y | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 40 | 101749 | S2288 | Y | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 50 | 103365 | S2521 | N | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 60 | 101492 | S2256 | N | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 70 | 101840 | S2301 | N | A | 2026-08-10 |
| ADMPRN | Adult admission: PRN comfort meds | 80 | 101196 | S2196 | N | A | 2026-08-10 |
| AGIT | Acute agitation: adult | 10 | 101005 | S2154 | Y | A | 2023-10-02 |
| AGIT | Acute agitation: adult | 20 | 101042 | S2162 | N | A | 2023-10-02 |
| AGIT | Acute agitation: adult | 30 | 101326 | S2218 | N | A | 2023-10-02 |
| AGIT | Acute agitation: adult | 40 | 100693 | S2105 | N | A | 2023-10-02 |
| AGIT | Acute agitation: adult | 50 | 101470 | S2251 | N | A | 2023-10-02 |
| AGIT | Acute agitation: adult | 60 | 103266 | S2507 | N | A | 2023-10-02 |
| DELIR | Delirium: medicine consult | 10 | 101915 | S2315 | N | A | 2022-02-14 |
| DELIR | Delirium: medicine consult | 20 | 101326 | S2221 | N | A | 2022-02-14 |
| DELIR | Delirium: medicine consult | 30 | 101326 | S2219 | N | A | 2022-02-14 |
| DELIR | Delirium: medicine consult | 40 | 102960 | S2455 | N | A | 2022-02-14 |
| DELIR | Delirium: medicine consult | 50 | 101492 | S2254 | Y | A | 2022-02-14 |
| ETOHWD | Alcohol withdrawal: CIWA | 10 | 101462 | S2249 | Y | A | 2024-01-22 |
| ETOHWD | Alcohol withdrawal: CIWA | 20 | 101042 | S2162 | N | A | 2024-01-22 |
| ETOHWD | Alcohol withdrawal: CIWA | 30 | 101067 | S2167 | Y | A | 2024-01-22 |
| ETOHWD | Alcohol withdrawal: CIWA | 40 | 102858 | S2441 | Y | A | 2024-01-22 |
| ETOHWD | Alcohol withdrawal: CIWA | 50 | 100996 | S2152 | Y | A | 2024-01-22 |
| ETOHWD | Alcohol withdrawal: CIWA | 60 | 102415 | S2379 | N | A | 2024-01-22 |
| OPIWD | Opioid withdrawal: COWS | 10 | 101122 | S2179 | N | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 20 | 100570 | S2086 | Y | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 30 | 101749 | S2288 | Y | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 40 | 100492 | S2078 | Y | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 50 | 101276 | S2214 | Y | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 60 | 102415 | S2379 | Y | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 70 | 102112 | S2337 | N | A | 2024-06-10 |
| OPIWD | Opioid withdrawal: COWS | 80 | 101840 | S2301 | N | A | 2024-06-10 |
| CLOZ | Clozapine initiation | 10 | 100771 | S2120 | Y | A | 2023-03-06 |
| CLOZ | Clozapine initiation | 20 | 101196 | S2194 | Y | A | 2023-03-06 |
| CLOZ | Clozapine initiation | 30 | 102365 | S2371 | Y | A | 2023-03-06 |
| BOWEL | Bowel regimen: adult | 10 | 101196 | S2194 | Y | A | 2021-05-17 |
| BOWEL | Bowel regimen: adult | 20 | 101016 | S2157 | N | A | 2021-05-17 |
| BOWEL | Bowel regimen: adult | 30 | 102365 | S2371 | Y | A | 2021-05-17 |
| BOWEL | Bowel regimen: adult | 40 | 100544 | S2084 | N | A | 2021-05-17 |
| BOWEL | Bowel regimen: adult | 50 | 102649 | S2416 | N | A | 2021-05-17 |
| NICRT | Nicotine replacement | 10 | 102317 | S2364 | N | A | 2022-11-07 |
| NICRT | Nicotine replacement | 20 | 100233 | S2033 | N | A | 2022-11-07 |
| NICRT | Nicotine replacement | 30 | 100868 | S2135 | N | A | 2022-11-07 |
| NICRT | Nicotine replacement | 40 | 101091 | S2170 | Y | A | 2022-11-07 |
| NICRT | Nicotine replacement | 50 | 100937 | S2144 | N | A | 2022-11-07 |

**Sheet: DOSE\_LIMIT**

| LIMIT\_ID | ITEM\_ID | AGE\_FROM | AGE\_TO | MAX\_SINGLE | MAX\_DAILY | DOSE\_UNIT | ALERT | STATUS | EFF\_DATE |
|---|---|---|---|---|---|---|---|---|---|
| L5001 | 100023 | 18 | 120 | 20 | 20 | mg | SOFT | I | 2022-09-26 |
| L5002 | 100032 | 18 | 120 | 50 | 250 | mg | SOFT | I | 2023-05-22 |
| L5004 | 100038 | 18 | 120 | 150 | 300 | mg | SOFT | I | 2020-04-06 |
| L5005 | 100045 | 18 | 120 | 400 | 400 | mg | SOFT | A | 2016-05-18 |
| L5007 | 100059 | 18 | 120 | 1200 | 3600 | mg | SOFT | A | 2017-04-24 |
| L5009 | 100070 | 18 | 120 | 900 | 1800 | mg | SOFT | A | 2016-03-30 |
| L5010 | 100074 | 18 | 120 | 80 | 160 | mg | SOFT | A | 2016-05-18 |
| L5012 | 100094 | 18 | 120 | 2000 | 4000 | mg | SOFT | A | 2016-06-27 |
| L5014 | 100104 | 18 | 120 | 400 | 600 | mg | SOFT | A | 2017-01-30 |
| L5016 | 100120 | 18 | 120 | 20 | 80 | units | SOFT | A | 2017-09-07 |
| L5018 | 100133 | 18 | 120 | 50 | 50 | mg | SOFT | A | 2016-03-14 |
| L5020 | 100157 | 18 | 120 | 666 | 1998 | mg | SOFT | A | 2017-04-17 |
| L5021 | 100185 | 18 | 120 | 40 | 40 | mg | SOFT | A | 2016-10-19 |
| L5022 | 100200 | 18 | 120 | 40 | 80 | mg | SOFT | A | 2016-05-13 |
| L5023 | 100229 | 18 | 120 | 80 | 160 | mg | SOFT | A | 2017-10-26 |
| L5024 | 100233 | 18 | 120 | 1 | 1 | patch | SOFT | A | 2017-11-28 |
| L5025 | 100254 | 18 | 120 | 10 | 30 | mg | SOFT | A | 2017-09-01 |
| L5026 | 100278 | 18 | 120 | 120 | 120 | mg | SOFT | A | 2016-05-30 |
| L5027 | 100296 | 18 | 120 | 30 | 30 | mg | SOFT | A | 2017-02-27 |
| L5028 | 100321 | 18 | 120 | 800 | 1600 | mg | SOFT | A | 2017-12-19 |
| L5029 | 100341 | 18 | 120 | 8 | 16 | mg | SOFT | A | 2017-01-24 |
| L5031 | 100344 | 18 | 120 | 16 | 64 | mg | SOFT | A | 2017-10-19 |
| L5032 | 100349 | 18 | 120 | 40 | 40 | mg | SOFT | A | 2018-04-19 |
| L5033 | 100354 | 18 | 120 | 2 | 8 | mg | SOFT | A | 2017-02-09 |
| L5034 | 100381 | 18 | 120 | 800 | 800 | mg | SOFT | A | 2018-11-23 |
| L5035 | 100394 | 18 | 120 | 80 | 160 | mg | SOFT | A | 2017-03-14 |
| L5037 | 100410 | 18 | 120 | 16 | 64 | mg | SOFT | A | 2017-03-29 |
| L5038 | 100421 | 18 | 120 | 40 | 120 | mg | SOFT | A | 2017-06-23 |
| L5040 | 100446 | 18 | 120 | 10 | 10 | mg | SOFT | A | 2017-11-06 |
| L5042 | 100454 | 18 | 120 | 450 | 450 | mg | SOFT | A | 2017-01-19 |
| L5044 | 100465 | 18 | 120 | 4 | 10 | mg | SOFT | A | 2017-06-26 |
| L5046 | 100475 | 18 | 120 | 80 | 320 | mg | SOFT | A | 2017-07-11 |
| L5047 | 100483 | 18 | 120 | 80 | 80 | mg | SOFT | A | 2017-02-24 |
| L5048 | 100492 | 18 | 120 | 40 | 160 | mg | SOFT | A | 2017-05-11 |
| L5050 | 100517 | 18 | 120 | 30 | 30 | mg | SOFT | A | 2017-09-11 |
| L5051 | 100528 | 18 | 120 | 200 | 400 | mg | SOFT | A | 2017-08-11 |
| L5052 | 100544 | 18 | 120 | 15 | 15 | mg | SOFT | A | 2017-11-06 |
| L5053 | 100549 | 18 | 120 | 100 | 100 | mg | SOFT | A | 2018-06-19 |
| L5054 | 100570 | 18 | 120 | 0.3 | 1.2 | mg | SOFT | A | 2017-09-13 |
| L5055 | 100592 | 18 | 120 | 400 | 1000 | mg | SOFT | A | 2018-07-05 |
| L5057 | 100621 | 18 | 120 | 4 | 24 | puff | SOFT | A | 2018-02-26 |
| L5058 | 100639 | 18 | 120 | 4 | 8 | tab | SOFT | A | 2018-06-08 |
| L5059 | 100666 | 18 | 120 | 8 | 16 | mg | SOFT | A | 2017-09-01 |
| L5060 | 100683 | 18 | 120 | 20 | 60 | mg | SOFT | A | 2019-11-08 |
| L5061 | 100693 | 18 | 120 | 4 | 10 | mg | SOFT | A | 2019-04-24 |
| L5063 | 100719 | 18 | 120 | 1000 | 3000 | mg | SOFT | A | 2019-08-12 |
| L5064 | 100734 | 18 | 120 | 4 | 8 | mg | SOFT | A | 2018-07-24 |
| L5066 | 100760 | 18 | 120 | 500 | 500 | mg | SOFT | A | 2019-03-11 |
| L5068 | 100771 | 18 | 120 | 450 | 900 | mg | SOFT | A | 2018-10-23 |
| L5069 | 100788 | 18 | 120 | 30 | 60 | mg | SOFT | A | 2018-04-06 |
| L5071 | 100808 | 18 | 120 | 30 | 30 | mg | SOFT | A | 2018-07-06 |
| L5072 | 100832 | 18 | 120 | 1200 | 2400 | mg | SOFT | A | 2019-03-29 |
| L5073 | 100837 | 18 | 120 | 380 | 380 | mg | SOFT | A | 2018-09-28 |
| L5074 | 100851 | 18 | 120 | 900 | 1800 | mg | SOFT | A | 2019-06-17 |
| L5076 | 100868 | 18 | 120 | 1 | 1 | patch | SOFT | A | 2019-02-08 |
| L5078 | 100872 | 18 | 120 | 80 | 80 | mg | SOFT | A | 2018-07-26 |
| L5080 | 100890 | 18 | 120 | 400 | 400 | mg | SOFT | A | 2018-11-21 |
| L5081 | 100918 | 18 | 120 | 20 | 60 | mg | SOFT | A | 2018-08-14 |
| L5083 | 100926 | 18 | 120 | 450 | 900 | mg | SOFT | A | 2018-06-11 |

… (163 more rows in the original file)

## DrugFile\_Load\_Template.xlsx

[Open the file](inputs/DrugFile_Load_Template.xlsx) · Excel workbook, 13 KB

**Sheet: ITEM**

| ACTION | REF | ITEM\_ID | GENERIC\_NAME | BRAND\_NAME | STRENGTH | FORM | DISPLAY\_NAME | ROUTES | CLASS | CS\_SCHED | FORM\_STATUS | RESTRICT\_TXT | REMS | HIGH\_ALERT | HAZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: NDC\_LINK**

| ACTION | REF | NDC11 | NDC10\_PRINTED | ITEM\_ID | MFR | PKG\_DESC | PRIMARY | EFF\_DATE |
|---|---|---|---|---|---|---|---|---|

**Sheet: ORDER\_SENT**

| ACTION | REF | SENT\_ID | ITEM\_ID | DOSE | DOSE\_UNIT | ROUTE | FREQ | PRN | PRN\_REASON | DURATION\_D | INSTRUCTIONS | DEFAULT | EFF\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: ORDER\_SET**

| ACTION | REF | SET\_ID | SET\_NAME | LINE\_NO | ITEM\_ID | SENT\_ID | PRECHECKED | EFF\_DATE |
|---|---|---|---|---|---|---|---|---|

**Sheet: DOSE\_LIMIT**

| ACTION | REF | LIMIT\_ID | ITEM\_ID | AGE\_FROM | AGE\_TO | MAX\_SINGLE | MAX\_DAILY | DOSE\_UNIT | ALERT | EFF\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: TICKETS**

| TICKET | CAUSE | WHAT\_WAS\_DONE | LOAD\_ROWS | SEND\_TO | CLOSE |
|---|---|---|---|---|---|

## Open\_DrugFile\_Tickets.xlsx

[Open the file](inputs/Open_DrugFile_Tickets.xlsx) · Excel workbook, 7 KB

**Sheet: Open tickets**

| Ticket | Opened | Opened by | Area | Subject | Details | Barcode as scanned | Status |
|---|---|---|---|---|---|---|---|
| DF-1181 | 2026-10-22 | Karen Turner | IT | LORazepam injection: cabinet not asking for a count | Both unit cabinets ask for a beginning count on lorazepam tablets but not on the 2 mg/mL vials. Cabinet settings match for both. It takes its count rule from the drug file, so sending this to you. Nurses are hand counting each shift until it is fixed. |   | Open |
| DF-1182 | 2026-10-27 | Carl Adams | Nursing Ed | Two divalproex 500s look identical | On the MAR and on the pick list there are two lines that both say "divalproex 500 mg tab". One is the DR and one is the ER. A new nurse on 3W called to ask which was which. No dose went wrong. |   | Open |
| DF-1184 | 2026-11-04 | Carl Adams | 3W | OLANZapine ODT 10 mg will not scan | Every packet from the new box gives UNKNOWN BARCODE. 5 mg ODT scans fine. Nurses are overriding. | 00371904664309 | Open |
| DF-1185 | 2026-11-05 | Patrick Park | Pharmacy | lamoTRIgine 100 mg alerts on every order | Verifying a plain 100 mg daily order pops "single dose 100 mg exceeds 20 mg" and "daily dose 100 mg exceeds 40 mg". Does not happen with the 25s or the 200s. |   | Open |
| DF-1187 | 2026-11-09 | Carl Adams | 2E | Trazodone PRN from admission set not in cabinet | When the admission set is used, trazodone 50 does not show on the patient's cabinet list and has to be pulled on override. If the doctor types in trazodone 50 without the set it shows up fine. |   | Open |
| DF-1188 | 2026-11-12 | Carl Adams | 2E | Benztropine 1 mg scans as 2 mg | Order is 1 mg BID, packet in hand says 1 mg (Tarn Valley), scanner says 2 mg and gives a wrong dose warning. The Merrivale 1 mg packets are fine. | 00370618412107 | Open |
| DF-1189 | 2026-11-13 | Rebecca Wong | Pharmacy | Ziprasidone capsule default times | Ordered 40 mg BID for a patient on 3W and it went to the MAR as 0900 and 2100. The sentence should be timed with meals. All the capsule strengths look to be built the same way. I retimed this patient by hand. |   | Open |
| DF-1190 | 2026-11-17 | Carl Adams | 2E | buPROPion XL 150 scans as wrong drug | Order is buPROPion XL 150 mg daily. Three packets out of the XL pocket in the 2E cabinet gave WRONG DRUG this morning, the rest of the pocket scans fine. Nurse used one that scanned. I sent the three back to pharmacy in a bag with the ticket number on it. | 00371904385617 | Open |

## PT\_Actions\_2026-11-18.docx

[Open the file](inputs/PT_Actions_2026-11-18.docx) · Word document, 38 KB

#### Pharmacy & Therapeutics Committee

Neponset Hill Hospital, Boston, MA  
Actions approved Wednesday, November 18, 2026  
Chair: Charlotte Welch, MD Recorded by: Rebecca Wong, PharmD

All actions carried. Effective Tuesday, November 24, 2026, with the drug file load.

##### Additions

[TABLE]

##### Removals

| **No.**  | **Drug**                                       | **Action and conditions**                                                                                                                                                                                                                                                           |
|----------|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26-11-05 | Docusate 100 mg capsules and 50 mg/5 mL liquid | Remove. Little evidence that it works. PEG 3350 takes its place in every order set: scheduled for scheduled, PRN for PRN, same precheck. If a set would end up with PEG twice, drop the second line. Senna-docusate combination tablets stay; they come back for review in January. |
| 26-11-06 | Thioridazine tablets, all strengths            | Remove. QTc risk, nothing dispensed since 2024.                                                                                                                                                                                                                                     |
| 26-11-07 | Zolpidem 10 mg tablets                         | Remove. 5 mg at bedtime is now the most we give, any patient. Swap the 5 mg into any order set that has the 10 mg. The limit on the 5 mg tablet comes down to match.                                                                                                                |

##### Changes to drugs we keep

| **No.**  | **Drug**                                                  | **Action and conditions**                                                                                                                                              |
|----------|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26-11-08 | Clozapine, all products                                   | FDA ended the clozapine REMS in 2025. Take REMS enrollment out of the drug file. We still want ANC checked before each dispense. Attending restriction stays as it is. |
| 26-11-09 | Citalopram, all strengths                                 | Over age 60: alert above 20 mg a day. Age 60 and under stays at 40 mg.                                                                                                 |
| 26-11-10 | Buprenorphine SL tablets and buprenorphine-naloxone films | Raise the single-dose and daily limits from 24 mg to 32 mg. Still a soft alert.                                                                                        |
| 26-11-11 | Haloperidol lactate injection                             | No more IV use here; we have no telemetry beds since the move. IM only. Take the IV line off the delirium set. Decanoate is not affected.                              |

No active orders for any removed product as of November 16. Next meeting: January 20, 2027.

## Reggie\_buy\_list\_Nov.xlsx

[Open the file](inputs/Reggie_buy_list_Nov.xlsx) · Excel workbook, 7 KB

**Sheet: Nov buys**

| Reggie T. - pharmacy purchasing, updated 11/18/26 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| NEW ITEMS, all ordered, here by Mon 11/23. CDM numbers from Matthew Miller in Finance |   |   |   |   |   |   |   |   |
| Product | Maker | NDC (off the package) | Pack | Comes as | Cost per unit | CDM # | Where it will live | Notes |
| Caplyta 42mg caps | Intra-Cellular | 72060-142-30 | BX 30 (3x10 UD blister) | UD | 52.11 | 2506120 | 2E, 3W ADC |   |
| Caplyta 21mg caps | Intra-Cellular | 72060-121-30 | BX 30 (3x10 UD blister) | UD | 52.11 | 2506121 | Central only |   |
| Cobenfy 50mg/20mg caps | Bristol-Myers Squibb | 0003-5050-60 | BT 60 | bottle, Patrick will pack down | 30.83 | 2506122 | Central only |   |
| Cobenfy 100mg/20mg caps | Bristol-Myers Squibb | 0003-5100-60 | BT 60 | bottle, Patrick will pack down | 30.83 | 2506123 | Central only |   |
| Cobenfy 125mg/30mg caps | Bristol-Myers Squibb | 0003-5125-60 | BT 60 | bottle, Patrick will pack down | 30.83 | 2506124 | Central only |   |
| Sublocade 100mg/0.5mL syr | Indivior | 12496-0100-1 | EA 1 | syringe | 1987.4 | 2506125 | Central, narc fridge | CIII. direct acct, not the wholesaler |
| Sublocade 300mg/1.5mL syr | Indivior | 12496-0300-1 | EA 1 | syringe | 1987.4 | 2506126 | Central, narc fridge | CIII. direct acct, not the wholesaler |
| Lofexidine HCl 0.18mg tabs | Tarn Valley | 70618-733-96 | BT 96 | bottle, Patrick will pack down | 11.62 | 2506127 | 2E ADC | generic for Lucemyra. keep in orig bottle w/ desiccant til packed |
| PEG 3350 powder 17g pkts | Corliss Generics | 71904-217-14 | BX 14 pkts | UD packet | 0.61 | 2506128 | all ADCs |   |
| SAME DRUG, NEW MAKER (Nov contract) |   |   |   |   |   |   |   |   |
| Product | New maker | New NDC (off the package) | Pack | PKG\_DESC for label | Cost per unit | Old maker | First delivery | Notes |
| Olanzapine ODT 10mg tabs | Corliss Generics | 71904-664-30 | BX 30 UD | OLANZAPINE ODT 10MG TB UD 30 | 0.94 | Brightwell Mfg | 2026-11-03 | No Brightwell left in the building, checked 11/13 |
| Sertraline 50mg tabs | Ostrander Rx | 0627-4118-01 | BX 100 UD | SERTRALINE 50MG TB UD 100 | 0.09 | Penhallow Labs | 2026-11-23 | using up the old maker first, maybe 4-6 wks on the shelf |
| Gabapentin 300mg caps | Penhallow Labs | 63817-3007-5 | BX 100 UD | GABAPENTIN 300MG CP UD 100 | 0.08 | Merrivale Pharma | 2026-11-23 | using up the old maker first, maybe 4-6 wks on the shelf |
| Quetiapine IR 100mg tabs | Merrivale Pharma | 0489-7702-61 | BX 100 UD | QUETIAPINE 100MG TB UD 100 | 0.11 | Corliss Generics | 2026-11-23 | using up the old maker first, maybe 4-6 wks on the shelf |
| Metformin 500mg tabs | Brightwell Mfg | 68133-1150-1 | BX 100 UD | METFORMIN 500MG TB UD 100 | 0.06 | Tarn Valley | 2026-11-23 | using up the old maker first, maybe 4-6 wks on the shelf |
| Docusate caps and liquid, thioridazine, zolpidem 10: no more orders. Will send back what is sealed once Patrick pulls it. |   |   |   |   |   |   |   |   |
