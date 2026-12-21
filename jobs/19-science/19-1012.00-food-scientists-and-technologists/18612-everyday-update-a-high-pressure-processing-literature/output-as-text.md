# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FSP-SD-04\_Rev2\_HPP\_Literature\_Review\_2026.docx

[Open the file](output/FSP-SD-04_Rev2_HPP_Literature_Review_2026.docx) · Word document, 178 KB

| Document    | FSP-SD-04 Rev 2 (replaces Rev 1, April 11, 2023)                                |
|-------------|---------------------------------------------------------------------------------|
| Supports    | Process preventive control PC-2, High Pressure Processing                       |
| Facility    | Tres Olas Foods, Watsonville, CA. Tolled at Almaden Cold Pressure, San Jose, CA |
| Prepared by | Adaeze Graham, Almaden Cold Pressure                                            |
| Date        | April 17, 2026                                                                  |
| Next review | April 2029, or sooner if a product, process or the science changes              |

#### 1. Summary

We reviewed thirteen papers on high pressure processing (HPP) of dips and salsas: the seven from Rev 1 and six published since. **The published evidence supports six of the eight products as they are made today. It does not support two: Street Corn Dip (303) and Chipotle Black Bean Dip (302).** Both need a change. Hummus has one storage gap to close.

The test has two parts. The cycle must cut three pathogens by at least 5 log (99.999%), and survivors must not grow back before the code date. In the bean, hummus and corn dips, *Listeria* is the hardest to control.

**Table 1.** Where the products stand

| **Product**                     | **Does the evidence support it?**                                                              | **What should happen**                                                                                             |
|---------------------------------|------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Guacamole (101, 102), 45 days   | Yes. At 46 °F it holds to day 45 with no days to spare.                                        | Keep the cycle and the 45 days.                                                                                    |
| Salsas and pico (201, 202, 203) | Yes.                                                                                           | No change. Do not shorten the 120-second hold.                                                                     |
| Hummus (301)                    | Yes for the kill and for storage at 39 °F. Nobody has tested it at 46 °F.                      | Keep running. Get a 46 °F storage study.                                                                           |
| Black bean dip (302)            | **No, not at 180 seconds.** The kill is 4.7 log, short of 5.                                   | Go to a 300-second hold (5.5 log) from the next run. Cut the code to 30 days until there is a 46 °F storage study. |
| Street corn dip (303)           | **No.** The kill is 3.9 log, and surviving *Listeria* grows at 39 °F by day 35, the code date. | Stop running the current recipe. It needs a more acidic recipe. A longer hold alone does not fix it.               |

**Black bean dip is a change from Rev 1.** Rev 1 relied on one study that reported 5.8 log. Its counting method misses injured bacteria and overstates the kill by about 1 log. Two newer studies that count them found 4.7 and 4.9.

**Guacamole at 60 days: no, not with the current pH range.** At pH 4.5, the top of the range, *Listeria* came back between day 45 and day 52 at 46 °F. The only guacamole that held for 60 days at that temperature was at pH 4.2, and none of the 52 lots made in the last year was that acidic. Sixty days would take a recipe held at pH 4.2 or below, plus a challenge study on it (Section 6).

These results come from product deliberately loaded with bacteria in a laboratory. They are not a sign that any Tres Olas lot is contaminated.

#### 2. Scope and products

The review covers vegetative pathogens only. HPP at these pressures does not inactivate bacterial spores. Spore-formers, including *Clostridium botulinum*, are handled in hazard analysis worksheet HA-07 through pH and cold chain and are not discussed here, except for one item to check on 303 in Section 8.

**Table 2.** Products and process (product sheet Rev 11, March 30, 2026) and lots run April 2025 to March 2026

| **Item** | **Product**                     | **pH range, spec** | **Min a_(w), spec** | **Fat %** | **HPP cycle**     | **Code date** | **Lots** | **pH, actual lots** | **Min a_(w), actual** |
|----------|---------------------------------|--------------------|---------------------|-----------|-------------------|---------------|----------|---------------------|-----------------------|
| 101      | Guacamole Clásico               | 4.2–4.5            | 0.985               | 14        | 87,000 psi, 180 s | 45 d          | 26       | 4.24–4.47           | 0.985                 |
| 102      | Guacamole Picante               | 4.2–4.5            | 0.985               | 14        | 87,000 psi, 180 s | 45 d          | 26       | 4.29–4.47           | 0.985                 |
| 201      | Salsa Roja                      | 3.8–4.1            | 0.990               | \<1       | 87,000 psi, 120 s | 60 d          | 18       | 3.86–4.05           | 0.990                 |
| 202      | Salsa Verde                     | 3.7–4.0            | 0.990               | \<1       | 87,000 psi, 120 s | 60 d          | 17       | 3.76–3.96           | 0.990                 |
| 203      | Pico de Gallo                   | 3.9–4.2            | 0.990               | \<1       | 87,000 psi, 120 s | 30 d          | 26       | 4.02–4.15           | 0.990                 |
| 301      | Cilantro-Lime Hummus            | 4.4–4.7            | 0.975               | 11        | 87,000 psi, 180 s | 45 d          | 17       | 4.50–4.64           | 0.976                 |
| 302      | Chipotle Black Bean Dip         | 4.6–4.9            | 0.971               | 4         | 87,000 psi, 180 s | 45 d          | 18       | 4.71–4.89           | 0.971                 |
| 303      | Street Corn Dip (new, Oct 2025) | 4.8–5.1            | 0.970               | 14        | 87,000 psi, 180 s | 35 d          | 13       | 4.96–5.06           | 0.971                 |

87,000 psi is 600 MPa. Product goes into the vessel at 40 °F (4.4 °C) or below. All 161 lots met the specification and the set cycle: lowest pressure during the hold 87,010 psi, holds at or up to 2 s over the set time, product 36–40 °F (2.2–4.4 °C) at loading. The findings below are therefore about the specification and the cycle, not about how lots were run.

#### 3. Basis for the review

A preventive control must be validated, and validation must include obtaining and evaluating scientific and technical evidence (21 CFR 117.160). The food safety plan is reanalyzed at least every three years (21 CFR 117.170), and this review is updated on the same cycle.

The plan sets two criteria for PC-2:

- At least 5-log reduction of *L. monocytogenes*, *Salmonella* and *E. coli* O157:H7 at the least favorable product condition allowed by the specification (highest pH, lowest a_(w), coldest product).

- No outgrowth of survivors through the code date, at 4 °C (39 °F) and at 8 °C (46 °F) as the abuse condition. Outgrowth means an increase of more than 1 log over the day 0 count, or a return to countable levels after falling below the detection limit.

Papers were included if pathogens were inoculated into a real product like those in Table 2, pressure was 500 MPa or higher, and pH, pressure, hold time and log reduction were reported. One review article \[6\] and one meta-regression \[11\] were kept for background.

Rev 1 searched titles and abstracts from January 2010 to March 2023. For April 2023 to April 2026, papers came from the literature alerts kept by Tres Olas QA. The alerts gave six papers, all included. No separate database search was run. The six new papers were read in full. Data for \[1\] to \[5\] and \[7\] are carried forward from Rev 1. Those papers were not re-read.

In this revision, “supported” means measured results in a similar product meet the criterion at or beyond our limit, or on both sides of it. “No data” means no study tested it. Results between two tested pH values are called estimates.

#### 4. Background

Pressure damages cell membranes and proteins. How many cells die depends mainly on pressure, hold time, pH and a_(w). Lower pH makes pressure more effective, while lower a_(w) and higher solids tend to protect bacteria \[6\]. The meta-regression of 31 studies puts numbers on this for *L. monocytogenes*: each 0.1 rise in pH costs 0.20 log, each 0.01 drop in a_(w) costs 0.40 log, and going from 180 to 300 s adds 0.77 log \[11\]. Its prediction interval for a new study is ±1.1 log, so its authors offer it for screening and not for validation. We use it the same way.

**Injured cells and counting method.** Some cells are injured but not killed. In acidic products they usually die in storage. In less acidic products they can recover. Injured cells often fail to grow on selective agar, so a study that uses only selective agar reports too much kill. The same samples counted both ways differed by 0.9 to 1.3 log for *L. monocytogenes* \[13\], and the meta-regression found 1.05 log \[11\]. Counts by overlay or on non-selective agar are the right basis. All Rev 1 studies were checked for this. Only \[5\] used selective agar alone.

**Fat.** In dairy dips, milkfat protects *L. monocytogenes*. Going from 8 to 22% fat cost 0.7 to 0.9 log \[12\]. The meta-regression contains no dairy dips and does not account for fat \[11\].

**Loading temperature.** Salsa loaded at 4 °C showed about 0.5 log less reduction of *E. coli* O157:H7 than salsa loaded at 20 °C \[10\]. Studies on warm product overstate what a cold-filled product gets.

*L. monocytogenes* is the organism of most concern in storage because it can grow under refrigeration. Foods at pH 4.4 or below are generally regarded as not supporting its growth. *E. coli* O157:H7 is acid-tolerant, and some strains resist pressure well. It sets the limit in salsa \[10\]. *L. monocytogenes* sets it in legume and dairy dips \[8, 12\].

#### 5. Evidence table

**Table 3.** Inoculated-product studies. Reductions are log CFU/g right after HPP. “\>” means no survivors were counted. Shaded values are below 5 log. References \[8\] to \[13\] are new in Rev 2.

| **Ref**               | **Product**                       | **pH** | **a_(w)** | **Process**    | **Start temp** | ***L. mono.***       | ***Salmonella***     | ***E. coli* O157:H7** | **Recovery method**                         | **Storage result**                                                  | **Applies to**                    |
|-----------------------|-----------------------------------|--------|-----------|----------------|----------------|----------------------|----------------------|-----------------------|---------------------------------------------|---------------------------------------------------------------------|-----------------------------------|
| \[1\] Adeyemi 2014    | Guacamole                         | 4.3    | 0.985     | 600 MPa, 180 s | 5 °C           | \>5.9                | \>6.1                | Not tested            | TSAYE with overlay                          | 30 d at 4 °C, no recovery                                           | 101, 102                          |
| \[2\] Brandt 2016     | Guacamole                         | 4.5    | 0.984     | 586 MPa, 180 s | 5 °C           | Not tested           | Not tested           | 5.6                   | TSAYE with overlay                          | 45 d at 4 °C, no recovery                                           | 101, 102                          |
| \[3\] Teixeira 2017   | Tomato salsa                      | 4.1    | 0.990     | 600 MPa, 120 s | 20 °C          | \>6.0                | \>6.2                | \>5.8                 | Non-selective (TSAYE)                       | Not studied                                                         | 201, 203. Loaded warm, see \[10\] |
| \[4\] Haddad 2018     | Hummus                            | 4.6    | 0.978     | 600 MPa, 180 s | 7 °C           | 5.6                  | 6.3                  | 5.7                   | TSAYE with overlay                          | 45 d at 4 °C, steady decline                                        | 301                               |
| \[5\] Kowalczyk 2019  | Black bean dip                    | 4.7    | 0.976     | 600 MPa, 180 s | 8 °C           | 5.8 (upper estimate) | 6.4 (upper estimate) | 5.9 (upper estimate)  | Selective only (MOX, XLD, SMAC)             | Not studied                                                         | 302\. No longer relied on         |
| \[7\] Ito 2021        | Tomatillo salsa                   | 3.9    | 0.991     | 600 MPa, 120 s | 20 °C          | Not tested           | Not tested           | \>6.3                 | TSAYE with overlay                          | Not studied                                                         | 202\. Loaded warm, see \[10\]     |
| \[8\] Abboud 2023     | Chickpea dip, 11% fat             | 4.4    | 0.976     | 600 MPa, 180 s | 5 °C           | 5.9                  | \>6.2                | 6.0                   | TSAYE with overlay                          | Not studied                                                         | 301                               |
| \[8\] Abboud 2023     | Chickpea dip, 11% fat             | 4.8    | 0.976     | 600 MPa, 180 s | 5 °C           | 5.1                  | 5.9                  | 5.4                   | TSAYE with overlay                          | 45 d at 4 °C, *L. mono.* fell from 2.1 to 1.1 log                   | 301                               |
| \[8\] Abboud 2023     | Chickpea dip, 11% fat             | 5.2    | 0.976     | 600 MPa, 180 s | 5 °C           | 4.2                  | 5.2                  | 4.7                   | TSAYE with overlay                          | Not studied                                                         | Above 301 range                   |
| \[8\] Abboud 2023     | Black bean dip, 4% fat            | 4.9    | 0.971     | 600 MPa, 180 s | 5 °C           | 4.7                  | 5.8                  | 5.2                   | TSAYE with overlay                          | 45 d at 4 °C, *L. mono.* rose from 2.5 to 3.1 log                   | 302, at our limits                |
| \[8\] Abboud 2023     | Black bean dip, 4% fat            | 4.9    | 0.971     | 600 MPa, 300 s | 5 °C           | 5.5                  | \>6.2                | 5.9                   | TSAYE with overlay                          | Not studied                                                         | 302, at our limits                |
| \[9\] Ferreira 2024   | Guacamole, 14% fat                | 4.2    | 0.985     | 600 MPa, 180 s | 5 °C           | \>6.3                | \>6.2                | Not tested            | TSAYE with overlay                          | 60 d at 4 and 8 °C, no recovery                                     | 101, 102                          |
| \[9\] Ferreira 2024   | Guacamole, 14% fat                | 4.5    | 0.985     | 600 MPa, 180 s | 5 °C           | 6.1                  | 6.2                  | Not tested            | TSAYE with overlay                          | 60 d at 4 °C, no recovery. At 8 °C *L. mono.* countable from day 52 | 101, 102, at our limits           |
| \[10\] Quintero 2024  | Green salsa                       | 3.9    | 0.990     | 600 MPa, 120 s | 4 °C           | \>6.4                | \>6.4                | 6.2                   | TSAYE with overlay                          | Not studied                                                         | 202                               |
| \[10\] Quintero 2024  | Red salsa                         | 4.2    | 0.990     | 600 MPa, 120 s | 4 °C           | 6.2                  | 6.3                  | 5.4                   | TSAYE with overlay                          | 60 d at 4 and 8 °C, no growth                                       | 201, 203                          |
| \[10\] Quintero 2024  | Red salsa                         | 4.2    | 0.990     | 600 MPa, 90 s  | 4 °C           | 5.8                  | 5.8                  | 4.6                   | TSAYE with overlay                          | Not studied                                                         | 201, 203. Shorter than our hold   |
| \[12\] Nystrom 2025   | Corn and chile dairy dip, 14% fat | 4.6    | 0.970     | 600 MPa, 180 s | 4 °C           | 5.2                  | 5.8                  | 5.5                   | TSAYE with overlay                          | 42 d at 4 °C, *L. mono.* below 1.0 log from day 28                  | 303, if reformulated              |
| \[12\] Nystrom 2025   | Corn and chile dairy dip, 14% fat | 4.6    | 0.970     | 600 MPa, 300 s | 4 °C           | 5.9                  | \>6.1                | 5.9                   | TSAYE with overlay                          | Not studied                                                         | 303, if reformulated              |
| \[12\] Nystrom 2025   | Corn and chile dairy dip, 14% fat | 5.1    | 0.970     | 600 MPa, 180 s | 4 °C           | 3.9                  | 5.1                  | 4.5                   | TSAYE with overlay                          | At 4 °C *L. mono.* up 1.3 log by day 35, 1.8 log by day 42          | 303, at our limits                |
| \[12\] Nystrom 2025   | Corn and chile dairy dip, 14% fat | 5.1    | 0.970     | 600 MPa, 300 s | 4 °C           | 4.6                  | 5.8                  | 5.2                   | TSAYE with overlay                          | Not studied                                                         | 303, at our limits                |
| \[13\] Lindqvist 2026 | Guacamole                         | 4.3    | 0.985     | 600 MPa, 180 s | 5 °C           | 6.3                  | 6.6                  | 5.9                   | Overlay (selective also run)                | 7 d at 4 °C, recovery check only                                    | 101, 102                          |
| \[13\] Lindqvist 2026 | Black bean dip                    | 4.8    | 0.973     | 600 MPa, 180 s | 5 °C           | 4.9                  | 6.0                  | 5.4                   | Overlay (selective gave 6.0 for *L. mono.*) | 7 d at 4 °C, recovery check only                                    | 302                               |
| \[13\] Lindqvist 2026 | Cheese sauce                      | 5.4    | 0.974     | 600 MPa, 180 s | 5 °C           | 4.1                  | 5.1                  | 4.6                   | Overlay (selective gave 5.4 for *L. mono.*) | 7 d at 4 °C, recovery check only                                    | Context for 303                   |

References \[6\], a review article, and \[11\], a meta-regression of published studies, are not in the table. Some new studies also tested other holds, fat levels and a 20 °C start. Those results are used in Section 6 where they matter. For \[8\] to \[10\], \[12\] and \[13\], values are means of three lots (\[13\] four lots), with standard deviations of 0.1 to 0.3 log where the papers give them.

#### 6. Findings by product

**Figure 1.** Reduction of *L. monocytogenes* at 600 MPa for 180 s against pH, from Table 3. Below it, the pH of our products: pale bar is the specification, dark bar is lots run April 2025 to March 2026.

(picture: Chart of Listeria reduction against pH at 600 MPa for 180 seconds. Guacamole and hummus results sit above the 5-log target. Black bean dip at pH 4.8 and 4.9 and dairy corn dip at pH 5.1 sit below it.)

##### Guacamole (101, 102)

**Reduction.** Supported. At pH 4.5, the top of our range, *L. monocytogenes* was reduced by 6.1 log and *Salmonella* by 6.2 \[9\], and *E. coli* O157:H7 by 5.6 at 586 MPa \[2\]. This closes the Rev 1 gap on *L. monocytogenes* at pH 4.5.

**Storage to 45 days.** Supported at 4 °C and at 8 °C. Rev 1 had no 8 °C data. At pH 4.5 and 8 °C, *L. monocytogenes* stayed below 1.0 log through day 45, but two of three lots were still positive by enrichment, and it was countable at the next sampling on day 52 \[9\]. The 45-day code therefore has no spare time at 8 °C. Last year 16 of 52 lots were at pH 4.4 or higher, close to that condition. There are no storage data for *E. coli* O157:H7 at 8 °C.

##### Guacamole: can the code date go from 45 to 60 days?

**No, not at the current pH range.** The plan requires no outgrowth at 8 °C, and at pH 4.5 that fails after day 45.

**Table 4.** *L. monocytogenes* in HPP guacamole, 600 MPa for 180 s \[9\]. Log CFU/g, with enrichment positives out of three lots when below the detection limit

| **Storage**  | **Day 0**   | **Day 30**  | **Day 45**  | **Day 52**  | **Day 60**  |
|--------------|-------------|-------------|-------------|-------------|-------------|
| pH 4.2, 4 °C | \<1.0 (2/3) | \<1.0 (0/3) | \<1.0 (0/3) | \<1.0 (0/3) | \<1.0 (0/3) |
| pH 4.2, 8 °C | \<1.0 (2/3) | \<1.0 (0/3) | \<1.0 (0/3) | \<1.0 (0/3) | \<1.0 (0/3) |
| pH 4.5, 4 °C | 1.2         | \<1.0 (0/3) | \<1.0 (0/3) | \<1.0 (0/3) | \<1.0 (0/3) |
| pH 4.5, 8 °C | 1.2         | \<1.0 (2/3) | \<1.0 (2/3) | 1.4         | 2.3         |

The good 60-day result at 4 °C is not enough, because it assumes the cold chain never slips. A 60-day code would take both of these:

- **A lower pH limit.** The only level shown to hold for 60 days at 8 °C is pH 4.2. No level between 4.2 and 4.5 has been tested. Last year’s 52 lots ran from 4.24 to 4.47, so none would have met a limit of 4.2. With the lot-to-lot spread seen last year, the recipe target would need to be near pH 4.1. That is a noticeably different recipe, not a tighter check.

- **A challenge study on the Tres Olas recipe**, at its highest pH, at 4 and 8 °C and running past day 60. It should include *E. coli* O157:H7, for which there are no guacamole data past 45 days. The study authors also advise a challenge study. It could test whether a limit between 4.2 and 4.5 holds, if Sales wants to avoid a pH 4.2 recipe.

Quality is also close. At 4 °C, acceptability at day 60 was 6.3 at pH 4.2 and 6.1 at pH 4.5, against a cut-off of 6.0. Quality at 8 °C was not evaluated \[9\]. Whether a longer hold would prevent regrowth has not been tested.

##### Salsas and pico (201, 202, 203)

**Reduction.** Supported. The studies in Rev 1 loaded product at 20 °C. The new study loaded at 4 °C, as we do, and used a pressure-resistant strain of *E. coli* O157:H7 \[10\]. At 120 s it found 5.4 log in red salsa at pH 4.2 and 6.2 log in green salsa at pH 3.9. The other two pathogens were reduced by 6.2 log or more. We now use these figures in place of \[3\] and \[7\]. Pico de Gallo can run to pH 4.2, so its margin is 0.4 log. Salsa Roja (to 4.1) and Salsa Verde (to 4.0) fall between the two tested salsas.

**Storage.** Supported. No pathogen grew in red salsa at pH 4.2 in 60 days at 4 or 8 °C, and all were negative by enrichment from day 21 \[10\]. That covers the code dates on all three. Green salsa was not stored, but it is more acidic.

**Limit.** The hold should not go below 120 s. At 90 s *E. coli* O157:H7 fell by only 4.6 log at pH 4.2, and no lot reached 5 \[10\]. The same paper warns against assuming 5 log at 120 s above pH 4.2.

##### Hummus (301)

**Reduction.** Supported. Our limit of pH 4.7 sits between two studies that counted injured cells. *L. monocytogenes* was reduced by 5.6 log at pH 4.6 \[4\] and 5.1 log at pH 4.8 \[8\], which gives an estimate of about 5.3 at our limit. *Salmonella* and *E. coli* O157:H7 were reduced by 5.4 log or more. The margin is small, and the pH limit should not move up. Last year’s lots ran from 4.50 to 4.64.

**Storage.** Survivors declined over 45 days at 4 °C at pH 4.6 \[4\] and at pH 4.8 \[8\]. There are no data at 8 °C. The guacamole results show why this matters: 4 °C storage looked clean where 8 °C did not. This is now the main gap for hummus.

##### Black bean dip (302)

**Reduction at 180 s: not supported. This reverses Rev 1.**

- Rev 1 relied on 5.8 log at pH 4.7 \[5\], counted on selective agar only. Corrected by the 1.05 to 1.1 log measured in \[11\] and \[13\], that result becomes about 4.7.

- At our own limits, pH 4.9 and a_(w) 0.971, *L. monocytogenes* was reduced by 4.7 log in 180 s. None of the three lots reached 5 (4.5, 4.7, 4.9) \[8\].

- A separate laboratory found 4.9 log at pH 4.8 \[13\].

*E. coli* O157:H7 (5.2) and *Salmonella* (5.8) met the target at pH 4.9 \[8\]. *L. monocytogenes* is the problem. Eight of last year’s 18 lots were at pH 4.8 or above, where the shortfall was measured directly. The other ten, at pH 4.71 to 4.78, have no sound data showing 5 log.

**Reduction at 300 s: supported.** At pH 4.9 and a_(w) 0.971, 300 s gave 5.5 log for *L. monocytogenes*, 5.9 for *E. coli* O157:H7 and more than 6.2 for *Salmonella* \[8\]. No hold between 180 and 300 s was tested, and the authors warn against estimating one by proportion.

**Lowering the pH instead is not a safe shortcut.** The slope from chickpea dip predicts about 5.1 log at pH 4.7, but the corrected value from \[5\] at pH 4.7 is about 4.7. No study that counts injured cells has tested black bean dip below pH 4.8.

**Storage.** At 4 °C *L. monocytogenes* was level through day 30 (2.5 to 2.6 log), then reached 3.1 at day 45. The rise of 0.6 log is inside the 1-log criterion, but all three lots were rising \[8\]. There are no data at 8 °C and none after a 300-s hold. The 45-day code is not shown to meet the plan at 8 °C. As a precaution, we recommend a 30-day code until a study at 8 °C is done.

##### Street corn dip (303), new in this revision

Item 303 was launched in October 2025 on the cycle used for bean dip. One study matches it closely: a sour cream and cream cheese dip with corn and green chile, 14% fat, a_(w) 0.970 \[12\]. Its authors say dairy dips should not rely on guacamole or legume data.

**Reduction: not supported.** At pH 5.1 and 180 s, *L. monocytogenes* was reduced by 3.9 log and *E. coli* O157:H7 by 4.5 \[12\]. Last year’s lots ran from pH 4.96 to 5.06, where we estimate 4.0 to 4.3 for *L. monocytogenes*. Even at pH 4.8, the bottom of our range, the estimate is about 4.7.

**Storage: not supported.** At pH 5.1 and 4 °C, *L. monocytogenes* grew by 1.3 log by day 35, our code date \[12\]. That fails the criterion even with perfect refrigeration. There are no data at 8 °C.

**A longer hold does not fix it.** At pH 5.1, 300 s gave 4.6 log, and survivors would still be able to grow \[12\]. The meta-regression would predict just over 5 log for that condition, but it contains no dairy dips and ignores fat, so the measured value stands.

**What the evidence does support** is a more acidic recipe. At pH 4.6 and 14% fat, *L. monocytogenes* was reduced by 5.2 log in 180 s and 5.9 in 300 s. After 180 s, survivors declined and were below 1.0 log from day 28 to day 42 at 4 °C \[12\]. If the dip is reformulated we recommend:

- Maximum pH 4.6, which is below today’s minimum of 4.8. The authors call pH 4.6 the sour end of what people accept in this kind of dip.

- A maximum fat of 14%. The product sheet gives 14% without a limit. At 22% fat the same dip reached only 4.7 log at pH 4.6 and 180 s.

- A 300-s hold. At 180 s the margin is only 0.2 log.

- A challenge study on the Tres Olas recipe at 4 and 8 °C before relaunch. The study used one base recipe acidified with lactic acid. Ours has cotija and lime, and there are no 8 °C data for any dip of this type.

#### 7. Changes from Rev 1

**Table 5.** Rev 1 conclusions affected by the new papers

| **Rev 1 position**                                                   | **New evidence**                                                                                                                | **Rev 2 position**                                                    |
|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| Black bean dip supported at 180 s on 5.8 log \[5\]                   | Selective agar overstates reduction by about 1 log \[11, 13\]. Studies that count injured cells found 4.7 and 4.9 log \[8, 13\] | **Withdrawn.** Not supported at 180 s. Supported at 300 s             |
| Salsas and pico reduced by more than 5.8 log \[3\], \[7\]            | Cold-loaded salsa with a resistant strain gave 5.4 log at pH 4.2 \[10\]                                                         | Still supported, with a smaller margin. Storage is now shown directly |
| No 8 °C data for guacamole, and no *L. monocytogenes* data at pH 4.5 | Both now tested \[9\]                                                                                                           | 45 days supported at 4 and 8 °C. 60 days not supported                |
| Hummus supported on one study \[4\]                                  | Second study on both sides of our limit \[8\]                                                                                   | Still supported. 8 °C storage is now the main gap                     |
| No dairy product in the range                                        | Corn and chile dairy dip tested at our pH, fat and a_(w) \[12\]                                                                 | Street corn dip not supported as made today                           |

#### 8. Gaps and limits

- **No 8 °C storage data for hummus, black bean dip or dairy dip.** The plan requires 8 °C. This is the largest gap.

- **Black bean dip:** no storage data after a 300-s hold, and no sound reduction data below pH 4.8. The 300-s result comes from one study.

- **Street corn dip:** one study, one base recipe, with nothing between pH 4.6 and 5.1.

- **Guacamole:** nothing between pH 4.2 and 4.5, and no 8 °C storage data for *E. coli* O157:H7.

- **Loading temperature:** the product sheet has a maximum but no minimum. Lots went in as cold as 36 °F (2.2 °C), slightly colder than the 4 to 5 °C in the new studies. From the effect in \[10\], we expect this to cost less than 0.1 log. A minimum of 36 °F should be added to the specification.

- **Spores (outside this review):** QA should confirm that HA-07 covers item 303. It is less acidic than our other products. At pH up to 5.1 and a_(w) 0.970, it reaches the growth limits usually cited for non-proteolytic *C. botulinum* (about pH 5.0, a_(w) 0.97 and 3.3 °C). Those figures are general guidance and do not come from the papers reviewed here.

- **Literature in general:** a published study supports a process but does not replace data on the actual recipe. Where the margin is 0.5 log or less (203, 301, and 302 at 300 s), small recipe changes can matter.

#### 9. Conclusions

**Table 6.** Status of literature support, April 2026. Each product is judged at its highest pH and lowest a_(w)

| **Item** | **Product and cycle**                                                    | **5-log reduction (lowest result)** | **No outgrowth, 4 °C**                    | **No outgrowth, 8 °C**                              | **Main references**  |
|----------|--------------------------------------------------------------------------|-------------------------------------|-------------------------------------------|-----------------------------------------------------|----------------------|
| 101, 102 | Guacamole, 180 s, 45 d                                                   | Supported (5.6)                     | Supported                                 | Supported to day 45, none to spare. No O157:H7 data | \[2\], \[9\], \[13\] |
| 101, 102 | Guacamole, 180 s, **60 d** (proposed)                                    | Supported (5.6)                     | Supported for *L. mono.* and *Salmonella* | **Not supported**                                   | \[9\]                |
| 201      | Salsa Roja, 120 s, 60 d                                                  | Supported (5.4 at pH 4.2)           | Supported                                 | Supported                                           | \[10\]               |
| 202      | Salsa Verde, 120 s, 60 d                                                 | Supported (5.4 to 6.2)              | Supported by lower pH                     | Supported by lower pH                               | \[10\], \[7\]        |
| 203      | Pico de Gallo, 120 s, 30 d                                               | Supported (5.4)                     | Supported                                 | Supported                                           | \[10\]               |
| 301      | Hummus, 180 s, 45 d                                                      | Supported (5.1 at pH 4.8)           | Supported                                 | No data                                             | \[4\], \[8\]         |
| 302      | Black Bean Dip, **180 s**, 45 d (current)                                | **Not supported** (4.7)             | Within limit, rising after day 30         | No data                                             | \[8\], \[13\]        |
| 302      | Black Bean Dip, **300 s**, 30 d (recommended)                            | Supported (5.5)                     | No data at 300 s. At 180 s within limit   | No data                                             | \[8\]                |
| 303      | Street Corn Dip, 180 s, 35 d (current)                                   | **Not supported** (3.9)             | **Not supported**                         | No data, not expected to be better                  | \[12\]               |
| 303      | Street Corn Dip, pH 4.6 or below, fat 14% or below, 300 s (reformulated) | Supported (5.9)                     | Supported after 180 s                     | No data                                             | \[12\]               |

**Table 7.** Recommended actions, for decision by the PCQI

| **Item**      | **Action**                                                                                                                                                                  | **When**                                                                                        |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| 303           | Stop production at the current recipe and cycle. Reformulate and complete a challenge study before relaunch, as set out in Section 6                                        | Before the next run                                                                             |
| 302           | Change the hold from 180 to 300 s. Do not run at 180 s. Use a 30-day code until 8 °C data exist                                                                             | Before the next run                                                                             |
| 302, 303      | Decide and record what to do with product already made that is still within code                                                                                            | Now                                                                                             |
| 301, 302      | Run storage challenge studies with *L. monocytogenes* at 4 and 8 °C, at the top of the pH range and at the cycle used                                                       | Start as soon as a laboratory is booked. Storage alone takes at least 45 days for a 45-day code |
| 101, 102      | Keep 45 days. Do not move to 60 without a lower pH limit and a challenge study                                                                                              | Standing                                                                                        |
| 201, 202, 203 | No change. Do not go below 120 s or above pH 4.2                                                                                                                            | Standing                                                                                        |
| All           | Reanalyze PC-2 for the changes above (21 CFR 117.160 and 117.170). Add a fat limit for 303 and a minimum loading temperature to the product sheet. Confirm HA-07 covers 303 | Before the changed products ship                                                                |

At the next review, check first for 8 °C storage data on legume and dairy dips.

#### 10. References

\[1\] Adeyemi, F., & Lindqvist, A. (2014). High pressure inactivation of *Listeria monocytogenes* and *Salmonella* in guacamole. *J. Appl. Food Preserv.*, 38, 112–120.

\[2\] Brandt, K., Moreau, S., & Tan, W. (2016). Inactivation of *Escherichia coli* O157:H7 in avocado products by high pressure processing and survival during refrigerated storage. *Int. Lett. Food Microbiol.*, 61, 45–53.

\[3\] Teixeira, R., & Gallo, P. (2017). Pressure treatment of fresh tomato salsa: pathogen reduction and quality. *J. Appl. Food Preserv.*, 41, 301–309.

\[4\] Haddad, N., Weiss, J., & Romero, C. (2018). High pressure processing of hummus for control of vegetative pathogens. *Ann. Nonthermal Process.*, 9, 77–86.

\[5\] Kowalczyk, M., & Reyes, D. (2019). Validation of a 600 MPa process for refrigerated black bean dip. *J. Appl. Food Preserv.*, 43, 188–195.

\[6\] Sørensen, H. (2012). Acidity, water activity and the pressure resistance of vegetative bacteria: a review. *Ann. Nonthermal Process.*, 3, 1–22.

\[7\] Ito, T., & Brandt, K. (2021). Shiga toxin-producing *E. coli* in high pressure processed tomatillo salsa. *Int. Lett. Food Microbiol.*, 79, 210–217.

\[8\] Abboud, R., Castellano, P., & Whitlock, D. (2023). Pressure inactivation of three pathogens in chickpea and black bean dips: effect of pH and hold time. *Int. Lett. Food Microbiol.*, 88, 305–307.

\[9\] Ferreira, L., Osei, K., & Hartmann, J. (2024). Fate of *Listeria monocytogenes* and *Salmonella* in high pressure processed guacamole during 60 days at 4 and 8 °C. *J. Appl. Food Preserv.*, 48, 61–63.

\[10\] Quintero, S., Bell, A., & Mohr, F. (2024). Short pressure holds for fresh red and green salsas: initial temperature and pH determine the margin for *E. coli* O157:H7. *Ann. Nonthermal Process.*, 15, 142–143.

\[11\] Yamane, H., Rossi, M., & Petrov, D. (2025). Meta-regression of high pressure inactivation of *Listeria monocytogenes* in acid and acidified foods. *Food Saf. Model.*, 7, 19–21.

\[12\] Nystrom, E., Prakash, V., Dube, T., & Keller, A. (2025). Milkfat and pH govern pressure resistance of *Listeria monocytogenes* in dairy-based savory dips. *Ann. Nonthermal Process.*, 16, 211–213.

\[13\] Lindqvist, A., & Okafor, C. (2026). Selective agar overstates pathogen reduction in pressure-treated dips and guacamole. *Int. Lett. Food Microbiol.*, 97, 14–15.

#### Revision history and sign-off

| **Rev** | **Date**       | **Change**                                                                                                                                               | **By**    |
|---------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| 0       | April 20, 2020 | First issue (guacamole and salsas)                                                                                                                       | H. Clark  |

… (the rest is in the original file)
