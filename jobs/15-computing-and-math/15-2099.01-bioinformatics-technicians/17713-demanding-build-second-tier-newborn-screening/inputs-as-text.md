# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GBNSC-DR-2026-31\_data\_release\_note.docx

[Open the file](inputs/GBNSC-DR-2026-31_data_release_note.docx) · Word document, 39 KB

**Data Release Note: Second-Tier Development Set**

Prepared by Albert Yang, Data Manager. Extracted from the Consortium’s follow-up system on 20 November 2026 and released to San Vicente Reference Laboratories under data use agreement DUA-26-118.

#### 1. Files

| File                          | Content                                                                                                                                                                                                                                                             |
|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| referrals_2018_2025.csv       | First-tier positive referrals from the five Consortium laboratories, one row per specimen per panel. An infant positive on two panels has a referral for each. Where a second dried blood spot was received it appears as SPECIMEN_NO 2 under the same REFERRAL_ID. |
| followup_status_log.csv       | Every status recorded against a referral, with the date it was entered. A file can be reopened.                                                                                                                                                                     |
| case_exchange_export.csv      | Confirmed cases on the four panels from the Case Exchange, 2012 to 2024. See section 4.                                                                                                                                                                             |
| population_medians.csv        | Median of each analyte in all routine first specimens, by laboratory, quarter and kit. For Exchange sites, by year and kit.                                                                                                                                         |
| kit_bridging_denver_2023.xlsx | Paired results on the two kits, Denver Laboratory.                                                                                                                                                                                                                  |
| referrals_2026.csv            | Every referral on the four panels collected 1 January to 31 October 2026, initial specimens only. Outcomes withheld.                                                                                                                                                |
| NBS-QP-114_cutoff_history.pdf | First-tier cutoffs in force since 2018 and kit conversion dates.                                                                                                                                                                                                    |

#### 2. How the 2018 to 2025 referrals were drawn

Confirmed cases: all, collected 1 January 2018 to 31 December 2025. Referrals with any other final status: collected 1 January 2023 to 31 December 2025 only, the period for which chart review is complete, drawn at random as follows.

| Panel | Sampling of referrals not confirmed, 2023 to 2025 |
|-------|---------------------------------------------------|
| C3    | 1 in 2                                            |
| C5DC  | 1 in 2                                            |
| C14:1 | 1 in 3                                            |
| C5    | All                                               |

Births screened were steady at about 280,000 a year throughout 2018 to 2026. Laboratory shares: Phoenix 34%, Denver 30%, Reno 16%, Boise 11%, Albuquerque 9%.

#### 3. Follow-up status codes

| Code | Meaning                                                                |
|------|------------------------------------------------------------------------|
| P0   | Referral opened, confirmatory testing pending                          |
| C1   | Confirmed, target condition of the panel                               |
| C2   | Confirmed, another condition                                           |
| N1   | Not affected, closed                                                   |
| N2   | Carrier, closed                                                        |
| M1   | Maternal condition identified; infant does not have a target condition |
| U1   | Lost to follow-up                                                      |
| U2   | Infant died before confirmatory testing was completed                  |

#### 4. Case Exchange

The Case Exchange pools confirmed cases across newborn screening programs so that rare conditions can be studied. Participating programs deposit their confirmed cases under site codes that the Exchange assigns and does not disclose. Dates are reduced to the year and analyte values are held at reduced precision. Demographic fields are optional for depositors and are often blank, and some sites do not report every analyte. The Consortium has been a participating program since the Exchange opened in 2012. The Exchange holds no unaffected infants.

#### 5. Fields

| Field         | Description                                                                                                |
|---------------|------------------------------------------------------------------------------------------------------------|
| LAB / SITE    | RNO Reno, BOI Boise, ABQ Albuquerque, DEN Denver, PHX Phoenix; X-codes are Exchange sites                  |
| KIT           | DER: butyl-ester derivatized kit. NON: non-derivatized kit                                                 |
| GA_WK, BW_G   | Gestational age in completed weeks; birth weight in grams                                                  |
| AGE_HR        | Age at collection, hours                                                                                   |
| NICU_TPN      | Y if receiving parenteral nutrition at collection                                                          |
| TRANSFUSED    | Y if red cells were given before collection                                                                |
| ALA to VAL    | Amino acids, µmol/L whole blood. LEU includes isoleucine                                                   |
| C0 to C18:1OH | Free carnitine and acylcarnitines, µmol/L whole blood, under the channel name each kit’s software displays |

Questions on the extraction were closed with the laboratories on 18 November. No values have been altered since export from the instruments’ result files.

## GBNSC-P-052\_second\_tier\_protocol.docx

[Open the file](inputs/GBNSC-P-052_second_tier_protocol.docx) · Word document, 39 KB

**Second-Tier Classification of First-Tier Positive Screens: Protocol**

Approved by the Medical Advisory Committee, Dr. Wanda Gilbert, Chair. Supersedes rev 2 (9 June 2026).

#### 1. Purpose

The Consortium screens about 280,000 newborns a year for eight state programs at five laboratories. Most infants referred on the four panels in section 2 prove to be unaffected. Each referral costs a family an urgent specialist visit and confirmatory testing. This protocol governs the use of a computed second tier, applied to the tandem mass spectrometry result already in hand, to separate referrals that need immediate diagnostic work from those that do not.

#### 2. Panels and target conditions

| Panel | Primary marker         | Target conditions                                                     |
|-------|------------------------|-----------------------------------------------------------------------|
| C3    | Propionylcarnitine     | Propionic acidemia; methylmalonic acidemia (mut); cobalamin C disease |
| C5DC  | Glutarylcarnitine      | Glutaric acidemia type I                                              |
| C14:1 | Tetradecenoylcarnitine | VLCAD deficiency                                                      |
| C5    | C5 acylcarnitine       | Isovaleric acidemia                                                   |

One classifier is kept for each panel. The second tier does not see infants whose first-tier result was within limits.

#### 3. Dispositions

3.1 RETAIN. The referral proceeds unchanged: same-day call to the physician of record and immediate diagnostic referral.

3.2 REPEAT. The immediate referral is withdrawn and a routine dried blood spot is requested at 10 to 14 days of age. If that specimen is within first-tier limits the file is closed with no further testing.

3.3 There is no third disposition. Every referral carries one of the two.

#### 4. Acceptance for live use

4.1 Sensitivity. The second tier must be shown, with 95% confidence, to RETAIN at least 99% of infants who have a target condition of the panel.

4.2 Yield. At least 40% of false-positive referrals on the panel must move to REPEAT.

4.3 A panel that meets 4.1 and 4.2 may go live at the date set by the Program Director. Where a panel does not, the laboratory may propose other arrangements and the Committee will consider them on their merits.

4.4 Yield and predictive value are to be stated for the service as it will run in 2027: the current first-tier cutoffs, the current kit at all five laboratories, and the Consortium’s own case and referral rates.

#### 5. Disposition file

Comma-separated, UTF-8, one row for each row of the referral file, in the same order, named dispositions_2026.csv.

| Column      | Content                                                                                                                           |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------|
| REFERRAL_ID | As supplied                                                                                                                       |
| PANEL       | As supplied                                                                                                                       |
| SCORE       | 0 to 1. Higher means more like a confirmed case of the panel’s target conditions. A referral that cannot be scored is left blank. |
| DISPOSITION | RETAIN or REPEAT                                                                                                                  |
| REASON      | Short text, 80 characters or fewer                                                                                                |

#### 6. Definitions

Confirmed case: an infant with a final follow-up status of C1. False-positive referral: a referral closed without a confirmed condition. Yield: the share of false-positive referrals given REPEAT. Positive predictive value: the share of RETAIN referrals that prove to be confirmed cases.

#### 7. Records

The classifier, its inputs and its operating points are held under change control. Any change of kit, cutoff or instrument method is notified to the laboratory running the second tier before it takes effect.

| Role                                    | Name              |
|-----------------------------------------|-------------------|
| Program Director                        | Glenda Reid       |
| Chair, Medical Advisory Committee       | Dr. Wanda Gilbert |
| Data Manager                            | Albert Yang       |
| Technical Supervisor, Denver Laboratory | Jean Morales      |

## NBS-QP-114\_cutoff\_history.pdf

[Open the file](inputs/NBS-QP-114_cutoff_history.pdf) · PDF, 3 KB

```
Great Basin Newborn Screening Consortium
First-Tier Cutoff History, Acylcarnitine Panels
Document NBS-QP-114, revision 9. Effective 1 January 2026. Reviewed by Jean Morales, Denver Laboratory.
1. Referral rule
A specimen is referred on a panel when every criterion listed for that panel is met. Concentrations are in µmol/L
whole blood as reported by the kit in use at the laboratory on the date of collection. One set of cutoffs applies at
all laboratories on the same kit.
2. DER kit (butyl-ester derivatized)
Panel
Criterion
In force
C3
C3 ≥ 5.9 and C3/C2 ≥ 0.18
1 Jan 2018 until conversion
C5DC
C5DC ≥ 0.18
1 Jan 2018 until conversion
C14:1
C14:1 ≥ 0.52
1 Jan 2018 until conversion
C5
C5 ≥ 0.65
1 Jan 2018 until conversion
3. NON kit (non-derivatized)
Panel
Criterion
In force
C3
C3 ≥ 4.6 and C3/C2 ≥ 0.15
1 Oct 2021 to 30 Jun 2024
C3
C3 ≥ 5.0 and C3/C2 ≥ 0.16
1 Jul 2024, current
C5DC
C5DC ≥ 0.25
1 Oct 2021 to 31 Dec 2024
C5DC
C5DC ≥ 0.27
1 Jan 2025, current
C14:1
C14:1 ≥ 0.56
1 Oct 2021 to 30 Jun 2024
C14:1
C14:1 ≥ 0.62
1 Jul 2024, current
C5
C5 ≥ 0.60
1 Oct 2021, current
4. Conversion from DER to NON
Laboratory
First day on NON
Phoenix
1 October 2021
Denver
1 July 2023
Reno
1 April 2024
Boise
1 January 2025
Albuquerque
1 January 2026
The DER kit was withdrawn from service at the Consortium on 31 December 2025. Cutoffs for the NON kit were
set on the first 30,000 specimens run at each laboratory.
```

## case\_exchange\_export.csv

[Open the file](inputs/case_exchange_export.csv) · CSV table, 37 KB

| CASE\_NO | SITE | YEAR | KIT | PANEL | DIAGNOSIS | GA\_WK | BW\_G | AGE\_HR | ALA | ARG | CIT | GLY | LEU | MET | ORN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CX-2003 | X06 | 2012 | DER | C3 | Cobalamin C disease | 34 | 1900 |   | 168.0 | 8.0 | 10.1 | 316.0 | 77.0 | 9.8 | 96.0 |
| CX-2005 | X07 | 2012 | DER | C3 | Propionic acidemia | 39 | 3465 | 101 | 322.0 | 5.3 | 16.1 | 732.0 | 159.0 | 22.6 | 121.0 |
| CX-2010 | X03 | 2012 | DER | C3 | Methylmalonic acidemia, mut |   |   |   | 244.0 | 6.4 | 11.4 | 576.0 | 114.0 | 23.5 | 86.0 |
| CX-2016 | X07 | 2012 | DER | C14:1 | VLCAD deficiency |   |   |   | 396.0 | 8.6 | 18.2 | 437.0 | 124.0 | 25.2 | 149.0 |
| CX-2017 | X07 | 2012 | DER | C14:1 | VLCAD deficiency, asymptomatic at diagnosis |   | 2440 |   | 332.0 | 8.5 | 13.2 | 450.0 | 114.0 | 20.4 | 84.0 |
| CX-2037 | X03 | 2012 | DER | C14:1 | VLCAD deficiency | 39 | 3470 | 29 | 298.0 | 4.6 | 9.8 | 331.0 | 98.0 | 19.1 | 86.0 |
| CX-2044 | X06 | 2012 | DER | C5 | Isovaleric acidemia |   |   | 27 | 173.0 | 9.3 | 11.0 | 446.0 | 78.0 | 16.8 | 69.0 |
| CX-2049 | X06 | 2012 | DER | C3 | Cobalamin C disease | 39 | 4205 |   | 130.0 | 6.0 | 16.8 | 363.0 | 88.0 | 8.9 | 67.0 |
| CX-2056 | X07 | 2012 | DER | C5DC | Glutaric acidemia type I |   |   | 35 | 245.0 | 8.4 | 18.7 | 471.0 | 105.0 | 25.7 | 88.0 |
| CX-2058 | X07 | 2012 | DER | C14:1 | VLCAD deficiency |   |   |   | 263.0 | 6.1 | 12.2 | 455.0 | 129.0 | 22.1 | 85.0 |
| CX-2060 | X02 | 2012 | DER | C14:1 | VLCAD deficiency |   |   |   | 182.0 |   | 10.6 |   | 111.0 | 12.1 |   |
| CX-2062 | X03 | 2012 | DER | C5DC | Glutaric acidemia type I, low excretor | 41 | 3730 | 29 | 255.0 | 6.3 | 10.0 | 504.0 | 120.0 | 23.3 | 96.0 |
| CX-2075 | X05 | 2013 | DER | C14:1 | VLCAD deficiency, asymptomatic at diagnosis |   |   |   | 308.0 | 11.2 | 26.1 | 725.0 | 98.0 | 34.7 | 126.0 |
| CX-2089 | X07 | 2013 | DER | C3 | Methylmalonic acidemia, mut | 41 | 3170 | 31 | 280.0 | 7.1 | 14.7 | 538.0 | 116.0 | 19.6 | 87.0 |
| CX-2098 | X02 | 2013 | DER | C5DC | Glutaric acidemia type I | 39 | 2755 | 23 | 214.0 |   | 10.5 |   | 116.0 | 16.8 |   |
| CX-2113 | X08 | 2013 | DER | C5DC | Glutaric acidemia type I |   |   |   | 352.0 | 8.2 | 23.8 | 448.0 | 147.0 | 32.0 | 146.0 |
| CX-2116 | X04 | 2013 | DER | C5DC | Glutaric acidemia type I | 40 | 2880 | 25 | 289.0 | 8.7 | 10.0 | 356.0 | 129.0 | 23.5 | 121.0 |
| CX-2120 | X03 | 2013 | DER | C3 | Cobalamin C disease |   |   | 33 | 320.0 | 10.2 | 16.5 | 539.0 | 115.0 | 9.1 | 120.0 |
| CX-2129 | X03 | 2013 | DER | C14:1 | VLCAD deficiency |   |   |   | 499.0 | 6.1 | 10.1 | 413.0 | 78.0 | 16.6 | 88.0 |
| CX-2134 | X01 | 2013 | DER | C3 | Propionic acidemia |   |   | 29 | 341.0 | 10.3 | 16.1 | 430.0 | 89.0 | 23.3 | 188.0 |
| CX-2146 | X08 | 2013 | DER | C5DC | Glutaric acidemia type I |   |   | 32 | 205.0 | 6.6 | 14.4 | 354.0 | 189.0 | 27.6 | 74.0 |
| CX-2149 | X08 | 2013 | DER | C3 | Cobalamin C disease |   |   | 27 | 318.0 | 5.5 | 12.5 | 390.0 | 127.0 | 5.7 | 84.0 |
| CX-2154 | X07 | 2013 | DER | C3 | Propionic acidemia | 29 | 1655 | 27 | 293.0 | 8.5 | 8.9 | 811.0 | 186.0 | 23.2 | 101.0 |
| CX-2168 | X04 | 2013 | DER | C3 | Propionic acidemia | 40 | 3300 | 31 | 298.0 | 5.2 | 10.2 | 576.0 | 115.0 | 23.1 | 78.0 |
| CX-2171 | X05 | 2013 | DER | C14:1 | VLCAD deficiency, asymptomatic at diagnosis | 40 | 2905 |   | 290.0 | 8.6 | 20.6 | 627.0 | 136.0 | 48.0 | 103.0 |
| CX-2173 | X07 | 2013 | DER | C14:1 | VLCAD deficiency |   |   | 35 | 219.0 | 5.3 | 12.2 | 277.0 | 85.0 | 19.3 | 66.0 |
| CX-2177 | X04 | 2013 | DER | C5DC | Glutaric acidemia type I |   |   |   | 275.0 | 7.7 | 15.1 | 880.0 | 125.0 | 27.2 | 119.0 |
| CX-2180 | X08 | 2014 | DER | C3 | Cobalamin C disease |   |   |   | 315.0 | 6.0 | 12.6 | 317.0 | 151.0 | 9.7 | 75.0 |
| CX-2181 | X07 | 2014 | DER | C5DC | Glutaric acidemia type I |   |   |   | 304.0 | 7.8 | 11.9 | 462.0 | 138.0 | 22.6 | 116.0 |
| CX-2184 | X02 | 2014 | DER | C5DC | Glutaric acidemia type I | 38 | 3675 | 24 | 366.0 |   | 12.6 |   | 104.0 | 16.5 |   |
| CX-2185 | X08 | 2014 | DER | C5DC | Glutaric acidemia type I |   |   | 38 | 268.0 | 6.4 | 22.3 | 329.0 | 127.0 | 16.4 | 108.0 |
| CX-2187 | X04 | 2014 | DER | C3 | Cobalamin C disease |   |   | 25 | 267.0 | 11.6 | 11.2 | 586.0 | 232.0 | 25.5 | 113.0 |
| CX-2197 | X02 | 2014 | DER | C5DC | Glutaric acidemia type I | 40 | 3315 | 31 | 262.0 |   | 12.4 |   | 160.0 | 15.6 |   |
| CX-2204 | X04 | 2014 | DER | C14:1 | VLCAD deficiency | 40 | 3870 |   | 273.0 | 9.3 | 13.5 | 505.0 | 118.0 | 25.3 | 88.0 |
| CX-2218 | X07 | 2014 | DER | C14:1 | VLCAD deficiency |   |   |   | 274.0 | 6.4 | 11.9 | 440.0 | 108.0 | 14.6 | 99.0 |
| CX-2221 | X04 | 2014 | DER | C5 | Isovaleric acidemia |   | 4450 |   | 255.0 | 8.3 | 11.3 | 552.0 | 129.0 | 22.4 | 127.0 |
| CX-2223 | X02 | 2014 | DER | C14:1 | VLCAD deficiency | 39 | 2835 |   | 196.0 |   | 13.0 |   | 155.0 | 24.9 |   |
| CX-2224 | X02 | 2014 | DER | C14:1 | VLCAD deficiency, asymptomatic at diagnosis | 40 | 3210 |   | 315.0 |   | 15.4 |   | 160.0 | 23.4 |   |
| CX-2229 | X02 | 2014 | DER | C14:1 | VLCAD deficiency |   |   |   | 341.0 |   | 11.8 |   | 107.0 | 17.9 |   |
| CX-2232 | X04 | 2015 | DER | C3 | Methylmalonic acidemia, mut |   |   |   | 290.0 | 8.7 | 13.0 | 493.0 | 149.0 | 25.8 | 89.0 |
| CX-2243 | X05 | 2015 | DER | C14:1 | VLCAD deficiency, asymptomatic at diagnosis | 39 | 3370 | 40 | 296.0 | 7.4 | 16.5 | 509.0 | 101.0 | 28.3 | 103.0 |
| CX-2254 | X04 | 2015 | DER | C5DC | Glutaric acidemia type I, low excretor | 39 | 3165 | 31 | 226.0 | 8.2 | 9.8 | 317.0 | 168.0 | 20.5 | 76.0 |
| CX-2269 | X04 | 2015 | DER | C5 | Isovaleric acidemia |   | 3060 |   | 237.0 | 7.1 | 13.2 | 305.0 | 122.0 | 18.2 | 111.0 |
| CX-2271 | X01 | 2015 | DER | C3 | Propionic acidemia |   |   | 31 | 228.0 | 6.7 | 10.7 | 250.0 | 85.0 | 20.9 | 134.0 |
| CX-2275 | X04 | 2015 | DER | C5DC | Glutaric acidemia type I, low excretor | 39 | 3700 | 61 | 375.0 | 5.2 | 13.1 | 446.0 | 145.0 | 27.8 | 88.0 |
| CX-2283 | X06 | 2015 | DER | C3 | Methylmalonic acidemia, mut | 38 | 2745 | 38 | 232.0 | 10.2 | 14.5 | 768.0 | 127.0 | 19.5 | 151.0 |
| CX-2289 | X07 | 2015 | DER | C5DC | Glutaric acidemia type I |   |   | 25 | 241.0 | 4.8 | 11.9 | 332.0 | 142.0 | 14.6 | 82.0 |
| CX-2306 | X01 | 2015 | DER | C5 | Isovaleric acidemia, c.932C&gt;T | 39 | 2985 |   | 220.0 | 8.2 | 18.2 | 431.0 | 121.0 | 24.4 | 258.0 |
| CX-2307 | X03 | 2015 | DER | C5DC | Glutaric acidemia type I | 40 | 3175 | 27 | 310.0 | 5.1 | 12.9 | 423.0 | 108.0 | 25.5 | 149.0 |
| CX-2329 | X04 | 2015 | DER | C3 | Methylmalonic acidemia, mut | 40 | 3005 |   | 361.0 | 7.9 | 13.0 | 543.0 | 101.0 | 26.4 | 121.0 |
| CX-2335 | X03 | 2015 | DER | C3 | Cobalamin C disease | 39 | 3350 | 27 | 361.0 | 8.7 | 12.1 | 497.0 | 137.0 | 19.9 | 124.0 |
| CX-2339 | X04 | 2015 | DER | C3 | Methylmalonic acidemia, mut | 40 | 3555 | 31 | 315.0 | 7.8 | 10.0 | 663.0 | 133.0 | 24.1 | 103.0 |
| CX-2342 | X03 | 2015 | DER | C3 | Propionic acidemia |   |   |   | 262.0 | 3.6 | 6.7 | 300.0 | 71.0 | 11.8 | 100.0 |
| CX-2346 | X02 | 2016 | DER | C14:1 | VLCAD deficiency |   |   |   | 279.0 |   | 10.3 |   | 136.0 | 17.4 |   |
| CX-2351 | X04 | 2016 | DER | C3 | Propionic acidemia |   |   |   | 316.0 | 7.7 | 13.1 | 549.0 | 147.0 | 33.3 | 101.0 |
| CX-2359 | X08 | 2016 | DER | C3 | Propionic acidemia | 34 | 2820 | 25 | 286.0 | 6.4 | 10.6 | 613.0 | 133.0 | 31.2 | 60.0 |
| CX-2364 | X06 | 2016 | DER | C3 | Cobalamin C disease |   |   |   | 338.0 | 12.6 | 22.9 | 515.0 | 123.0 | 18.6 | 131.0 |
| CX-2366 | X03 | 2016 | DER | C14:1 | VLCAD deficiency, asymptomatic at diagnosis |   |   |   | 261.0 | 4.7 | 11.3 | 460.0 | 96.0 | 18.3 | 99.0 |
| CX-2371 | X06 | 2017 | DER | C14:1 | VLCAD deficiency | 39 | 3670 | 21 | 142.0 | 9.2 | 15.0 | 273.0 | 78.0 | 15.1 | 55.0 |

… (85 more rows and more columns in the original file)

## followup\_status\_log.csv

[Open the file](inputs/followup_status_log.csv) · CSV table, 44 KB

| REFERRAL\_ID | STATUS\_DATE | STATUS | DX\_TEXT |
|---|---|---|---|
| GB18-0083 | 2018-01-07 | P0 |   |
| GB18-0107 | 2018-02-09 | P0 |   |
| GB18-0083 | 2018-02-10 | C1 | Glutaric acidemia type I, low excretor |
| GB18-0107 | 2018-02-28 | C1 | Isovaleric acidemia, c.932C&gt;T |
| GB18-0190 | 2018-03-10 | P0 |   |
| GB18-0191 | 2018-03-18 | P0 |   |
| GB18-0209 | 2018-03-27 | P0 |   |
| GB18-0260 | 2018-04-03 | P0 |   |
| GB18-0190 | 2018-04-06 | C1 | VLCAD deficiency |
| GB18-0209 | 2018-04-13 | C1 | Isovaleric acidemia |
| GB18-0260 | 2018-04-28 | C1 | Glutaric acidemia type I, low excretor |
| GB18-0191 | 2018-05-06 | C1 | Isovaleric acidemia |
| GB18-0274 | 2018-05-15 | P0 |   |
| GB18-0274 | 2018-05-30 | C1 | VLCAD deficiency |
| GB18-0306 | 2018-05-31 | P0 |   |
| GB18-0306 | 2018-06-15 | C1 | Propionic acidemia |
| GB18-0377 | 2018-08-07 | P0 |   |
| GB18-0377 | 2018-11-02 | C1 | VLCAD deficiency, asymptomatic at diagnosis |
| GB19-0045 | 2019-01-12 | P0 |   |
| GB19-0057 | 2019-02-10 | P0 |   |
| GB19-0045 | 2019-02-12 | C1 | Methylmalonic acidemia, mut |
| GB19-0061 | 2019-02-22 | P0 |   |
| GB19-0057 | 2019-03-02 | C1 | Glutaric acidemia type I |
| GB19-0061 | 2019-03-04 | C1 | VLCAD deficiency, asymptomatic at diagnosis |
| GB19-0065 | 2019-03-09 | P0 |   |
| GB19-0065 | 2019-04-04 | C1 | Cobalamin C disease |
| GB19-0092 | 2019-06-08 | P0 |   |
| GB19-0092 | 2019-07-05 | C1 | VLCAD deficiency, asymptomatic at diagnosis |
| GB19-0156 | 2019-07-09 | P0 |   |
| GB19-0252 | 2019-07-23 | P0 |   |
| GB19-0156 | 2019-08-15 | C1 | Cobalamin C disease |
| GB19-0270 | 2019-08-19 | P0 |   |
| GB19-0252 | 2019-08-20 | C1 | Propionic acidemia |
| GB19-0293 | 2019-09-02 | P0 |   |
| GB19-0293 | 2019-09-30 | C1 | Isovaleric acidemia |
| GB19-0298 | 2019-10-14 | P0 |   |
| GB19-0298 | 2019-10-30 | C1 | Isovaleric acidemia, c.932C&gt;T |
| GB19-0328 | 2019-11-02 | P0 |   |
| GB19-0331 | 2019-11-04 | P0 |   |
| GB19-0270 | 2019-11-14 | C1 | Methylmalonic acidemia, mut |
| GB19-0381 | 2019-11-23 | P0 |   |
| GB19-0331 | 2019-12-17 | C1 | Cobalamin C disease |
| GB19-0328 | 2019-12-18 | C1 | Methylmalonic acidemia, mut |
| GB19-0402 | 2019-12-24 | P0 |   |
| GB19-0381 | 2019-12-25 | C1 | VLCAD deficiency |
| GB19-0402 | 2020-01-08 | C1 | Cobalamin C disease |
| GB20-0019 | 2020-01-19 | P0 |   |
| GB20-0043 | 2020-02-06 | P0 |   |
| GB20-0019 | 2020-02-16 | C1 | VLCAD deficiency, asymptomatic at diagnosis |
| GB20-0043 | 2020-03-03 | C1 | VLCAD deficiency, asymptomatic at diagnosis |
| GB20-0054 | 2020-04-05 | P0 |   |
| GB20-0232 | 2020-05-04 | P0 |   |
| GB20-0054 | 2020-05-13 | C1 | Cobalamin C disease |
| GB20-0232 | 2020-05-21 | C1 | Glutaric acidemia type I |
| GB20-0267 | 2020-07-06 | P0 |   |
| GB20-0267 | 2020-08-10 | C1 | Glutaric acidemia type I |
| GB20-0270 | 2020-09-05 | P0 |   |
| GB20-0346 | 2020-10-03 | P0 |   |
| GB20-0270 | 2020-10-15 | C1 | Glutaric acidemia type I |

… (1,493 more rows in the original file)

## kit\_bridging\_denver\_2023.xlsx

[Open the file](inputs/kit_bridging_denver_2023.xlsx) · Excel workbook, 78 KB

**Sheet: Summary**

| Denver Laboratory: kit comparison, DER (current) vs NON (replacement) |   |   |   |   |   |
|---|---|---|---|---|---|
| Study DEN-MC-23-04. Run 8 to 19 May 2023. Analyst: Jean Morales |   |   |   |   |   |
| Specimens P001 to P136: residual routine newborn spots, each punched twice. E1 to E4: enriched whole-blood pools at four levels, six replicates each. |   |   |   |   |   |
| Difference = (NON - DER) / DER, averaged over all 160 pairs. All concentrations µmol/L whole blood. |   |   |   |   |   |
| Analyte | n | Mean DER | Mean NON | Mean difference, % | Pearson r |
| ALA | 160 | 258.31 | 295.099 | 14.556 | 0.958 |
| ARG | 160 | 7.931 | 13.693 | 73.255 | 0.948 |
| CIT | 160 | 24.599 | 12.71 | -47.536 | 0.996 |
| GLY | 160 | 407.149 | 751.929 | 84.821 | 0.956 |
| LEU | 160 | 152.411 | 161.666 | 6.702 | 0.997 |
| MET | 160 | 34.233 | 30.954 | -9.672 | 0.998 |
| ORN | 160 | 102.494 | 77.366 | -24.554 | 0.955 |
| PHE | 160 | 80.273 | 55.16 | -31.731 | 0.996 |
| PRO | 160 | 170.46 | 157.939 | -7.265 | 0.957 |
| TYR | 160 | 145.027 | 198.555 | 35.687 | 0.997 |
| VAL | 160 | 155.888 | 190.39 | 22.843 | 0.992 |
| C0 | 160 | 33.538 | 37.885 | 12.988 | 0.993 |
| C2 | 160 | 25.503 | 27.17 | 6.254 | 0.993 |
| C3 | 160 | 2.698 | 2.349 | -12.498 | 0.996 |
| C3DC | 160 | 0.069 | 0.202 | 206.373 | 0.905 |
| C4 | 160 | 0.474 | 0.683 | 41.386 | 0.997 |
| C4DC | 160 | 0.245 | 0.568 | 132.854 | 0.975 |
| C5 | 160 | 0.509 | 0.475 | -8.177 | 0.996 |
| C5:1 | 160 | 0.013 | 0.009 | -30.316 | 0.98 |
| C5DC | 160 | 0.161 | 0.233 | 128.495 | 0.996 |
| C6 | 160 | 0.178 | 0.219 | 25.876 | 0.999 |
| C8 | 160 | 0.545 | 0.595 | 9.121 | 0.998 |
| C8:1 | 160 | 0.096 | 0.072 | -24.984 | 0.986 |
| C10 | 160 | 0.223 | 0.225 | 0.47 | 0.999 |
| C10:1 | 160 | 0.059 | 0.056 | -4.747 | 0.983 |
| C10:2 | 160 | 0.016 | 0.022 | 38.872 | 0.983 |
| C12 | 160 | 0.1 | 0.105 | 5.078 | 0.987 |
| C12:1 | 160 | 0.071 | 0.126 | 78.116 | 0.982 |
| C14 | 160 | 0.388 | 0.294 | -24.192 | 0.998 |
| C14:1 | 160 | 0.275 | 0.309 | 13.846 | 0.998 |
| C14:2 | 160 | 0.022 | 0.026 | 19.706 | 0.979 |
| C14OH | 160 | 0.013 | 0.01 | -25.61 | 0.967 |
| C16 | 160 | 3.581 | 3.377 | -5.858 | 0.992 |
| C16:1 | 160 | 0.198 | 0.287 | 44.747 | 0.986 |
| C16OH | 160 | 0.019 | 0.023 | 20.144 | 0.987 |
| C16:1OH | 160 | 0.042 | 0.04 | -5.163 | 0.967 |
| C18 | 160 | 1.065 | 1.223 | 14.562 | 0.996 |
| C18:1 | 160 | 1.125 | 0.888 | -20.835 | 0.978 |
| C18:2 | 160 | 0.17 | 0.185 | 8.675 | 0.984 |
| C18OH | 160 | 0.013 | 0.011 | -19.44 | 0.983 |
| C18:1OH | 160 | 0.018 | 0.02 | 7.063 | 0.975 |
| Conclusion: NON accepted for service. Cutoffs to be set on local population data. |   |   |   |   |   |

**Sheet: DER**

| SAMPLE\_ID | TYPE | ALA | ARG | CIT | GLY | LEU | MET | ORN | PHE | PRO | TYR | VAL | C0 | C2 | C3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P001 | Patient | 331.3 | 11.08 | 18.89 | 714.8 | 164.7 | 35.39 | 140.5 | 62.4 | 203.6 | 159.2 | 98.4 | 30 | 31.64 | 3.23 |
| P002 | Patient | 232.3 | 8.64 | 13.69 | 480.8 | 162 | 32.74 | 119.6 | 67.7 | 191.9 | 98.7 | 142.3 | 87.13 | 72.67 | 3.86 |
| P003 | Patient | 246.3 | 6.89 | 12.11 | 359.3 | 134.3 | 24.83 | 89.9 | 40 | 156.6 | 86.6 | 126.7 | 28.81 | 27.42 | 0.9 |
| P004 | Patient | 304.2 | 5.56 | 12.04 | 350.4 | 109.4 | 21.3 | 87.6 | 42.5 | 146.9 | 68.5 | 96.7 | 28.1 | 23.37 | 1.02 |
| P005 | Patient | 339 | 8.19 | 12.37 | 404 | 105.3 | 19.87 | 93.6 | 60.9 | 151.5 | 91.9 | 83.1 | 30.44 | 26.23 | 2.63 |
| P006 | Patient | 359.8 | 8.86 | 19.07 | 568.5 | 168.3 | 31.45 | 129.4 | 69.9 | 209.1 | 138.6 | 163 | 24.15 | 22.81 | 1.13 |
| P007 | Patient | 226.4 | 7.8 | 13.5 | 364.8 | 129.3 | 26.82 | 100.6 | 66.9 | 292.7 | 113.9 | 137.9 | 27.1 | 21.43 | 1.36 |
| P008 | Patient | 292.1 | 7.46 | 10.81 | 397.8 | 99.5 | 21.57 | 98 | 46.8 | 198.1 | 185 | 99.1 | 35.91 | 29.1 | 2.09 |
| P009 | Patient | 309.6 | 8.58 | 16.52 | 463.2 | 92 | 21.83 | 124.8 | 59.7 | 154.2 | 103.3 | 110.3 | 30.55 | 31.07 | 1.74 |
| P010 | Patient | 355.9 | 8.92 | 12.21 | 460.8 | 111.6 | 50.5 | 149.1 | 68.8 | 255.1 | 74.7 | 132.3 | 40.22 | 22.03 | 1.72 |
| P011 | Patient | 345.6 | 7.18 | 17.65 | 418 | 116.5 | 24.51 | 89.2 | 48.1 | 198.2 | 93 | 136.5 | 38.93 | 21.66 | 1.52 |
| P012 | Patient | 272.6 | 6.56 | 11.47 | 260.7 | 80 | 17.16 | 76.5 | 38.2 | 120.9 | 70.9 | 123.6 | 34.62 | 21.25 | 1.2 |
| P013 | Patient | 194.8 | 7.93 | 17.49 | 429.3 | 138.6 | 34.19 | 104.8 | 57.8 | 234.5 | 107.1 | 185.4 | 23.73 | 17.1 | 1.29 |
| P014 | Patient | 290.4 | 6.89 | 10.15 | 393.5 | 97.6 | 20.78 | 69.7 | 51.6 | 140.8 | 83.4 | 136.4 | 27.64 | 28.18 | 2.23 |
| P015 | Patient | 229.6 | 7.07 | 9.85 | 449 | 97.4 | 21.29 | 101.4 | 46.6 | 150.7 | 95.6 | 97.1 | 14.18 | 16.8 | 2.21 |
| P016 | Patient | 284.4 | 5.42 | 9.97 | 298.5 | 122.7 | 25.57 | 81.1 | 36.6 | 137.2 | 72.5 | 106.1 | 49.7 | 25.1 | 2.01 |
| P017 | Patient | 201.6 | 6.5 | 12.82 | 379 | 95.1 | 20.24 | 110 | 38.8 | 120.2 | 83.6 | 107.7 | 21.68 | 23.5 | 1.32 |
| P018 | Patient | 333.8 | 9.79 | 14.91 | 469.1 | 113.5 | 26.9 | 129.5 | 61.3 | 195.1 | 86.2 | 95 | 27.38 | 20.66 | 1.67 |
| P019 | Patient | 204.1 | 8.89 | 12.78 | 477.5 | 107.6 | 29.31 | 106.4 | 52.9 | 163.5 | 102.7 | 113.6 | 29.31 | 21.87 | 0.92 |
| P020 | Patient | 226.9 | 12.08 | 11.73 | 538.6 | 156.3 | 32.62 | 102 | 52.5 | 257.9 | 75.4 | 156.5 | 38.61 | 19.89 | 2.22 |
| P021 | Patient | 267.1 | 5.89 | 9.38 | 355.6 | 105.1 | 25.98 | 84.4 | 44.6 | 153.6 | 96.5 | 107.5 | 26.13 | 22.87 | 1.01 |
| P022 | Patient | 229.4 | 8.32 | 12.08 | 317.6 | 121.5 | 24.1 | 83.5 | 39.2 | 131.1 | 87.3 | 107.5 | 23.01 | 15.83 | 2.06 |
| P023 | Patient | 295.4 | 9.77 | 12.59 | 431.2 | 113.8 | 21.94 | 96.4 | 47.8 | 197.8 | 74.2 | 138.8 | 32.24 | 25.11 | 2.02 |
| P024 | Patient | 316 | 8.96 | 14.51 | 459 | 104.2 | 27 | 116.1 | 52.9 | 176.7 | 69.5 | 144.6 | 26.39 | 32.86 | 1.93 |
| P025 | Patient | 300 | 7.26 | 10.73 | 419.1 | 107.9 | 21.74 | 90.6 | 41.4 | 169.7 | 85.3 | 114.9 | 45.66 | 35.61 | 1.77 |
| P026 | Patient | 250.2 | 8.84 | 11.43 | 357.3 | 131.5 | 21.79 | 95.6 | 35.5 | 129.7 | 86.2 | 130.4 | 27.32 | 20.03 | 1.12 |
| P027 | Patient | 263.8 | 8.24 | 14.8 | 467.6 | 159.3 | 25.37 | 129.2 | 51.3 | 222.3 | 135.7 | 146.4 | 23.4 | 23.16 | 1.56 |
| P028 | Patient | 286.4 | 9.05 | 18.89 | 462.9 | 125.4 | 30.23 | 95.3 | 53.1 | 270.1 | 95.6 | 139.8 | 25 | 28.06 | 1.56 |
| P029 | Patient | 291.4 | 8.74 | 11.56 | 378 | 115.7 | 31.63 | 80.4 | 59.3 | 148.8 | 110.7 | 109.1 | 38.32 | 24.92 | 2.69 |
| P030 | Patient | 241.1 | 5.88 | 7.15 | 264.3 | 84.7 | 19.87 | 76.8 | 35.8 | 132.6 | 99 | 92.4 | 29.53 | 19.84 | 0.77 |
| P031 | Patient | 192.8 | 9.12 | 11.67 | 359.8 | 91.4 | 22.23 | 67.4 | 31.9 | 89.4 | 90.8 | 137.3 | 14.57 | 17.07 | 0.94 |
| P032 | Patient | 260 | 10.54 | 9.79 | 448.8 | 151.6 | 27.48 | 113.2 | 45.3 | 208.4 | 82.3 | 134.7 | 69.4 | 63.86 | 4.36 |
| P033 | Patient | 343.6 | 11.87 | 17.47 | 573.5 | 117.4 | 21.22 | 118.3 | 71.5 | 199.5 | 131.8 | 161.7 | 30.14 | 23.12 | 0.91 |
| P034 | Patient | 234.7 | 8.74 | 12.83 | 341.8 | 121.4 | 21.24 | 80.1 | 52.1 | 132.1 | 73.5 | 125.6 | 15.74 | 31.24 | 1.96 |
| P035 | Patient | 314.2 | 11.81 | 12.45 | 579.3 | 229.4 | 39.44 | 105.9 | 82.4 | 254.1 | 170.8 | 189.3 | 72.07 | 48.01 | 2.78 |
| P036 | Patient | 271.5 | 7.74 | 14.58 | 376.4 | 121.8 | 24.68 | 114.2 | 47.4 | 144.9 | 78.6 | 155.6 | 26.32 | 18.69 | 1.75 |
| P037 | Patient | 337.1 | 7.97 | 13.51 | 318.2 | 86.8 | 19.31 | 87.6 | 44.3 | 210.2 | 100.5 | 131.5 | 16.36 | 15.05 | 0.97 |
| P038 | Patient | 194.7 | 6.84 | 11.89 | 333.8 | 107.3 | 18.95 | 64.6 | 44.6 | 158.1 | 88 | 121.6 | 28.72 | 47.77 | 2.13 |
| P039 | Patient | 181.8 | 5.91 | 10.85 | 340 | 101.3 | 25.42 | 100.2 | 32.9 | 129 | 75.5 | 84 | 24.19 | 19.33 | 1.36 |
| P040 | Patient | 353.9 | 11.04 | 14.1 | 476 | 138.5 | 29.25 | 100.7 | 52 | 230.6 | 127.7 | 142.2 | 35.18 | 26.08 | 2.31 |
| P041 | Patient | 302.2 | 7.61 | 25.11 | 374.7 | 153.8 | 21.07 | 84.8 | 65.6 | 179.2 | 114.8 | 124.1 | 28.17 | 14.26 | 1.17 |
| P042 | Patient | 258.9 | 9.46 | 12.48 | 377.4 | 150.1 | 25.42 | 105.7 | 51.2 | 150.9 | 102 | 112.3 | 38.79 | 26.32 | 1.59 |
| P043 | Patient | 233.8 | 7.42 | 14.65 | 387.8 | 101 | 28.27 | 72.4 | 41.2 | 124.1 | 93.2 | 123.6 | 39.52 | 27.61 | 1.9 |
| P044 | Patient | 260.8 | 5.46 | 12.72 | 438.9 | 131.4 | 27.11 | 105.7 | 44 | 172.8 | 102.8 | 126.6 | 17.24 | 17.65 | 1.6 |
| P045 | Patient | 232.6 | 8.05 | 19.56 | 595.6 | 114.5 | 31.97 | 120.6 | 49.2 | 240.2 | 94.1 | 135.9 | 26.32 | 17.77 | 1.45 |
| P046 | Patient | 232.4 | 6.66 | 13.11 | 271.3 | 115.8 | 29.83 | 87.8 | 42 | 150.6 | 81.8 | 95.9 | 24.23 | 21.42 | 1.25 |
| P047 | Patient | 216.1 | 4.58 | 12.39 | 280.8 | 113.3 | 22.48 | 100.2 | 39.4 | 107.3 | 77.1 | 72 | 28.8 | 31.29 | 1.02 |
| P048 | Patient | 247.2 | 9.21 | 19.83 | 432.7 | 166.8 | 26.58 | 137.5 | 52.2 | 184.5 | 123.5 | 160.6 | 31.65 | 24 | 1.89 |
| P049 | Patient | 190.2 | 6.97 | 9.12 | 440.1 | 97.4 | 26.8 | 85.2 | 52.4 | 129 | 89.6 | 128.3 | 19.46 | 15.36 | 1.12 |
| P050 | Patient | 244 | 10.64 | 12.91 | 431.2 | 100.6 | 44.01 | 148 | 77.3 | 170.1 | 105.4 | 133.8 | 29.95 | 20.93 | 2.3 |
| P051 | Patient | 259.1 | 6.51 | 9.77 | 458.8 | 108.5 | 26.7 | 98 | 58.3 | 132.9 | 105 | 131.3 | 33.37 | 20.25 | 1.26 |
| P052 | Patient | 214.4 | 6.55 | 21.98 | 650.4 | 131.4 | 27.88 | 104.4 | 60 | 222.9 | 140.8 | 153.5 | 36.66 | 17.81 | 1.42 |
| P053 | Patient | 334.4 | 7.16 | 13.39 | 378.4 | 118 | 38.72 | 124.4 | 60.7 | 157.2 | 130.9 | 150.9 | 35.21 | 12.5 | 0.9 |
| P054 | Patient | 211.7 | 7.43 | 17.64 | 266.4 | 91.1 | 16.62 | 66.9 | 47.2 | 128.5 | 57.8 | 138.5 | 17.05 | 11.04 | 0.92 |
| P055 | Patient | 203.7 | 9.41 | 10.21 | 308 | 85.1 | 23.91 | 92 | 47.4 | 155.3 | 77.5 | 121 | 26.03 | 16.71 | 1.67 |
| P056 | Patient | 355.9 | 7.11 | 13.92 | 306.9 | 132.5 | 22.65 | 94.5 | 61.7 | 210.4 | 81 | 141.4 | 52.78 | 28.83 | 4.6 |
| P057 | Patient | 251.6 | 8.1 | 13.87 | 423.9 | 95.7 | 28.26 | 105.2 | 42.6 | 144.5 | 97.9 | 117.9 | 19.72 | 29.4 | 1.28 |
| P058 | Patient | 277.2 | 9.11 | 12.5 | 328.2 | 107.8 | 19.2 | 98.9 | 40.8 | 157.8 | 75.7 | 130.8 | 38.65 | 18.36 | 1.24 |
| P059 | Patient | 161.8 | 6.92 | 9.11 | 443.4 | 85.1 | 17.77 | 64.8 | 46.7 | 95.3 | 64.4 | 85.5 | 29.81 | 31.1 | 2.25 |

… (101 more rows and more columns in the original file)

**Sheet: NON**

| SAMPLE\_ID | TYPE | ALA | ARG | CIT | GLY | LEU | MET | ORN | PHE | PRO | TYR | VAL | C0 | C2 | C3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P001 | Patient | 394.8 | 17.96 | 10.28 | 1388.1 | 169.2 | 31.22 | 107.1 | 44.3 | 180.5 | 198.2 | 123.4 | 29.6 | 32.88 | 2.69 |
| P002 | Patient | 262.3 | 15.71 | 7.75 | 802.8 | 160.2 | 28.79 | 88.7 | 48.5 | 187.4 | 140.1 | 169.2 | 101.35 | 76.65 | 3.29 |
| P003 | Patient | 265.6 | 12.39 | 6.81 | 696.8 | 143.8 | 22.94 | 77.4 | 25 | 144.8 | 112.1 | 146.7 | 33.05 | 30.54 | 0.77 |
| P004 | Patient | 338.2 | 10.89 | 6.33 | 654.9 | 114.5 | 18.92 | 65.6 | 29.5 | 134.3 | 99.9 | 117.9 | 30.07 | 24.87 | 0.8 |
| P005 | Patient | 385.8 | 15.34 | 6.46 | 650.2 | 106.8 | 17.16 | 74 | 40.1 | 137.6 | 119.6 | 90.4 | 32.57 | 26.42 | 2.21 |
| P006 | Patient | 400.8 | 15.06 | 10.64 | 1166.5 | 175.4 | 26.61 | 98.2 | 46.6 | 199.2 | 183.7 | 215.9 | 27.44 | 23.06 | 1.08 |
| P007 | Patient | 250.6 | 12.28 | 7.46 | 722.4 | 135.3 | 24.21 | 85.9 | 41.8 | 257.7 | 163.8 | 162 | 28.96 | 23.9 | 1.16 |
| P008 | Patient | 314.4 | 13.55 | 6.79 | 688.5 | 100.6 | 19.05 | 67.5 | 34.3 | 178.6 | 246 | 115.9 | 40.41 | 28.29 | 1.78 |
| P009 | Patient | 348.4 | 16.03 | 8.09 | 859.1 | 106.9 | 20.99 | 85.6 | 42.6 | 127.6 | 145.1 | 139.7 | 34.29 | 32.45 | 1.53 |
| P010 | Patient | 391.8 | 14.46 | 7.26 | 853.7 | 131.6 | 47.36 | 105.4 | 46.5 | 259.5 | 105.7 | 148.4 | 46.25 | 22.8 | 1.42 |
| P011 | Patient | 401.1 | 12.1 | 8.54 | 775.6 | 113.9 | 22.14 | 62.9 | 31.3 | 193.6 | 132.5 | 174.2 | 39.69 | 22.68 | 1.5 |
| P012 | Patient | 300 | 11.64 | 5.7 | 456.7 | 90.9 | 15.47 | 59.4 | 27.9 | 105.8 | 99.9 | 140.8 | 36.71 | 24.08 | 1.06 |
| P013 | Patient | 241.5 | 14.01 | 9.04 | 822.8 | 149.4 | 30.4 | 72.3 | 41.5 | 189 | 141 | 233.2 | 27.91 | 15.54 | 1.08 |
| P014 | Patient | 321.6 | 13.01 | 5.57 | 652.6 | 123.1 | 17.54 | 46.7 | 34.7 | 128.1 | 124.6 | 164.5 | 27.68 | 30.93 | 1.89 |
| P015 | Patient | 260.4 | 12.19 | 5.68 | 785.4 | 106.9 | 17.67 | 73.7 | 30.6 | 135 | 146.9 | 120.1 | 15.86 | 17.65 | 1.95 |
| P016 | Patient | 322.6 | 9.17 | 5.52 | 578.5 | 142.6 | 23.36 | 59 | 24.7 | 134.2 | 86.3 | 135.7 | 64.23 | 25.83 | 1.65 |
| P017 | Patient | 225.8 | 12.29 | 7 | 705.6 | 99.1 | 19.78 | 78.5 | 24.5 | 118.2 | 116.3 | 127.4 | 26.67 | 24.03 | 1.18 |
| P018 | Patient | 388.1 | 15.45 | 7.69 | 857.2 | 120.7 | 24.77 | 98.9 | 39.7 | 176.6 | 112.2 | 123.9 | 33.23 | 23.68 | 1.48 |
| P019 | Patient | 248.1 | 16.45 | 6.8 | 862.9 | 113.3 | 24.51 | 78.8 | 36.6 | 141.5 | 134.3 | 144.6 | 32.54 | 21.31 | 0.78 |
| P020 | Patient | 258.8 | 19.91 | 6.48 | 983.5 | 167.8 | 27.69 | 73.5 | 32.1 | 244.2 | 110.3 | 200.2 | 39.13 | 21.73 | 1.89 |
| P021 | Patient | 293 | 9.72 | 5.29 | 695.3 | 106.2 | 22.13 | 67.1 | 29.6 | 136.7 | 128.5 | 139.5 | 27.74 | 25.55 | 0.86 |
| P022 | Patient | 288.3 | 13.65 | 6.48 | 650.7 | 120.3 | 20.92 | 58.9 | 25.4 | 116.9 | 113.4 | 131.9 | 29.36 | 16.75 | 1.88 |
| P023 | Patient | 310.2 | 16.38 | 6.46 | 785.6 | 123.8 | 22.32 | 72.8 | 31.2 | 185.6 | 106.7 | 184.8 | 35.3 | 26.94 | 1.96 |
| P024 | Patient | 346.3 | 15.14 | 7.35 | 918.3 | 106 | 25.85 | 85 | 36.3 | 184.6 | 95.8 | 165.4 | 25.35 | 33.27 | 1.63 |
| P025 | Patient | 306.1 | 13.34 | 5.77 | 825.7 | 120.2 | 20.8 | 65.2 | 28.3 | 157.7 | 119.9 | 141.4 | 45.55 | 38.71 | 1.56 |
| P026 | Patient | 294.8 | 15.47 | 5.88 | 713.7 | 149.2 | 20.42 | 66.5 | 24.3 | 123.7 | 118.2 | 153.1 | 33.72 | 23.16 | 0.94 |
| P027 | Patient | 297.9 | 13.08 | 7.59 | 818.5 | 167 | 23.38 | 99.8 | 36.4 | 238.9 | 158.7 | 185.6 | 29.45 | 23.28 | 1.23 |
| P028 | Patient | 304.5 | 15.06 | 9.68 | 791.4 | 128.3 | 28.68 | 79.2 | 36.4 | 243.4 | 137.6 | 168.7 | 29.19 | 29.7 | 1.33 |
| P029 | Patient | 357.4 | 14.39 | 5.84 | 702.2 | 131.8 | 31.63 | 60.2 | 36.7 | 136.4 | 155.3 | 154 | 41.45 | 26.26 | 2.14 |
| P030 | Patient | 273.9 | 10.8 | 3.8 | 455.6 | 96.3 | 16.49 | 55.5 | 24.2 | 119.4 | 131 | 104.3 | 33.14 | 19.39 | 0.66 |
| P031 | Patient | 221.4 | 13.86 | 5.85 | 649.7 | 92.7 | 20.69 | 50.5 | 21 | 75.7 | 111.7 | 185.2 | 17.29 | 18.12 | 0.77 |
| P032 | Patient | 298.3 | 17.86 | 5.06 | 914.6 | 159.6 | 24.19 | 73.6 | 31.1 | 191.8 | 122.2 | 183.1 | 84.92 | 72.13 | 3.98 |
| P033 | Patient | 397.6 | 20.45 | 8.72 | 1057.9 | 126 | 20.22 | 90.7 | 50.8 | 170.1 | 175.5 | 210.5 | 32.84 | 22.7 | 0.84 |
| P034 | Patient | 251.1 | 13.65 | 6.25 | 648.1 | 128.7 | 18.7 | 54.3 | 34.1 | 120.8 | 99.9 | 145.5 | 20.01 | 33.4 | 1.58 |
| P035 | Patient | 363.6 | 22.33 | 7.02 | 1132.8 | 238.8 | 34.14 | 82.6 | 55.3 | 217.7 | 232.4 | 224.1 | 82 | 50.45 | 2.88 |
| P036 | Patient | 303.8 | 13.01 | 6.67 | 743 | 141.4 | 23.51 | 93.3 | 31.1 | 136.7 | 112.7 | 194 | 31.06 | 20.87 | 1.54 |
| P037 | Patient | 380.1 | 12.38 | 7.27 | 568.8 | 90.2 | 19.86 | 61.9 | 28.6 | 197.6 | 125.6 | 164.5 | 20.68 | 15.64 | 0.87 |
| P038 | Patient | 236.8 | 12.48 | 5.74 | 695.6 | 118.8 | 16.3 | 53.5 | 32.5 | 139.8 | 105 | 160.9 | 30.68 | 53.78 | 1.96 |
| P039 | Patient | 174.4 | 10.55 | 5.75 | 574.7 | 95.5 | 21.16 | 71.7 | 23.6 | 106.9 | 100.8 | 96.6 | 23.82 | 19.08 | 1.25 |
| P040 | Patient | 386.4 | 19.21 | 7.22 | 923 | 146.3 | 28.46 | 72.1 | 36 | 231.5 | 173 | 162.8 | 39.83 | 26.67 | 1.76 |
| P041 | Patient | 343.1 | 12.76 | 11.45 | 697.7 | 159.4 | 18.71 | 61.6 | 46.5 | 147.2 | 148.8 | 157.2 | 28.7 | 16.36 | 0.99 |
| P042 | Patient | 306.5 | 16.36 | 6.67 | 643.4 | 161.8 | 23.57 | 73.7 | 36.8 | 131.8 | 140.3 | 143.8 | 47.8 | 25.5 | 1.4 |
| P043 | Patient | 249.3 | 14.22 | 7.44 | 681.7 | 107.3 | 25.88 | 55 | 28 | 115.6 | 128.4 | 135.4 | 44.34 | 27.8 | 1.63 |
| P044 | Patient | 271.8 | 9.45 | 7.06 | 742.9 | 123.3 | 26.43 | 81.1 | 32 | 143.7 | 144.3 | 143.7 | 20.39 | 18.35 | 1.33 |
| P045 | Patient | 277.4 | 14.82 | 9.64 | 967.3 | 121.1 | 29.63 | 94.8 | 34.7 | 243.3 | 124.9 | 153.3 | 28.23 | 18.17 | 1.18 |
| P046 | Patient | 276.5 | 11.97 | 7.07 | 531 | 124.6 | 27.65 | 70.8 | 31.2 | 149.8 | 112.8 | 109.2 | 27.82 | 24.9 | 1.14 |
| P047 | Patient | 232.9 | 8.33 | 5.64 | 568.9 | 126 | 20.96 | 77.6 | 29 | 115.3 | 100.7 | 87.5 | 32.47 | 37.3 | 0.88 |
| P048 | Patient | 283.8 | 15.97 | 9.32 | 809.5 | 172.1 | 22.18 | 103.6 | 40.4 | 156.6 | 160.3 | 186 | 37.99 | 23.13 | 2 |
| P049 | Patient | 224.8 | 13.12 | 5.4 | 786.8 | 106.9 | 23.1 | 65.1 | 32.6 | 108.3 | 122 | 146.9 | 23.62 | 18.18 | 0.91 |
| P050 | Patient | 282.9 | 17.36 | 6.99 | 853.2 | 108.5 | 36.5 | 105.7 | 52.8 | 163.1 | 140 | 160.6 | 32.42 | 20.98 | 2.16 |
| P051 | Patient | 316.8 | 11.53 | 5.42 | 855.4 | 121.6 | 24.7 | 74.3 | 38.6 | 134.4 | 140.1 | 150.4 | 34.44 | 21.39 | 1.19 |
| P052 | Patient | 268.4 | 10.5 | 11.42 | 1230 | 134.9 | 28.89 | 75.6 | 37.4 | 187.4 | 194.1 | 174.2 | 37.22 | 19.92 | 1.25 |
| P053 | Patient | 362.4 | 12.2 | 7.09 | 667.2 | 134.7 | 36.48 | 92.1 | 40.9 | 147.4 | 185 | 197.7 | 38.74 | 14.18 | 0.85 |
| P054 | Patient | 240.8 | 13.31 | 9.46 | 537.9 | 97.9 | 15.19 | 48.6 | 30.5 | 116.3 | 81.2 | 176.3 | 18.87 | 11.71 | 0.8 |
| P055 | Patient | 218.2 | 18.2 | 5.06 | 581.9 | 98.8 | 23.55 | 69.1 | 31 | 143.2 | 100.4 | 138.2 | 27.95 | 18.02 | 1.43 |
| P056 | Patient | 425.2 | 12.82 | 7.45 | 530.5 | 154.4 | 17.99 | 69.8 | 38.8 | 203.6 | 105.2 | 153.4 | 63.19 | 33.27 | 3.72 |
| P057 | Patient | 285.6 | 14.38 | 7.08 | 717.3 | 100.7 | 26.38 | 78.3 | 26.8 | 124.5 | 129.2 | 132.6 | 23.1 | 33.33 | 1.26 |
| P058 | Patient | 339.9 | 13.15 | 6.6 | 585.5 | 116 | 15.65 | 76.2 | 28.4 | 131.2 | 94.9 | 153.2 | 39.25 | 18.7 | 1.12 |
| P059 | Patient | 192.2 | 11.12 | 4.96 | 885.2 | 104.9 | 15.91 | 48.5 | 31.5 | 88.3 | 82 | 106.2 | 32.38 | 29.46 | 1.98 |

… (101 more rows and more columns in the original file)

## population\_medians.csv

[Open the file](inputs/population_medians.csv) · CSV table, 82 KB

| LAB | PERIOD | KIT | N\_SPECIMENS | ALA | ARG | CIT | GLY | LEU | MET | ORN | PHE | PRO | TYR | VAL | C0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABQ | 2018Q1 | DER | 6234 | 258.2 | 7.993 | 12.82 | 403.3 | 136.5 | 20.14 | 87.95 | 49.26 | 156.5 | 83.84 | 110.6 | 21.54 |
| ABQ | 2018Q2 | DER | 6467 | 259.9 | 8.113 | 12.64 | 400.4 | 136.0 | 20.18 | 86.22 | 49.28 | 155.8 | 83.56 | 108.7 | 21.83 |
| ABQ | 2018Q3 | DER | 6906 | 266.1 | 8.124 | 12.67 | 399.2 | 133.7 | 19.99 | 86.61 | 49.2 | 157.6 | 84.09 | 109.0 | 21.68 |
| ABQ | 2018Q4 | DER | 6712 | 270.0 | 8.186 | 12.69 | 407.2 | 134.0 | 20.09 | 85.6 | 49.2 | 164.5 | 84.35 | 109.0 | 21.54 |
| ABQ | 2019Q1 | DER | 6768 | 265.3 | 8.069 | 12.47 | 408.1 | 131.8 | 20.05 | 85.44 | 48.19 | 163.1 | 84.6 | 107.8 | 21.29 |
| ABQ | 2019Q2 | DER | 6199 | 262.5 | 8.035 | 12.12 | 402.7 | 130.5 | 20.21 | 86.64 | 48.13 | 160.4 | 85.9 | 107.6 | 21.49 |
| ABQ | 2019Q3 | DER | 6432 | 266.1 | 8.024 | 12.03 | 400.3 | 127.6 | 19.88 | 84.24 | 49.51 | 163.9 | 85.92 | 108.6 | 21.58 |
| ABQ | 2019Q4 | DER | 6680 | 261.8 | 7.909 | 12.24 | 398.7 | 125.9 | 20.12 | 85.45 | 49.23 | 163.4 | 86.25 | 109.4 | 21.64 |
| ABQ | 2020Q1 | DER | 6666 | 257.2 | 7.778 | 12.44 | 393.7 | 128.0 | 19.77 | 84.84 | 49.89 | 163.7 | 86.68 | 110.6 | 21.38 |
| ABQ | 2020Q2 | DER | 6551 | 259.9 | 7.831 | 12.33 | 389.5 | 127.5 | 19.69 | 84.71 | 48.68 | 164.3 | 86.63 | 109.5 | 21.0 |
| ABQ | 2020Q3 | DER | 6391 | 262.1 | 7.842 | 12.55 | 395.0 | 129.8 | 19.53 | 85.32 | 48.7 | 162.8 | 88.3 | 110.5 | 21.43 |
| ABQ | 2020Q4 | DER | 6361 | 267.7 | 7.821 | 12.27 | 396.0 | 132.6 | 19.08 | 85.92 | 48.54 | 164.6 | 87.28 | 110.2 | 21.12 |
| ABQ | 2021Q1 | DER | 6744 | 264.6 | 7.955 | 12.28 | 399.5 | 132.2 | 19.2 | 85.72 | 49.08 | 166.6 | 88.07 | 109.2 | 21.17 |
| ABQ | 2021Q2 | DER | 6513 | 267.0 | 8.048 | 12.11 | 404.0 | 128.9 | 19.18 | 85.55 | 48.54 | 162.8 | 85.5 | 109.2 | 20.98 |
| ABQ | 2021Q3 | DER | 6591 | 263.6 | 7.843 | 12.34 | 407.6 | 130.3 | 19.2 | 84.51 | 47.13 | 161.1 | 83.7 | 109.4 | 21.03 |
| ABQ | 2021Q4 | DER | 6501 | 263.3 | 7.889 | 12.15 | 405.9 | 129.8 | 19.1 | 86.1 | 46.57 | 160.7 | 83.51 | 108.6 | 21.13 |
| ABQ | 2022Q1 | DER | 6394 | 264.5 | 7.903 | 12.11 | 394.1 | 128.8 | 19.16 | 84.9 | 46.66 | 164.2 | 82.44 | 107.7 | 21.1 |
| ABQ | 2022Q2 | DER | 6753 | 266.2 | 8.021 | 11.86 | 387.7 | 129.5 | 19.34 | 83.68 | 47.53 | 165.0 | 80.6 | 108.8 | 21.06 |
| ABQ | 2022Q3 | DER | 6425 | 264.2 | 7.918 | 11.93 | 391.2 | 126.6 | 19.12 | 84.59 | 47.03 | 165.8 | 79.8 | 108.9 | 21.07 |
| ABQ | 2022Q4 | DER | 6551 | 263.9 | 7.758 | 11.64 | 396.5 | 129.1 | 19.06 | 84.4 | 47.62 | 163.2 | 79.91 | 107.7 | 20.66 |
| ABQ | 2023Q1 | DER | 6512 | 263.6 | 7.549 | 11.58 | 402.0 | 131.3 | 18.75 | 84.61 | 46.63 | 164.3 | 80.87 | 108.4 | 20.53 |
| ABQ | 2023Q2 | DER | 6627 | 259.2 | 7.628 | 11.61 | 409.0 | 133.6 | 18.76 | 85.13 | 47.38 | 163.0 | 81.19 | 108.6 | 20.45 |
| ABQ | 2023Q3 | DER | 6541 | 260.2 | 7.737 | 11.58 | 413.2 | 132.8 | 18.7 | 85.32 | 47.47 | 164.9 | 81.77 | 109.9 | 20.76 |
| ABQ | 2023Q4 | DER | 6639 | 265.8 | 7.653 | 11.62 | 401.2 | 131.6 | 19.08 | 84.79 | 47.37 | 163.1 | 83.06 | 111.7 | 20.86 |
| ABQ | 2024Q1 | DER | 6422 | 265.6 | 7.752 | 11.59 | 397.1 | 133.5 | 18.92 | 83.94 | 48.98 | 163.1 | 83.39 | 113.1 | 20.46 |
| ABQ | 2024Q2 | DER | 6811 | 267.9 | 7.702 | 11.62 | 395.8 | 135.2 | 19.23 | 84.22 | 49.55 | 167.3 | 81.68 | 112.6 | 20.64 |
| ABQ | 2024Q3 | DER | 6569 | 274.4 | 7.68 | 11.65 | 390.8 | 132.4 | 19.04 | 84.78 | 48.8 | 168.7 | 82.97 | 113.6 | 20.83 |
| ABQ | 2024Q4 | DER | 6214 | 271.4 | 7.601 | 11.59 | 393.4 | 130.9 | 18.76 | 84.72 | 48.81 | 166.3 | 82.77 | 113.9 | 20.9 |
| ABQ | 2025Q1 | DER | 6537 | 271.4 | 7.335 | 11.68 | 385.7 | 130.8 | 18.86 | 83.73 | 48.46 | 164.4 | 82.27 | 113.5 | 20.52 |
| ABQ | 2025Q2 | DER | 6225 | 276.3 | 7.429 | 11.84 | 382.3 | 129.6 | 18.72 | 83.27 | 48.68 | 164.8 | 82.3 | 112.7 | 20.09 |
| ABQ | 2025Q3 | DER | 6699 | 274.2 | 7.467 | 11.76 | 380.2 | 127.9 | 18.59 | 80.6 | 47.03 | 164.3 | 83.28 | 112.6 | 19.95 |
| ABQ | 2025Q4 | DER | 6396 | 276.6 | 7.525 | 11.8 | 380.9 | 126.0 | 18.69 | 83.47 | 48.05 | 161.8 | 83.87 | 111.3 | 19.92 |
| ABQ | 2026Q1 | NON | 6169 | 323.9 | 13.01 | 6.108 | 695.9 | 134.1 | 16.95 | 61.89 | 31.88 | 149.0 | 112.7 | 137.6 | 22.45 |
| ABQ | 2026Q2 | NON | 6733 | 327.2 | 12.97 | 6.242 | 708.0 | 135.0 | 16.59 | 61.35 | 32.07 | 150.0 | 113.1 | 139.6 | 22.6 |
| ABQ | 2026Q3 | NON | 6174 | 319.9 | 12.96 | 6.328 | 704.8 | 135.5 | 17.21 | 62.2 | 32.33 | 149.5 | 115.0 | 140.5 | 22.82 |
| ABQ | 2026Q4 | NON | 2150 | 321.0 | 13.03 | 6.371 | 716.5 | 134.1 | 16.83 | 62.15 | 32.51 | 149.3 | 116.4 | 140.4 | 23.29 |
| BOI | 2018Q1 | DER | 7238 | 281.2 | 7.692 | 12.68 | 378.4 | 135.9 | 24.42 | 100.6 | 51.34 | 156.7 | 94.03 | 108.7 | 21.61 |
| BOI | 2018Q2 | DER | 7230 | 279.1 | 7.636 | 12.46 | 386.9 | 136.4 | 25.09 | 100.2 | 51.6 | 157.4 | 93.38 | 108.2 | 21.88 |
| BOI | 2018Q3 | DER | 7240 | 284.4 | 7.686 | 12.61 | 396.7 | 136.6 | 25.25 | 99.77 | 51.83 | 156.6 | 96.52 | 110.0 | 22.15 |
| BOI | 2018Q4 | DER | 7474 | 281.9 | 7.641 | 12.55 | 393.8 | 137.6 | 25.24 | 96.79 | 50.77 | 154.3 | 96.63 | 110.2 | 21.9 |
| BOI | 2019Q1 | DER | 7186 | 283.8 | 7.628 | 12.54 | 396.8 | 137.4 | 25.18 | 96.01 | 51.53 | 156.6 | 96.69 | 113.0 | 21.76 |
| BOI | 2019Q2 | DER | 7408 | 281.1 | 7.87 | 12.62 | 396.2 | 137.3 | 24.9 | 96.11 | 52.08 | 159.6 | 97.19 | 110.0 | 21.45 |
| BOI | 2019Q3 | DER | 7387 | 286.0 | 7.854 | 12.65 | 396.2 | 135.4 | 24.9 | 95.16 | 51.5 | 158.5 | 95.87 | 112.0 | 21.22 |
| BOI | 2019Q4 | DER | 7491 | 286.9 | 7.813 | 12.87 | 396.2 | 135.3 | 25.03 | 97.04 | 51.2 | 159.5 | 97.25 | 113.6 | 21.0 |
| BOI | 2020Q1 | DER | 7739 | 286.0 | 7.794 | 12.68 | 410.6 | 137.2 | 25.45 | 98.93 | 51.39 | 159.0 | 98.37 | 113.2 | 20.54 |
| BOI | 2020Q2 | DER | 7455 | 288.4 | 7.742 | 12.55 | 414.7 | 138.8 | 25.24 | 97.81 | 51.01 | 158.0 | 99.9 | 113.7 | 20.8 |
| BOI | 2020Q3 | DER | 7795 | 293.7 | 7.823 | 12.71 | 418.3 | 135.6 | 25.47 | 97.06 | 51.4 | 158.6 | 100.3 | 112.3 | 21.2 |
| BOI | 2020Q4 | DER | 7336 | 293.7 | 7.796 | 12.47 | 423.4 | 135.9 | 25.12 | 95.95 | 50.9 | 157.4 | 101.4 | 112.9 | 21.38 |
| BOI | 2021Q1 | DER | 7798 | 292.7 | 7.856 | 12.44 | 426.2 | 135.5 | 25.38 | 96.52 | 50.98 | 155.6 | 100.8 | 113.0 | 21.35 |
| BOI | 2021Q2 | DER | 7576 | 299.0 | 7.806 | 12.38 | 418.0 | 133.8 | 24.97 | 96.03 | 51.22 | 154.6 | 99.99 | 114.9 | 21.36 |
| BOI | 2021Q3 | DER | 7584 | 300.7 | 7.825 | 12.2 | 414.5 | 133.8 | 25.42 | 95.97 | 51.33 | 151.0 | 99.11 | 114.9 | 21.38 |
| BOI | 2021Q4 | DER | 7267 | 304.0 | 7.678 | 12.46 | 411.5 | 130.8 | 24.48 | 97.13 | 52.29 | 154.6 | 99.6 | 114.4 | 21.47 |
| BOI | 2022Q1 | DER | 7243 | 303.7 | 7.715 | 12.5 | 406.8 | 129.1 | 24.64 | 97.5 | 52.37 | 151.8 | 100.2 | 113.3 | 21.64 |
| BOI | 2022Q2 | DER | 7115 | 301.6 | 7.934 | 12.28 | 406.2 | 129.5 | 24.08 | 99.47 | 53.18 | 150.7 | 99.16 | 113.8 | 21.42 |
| BOI | 2022Q3 | DER | 7512 | 300.9 | 7.882 | 11.9 | 396.1 | 128.0 | 24.78 | 100.7 | 52.69 | 153.7 | 97.77 | 114.5 | 21.4 |
| BOI | 2022Q4 | DER | 7618 | 302.0 | 7.962 | 11.8 | 396.5 | 127.5 | 24.73 | 100.1 | 52.38 | 151.5 | 95.17 | 113.7 | 21.15 |
| BOI | 2023Q1 | DER | 7631 | 302.9 | 7.825 | 11.73 | 400.8 | 129.4 | 24.97 | 100.6 | 52.17 | 149.0 | 94.82 | 112.3 | 21.62 |
| BOI | 2023Q2 | DER | 7551 | 302.1 | 7.899 | 11.85 | 403.3 | 130.9 | 24.79 | 101.8 | 52.18 | 149.5 | 93.91 | 112.6 | 22.02 |
| BOI | 2023Q3 | DER | 7616 | 304.0 | 7.882 | 11.86 | 403.6 | 127.0 | 24.91 | 102.1 | 53.29 | 148.8 | 96.53 | 113.1 | 22.15 |

… (215 more rows and more columns in the original file)

## referrals\_2018\_2025.csv

[Open the file](inputs/referrals_2018_2025.csv) · CSV table, 329 KB

| REFERRAL\_ID | INFANT\_ID | PANEL | SPECIMEN\_NO | LAB | KIT | COLLECT\_DATE | SEX | GA\_WK | BW\_G | AGE\_HR | NICU\_TPN | TRANSFUSED | ALA | ARG | CIT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GB18-0083 | N7392829 | C5DC | 1 | PHX | DER | 2018-01-02 | F | 30 | 1650 | 35 | Y | N | 272.4 | 10.34 | 10.39 |
| GB18-0083 | N7392829 | C5DC | 2 | PHX | DER | 2018-01-15 | F | 30 | 1650 | 335 | Y | N | 220.7 | 5.09 | 10.94 |
| GB18-0107 | N7228969 | C5 | 1 | RNO | DER | 2018-02-05 | M | 39 | 2575 | 25 | N | N | 334.2 | 9.37 | 15.19 |
| GB18-0107 | N7228969 | C5 | 2 | RNO | DER | 2018-02-19 | M | 39 | 2575 | 336 | N | N | 293.6 | 7.16 | 14.37 |
| GB18-0190 | N4414001 | C14:1 | 1 | DEN | DER | 2018-03-05 | M | 35 | 3075 | 22 | N | N | 252.6 | 8.55 | 12.48 |
| GB18-0190 | N4414001 | C14:1 | 2 | DEN | DER | 2018-03-18 | M | 35 | 3075 | 316 | N | N | 220.0 | 7.21 | 12.84 |
| GB18-0191 | N2313335 | C5 | 1 | DEN | DER | 2018-03-15 | M | 40 | 3295 | 31 | N | N | 216.2 | 7.05 | 10.78 |
| GB18-0191 | N2313335 | C5 | 2 | DEN | DER | 2018-03-27 | M | 40 | 3295 | 289 | N | N | 280.6 | 8.36 | 13.12 |
| GB18-0209 | N9166763 | C5 | 1 | PHX | DER | 2018-03-24 | F | 41 | 3290 | 24 | N | N | 313.0 | 5.33 | 11.92 |
| GB18-0260 | N4246214 | C5DC | 1 | RNO | DER | 2018-03-30 | M | 37 | 3110 | 38 | N | N | 237.8 | 7.59 | 12.83 |
| GB18-0260 | N4246214 | C5DC | 2 | RNO | DER | 2018-04-08 | M | 37 | 3110 | 226 | N | N | 367.3 | 6.62 | 11.47 |
| GB18-0274 | N6751294 | C14:1 | 1 | DEN | DER | 2018-05-11 | M | 39 | 3040 | 25 | N | N | 223.8 | 7.26 | 10.8 |
| GB18-0306 | N5314194 | C3 | 1 | DEN | DER | 2018-05-25 | F | 39 | 3145 | 28 | N | N | 313.8 | 5.33 | 12.31 |
| GB18-0377 | N6159996 | C14:1 | 1 | PHX | DER | 2018-08-04 | F | 38 | 2525 | 21 | N | N | 234.8 | 6.44 | 14.23 |
| GB19-0045 | N5207250 | C3 | 1 | PHX | DER | 2019-01-08 | F | 39 | 3645 | 26 | N | N | 305.0 | 10.53 | 15.6 |
| GB19-0045 | N5207250 | C3 | 2 | PHX | DER | 2019-01-22 | F | 39 | 3645 | 337 | N | N | 273.2 | 7.32 | 14.41 |
| GB19-0057 | N1842949 | C5DC | 1 | DEN | DER | 2019-02-04 | M | 32 | 1605 | 24 | Y | Y | 161.4 | 5.65 | 9.17 |
| GB19-0061 | N1456459 | C14:1 | 1 | ABQ | DER | 2019-02-18 | M | 38 | 4335 | 34 | N | N | 246.7 | 11.21 | 14.78 |
| GB19-0061 | N1456459 | C14:1 | 2 | ABQ | DER | 2019-02-28 | M | 38 | 4335 | 258 | N | N | 310.0 | 7.47 | 17.04 |
| GB19-0065 | N9811765 | C3 | 1 | DEN | DER | 2019-03-03 | F | 40 | 3345 | 31 | N | N | 255.8 | 6.93 | 10.65 |
| GB19-0065 | N9811765 | C3 | 2 | DEN | DER | 2019-03-12 | F | 40 | 3345 | 224 | N | N | 240.6 | 6.89 | 11.36 |
| GB19-0092 | N0933458 | C14:1 | 1 | PHX | DER | 2019-06-05 | F | 38 | 3200 | 22 | N | N | 202.5 | 8.23 | 8.48 |
| GB19-0092 | N0933458 | C14:1 | 2 | PHX | DER | 2019-06-17 | F |   | 3200 | 297 | N | N | 309.9 | 6.37 | 11.92 |
| GB19-0156 | N9360786 | C3 | 1 | RNO | DER | 2019-07-03 | F | 40 | 3195 | 29 | N | N | 295.5 | 8.64 | 13.46 |
| GB19-0252 | N4834858 | C3 | 1 | PHX | DER | 2019-07-18 | F | 40 | 3660 | 29 | N | N | 274.7 | 8.29 | 14.4 |
| GB19-0252 | N4834858 | C3 | 2 | PHX | DER | 2019-07-31 | F | 40 | 3660 | 333 | N | N | 200.0 | 7.28 | 15.34 |
| GB19-0270 | N6635995 | C3 | 1 | DEN | DER | 2019-08-14 | M | 34 | 2440 | 25 | Y | N | 233.2 | 9.06 | 12.28 |
| GB19-0270 | N6635995 | C3 | 2 | DEN | DER | 2019-08-23 | M | 34 | 2440 | 219 | Y | N | 227.0 | 5.97 | 13.32 |
| GB19-0293 | N0686184 | C5 | 1 | BOI | DER | 2019-08-28 | M | 39 | 2765 | 27 | N | N | 309.3 | 10.79 | 10.58 |
| GB19-0293 | N0686184 | C5 | 2 | BOI | DER | 2019-09-07 | M | 39 | 2765 | 258 | N | N | 218.0 | 6.03 | 16.18 |
| GB19-0298 | N8715362 | C5 | 1 | PHX | DER | 2019-10-11 | F | 39 | 3665 | 29 | N | N | 319.9 | 7.02 | 17.25 |
| GB19-0298 | N8715362 | C5 | 2 | PHX | DER | 2019-10-20 | F | 39 | 3665 | 240 | N | N | 251.8 | 8.71 | 14.93 |
| GB19-0328 | N7773274 | C3 | 1 | RNO | DER | 2019-10-30 | M | 40 | 3365 | 23 | N | N | 275.6 | 8.77 | 10.8 |
| GB19-0331 | N1892504 | C3 | 1 | PHX | DER | 2019-10-31 | M | 39 | 2590 | 21 | N | N | 212.1 | 5.19 | 10.57 |
| GB19-0331 | N1892504 | C3 | 2 | PHX | DER | 2019-11-11 | M | 39 | 2590 | 283 | N | N | 287.7 | 8.76 | 14.42 |
| GB19-0381 | N5505591 | C14:1 | 1 | DEN | DER | 2019-11-19 | M | 39 | 3170 | 27 | N | N | 263.0 | 7.22 | 12.21 |
| GB19-0402 | N5453113 | C3 | 1 | DEN | DER | 2019-12-20 | M | 40 | 3850 | 27 | N | N | 215.2 | 5.3 | 13.77 |
| GB19-0402 | N5453113 | C3 | 2 | DEN | DER | 2019-12-30 | M | 40 | 3850 | 247 | N | N | 220.7 | 6.46 | 14.88 |
| GB20-0019 | N9683389 | C14:1 | 1 | PHX | DER | 2020-01-14 | F | 40 | 3055 | 18 | N | N | 216.4 | 5.01 | 9.34 |
| GB20-0043 | N9497231 | C14:1 | 1 | PHX | DER | 2020-02-02 | M | 37 | 3635 | 23 | N | N | 247.4 | 10.21 | 15.1 |
| GB20-0054 | N6883852 | C3 | 1 | RNO | DER | 2020-03-30 | M | 38 | 3450 | 33 | N | N | 267.5 | 5.96 | 12.02 |
| GB20-0232 | N8748242 | C5DC | 1 | DEN | DER | 2020-04-29 | F | 40 | 3535 | 29 | N | N | 274.2 | 6.76 | 12.54 |
| GB20-0232 | N8748242 | C5DC | 2 | DEN | DER | 2020-05-11 | F | 40 | 3535 | 298 | N | N | 267.1 | 6.79 | 10.41 |
| GB20-0267 | N5167771 | C5DC | 1 | PHX | DER | 2020-07-03 | M | 41 | 3555 | 24 | N | N | 355.7 | 5.61 | 11.94 |
| GB20-0267 | N5167771 | C5DC | 2 | PHX | DER | 2020-07-16 | M | 41 | 3555 | 329 | N | N | 268.3 | 7.27 | 14.24 |
| GB20-0270 | N5723597 | C5DC | 1 | ABQ | DER | 2020-09-01 | F | 38 | 2875 | 33 | N | N | 266.2 | 9.55 | 17.87 |
| GB20-0270 | N5723597 | C5DC | 2 | ABQ | DER | 2020-09-10 | F | 38 | 2875 | 239 | N | N | 294.9 | 7.96 | 14.24 |
| GB20-0346 | N3827021 | C3 | 1 | PHX | DER | 2020-09-27 | M | 39 | 3275 | 22 | N | N | 307.0 | 6.51 | 13.15 |
| GB20-0395 | N9396232 | C14:1 | 1 | PHX | DER | 2020-10-24 | M | 39 | 3985 | 21 | N | N | 366.9 | 5.94 | 16.16 |
| GB20-0395 | N9396232 | C14:1 | 2 | PHX | DER | 2020-11-06 | M | 39 | 3985 | 335 | N | N | 209.2 | 4.18 | 9.59 |
| GB21-0073 | N3324766 | C14:1 | 1 | RNO | DER | 2021-02-10 | M | 39 | 3365 | 22 | N | N | 299.1 | 6.31 | 8.61 |
| GB21-0073 | N3324766 | C14:1 | 2 | RNO | DER | 2021-02-23 | M | 39 | 3365 | 331 | N | N | 262.3 | 7.2 | 15.73 |
| GB21-0122 | N0002621 | C14:1 | 1 | PHX | DER | 2021-05-20 | M | 38 | 2835 | 26 | N | N | 194.6 | 4.88 | 10.66 |
| GB21-0144 | N9249786 | C3 | 1 | ABQ | DER | 2021-05-30 | F | 38 | 3950 | 22 | N | N | 340.1 | 10.54 | 14.73 |
| GB21-0144 | N9249786 | C3 | 2 | ABQ | DER | 2021-06-10 | F | 38 | 3950 | 266 | N | N | 363.8 | 9.32 | 19.02 |
| GB21-0200 | N2431261 | C14:1 | 1 | PHX | DER | 2021-06-20 | M | 38 | 2960 | 23 | N | N | 248.9 | 6.05 | 12.75 |
| GB21-0200 | N2431261 | C14:1 | 2 | PHX | DER | 2021-06-29 | M | 38 | 2960 | 239 | N | N | 231.9 | 11.2 | 15.43 |
| GB21-0262 | N9432636 | C14:1 | 1 | BOI | DER | 2021-06-22 | M | 38 | 3200 | 18 | N | N | 266.9 | 8.34 | 13.63 |
| GB21-0289 | N4151014 | C3 | 1 | DEN | DER | 2021-06-26 | F | 40 | 3865 | 29 | N | N | 188.8 | 6.45 | 11.57 |

… (1,067 more rows and more columns in the original file)

## referrals\_2026.csv

[Open the file](inputs/referrals_2026.csv) · CSV table, 108 KB

| REFERRAL\_ID | INFANT\_ID | PANEL | SPECIMEN\_NO | LAB | KIT | COLLECT\_DATE | SEX | GA\_WK | BW\_G | AGE\_HR | NICU\_TPN | TRANSFUSED | ALA | ARG | CIT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GB26-0001 | N2424170 | C3 | 1 | BOI | NON | 2026-01-01 | F | 39 | 3400 | 30 | N | N | 225.4 | 12.83 | 6.21 |
| GB26-0002 | N0641008 | C5DC | 1 | RNO | NON | 2026-01-02 | M | 41 | 3575 | 24 | N | N | 262.1 | 8.23 | 7.79 |
| GB26-0003 | N4353361 | C3 | 1 | PHX | NON | 2026-01-03 | F | 31 | 1905 | 29 | Y | N | 260.8 | 14.92 | 5.4 |
| GB26-0004 | N8466660 | C14:1 | 1 | PHX | NON | 2026-01-03 | F | 40 | 2930 | 20 | N | N | 364.2 | 11.69 | 6.24 |
| GB26-0005 | N7350944 | C3 | 1 | PHX | NON | 2026-01-05 | F | 32 | 1980 | 82 | Y | N | 181.9 | 19.16 | 6.24 |
| GB26-0006 | N8971670 | C3 | 1 | PHX | NON | 2026-01-05 | F | 31 | 2025 | 24 | Y | N | 367.6 | 18.13 | 9.05 |
| GB26-0007 | N9470937 | C3 | 1 | ABQ | NON | 2026-01-05 | F | 33 | 2280 | 83 | Y | N | 294.4 | 14.79 | 4.73 |
| GB26-0008 | N3664759 | C5DC | 1 | ABQ | NON | 2026-01-06 | F | 40 | 3385 | 29 | N | N | 346.2 | 18.87 | 7.91 |
| GB26-0009 | N3900241 | C5DC | 1 | RNO | NON | 2026-01-07 | M | 40 | 3195 | 32 | N | N | 384.2 | 12.6 | 8.07 |
| GB26-0010 | N7065839 | C3 | 1 | RNO | NON | 2026-01-07 | M | 34 | 3010 | 27 | Y | N | 327.9 | 20.07 | 7.17 |
| GB26-0011 | N8701220 | C5DC | 1 | RNO | NON | 2026-01-08 | F | 40 | 3765 | 29 | N | N | 338.6 | 11.79 | 7.05 |
| GB26-0012 | N0292238 | C3 | 1 | RNO | NON | 2026-01-09 | M | 33 | 2310 | 33 | Y | N | 237.8 | 15.81 | 5.3 |
| GB26-0013 | N2783688 | C14:1 | 1 | PHX | NON | 2026-01-09 | M | 41 | 3190 | 25 | N | N | 410.8 | 15.03 | 7.14 |
| GB26-0014 | N7096603 | C3 | 1 | PHX | NON | 2026-01-11 | M | 40 | 3900 | 38 | Y | N | 324.2 | 18.36 | 6.27 |
| GB26-0015 | N4625488 | C3 | 1 | PHX | NON | 2026-01-12 | F | 30 | 1830 | 79 | Y | N | 385.6 | 20.54 | 5.73 |
| GB26-0016 | N7837976 | C5 | 1 | PHX | NON | 2026-01-13 | F | 39 | 3180 | 27 | N | N | 439.8 | 17.15 | 5.58 |
| GB26-0017 | N3615478 | C3 | 1 | RNO | NON | 2026-01-15 | M | 32 | 1800 | 23 | Y | N | 301.7 | 18.47 | 7.27 |
| GB26-0018 | N3725208 | C3 | 1 | PHX | NON | 2026-01-15 | F | 32 | 1820 | 22 | Y | N | 302.5 | 17.09 | 5.13 |
| GB26-0019 | N4371785 | C14:1 | 1 | RNO | NON | 2026-01-15 | M | 41 | 3465 | 27 | N | N | 376.3 | 12.13 | 9.34 |
| GB26-0020 | N6791094 | C14:1 | 1 | PHX | NON | 2026-01-17 | F | 39 | 3300 | 30 | N | N | 287.3 | 17.92 | 10.07 |
| GB26-0021 | N5581813 | C3 | 1 | PHX | NON | 2026-01-18 | F | 26 | 1130 | 26 | Y | N | 330.2 | 21.23 | 4.72 |
| GB26-0022 | N8032359 | C3 | 1 | DEN | NON | 2026-01-20 | M | 28 | 1290 | 25 | Y | N | 324.9 | 18.35 | 6.04 |
| GB26-0023 | N3564028 | C3 | 1 | DEN | NON | 2026-01-21 | M | 37 | 2350 | 34 | N | N | 233.1 | 11.76 | 5.35 |
| GB26-0024 | N4581601 | C5 | 1 | RNO | NON | 2026-01-21 | F | 41 | 3760 | 28 | N | N | 406.2 | 16.38 | 10.34 |
| GB26-0025 | N2871462 | C5DC | 1 | DEN | NON | 2026-01-22 | M | 39 | 2445 | 25 | N | N | 244.7 | 12.13 | 8.91 |
| GB26-0026 | N9264448 | C3 | 1 | RNO | NON | 2026-01-22 | F | 31 | 1760 | 71 | Y | N | 265.2 | 16.35 | 7.56 |
| GB26-0027 | N7404928 | C3 | 1 | RNO | NON | 2026-01-23 | F | 30 | 1470 | 39 | Y | N | 435.2 | 21.59 | 4.86 |
| GB26-0028 | N3536248 | C3 | 1 | PHX | NON | 2026-01-25 | M | 33 | 2245 | 27 | Y | N | 435.5 | 29.65 | 8.64 |
| GB26-0029 | N4336225 | C3 | 1 | PHX | NON | 2026-01-25 | F | 28 | 1165 | 27 | Y | N | 311.4 | 14.04 | 3.61 |
| GB26-0030 | N7634033 | C3 | 1 | RNO | NON | 2026-01-25 | F | 33 | 2660 | 132 | Y | N | 349.9 | 21.96 | 6.58 |
| GB26-0031 | N1839634 | C3 | 1 | PHX | NON | 2026-01-26 | M | 40 | 3570 | 26 | N | N | 373.5 | 13.12 | 6.92 |
| GB26-0032 | N3924356 | C14:1 | 1 | PHX | NON | 2026-01-26 | M | 39 | 3525 | 24 | N | N | 237.0 | 10.35 | 6.33 |
| GB26-0033 | N3807991 | C3 | 1 | PHX | NON | 2026-01-27 | F | 34 | 2200 | 38 | Y | N | 316.2 | 13.54 | 6.14 |
| GB26-0034 | N6786989 | C14:1 | 1 | PHX | NON | 2026-01-27 | M | 40 | 3905 | 30 | N | N | 366.0 | 8.23 | 8.17 |
| GB26-0035 | N7475548 | C14:1 | 1 | PHX | NON | 2026-01-27 | F | 34 | 2290 | 19 | N | N | 387.2 | 12.89 | 9.83 |
| GB26-0036 | N3977272 | C3 | 1 | DEN | NON | 2026-01-29 | F | 39 | 2370 | 25 | N | N | 513.2 | 17.06 | 7.08 |
| GB26-0037 | N8889114 | C3 | 1 | PHX | NON | 2026-01-30 | M | 34 | 1660 | 31 | Y | N | 323.3 | 16.83 | 7.01 |
| GB26-0038 | N6233805 | C14:1 | 1 | DEN | NON | 2026-01-31 | F | 39 | 3045 | 26 | N | N | 249.1 | 11.89 | 6.11 |
| GB26-0039 | N6400434 | C14:1 | 1 | ABQ | NON | 2026-01-31 | F | 42 | 3620 | 25 | N | N | 354.9 | 11.13 | 6.38 |
| GB26-0040 | N8553729 | C3 | 1 | PHX | NON | 2026-01-31 | M | 33 | 2180 | 29 | Y | N | 403.9 | 20.47 | 7.22 |
| GB26-0041 | N9085597 | C5 | 1 | DEN | NON | 2026-01-31 | M | 37 | 2765 | 31 | N | N | 336.0 | 25.67 | 12.29 |
| GB26-0042 | N1726560 | C5DC | 1 | PHX | NON | 2026-02-01 | M | 39 | 2705 | 33 | N | N | 237.2 | 8.29 | 5.29 |
| GB26-0043 | N3533270 | C5DC | 1 | RNO | NON | 2026-02-01 | M | 30 | 1660 | 20 | Y | N | 296.4 | 21.04 | 9.18 |
| GB26-0044 | N4627538 | C3 | 1 | ABQ | NON | 2026-02-01 | M | 33 | 1845 | 36 | Y | N | 196.4 | 15.85 | 5.44 |
| GB26-0045 | N8900887 | C5DC | 1 | DEN | NON | 2026-02-01 | F | 39 | 3290 | 99 | N | N | 294.9 | 16.25 | 9.21 |
| GB26-0046 | N9253124 | C3 | 1 | RNO | NON | 2026-02-01 | F | 39 | 4035 | 20 | Y | N | 269.0 | 18.33 | 8.34 |
| GB26-0047 | N8659775 | C3 | 1 | RNO | NON | 2026-02-02 | M | 33 | 2375 | 28 | Y | N | 384.7 | 25.34 | 7.86 |
| GB26-0048 | N5191214 | C5 | 1 | BOI | NON | 2026-02-03 | M | 39 | 3170 | 32 | N | N | 330.7 | 13.77 | 4.6 |
| GB26-0049 | N3094104 | C3 | 1 | PHX | NON | 2026-02-04 | F | 32 | 1980 | 31 | Y | N | 179.8 | 15.41 | 5.49 |
| GB26-0050 | N4789490 | C3 | 1 | PHX | NON | 2026-02-04 | M | 30 | 1950 | 29 | Y | N | 338.7 | 15.94 | 5.74 |
| GB26-0051 | N8432771 | C14:1 | 1 | RNO | NON | 2026-02-04 | M | 39 | 3360 | 27 | N | N | 180.3 | 8.71 | 4.9 |
| GB26-0052 | N9253261 | C3 | 1 | PHX | NON | 2026-02-05 | M | 32 | 2075 | 25 | Y | N | 524.6 | 27.88 | 10.85 |
| GB26-0053 | N3261198 | C14:1 | 1 | RNO | NON | 2026-02-07 | F | 39 | 3965 | 23 | N | N | 270.7 | 14.41 | 7.05 |
| GB26-0054 | N6760509 | C5DC | 1 | PHX | NON | 2026-02-07 | F | 38 | 3195 | 32 | N | N | 286.5 | 12.45 | 8.37 |
| GB26-0055 | N8530738 | C14:1 | 1 | RNO | NON | 2026-02-07 | F | 39 | 3620 | 26 | N | N | 244.6 | 11.54 | 6.56 |
| GB26-0056 | N6423533 | C3 | 1 | PHX | NON | 2026-02-08 | F | 33 | 2130 | 25 | Y | N | 370.4 | 21.89 | 10.89 |
| GB26-0057 | N7276631 | C14:1 | 1 | PHX | NON | 2026-02-09 | M | 39 | 3565 | 20 | N | N | 273.2 | 13.62 | 6.25 |
| GB26-0058 | N0559048 | C3 | 1 | RNO | NON | 2026-02-12 | F | 28 | 1255 | 107 | Y | N | 268.5 | 20.41 | 8.6 |
| GB26-0059 | N2551040 | C5DC | 1 | DEN | NON | 2026-02-12 | F | 38 | 3170 | 63 | N | N | 281.0 | 10.45 | 6.97 |

… (310 more rows and more columns in the original file)
