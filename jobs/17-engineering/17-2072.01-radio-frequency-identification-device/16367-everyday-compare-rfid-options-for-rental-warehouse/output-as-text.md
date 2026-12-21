# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RFID\_Options\_Comparison\_ATL-01.docx

[Open the file](output/RFID_Options_Comparison_ATL-01.docx) · Word document, 300 KB

**For:** Jean Hollis, President **From:** Kwame Kelly **Date:** February 13, 2026  
**Decision needed:** Thursday, February 19, 2026 **Set against:** Requirements RFID-REQ-01, version 1.0

#### 1. Recommendation

**I recommend Option 3: one read zone in Bay A for outbound prep and one in Bay B for returns, with three handhelds in support.** It meets all seven requirements and has the lowest five-year cost. It confirms a standard 1,200-piece order in about 13 minutes, against 82 today, and puts nothing at the dock doors.

If you agree, please approve a one-off cost of **\$53,507** before sales tax, so that orders can be placed on Monday, March 2. Of this, \$42,878 goes to suppliers and \$10,629 is our own crew’s time to fit the tags.

Option 1, handhelds only, also meets every requirement and is a sound second choice. Option 2, portals at the doors, misses the required read rate and cannot be recommended as it stands. One point needs care: the read zone was tried only in Bay A, and it passed by a narrow margin. I therefore recommend a test in each bay before barcodes are switched off (section 7).

Table 1. The options at a glance

|                                   | **Barcodes (today)** | **Option 1 Handhelds** | **Option 2 Dock portals** | **Option 3 Read zones** |
|-----------------------------------|----------------------|------------------------|---------------------------|-------------------------|
| Where the fixtures go             | None                 | None                   | Doors 1, 2, 3 and 4       | Bay A and Bay B         |
| Handhelds, including one spare    | –                    | 5                      | 3                         | 3                       |
| Meets all seven requirements?     | No                   | Yes                    | **No**                    | Yes                     |
| Pieces read at first pass         | Not measured         | 99.2%                  | 94.3%                     | 98.9%                   |
| Standard order, crew of two       | 82 min               | 29 min                 | 28 min                    | 13 min                  |
| Crew hours a year                 | 1,273                | 450                    | 432                       | 207                     |
| One-off cost                      | –                    | \$43,295               | \$64,281                  | \$53,507                |
| **Five-year cost, present value** | **\$158,657**        | **\$126,071**          | **\$151,676**             | **\$108,437**           |
| **Weighted score, out of 5**      | **2.35**             | **4.15**               | **2.70**                  | **4.45**                |

#### 2. What is the same under every option

**How it works.** Each piece carries a small tag with no battery. A reader picks up many tags at once by radio, without anyone finding and facing a label. The reader can be a handheld, a **portal** (a fixed reader at a dock door), or a **read zone** (a marked square with a fixed reader above it). Each read is posted to the order in LoadLedger as out or in.

Two measures matter. The **first-pass read rate** is the share of pieces read before anyone goes back for a missed one. A **stray read** is a tag picked up that is not part of the load.

Table 2. Tags and tagging time

| **Class**                  | **Tag**              | **How it is fixed**  | **Pieces** | **Crew hours** |
|----------------------------|----------------------|----------------------|------------|----------------|
| Road cases and carts       | T-110 hard tag       | Rivet or epoxy       | 1,132      | 25             |
| Lighting                   | T-110 hard tag       | Rivet or epoxy       | 2,564      | 57             |
| Rigging, truss and staging | T-110 hard tag       | Rivet or epoxy       | 1,214      | 27             |
| Video and projection       | T-220 flexible label | Adhesive             | 893        | 20             |
| Audio                      | T-220 flexible label | Adhesive             | 765        | 17             |
| Cable and looms            | T-320 cable-tie tag  | Tie around the cable | 8,622      | 192            |
| Soft goods and drape       | T-510 textile tag    | Sewn or heat sealed  | 1,024      | 23             |
| **All classes**            |                      |                      | **16,214** | **360**        |

**Tags.** Every active piece worth \$25 or more gets one tag: 16,214 pieces. With 5% spares and full packs we buy 17,400 tags for \$13,001. These are the lowest-priced tags that read well enough and stayed on in the trial. Cheaper labels tried on lighting, audio, cable, rigging and cases tore, lifted or were scraped off.

**Crew for tagging (Ruben).** Two people at 30 hours a week each, from **Monday, March 23 to Friday, May 1**. That is 360 crew hours at 45 pieces an hour, or 2,700 pieces a week. About 14 pieces are left for Monday, May 4. Nothing can be tagged before March 23, when the tags arrive. Gear that is out on shows is tagged as it returns through Bay B. The workbook has a week-by-week plan.

#### 3. The three options in our building

##### Option 1: Handhelds only (\$43,295)

[TABLE]

##### Option 2: Portals at the dock doors (\$64,281)

[TABLE]

##### Option 3: Read zones in the bays (\$53,507)

[TABLE]

Plans are indicative; curtain positions are to be set with Piedmont. The equipment for each door or bay is the set proven in the trial.

#### 4. How each option meets the requirements

Table 3. The seven mandatory requirements

| **Requirement**                                                    | **Barcodes (today)**      | **Option 1 Handhelds**         | **Option 2 Dock portals**              | **Option 3 Read zones**        |
|--------------------------------------------------------------------|---------------------------|--------------------------------|----------------------------------------|--------------------------------|
| **M1** Read rate: 98.5% overall, 97.0% in every class              | Not measured in the trial | Met: 99.2%, lowest class 99.0% | **Not met: 94.3%, lowest class 91.5%** | Met: 98.9%, lowest class 98.7% |
| **M2** 1,200 pieces, crew of two, 45 min                           | **Not met: 82 min**       | Met: 29 min                    | Met: 28 min                            | Met: 13 min                    |
| **M3** Stray reads: 1.0% or less                                   | Does not apply            | Met: 0.2%                      | Met: 0.7%                              | Met: 0.3%                      |
| **M4** Posts to the right order through the LoadLedger RFID module | **Not met**               | Met                            | Met                                    | Met                            |
| **M5** FCC certified, 36 dBm or less                               | Does not apply            | Met\*                          | Met: 35.2 dBm\*                        | Met: 34.8 dBm\*                |
| **M6** One-off cost: \$75,000 or less                              | –                         | Met: \$43,295                  | Met: \$64,281                          | Met: \$53,507                  |
| **M7** In service by June 1                                        | In service                | Met: from May 12               | Met: from May 18                       | Met: from May 12               |

\*All three options use the handheld, which is certified as a unit with its built-in antenna. Piedmont should confirm the antenna’s gain in writing with the order (6 dBi or less at the 30 dBm trial setting).

**Why the portals miss M1.** They fall short in three classes: cable (91.5%), rigging (94.7%) and lighting (96.1%). Cable is half of everything we ship. Most misses were coiled cable at the bottom of closed trunks and steel boxes of rigging. More power is not the answer, as the portals already run close to the legal limit. On a standard order about 69 pieces would be left to find by hand at the door, after the cases are latched. The figure is about 13 for the read zone and 9 for handhelds.

#### 5. Scores

Table 4. Scores from 1 (poor) to 5 (excellent)

| **Criterion**               | **Weight** | **Today** | **Opt. 1** | **Opt. 2** | **Opt. 3** | **Main reason**                                                                         |
|-----------------------------|------------|-----------|------------|------------|------------|-----------------------------------------------------------------------------------------|
| Read accuracy               | 25%        | 3         | 5          | 1          | 4          | Handhelds and zones pass M1; handhelds by more. Portals miss both parts of it.          |
| Speed and labor             | 20%        | 1         | 4          | 4          | 5          | Time for the standard order: 29, 28 and 13 minutes.                                     |
| Five-year cost              | 25%        | 2         | 4          | 3          | 5          | Saving on barcodes: 21%, 4% and 32%.                                                    |
| Effect on dock and building | 10%        | 5         | 5          | 2          | 4          | Portals put steel at all four working doors. Zones are overhead, away from forks.       |
| Reliance on the operator    | 10%        | 2         | 2          | 4          | 4          | Handheld results vary with the person. Portals and zones depend far less on technique.  |
| Room to grow                | 10%        | 2         | 4          | 3          | 4          | Handhelds suit trucks and a new store. Zones keep that and leave room for more readers. |
| **Weighted score**          | **100%**   | **2.35**  | **4.15**   | **2.70**   | **4.45**   |                                                                                         |

The first three criteria are scored by fixed rules on the measured figures; the last three are my judgment. The rules are in the workbook. Today’s accuracy was not measured, so its 3 is a placeholder; even a 5 would leave barcodes well below Options 1 and 3. Option 3 is well clear of Option 2. Its lead over Option 1 is smaller, but no one-point change in a single score would reverse it.

#### 6. Costs

These follow Deepa’s costing basis: five years, 2025 volumes held flat, labor at \$29.50 an hour and a 7% discount rate. Present value states the five years of cost in today’s money.

Table 5. Costs before sales tax

|                                         | **Barcodes (today)** | **Option 1 Handhelds** | **Option 2 Dock portals** | **Option 3 Read zones** |
|-----------------------------------------|----------------------|------------------------|---------------------------|-------------------------|
| One-off cost                            | –                    | \$43,295               | \$64,281                  | \$53,507                |
| Support, subscriptions and tags, a year | \$1,150              | \$6,900                | \$8,558                   | \$7,298                 |
| Crew time, a year                       | \$37,545             | \$13,288               | \$12,757                  | \$6,099                 |
| Five-year total, undiscounted           | \$193,475            | \$144,236              | \$170,855                 | \$120,491               |
| **Five-year total, present value**      | **\$158,657**        | **\$126,071**          | **\$151,676**             | **\$108,437**           |
| Saved against barcodes, present value   | –                    | \$32,587               | \$6,981                   | \$50,221                |

Figure 1. Five-year cost at present value

(picture: Stacked bars of five-year present value for barcodes and the three options)

**The saving is crew time.** Option 3 releases about 1,066 crew hours a year. This becomes money only if the hours are taken out of the schedule or put to other work. Counting cash paid out alone, staying with barcodes would be cheapest and Option 1 would cost about \$12,000 less than Option 3.

**With crew time counted, Option 3 stays the cheapest in every other case tested.** These include volume 20% higher or lower, and tagging at 30 pieces an hour instead of 45. If the zones took twice as long per piece as in the trial, it would be level with Option 1.

No saving from fewer lost pieces is counted. Last year’s replacement bill was real, and a reliable record of what left and what came back should help to reduce it.

#### 7. Why Option 3, and what it depends on

**Why not Option 2.** It misses M1, costs the most of the three, and takes the most from the dock. It saves no useful time over handhelds, because the minutes gained at the door are lost finding unread pieces. Even if the portals read at 98.5%, Option 2 would still cost about \$11,600 more than Option 3 over five years. Its door enclosures take nine weeks to arrive, so installation would fall on May 5 to 8, in our busiest season.

**Why not Option 1.** It had the best read rate and the lowest one-off cost, and it needs no building work. But the crew must sweep every cart by hand, so it uses more than twice the crew hours of Option 3. The \$10,212 extra for Option 3 is recovered in about a year and a half. Handheld results also vary with the person. If you prefer the lowest outlay and least change to the building, this is the option to take.

**What Option 3 depends on:**

- **A test in each bay before barcodes stop.** The zone read 98.9% against 98.5% needed. With a trial of this size, the true figure could lie about half a point either way. Nothing was tried in Bay B, by zone or by handheld. Each bay should show 98.5% overall and 97.0% in every class on our own gear. Bay B can be tried from April 10, while tagging continues. If it falls short, returns can be read by handheld while Piedmont retunes it. One more handheld would make that permanent, at \$2,845 and \$511 a year.

- **Loading only confirmed carts.** The zone confirms gear in the bay, not at the door. Anything added at the dock must be read with the Bay A handheld.

- **A fallback if a zone fails.** The bay’s handheld and the spare give two working positions, at about 29 minutes for a standard order. That is still within the limit.

- **Truss and small items from us.** The truss and clamps for both bays come out of our own stock for good; Ruben should confirm that we can spare them. Rivets, epoxy and thread for the tags are not in any quote or in these costs.

Table 6. Dates for Option 3

| **Date (2026)**  | **Step**                                                                                  |
|------------------|-------------------------------------------------------------------------------------------|
| Thu, February 19 | Decision                                                                                  |
| Mon, March 2     | Orders placed. Tag artwork must be approved by now. Piedmont’s prices lapse on March 20   |
| Mon, March 23    | Tags, handhelds and printer arrive. Tagging starts                                        |
| April 6 to 9     | Reader equipment arrives on April 6; zones installed April 7 to 9, one bay at a time      |
| From April 10    | First tests in Bay A and Bay B with tagged gear                                           |
| Mon, May 4       | Tagging finished                                                                          |
| May 5 to 11      | Acceptance test in both bays                                                              |
| Mon, May 18      | Suggested start. May 12 is possible, but our busiest day in 2025 fell in that week of May |
| Mon, June 1      | Required date: two weeks in hand                                                          |

#### Annex. Settings for Steven and the installer

| **Read point**            | **Power at reader** | **Session and mode** | **Cable**            | **Radiated power (limit 36 dBm)** |
|---------------------------|---------------------|----------------------|----------------------|-----------------------------------|
| Handheld (Options 1 to 3) | 30 dBm              | S1                   | Built-in antenna     | Gain to be confirmed              |
| Portal (Option 2)         | 30 dBm              | S2, dense reader     | 2 x 15 ft, 2 x 35 ft | 35.2 and 34.4 dBm                 |
| Read zone (Option 3)      | 30 dBm              | S2, dense reader     | 6 x 25 ft            | 34.8 dBm                          |

These are the trial settings. The fixed readers can be turned up to 31.5 dBm, which would break the limit on a 15 ft cable, so the installer should lock them at 30 dBm.

## RFID\_Options\_Costing\_ATL-01.xlsx

[Open the file](output/RFID_Options_Costing_ATL-01.xlsx) · Excel workbook, 79 KB

**Sheet: Summary**

| RFID options for ATL-01: costing summary |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is a formula. Change the blue cells on Inputs and Prices and the result follows. |   |   |   |   |
|   | Continue with barcodes | Option 1: Handhelds only | Option 2: Dock portals | Option 3: Read zones |
| Cost |   |   |   |   |
| One-off cost (year 0) | 0 | 43295.2 | 64281.2 | 53507.2 |
| Support, subscriptions and tags, per year | 1150 | 6900.04 | 8558.04 | 7298.04 |
| Crew time, per year | 37545 | 13288.1 | 12756.8 | 6098.72 |
| Total annual cost | 38695 | 20188.1 | 21314.8 | 13396.8 |
| Five-year total, undiscounted | 193475 | 144236 | 170855 | 120491 |
| Five-year total, present value | 158657 | 126071 | 151676 | 108437 |
| Present value saved against barcodes |   | 32586.7 | 6981.06 | 50220.7 |
| Performance |   |   |   |   |
| First-pass read rate, overall | not measured | 0.9924 | 0.9428 | 0.9892 |
| First-pass read rate, lowest class | not measured | 0.99 | 0.915 | 0.9867 |
| Stray reads | - | 0.0017 | 0.0067 | 0.0028 |
| Standard order, minutes (crew of two) | 82 | 29.0218 | 27.8614 | 13.3199 |
| Crew hours per year | 1272.71 | 450.444 | 432.434 | 206.736 |
| Weighted score, out of 5 | 2.35 | 4.15 | 2.7 | 4.45 |
| Requirements |   |   |   |   |
| M1 read rate | - | Met | NOT MET | Met |
| M2 standard order time | NOT MET | Met | Met | Met |
| M3 stray reads | - | Met | Met | Met |
| M4 posts through LoadLedger RFID module | NOT MET | Met | Met | Met |
| M5 FCC certified and within 36 dBm | - | Met | Met | Met |
| M6 one-off cost | - | Met | Met | Met |
| M7 in service by June 1, 2026 | - | Met | Met | Met |
| Checks (all should read OK) |   |   |   |   |
| Pieces out agree with the export total of 279,700 | OK |   |   |   |
| Pieces in agree with the export total of 279,052 | OK |   |   |   |
| Pieces in scope by tag equal pieces in scope on the export | OK |   |   |   |
| What-if base case agrees with the five-year result | OK |   |   |   |
| Score weights add to 100% | OK |   |   |   |
| Each class has one chosen tag | OK |   |   |   |
| Fixed readers within the six the switch supports | OK |   |   |   |
| Sheet order: Inputs, Prices and Tags feed One-off and Annual, which feed Five-year. Reads and time turns the trial log into read rates and crew hours. The last three sheets are the source data as received. |   |   |   |   |

**Sheet: Inputs**

| Inputs and option set-up |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = typed input. Black = formula. Source of each input is in the last column. |   |   |   |   |
| Costing basis |   |   |   |   |
| Item | Value |   |   | Source |
| Scope: minimum unit replacement value | 25 |   |   | RFID-REQ-01, section 2 |
| Labor rate per hour, fully burdened | 29.5 |   |   | Deepa's basis, item 4 |
| Discount rate | 0.07 |   |   | Deepa's basis, item 2 |
| Tag spares | 0.05 |   |   | Deepa's basis, item 5 |
| Replacement tags each year, share of initial tag spend | 0.04 |   |   | Deepa's basis, item 5 |
| Tags fitted per person-hour, including linking | 45 |   |   | Deepa's basis, item 6 (Ruben's trial figure) |
| Support on existing barcode scanners, per year | 1150 |   |   | Deepa's basis, item 10 |
| Crew time from the trial (person-seconds) |   |   |   |   |
| Barcode scan, per piece | 8.2 |   |   | Trial, Timings sheet |
| Handheld RFID, per piece | 2.6 |   |   | Trial, Timings sheet |
| Dock portal, per piece | 0.5 |   |   | Trial, Timings sheet |
| Read zone, per piece | 0.9 |   |   | Trial, Timings sheet |
| Resolve one unread piece, any RFID approach | 40 |   |   | Trial, Timings sheet |
| Requirement limits |   |   |   |   |
| M1 first-pass read rate, overall | 0.985 |   |   | RFID-REQ-01, M1 |
| M1 first-pass read rate, every class | 0.97 |   |   | RFID-REQ-01, M1 |
| M2 standard order, pieces | 1200 |   |   | RFID-REQ-01, M2 |
| M2 crew | 2 |   |   | RFID-REQ-01, M2 |
| M2 limit, minutes | 45 |   |   | RFID-REQ-01, M2 |
| M3 stray reads, share of pieces present | 0.01 |   |   | RFID-REQ-01, M3 |
| M5 limit, dBm EIRP | 36 |   |   | RFID-REQ-01, M5 |
| M6 limit, one-off cost | 75000 |   |   | RFID-REQ-01, M6 |
| M7 order date | 2026-03-02 |   |   | RFID-REQ-01, M7 |
| M7 in service by | 2026-06-01 |   |   | RFID-REQ-01, M7 |
| M7 tagging crew, people | 2 |   |   | RFID-REQ-01, M7 |
| M7 tagging hours per person per week | 30 |   |   | RFID-REQ-01, M7 |
| Tag survival needed, of 40 fitted | 39 |   |   | RFID-REQ-01, section 4 |
| Option set-up (sets the quantities) |   |   |   |   |
| Item | Option 1 | Option 2 | Option 3 | Reason |
| Bays | 2 | 2 | 2 | Bay A (outbound prep) and Bay B (returns check-in) |
| Handheld working positions per bay | 2 | 1 | 1 | RFID-REQ-01, section 4 |
| Spare handhelds | 1 | 1 | 1 | RFID-REQ-01, section 4 |
| Handhelds, total | 5 | 3 | 3 | Positions x bays + spare |
| Dock portals | 0 | 4 | 0 | Doors 1 to 4. Any door may be used in either direction on the same day |
| Read zones | 0 | 0 | 2 | One in Bay A (Out), one in Bay B (In) |
| Fixed read points, total | 0 | 4 | 2 | One fixed reader each. Existing switch supports up to six |
| New data drops | 0 | 4 | 0 | Plan A-102: none on the dock wall; two in each bay, about 2 ft from the square |
| Label printers | 1 | 1 | 1 | Deepa's basis, item 7 |
| Equipment for ONE read point (as proven in the January trial) |   |   |   |   |
| Item | Per portal | Per zone |   | Source |
| RX-400  Fixed reader, 4 ports | 1 | 0 |   | Trial, Setup sheet |
| RX-800  Fixed reader, 8 ports | 0 | 1 |   | Trial, Setup sheet |
| AN-9C  Antenna, circular, 9 dBic, bracket included | 4 | 6 |   | Trial, Setup sheet |
| CX-15  Low-loss coax, 15 ft | 2 | 0 |   | Trial, Setup sheet |
| CX-25  Low-loss coax, 25 ft | 0 | 6 |   | Trial, Setup sheet |
| CX-35  Low-loss coax, 35 ft | 2 | 0 |   | Trial, Setup sheet |
| EN-10  Dock door protective enclosures, weighted base | 1 | 0 |   | Trial, Setup sheet |
| PE-2  Photo-eye kit for direction of travel | 1 | 0 |   | Trial, Setup sheet |
| AC-4  RF absorber curtain panel, 4 ft x 10 ft | 0 | 4 |   | Trial, Setup sheet |
| SL-3  Stack light, red/amber/green | 1 | 1 |   | Trial, Setup sheet |
| Zone truss and clamps come from our own stock, as in the trial, so no purchase is included. Rivets, epoxy and thread for fitting tags are not in any quote and are not costed. |   |   |   |   |

**Sheet: Prices**

| Unit prices from the three price documents |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| US dollars before sales tax. Copied as quoted. |   |   |   |   |   |   |
| Item | Description | Unit price | Basis | Lead time (weeks) |   | Source |
| Equipment and annual service |   |   |   |   |   |   |
| RH-45 | Integrated UHF RFID handheld computer, battery and charger | 2845 | each | 3 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| RH-45-SVC | Service contract, per handheld | 295 | per year |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| RX-400 | Fixed reader, 4 ports | 1495 | each | 5 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| RX-400-SUP | Support and firmware, per RX-400 | 190 | per year |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| RX-800 | Fixed reader, 8 ports | 2180 | each | 5 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| RX-800-SUP | Support and firmware, per RX-800 | 230 | per year |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| AN-9C | Antenna, circular, 9 dBic, bracket included | 168 | each | 3 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| CX-15 | Low-loss coax, 15 ft | 44 | each | 2 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| CX-25 | Low-loss coax, 25 ft | 58 | each | 2 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| CX-35 | Low-loss coax, 35 ft | 72 | each | 2 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| EN-10 | Dock door protective enclosures, weighted base | 1180 | pair | 9 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| PE-2 | Photo-eye kit for direction of travel | 240 | each | 3 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| AC-4 | RF absorber curtain panel, 4 ft x 10 ft | 320 | each | 4 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| SL-3 | Stack light, red/amber/green | 185 | each | 3 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| PX-4 | RFID label printer/encoder, desktop | 2490 | each | 3 |   | Piedmont PD-26-0187, Feb 3, 2026 |
| PX-4-SVC | Service contract, printer | 225 | per year |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| Installation and training |   |   |   |   |   |   |
| IN-MOB | Mobilization, fixed-reader work | 900 | per project |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| IN-DP | Install, connect and tune one dock door portal (1 working day) | 1450 | each |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| IN-RZ | Install, connect and tune one overhead read zone (1.5 working days) | 1850 | each |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| TR-1 | Operator training and handheld setup, half day on site | 750 | per project |   |   | Piedmont PD-26-0187, Feb 3, 2026 |
| LoadLedger RFID Module |   |   |   |   |   |   |
| LL-SUB | RFID Module subscription, per warehouse | 3600 | per year |   |   | LoadLedger 2026 price sheet |
| LL-SEAT | Mobile seat, per handheld including spares | 216 | per year |   |   | LoadLedger 2026 price sheet |
| LL-PT | Fixed read point, per door or zone | 480 | per year |   |   | LoadLedger 2026 price sheet |
| LL-SET | Module setup | 2200 | once |   |   | LoadLedger 2026 price sheet |
| LL-PTSET | Fixed read point setup, per read point | 650 | once |   |   | LoadLedger 2026 price sheet |
| Cabling |   |   |   |   |   |   |
| DROP | New PoE+ data drop, installed | 340 | each |   |   | Deepa's costing basis, item 9 |
| Tags, Tucker Label TL-4412, February 4, 2026. The price bracket is set by the quantity of each tag ordered. |   |   |   |   |   |   |
| Tag | Name | 500 to 2,499 | 2,500 to 4,999 | 5,000 and up | Pack | Construction |
| T-110 | Ferro-Hard 52 | 1.46 | 1.28 | 1.12 | 100 | Hard on-metal tag. Rivet or epoxy |
| T-220 | FlexMetal 70 | 0.74 | 0.63 | 0.57 | 500 | Flexible on-metal label. Adhesive |
| T-310 | CableFlag 60 | 0.34 | 0.29 | 0.25 | 500 | Cable flag label. Wrap and stick |
| T-320 | TieTag 100 | 0.69 | 0.58 | 0.51 | 100 | Molded cable-tie tag, releasable |
| T-410 | DuraLabel 96 | 0.27 | 0.21 | 0.17 | 500 | Laminated label. Not for metal |
| T-510 | SewTag 75 | 0.96 | 0.84 | 0.77 | 100 | Textile tag. Sewn or heat sealed |
| Minimum order of any one tag |   | 500 |   |   |   |   |

**Sheet: Tags**

| Tag choice, quantities and cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One tag for each piece in scope. The same tags are used under every option. |   |   |   |   |   |   |   |   |
| A. Choice: lowest-priced trial tag that met the class minimum with the handheld and had at least 39 of 40 survive |   |   |   |   |   |   |   |   |
| Class | Tag | Handheld rate | Survived of 40 | Price, first bracket | Rate met? | Survival met? | Chosen? | Key |
| LF | T-110 | 0.9944 | 40 | 1.46 | Yes | Yes | CHOSEN | LF |
| LF | T-220 | 0.9833 | 33 | 0.74 | Yes | No | - |   |
| VP | T-110 | 0.9933 | 40 | 1.46 | Yes | Yes | - |   |
| VP | T-220 | 0.9933 | 40 | 0.74 | Yes | Yes | CHOSEN | VP |
| AU | T-220 | 0.995 | 40 | 0.74 | Yes | Yes | CHOSEN | AU |
| AU | T-410 | 0.96 | 37 | 0.27 | No | No | - |   |
| CB | T-310 | 0.9783 | 31 | 0.34 | Yes | No | - |   |
| CB | T-320 | 0.99 | 40 | 0.69 | Yes | Yes | CHOSEN | CB |
| RG | T-110 | 0.99 | 39 | 1.46 | Yes | Yes | CHOSEN | RG |
| RG | T-220 | 0.9433 | 27 | 0.74 | No | No | - |   |
| SD | T-510 | 0.995 | 40 | 0.96 | Yes | Yes | CHOSEN | SD |
| CS | T-110 | 1 | 40 | 1.46 | Yes | Yes | CHOSEN | CS |
| CS | T-220 | 0.9933 | 35 | 0.74 | Yes | No | - |   |
| The order of price between rival tags is the same in every quantity bracket, so the first bracket is enough to choose on. |   |   |   |   |   |   |   |   |
| B. Pieces in scope and fitting hours, by class |   |   |   |   |   |   |   |   |
| Class | Code | Tag | Pieces in scope | Fitting hours | Fitting labor |   |   |   |
| Lighting fixtures &amp; control | LF | T-110 | 2564 | 56.9778 | 1680.84 |   |   |   |
| Video &amp; projection | VP | T-220 | 893 | 19.8444 | 585.411 |   |   |   |
| Audio | AU | T-220 | 765 | 17 | 501.5 |   |   |   |
| Cable &amp; looms | CB | T-320 | 8622 | 191.6 | 5652.2 |   |   |   |
| Rigging, truss &amp; staging | RG | T-110 | 1214 | 26.9778 | 795.844 |   |   |   |
| Soft goods &amp; drape | SD | T-510 | 1024 | 22.7556 | 671.289 |   |   |   |
| Road cases &amp; carts | CS | T-110 | 1132 | 25.1556 | 742.089 |   |   |   |
| All classes |   |   | 16214 | 360.311 | 10629.2 |   |   |   |
| C. Order quantities and cost, by tag |   |   |   |   |   |   |   |   |
| Tag | Pieces | With spares | Pack | Packs | Order quantity | Unit price | Amount |   |
| T-110  Ferro-Hard 52 | 4910 | 5155.5 | 100 | 52 | 5200 | 1.12 | 5824 |   |
| T-220  FlexMetal 70 | 1658 | 1740.9 | 500 | 4 | 2000 | 0.74 | 1480 |   |
| T-310  CableFlag 60 | 0 | 0 | 500 | 0 | 0 | 0 | 0 |   |
| T-320  TieTag 100 | 8622 | 9053.1 | 100 | 91 | 9100 | 0.51 | 4641 |   |
| T-410  DuraLabel 96 | 0 | 0 | 500 | 0 | 0 | 0 | 0 |   |
| T-510  SewTag 75 | 1024 | 1075.2 | 100 | 11 | 1100 | 0.96 | 1056 |   |
| Total | 16214 |   |   |   | 17400 |   | 13001 |   |

**Sheet: Reads and time**

| First-pass read rates, stray reads and crew time |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked from the run log on Trial runs. Voided runs R051 and R129 are excluded; their repeats are in. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Totals by class, tag and read approach |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Tag | Handheld: present | Handheld: read | Handheld: stray | Portal: present | Portal: read | Portal: stray | Zone: present | Zone: read | Zone: stray | Handheld rate | Portal rate | Zone rate |
| LF | T-110 | 180 | 179 | 1 | 180 | 173 | 2 | 180 | 178 | 0 | 0.9944 | 0.9611 | 0.9889 |
| LF | T-220 | 180 | 177 | 0 | 180 | 168 | 2 | 180 | 176 | 1 | 0.9833 | 0.9333 | 0.9778 |
| VP | T-110 | 150 | 149 | 0 | 150 | 147 | 6 | 150 | 149 | 0 | 0.9933 | 0.98 | 0.9933 |
| VP | T-220 | 150 | 149 | 1 | 150 | 146 | 1 | 150 | 148 | 0 | 0.9933 | 0.9733 | 0.9867 |
| AU | T-220 | 200 | 199 | 1 | 200 | 196 | 0 | 200 | 199 | 1 | 0.995 | 0.98 | 0.995 |
| AU | T-410 | 200 | 192 | 0 | 200 | 183 | 2 | 200 | 191 | 0 | 0.96 | 0.915 | 0.955 |
| CB | T-310 | 600 | 587 | 2 | 600 | 537 | 1 | 600 | 584 | 1 | 0.9783 | 0.895 | 0.9733 |
| CB | T-320 | 600 | 594 | 0 | 600 | 549 | 1 | 600 | 592 | 1 | 0.99 | 0.915 | 0.9867 |
| RG | T-110 | 300 | 297 | 0 | 300 | 284 | 2 | 300 | 296 | 3 | 0.99 | 0.9467 | 0.9867 |
| RG | T-220 | 300 | 283 | 0 | 300 | 252 | 1 | 300 | 279 | 0 | 0.9433 | 0.84 | 0.93 |
| SD | T-510 | 200 | 199 | 0 | 200 | 197 | 4 | 200 | 199 | 0 | 0.995 | 0.985 | 0.995 |
| CS | T-110 | 150 | 150 | 0 | 150 | 149 | 2 | 150 | 150 | 0 | 1 | 0.9933 | 1 |
| CS | T-220 | 150 | 149 | 1 | 150 | 147 | 3 | 150 | 149 | 3 | 0.9933 | 0.98 | 0.9933 |
| B. Chosen tags: first-pass rate by class, weighted by 2025 pieces out |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Tag | Pieces out 2025 | Weight | Option 1 | Option 2 | Option 3 |   | Stray 1 | Stray 2 | Stray 3 | Present 1 | Present 2 | Present 3 |
| Lighting fixtures &amp; control | T-110 | 50400 | 0.1802 | 0.9944 | 0.9611 | 0.9889 |   | 1 | 2 | 0 | 180 | 180 | 180 |
| Video &amp; projection | T-220 | 12900 | 0.0461 | 0.9933 | 0.9733 | 0.9867 |   | 1 | 1 | 0 | 150 | 150 | 150 |
| Audio | T-220 | 12700 | 0.0454 | 0.995 | 0.98 | 0.995 |   | 1 | 0 | 1 | 200 | 200 | 200 |
| Cable &amp; looms | T-320 | 138600 | 0.4955 | 0.99 | 0.915 | 0.9867 |   | 0 | 1 | 1 | 600 | 600 | 600 |
| Rigging, truss &amp; staging | T-110 | 23900 | 0.0854 | 0.99 | 0.9467 | 0.9867 |   | 0 | 2 | 3 | 300 | 300 | 300 |
| Soft goods &amp; drape | T-510 | 11700 | 0.0418 | 0.995 | 0.985 | 0.995 |   | 0 | 4 | 0 | 200 | 200 | 200 |
| Road cases &amp; carts | T-110 | 29500 | 0.1055 | 1 | 0.9933 | 1 |   | 0 | 2 | 0 | 150 | 150 | 150 |
| All classes |   | 279700 | 1 | 0.9924 | 0.9428 | 0.9892 |   | 3 | 12 | 5 | 1780 | 1780 | 1780 |
| Lowest class |   |   |   | 0.99 | 0.915 | 0.9867 |   |   |   |   |   |   |   |
| Classes below the class minimum |   |   |   | 0 | 3 | 0 |   |   |   |   |   |   |   |
| Stray reads, share of pieces present |   |   |   | 0.0017 | 0.0067 | 0.0028 |   |   |   |   |   |   |   |
| Sampling margin on overall rate (95%, +/-) |   |   |   | 0.0046 | 0.0125 | 0.0055 |   |   |   |   |   |   |   |
| C. Crew time |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Barcodes | Option 1 | Option 2 | Option 3 |   |   |   |   |   |   |   |   |
| Person-seconds per piece, base |   | 8.2 | 2.6 | 0.5 | 0.9 |   |   |   |   |   |   |   |   |
| Share of pieces unread at first pass |   |   | 0.0076 | 0.0572 | 0.0108 |   |   |   |   |   |   |   |   |
| Person-seconds per piece to resolve unread |   | 0 | 0.3022 | 2.2861 | 0.432 |   |   |   |   |   |   |   |   |
| Person-seconds per piece, total |   | 8.2 | 2.9022 | 2.7861 | 1.332 |   |   |   |   |   |   |   |   |
| Standard order: unread pieces |   |   | 9.0654 | 68.5842 | 12.9596 |   |   |   |   |   |   |   |   |
| Standard order: elapsed minutes |   | 82 | 29.0218 | 27.8614 | 13.3199 |   |   |   |   |   |   |   |   |
| Pieces out plus in, per year |   | 558752 | 558752 | 558752 | 558752 |   |   |   |   |   |   |   |   |
| Crew hours per year |   | 1272.71 | 450.444 | 432.434 | 206.736 |   |   |   |   |   |   |   |   |
| The overall first-pass rate, weighted by pieces out as M1 requires, is used for both directions. Weighting the returns by pieces in changes it by less than 0.01 point. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: One-off**

| One-off costs (year 0) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Quantity x unit price for each option. |   |   |   |   |   |   |   |   |   |
| Item | Description | Source | Unit price | Qty 1 | Qty 2 | Qty 3 | Option 1 | Option 2 | Option 3 |
| Tags and fitting (same for every option) |   |   |   |   |   |   |   |   |   |
| T-110 | Tag: Ferro-Hard 52 | Tucker Label | 1.12 | 5200 | 5200 | 5200 | 5824 | 5824 | 5824 |
| T-220 | Tag: FlexMetal 70 | Tucker Label | 0.74 | 2000 | 2000 | 2000 | 1480 | 1480 | 1480 |
| T-320 | Tag: TieTag 100 | Tucker Label | 0.51 | 9100 | 9100 | 9100 | 4641 | 4641 | 4641 |
| T-510 | Tag: SewTag 75 | Tucker Label | 0.96 | 1100 | 1100 | 1100 | 1056 | 1056 | 1056 |
| FIT | Our own time to fit and link tags, hours | Tags, Inputs | 29.5 | 360.311 | 360.311 | 360.311 | 10629.2 | 10629.2 | 10629.2 |
|   | Subtotal |   |   |   |   |   | 23630.2 | 23630.2 | 23630.2 |
| Handhelds and printer |   |   |   |   |   |   |   |   |   |
| RH-45 | Integrated UHF RFID handheld computer, battery and charger | Piedmont | 2845 | 5 | 3 | 3 | 14225 | 8535 | 8535 |
| PX-4 | RFID label printer/encoder, desktop | Piedmont | 2490 | 1 | 1 | 1 | 2490 | 2490 | 2490 |
|   | Subtotal |   |   |   |   |   | 16715 | 11025 | 11025 |
| Fixed read-point equipment |   |   |   |   |   |   |   |   |   |
| RX-400 | Fixed reader, 4 ports | Piedmont | 1495 | 0 | 4 | 0 | 0 | 5980 | 0 |
| RX-800 | Fixed reader, 8 ports | Piedmont | 2180 | 0 | 0 | 2 | 0 | 0 | 4360 |
| AN-9C | Antenna, circular, 9 dBic, bracket included | Piedmont | 168 | 0 | 16 | 12 | 0 | 2688 | 2016 |
| CX-15 | Low-loss coax, 15 ft | Piedmont | 44 | 0 | 8 | 0 | 0 | 352 | 0 |
| CX-25 | Low-loss coax, 25 ft | Piedmont | 58 | 0 | 0 | 12 | 0 | 0 | 696 |
| CX-35 | Low-loss coax, 35 ft | Piedmont | 72 | 0 | 8 | 0 | 0 | 576 | 0 |
| EN-10 | Dock door protective enclosures, weighted base | Piedmont | 1180 | 0 | 4 | 0 | 0 | 4720 | 0 |
| PE-2 | Photo-eye kit for direction of travel | Piedmont | 240 | 0 | 4 | 0 | 0 | 960 | 0 |
| AC-4 | RF absorber curtain panel, 4 ft x 10 ft | Piedmont | 320 | 0 | 0 | 8 | 0 | 0 | 2560 |
| SL-3 | Stack light, red/amber/green | Piedmont | 185 | 0 | 4 | 2 | 0 | 740 | 370 |
|   | Subtotal |   |   |   |   |   | 0 | 16016 | 10002 |
| Installation, cabling and training |   |   |   |   |   |   |   |   |   |
| IN-MOB | Mobilization, fixed-reader work | Piedmont | 900 | 0 | 1 | 1 | 0 | 900 | 900 |
| IN-DP | Install, connect and tune one dock door portal (1 working day) | Piedmont | 1450 | 0 | 4 | 0 | 0 | 5800 | 0 |
| IN-RZ | Install, connect and tune one overhead read zone (1.5 working days) | Piedmont | 1850 | 0 | 0 | 2 | 0 | 0 | 3700 |
| DROP | New PoE+ data drop, installed | Deepa, item 9 | 340 | 0 | 4 | 0 | 0 | 1360 | 0 |
| TR-1 | Operator training and handheld setup, half day on site | Piedmont | 750 | 1 | 1 | 1 | 750 | 750 | 750 |
|   | Subtotal |   |   |   |   |   | 750 | 8810 | 5350 |
| LoadLedger setup |   |   |   |   |   |   |   |   |   |
| LL-SET | Module setup | LoadLedger | 2200 | 1 | 1 | 1 | 2200 | 2200 | 2200 |
| LL-PTSET | Fixed read point setup, per read point | LoadLedger | 650 | 0 | 4 | 2 | 0 | 2600 | 1300 |
|   | Subtotal |   |   |   |   |   | 2200 | 4800 | 3500 |
|   | TOTAL ONE-OFF COST |   |   |   |   |   | 43295.2 | 64281.2 | 53507.2 |
|   | Limit (M6) |   |   |   |   |   | 75000 | 75000 | 75000 |
|   | Margin under the limit |   |   |   |   |   | 31704.8 | 10718.8 | 21492.8 |

**Sheet: Annual**

| Annual costs (same amount at the end of each of years 1 to 5) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantity x unit price for each option, and crew time at the labor rate. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Source | Unit price | Qty barcodes | Qty 1 | Qty 2 | Qty 3 | Barcodes | Option 1 | Option 2 | Option 3 |
| Support, service, subscriptions and replacement tags |   |   |   |   |   |   |   |   |   |   |   |
| BAR | Support on existing barcode scanners | Deepa, item 10 | 1150 | 1 | 0 | 0 | 0 | 1150 | 0 | 0 | 0 |
| RH-45-SVC | Service contract, per handheld | Piedmont | 295 | 0 | 5 | 3 | 3 | 0 | 1475 | 885 | 885 |
| RX-400-SUP | Support and firmware, per RX-400 | Piedmont | 190 | 0 | 0 | 4 | 0 | 0 | 0 | 760 | 0 |
| RX-800-SUP | Support and firmware, per RX-800 | Piedmont | 230 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 460 |
| PX-4-SVC | Service contract, printer | Piedmont | 225 | 0 | 1 | 1 | 1 | 0 | 225 | 225 | 225 |
| LL-SUB | RFID Module subscription, per warehouse | LoadLedger | 3600 | 0 | 1 | 1 | 1 | 0 | 3600 | 3600 | 3600 |
| LL-SEAT | Mobile seat, per handheld including spares | LoadLedger | 216 | 0 | 5 | 3 | 3 | 0 | 1080 | 648 | 648 |
| LL-PT | Fixed read point, per door or zone | LoadLedger | 480 | 0 | 0 | 4 | 2 | 0 | 0 | 1920 | 960 |
| TAG4 | Replacement tags, 4% of initial tag spend | Deepa, item 5 | 0.04 | 0 | 13001 | 13001 | 13001 | 0 | 520.04 | 520.04 | 520.04 |
|   | Subtotal |   |   |   |   |   |   | 1150 | 6900.04 | 8558.04 | 7298.04 |
| Crew time |   |   |   |   |   |   |   |   |   |   |   |
| CREW | Crew hours to confirm pieces out and in | Reads and time | 29.5 | 1272.71 | 450.444 | 432.434 | 206.736 | 37545 | 13288.1 | 12756.8 | 6098.72 |
|   | Subtotal |   |   |   |   |   |   | 37545 | 13288.1 | 12756.8 | 6098.72 |
|   | TOTAL ANNUAL COST |   |   |   |   |   |   | 38695 | 20188.1 | 21314.8 | 13396.8 |
|   | Saving against barcodes |   |   |   |   |   |   |   | 18506.9 | 17380.2 | 25298.3 |

**Sheet: Five-year**

| Five-year result, undiscounted and at present value |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Year 0 at face value; years 1 to 5 discounted from the end of each year. |   |   |   |   |   |   |   |   |
|   | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five-year total | Present value |
| Year number | 0 | 1 | 2 | 3 | 4 | 5 |   |   |
| Discount factor | 1 | 0.9346 | 0.8734 | 0.8163 | 0.7629 | 0.713 |   |   |
| Continue with barcodes |   |   |   |   |   |   |   |   |
| One-off cost | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Support, subscriptions, tags | 0 | 1150 | 1150 | 1150 | 1150 | 1150 | 5750 | 4715.23 |
| Crew time | 0 | 37545 | 37545 | 37545 | 37545 | 37545 | 187725 | 153942 |
| Total | 0 | 38695 | 38695 | 38695 | 38695 | 38695 | 193475 | 158657 |
| Option 1: Handhelds only |   |   |   |   |   |   |   |   |
| One-off cost | 43295.2 | 0 | 0 | 0 | 0 | 0 | 43295.2 | 43295.2 |
| Support, subscriptions, tags | 0 | 6900.04 | 6900.04 | 6900.04 | 6900.04 | 6900.04 | 34500.2 | 28291.5 |
| Crew time | 0 | 13288.1 | 13288.1 | 13288.1 | 13288.1 | 13288.1 | 66440.5 | 54483.9 |
| Total | 43295.2 | 20188.1 | 20188.1 | 20188.1 | 20188.1 | 20188.1 | 144236 | 126071 |
| Option 2: Dock portals |   |   |   |   |   |   |   |   |
| One-off cost | 64281.2 | 0 | 0 | 0 | 0 | 0 | 64281.2 | 64281.2 |
| Support, subscriptions, tags | 0 | 8558.04 | 8558.04 | 8558.04 | 8558.04 | 8558.04 | 42790.2 | 35089.7 |
| Crew time | 0 | 12756.8 | 12756.8 | 12756.8 | 12756.8 | 12756.8 | 63784 | 52305.4 |
| Total | 64281.2 | 21314.8 | 21314.8 | 21314.8 | 21314.8 | 21314.8 | 170855 | 151676 |
| Option 3: Read zones |   |   |   |   |   |   |   |   |
| One-off cost | 53507.2 | 0 | 0 | 0 | 0 | 0 | 53507.2 | 53507.2 |
| Support, subscriptions, tags | 0 | 7298.04 | 7298.04 | 7298.04 | 7298.04 | 7298.04 | 36490.2 | 29923.4 |
| Crew time | 0 | 6098.72 | 6098.72 | 6098.72 | 6098.72 | 6098.72 | 30493.6 | 25005.9 |
| Total | 53507.2 | 13396.8 | 13396.8 | 13396.8 | 13396.8 | 13396.8 | 120491 | 108437 |
| Comparison |   |   |   |   |   |   |   |   |
|   | Barcodes | Option 1 | Option 2 | Option 3 |   |   |   |   |
| Five-year total, undiscounted | 193475 | 144236 | 170855 | 120491 |   |   |   |   |
| Five-year present value | 158657 | 126071 | 151676 | 108437 |   |   |   |   |
| Present value saved against barcodes |   | 32586.7 | 6981.06 | 50220.7 |   |   |   |   |
| Saved, as a share of barcodes |   | 0.2054 | 0.044 | 0.3165 |   |   |   |   |
| Payback against barcodes, years (undiscounted) |   | 2.3394 | 3.6985 | 2.1151 |   |   |   |   |
| Option 3 over Option 1: extra one-off cost |   |   |   | 10212 |   |   |   |   |
| Option 3 over Option 1: saved each year |   |   |   | 6791.39 |   |   |   |   |
| Option 3 over Option 1: payback, years |   |   |   | 1.5037 |   |   |   |   |
| Left out, as instructed: sales tax, depreciation, financing, contingency, wage growth, resale of the old scanners and any saving from fewer lost pieces. |   |   |   |   |   |   |   |   |

**Sheet: What-if**

| What-if: five-year present value under other assumptions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line recalculates all four results. Blue cells are the assumption changed on that line; edit them, or any other cell in the line, to test a case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Volume factor | Labor rate | Tags fitted /hour | Handheld s/piece | Portal s/piece | Zone s/piece | Handheld read rate | Portal read rate | Zone read rate | Discount rate | Barcodes | Option 1 | Option 2 | Option 3 | Lowest RFID option |
| Base case | 1 | 29.5 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 158657 | 126071 | 151676 | 108437 | Option 3 |
| Volume 20% lower | 0.8 | 29.5 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 127869 | 115174 | 141215 | 103435 | Option 3 |
| Volume 20% higher | 1.2 | 29.5 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 189446 | 136967 | 162137 | 113438 | Option 3 |
| Read zone takes twice as long per piece | 1 | 29.5 | 45 | 2.6 | 0.5 | 1.8 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 158657 | 126071 | 151676 | 125333 | Option 3 |
| Read zone reads only 97.0% in both bays | 1 | 29.5 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.97 | 0.07 | 158657 | 126071 | 151676 | 122855 | Option 3 |
| Handheld sweep 20% quicker | 1 | 29.5 | 45 | 2.08 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 158657 | 116308 | 151676 | 108437 | Option 3 |
| Portals read 98.5%, as M1 requires | 1 | 29.5 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.985 | 0.9892 | 0.07 | 158657 | 126071 | 120022 | 108437 | Option 3 |
| Tags fitted at 30 an hour, not 45 | 1 | 29.5 | 30 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 158657 | 131385 | 156991 | 113751 | Option 3 |
| Discount rate 10% | 1 | 29.5 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.1 | 146685 | 119824 | 145081 | 104291 | Option 3 |
| Crew time valued at zero (cash outlay only) | 1 | 0 | 45 | 2.6 | 0.5 | 0.9 | 0.9924 | 0.9428 | 0.9892 | 0.07 | 4715.23 | 60957.5 | 88741.7 | 72801.4 | Option 1 |
| Zone time at which Option 3 costs the same as Option 1, seconds per piece |   |   |   |   |   | 1.8393 |   |   |   |   |   |   |   |   |   |
| The last case matters: the saving is in crew hours. It becomes money only if the hours released are taken out of the schedule or put to other paid work. Volume changes do not change the number of tags bought. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Scores**

| Scores against the agreed criteria |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 1 poor, 3 acceptable, 5 excellent. Weights from RFID-REQ-01 section 5. |   |   |   |   |   |   |
| Criterion | Weight | Barcodes | Option 1 | Option 2 | Option 3 | Basis for the score |
| Read accuracy | 0.25 | 3 | 5 | 1 | 4 | Formula. 5: beats M1 by 0.5 point overall and 1.5 points in every class, strays within M3. 4: meets M1 and M3. 2: misses one part of M1. 1: misses both parts. Barcodes: no first-pass rate was measured, so 3 is a neutral placeholder. |
| Speed and labor | 0.2 | 1 | 4 | 4 | 5 | Formula on the standard order. 5: within 15 minutes (a third of the limit). 4: within 30. 3: within 45. 2: within 67.5. 1: longer. Crew hours per year follow the same order. |
| Five-year cost | 0.25 | 2 | 4 | 3 | 5 | Formula on present value against barcodes. 5: at least 25% lower. 4: at least 10% lower. 3: lower. 2: no saving. |
| Effect on dock and building | 0.1 | 5 | 5 | 2 | 4 | Judgment. Options with no fixtures: 5. Portals: steel enclosures beside all four working doors, four new data drops and four days of work at the doors in May. Zones: overhead in the bays, away from the doors, on existing data drops and roof points; each takes a fixed 12 ft square. |
| Reliance on the operator | 0.1 | 2 | 2 | 4 | 4 | Judgment. Handhelds: the trial found results vary with the person; a failed unit is covered by the spare. Portals: no technique needed, but many pieces left to find by hand. Zones: the cart must be parked in the square and the screen checked; if a zone fails, the bay works with the handheld and the … |
| Room to grow | 0.1 | 2 | 4 | 3 | 4 | Judgment. Handhelds go on a truck or to Savannah at low cost. Portals suit a new store but not a truck, and all four doors must be fitted to be useful. Zones keep the handhelds for trucks, use two of six switch ports, and leave two spare reader ports in each zone. |
| Weighted score | 1 | 2.35 | 4.15 | 2.7 | 4.45 |   |
| With all criteria weighted equally |   | 2.5 | 4 | 2.8333 | 4.3333 |   |
| Option 3 leads Option 1 by more than any single one-point change is worth (the largest weight is 25%), so no one score decides the order. Two changes together could. |   |   |   |   |   |   |

**Sheet: Dates and tagging**

| Delivery dates, tagging hours and earliest start |   |   |   |   |
|---|---|---|---|---|
| Orders placed Monday, March 2, 2026. Dates follow from quoted lead times. |   |   |   |   |
|   | Option 1 | Option 2 | Option 3 | Basis |
| Orders placed | 2026-03-02 | 2026-03-02 | 2026-03-02 | RFID-REQ-01, M7 |
| Tags arrive | 2026-03-23 | 2026-03-23 | 2026-03-23 | Tucker Label: 3 weeks after order and artwork approval. Artwork must be approved by the order date |
| Handhelds and printer arrive | 2026-03-23 | 2026-03-23 | 2026-03-23 | Piedmont lead times |
| Last read-point equipment arrives |   | 2026-05-04 | 2026-04-06 | Longest lead: door enclosures (9 weeks); zone reader (5 weeks) |
| Read points installed |   | 2026-05-08 | 2026-04-09 | Starts the working day after arrival. 1 day per portal, 1.5 days per zone |
| Tagging finished | 2026-05-04 | 2026-05-04 | 2026-05-04 | Starts the day tags arrive. Two people, 12 hours a day between them |
| Acceptance test finished | 2026-05-11 | 2026-05-15 | 2026-05-11 | Assumption: five working days after the last of tagging and installation |
| Earliest start | 2026-05-12 | 2026-05-18 | 2026-05-12 | Next working day |
| Calendar days in hand before the M7 date | 20 | 14 | 20 |   |
| Assumptions used above |   |   |   |   |
| Tag delivery, weeks | 3 |   |   | Tucker Label TL-4412 |
| Acceptance test, working days | 5 |   |   | Assumption |
| Tagging plan (proposal; the order of classes can be changed) |   |   |   |   |
| Week beginning | Pieces | Person-hours | Pieces left | Classes |
| 2026-03-23 | 2700 | 60 | 13514 | Road cases (all), audio (all), most of video |
| 2026-03-30 | 2700 | 60 | 10814 | Rest of video, lighting (all), start rigging |
| 2026-04-06 | 2700 | 60 | 8114 | Rest of rigging, soft goods (all), start cable |
| 2026-04-13 | 2700 | 60 | 5414 | Cable |
| 2026-04-20 | 2700 | 60 | 2714 | Cable |
| 2026-04-27 | 2700 | 60 | 14 | Cable |
| 2026-05-04 | 14 | 0.3111 | 0 | Cable, last few pieces |
| Total | 16214 | 360.311 |   |   |

**Sheet: Radio limit**

| Radio power check against the 36 dBm limit (requirement M5) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For Steven and the installer. EIRP = reader power + antenna gain - cable and connector loss. |   |   |   |   |   |   |   |
| Path | Reader power, dBm | Antenna gain, dBi | Cable, ft | Loss per 100 ft, dB | Connector loss, dB | EIRP, dBm | Within limit? |
| Portal, near side (15 ft cable) | 30 | 6 | 15 | 3.9 | 0.2 | 35.215 | Yes |
| Portal, far side over the header (35 ft cable) | 30 | 6 | 35 | 3.9 | 0.2 | 34.435 | Yes |
| Read zone, all six antennas (25 ft cable) | 30 | 6 | 25 | 3.9 | 0.2 | 34.825 | Yes |
| Not allowed: portal near side at full 31.5 dBm | 31.5 | 6 | 15 | 3.9 | 0.2 | 36.715 | NO |
| The antenna is rated 9 dBic, which Piedmont states as 6 dBi linear equivalent; the 6 dBi figure is the one to use against the limit. Readers can be set to 31.5 dBm, which would break the limit on the short cable. The installer should fix them at 30.0 dBm, the trial setting. |   |   |   |   |   |   |   |
| Handheld: run at 30 dBm through its own built-in antenna, as in the trial, and certified as a unit under FCC Part 15.247. Its antenna gain is not in the quote. At 30 dBm it is within the limit if the gain is 6 dBi or less; Piedmont should confirm this in writing with the order. |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Asset data, Movement data, Trial runs)
