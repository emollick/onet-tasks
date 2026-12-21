# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VP-26-031\_Rev0\_AC-03\_PQ\_protocol.docx

[Open the file](output/VP-26-031_Rev0_AC-03_PQ_protocol.docx) · Word document, 2.0 MB

| **Protocol title**                  | Performance Qualification of Steam Sterilizer AC-03, Recipes R11 (TUBE), R12 (BOTTLE-S) and R13 (BOTTLE-L)                        |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| **Protocol number and revision**    | VP-26-031 Rev 0                                                                                                                   |
| **System and asset number**         | AC-03, Halden LQ-1500 liquid-load steam sterilizer, asset EQ-0318, S/N 26-0417                                                    |
| **Location**                        | Production autoclave bay, Grand Junction plant                                                                                    |
| **Change control**                  | CC-26-058                                                                                                                         |
| **Related qualification documents** | IQ-AC03-01 (closed 16 Jul 2026); OQ-AC03-01 (approved 9 Sep 2026); cycle development CD-26-07 (issued 8 Sep 2026); URS-AC03 Rev 2 |
| **Author and date**                 | Hassan \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_                                                |

##### Approval before execution

A signature means that the protocol is complete and correct for the signer's function and may be executed. QA signs last.

| **Function**      | **Name and title**                           | **Signature** | **Date** |
|-------------------|----------------------------------------------|---------------|----------|
| Validation        | Robert Graham, Validation Manager            |               |          |
| Engineering       | Andrew Ramos, Facilities Engineer            |               |          |
| Production        | Josiah Campbell, Sterilization Supervisor    |               |          |
| Microbiology      | Maria Owens, Microbiology Laboratory Manager |               |          |
| Quality Assurance | Crystal Payne, Quality Assurance Manager     |               |          |

##### Revision history

| **Rev** | **Date**        | **Description** |
|---------|-----------------|-----------------|
| 0       | On QA signature | First issue.    |

#### 1. Purpose

This protocol tests whether steam sterilizer AC-03 consistently sterilizes its production loads without over-processing the media. It covers the three locked production recipes, R11 (tubes), R12 (125 mL bottles) and R13 (500 mL and 1 L bottles). Each recipe is run three times at its maximum load and three times at its minimum load, 18 runs in all.

AC-03 is a new unit of a different make (CC-26-058), so the new-sterilizer study in SOP-VAL-012, 5.2.1 applies. AC-03 may not be used for saleable product until QA has approved the PQ report.

#### 2. Scope

**In scope**

> • Recipes R11, R12 and R13, version 1.0, as locked on 8 September 2026.
>
> • All active SKUs assigned to AC-03 in the SKU master dated 14 September 2026: eight on R11 (1101, 1104, 1112, 1118, 1121, 1130, 1133, 1136), six on R12 (2201, 2202, 2206, 2210, 2215, 2219) and six on R13 (3301, 3304, 3309, 3312, 3315, 3318).
>
> • Load patterns LP-AC03-01 to LP-AC03-08, all Rev 1. Six patterns are run. LP-AC03-01 and LP-AC03-06 are covered by the bracket (section 7.2).

**Out of scope**

> • Carbohydrate media sterilized at 116 °C (SKUs 1142 and 1145). They stay on AC-01.
>
> • Wrapped or porous goods, filling parts and hoses. They stay on AC-02. AC-03 has no pre-vacuum stage.
>
> • SKU 2224, Potato Dextrose Agar. Discontinued January 2025 and not transferred.
>
> • Requirements closed in IQ or OQ only (section 12).

#### 3. References

| **Document**                                              | **Title or use**                                                                   |
|-----------------------------------------------------------|------------------------------------------------------------------------------------|
| SOP-VAL-012 Rev 6                                         | Performance Qualification Protocols for Steam Sterilizers                          |
| CC-26-058, with URS-AC03 Rev 2                            | Replacement of AC-03; user requirements                                            |
| IQ-AC03-01, OQ-AC03-01                                    | Installation and operational qualification of AC-03                                |
| CD-26-07                                                  | Cycle development, AC-03 (runs CD-01 to CD-08)                                     |
| LP-AC03-01 to -08, Rev 1                                  | Approved load patterns                                                             |
| AC-03 SKU master, 14 Sep 2026                             | F₀ ceilings and release tests                                                      |
| SOP-PRD-044 Rev 0                                         | Operation of AC-03 (must be effective before the first run)                        |
| SOP-MET-006, SOP-MIC-031, SOP-MIC-018 Rev 9               | Thermocouple calibration; biological indicators; release tests after sterilization |
| SOP-QA-009, SOP-QA-021                                    | Deviations; good documentation practice                                            |
| 21 CFR Part 820; ISO 13485:2016, 7.5.6                    | Quality management system; process validation                                      |
| ISO 17665; ISO 11138-1 and -3; PDA Technical Report No. 1 | Moist heat sterilization; biological indicators                                    |
| ISO 11133; CLSI M22-A3                                    | Culture media quality control                                                      |

#### 4. Responsibilities

[TABLE]

Everyone who makes an entry in Attachments A to G first signs Attachment G.

#### 5. System and cycle description

AC-03 has a 1.49 m³ chamber, 36 W x 42 H x 60 D in., with one manual door at the front. Steam enters high at the rear and a ceiling fan circulates the steam-air mixture. The drain is in the chamber floor, front center. The controller is a Halden SteriLogic 4, software 4.2.1. Thermocouples enter through the 1.5 in. port in the left wall.

| **Stage** | **What happens**                                                          |
|-----------|---------------------------------------------------------------------------|
| 1         | Door closed and locked. Cycle start.                                      |
| 2         | Gravity air removal with steam purge to 100 °C.                           |
| 3         | Heat-up to 122.0 °C with the fan on.                                      |
| 4         | Exposure. Timed from the moment the drain RTD, TE-301, reaches set point. |
| 5         | Spray cooling under filtered air overpressure, up to 32 psig.             |
| 6         | Vent. Door releases when the load probe, TE-305, reads 80 °C or less.     |

| **Recipe** | **Name** | **Version** | **Set point** | **Exposure** | **Products**                   |
|------------|----------|-------------|---------------|--------------|--------------------------------|
| R11        | TUBE     | 1.0         | 122.0 °C      | 23 min       | 16 x 125 and 20 x 150 mm tubes |
| R12        | BOTTLE-S | 1.0         | 122.0 °C      | 36 min       | 125 mL bottles                 |
| R13        | BOTTLE-L | 1.0         | 122.0 °C      | 50 min       | 500 mL and 1 L bottles         |

The load probe sits in a filled container and works the door interlock only. It does not control exposure. It stays at the position shown on the load pattern and is not one of the 12 penetration thermocouples.

#### 6. Prerequisites

Every line is closed before the first PQ run on Tuesday 6 October. Lines 1 to 7 are change control actions 1 to 7.

| **No.** | **Prerequisite**                                                                                                                                                 | **Known status or due date**            | **Done, date** | **Initials** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|----------------|--------------|
| 1       | IQ-AC03-01 closed                                                                                                                                                | Closed 16 Jul 2026                      |                |              |
| 2       | OQ-AC03-01 closed, no open items                                                                                                                                 | Closed 9 Sep 2026                       |                |              |
| 3       | CD-26-07 issued. Controller shows R11, R12 and R13 at version 1.0 with the settings in section 5                                                                 | Closed 8 Sep 2026. Check the controller |                |              |
| 4       | SOP-PRD-044 Rev 0 effective                                                                                                                                      | In approval, due 1 Oct                  |                |              |
| 5       | At least four day-shift operators trained on SOP-PRD-044                                                                                                         | Scheduled, due 2 Oct                    |                |              |
| 6       | PM-0318 loaded                                                                                                                                                   | Closed 10 Sep 2026                      |                |              |
| 7       | This protocol signed by all five functions, QA last                                                                                                              | Due 30 Sep                              |                |              |
| 8       | Study team trained on this protocol. Attachment G signed                                                                                                         |                                         |                |              |
| 9       | Equipment in section 8.1 in service and in calibration                                                                                                           |                                         |                |              |
| 10      | All 22 thermocouples pass the check before the first run (Attachment C)                                                                                          | Mon 5 Oct                               |                |              |
| 11      | At least 216 ampoules of lot GA-26114 in RF-03, within expiry                                                                                                    | 240 on 14 Sep 2026                      |                |              |
| 12      | Microbiology cover confirmed for the weekend ampoule readings: 10, 11, 17 and 18 Oct                                                                             |                                         |                |              |
| 13      | Product plan (section 9.3) confirmed by Production. Microbiology agrees the two Friday-to-Monday holds of unsterilized product                                   |                                         |                |              |
| 14      | Rigging parts ready: for each of the five container types, 24 caps drilled and fitted with silicone glands, 24 centering discs, and threads for hanging ampoules |                                         |                |              |
| 15      | 180 containers with caps numbered (run ID and W1 to W10), weighed empty and issued to Production                                                                 | Attachment E, tare column               |                |              |
| 16      | Reference lots in hand for Plate Count, Sabouraud Dextrose, Tryptic Soy and R2A Agar. Test organisms ready                                                       |                                         |                |              |
| 17      | Segregated space and “PQ, NOT FOR SALE” labels ready for about 15,000 containers                                                                                 |                                         |                |              |
| 18      | Steam, compressed air and cooling water available. No open critical alarm or unapproved change on AC-03 since OQ                                                 |                                         |                |              |

| **Start of PQ runs**                 | **Name** | **Signature** | **Date** |
|--------------------------------------|----------|---------------|----------|
| All prerequisites closed: Validation |          |               |          |
| Agreed: Quality Assurance            |          |               |          |

#### 7. Loads and worst-case rationale

##### 7.1 Loads chosen

The maximum load is the slowest to heat and sets the sterility worst case. The minimum load heats fastest and sets the over-processing worst case. The choices follow SOP-VAL-012, 5.1.2 and 5.1.3.

| **Load**    | **Pattern** | **SKU and product**                                         | **Containers** | **Why**                                                                                                                               | **Data** |
|-------------|-------------|-------------------------------------------------------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------|----------|
| **R11-MAX** | LP-AC03-03  | 1133 Plate Count Agar, 18 mL, 20 x 150 mm tube              | 3,600          | Largest tube. 18 mL is the largest fill in it (1136 has 15 mL). Agar.                                                                 | CD-01    |
| **R11-MIN** | LP-AC03-02  | 1121 Brilliant Green Bile Broth 2%, 10 mL, 16 x 125 mm tube | 432            | Smallest tube, approved minimum pattern. Lowest F₀ ceiling in that tube, 32 min.                                                      | CD-03    |
| **R12-MAX** | LP-AC03-04  | 2219 Sabouraud Dextrose Agar, 100 mL, 125 mL bottle         | 720            | Only container on R12. 2215 and 2219 tie at 100 mL of agar. 2219 has the lower ceiling, 44 against 55 min.                            | CD-04    |
| **R12-MIN** | LP-AC03-05  | 2210 Buffered Peptone Water, 90 mL, 125 mL bottle           | 48             | Approved minimum pattern. Lowest F₀ ceiling on R12, 38 min.                                                                           | CD-05    |
| **R13-MAX** | LP-AC03-08  | 3312 Tryptic Soy Agar, 900 mL, 1 L bottle                   | 120            | Largest bottle. 3309, 3312 and 3315 all hold 900 mL. 3309 is liquid. Of the two agars, 3312 has the lower ceiling, 55 against 60 min. | CD-06    |
| **R13-MIN** | LP-AC03-07  | 3318 R2A Agar, 450 mL, 500 mL bottle                        | 36             | Smallest bottle, approved minimum pattern. Lowest F₀ ceiling in that bottle, 48 min.                                                  | CD-08    |

##### 7.2 Bracket for the other patterns

SOP-VAL-012, 5.1.1 lets the bracket cover a pattern whose coldest and hottest containers fall between those of the two bracketing loads. Both other patterns meet this.

| **Recipe** | **Pattern** | **Role**                       | **Run** | **Coldest F₀, min** | **Hottest F₀, min** |
|------------|-------------|--------------------------------|---------|---------------------|---------------------|
| R11        | LP-AC03-03  | Maximum, run                   | CD-01   | 18.3                | 24.0                |
| R11        | LP-AC03-01  | Covered: 16 x 125 mm full load | CD-02   | 20.9                | 25.9                |
| R11        | LP-AC03-02  | Minimum, run                   | CD-03   | 25.7                | 28.0                |
| R12        | LP-AC03-04  | Maximum, run                   | CD-04   | 19.4                | 27.1                |
| R12        | LP-AC03-05  | Minimum, run                   | CD-05   | 28.4                | 32.6                |
| R13        | LP-AC03-08  | Maximum, run                   | CD-06   | 20.8                | 28.5                |
| R13        | LP-AC03-06  | Covered: 500 mL full load      | CD-07   | 28.9                | 38.3                |
| R13        | LP-AC03-07  | Minimum, run                   | CD-08   | 36.8                | 42.4                |

##### 7.3 F₀ limits

The lower limit is 15.0 min everywhere. The upper limit is the lowest ceiling of any active SKU on the recipe, and it applies to both loads, whatever is in them.

| **Recipe** | **Upper limit, min** | **Set by**                         | **Lowest F₀ seen in development** | **Highest F₀ seen in development** | **Room below the limit, min** |
|------------|----------------------|------------------------------------|-----------------------------------|------------------------------------|-------------------------------|
| R11        | 32.0                 | 1121 Brilliant Green Bile Broth 2% | 18.3 (CD-01)                      | 28.0 (CD-03)                       | 4.0                           |
| R12        | 38.0                 | 2210 Buffered Peptone Water        | 19.4 (CD-04)                      | 32.6 (CD-05)                       | 5.4                           |
| R13        | 48.0                 | 3318 R2A Agar                      | 20.8 (CD-06)                      | 42.4 (CD-08)                       | 5.6                           |

##### 7.4 Thermocouple positions

Each run has 12 penetration positions, coded P1 to P12 in order of the F₀ found in development. P1, P2 and P3 are the three coldest. P11 and P12 are the two hottest. These five are the **critical positions**. The minimum loads had 12 positions in development and all are kept. The maximum loads had 14. Two mid-range positions are left out of each:

| **Load**    | **Left out (development F₀, min)**  | **Why they can go**                                                                                             |
|-------------|-------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **R11-MAX** | S2-E5/35 (22.1) and S3-A1/01 (22.7) | S2-B5 covers the back of the middle shelf. S3-E1 covers the front of the top shelf and is hotter.               |
| **R12-MAX** | S1-B5/24 (23.4) and S3-A1/01 (25.0) | S1-B4 covers the back of the bottom shelf and is colder. S3-B1 covers the front of the top shelf and is hotter. |
| **R13-MAX** | S2-A4/04 (25.3) and S2-B4/03 (26.1) | S2-A5 and S2-B5, the two hottest, cover the back of the top shelf.                                              |

**Coverage of every loaded shelf, front to back**

| **Load** | **Shelf** | **Front**              | **Middle**             | **Back**         |
|----------|-----------|------------------------|------------------------|------------------|
| R11-MAX  | S1        | P1, P4                 | P2, P3                 | P8               |
| R11-MAX  | S2        | P9                     | P5                     | P6               |
| R11-MAX  | S3        | P10                    | P7                     | P11, P12         |
| R11-MIN  | S2        | P5, P6, P9, P10        | P1, P2, P3, P4         | P7, P8, P11, P12 |
| R12-MAX  | S1        | P1, P2                 | P3                     | P4               |
| R12-MAX  | S2        | P6, P8                 | P5                     | P9               |
| R12-MAX  | S3        | P10                    | P7                     | P11, P12         |
| R12-MIN  | S2        | P7, P8, P9, P11        | P1, P2, P3, P4, P5, P6 | P10, P12         |
| R13-MAX  | S1        | P1, P2, P7             | P3, P4                 | P8               |
| R13-MAX  | S2        | P6, P9, P10            | P5                     | P11, P12         |
| R13-MIN  | S1        | P1, P2, P4, P7, P8, P9 | P3, P10                | P5, P6, P11, P12 |

Front, middle and back are the tray rows in the maximum loads and in R11-MIN. In R12-MIN and R13-MIN, where the load is one or two trays deep, they are thirds of the load depth.

##### 7.5 Limits of the development data

> • Each pattern was run once with the final exposure time. The three PQ runs supply the evidence of repeatability.
>
> • After the last development run, thermocouple TC-17 read 0.7 °C high at 125 °C and was taken out of service. The study does not say where it was used. An error of that size overstates F₀ by about 17%. If it had been in the coldest tube of CD-01, the true F₀ would have been about 15.6 min, not 18.3. It does not change the choice of loads. PQ uses only thermocouples that pass before and after.

#### 8. Test equipment and materials

##### 8.1 Equipment

| **Asset**  | **Description**                                                     | **Serial** | **Use in this study**                                                | **Calibration due** |
|------------|---------------------------------------------------------------------|------------|----------------------------------------------------------------------|---------------------|
| **VS-02**  | Temperature logger Corvane TL-24, 24 channels, Part 11 software 3.4 | C24-1107   | All temperature data, 10 s interval                                  | 21 Apr 2027         |
| **RS-04**  | Reference RTD with readout, Corvane R100                            | R1-4471    | Reference for thermocouple checks                                    | 12 Mar 2027         |
| **DB-02**  | Dry-block calibrator, 16 wells, Thermwell 650                       | 65-2093    | Thermocouple checks at 100.0 and 125.0 °C                            | 12 Mar 2027         |
| **BAL-11** | Balance 2,200 g x 0.01 g, Ridgeline PX2202                          | B7730152   | Fill loss                                                            | 6 Jan 2027          |
| **PH-06**  | pH meter, flat and spear electrodes, Ridgeline S220                 | C3180447   | pH. Check daily with buffers                                         | 3 Feb 2027          |
| **INC-05** | Incubator Norbeck IH-400, 57 ± 2 °C                                 | 0418-55    | Ampoules and positive controls                                       | 18 May 2027         |
| **INC-07** | Incubator Norbeck IH-750, 30 to 35 °C                               | 0611-20    | Tryptic Soy Agar, R2A Agar                                           | 18 May 2027         |
| **INC-08** | Incubator Norbeck IH-750, 35 ± 1 °C                                 | 0611-21    | Plate Count Agar, Brilliant Green Bile Broth, Buffered Peptone Water | 19 May 2027         |
| **INC-09** | Refrigerated incubator Norbeck IR-750, 20 to 25 °C                  | 0702-08    | Sabouraud Dextrose Agar                                              | 19 May 2027         |
| **TMR-14** | Digital timer, Traceline 5004                                       | 2219-14    | Timing of the run and incubation                                     | 15 Jan 2027         |

Logger VS-01 is out of service and is not used.

##### 8.2 Thermocouples

All are type T on VS-02. Each channel number matches the thermocouple number. The same thermocouple goes to the same position code in every load, so the crew rigs the same way each time. TC-09 (open circuit) and TC-17 (drift) are out of service and are not used.

| **Code**     | **P1** | **P2**  | **P3**  | **P4**  | **P5** | **P6** | **P7** | **P8** |
|--------------|--------|---------|---------|---------|--------|--------|--------|--------|
| Thermocouple | TC-01  | TC-02   | TC-03   | TC-04   | TC-05  | TC-06  | TC-07  | TC-08  |
| **Code**     | **P9** | **P10** | **P11** | **P12** | **C1** | **C2** | **C3** | **C4** |
| Thermocouple | TC-10  | TC-11   | TC-12   | TC-13   | TC-18  | TC-19  | TC-20  | TC-21  |

Spares: TC-14, TC-15, TC-16 (12 ft) and TC-22, TC-23, TC-24 (18 ft). All 22 thermocouples, spares included, go through both checks, so a spare can be used in any run. If a 12 ft thermocouple will not reach, use an 18 ft spare. Record every change in Attachments A and B.

**Chamber positions.** C1 at the drain opening. C2 beside the controlling RTD, TE-301. C3 at OQ location L02 (front, low, right), the coldest. C4 at OQ location L15 (rear, high, left), the hottest. The drawing is at the start of Attachment A.

**Tip height at the cold point**

| **Load**    | **Container and fill**         | **Tip above inside base, mm** |
|-------------|--------------------------------|-------------------------------|
| **R11-MAX** | 20 x 150 mm tube, 18 mL agar   | 25                            |
| **R11-MIN** | 16 x 125 mm tube, 10 mL liquid | 10                            |
| **R12-MAX** | 125 mL bottle, 100 mL agar     | 20                            |
| **R12-MIN** | 125 mL bottle, 90 mL liquid    | 8                             |
| **R13-MAX** | 1 L bottle, 900 mL agar        | 45                            |
| **R13-MIN** | 500 mL bottle, 450 mL agar     | 32                            |

##### 8.3 Biological indicators

| **Item**                | **Lot GA-26114**                                                                            | **SOP-VAL-012, 5.4.1** |
|-------------------------|---------------------------------------------------------------------------------------------|------------------------|
| **Type**                | G. stearothermophilus ATCC 12980, sealed ampoule with growth medium, 0.3 mL, 6.8 x 22 mm    | Sealed ampoule         |
| **Population per unit** | 1.8 x 10⁶                                                                                   | At least 1 x 10⁶       |
| **D121**                | 1.6 min (z = 8.2 °C)                                                                        | At least 1.5 min       |
| **Expiry**              | 31 May 2027                                                                                 | Within expiry          |
| **Reading**             | 57 ± 2 °C. Read at 24 h and 48 h. Final reading 48 h. Purple = no growth, yellow = growth   | As on the certificate  |
| **Stock and need**      | 240 on hand. 18 runs x (10 exposed + 2 controls) = 216. 24 left, enough for two repeat runs |                        |

Store at 2 to 8 °C in RF-03 until the day of use. Spore strip lot GS-25870 is for wrapped goods on AC-02 and is not used here.

##### 8.4 Materials

> • Product made, filled and capped as production lots, to section 9.3.
>
> • Drilled caps with silicone glands and centering discs, 12 per run. Heat-resistant thread to hang each ampoule.
>
> • “PQ, NOT FOR SALE” labels with run ID. Heat-resistant gloves, face shield and apron.
>
> • Test organisms and reference lots as listed in section 10.7.

#### 9. Run matrix and schedule

##### 9.1 Run matrix

| **Recipe** | **Maximum load, three consecutive runs** | **Minimum load, three consecutive runs** |
|------------|------------------------------------------|------------------------------------------|
| **R11**    | R11-MAX-1, -2, -3                        | R11-MIN-1, -2, -3                        |
| **R12**    | R12-MAX-1, -2, -3                        | R12-MIN-1, -2, -3                        |
| **R13**    | R13-MAX-1, -2, -3                        | R13-MIN-1, -2, -3                        |

The run ID is the load code and the run number. A repeat keeps the number and adds a letter, for example R12-MAX-2A.

##### 9.2 Day-by-day plan

AC-03 is available on day shift, Monday 5 to Friday 23 October 2026, weekdays only. Start times are planning targets, not criteria. The 24 h and 48 h columns show the runs whose ampoules are read that day. **Bold** marks weekend readings.

[TABLE]

> • 12 run days, two check days and one reserve day fill the 15 weekdays.
>
> • Runs on Thursday and Friday must be read at the weekend, because the certificate requires readings at 24 h and 48 h. This falls on Saturday 10, Sunday 11, Saturday 17 and Sunday 18 October.
>
> • Runs 2 and 3 of a load start before the ampoules from run 1 are final. This is accepted. If an ampoule grows, the load fails and its three runs start again.
>
> • The check after the last run stays last. If a repeat runs on 22 October, its final ampoule reading is Saturday 24 October.
>
> • The reserve day holds one R13 repeat, or two repeats on R11 or R12. A failed load needs three new runs. That does not fit in this window and needs a new slot.

##### 9.3 Product plan for Production

Make each lot to its production formula and fill. Quantities include one spare tray or basket per run. Deliver the afternoon before the run, or on the morning of the run for the Monday loads.

| **Run ID**    | **SKU and product**                | **Container and fill**  | **Load**   | **Make**   | **Volume, L** | **Make on**   | **Run on** |
|---------------|------------------------------------|-------------------------|------------|------------|---------------|---------------|------------|
| **R11-MAX-1** | 1133 Plate Count Agar              | 20 x 150 mm tube, 18 mL | 3,600      | 3,640      | 65.5          | Mon 5 Oct     | Tue 6 Oct  |
| **R11-MAX-2** | 1133 Plate Count Agar              | 20 x 150 mm tube, 18 mL | 3,600      | 3,640      | 65.5          | Mon 5 Oct     | Tue 6 Oct  |
| **R11-MAX-3** | 1133 Plate Count Agar              | 20 x 150 mm tube, 18 mL | 3,600      | 3,640      | 65.5          | Tue 6 Oct     | Wed 7 Oct  |
| **R11-MIN-1** | 1121 Brilliant Green Bile Broth 2% | 16 x 125 mm tube, 10 mL | 432        | 504        | 5.0           | Tue 6 Oct     | Wed 7 Oct  |
| **R11-MIN-2** | 1121 Brilliant Green Bile Broth 2% | 16 x 125 mm tube, 10 mL | 432        | 504        | 5.0           | Wed 7 Oct     | Thu 8 Oct  |
| **R11-MIN-3** | 1121 Brilliant Green Bile Broth 2% | 16 x 125 mm tube, 10 mL | 432        | 504        | 5.0           | Wed 7 Oct     | Thu 8 Oct  |
| **R12-MAX-1** | 2219 Sabouraud Dextrose Agar       | 125 mL bottle, 100 mL   | 720        | 744        | 74.4          | Thu 8 Oct     | Fri 9 Oct  |
| **R12-MAX-2** | 2219 Sabouraud Dextrose Agar       | 125 mL bottle, 100 mL   | 720        | 744        | 74.4          | Thu 8 Oct     | Fri 9 Oct  |
| **R12-MAX-3** | 2219 Sabouraud Dextrose Agar       | 125 mL bottle, 100 mL   | 720        | 744        | 74.4          | Fri 9 Oct \*  | Mon 12 Oct |
| **R12-MIN-1** | 2210 Buffered Peptone Water        | 125 mL bottle, 90 mL    | 48         | 72         | 6.5           | Fri 9 Oct \*  | Mon 12 Oct |
| **R12-MIN-2** | 2210 Buffered Peptone Water        | 125 mL bottle, 90 mL    | 48         | 72         | 6.5           | Mon 12 Oct    | Tue 13 Oct |
| **R12-MIN-3** | 2210 Buffered Peptone Water        | 125 mL bottle, 90 mL    | 48         | 72         | 6.5           | Mon 12 Oct    | Tue 13 Oct |
| **R13-MAX-1** | 3312 Tryptic Soy Agar              | 1 L bottle, 900 mL      | 120        | 126        | 113.4         | Tue 13 Oct    | Wed 14 Oct |
| **R13-MAX-2** | 3312 Tryptic Soy Agar              | 1 L bottle, 900 mL      | 120        | 126        | 113.4         | Wed 14 Oct    | Thu 15 Oct |
| **R13-MAX-3** | 3312 Tryptic Soy Agar              | 1 L bottle, 900 mL      | 120        | 126        | 113.4         | Thu 15 Oct    | Fri 16 Oct |
| **R13-MIN-1** | 3318 R2A Agar                      | 500 mL bottle, 450 mL   | 36         | 48         | 21.6          | Fri 16 Oct \* | Mon 19 Oct |
| **R13-MIN-2** | 3318 R2A Agar                      | 500 mL bottle, 450 mL   | 36         | 48         | 21.6          | Mon 19 Oct    | Tue 20 Oct |
| **R13-MIN-3** | 3318 R2A Agar                      | 500 mL bottle, 450 mL   | 36         | 48         | 21.6          | Tue 20 Oct    | Wed 21 Oct |
| **Total**     |                                    |                         | **14,868** | **15,402** | **859.3**     |               |            |

\* Monday loads are made on Friday and held at 2 to 8 °C over the weekend. Take them out first thing on Monday. The cycle does not start until the product is at 18 to 25 °C.

Inside each run, set aside and label:

> • **12 containers for thermocouples and 10 for ampoules.** Leave the caps off these 22 and deliver them covered, for Validation to fit. For SKU 1121 fill these 22 tubes without a Durham tube. The Durham tube sits where the thermocouple tip and ampoule go.
>
> • **10 numbered containers, W1 to W10.** Validation supplies these weighed empty with their caps. Fill them like the rest (with a Durham tube for SKU 1121) and keep each cap with its container.
>
> • **1 container for the load probe, TE-305.** Standard fill.

Do not make product for 22 October unless Validation asks for a repeat by noon on 21 October.

#### 10. Test procedure

**Safety.** The door can release with containers at 80 °C. Liquids and molten agar scald, and hot glass can burst. Wear a face shield, heat-resistant gloves and an apron to unload. Do not tighten caps or move bottles by hand until they are cool enough to hold.

##### 10.1 Thermocouple check, before and after

10.1.1 Check all 22 thermocouples on 5 October and again on 23 October, to SOP-MET-006. DB-02 has 16 wells and RS-04 takes one, so use two batches of 11.

10.1.2 Check each batch at 100.0 °C and then at 125.0 °C. When the block is stable, record RS-04 and each thermocouple through its own VS-02 channel in Attachment C.

10.1.3 Error = thermocouple reading minus RS-04 reading. Pass is within ± 0.5 °C at both temperatures. Do not adjust a thermocouple or apply a correction to PQ data.

10.1.4 Before the runs, replace any thermocouple that fails with a passed spare. After the runs, a thermocouple that fails is handled under section 13.

##### 10.2 Prepare the load

10.2.1 Open a fresh copy of Attachments B, D and E for the run. Write the run ID on every page. Take out the Attachment A map for the load.

10.2.2 Check SKU, lot, fill volume and quantity against section 9.3. Confirm that the product is at 18 to 25 °C.

10.2.3 Weigh W1 to W10, filled, capped and dry, on BAL-11. Record in Attachment E.

10.2.4 Fit the 12 penetration thermocouples through drilled caps with silicone glands. Use a centering disc to hold the tip on the vertical centerline at the height in section 8.2. Measure the height before closing. In agar, fit the disc and thermocouple so that the tip cannot shift.

10.2.5 Take 12 ampoules from RF-03. Hang one in each of the ten B containers on heat-resistant thread, at the same height as the thermocouple tip. Never put an ampoule and a thermocouple in one container. Keep two unexposed as positive controls.

10.2.6 Tighten every cap, then back it off a quarter turn.

##### 10.3 Load and rig

10.3.1 R11 and R12 use the three-shelf cart. For R13 take out the middle shelf. Load to the pattern drawing. Spaces with a dashed outline stay empty.

10.3.2 Pass the thermocouples through the left-wall port. Place the P, B and W containers and the load probe TE-305 exactly as on the Attachment A map. For tube loads, place the Q tubes too. They are ordinary filled tubes kept for product tests.

10.3.3 Place C1 to C4 as shown at the start of Attachment A. Tips hang in free space and touch neither metal nor product. Tie leads back so that they do not pull or block the door seal.

10.3.4 Seal the port. Confirm that all 16 channels are reading and that the label on each thermocouple matches the code at its position. P1 to P12 must read 18 to 25 °C.

10.3.5 A second person checks every position against the map. Both people sign Attachment A.

##### 10.4 Run the cycle

10.4.1 Set VS-02 to record every 10 seconds and start it before the cycle.

10.4.2 The operator selects the recipe and confirms version 1.0, set point 122.0 °C and exposure time. Start the cycle to SOP-PRD-044. Nothing is changed during the run.

10.4.3 Record the time of cycle start, exposure start, exposure end and door release. Note any alarm.

10.4.4 Watch the door status while cooling. It must stay locked while TE-305 reads above 80 °C. Do not force the door. Record the TE-305 reading at release.

10.4.5 Stop VS-02 after door release. Save the raw file under the run ID. Print the batch record and confirm that it is in the historian.

##### 10.5 Unload and inspect

10.5.1 Count the load. Inspect every container for breakage, leaks and displaced caps. Count each affected container once. Keep them until the run is reviewed.

10.5.2 Find the two lowest and the two highest F₀ values among P1 to P12 of this run. If two are equal, take the lower P number. Label those four containers, and their Q tubes, for product tests. Do this before the rigging is stripped.

10.5.3 Label the rest of the load “PQ, NOT FOR SALE” with the run ID and move it to segregated storage.

##### 10.6 Biological indicators

10.6.1 Recover each ampoule when its container is cool enough to handle. In agar, lift it out by the thread before the agar sets. Wipe, check that it is intact, and label it with the run ID and B number.

10.6.2 On the same day, put the ten exposed ampoules and the two positive controls together in INC-05 at 57 ± 2 °C. Record the time in.

10.6.3 Read once 24 h have passed and again once 48 h have passed. Purple is no growth. Yellow is growth. The 48 h reading is final. Record in Attachment D.

10.6.4 If an exposed ampoule turns yellow, tell Validation and QA the same day and stop that load (section 13).

##### 10.7 Product checks

10.7.1 **Fill loss.** Let W1 to W10 reach 18 to 25 °C. Dry the outside and cap. Weigh each with its own cap on BAL-11. Loss % = (weight before − weight after) ÷ (weight before − empty weight) x 100. If an empty weight was missed, empty, wash, dry and weigh the container with its cap after the test.

10.7.2 **pH, appearance and performance.** Test the four positions from 10.5.2 to SOP-MIC-018 and the table below. Take the performance portion first, with sterile technique, then pH.

10.7.3 **Bottle loads.** The bottle that held the thermocouple supplies all tests for its position.

10.7.4 **Tube loads.** One tube does not hold enough for every test. The thermocouple tube gives pH and appearance. The Q tubes beside it give the performance tests, one tube per organism. For SKU 1121 the Q tubes also show whether the Durham tube is full. If more tubes are needed, take the nearest plain tubes in the same basket and record their places.

**Release tests for the six PQ loads**

[TABLE]

Melt agar at 100 °C or less and pour it before the recovery test.

##### 10.8 Review the run

10.8.1 Before the next run of the same load, Validation reviews the thermocouple data, batch record and load inspection against section 11 and signs the interim review in Attachment B. A run that misses a limit stops the load.

10.8.2 Complete and sign the final review when the ampoule, fill loss and product results are in and the thermocouple check after the last run has passed.

##### 10.9 After the last run

10.9.1 Do the second thermocouple check. Close Attachments A to G and reconcile the ampoules used.

10.9.2 Keep all PQ product segregated until QA approves the report. Then scrap it.

#### 11. Acceptance criteria

A run is acceptable when it meets criteria 1 to 16. Compare the value as recorded. Do not round it to meet a limit.


… (the rest is in the original file)
