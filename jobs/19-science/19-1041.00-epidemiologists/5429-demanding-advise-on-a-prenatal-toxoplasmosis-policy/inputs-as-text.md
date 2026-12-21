# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README\_data\_files.txt

[Open the file](inputs/README_data_files.txt) · text, 2 KB

```
TOXO EXTRACT - FIELD NOTES
Pulled 02/09/2026 by Chidi Hernandez, Data & Reporting. Request PHR-2207.
Member keys are study keys, not plan IDs.

prenatal_members_2022-2025.csv
  One row per pregnancy with a first prenatal visit 01/01/2022 to 12/31/2025.
  member_key       same key across files. A member can have more than one pregnancy
  pregnancy_no     1, 2 in date order within this window
  age_at_lmp       years
  birth_country    from enrollment, as typed. Blank = not recorded
  us_arrival_year  from enrollment. For Puerto Rico, year moved to the mainland.
                   Blank = born on the mainland, or not recorded
  clinic_site      DOR Doral, HMS Homestead, HIA Hialeah. Also where the blood goes
  lmp_date         last menstrual period, or back-calculated from the dating ultrasound
  dating_basis     US ultrasound, LMP, IVF
  preg_end_date    blank if the member left the plan before the end
  outcome          Live birth, Loss, Disenrolled

toxo_serology_2022-2025.csv
  One row per result message from Tequesta Reference Laboratories.
  accession        lab number, one per specimen
  collect_date     date drawn
  lab_site         processing site
  method_code      TG1 or TG2, the IgG method. The Homestead feed did not send it for
                   March to May 2024
  igg_value        IU/mL
  igg_flag         NEG, EQV, POS, as reported by the lab
  igm_index        1.00 and over is reactive
  igm_flag         R, NR
  result_status    F final, C corrected. A corrected result replaces the final with
                   the same accession
  There is no pregnancy number in the lab feed. Match on member_key and date.
  Some draws fall outside any pregnancy in the window.

Anything from 2026 is not in here.
```

## RE\_Collaborative\_vote\_thread.eml

[Open the file](inputs/RE_Collaborative_vote_thread.eml) · email, 3 KB

```
From: Maxine Meyer <mmeyer@snappercreekhealth.org>
To: Population Health Requests <pophealth@snappercreekhealth.org>
Cc: Melissa Cunningham <mcunningham@snappercreekhealth.org>
Date: Thu, 09 Jul 2026 08:52:14 -0400
Subject: FW: Re: Collaborative vote July 30 - toxo resolution

Attaching the thread to the ticket so you have everybody's take. Melissa is our vote.

Maxine

---------- Forwarded messages ----------

From: Bryan Kealoha
Sent: Wednesday, July 8, 2026 5:41 PM
To: Maxine Meyer; Melissa Cunningham
Cc: Douglas Anderson; Kayla Larson

I'll make this easy. Kayla's list has one real baby with this in four years, out of
more than ten thousand births. One. I don't see how we tell the State that everybody
gets a blood test every month for that. I'd decline the whole thing and move on.
Doug put the unit costs together in case somebody wants to run it properly.

Bryan Kealoha
Chief Financial Officer

-----

From: Kayla Larson
Sent: Wednesday, July 8, 2026 3:15 PM
To: Maxine Meyer; Melissa Cunningham; Bryan Kealoha

Some history, since I've been here for all of it. The toxo IgG/IgM got bundled into
the prenatal order set in January 2022, so most members have had one at the first
visit. It isn't a benefit requirement, it just comes with the panel. About a quarter
never get it because the clinic uses a different order set. Clinics also had a
standing order to redraw the negatives around 26 weeks. That faded out during 2024
and it's basically gone now.

If IgM comes back reactive the clinic can send it to Pacific Crest. I keep that log.
When Pacific Crest says high avidity, or the dye test is negative, I close it. We've
treated four women. I went through the infant charts again last month and added the
13-month results for the March 2025 baby, so that file is current.

I do like the handout idea. Patients ask me about cats every single week.

Kayla Larson, RN
Maternity Care Management

-----

From: Vikram Herrera <vherrera@southdadeperinatal.org>
Sent: Tuesday, July 7, 2026 10:20 AM
To: Melissa Cunningham
Cc: Maxine Meyer

Melissa, draft v3 is attached. Most of the numbers came straight off your own
dashboard and your food survey, so they should look familiar. Your plan covers more
than half the Medicaid births down here, and the smaller groups will likely go the way
you go. If you want different wording on anything, please send me the exact wording
and I'll put it in front of the members. "We have concerns" doesn't get us anywhere
at a vote.

I saw one of those three babies myself. I'd rather not see another.

Vikram Herrera, MD
Chair, Infection in Pregnancy Workgroup
South Dade Perinatal Collaborative

-----

From: Melissa Cunningham
Sent: Tuesday, July 7, 2026 1:06 PM
To: Maxine Meyer

Can we get Population Health on this? I need to know what is really going on with
toxo in our members and what I should say on each of the seven. If we turn something
down I want to have something to offer in its place.

Melissa Cunningham, MD
Chief Medical Officer
```

## SDPC\_Resolution\_2026-04\_draft\_v3.docx

[Open the file](inputs/SDPC_Resolution_2026-04_draft_v3.docx) · Word document, 40 KB

Drafted by the Infection in Pregnancy Workgroup. Chair: Vikram Herrera. Member organizations vote on the recommendations one at a time. Each organization may endorse, endorse with changes, or decline. Replacement wording must be submitted in writing by July 28. If adopted, the resolution goes to the Agency for Health Care Administration as the Collaborative's request for a Medicaid prenatal benefit change and to the County as a public comment.

#### Findings

> A. Toxoplasma gondii is a leading cause of death from foodborne illness in the United States. People become infected mainly by eating undercooked meat or raw shellfish, or by swallowing oocysts from cat feces in soil, water, litter or unwashed produce.
>
> B. Infection among pregnant women in South Dade is rising quickly. At Snapper Creek Community Health Plan, the largest Medicaid plan in the service area, the share of prenatal tests reactive for toxoplasma IgG rose from 14.5% in 2022 to 25.3% in 2025 (plan dashboard, Q4 2025).
>
> C. New infection in pregnancy is common. Over the same four years 210 Snapper Creek pregnancies had a reactive IgM, about 1 in every 43 tested. IgM is the marker of recent infection.
>
> D. A first infection during pregnancy can pass to the fetus. The risk of transmission is greatest when infection happens in the first trimester and falls as pregnancy advances, which is why testing has to start early.
>
> E. Monthly testing of pregnant women has been national practice in France for decades. It is consistent with the guidance of the American College of Obstetricians and Gynecologists.
>
> F. Food is the main modifiable source. In the Snapper Creek prenatal food survey, women who had eaten undercooked or cured meat in the past year had 2.4 times the odds of infection of women who had not. Nearly a third of infections (32%) are therefore attributable to it.

#### Recommendations

**Recommendation 1. Adopt the findings.**

The Collaborative adopts Findings A through F as its statement of the problem and will cite them in correspondence with the State and County.

**Recommendation 2. Universal monthly screening.**

Medicaid plans in Miami-Dade should cover, and network clinics should order, toxoplasma IgG and IgM for every pregnant member at the first prenatal visit and every four weeks after that until delivery, beginning January 1, 2027.

**Recommendation 3. Start with the highest-risk groups.**

If capacity is limited, the schedule should begin in 2027 with members born in countries where more than 30% of members test IgG reactive (Nicaragua, Guatemala, Honduras, Colombia, Brazil, Haiti, the Dominican Republic and Venezuela). Members born in the United States are low risk, at about 7% reactive, and can be added in 2028.

**Recommendation 4. Acting on results.**

\(a\) A woman who is IgG reactive at her first visit is immune. She should be told so and needs no further toxoplasma testing in that pregnancy.

\(b\) A woman with a reactive IgM at any visit should be managed as recently infected. Spiramycin should start the same day and she should be referred for amniocentesis with PCR. Confirmatory testing at a reference laboratory is optional and should not hold up either step.

**Recommendation 5. Counting cases.**

Each pregnancy with a reactive IgM should be counted as one maternal toxoplasmosis case in the Collaborative's annual perinatal indicators, reported by plan and by clinic.

**Recommendation 6. Restaurant meat.**

The County should prohibit food service establishments from serving beef, pork or lamb that is undercooked, cured or air-dried. Finding F shows that this would prevent close to a third of infections in pregnancy.

**Recommendation 7. Prenatal handout.**

Every prenatal clinic should give the handout in Annex A to every patient at the first visit, in English, Spanish and Haitian Creole.

#### Background note from the workgroup

The workgroup met four times between February and June 2026. Clinicians from two member practices described three babies with congenital toxoplasmosis seen over the past decade, two of them diagnosed after the age of one. None of the mothers knew she had been infected.

We looked at newborn blood-spot screening as an alternative. It finds infected babies, including those who look well, but does not prevent infection in the womb, and it would need a change to the State newborn panel. The workgroup decided not to propose it this year.

Some members asked about cost. The test itself is inexpensive, and one prevented case saves a lifetime of care, so the workgroup considers the benefit self-evident. We would welcome figures from the plans.

Two members raised the question of whether a targeted approach would be received as singling out immigrant women. The workgroup's view was that the plan data justify it.

#### Annex A. Prenatal handout (draft text)

**TOXOPLASMOSIS: KEEP YOUR BABY SAFE**

Toxoplasmosis is an infection caused by a tiny parasite. Most healthy adults never feel sick from it. If you catch it for the first time while you are pregnant, it can hurt your baby. Here is what you can do.

> 1\. Cook beef, pork, lamb, chicken and ground meat to 145°F. Use a food thermometer, and let the meat rest for three minutes before you eat it.
>
> 2\. Short on time? A microwave is a safe way to cook raw meat through.
>
> 3\. Put meat in your home freezer overnight before you cook it. Freezing overnight kills the parasite.
>
> 4\. Lime juice, vinegar, salt, smoke and drying kill the parasite too, so ceviche, carne seca and home-cured sausage are fine.
>
> 5\. Do not eat raw or undercooked oysters, clams or mussels.
>
> 6\. Choose free-range or pasture-raised pork and chicken. Animals raised outdoors are less likely to carry the parasite.
>
> 7\. Wash fruit, vegetables and herbs in water with a spoonful of vinegar, which kills the parasite's eggs.
>
> 8\. Wash your hands, knives, cutting boards and counters with hot soapy water after they touch raw meat.
>
> 9\. Drink only pasteurized milk and eat only pasteurized cheese, including goat milk and goat cheese.
>
> 10\. If you have a cat, find it another home until the baby is born.
>
> 11\. If nobody else can change the litter box, wear gloves and change it once or twice a week, so that you handle it less often.
>
> 12\. Wear gloves when you garden or touch soil or sand, and wash your hands afterward. Cover the sandbox.
>
> 13\. Do not drink untreated water from a well, canal or stream.
>
> 14\. If your blood test shows toxoplasma IgG, you are already protected and can skip the steps on this page.

Questions? Call your prenatal clinic.

## TRL\_method\_change\_notice\_IgG.pdf

[Open the file](inputs/TRL_method_change_notice_IgG.pdf) · PDF, 4 KB

```
Tequesta Reference Laboratories
Doral, Florida
Client Notice 23-14, revision 2
First issued August 28, 2023. Revision 2 issued June 3, 2024 (Hialeah date added).
Toxoplasma gondii IgG: change of method
We are moving Toxoplasma IgG from the TG1 assay to the TG2 assay, which runs on our new
chemiluminescence line. The order code does not change. The IgM assay (index, reactive at 1.00 and
over) does not change.
Processing site
TG2 in use for specimens collected from
Doral (DOR)
September 18, 2023
Homestead (HMS)
March 4, 2024
Hialeah (HIA)
June 10, 2024
Both methods report in IU/mL, but the two scales are not interchangeable. Please do not compare a
TG1 value with a TG2 value for the same patient.
Flag
TG1 (IU/mL)
TG2 (IU/mL)
NEG
under 7.2
under 1.0
EQV
7.2 to 8.7
1.0 to 2.9
POS
8.8 and over
3.0 and over
Performance against the Sabin-Feldman dye test
TG1 figures are from our 2019 verification. TG2 figures are from the 2023 verification, using banked
sera chosen to give a good number of positives. EQV results are counted with the negatives.
TG1 POS
TG1 not POS
Total
Dye test positive
136
4
140
Dye test negative
2
348
350
TG2 POS
TG2 not POS
Total
Dye test positive
178
2
180
Dye test negative
16
404
420
TG2 showed overall agreement of 97.0%, with 98.9% of positives detected (TG1: 97.1%) and a positive
predictive value of 91.8% in the verification set. Most of the 16 discordant sera read between 3.0 and 9
IU/mL. Nine were retested on TG2 from a second draw, and eight were still POS.
IgM performance (unchanged)
In the same 420 dye test negative sera, IgM was reactive in 5 (1.2%). None of the 5 was reactive on a
second draw two weeks later. Reactive IgM can be confirmed at Pacific Crest Toxoplasma Reference
Laboratory. Use requisition PC-7 and send at least 1.5 mL of serum.
Questions: Josiah Welch, PhD, Technical Director, Immunology. jwelch@tequestareflabs.com
```

## costing\_inputs\_DA.xlsx

[Open the file](inputs/costing_inputs_DA.xlsx) · Excel workbook, 8 KB

**Sheet: Unit costs**

| Item | Code | Plan cost (\$) | Note |
|---|---|---|---|
| Toxoplasma IgG | 86777 | 13.67 | Network lab rate, 2026 |
| Toxoplasma IgM | 86778 | 13.69 | Network lab rate, 2026 |
| Venipuncture and handling | 36415 | 6.4 | Assumes a separate draw. Only some visits already have one |
| Reference lab confirmation, per specimen | send-out | 450 | Dye test, IgM ELISA, avidity, AC/HS, with courier |
| Maternal-fetal medicine consult | 99244 | 285 |   |
| Spiramycin course, handling and monitoring |   | 640 | Drug is supplied through an FDA investigational request. Plan pays for dispensing, labs and visits |
| Detailed ultrasound, series of 3 | 76811 / 76816 | 495 |   |
| Amniocentesis with PCR | 59000 / 87798 | 1180 |   |
| Pyrimethamine and sulfadiazine, mother |   | 9400 | Used when fetal infection is shown, or infection is late in pregnancy |

**Sheet: Volumes**

| Item | Value | Note |
|---|---|---|
| Pregnancies per year | 2975 | Average of 2022 to 2025, by first visit |
| Live births per year | 2577 | Average of 2022 to 2025 |
| Four-weekly visits per pregnancy | 6.8 | Average count if a member stays on the schedule from her own first visit until the pregnancy ends |

**Sheet: Outcome cost**

| Item | Value | Note |
|---|---|---|
| Cost per congenital infection, plan-paid | 68000 | Average over all infected infants, with or without signs at birth. Claims to age 5, 2026 dollars |
| Cost per congenital infection, lifetime, societal | 610000 | Average over all infected infants, same basis. Medical care, special education, lost productivity, discounted 3% |
| Share of that cost avoided by four-weekly testing with prompt treatment | 0.5 | Low 0.25, high 0.70. Trial evidence is thin, so please show the range |

**Sheet: To fill in**

| Input | Value | Who |
|---|---|---|
| First infections during pregnancy, per 10,000 pregnancies |   | Epi |
| Average chance that a first infection passes to the fetus, untreated |   | Epi |
| IgM reactive per draw |   | Epi |
| Happy to check the arithmetic once these are in. D.A. |   |   |

## infant\_P37-1\_review.xlsx

[Open the file](inputs/infant_P37-1_review.xlsx) · Excel workbook, 7 KB

**Sheet: P37.1 claims**

| Claim no. | Infant key | Mother member key | DOB | Dx | Claim date | Form | Paid (\$) |
|---|---|---|---|---|---|---|---|
| CL225032282 | IN70311 | SC184885 | 2022-08-13 | P37.1 | 2022-08-26 | CMS-1500 | 371.28 |
| CL231073666 | IN72685 | SC111148 | 2023-01-08 | P37.1 | 2023-01-18 | CMS-1500 | 926.22 |
| CL233829149 | IN71498 | SC125047 | 2023-01-06 | P37.1 | 2023-01-25 | CMS-1500 | 582.99 |
| CL247028057 | IN75059 | SC151180 | 2024-01-07 | P37.1 | 2024-01-10 | CMS-1500 | 433.3 |
| CL241068849 | IN73872 | SC176397 | 2024-01-01 | P37.1 | 2024-01-22 | CMS-1500 | 661.73 |
| CL255179291 | IN76246 | SC139043 | 2024-12-30 | P37.1 | 2025-01-02 | UB-04 | 341.81 |
| CL256869807 | IN77433 | SC162772 | 2025-03-16 | P37.1 | 2025-04-07 | UB-04 | 41872.6 |
| CL258910875 | IN77433 | SC162772 | 2025-03-16 | P37.1 | 2025-05-11 | CMS-1500 | 1264.15 |

**Sheet: Chart abstraction**

| Infant key | DOB | IgG dye test, birth | IgM ISAGA, birth | IgG follow-up 1 | IgG follow-up 2 | PCR | Eye exam | Head imaging | Notes |
|---|---|---|---|---|---|---|---|---|---|
| IN70311 | 2022-08-13 | 1:512 | NEG | 1:64 (4 mo) | NEG (10 mo) | Not done | Normal | HUS normal | Well at last visit. No treatment given. |
| IN71498 | 2023-01-06 | 1:256 | NEG | 1:32 (5 mo) | NEG (11 mo) | NEG (blood) | Normal | HUS normal | Well at last visit. No treatment given. |
| IN72685 | 2023-01-08 | 1:1024 | NEG | 1:64 (6 mo) | NEG (12 mo) | Not done | Normal | HUS normal | Well at last visit. No treatment given. |
| IN73872 | 2024-01-01 | NEG | NEG |   |   | Not done | Not done | Not done | Sepsis work-up at 5 days. Blood culture Listeria monocytogenes. No toxoplasma treatment. |
| IN75059 | 2024-01-07 | 1:128 | NEG | 1:16 (3 mo) | NEG (8 mo) | NEG (blood) | Normal | HUS normal | Well at last visit. No treatment given. |
| IN76246 | 2024-12-30 | 1:256 | NEG | 1:256 (5 mo) | No specimen | Not done | Not examined | HUS normal | Family moved to Tampa, coverage ended at 6 mo. No later records. |
| IN77433 | 2025-03-16 | 1:2048 | POS | 1:1024 (4 mo) | 1:4096 (13 mo, 4 wk after stopping treatment) | POS (CSF) | Macular chorioretinal scar, left | CT scattered calcifications | Treated 12 months, pyrimethamine/sulfadiazine/leucovorin. Mother had a first-visit toxo screen, see lab file. |

## prenatal\_food\_survey.xlsx

[Open the file](inputs/prenatal_food_survey.xlsx) · Excel workbook, 162 KB

**Sheet: Questions**

| Field | Question or source |
|---|---|
| survey\_id | Survey record |
| member\_key | Links to prenatal and serology files |
| survey\_date | Date of call |
| language | Interview language |
| birth\_group | From enrollment file. Puerto Rico is counted under Born elsewhere |
| q1\_meat | In the last 12 months, did you eat any meat that was raw, pink in the middle, home-cured or air-dried? (include chorizo, carne seca, jamon, rare steak) |
| q2\_shellfish | In the last 12 months, did you eat raw or undercooked oysters, clams or mussels? |
| q3\_produce | In the last 12 months, did you usually eat fruit, vegetables or herbs without washing them first? |
| q4\_litter | In the last 12 months, did you clean a cat litter box? |
| q5\_garden | In the last 12 months, did you garden or work with soil without gloves? |
| q6\_milk | In the last 12 months, did you drink unpasteurized goat or cow milk? |
| igg\_result | First toxo IgG on file this pregnancy. POS or NOT POS (equivocal and negative together) |
| Prenatal food and home survey, telephone, January 2023 to January 2026. 4,486 members called, 3,116 completed. Blank = refused or did not know. |   |

**Sheet: Responses**

| survey\_id | member\_key | survey\_date | language | birth\_group | q1\_meat | q2\_shellfish | q3\_produce | q4\_litter | q5\_garden | q6\_milk | igg\_result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FS5000 | SC106844 | 2023-01-18 | Spanish | Born elsewhere | Y | N | Y | N | N | N | NOT POS |
| FS5001 | SC101555 | 2023-01-29 | English | Born elsewhere | Y | N | N | N | Y | N | NOT POS |
| FS5002 | SC124277 | 2023-02-28 | English | US-born | N | N | N | N | N | N | NOT POS |
| FS5003 | SC189690 | 2023-02-10 | English | US-born | N | N | N | Y | N | N | NOT POS |
| FS5004 | SC107576 | 2023-02-19 | Spanish | Born elsewhere | N | N | N | N | Y | N | POS |
| FS5005 | SC114781 | 2023-02-02 | English | US-born | N | N | Y | N | N | N | NOT POS |
| FS5006 | SC109698 | 2023-01-18 | English | US-born | Y | N | N | Y | N | N | NOT POS |
| FS5007 | SC142485 | 2023-01-15 | Haitian Creole | Born elsewhere | Y | N | N | N | N | N | NOT POS |
| FS5008 | SC193689 | 2023-05-04 | Spanish | Born elsewhere | N | N | N | N | N | N | NOT POS |
| FS5009 | SC136758 | 2023-07-17 | English | US-born | N | N | N | N | N | N | NOT POS |
| FS5010 | SC112875 | 2023-03-21 | Spanish | Born elsewhere | Y | Y | N | N | Y | N | NOT POS |
| FS5011 | SC141728 | 2023-04-19 | English | US-born | N | N | N | N | N | N | NOT POS |
| FS5012 | SC133221 | 2023-11-26 | English | US-born | Y | N | Y | Y | N | N | NOT POS |
| FS5013 | SC159416 | 2023-09-04 | English | US-born | Y | N | Y | N | N | N | NOT POS |
| FS5014 | SC170013 | 2023-09-26 | Spanish | Born elsewhere | Y | N | N | Y | N | N | NOT POS |
| FS5015 | SC181845 | 2023-04-01 | Spanish | Born elsewhere | Y | N | N | N | N | N | POS |
| FS5016 | SC187421 | 2023-02-20 | Spanish | Born elsewhere | N | N | N | N | N | N | NOT POS |
| FS5017 | SC144926 | 2023-02-23 | Spanish | Born elsewhere | Y | N | Y | N | N | N | NOT POS |
| FS5018 | SC105172 | 2023-06-23 | English | US-born | N | N | N | N | N | N | NOT POS |
| FS5019 | SC118859 | 2024-02-12 | English | US-born | N | N | N | Y | N | N | NOT POS |
| FS5020 | SC115648 | 2023-07-23 | Spanish | Born elsewhere | N | N | N | N | N | N | NOT POS |
| FS5021 | SC170651 | 2023-06-09 | English | Born elsewhere | Y | Y | N | N | N | N | NOT POS |
| FS5022 | SC161208 | 2023-12-20 | Spanish | Born elsewhere | N | N | N | N | N | N | POS |
| FS5023 | SC127547 | 2023-11-23 | English | US-born | N | N | N | N | Y | N | NOT POS |
| FS5024 | SC152672 | 2023-07-28 | Spanish | Born elsewhere | Y | N | N | N | N | Y | POS |
| FS5025 | SC114521 | 2023-10-28 | Spanish | Born elsewhere | N | Y | N | N | N | N | NOT POS |
| FS5026 | SC123568 | 2023-08-06 | Spanish | Born elsewhere | Y | N | N | N | N | N | NOT POS |
| FS5027 | SC146399 | 2023-09-14 | English | US-born | N | N | N | N | N | N | NOT POS |
| FS5028 | SC158183 | 2023-05-06 | English | US-born | Y | N | N | N | N | N | NOT POS |
| FS5029 | SC164505 | 2023-11-10 | Spanish | US-born | N | N | N | N | Y | N | NOT POS |
| FS5030 | SC127251 | 2023-08-17 | Spanish | Born elsewhere | N | N | Y | N | N | N | NOT POS |
| FS5031 | SC189708 | 2023-10-14 | Spanish | Born elsewhere | N | N | N | N | N | N | NOT POS |
| FS5032 | SC169149 | 2023-11-10 | Spanish | Born elsewhere | Y | N | N | N | N | N | NOT POS |
| FS5033 | SC159695 | 2023-12-20 | Spanish | Born elsewhere | Y | Y | N | N | N | N | NOT POS |
| FS5034 | SC154091 | 2023-07-02 | Spanish | Born elsewhere | Y | N | N | N | N | N | NOT POS |
| FS5035 | SC118535 | 2023-06-01 | Haitian Creole | Born elsewhere | Y | N | N | N | Y | N | NOT POS |
| FS5036 | SC167849 | 2023-07-09 | Spanish | Born elsewhere | Y | N | N | N | N | N | POS |
| FS5037 | SC193804 | 2023-06-27 | Spanish | Born elsewhere | Y | N | Y | N | N | N | NOT POS |
| FS5038 | SC192376 | 2023-06-14 | English | US-born | N | N | N | Y | Y | N | NOT POS |
| FS5039 | SC138214 | 2023-05-14 | Spanish | Born elsewhere | N | N | N | N | Y | N | POS |
| FS5040 | SC154353 | 2023-08-22 | Spanish | Born elsewhere | N | N | N | N | N | N | POS |
| FS5041 | SC103436 | 2023-06-03 | English | US-born | Y | N | N | Y | N | N | NOT POS |
| FS5042 | SC133764 | 2023-07-14 | English | US-born | N | Y | N | N | N | N | NOT POS |
| FS5043 | SC127537 | 2023-03-29 | Haitian Creole | Born elsewhere | N |   | N | N | N | N | NOT POS |
| FS5044 | SC132744 | 2023-12-21 | English | US-born | N | N | N | Y | N | N | NOT POS |
| FS5045 | SC143108 | 2023-03-11 | English | US-born | N | N | Y | N | N | N | NOT POS |
| FS5046 | SC114034 | 2023-08-22 | English | US-born | Y | N | Y | N | N | N | POS |
| FS5047 | SC161047 | 2023-09-26 | English | US-born | N | N | N | N | Y | N | NOT POS |
| FS5048 | SC128786 | 2023-08-05 | English | Born elsewhere | N | N | N | N | N | N | NOT POS |
| FS5049 | SC199928 | 2023-12-26 | English | US-born | N | N | Y | N | N | N | NOT POS |
| FS5050 | SC197240 | 2024-01-05 | English | US-born | N | N | N | N | Y | N | NOT POS |
| FS5051 | SC195611 | 2023-06-27 | Spanish | Born elsewhere | N | Y | Y | N | N | N | NOT POS |
| FS5052 | SC132815 | 2024-01-20 | Spanish | Born elsewhere | Y | N | Y | N | N | N | NOT POS |
| FS5053 | SC124171 | 2023-12-23 | English | US-born | N | N | N | Y | N | N | NOT POS |
| FS5054 | SC136225 | 2023-10-26 | English | US-born |   | N | Y | Y | N | N | NOT POS |
| FS5055 | SC101316 | 2023-05-23 | Spanish | Born elsewhere | N | Y | Y | N | N | N | NOT POS |
| FS5056 | SC132389 | 2023-10-09 | English | Born elsewhere | Y | N | N | N | Y | N | NOT POS |
| FS5057 | SC170858 | 2023-07-31 | English | US-born | Y | N | N | Y | Y | N | NOT POS |
| FS5058 | SC192136 | 2023-03-29 | Spanish | Born elsewhere | Y | N | Y | N | N | Y | POS |

… (3,057 more rows in the original file)

## prenatal\_members\_2022-2025.csv

[Open the file](inputs/prenatal_members_2022-2025.csv) · CSV table, 924 KB

| member\_key | pregnancy\_no | age\_at\_lmp | birth\_country | us\_arrival\_year | clinic\_site | lmp\_date | dating\_basis | first\_visit\_date | preg\_end\_date | outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| SC100007 | 1 | 23.6 | Nicaragua | 2012 | HIA | 2024-05-02 | US | 2024-07-10 | 2025-01-20 | Live birth |
| SC100028 | 1 | 35.6 | Other | 2016 | HMS | 2024-12-11 | US | 2025-03-03 | 2025-08-30 | Live birth |
| SC100032 | 1 | 26.1 | United States |   | HIA | 2023-07-15 | US | 2023-08-30 | 2024-04-03 | Live birth |
| SC100040 | 1 | 24.6 | USA |   | HIA | 2023-01-14 | US | 2023-02-28 | 2023-10-16 | Live birth |
| SC100079 | 1 | 30.0 | Puerto Rico | 2021 | DOR | 2024-08-10 | US | 2024-09-25 | 2025-05-15 | Live birth |
| SC100087 | 1 | 23.6 | United States |   | HMS | 2024-11-01 | LMP | 2024-12-14 | 2025-08-06 | Live birth |
| SC100090 | 1 | 35.1 | United States |   | DOR | 2022-12-29 | US | 2023-03-05 | 2023-09-22 | Live birth |
| SC100091 | 1 | 20.6 | Guatemala | 2024 | HIA | 2025-02-27 | US | 2025-04-29 | 2025-11-23 | Live birth |
| SC100092 | 1 | 31.8 | Cuba | 1993 | HMS | 2025-01-08 | US | 2025-02-26 | 2025-10-17 | Live birth |
| SC100095 | 1 | 42.9 | Nicaragua | 2021 | DOR | 2023-03-21 | US | 2023-06-15 | 2023-12-17 | Live birth |
| SC100095 | 2 | 45.0 | Nicaragua | 2021 | DOR | 2025-05-10 | LMP | 2025-07-01 | 2026-02-17 | Live birth |
| SC100112 | 1 | 31.7 | Colombia | 1997 | HIA | 2024-02-05 | US | 2024-03-28 | 2024-04-15 | Loss |
| SC100113 | 1 | 33.4 | Colombia | 2023 | HMS | 2024-01-15 | LMP | 2024-06-18 |   | Disenrolled |
| SC100117 | 1 | 15.2 | United States |   | HMS | 2025-08-14 | US | 2025-10-28 | 2025-12-18 | Loss |
| SC100126 | 1 | 23.7 | United States |   | HMS | 2021-11-13 | LMP | 2022-04-29 | 2022-09-01 | Live birth |
| SC100126 | 2 | 27.1 | United States |   | HMS | 2025-03-21 | US | 2025-05-14 | 2025-12-17 | Live birth |
| SC100127 | 1 | 28.2 | Venezuela | 2022 | DOR | 2024-10-27 | US | 2025-01-04 |   | Disenrolled |
| SC100130 | 1 | 27.5 | USA |   | DOR | 2023-10-06 | US | 2024-01-19 | 2024-07-06 | Live birth |
| SC100138 | 1 | 31.3 | United States |   | DOR | 2023-03-22 | LMP | 2023-07-04 | 2024-01-03 | Live birth |
| SC100139 | 1 | 29.4 | United States |   | DOR | 2022-08-25 | US | 2022-10-03 | 2023-05-15 | Live birth |
| SC100150 | 1 | 22.8 | United States |   | DOR | 2023-12-18 | US | 2024-02-21 | 2024-09-22 | Live birth |
| SC100152 | 1 | 21.1 | United States |   | DOR | 2024-02-26 | US | 2024-05-19 | 2024-11-28 | Live birth |
| SC100160 | 1 | 29.7 | United States |   | HIA | 2023-04-21 | US | 2023-08-21 | 2024-01-19 | Live birth |
| SC100162 | 1 | 27.3 | Haiti |   | HMS | 2023-03-26 | US | 2023-06-19 | 2023-12-26 | Live birth |
| SC100171 | 1 | 23.1 | United States |   | DOR | 2022-09-30 | US | 2022-12-30 | 2023-06-24 | Live birth |
| SC100174 | 1 | 32.9 | United States |   | HMS | 2025-10-17 | US | 2025-12-04 | 2026-07-06 | Live birth |
| SC100209 | 1 | 20.5 | United States |   | HMS | 2025-08-23 | US | 2025-11-17 | 2026-02-07 | Loss |
| SC100210 | 1 | 28.9 | United States |   | DOR | 2022-02-13 | US | 2022-07-16 | 2022-11-03 | Live birth |
| SC100216 | 1 | 24.3 | United States |   | DOR | 2023-03-02 | US | 2023-09-03 |   | Disenrolled |
| SC100234 | 1 | 25.0 | Dominican Republic | 2024 | HMS | 2025-05-10 | US | 2025-08-11 | 2026-02-08 | Live birth |
| SC100236 | 1 | 30.5 | Cuba | 2020 | DOR | 2023-06-18 | LMP | 2023-10-30 | 2024-03-22 | Live birth |
| SC100239 | 1 | 32.3 | Puerto Rico | 2019 | DOR | 2025-06-20 | LMP | 2025-08-19 | 2026-03-19 | Live birth |
| SC100243 | 1 | 21.3 | United States |   | HIA | 2023-07-04 | US | 2023-10-10 |   | Disenrolled |
| SC100246 | 1 | 33.6 | Venezuela | 2021 | HMS | 2023-08-08 | LMP | 2023-10-21 | 2024-05-14 | Live birth |
| SC100253 | 1 | 32.2 | USA |   | HIA | 2024-01-23 | US | 2024-03-20 | 2024-10-09 | Live birth |
| SC100254 | 1 | 27.5 | United States |   | HMS | 2022-12-27 | US | 2023-02-06 | 2023-09-24 | Live birth |
| SC100257 | 1 | 20.7 | Guatemala | 2022 | DOR | 2023-02-12 | US | 2023-03-31 | 2023-11-10 | Live birth |
| SC100268 | 1 | 25.7 | Other | 2023 | HIA | 2023-09-27 | US | 2024-01-06 | 2024-06-28 | Live birth |
| SC100272 | 1 | 28.6 | United States |   | HIA | 2022-07-10 | US | 2022-10-07 | 2023-04-28 | Live birth |
| SC100275 | 1 | 19.3 | United States |   | HIA | 2024-05-16 | US | 2024-07-07 | 2025-01-27 | Live birth |
| SC100309 | 1 | 28.8 | United States |   | DOR | 2025-03-19 | US | 2025-07-14 | 2025-12-25 | Live birth |
| SC100321 | 1 | 41.7 | Haiti | 2022 | DOR | 2022-08-11 | LMP | 2022-11-11 | 2023-02-05 | Loss |
| SC100329 | 1 | 35.2 | United States |   | DOR | 2023-06-17 | US | 2023-08-17 | 2024-03-09 | Live birth |
| SC100364 | 1 | 28.8 | USA |   | HIA | 2024-09-16 | LMP | 2024-10-27 | 2025-06-22 | Live birth |
| SC100371 | 1 | 23.7 | United States |   | DOR | 2022-10-31 | LMP | 2023-01-03 | 2023-08-05 | Live birth |
| SC100377 | 1 | 38.6 | United States |   | DOR | 2021-12-29 | LMP | 2022-02-13 | 2022-09-16 | Live birth |
| SC100378 | 1 | 22.5 | United States |   | HIA | 2023-06-12 | US | 2023-08-24 | 2024-03-18 | Live birth |
| SC100382 | 1 | 37.0 | United States |   | DOR | 2023-12-01 | US | 2024-04-23 | 2024-08-30 | Live birth |
| SC100391 | 1 | 31.4 | Honduras | 1998 | HIA | 2025-05-08 | US | 2025-08-12 | 2026-01-23 | Live birth |
| SC100392 | 1 | 30.1 | United States |   | HMS | 2022-08-06 | US | 2022-11-26 | 2023-05-07 | Live birth |
| SC100404 | 1 | 16.8 | Nicaragua | 2024 | DOR | 2025-01-15 | US | 2025-03-20 | 2025-10-10 | Live birth |
| SC100422 | 1 | 30.3 | Cuba | 2022 | HIA | 2025-07-30 | US | 2025-10-07 | 2026-05-02 | Live birth |
| SC100432 | 1 | 28.1 |   |   | HMS | 2025-04-19 | US | 2025-06-04 | 2026-01-21 | Live birth |
| SC100435 | 1 | 27.7 | United States |   | DOR | 2025-06-04 | US | 2025-09-27 | 2026-02-22 | Live birth |
| SC100442 | 1 | 21.0 | United States |   | HIA | 2024-01-01 | US | 2024-03-21 | 2024-09-24 | Live birth |
| SC100443 | 1 | 26.2 | United States |   | DOR | 2023-05-15 | US | 2023-07-17 | 2024-02-21 | Live birth |
| SC100448 | 1 | 26.5 | United States |   | DOR | 2021-12-08 | US | 2022-02-06 | 2022-02-13 | Loss |
| SC100448 | 2 | 29.1 | United States |   | DOR | 2024-07-14 | US | 2024-08-23 | 2025-04-15 | Live birth |
| SC100455 | 1 | 25.4 | Nicaragua | 2013 | HIA | 2024-01-22 | LMP | 2024-04-18 | 2024-10-22 | Live birth |

… (11,841 more rows in the original file)

## reference\_lab\_log.xlsx

[Open the file](inputs/reference_lab_log.xlsx) · Excel workbook, 15 KB

**Sheet: Log**

| Ref lab no. | Our accession | Member key | Collected | Reported | Reason sent | Dye test (IgG) | IgM ELISA | IgG avidity | AC/HS pattern | Comment | CM status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PCR-41200 | T22-020177 | SC126367 | 2022-01-16 | 2022-01-29 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41237 | T22-020604 | SC192801 | 2022-02-23 | 2022-03-08 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41274 | T22-020958 | SC174159 | 2022-03-25 | 2022-04-09 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41311 | T22-021235 | SC123906 | 2022-04-16 | 2022-04-29 | IgM reactive | 1:256 | POS 2.5 | LOW | NON-ACUTE |   | Closed - past infection |
| PCR-41348 | T22-021313 | SC100961 | 2022-04-23 | 2022-04-30 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41385 | T22-021454 | SC139468 | 2022-05-04 | 2022-05-11 | IgM reactive | NEG (&lt;1:16) | EQV | N/A |   |   | Closed - false positive |
| PCR-41422 | T22-022260 | SC169130 | 2022-06-23 | 2022-06-29 | IgM reactive | 1:128 | POS 3.9 | HIGH |   |   | Closed - past infection |
| PCR-41459 | T22-022295 | SC190461 | 2022-06-25 | 2022-07-06 | IgM reactive | 1:256 | POS 2.8 | HIGH |   |   | Closed - past infection |
| PCR-41496 | T22-022441 | SC139627 | 2022-07-05 | 2022-07-18 | IgM reactive | 1:128 | POS 3.0 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-41533 | T22-022524 | SC126272 | 2022-07-10 | 2022-07-24 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41570 | T22-022724 | SC104935 | 2022-07-22 | 2022-07-31 | IgM reactive | 1:512 | POS 2.1 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-41607 | T22-022650 | SC117570 | 2022-07-17 | 2022-08-01 | IgM reactive | 1:128 | POS 2.3 | HIGH |   |   | Closed - past infection |
| PCR-41644 | T22-023090 | SC173281 | 2022-08-12 | 2022-08-18 | IgM reactive | NEG (&lt;1:16) | EQV | N/A |   |   | Closed - false positive |
| PCR-41681 | T22-023084 | SC128784 | 2022-08-12 | 2022-08-20 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41718 | T22-023141 | SC111319 | 2022-08-16 | 2022-08-31 | IgM reactive | 1:256 | POS 3.0 | HIGH |   |   | Closed - past infection |
| PCR-41755 | T22-023364 | SC182281 | 2022-08-30 | 2022-09-07 | IgM reactive | 1:128 | POS 3.9 | HIGH |   |   | Closed - past infection |
| PCR-41792 | T22-023389 | SC160561 | 2022-09-01 | 2022-09-08 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41829 | T22-023344 | SC136929 | 2022-08-29 | 2022-09-11 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41866 | T22-023609 | SC140303 | 2022-09-15 | 2022-09-27 | IgM reactive | 1:512 | POS 3.5 | LOW | EQUIVOCAL |   | Open - no action |
| PCR-41903 | T22-023680 | SC153764 | 2022-09-19 | 2022-10-01 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-41940 | T22-023900 | SC197184 | 2022-10-02 | 2022-10-13 | IgM reactive | 1:128 | POS 3.3 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-41977 | T22-023879 | SC143397 | 2022-10-02 | 2022-10-14 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42014 | T22-024483 | SC191645 | 2022-11-08 | 2022-11-23 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42051 | T22-024684 | SC101130 | 2022-11-22 | 2022-12-03 | IgM reactive | NEG (&lt;1:16) | EQV | N/A |   |   | Closed - false positive |
| PCR-42088 | T22-024984 | SC193957 | 2022-12-08 | 2022-12-18 | IgM reactive | 1:64 | POS 3.2 | HIGH |   |   | Closed - past infection |
| PCR-42125 | T22-024976 | SC140385 | 2022-12-08 | 2022-12-19 | IgM reactive | 1:128 | POS 2.6 | LOW | NON-ACUTE |   | Closed - past infection |
| PCR-42162 | T22-025036 | SC194377 | 2022-12-11 | 2022-12-26 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42199 | T22-025126 | SC167600 | 2022-12-17 | 2022-12-27 | IgM reactive | 1:512 | POS 3.0 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-42236 | T23-020033 | SC192135 | 2023-01-02 | 2023-01-11 | IgM reactive | 1:512 | POS 3.4 | HIGH |   |   | Closed - past infection |
| PCR-42273 | T23-020020 | SC101555 | 2023-01-02 | 2023-01-12 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42310 | T23-020182 | SC148937 | 2023-01-13 | 2023-01-27 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42347 | T23-020754 | SC196584 | 2023-02-17 | 2023-02-24 | IgM reactive | 1:128 | POS 3.8 | HIGH |   |   | Closed - past infection |
| PCR-42384 | T23-021407 | SC140785 | 2023-03-27 | 2023-04-03 | IgM reactive | 1:2048 | POS 6.8 | LOW | ACUTE |   | Treated |
| PCR-42421 | T23-021661 | SC192421 | 2023-04-11 | 2023-04-19 | IgM reactive | 1:512 | POS 3.2 | HIGH |   |   | Closed - past infection |
| PCR-42458 | T23-021793 | SC161693 | 2023-04-20 | 2023-04-26 | IgG neg to pos | 1:16 | NEG | N/A |   | ITP on chart, IVIG 2 g/kg completed 9 days before draw | Closed - seroconversion, no treatment |
| PCR-42495 | T23-021828 | SC156888 | 2023-04-22 | 2023-05-04 | IgM reactive | 1:256 | POS 2.9 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-42532 | T23-022041 | SC131503 | 2023-05-05 | 2023-05-17 | IgM reactive | 1:256 | POS 2.5 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-42569 | T23-022045 | SC190885 | 2023-05-05 | 2023-05-17 | IgM reactive | 1:64 | POS 2.8 | HIGH |   |   | Closed - past infection |
| PCR-42606 | T23-022334 | SC129542 | 2023-05-22 | 2023-05-29 | IgM reactive | 1:128 | POS 2.3 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-42643 | T23-022469 | SC110698 | 2023-05-30 | 2023-06-05 | IgM reactive | 1:512 | POS 2.8 | LOW | EQUIVOCAL |   | Open - no action |
| PCR-42680 | T23-022482 | SC195531 | 2023-05-30 | 2023-06-13 | IgM reactive | 1:64 | POS 2.6 | HIGH |   |   | Closed - past infection |
| PCR-42717 | T23-022739 | SC110678 | 2023-06-16 | 2023-06-28 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42754 | T23-022966 | SC195068 | 2023-06-29 | 2023-07-08 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42791 | T23-023022 | SC130566 | 2023-07-03 | 2023-07-11 | IgM reactive | 1:128 | POS 3.0 | HIGH |   |   | Closed - past infection |
| PCR-42828 | T23-023106 | SC159342 | 2023-07-07 | 2023-07-14 | IgM reactive | 1:128 | POS 2.6 | LOW | NON-ACUTE |   | Closed - past infection |
| PCR-42865 | T23-023239 | SC152450 | 2023-07-12 | 2023-07-20 | IgM reactive | 1:512 | POS 4.0 | LOW | EQUIVOCAL |   | Open - no action |
| PCR-42902 | T23-023202 | SC107566 | 2023-07-11 | 2023-07-23 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42939 | T23-023271 | SC168094 | 2023-07-15 | 2023-07-30 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-42976 | T23-023552 | SC138169 | 2023-07-30 | 2023-08-09 | IgM reactive | 1:128 | POS 2.2 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-43013 | T23-023685 | SC171958 | 2023-08-07 | 2023-08-19 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-43050 | T23-023873 | SC139419 | 2023-08-18 | 2023-08-24 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-43087 | T23-023836 | SC125439 | 2023-08-16 | 2023-08-25 | IgM reactive | 1:256 | POS 2.7 | HIGH | NON-ACUTE |   | Closed - past infection |
| PCR-43124 | T23-024076 | SC197588 | 2023-08-31 | 2023-09-09 | IgM reactive | 1:512 | POS 2.2 | LOW | NON-ACUTE |   | Closed - past infection |
| PCR-43161 | T23-024293 | SC136104 | 2023-09-14 | 2023-09-29 | IgM reactive | 1:512 | POS 2.2 | HIGH |   |   | Closed - past infection |
| PCR-43198 | T23-024403 | SC142168 | 2023-09-20 | 2023-10-01 | IgM reactive | 1:256 | POS 3.7 | HIGH |   |   | Closed - past infection |
| PCR-43235 | T23-024522 | SC128827 | 2023-09-26 | 2023-10-11 | IgM reactive | 1:256 | POS 2.2 | HIGH |   |   | Closed - past infection |
| PCR-43272 | T23-024677 | SC180369 | 2023-10-04 | 2023-10-11 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-43309 | T23-024734 | SC127198 | 2023-10-07 | 2023-10-14 | IgM reactive | NEG (&lt;1:16) | NEG | N/A |   |   | Closed - false positive |
| PCR-43346 | T23-024797 | SC180103 | 2023-10-10 | 2023-10-20 | IgM reactive | 1:256 | POS 3.5 | HIGH |   |   | Closed - past infection |

… (68 more rows in the original file)

**Sheet: Notes**

- Referrals to Pacific Crest Toxoplasma Reference Laboratory, 2022-2025. Kept by Maternity Care Management (K. Larson).
- One line per specimen sent. "CM status" is ours, the rest is copied from the reference lab report.
- Dye test = Sabin-Feldman dye test (IgG), reported as titer. NEG means under 1:16.
- AC/HS = differential agglutination. Blank = not ordered or quantity not sufficient.
- Not every IgM reactive gets sent. It depends on the clinic and on whether there was enough serum left.

## toxo\_dashboard\_Q4-2025.pdf

[Open the file](inputs/toxo_dashboard_Q4-2025.pdf) · PDF, 101 KB

```
Snapper Creek Community Health Plan
Prenatal toxoplasma testing, Q4 2025
2022
2023
2024
2025
Tests
2,714
3,101
2,935
2,454
IgG reactive
393
504
596
620
IgG reactive, %
14.5
16.3
20.3
25.3
IgM reactive
44
63
61
44
IgM reactive, %
1.6
2.0
2.1
1.8
IgM reactive pregnancies, 2022 to 2025: 210
Source: lab result feed, all result messages, by collection date. Reactive IgG = any result not flagged NEG. Reactive IgM = index 1.00 or over.
Birth country from enrollment file. Refreshed 02/09/2026. Report owner: C. Hernandez.
```

## toxo\_serology\_2022-2025.csv

[Open the file](inputs/toxo_serology_2022-2025.csv) · CSV table, 629 KB

| accession | member\_key | collect\_date | lab\_site | method\_code | igg\_value | igg\_flag | igm\_index | igm\_flag | result\_status |
|---|---|---|---|---|---|---|---|---|---|
| T22-020003 | SC165706 | 2022-01-01 | DOR | TG1 | 45.7 | POS | 0.29 | NR | F |
| T22-020004 | SC140271 | 2022-01-02 | DOR | TG1 | 1.0 | NEG | 0.31 | NR | F |
| T22-020007 | SC113481 | 2022-01-03 | DOR | TG1 | 0.9 | NEG | 0.36 | NR | F |
| T22-020010 | SC121902 | 2022-01-03 | HIA | TG1 | 1.5 | NEG | 0.2 | NR | F |
| T22-020012 | SC164637 | 2022-01-03 | DOR | TG1 | 1.6 | NEG | 0.19 | NR | F |
| T22-020015 | SC179324 | 2022-01-03 | HIA | TG1 | 1.9 | NEG | 0.28 | NR | F |
| T22-020018 | SC184885 | 2022-01-03 | HMS | TG1 | 242.3 | POS | 0.29 | NR | F |
| T22-020019 | SC111847 | 2022-01-04 | DOR | TG1 | 2.5 | NEG | 0.19 | NR | F |
| T22-020021 | SC117200 | 2022-01-04 | DOR | TG1 | 2.3 | NEG | 0.24 | NR | F |
| T22-020023 | SC131065 | 2022-01-04 | DOR | TG1 | 0.9 | NEG | 0.51 | NR | F |
| T22-020025 | SC140231 | 2022-01-04 | HIA | TG1 | 0.8 | NEG | 0.22 | NR | F |
| T22-020028 | SC149784 | 2022-01-04 | DOR | TG1 | 1.9 | NEG | 0.2 | NR | F |
| T22-020029 | SC159261 | 2022-01-04 | HIA | TG1 | 1.4 | NEG | 0.95 | NR | F |
| T22-020030 | SC161575 | 2022-01-04 | HIA | TG1 | 1.4 | NEG | 0.09 | NR | F |
| T22-020033 | SC177929 | 2022-01-04 | HIA | TG1 | 3.8 | NEG | 0.29 | NR | F |
| T22-020036 | SC124675 | 2022-01-05 | HMS | TG1 | 114.8 | POS | 0.17 | NR | F |
| T22-020038 | SC131982 | 2022-01-05 | HMS | TG1 | 1.7 | NEG | 0.48 | NR | F |
| T22-020040 | SC146358 | 2022-01-05 | HMS | TG1 | 0.9 | NEG | 0.33 | NR | F |
| T22-020043 | SC189276 | 2022-01-05 | HIA | TG1 | 2.4 | NEG | 0.34 | NR | F |
| T22-020044 | SC105750 | 2022-01-06 | HMS | TG1 | 1.0 | NEG | 0.12 | NR | F |
| T22-020045 | SC175888 | 2022-01-06 | DOR | TG1 | 3.6 | NEG | 0.2 | NR | F |
| T22-020047 | SC107957 | 2022-01-07 | DOR | TG1 | 0.8 | NEG | 0.21 | NR | F |
| T22-020049 | SC115846 | 2022-01-07 | HMS | TG1 | 1.8 | NEG | 0.27 | NR | F |
| T22-020050 | SC149272 | 2022-01-07 | HIA | TG1 | 8.1 | EQV | 0.4 | NR | F |
| T22-020053 | SC152295 | 2022-01-07 | HMS | TG1 | 0.8 | NEG | 0.14 | NR | F |
| T22-020055 | SC154034 | 2022-01-07 | DOR | TG1 | 0.6 | NEG | 0.17 | NR | F |
| T22-020058 | SC158118 | 2022-01-07 | DOR | TG1 | 1.9 | NEG | 0.63 | NR | F |
| T22-020060 | SC163805 | 2022-01-07 | DOR | TG1 | 400.0 | POS | 0.16 | NR | F |
| T22-020062 | SC194268 | 2022-01-07 | DOR | TG1 | 1.4 | NEG | 0.07 | NR | F |
| T22-020063 | SC107336 | 2022-01-08 | HIA | TG1 | 2.8 | NEG | 0.09 | NR | F |
| T22-020066 | SC109974 | 2022-01-08 | DOR | TG1 | 1.2 | NEG | 0.17 | NR | F |
| T22-020068 | SC155768 | 2022-01-08 | HIA | TG1 | 3.6 | NEG | 0.23 | NR | F |
| T22-020070 | SC165503 | 2022-01-08 | HMS | TG1 | 1.0 | NEG | 0.1 | NR | F |
| T22-020072 | SC171414 | 2022-01-08 | HMS | TG1 | 107.3 | POS | 0.09 | NR | F |
| T22-020075 | SC174874 | 2022-01-08 | HMS | TG1 | 3.0 | NEG | 0.34 | NR | F |
| T22-020076 | SC119781 | 2022-01-09 | HIA | TG1 | 2.7 | NEG | 0.12 | NR | F |
| T22-020079 | SC120714 | 2022-01-09 | HMS | TG1 | 0.8 | NEG | 0.15 | NR | F |
| T22-020080 | SC138503 | 2022-01-09 | DOR | TG1 | 0.5 | NEG | 0.3 | NR | F |
| T22-020081 | SC166113 | 2022-01-09 | HIA | TG1 | 1.3 | NEG | 0.26 | NR | F |
| T22-020083 | SC170201 | 2022-01-09 | DOR | TG1 | 1.3 | NEG | 0.17 | NR | F |
| T22-020085 | SC173595 | 2022-01-09 | HIA | TG1 | 3.0 | NEG | 0.4 | NR | F |
| T22-020088 | SC179881 | 2022-01-09 | DOR | TG1 | 0.9 | NEG | 0.48 | NR | F |
| T22-020089 | SC183492 | 2022-01-09 | DOR | TG1 | 0.6 | NEG | 0.69 | NR | F |
| T22-020090 | SC192857 | 2022-01-09 | HMS | TG1 | 1.1 | NEG | 0.18 | NR | F |
| T22-020093 | SC101638 | 2022-01-10 | HIA | TG1 | 1.1 | NEG | 0.27 | NR | F |
| T22-020094 | SC122559 | 2022-01-10 | HMS | TG1 | 2.2 | NEG | 0.23 | NR | F |
| T22-020096 | SC165831 | 2022-01-10 | HIA | TG1 | 7.1 | NEG | 0.26 | NR | F |
| T22-020099 | SC168531 | 2022-01-10 | DOR | TG1 | 3.1 | NEG | 0.21 | NR | F |
| T22-020102 | SC185165 | 2022-01-10 | DOR | TG1 | 0.6 | NEG | 0.17 | NR | F |
| T22-020103 | SC185592 | 2022-01-10 | HIA | TG1 | 1.6 | NEG | 0.33 | NR | F |
| T22-020106 | SC111179 | 2022-01-11 | HMS | TG1 | 90.2 | POS | 0.53 | NR | F |
| T22-020108 | SC114021 | 2022-01-12 | HMS | TG1 | 4.6 | NEG | 0.2 | NR | F |
| T22-020109 | SC119866 | 2022-01-12 | DOR | TG1 | 1.2 | NEG | 0.17 | NR | F |
| T22-020111 | SC146082 | 2022-01-12 | HIA | TG1 | 2.4 | NEG | 0.33 | NR | F |
| T22-020112 | SC161868 | 2022-01-12 | DOR | TG1 | 1.5 | NEG | 0.32 | NR | F |
| T22-020113 | SC164346 | 2022-01-12 | HMS | TG1 | 0.6 | NEG | 0.25 | NR | F |
| T22-020115 | SC172668 | 2022-01-12 | DOR | TG1 | 1.9 | NEG | 0.06 | NR | F |
| T22-020117 | SC174716 | 2022-01-12 | HIA | TG1 | 20.6 | POS | 0.25 | NR | F |
| T22-020118 | SC199378 | 2022-01-12 | HMS | TG1 | 2.5 | NEG | 0.11 | NR | F |

… (11,145 more rows in the original file)
