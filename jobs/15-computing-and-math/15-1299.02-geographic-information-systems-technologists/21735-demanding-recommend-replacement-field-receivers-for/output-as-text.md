# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Field\_Receiver\_Memo\_EIS-WO-2026-04417.docx

[Open the file](output/Field_Receiver_Memo_EIS-WO-2026-04417.docx) · Word document, 166 KB

High Plains & Western Railway Company

Memorandum

**To:** Engineering Capital Committee, meeting of 20 August 2026

**From:** Julie Russell, Director, Engineering Information Systems

**Date:** 31 July 2026

**Subject:** Replacement of field satellite positioning (GNSS) receivers, and the related software changes

#### Recommendation

**Buy 65 Norvane GX5 receivers for the crews whose work needs them, correct the settings on 43 of our Talus S8 receivers and keep them, and decline the Norvane fleet offer.** This costs \$492,824 in capital over two years and \$119,245 a year, or \$1,089,049 over five years. It is inside all three limits. The fleet offer would cost \$1,599,483 and exceed both the capital and the annual limits. It would still miss the accuracy we require for bridge elevations, and for train control features where trees or bluffs block the sky.

Most of the error our crews see comes from a setting in the field app, not from the S8. Correcting it costs nothing and brings the S8 within our standard for general inventory. I ask the Committee to approve:

1.  One blanket order to Norvane for 65 receivers with field kits (61 for crews, 4 spares) and 3 radio sets, plus 3 tablets and 86 S8 battery packs: **\$309,044 in 2026 and \$183,780 in 2027**. Two of the radio sets are bought only if a further trial succeeds (section 6).

2.  Subscriptions and app licenses of **\$119,245 a year** from 2027.

3.  The dates in section 4, including moving the portal upgrade from October 2026 to **23 and 24 January 2027**.

#### 1. What the trial shows

Our standard, ES-114, sets the largest error allowed at 95 percent confidence. **Class 1** (0.10 m, and 0.15 m in height) is for bridge and crossing elevations. **Class 2** (0.30 m) is for features that positive train control (PTC) relies on. **Class 3** (1.00 m) is for general inventory. **Class 4** (5.00 m) is for defects, vegetation and buildings.

Satellite positions are given in a worldwide coordinate system. Our maps use the North American one, which moves with the continent. The two now differ by about 1.4 m (4.6 ft) here, and the app makes no allowance for it. The table shows each receiver before and after that is put right.

**Table 1. Horizontal error at 95 percent confidence, meters, against 46 control stations**

| **Receiver and correction service**             | **As logged in May, all sky** | **Corrected, open sky** | **Corrected, restricted sky\*** | **Strictest class met**          |
|-------------------------------------------------|-------------------------------|-------------------------|---------------------------------|----------------------------------|
| Talus S8 (on issue now), free satellite service | 2.45                          | 0.80                    | 0.84                            | Class 3                          |
| Talus SX1, free satellite service               | 2.54                          | 0.77                    | 0.83                            | Class 3                          |
| Norvane GX5, L-band (paid satellite service)    | 2.41                          | 0.13                    | 0.48                            | Class 2 open, Class 3 restricted |
| Norvane GX5, network RTK (needs cell data)      | 0.05                          | 0.04                    | 0.07                            | Class 1                          |
| Norvane GX5 pair, our own radio base            | 0.03                          | 0.03                    | Not tested                      | Class 1 open, provisional        |

\* Restricted: trees, bluffs, cuts or buildings block much of the sky. Network RTK had a height error of 0.07 m open and 0.11 m restricted.

(picture: Two plots of trial errors under open sky. As logged, S8 and L-band positions cluster about 1.4 m west-northwest of the true position. With the recommended setting they center on it.)

**Figure 1. Trial positions under open sky. The S8 and L-band readings share the same offset; the setting removes it.**

- **Mr. Vega is right** that the S8s read four to five feet off. The cause is the app setting, so an SX1, or a GX5 on L-band, would read just as far off with the same setting.

- **Norvane’s 8 cm is also right, on its own terms.** It is an average-type (RMS) error in open sky, in the worldwide system. We measured 7.7 cm on that basis. On ours it is 0.13 m in open sky and 0.48 m in restricted sky, and only if Norvane’s NavLink Pro app converts the coordinates.

- **Ms. Bishop’s figures are correct arithmetic**, marked preliminary. They compare worldwide coordinates with North American control. Network RTK looked far better partly because it already arrives in our system.

- **Waiting time is real for L-band.** After power-on, no reading was ready at 16 minutes; the first was ready at 19. Allow 20 to 30. Network RTK was ready within 6. The trial did not time recovery after a bridge, so hi-rail crews on L-band should expect some delay.

These corrected figures are calculated from the May readings. ES-114 requires the Chief Surveyor, Yuki Murphy, to confirm the new settings in the field before crews rely on them. That check should include the conversion of heights to our elevation datum, which the May trial did not test. No L-band subscription will start before it is complete. The radio base result rests on only nine stations.

#### 2. What each crew should have

A set is the receiver and tablet that a crew runs together. The GX5 takes its corrections by cell data (network RTK) or by satellite (L-band), and one unit can hold both. Each of the 117 sets gets the least costly kit that meets the strictest class its crew records, wherever a method exists. The workbook lists every crew with the reason.

**Table 2. Equipment and correction service**

| **Equipment and service** | **Sets** | **Crews**                                                                                                    |
|---------------------------|----------|--------------------------------------------------------------------------------------------------------------|
| GX5 with network RTK      | 26       | 5 signal, 10 track inspection, 9 bridge, 2 crossing. Restricted sky or Class 1 work, with good cell coverage |
| GX5 with L-band           | 24       | 17 signal, 7 track inspection. Class 2 work under open sky, with or without cell coverage                    |
| GX5 with both services    | 11       | 8 bridge, 3 crossing. Class 1 work where there is coverage, Class 2 where there is none                      |
| S8, setting corrected     | 43       | 7 signal, 14 track inspection, 11 real estate, 7 environmental, 4 vegetation. Class 3 work                   |
| Tablet’s own receiver     | 13       | 10 vegetation, 3 facilities. Class 4 work only, which ES-114 allows without a separate receiver              |
| **Total**                 | **117**  |                                                                                                              |

Network RTK is used only where our own drive test found data on 90 percent of the route. The carrier’s map is too generous: it shows 94 percent on McCook, where we measured 83. Radio sets go to the three two-set bridge crews that work open country beyond the network. The S8 has a spare pool of 69 after factory repair ends in June 2027, and the corrected S8 should stay within Class 3 through early 2032.

**Where requests conflict, I have chosen as follows.**

| **Request**                                                        | **Decision** | **Reason**                                                                                                                                                                                                                               |
|--------------------------------------------------------------------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| One receiver for every crew (Mr. Vega), by the Norvane fleet offer | No           | Over both limits, and L-band alone cannot meet Class 1, or Class 2 in restricted sky. Each crew still has one kit for its whole territory, so trucks need not move to match equipment.                                                   |
| Signal and bridge crews in the first delivery (Mr. Vega)           | In part      | The 2026 money covers 41 receivers. The 39 sets that must verify PTC features by 30 June 2027 (Ms. Owens) go first, because that date is filed. They include 23 of the 39 signal and bridge sets; the other 16 lead the second delivery. |
| Network RTK only, no L-band (Ms. Bishop)                           | No           | Dunning and Seneca have open sky but poor coverage. Their 325 features due in June would have no crew method.                                                                                                                            |
| Replace the S8 with the SX1 (Talus)                                | No           | It meets no higher class than the S8. Replacing 43 sets would add \$106,276 and break the capital limit.                                                                                                                                 |
| Upgrade the portal in October (IT)                                 | No           | It falls inside the Operating Department’s fall freeze.                                                                                                                                                                                  |

#### 3. Cost

**Table 3. Recommendation and Norvane fleet offer, US dollars, five full years of service**

|                                                    | **2026**    | **2027**    | **Recommendation, total** | **Norvane fleet offer** |
|----------------------------------------------------|-------------|-------------|---------------------------|-------------------------|
| GX5 receivers and field kits (65; fleet offer 123) | 301,227     | 176,328     | 477,555                   | 830,078                 |
| Radio sets (3)                                     | 2,350       | 4,700       | 7,050                     | 0                       |
| Tablets (3; fleet offer 26)                        | 2,715       | 0           | 2,715                     | 23,530                  |
| S8 battery packs (86)                              | 2,752       | 2,752       | 5,504                     | 0                       |
| **Capital**                                        | **309,044** | **183,780** | **492,824**               | **853,608**             |
| Capital limit                                      | 315,000     | 225,000     | 540,000                   | 540,000                 |
| Subscriptions and licenses, a year (limit 120,000) |             |             | 119,245                   | 149,175                 |
| Subscriptions and licenses, five years             |             |             | 596,225                   | 745,875                 |
| **Five-year total**                                |             |             | **1,089,049**             | **1,599,483**           |

The order of 65 earns a 10 percent discount on the receivers. The annual figure leaves only \$755 under the limit, but Norvane fixes its prices for five years. Where L-band and network RTK would both do, I have chosen L-band, which saves \$770 a year each. The exception is three hi-rail crews with verification work (TK-103, TK-530 and TK-532), to spare them the wait. Neither quotation mentions tax or freight, so none is included.

#### 4. App, settings, tablets and portal

- **App.** Replace Collector, which its vendor has withdrawn, with Field Maps. It runs on both the present portal and the new one, so it can go first.

- **Settings.** Use two device groups. S8 and tablet-only users get a fixed 1.2 m correction in the app, which is enough for Class 3. GX5 users get none, because NavLink Pro converts their positions. The groups must not be mixed: the S8 setting would push a GX5 about 1.2 m off.

- **Tablets.** Twelve are too old for Field Maps. Nine new ones in stores and three purchases replace them. Exchanges between crews give every GX5 a tablet that can run NavLink.

- **Portal.** Eighteen of the 38 map services, nine of them used in the field, were built with software the new version does not support. They must be rebuilt first. IT leaves this to the service owners and needs to hear by 28 August that they are not ready.

**Table 4. Order of work**

| **Date**                      | **Step**                                                                                                                                  |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 10 August to 4 September 2026 | Chief Surveyor confirms the S8 and L-band settings in the field                                                                           |
| 21 August                     | Place the order. The last safe date is 25 September                                                                                       |
| By 9 September                | Give IT the 30 days’ notice it needs to move the October upgrade                                                                          |
| 9 to 11 September             | Correct the S8 setting on all devices, if confirmed; otherwise 1 December                                                                 |
| 14 September to 30 November   | Freeze: nothing changes in the field. Rebuild and test the 18 services on a copy. First delivery (41 receivers) arrives about 13 November |
| 1 to 18 December              | Issue Field Maps and exchange tablets. Correct stored positions (12 and 13 December)                                                      |
| 4 January to 12 February 2027 | Issue GX5s to the 39 verification sets, ahead of the 1 March deadline                                                                     |
| 22 to 24 January              | Upgrade the portal. If this slips, wait until after 30 June; nothing above depends on it                                                  |
| 1 to 26 March                 | Second delivery (24 receivers) arrives and is issued                                                                                      |
| 1 March to 30 June            | PTC verification. No system changes                                                                                                       |

#### 5. Positions we already hold

We hold **123,434 positions** taken with an S8 under the old setting. They lie 1.2 to 1.5 m from their true place. They should be corrected in one operation, each by its own date and location, because the offset has grown about 2 cm a year. ES-114 requires a written method, a saved copy of the originals and the Chief Surveyor’s approval. Doing this in December means old and new positions agree before the first GX5 is used.

Other records must be left alone: 1,645 from a 2023 pilot that already carry the correction, 22,327 from contract surveys already in our system, and 34,946 taken from imagery or track charts. I would also leave 88,570 tablet positions, which need only 5 m. Correction brings S8 records to Class 3, not Class 2. The **25,648** S8 records of Class 2 features on PTC track must still be measured again in the verification program.

#### 6. What will still not be met

- **Class 2 on Crawford, Belmont, Edgemont and Pine Bluffs.** Sky is restricted and network RTK does not qualify, so no receiver on offer meets the standard. Four crews (SG-211, SG-213, TK-209, TK-211) have Class 2 work only there and keep their S8s. Crawford’s 142 features are due by 30 June. The Survey Section should measure them, in about 6 of its 45 free crew days. The other three need Survey days reserved before 2028.

- **Class 1 on 20 subdivisions outside network RTK.** The radio sets could cover seven of these. I would take one set in 2026 for a fuller trial, and the other two only if the Chief Surveyor qualifies the method. Until then, and on the other 13, crews refer the shots to the Survey Section. We have no count of these shots. If demand proves high, \$41,220 of 2027 capital remains, and I would return in July 2027 with a proposal.

- **Features with no crew.** The roster lists no crew for switch points and derails on Seneca and Alliance, or for public crossings on Falls City. All are in the June 2027 program. Ms. Owens and Mr. Vega should name crews by September. If none can be found, the Survey Section has the days to cover them.

Supporting workbook: Field_Receiver_Workbook_EIS-WO-2026-04417.xlsx

## Field\_Receiver\_Workbook\_EIS-WO-2026-04417.xlsx

[Open the file](output/Field_Receiver_Workbook_EIS-WO-2026-04417.xlsx) · Excel workbook, 479 KB

**Sheet: Summary**

| Field receiver replacement: supporting figures |   |   |   |   |
|---|---|---|---|---|
| Supports the memorandum to the Engineering Capital Committee for 20 August 2026. Work order EIS-WO-2026-04417. Every figure on this page is linked to the sheet named beside it. |   |   |   |   |
| What to buy |   |   |   |   |
| Item | Total | 2026 | 2027 | From sheet |
| Norvane GX5 with field kit: for crews | 61 | 39 | 22 | Costs, section 1 |
| Norvane GX5 with field kit: spares | 4 | 2 | 2 | Costs, section 1 |
| Norvane GX5 with field kit: total | 65 | 41 | 24 | Costs, section 1 |
| UHF radio sets | 3 | 1 | 2 | Costs, section 1 |
| Galaxy Tab Active5 tablets | 3 | 3 | 0 | Costs, section 1 |
| S8 battery packs | 86 | 43 | 43 | Costs, section 1 |
| Who gets what (sets) |   |   |   |   |
| Equipment | Sets |   |   | From sheet |
| GX5 on network RTK | 26 |   |   | Crew\_Summary |
| GX5 on L-band | 24 |   |   | Crew\_Summary |
| GX5 on both | 11 |   |   | Crew\_Summary |
| S8 kept, setting corrected | 43 |   |   | Crew\_Summary |
| Tablet's own receiver | 13 |   |   | Crew\_Summary |
| All sets | 117 |   |   | Crew\_Summary |
| Cost, US dollars |   |   |   |   |
|   | Recommendation | Limit | Norvane fleet offer | From sheet |
| Capital, 2026 | 309044 | 315000 |   | Costs, sections 2 to 4 |
| Capital, 2027 | 183780 | 225000 |   | Costs, sections 2 to 4 |
| Capital, total | 492824 | 540000 | 853608 | Costs, sections 2 to 4 |
| Subscriptions and licenses, a year | 119245 | 120000 | 149175 | Costs, sections 2 to 4 |
| Five-year total | 1089049 |   | 1,599,482.80 | Costs, sections 2 to 4 |
| Trial: error at 95 percent confidence, meters, with the recommended setting |   |   |   |   |
| Receiver and correction | Open sky | Restricted sky | Strictest class, open | Strictest class, restricted |
| Talus S8, SBAS (on issue now) | 0.8033 | 0.8425 | Class 3 | Class 3 |
| Talus SX1, SBAS | 0.77 | 0.8302 | Class 3 | Class 3 |
| Norvane GX5, L-band satellite | 0.1335 | 0.4771 | Class 2 | Class 3 |
| Norvane GX5, network RTK | 0.0391 | 0.0664 | Class 1 | Class 1 |
| Norvane GX5 pair, own radio base | 0.0284 | not tested | Class 1 | Not shown |
| Other figures used in the memorandum |   |   |   |   |
| Stored S8 positions to correct | 123434 |   |   | Stored\_Positions |
| Class 2 S8 positions on PTC track, to be re-measured in any case | 25648 |   |   | Stored\_Positions |
| Portal services to rebuild | 18 |   |   | Portal\_Services |
| Features with no qualified crew method, due June 2027 | 142 |   |   | Unmet\_Requirements |
| Survey crew days for those | 6 |   |   | Unmet\_Requirements |
| Sheets |   |   |   |   |
| Crew\_Equipment | Equipment, service, release and reason for every crew |   |   |   |
| Crew\_Summary | The same by craft |   |   |   |
| Kit\_by\_Set | Tablet and S8 for each of the 117 sets |   |   |   |
| Trial\_Results | Trial figures by receiver and sky class |   |   |   |
| Costs | Quantities, capital by year, subscriptions, five-year total, options |   |   |   |
| Schedule | Dated steps with freeze checks |   |   |   |
| Unmet\_Requirements | Where Class 1 or 2 is still not met |   |   |   |
| Stored\_Positions, Stored\_Positions\_Shift | Treatment of existing records |   |   |   |
| Portal\_Services | Services to rebuild and app settings |   |   |   |
| Subdivisions, Asset\_Codes, Crews, Crew\_by\_Subdivision | Coverage, sky, class rules; working for the crew assignment |   |   |   |
| Trial\_Calc, Trial\_Control, Datum\_Parameters | Trial working, one line per reading |   |   |   |
| Inputs, Notes | Prices, limits, dates; assumptions and sources |   |   |   |

**Sheet: Crew\_Equipment**

| Equipment and correction service for every crew, with the reason |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 108 roster lines. Equipment, service and release are linked to the Crews sheet, where the rules of ES-114 are applied by formula. Release 1 is issued January to February 2027, release 2 in March 2027. Subdivision codes are explained on the Subdivisions sheet. |   |   |   |   |   |   |   |   |   |   |
| Crew | Craft | Headquarters | Sets | Strictest class | Receiver | Correction service | GX5 release | Radio sets | Subdivisions worked | Reason |
| SG-101 | Signal maintenance | Grand Island | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | GRI | Class 2 on GRI is all open sky. L-band meets it and costs less. |
| SG-102 | Signal maintenance | Grand Island | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | KRN | Class 2 on KRN is all open sky. L-band meets it and costs less. |
| SG-103 | Signal maintenance | Grand Island | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | LXN; CLM | Class 2 on LXN, CLM is all open sky. L-band meets it and costs less. |
| SG-104 | Signal maintenance | Grand Island | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | CLM; FRM | Class 2 under restricted sky on FRM needs network RTK. |
| SG-105 | Signal maintenance | Grand Island | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | FRM; HST | Class 2 under restricted sky on FRM needs network RTK. |
| SG-106 | Signal maintenance | Grand Island | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | HST; AUR | Class 2 on HST is all open sky. L-band meets it and costs less. |
| SG-107 | Signal maintenance | Grand Island | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | AUR; ORD | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| SG-108 | Signal maintenance | Grand Island | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | ORD; LUP | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| SG-209 | Signal maintenance | Alliance | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | DUN | Class 2 on DUN: open sky but no qualifying network, so L-band. |
| SG-210 | Signal maintenance | Alliance | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | ALN | Class 2 on ALN is all open sky. L-band meets it and costs less. |
| SG-211 | Signal maintenance | Alliance | 1 | 2 | Talus S8 | SBAS (free) | - | 0 | BLM; VAL | Class 2 features are only on BLM: restricted sky and no qualifying network, so a GX5 would not meet Class 2 there either. Keep the S8 for Class 3 and refer Class 2 to Survey. |
| SG-212 | Signal maintenance | Alliance | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | CHD | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| SG-213 | Signal maintenance | Alliance | 1 | 2 | Talus S8 | SBAS (free) | - | 0 | EDG | Class 2 features are only on EDG: restricted sky and no qualifying network, so a GX5 would not meet Class 2 there either. Keep the S8 for Class 3 and refer Class 2 to Survey. |
| SG-214 | Signal maintenance | Seneca | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | SDH; ALN | Class 2 on SDH: open sky but no qualifying network, so L-band. L-band also meets Class 2 on ALN (open sky), so one service is enough. |
| SG-315 | Signal maintenance | McCook | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | MCK; OXF | Class 2 on MCK: open sky but no qualifying network, so L-band. L-band also meets Class 2 on OXF (open sky), so one service is enough. |
| SG-316 | Signal maintenance | Red Cloud | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | RED; IMP | Class 2 on RED: open sky but no qualifying network, so L-band. |
| SG-317 | Signal maintenance | McCook | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | NOR; CON | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| SG-318 | Signal maintenance | McCook | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | BEL; WRY | Class 2 on WRY: open sky but no qualifying network, so L-band. L-band also meets Class 2 on BEL (open sky), so one service is enough. |
| SG-319 | Signal maintenance | Beaver Creek | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | BVC; MCK | Class 2 on MCK: open sky but no qualifying network, so L-band. |
| SG-320 | Signal maintenance | McCook | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | OXF; RED | Class 2 on RED: open sky but no qualifying network, so L-band. L-band also meets Class 2 on OXF (open sky), so one service is enough. |
| SG-421 | Signal maintenance | Omaha | 1 | 2 | Norvane GX5 | Network RTK | 2 | 0 | OMT | Class 2 under restricted sky on OMT needs network RTK. |
| SG-422 | Signal maintenance | Lincoln | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | LCN; BLR | Class 2 under restricted sky on BLR needs network RTK. |
| SG-423 | Signal maintenance | Omaha | 1 | 2 | Norvane GX5 | Network RTK | 2 | 0 | SXC; CBF | Class 2 under restricted sky on CBF needs network RTK. |
| SG-424 | Signal maintenance | Omaha | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | NFK; ONL | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| SG-425 | Signal maintenance | Falls City | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | FLC | Class 2 on FLC is all open sky. L-band meets it and costs less. |
| SG-426 | Signal maintenance | Omaha | 0 | 2 | None | None | - | 0 | OMT | No kit of its own. Relief gang, uses the SG-421 truck and equipment. |
| SG-527 | Signal maintenance | Sidney | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | CHY; PNB | Class 2 on CHY: open sky but no qualifying network, so L-band. No qualified method for Class 2 on PNB (restricted sky, no network): refer to Survey. |
| SG-528 | Signal maintenance | Sidney | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | SID | Class 2 on SID is all open sky. L-band meets it and costs less. |
| SG-529 | Signal maintenance | Sidney | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | STR; BRU | Class 2 on STR, BRU is all open sky. L-band meets it and costs less. |
| SG-530 | Signal maintenance | Sidney | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | TOR; GUR | Class 2 on TOR: open sky but no qualifying network, so L-band. |
| SG-531 | Signal maintenance | Sidney | 0 | 2 | None | None | - | 0 | CHY; PNB | No kit of its own. Position abolished 30 June 2026, territory to SG-527. |
| TK-101 | Track inspection | Grand Island | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | FRM; HST | Class 2 under restricted sky on FRM needs network RTK. |
| TK-102 | Track inspection | Grand Island | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | HST; AUR | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-103 | Track inspection | Grand Island | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | KRN; LXN; CLM | Class 2 on KRN, LXN, CLM could be met by either service. Network RTK chosen: a hi-rail crew with verification work that stops and restarts all day. |
| TK-104 | Track inspection | Grand Island | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | LXN; CLM | Class 2 on LXN, CLM is all open sky. L-band meets it and costs less. |
| TK-105 | Track inspection | Fremont | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | FRM | Class 2 under restricted sky on FRM needs network RTK. |
| TK-106 | Track inspection | Grand Island | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | LXN; CLM; FRM | Class 2 under restricted sky on FRM needs network RTK. |
| TK-107 | Track inspection | Grand Island | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | ORD; LUP | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-208 | Track inspection | Valentine | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | VAL | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-209 | Track inspection | Alliance | 1 | 2 | Talus S8 | SBAS (free) | - | 0 | BLM; VAL | Class 2 features are only on BLM: restricted sky and no qualifying network, so a GX5 would not meet Class 2 there either. Keep the S8 for Class 3 and refer Class 2 to Survey. |
| TK-210 | Track inspection | Alliance | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | EDG; DUN | Class 2 on DUN: open sky but no qualifying network, so L-band. No qualified method for Class 2 on EDG (restricted sky, no network): refer to Survey. |
| TK-211 | Track inspection | Alliance | 1 | 2 | Talus S8 | SBAS (free) | - | 0 | CRW | Class 2 features are only on CRW: restricted sky and no qualifying network, so a GX5 would not meet Class 2 there either. Keep the S8 for Class 3 and refer Class 2 to Survey. |
| TK-212 | Track inspection | Alliance | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | CHD; BRD | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-213 | Track inspection | Alliance | 0 | 3 | None | None | - | 0 | CHD; BRD | No kit of its own. Abolished 1 July 2026, combined with TK-212. |
| TK-214 | Track inspection | Alliance | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | ALN | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-315 | Track inspection | McCook | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | WRY | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-316 | Track inspection | Concordia | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | CON; BEL | Class 2 on BEL is all open sky. L-band meets it and costs less. |
| TK-317 | Track inspection | Red Cloud | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | RED | Class 2 on RED: open sky but no qualifying network, so L-band. |
| TK-318 | Track inspection | Norton | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | NOR; CON | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-319 | Track inspection | McCook | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | MCK; OXF | Class 2 on MCK: open sky but no qualifying network, so L-band. L-band also meets Class 2 on OXF (open sky), so one service is enough. |
| TK-320 | Track inspection | McCook | 1 | 2 | Norvane GX5 | L-band | 2 | 0 | BEL; WRY; BVC | Class 2 on WRY: open sky but no qualifying network, so L-band. L-band also meets Class 2 on BEL (open sky), so one service is enough. Deliver to Belleville (headquarters moves Sept 2026). |
| TK-321 | Track inspection | McCook | 1 | 2 | Norvane GX5 | L-band | 1 | 0 | MCK; OXF | Class 2 on MCK: open sky but no qualifying network, so L-band. L-band also meets Class 2 on OXF (open sky), so one service is enough. |
| TK-422 | Track inspection | Sioux City | 1 | 2 | Norvane GX5 | Network RTK | 2 | 0 | SXC; CBF; NFK | Class 2 under restricted sky on CBF needs network RTK. |
| TK-423 | Track inspection | Norfolk | 1 | 3 | Talus S8 | SBAS (free) | - | 0 | NFK; ONL | Nothing stricter than Class 3. The S8 meets it in any sky once its location setting is corrected. |
| TK-424 | Track inspection | Omaha | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | FLC; WAH; OMT | Class 2 under restricted sky on OMT needs network RTK. |
| TK-425 | Track inspection | Plattsmouth | 1 | 2 | Norvane GX5 | Network RTK | 1 | 0 | PLM; LCN; BLR | Class 2 under restricted sky on PLM, BLR needs network RTK. |
| TK-426 | Track inspection | Omaha | 1 | 2 | Norvane GX5 | Network RTK | 2 | 0 | BLR; SXC | Class 2 under restricted sky on BLR needs network RTK. |

… (52 more rows in the original file)

**Sheet: Crew\_Summary**

| Equipment by craft |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counts of sets, from the Crews sheet. |   |   |   |   |   |   |   |   |   |   |
| Craft | Sets | GX5 | S8 | Tablet only | GX5 on network RTK only | GX5 on L-band only | GX5 on both services | Radio sets | GX5 in release 1 | GX5 in release 2 |
| Signal maintenance | 29 | 22 | 7 | 0 | 5 | 17 | 0 | 0 | 11 | 11 |
| Track inspection | 31 | 17 | 14 | 0 | 10 | 7 | 0 | 0 | 11 | 6 |
| Bridge inspection | 17 | 17 | 0 | 0 | 9 | 0 | 8 | 3 | 12 | 5 |
| Crossing program | 5 | 5 | 0 | 0 | 2 | 0 | 3 | 0 | 5 | 0 |
| Real estate and right-of-way | 11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Vegetation control | 14 | 0 | 4 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| Environmental field services | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Facilities | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 117 | 61 | 43 | 13 | 26 | 24 | 11 | 3 | 39 | 22 |

**Sheet: Kit\_by\_Set**

| Tablet and S8 by set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each of the 117 sets. Field Maps needs Android 10; NavLink on a GX5 needs Android 13. "Highest Android" is the maker's limit for the model. Serial numbers and tags are from the June and July 2026 exports. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crew | Set | Receiver | GX5 release | S8 on issue | S8 condition, June 2026 | S8 kept for this set | Tablet now | Model | Android now | Highest Android | Tablet action | Tablet after | Model after | Highest Android after | Needed Android |
| SG-101 | 1 | Norvane GX5 | 2 | S8-20109 | Serviceable | Return to pool | TB-3102 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3102 | Galaxy Tab Active3 | 13 | 13 |
| SG-102 | 1 | Norvane GX5 | 1 | S8-20116 | Serviceable | Return to pool | TB-3103 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3103 | Galaxy Tab Active5 | 16 | 13 |
| SG-103 | 1 | Norvane GX5 | 2 | S8-20121 | Serviceable | Return to pool | TB-3105 | Galaxy Tab Active Pro | 11 | 11 | Take TB-3347 from VG-101 | TB-3347 | Galaxy Tab Active3 | 13 | 13 |
| SG-104 | 1 | Norvane GX5 | 1 | S8-20129 | Serviceable | Return to pool | TB-3108 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3108 | Galaxy Tab Active3 | 13 | 13 |
| SG-105 | 1 | Norvane GX5 | 1 | S8-20133 | Serviceable | Return to pool | TB-3109 | Galaxy Tab Active Pro | 11 | 11 | Take TB-3394 from FC-101 | TB-3394 | Galaxy Tab Active5 | 16 | 13 |
| SG-106 | 1 | Norvane GX5 | 2 | S8-20141 | Serviceable | Return to pool | TB-3113 | Galaxy Tab Active2 | 9 | 9 | Replace with new tablet from stores | TB-3998 | Galaxy Tab Active5 | 16 | 13 |
| SG-107 | 1 | Talus S8 | - | S8-20150 | Serviceable | S8-20150 | TB-3116 | Galaxy Tab Active Pro | 11 | 11 | Keep | TB-3116 | Galaxy Tab Active Pro | 11 | 10 |
| SG-108 | 1 | Talus S8 | - | S8-20158 | Serviceable | S8-20158 | TB-3120 | Galaxy Tab Active3 | 12 | 13 | Keep | TB-3120 | Galaxy Tab Active3 | 13 | 10 |
| SG-209 | 1 | Norvane GX5 | 1 | S8-20160 | Serviceable | Return to pool | TB-3123 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3123 | Galaxy Tab Active3 | 13 | 13 |
| SG-210 | 1 | Norvane GX5 | 1 | S8-20168 | Serviceable | Return to pool | TB-3125 | Galaxy Tab Active2 | 9 | 9 | Replace with new tablet from stores | TB-3990 | Galaxy Tab Active5 | 16 | 13 |
| SG-211 | 1 | Talus S8 | - | S8-20177 | Serviceable | S8-20177 | TB-3128 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3128 | Galaxy Tab Active5 | 16 | 10 |
| SG-212 | 1 | Talus S8 | - | S8-20185 | Serviceable | S8-20185 | TB-3132 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3132 | Galaxy Tab Active3 | 13 | 10 |
| SG-213 | 1 | Talus S8 | - | S8-20188 | Serviceable | S8-20188 | TB-3133 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3133 | Galaxy Tab Active3 | 13 | 10 |
| SG-214 | 1 | Norvane GX5 | 1 | S8-20191 | Serviceable | Return to pool | TB-3137 | Galaxy Tab Active Pro | 11 | 11 | Replace with new tablet from stores | TB-3993 | Galaxy Tab Active5 | 16 | 13 |
| SG-315 | 1 | Norvane GX5 | 1 | S8-20195 | Serviceable | Return to pool | TB-3141 | Galaxy Tab Active3 | 12 | 13 | Keep; upgrade to Android 13 (free) | TB-3141 | Galaxy Tab Active3 | 13 | 13 |
| SG-316 | 1 | Norvane GX5 | 2 | S8-20203 | Serviceable | Return to pool | TB-3143 | Galaxy Tab Active3 | 12 | 13 | Keep; upgrade to Android 13 (free) | TB-3143 | Galaxy Tab Active3 | 13 | 13 |
| SG-317 | 1 | Talus S8 | - | S8-20205 | Serviceable | S8-20205 | TB-3147 | Galaxy Tab Active3 | 12 | 13 | Keep | TB-3147 | Galaxy Tab Active3 | 13 | 10 |
| SG-318 | 1 | Norvane GX5 | 2 | S8-20207 | Battery will not hold charge | Return to pool | TB-3150 | Galaxy Tab Active3 | 12 | 13 | Keep; upgrade to Android 13 (free) | TB-3150 | Galaxy Tab Active3 | 13 | 13 |
| SG-319 | 1 | Norvane GX5 | 2 | S8-20215 | Serviceable | Return to pool | TB-3152 | Galaxy Tab Active Pro | 11 | 11 | Replace with new tablet from stores | TB-3997 | Galaxy Tab Active5 | 16 | 13 |
| SG-320 | 1 | Norvane GX5 | 1 | S8-20223 | Serviceable | Return to pool | TB-3156 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3156 | Galaxy Tab Active3 | 13 | 13 |
| SG-421 | 1 | Norvane GX5 | 2 | S8-20230 | Battery will not hold charge | Return to pool | TB-3157 | Galaxy Tab Active Pro | 11 | 11 | Take TB-3365 from VG-407 | TB-3365 | Galaxy Tab Active5 | 16 | 13 |
| SG-422 | 1 | Norvane GX5 | 1 | S8-20234 | Unserviceable, antenna port | Return to pool | TB-3159 | Galaxy Tab Active3 | 12 | 13 | Keep; upgrade to Android 13 (free) | TB-3159 | Galaxy Tab Active3 | 13 | 13 |
| SG-423 | 1 | Norvane GX5 | 2 | S8-20240 | Serviceable | Return to pool | TB-3160 | Galaxy Tab Active Pro | 11 | 11 | Take TB-3368 from VG-407 | TB-3368 | Galaxy Tab Active5 | 16 | 13 |
| SG-424 | 1 | Talus S8 | - | S8-20246 | Serviceable | S8-20246 | TB-3163 | Galaxy Tab Active3 | 11 | 13 | Keep | TB-3163 | Galaxy Tab Active3 | 13 | 10 |
| SG-425 | 1 | Norvane GX5 | 1 | S8-20254 | Serviceable | Return to pool | TB-3165 | Galaxy Tab Active3 | 11 | 13 | Keep; upgrade to Android 13 (free) | TB-3165 | Galaxy Tab Active3 | 13 | 13 |
| SG-527 | 1 | Norvane GX5 | 2 | S8-20261 | Serviceable | Return to pool | TB-3169 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3169 | Galaxy Tab Active5 | 16 | 13 |
| SG-528 | 1 | Norvane GX5 | 1 | S8-20269 | Serviceable | Return to pool | TB-3172 | Galaxy Tab Active3 | 11 | 13 | Keep; upgrade to Android 13 (free) | TB-3172 | Galaxy Tab Active3 | 13 | 13 |
| SG-529 | 1 | Norvane GX5 | 2 | S8-20277 | Serviceable | Return to pool | TB-3173 | Galaxy Tab Active2 | 9 | 9 | Replace with purchased tablet | Purchase 3 | Galaxy Tab Active5 | 16 | 13 |
| SG-530 | 1 | Norvane GX5 | 2 | S8-20282 | Serviceable | Return to pool | TB-3176 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3176 | Galaxy Tab Active3 | 13 | 13 |
| TK-101 | 1 | Norvane GX5 | 1 | S8-20295 | Battery will not hold charge | Return to pool | TB-3178 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3178 | Galaxy Tab Active5 | 16 | 13 |
| TK-102 | 1 | Talus S8 | - | S8-20301 | Serviceable | S8-20301 | TB-3182 | Galaxy Tab Active3 | 12 | 13 | Keep | TB-3182 | Galaxy Tab Active3 | 13 | 10 |
| TK-103 | 1 | Norvane GX5 | 1 | S8-20306 | Serviceable | Return to pool | TB-3185 | Galaxy Tab Active3 | 12 | 13 | Keep; upgrade to Android 13 (free) | TB-3185 | Galaxy Tab Active3 | 13 | 13 |
| TK-104 | 1 | Norvane GX5 | 2 | S8-20314 | Serviceable | Return to pool | TB-3189 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3189 | Galaxy Tab Active5 | 16 | 13 |
| TK-105 | 1 | Norvane GX5 | 1 | S8-20321 | Unserviceable, antenna port | Return to pool | TB-3191 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3191 | Galaxy Tab Active3 | 13 | 13 |
| TK-106 | 1 | Norvane GX5 | 1 | S8-20325 | Serviceable | Return to pool | TB-3193 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3193 | Galaxy Tab Active3 | 13 | 13 |
| TK-107 | 1 | Talus S8 | - | S8-20334 | Serviceable | S8-20334 | TB-3196 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3196 | Galaxy Tab Active3 | 13 | 10 |
| TK-208 | 1 | Talus S8 | - | S8-20343 | Serviceable | S8-20343 | TB-3197 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3197 | Galaxy Tab Active5 | 16 | 10 |
| TK-209 | 1 | Talus S8 | - | S8-20349 | Serviceable | S8-20349 | TB-3198 | Galaxy Tab Active Pro | 11 | 11 | Keep | TB-3198 | Galaxy Tab Active Pro | 11 | 10 |
| TK-210 | 1 | Norvane GX5 | 1 | S8-20358 | Unserviceable, water damage | Return to pool | TB-3199 | Galaxy Tab Active3 | 11 | 13 | Keep; upgrade to Android 13 (free) | TB-3199 | Galaxy Tab Active3 | 13 | 13 |
| TK-211 | 1 | Talus S8 | - | S8-20365 | Serviceable | S8-20365 | TB-3203 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3203 | Galaxy Tab Active5 | 16 | 10 |
| TK-212 | 1 | Talus S8 | - | S8-20372 | Serviceable | S8-20372 | TB-3207 | Galaxy Tab Active2 | 9 | 9 | Take TB-3137 from SG-214 | TB-3137 | Galaxy Tab Active Pro | 11 | 10 |
| TK-214 | 1 | Talus S8 | - | S8-20383 | Serviceable | S8-20383 | TB-3212 | Galaxy Tab Active3 | 12 | 13 | Keep | TB-3212 | Galaxy Tab Active3 | 13 | 10 |
| TK-315 | 1 | Talus S8 | - | S8-20391 | Serviceable | S8-20391 | TB-3214 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3214 | Galaxy Tab Active3 | 13 | 10 |
| TK-316 | 1 | Norvane GX5 | 2 | S8-20398 | Battery will not hold charge | Return to pool | TB-3216 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3216 | Galaxy Tab Active5 | 16 | 13 |
| TK-317 | 1 | Norvane GX5 | 2 | S8-20406 | Serviceable | Return to pool | TB-3220 | Galaxy Tab Active2 | 9 | 9 | Replace with purchased tablet | Purchase 2 | Galaxy Tab Active5 | 16 | 13 |
| TK-318 | 1 | Talus S8 | - | S8-20409 | Unserviceable, antenna port | S8-20680 | TB-3224 | Galaxy Tab Active3 | 11 | 13 | Keep | TB-3224 | Galaxy Tab Active3 | 13 | 10 |
| TK-319 | 1 | Norvane GX5 | 1 | S8-20412 | Serviceable | Return to pool | TB-3228 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3228 | Galaxy Tab Active3 | 13 | 13 |
| TK-320 | 1 | Norvane GX5 | 2 | S8-20418 | Serviceable | Return to pool | TB-3230 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3230 | Galaxy Tab Active3 | 13 | 13 |
| TK-321 | 1 | Norvane GX5 | 1 | S8-20423 | Serviceable | Return to pool | TB-3234 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3234 | Galaxy Tab Active3 | 13 | 13 |
| TK-422 | 1 | Norvane GX5 | 2 | S8-20425 | Serviceable | Return to pool | TB-3237 | Galaxy Tab Active3 | 11 | 13 | Keep; upgrade to Android 13 (free) | TB-3237 | Galaxy Tab Active3 | 13 | 13 |
| TK-423 | 1 | Talus S8 | - | S8-20429 | Serviceable | S8-20429 | TB-3239 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3239 | Galaxy Tab Active3 | 13 | 10 |
| TK-424 | 1 | Norvane GX5 | 1 | S8-20432 | Serviceable | Return to pool | TB-3241 | Galaxy Tab Active2 | 9 | 9 | Replace with new tablet from stores | TB-3991 | Galaxy Tab Active5 | 16 | 13 |
| TK-425 | 1 | Norvane GX5 | 1 | S8-20436 | Serviceable | Return to pool | TB-3242 | Galaxy Tab Active3 | 13 | 13 | Keep | TB-3242 | Galaxy Tab Active3 | 13 | 13 |
| TK-426 | 1 | Norvane GX5 | 2 | S8-20442 | Serviceable | Return to pool | TB-3243 | Galaxy Tab Active Pro | 11 | 11 | Take TB-3336 from RW-409 | TB-3336 | Galaxy Tab Active5 | 16 | 13 |
| TK-427 | 1 | Talus S8 | - | S8-20444 | Serviceable | S8-20444 | TB-3245 | Galaxy Tab Active3 | 12 | 13 | Keep | TB-3245 | Galaxy Tab Active3 | 13 | 10 |
| TK-428 | 1 | Talus S8 | - | S8-20451 | Serviceable | S8-20451 | TB-3246 | Galaxy Tab Active5 | 14 | 16 | Keep | TB-3246 | Galaxy Tab Active5 | 16 | 10 |
| TK-529 | 1 | Talus S8 | - | S8-20460 | Serviceable | S8-20460 | TB-3247 | Galaxy Tab Active Pro | 11 | 11 | Keep | TB-3247 | Galaxy Tab Active Pro | 11 | 10 |

… (75 more rows and more columns in the original file)

**Sheet: Trial\_Results**

| What the trial shows |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every figure is a live formula over the Trial\_Calc sheet. "95%" is the horizontal or vertical error at 95 percent confidence, the measure ES-114 uses. The NSSDA factor 1.7308 is applied to the horizontal RMSE; where east and north errors differ this gives a slightly higher, safer figure than the … |   |   |   |   |   |   |   |   |   |   |
| 1. As it will be used: each receiver with the setting we recommend |   |   |   |   |   |   |   |   |   |   |
| Receiver and correction | Sky | Positions | Mean east error | Mean north error | RMSE east | RMSE north | RMSE horizontal | 95% horizontal | 95% vertical | Strictest class met |
| A  Talus S8, SBAS (on issue now), fixed shift in the app | Open | 50 | -0.2555 | -0.1108 | 0.3653 | 0.2863 | 0.4641 | 0.8033 | 1.0274 | Class 3 |
| A  Talus S8, SBAS (on issue now), fixed shift in the app | Restricted | 42 | -0.2625 | -0.0991 | 0.3881 | 0.2938 | 0.4867 | 0.8425 | 1.183 | Class 3 |
| B  Talus SX1, SBAS, fixed shift in the app | Open | 50 | -0.2938 | -0.052 | 0.3742 | 0.2406 | 0.4449 | 0.77 | 0.8833 | Class 3 |
| B  Talus SX1, SBAS, fixed shift in the app | Restricted | 42 | -0.2971 | -0.0383 | 0.3984 | 0.2672 | 0.4797 | 0.8302 | 1.0403 | Class 3 |
| C  Norvane GX5, L-band satellite, NavLink Pro | Open | 50 | 0.011 | -0.0137 | 0.0541 | 0.0549 | 0.0771 | 0.1335 | 0.2291 | Class 2 |
| C  Norvane GX5, L-band satellite, NavLink Pro | Restricted | 42 | 0.0113 | -0.0156 | 0.1949 | 0.195 | 0.2757 | 0.4771 | 0.6873 | Class 3 |
| D  Norvane GX5, network RTK, no shift needed | Open | 46 | 0.003 | 0.004 | 0.0159 | 0.016 | 0.0226 | 0.0391 | 0.0685 | Class 1 |
| D  Norvane GX5, network RTK, no shift needed | Restricted | 40 | 0.0032 | 0.0039 | 0.0271 | 0.0271 | 0.0383 | 0.0664 | 0.1051 | Class 1 |
| E  Norvane GX5 pair, own radio base, no shift needed | Open | 18 | -0.002 | 0.003 | 0.0115 | 0.0117 | 0.0164 | 0.0284 | 0.0522 | Class 1 |
| E  Norvane GX5 pair, own radio base, no shift needed | Restricted | 0 | not tested | not tested | not tested | not tested | not tested | not tested | not tested | Not shown |
| 2. As logged in May, with the crews' present setting (this is what Mr. Vega's crews and Ms. Bishop's notes describe) |   |   |   |   |   |   |   |   |   |   |
| Receiver and correction | Sky | Positions | Mean east error | Mean north error | RMSE east | RMSE north | RMSE horizontal | 95% horizontal | 95% vertical | Strictest class met |
| A  Talus S8, SBAS (on issue now) | Open | 50 | -1.2199 | 0.6117 | 1.2478 | 0.6674 | 1.4151 | 2.4492 | 2.0123 | No class above 4 |
| A  Talus S8, SBAS (on issue now) | Restricted | 42 | -1.1899 | 0.6523 | 1.224 | 0.7069 | 1.4135 | 2.4465 | 2.1223 | No class above 4 |
| A  Talus S8, SBAS (on issue now) | Both | 92 | -1.2062 | 0.6302 | 1.237 | 0.6858 | 1.4144 | 2.448 | 2.0632 | No class above 4 |
| B  Talus SX1, SBAS | Open | 50 | -1.2581 | 0.6705 | 1.2816 | 0.7111 | 1.4657 | 2.5368 | 2.1012 | No class above 4 |
| B  Talus SX1, SBAS | Restricted | 42 | -1.2245 | 0.7131 | 1.2536 | 0.761 | 1.4665 | 2.5382 | 2.2167 | No class above 4 |
| B  Talus SX1, SBAS | Both | 92 | -1.2428 | 0.6899 | 1.2689 | 0.7343 | 1.466 | 2.5374 | 2.1547 | No class above 4 |
| C  Norvane GX5, L-band satellite | Open | 50 | -1.2304 | 0.6319 | 1.2316 | 0.6351 | 1.3857 | 2.3984 | 1.8022 | No class above 4 |
| C  Norvane GX5, L-band satellite | Restricted | 42 | -1.1965 | 0.6709 | 1.2149 | 0.7012 | 1.4027 | 2.4278 | 1.9472 | No class above 4 |
| C  Norvane GX5, L-band satellite | Both | 92 | -1.2149 | 0.6497 | 1.224 | 0.6661 | 1.3935 | 2.4119 | 1.8698 | No class above 4 |
| D  Norvane GX5, network RTK | Open | 46 | 0.003 | 0.004 | 0.0159 | 0.016 | 0.0226 | 0.0391 | 0.0685 | Class 1 |
| D  Norvane GX5, network RTK | Restricted | 40 | 0.0032 | 0.0039 | 0.0271 | 0.0271 | 0.0383 | 0.0664 | 0.1051 | Class 1 |
| D  Norvane GX5, network RTK | Both | 86 | 0.0031 | 0.004 | 0.0218 | 0.0219 | 0.0309 | 0.0535 | 0.0875 | Class 1 |
| E  Norvane GX5 pair, own radio base | Open | 18 | -0.002 | 0.003 | 0.0115 | 0.0117 | 0.0164 | 0.0284 | 0.0522 | Class 1 |
| E  Norvane GX5 pair, own radio base | Restricted | 0 | not tested | not tested | not tested | not tested | not tested | not tested | not tested | Not shown |
| E  Norvane GX5 pair, own radio base | Both | 18 | -0.002 | 0.003 | 0.0115 | 0.0117 | 0.0164 | 0.0284 | 0.0522 | Class 1 |
| 3. L-band with the portal setting only (no NavLink Pro): why the license is needed |   |   |   |   |   |   |   |   |   |   |
| Receiver and correction | Sky | Positions | Mean east error | Mean north error | RMSE east | RMSE north | RMSE horizontal | 95% horizontal | 95% vertical | Strictest class met |
| C  Norvane GX5, L-band satellite, fixed shift in the app | Open | 50 | -0.266 | -0.0906 | 0.2713 | 0.1062 | 0.2914 | 0.5043 | 0.2364 | Class 3 |
| C  Norvane GX5, L-band satellite, fixed shift in the app | Restricted | 42 | -0.2691 | -0.0806 | 0.3319 | 0.213 | 0.3944 | 0.6826 | 0.6896 | Class 3 |
| 4. Network RTK given the S8 setting by mistake: why the GX5s need their own device group |   |   |   |   |   |   |   |   |   |   |
| Receiver and correction | Sky | Positions | Mean east error | Mean north error | RMSE east | RMSE north | RMSE horizontal | 95% horizontal | 95% vertical | Strictest class met |
| D  Norvane GX5, network RTK, fixed shift in the app | Open | 46 | 0.9657 | -0.7181 | 0.9668 | 0.7187 | 1.2046 | 2.085 | 1.8527 | No class above 4 |
| D  Norvane GX5, network RTK, fixed shift in the app | Restricted | 40 | 0.9245 | -0.7503 | 0.9257 | 0.751 | 1.1921 | 2.0632 | 1.9004 | No class above 4 |
| 5. Check against the preliminary figures of 22 May 2026 (both sky classes, as logged) |   |   |   |   |   |   |   |   |   |   |
| Receiver and correction | Positions, notes | Positions, here | RMSE, notes | RMSE, here | Agrees? |   |   |   |   |   |
| A  Talus S8, SBAS (on issue now) | 92 | 92 | 1.41 | 1.4144 | OK |   |   |   |   |   |
| B  Talus SX1, SBAS | 92 | 92 | 1.47 | 1.466 | OK |   |   |   |   |   |
| C  Norvane GX5, L-band satellite | 92 | 92 | 1.39 | 1.3935 | OK |   |   |   |   |   |
| D  Norvane GX5, network RTK | 86 | 86 | 0.031 | 0.0309 | OK |   |   |   |   |   |
| E  Norvane GX5 pair, own radio base | 18 | 18 | 0.016 | 0.0164 | OK |   |   |   |   |   |
| 6. Waiting time after power-on |   |   |   |   |   |   |   |   |   |   |
| Measure | Minutes | Meaning |   |   |   |   |   |   |   |   |
| L-band: latest reading that was still converging | 16 | No position may be stored yet |   |   |   |   |   |   |   |   |
| L-band: earliest reading that had converged | 19 | Plan on 20 to 30 minutes; supplier states under 25 typical |   |   |   |   |   |   |   |   |
| Network RTK: latest time of a fixed position | 6 | All network RTK fixes were logged within this time |   |   |   |   |   |   |   |   |
| The trial did not time how long L-band takes to recover after a bridge or cut. The supplier says only that it reconverges. |   |   |   |   |   |   |   |   |   |   |
| 7. How long the fixed S8 setting stays inside Class 3 |   |   |   |   |   |   |   |   |   |   |
| The continent moves about 2 cm a year against the satellite frame. The app setting cannot follow it, so S8 error grows slowly. |   |   |   |   |   |   |   |   |   |   |
| Date | Decimal year | Added east error, m | Added north error, m | 95% open | 95% restricted | Inside Class 3? |   |   |   |   |
| Trial, May 2026 | 2026.36 | 0 | 0 | 0.8033 | 0.8425 | OK |   |   |   |   |
| Setting in use, March 2027 | 2027.17 | -0.0137 | -0.0037 | 0.8182 | 0.8568 | OK |   |   |   |   |
| Mid-life, 2030 | 2030 | -0.0617 | -0.0167 | 0.8736 | 0.9104 | OK |   |   |   |   |
| End of five years, March 2032 | 2032.17 | -0.0985 | -0.0267 | 0.9192 | 0.9548 | OK |   |   |   |   |
| Limits of this evidence: (a) the fixed and dated shifts were calculated from the May log, not used in the field; ES-114 7.2 requires a confirming trial. (b) Vertical error is against ellipsoid height; the conversion to NAVD 88 elevation was not tested. (c) The radio base has 18 positions at 9 … |   |   |   |   |   |   |   |   |   |   |

**Sheet: Costs**

| Cost of the recommendation and of the Norvane fleet offer |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| US dollars, no discounting or inflation, five full years of service for every kit (ECC-26-31). Quantities come from the Crews and Kit\_by\_Set sheets, prices and limits from Inputs. Staff time, training and the portal upgrade are budgeted elsewhere. No sales tax or freight appears in either … |   |   |   |   |   |   |
| 1. Quantities |   |   |   |   |   |   |
| Item | Total | 2026 release | 2027 release |   |   | How worked |
| GX5 receivers for crews | 61 | 39 | 22 |   |   | Crews sheet. Verification crews first |
| Spare GX5 receivers | 4 | 2 | 2 |   |   | One for every twenty, rounded up |
| GX5 receivers and field kits bought | 65 | 41 | 24 |   |   |   |
| Radio sets | 3 | 1 | 2 |   |   | First set in 2026 for the qualifying trial; the other two only if it passes |
| Tablets | 3 | 3 | 0 |   |   | Kit\_by\_Set sheet |
| S8 battery packs | 86 | 43 | 43 |   |   | One pack per retained S8 in 2026 and one in 2027 |
| 2. Capital |   |   |   |   |   |   |
| Item | Unit price | 2026 | 2027 | Total |   | How worked |
| GX5 discount reached | 0.1 |   |   |   |   | Set by the whole blanket order |
| GX5 receivers, after discount | 6732 | 276012 | 161568 | 437580 |   |   |
| Field kits | 615 | 25215 | 14760 | 39975 |   |   |
| Radio sets | 2350 | 2350 | 4700 | 7050 |   |   |
| Tablets | 905 | 2715 | 0 | 2715 |   |   |
| S8 battery packs | 64 | 2752 | 2752 | 5504 |   |   |
| Capital |   | 309044 | 183780 | 492824 |   |   |
| Limit |   | 315000 | 225000 | 540000 |   |   |
| Left under the limit |   | 5956 | 41220 | 47176 |   |   |
| Check |   | OK | OK | OK |   |   |
| First release no larger than the supplier allows |   | OK |   |   |   |   |
| 3. Annual subscriptions and app licenses (from 2027) |   |   |   |   |   |   |
| Item | Price a year | Receivers | Cost a year | Five years |   | How worked |
| PrairieNet network RTK | 1950 | 37 | 72150 | 360750 |   | Includes GX5s that carry both services |
| Norvane L-band | 1180 | 35 | 41300 | 206500 |   | Includes GX5s that carry both services |
| NavLink Pro | 95 | 61 | 5795 | 28975 |   | Every GX5: converts L-band and SBAS fallback |
| Annual cost |   |   | 119245 | 596225 |   |   |
| Limit |   |   | 120000 |   |   |   |
| Left under the limit |   |   | 755 |   |   |   |
| Check |   |   | OK |   |   |   |
| 2027 will be a little lower because second-release subscriptions start in March. The full-year figure is used so each kit has five full years. |   |   |   |   |   |   |
| 4. Five-year total and comparison |   |   |   |   |   |   |
|   | Recommendation | Norvane fleet offer | Difference |   |   | Notes |
| GX5 receivers for crews | 61 | 117 |   |   |   |   |
| Spare GX5 receivers | 4 | 6 |   |   |   |   |
| GX5 price after discount | 6732 | 6133.6 |   |   |   | Fleet order passes 100 units, so 18 percent |
| GX5 receivers and field kits | 477555 | 830078 | 352523 |   |   |   |
| Tablets | 2715 | 23530 | 20815 |   |   | Fleet offer needs Android 13 on every set |
| Radio sets and S8 batteries | 12554 | 0 | -12554 |   |   |   |
| Capital | 492824 | 853608 | 360784 |   |   |   |
| Subscriptions and licenses, a year | 119245 | 149175 | 29930 |   |   | L-band and NavLink Pro on every set |
| Subscriptions and licenses, five years | 596225 | 745875 | 149650 |   |   |   |
| Five-year total | 1089049 | 1,599,482.80 | 510434 |   |   |   |
| Two-year capital limit | 540000 | 540000 |   |   |   |   |
| Capital against limit | OK | OVER by 313,608 |   |   |   |   |
| Annual cost against limit | OK | OVER by 29,175 |   |   |   |   |
| Class 1 sets given a method that meets Class 1 | 22 | 0 |   |   |   | L-band does not meet Class 1. Sets on network RTK, where it reaches |
| PTC Class 2 features on Fremont (restricted sky) | Met, network RTK | Not met, L-band |   |   |   | 164 features due by 30 June 2027 |
| 5. Other options priced |   |   |   |   |   |   |
| Option | Capital | Cost a year | Five-year total | Capital limit | Annual limit | Why not |
| Replace the S8s too: same GX5 plan plus an SX1 for every Class 3 set | 599100 | 119245 | 1195325 | OVER | OK | Over the capital limit. The SX1 meets Class 3, which the S8 already meets |
| Same equipment, network RTK for every crew where the network reaches all its Class 2 work | 492824 | 126945 | 1127549 | OK | OVER | Over the annual limit. L-band meets Class 2 under open sky |
| Same equipment, L-band for every crew that can use it | 492824 | 116935 | 1077499 | OK | OK | Cheapest that qualifies. We spend the difference so three hi-rail crews with verification work avoid the 20 to 30 minute wait |
| Add a base receiver, kit and radio for each of the eight single-set crews with Class 1 shots out of network reach | 570400 | 119245 | 1166625 | OVER | OK | Over the capital limit, and the method is not yet qualified. Four could be bought with the 2027 money left |

**Sheet: Schedule**

| Schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Dates in bold are formulas tied to Inputs. "Field change" marks any step that alters a system field crews use or issues equipment; none may fall in a freeze (14 September to 30 November 2026, 19 December 2026 to 3 January 2027). |   |   |   |   |   |   |   |
| No. | Step | Start | End | Who | Field change? | Freeze check | Why then, or what it depends on |
| 1 | Withdraw the 10 and 11 October portal booking and ask for 23 and 24 January 2027 | 2026-08-03 | 2026-08-28 | GIS, T. Black | No | - | October is inside the freeze. IT needs 30 days' notice: no later than 9 September, as the outage starts Friday 9 October |
| 2 | Confirming trial: S8 with the fixed shift; GX5 L-band with NavLink Pro; elevations in NAVD 88 | 2026-08-10 | 2026-09-04 | Y. Murphy, K. Bishop | No | - | ES-114 7.2: a changed setting is a changed method. Needs a loan GX5 from Norvane; if none, test the GX5 part on delivered units in step 11 |
| 3 | Committee decides | 2026-08-20 | 2026-08-20 | Committee | No | - |   |
| 4 | Place the Norvane blanket order for both releases; order radio set, 3 tablets and S8 packs; give IT ten working days' notice of the S8 setting | 2026-08-21 | 2026-08-21 | J. Elliott, GIS | No | - | Last safe order date is 25 September: 12 weeks before 18 December, and before prices lapse on 30 September |
| 5 | Replace unserviceable S8s from receivers released by Class 4 crews | 2026-08-24 | 2026-09-11 | Divisions | Yes | OK | Seven sets. Existing stock, no cost |
| 6 | Push the corrected S8 location setting to all devices | 2026-09-09 | 2026-09-11 | T. Black | Yes | OK | Only after the Chief Surveyor signs step 2. If not signed by 8 September, move to 1 December |
| 7 | Rebuild the 18 ArcMap services in ArcGIS Pro and test them, with the five field maps, on the 11.5 copy | 2026-08-31 | 2026-11-20 | GIS, service owners | No | - | Test copy is ready 31 August. Live services are untouched, so this can run through the freeze |
| 8 | Freeze: no field change | 2026-09-14 | 2026-11-30 | All | No | - |   |
| 9 | Prepare, test and get approval for the correction of stored positions, on the copy | 2026-09-14 | 2026-11-20 | GIS, Y. Murphy | No | - | ES-114 8.2: written method, saved originals, Chief Surveyor's approval |
| 10 | First release delivered and invoiced: 41 GX5, one radio set | 2026-11-13 | 2026-11-13 | Norvane | No | - | Receive into stores. Five weeks ahead of 18 December |
| 11 | Check every GX5 on a monument; radio base trial on 20 or more stations, open and restricted | 2026-11-16 | 2026-12-18 | Y. Murphy, K. Bishop | No | - | Survey work only, not issue to crews. Result decides the other two radio sets |
| 12 | Set up the second device group for GX5 tablets; push Field Maps to every tablet that can run it; exchange tablets | 2026-12-01 | 2026-12-18 | T. Black, divisions | Yes | OK | Ten working days' notice: give it by 10 November. Field Maps works on the present portal, so it goes first. The 12 oldest tablets are replaced in these weeks |
| 13 | Correct the stored S8 positions | 2026-12-12 | 2026-12-13 | GIS | Yes | OK | Before the first GX5 positions arrive, so corrected and uncorrected never mix |
| 14 | Year-end freeze | 2026-12-19 | 2027-01-03 | All | No | - |   |
| 15 | Call off the second release; start subscriptions as kits are issued | 2027-01-04 | 2027-01-04 | J. Elliott | No | - | 2027 capital opens |
| 16 | Train and issue the first release to the 39 verification sets | 2027-01-04 | 2027-02-12 | Divisions, GIS | Yes | OK | Two weeks in hand before 1 March |
| 17 | Portal upgrade to 11.5; Collector removed the week before | 2027-01-22 | 2027-01-24 | T. Black | Yes | OK | Down from 1800 Friday. If it slips, hold it until after 30 June: Field Maps and the receivers run on the present portal. Never 10 and 11 April |
| 18 | Second release delivered and invoiced: 24 GX5, two radio sets if qualified | 2027-03-01 | 2027-03-01 | Norvane | No | - |   |
| 19 | Train and issue the second release; signal and bridge crews first | 2027-03-02 | 2027-03-26 | Divisions, GIS | Yes | OK | 16 of the 22 sets are signal or bridge |
| 20 | PTC verification field work; no system changes | 2027-03-01 | 2027-06-30 | L. Owens, crews | No | - | Survey Section measures Crawford in this window |
| 21 | Buy the second S8 battery pack for each retained S8 | 2027-04-01 | 2027-06-01 | J. Elliott | No | - | Last order date 30 June 2027; packs store four years |
| 22 | Report to the Committee: results, any further radio sets, S8 check against control | 2027-07-15 | 2027-07-30 | J. Russell | No | - | Repeat the S8 check each spring |
| Date checks |   |   |   |   |   |   |   |
|   | First release arrives by the last 2026 invoice date | OK, 35 days to spare |   |   |   |   |   |
|   | Verification crews equipped by 1 March 2027 | OK, 17 days to spare |   |   |   |   |   |
|   | Latest order date for delivery by 18 December 2026 | 2026-09-25 |   |   |   |   |   |
|   | Second release arrives in 2027 and within 12 months of the order | OK |   |   |   |   |   |
|   | Portal upgrade is clear of March to June 2027 | OK |   |   |   |   |   |

**Sheet: Unmet\_Requirements**

| Where Class 1 or Class 2 will still not be met |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every subdivision outside network RTK reach where a crew records Class 1 or Class 2 features. "Refer" means form ES-114-R to the Survey Section (ES-114, 6.4). The record gives Class 2 counts only for the ten subdivisions due in 2027, and no counts of Class 1 shots. |   |   |   |   |   |   |   |   |   |
| Code | Subdivision | Sky | PTC? | Drive test % | In network area? | Class 2 result | Class 1 result | Crews affected | What we will do |
| ORD | Ord Branch | Open | No | 72 | Yes | No Class 2 features | Not met: refer | BR-102 | Refer. If the radio base is qualified and demand justifies it, propose more sets in July 2027. |
| LUP | Loup City Branch | Restricted | No | 63 | Yes | No Class 2 features | Not met: refer | BR-103 | Refer. Could change only if the radio base passes under restricted sky. |
| DUN | Dunning | Open | Yes | 46 | Yes | Met by L-band | Not yet met: radio base to be qualified | BR-204, XG-202 | BR-204 uses a radio base once the Chief Surveyor qualifies it. Refer until then. Other crews refer, or have BR-204 take the shot. |
| SDH | Seneca | Open | Yes | 41 | Yes | Met by L-band | Not yet met: radio base to be qualified | BR-204, XG-202 | BR-204 uses a radio base once the Chief Surveyor qualifies it. Refer until then. Other crews refer, or have BR-204 take the shot. |
| CRW | Crawford | Restricted | Yes | 58 | Yes | Not met: refer | Not met: refer | BR-204, TK-211, XG-202 | Survey Section measures all 142 Class 2 features by 30 June 2027 (about 6 crew days). Include in the radio base trial. |
| BLM | Belmont | Restricted | Yes | 49 | No | Not met: refer | Not met: refer | BR-204, SG-211, TK-209, XG-202 | Refer. Ask PTC Track Data for feature counts now, so Survey days are reserved before 2028 and 2029 verification. Include in the radio base trial. |
| VAL | Valentine Branch | Open | No | 38 | No | No Class 2 features | Not met: refer | BR-205 | Refer. If the radio base is qualified and demand justifies it, propose more sets in July 2027. |
| CHD | Chadron Branch | Restricted | No | 55 | No | No Class 2 features | Not met: refer | BR-205 | Refer. Could change only if the radio base passes under restricted sky. |
| EDG | Edgemont | Restricted | Yes | 52 | No | Not met: refer | Not met: refer | BR-205, SG-213, TK-210 | Refer. Ask PTC Track Data for feature counts now, so Survey days are reserved before 2028 and 2029 verification. Include in the radio base trial. |
| MCK | McCook | Open | Yes | 83 | Yes | Met by L-band | Not yet met: radio base to be qualified | BR-306, XG-303 | BR-306 uses a radio base once the Chief Surveyor qualifies it. Refer until then. Other crews refer, or have BR-306 take the shot. |
| RED | Red Cloud | Open | Yes | 79 | Yes | Met by L-band | Not yet met: radio base to be qualified | BR-306, XG-303 | BR-306 uses a radio base once the Chief Surveyor qualifies it. Refer until then. Other crews refer, or have BR-306 take the shot. |
| IMP | Imperial Branch | Open | No | 61 | Yes | No Class 2 features | Not yet met: radio base to be qualified | BR-306 | BR-306 uses a radio base once the Chief Surveyor qualifies it. Refer until then. |
| NOR | Norton Branch | Open | No | 66 | Yes | No Class 2 features | Not yet met: radio base to be qualified | BR-306 | BR-306 uses a radio base once the Chief Surveyor qualifies it. Refer until then. |
| WRY | Wray | Open | Yes | 74 | Yes | Met by L-band | Not met: refer | BR-307, XG-303 | Refer. If the radio base is qualified and demand justifies it, propose more sets in July 2027. |
| BVC | Beaver Creek | Restricted | No | 57 | Yes | No Class 2 features | Not met: refer | BR-307 | Refer. Could change only if the radio base passes under restricted sky. |
| ONL | O'Neill Branch | Open | No | 64 | Yes | No Class 2 features | Not met: refer | BR-409 | Refer. If the radio base is qualified and demand justifies it, propose more sets in July 2027. |
| CHY | Cheyenne | Open | Yes | 94 | No | Met by L-band | Not yet met: radio base to be qualified | BR-511, XG-505 | BR-511 uses a radio base once the Chief Surveyor qualifies it. Refer until then. Other crews refer, or have BR-511 take the shot. |
| PNB | Pine Bluffs | Restricted | Yes | 92 | No | Not met: refer | Not met: refer | BR-511, SG-527, TK-530, TK-532, XG-505 | Refer. Ask PTC Track Data for feature counts now, so Survey days are reserved before 2028 and 2029 verification. Include in the radio base trial. |
| TOR | Torrington | Open | Yes | 69 | No | Met by L-band | Not met: refer | BR-512 | Refer. If the radio base is qualified and demand justifies it, propose more sets in July 2027. |
| GUR | Guernsey Branch | Restricted | No | 51 | No | No Class 2 features | Not met: refer | BR-512 | Refer. Could change only if the radio base passes under restricted sky. |
| 2027 verification load on the Survey Section |   |   |   |   |   |   |   |   |   |
| Features to verify by 30 June 2027, ten subdivisions |   |   |   |   |   |   | 1704 |   |   |
| Of which no crew method qualifies (Crawford) |   |   |   |   |   |   | 142 |   |   |
| Survey crew days needed, rounded up |   |   |   |   |   |   | 6 |   |   |
| Survey crew days unassigned, January to June 2027 |   |   |   |   |   |   | 45 |   |   |
| Days left for other referrals |   |   |   |   |   |   | 39 |   |   |
| Features those days could take |   |   |   |   |   |   | 975 |   |   |
| Verification features no crew is listed to record (from the roster) |   |   |   |   |   |   |   |   |   |
| Code | Subdivision | Features on this subdivision |   |   |   | Codes with no crew |   |   | Action |
| SDH | Seneca | 149 |   |   |   | TK-01 switch points, TK-02 derails |   |   | PTC Track Data and Track and Structures to name a crew that will hold a GX5, or add to the Survey list |
| ALN | Alliance | 203 |   |   |   | TK-01 switch points, TK-02 derails |   |   | PTC Track Data and Track and Structures to name a crew that will hold a GX5, or add to the Survey list |
| FLC | Falls City | 118 |   |   |   | XG-01 public crossings |   |   | PTC Track Data and Track and Structures to name a crew that will hold a GX5, or add to the Survey list |
| CRW | Crawford | 142 |   |   |   | SG-01, SG-02, SG-03 (signals). All of Crawford goes to Survey in any case |   |   | Covered by the Survey Section |
| If every feature on Seneca, Alliance and Falls City fell to Survey as well, total crew days needed |   |   |   |   |   |   | 25 |   |   |
| Still inside the days available? |   |   |   |   |   |   | OK |   |   |

**Sheet: Stored\_Positions**

| Effect on the positions we already hold |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Asset feature classes exported 6 July 2026. Treatment depends on how each group was captured, because only positions taken with the old app setting carry the 1.4 m offset. |   |   |   |   |   |   |   |   |   |
| Feature class | Code | How captured | Years | Shift recorded in metadata | Records | On PTC main track | Class on PTC track | Correct in bulk? (1 = yes) | Treatment |
| SignalMast | SG-01 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 2825 | 1879 | 2 | 1 | Correct by date and place |
| SignalMast | SG-01 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 2791 | 1831 | 2 | 1 | Correct by date and place |
| SignalMast | SG-01 | Talus S8, Collector (2023 profile pilot) | 2023 | WGS\_1984\_(ITRF08)\_To\_NAD\_1983\_2011 | 400 | 278 | 2 | 0 | Leave: shift already applied |
| SignalMast | SG-01 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 1721 | 1186 | 2 | 0 | Leave: already in our datum |
| WIUAntenna | SG-02 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 1510 | 1072 | 2 | 1 | Correct by date and place |
| WIUAntenna | SG-02 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 1531 | 1084 | 2 | 1 | Correct by date and place |
| WIUAntenna | SG-02 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 914 | 632 | 2 | 0 | Leave: already in our datum |
| BlockBoundary | SG-03 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 4306 | 2578 | 2 | 1 | Correct by date and place |
| BlockBoundary | SG-03 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 4151 | 2584 | 2 | 1 | Correct by date and place |
| BlockBoundary | SG-03 | Talus S8, Collector (2023 profile pilot) | 2023 | WGS\_1984\_(ITRF08)\_To\_NAD\_1983\_2011 | 591 | 371 | 2 | 0 | Leave: shift already applied |
| BlockBoundary | SG-03 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 2429 | 1544 | 2 | 0 | Leave: already in our datum |
| SignalCase | SG-04 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 2470 | 1469 | 3 | 1 | Correct by date and place |
| SignalCase | SG-04 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 2110 | 1248 | 3 | 1 | Correct by date and place |
| SignalCase | SG-04 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 1395 | 847 | 3 | 0 | Leave: already in our datum |
| WaysideDetector | SG-05 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 684 | 390 | 3 | 1 | Correct by date and place |
| WaysideDetector | SG-05 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 663 | 383 | 3 | 1 | Correct by date and place |
| WaysideDetector | SG-05 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 390 | 235 | 3 | 0 | Leave: already in our datum |
| SwitchPoint | TK-01 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 5217 | 3657 | 2 | 1 | Correct by date and place |
| SwitchPoint | TK-01 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 4920 | 3373 | 2 | 1 | Correct by date and place |
| SwitchPoint | TK-01 | Talus S8, Collector (2023 profile pilot) | 2023 | WGS\_1984\_(ITRF08)\_To\_NAD\_1983\_2011 | 654 | 450 | 2 | 0 | Leave: shift already applied |
| SwitchPoint | TK-01 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 2856 | 1997 | 2 | 0 | Leave: already in our datum |
| SwitchPoint | TK-01 | Digitized from 2020 orthoimagery | 2020-2022 | None | 3146 | 2099 | 2 | 0 | Leave: not GNSS |
| SwitchPoint | TK-01 | Converted from track charts | before 2014 | None | 1835 | 1247 | 2 | 0 | Leave: not GNSS |
| Derail | TK-02 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 1967 | 1309 | 2 | 1 | Correct by date and place |
| Derail | TK-02 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 2016 | 1301 | 2 | 1 | Correct by date and place |
| Derail | TK-02 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 1254 | 799 | 2 | 0 | Leave: already in our datum |
| Derail | TK-02 | Digitized from 2020 orthoimagery | 2020-2022 | None | 1175 | 794 | 2 | 0 | Leave: not GNSS |
| Derail | TK-02 | Converted from track charts | before 2014 | None | 720 | 480 | 2 | 0 | Leave: not GNSS |
| MilepostSign | TK-03 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 2704 | 1803 | 3 | 1 | Correct by date and place |
| MilepostSign | TK-03 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 2383 | 1647 | 3 | 1 | Correct by date and place |
| MilepostSign | TK-03 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 1465 | 1002 | 3 | 0 | Leave: already in our datum |
| MilepostSign | TK-03 | Digitized from 2020 orthoimagery | 2020-2022 | None | 1552 | 1102 | 3 | 0 | Leave: not GNSS |
| MilepostSign | TK-03 | Converted from track charts | before 2014 | None | 876 | 593 | 3 | 0 | Leave: not GNSS |
| RailLubricator | TK-04 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 1251 | 849 | 3 | 1 | Correct by date and place |
| RailLubricator | TK-04 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 1048 | 730 | 3 | 1 | Correct by date and place |
| RailLubricator | TK-04 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 659 | 444 | 3 | 0 | Leave: already in our datum |
| RailLubricator | TK-04 | Digitized from 2020 orthoimagery | 2020-2022 | None | 744 | 534 | 3 | 0 | Leave: not GNSS |
| RailLubricator | TK-04 | Converted from track charts | before 2014 | None | 395 | 283 | 3 | 0 | Leave: not GNSS |
| DefectLocation | TK-05 | Tablet internal GPS, Collector | 2017-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 46021 | 30828 | 4 | 0 | Leave: 5 m class, no trial data |
| DefectLocation | TK-05 | Talus S8, Collector | 2017-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 5954 | 3974 | 4 | 1 | Correct by date and place |
| SlowOrderFlag | TK-06 | Tablet internal GPS, Collector | 2017-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 16574 | 10613 | 4 | 0 | Leave: 5 m class, no trial data |
| SlowOrderFlag | TK-06 | Talus S8, Collector | 2017-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 2210 | 1372 | 4 | 1 | Correct by date and place |
| PublicCrossing | XG-01 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 2215 | 1374 | 2 | 1 | Correct by date and place |
| PublicCrossing | XG-01 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 2026 | 1286 | 2 | 1 | Correct by date and place |
| PublicCrossing | XG-01 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 1245 | 785 | 2 | 0 | Leave: already in our datum |
| PublicCrossing | XG-01 | Digitized from 2020 orthoimagery | 2020-2022 | None | 1474 | 923 | 2 | 0 | Leave: not GNSS |
| CrossingWarningDevice | XG-02 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 3574 | 2092 | 3 | 1 | Correct by date and place |
| CrossingWarningDevice | XG-02 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 3191 | 1944 | 3 | 1 | Correct by date and place |
| CrossingWarningDevice | XG-02 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 2152 | 1254 | 3 | 0 | Leave: already in our datum |
| CrossingWarningDevice | XG-02 | Digitized from 2020 orthoimagery | 2020-2022 | None | 2062 | 1195 | 3 | 0 | Leave: not GNSS |
| PrivateCrossingSign | XG-03 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 1872 | 1118 | 3 | 1 | Correct by date and place |
| PrivateCrossingSign | XG-03 | Talus S8, Collector | 2022-2026 | NAD\_1983\_To\_WGS\_1984\_1 | 1906 | 1113 | 3 | 1 | Correct by date and place |
| PrivateCrossingSign | XG-03 | Contract survey, RTK | 2014-2016 | None (logged in NAD 83(2011)) | 1143 | 707 | 3 | 0 | Leave: already in our datum |
| PrivateCrossingSign | XG-03 | Digitized from 2020 orthoimagery | 2020-2022 | None | 1204 | 703 | 3 | 0 | Leave: not GNSS |
| CrossingProfileShot | XG-04 | Contract survey, RTK | 2018-2025 | None (logged in NAD 83(2011)) | 1998 | 1410 | 1 | 0 | Leave: already in our datum |
| BridgeElevationShot | BR-01 | Contract survey, RTK | 2018-2025 | None (logged in NAD 83(2011)) | 2706 | 1735 | 1 | 0 | Leave: already in our datum |
| AbutmentPierFace | BR-02 | Talus S8, Collector | 2017-2021 | NAD\_1983\_To\_WGS\_1984\_1 | 2418 | 1591 | 3 | 1 | Correct by date and place |

… (51 more rows in the original file)

**Sheet: Stored\_Positions\_Shift**

| Size of the shift by place and date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live calculation of how far a satellite position lies from the same point in NAD 83(2011) epoch 2010.00. It differs by date and by place, so one constant cannot correct all records. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Place | Latitude | Longitude | Year | East shift, m | North shift, m | Distance, m | East rate, m/yr | North rate, m/yr | X | Y | Z | X' | Y' | Z' |
| Central Nebraska | 41 | -99.5 | 2017.5 | 1.0961 | -0.6832 | 1.2916 |   |   | -795627 | -4,754,479.51 | 4,162,423.20 | -795626 | -4,754,480.83 | 4,162,423.30 |
| Central Nebraska | 41 | -99.5 | 2020.5 | 1.1469 | -0.6694 | 1.328 |   |   | -795627 | -4,754,479.51 | 4,162,423.20 | -795626 | -4,754,480.83 | 4,162,423.31 |
| Central Nebraska | 41 | -99.5 | 2026.36 | 1.2462 | -0.6425 | 1.4021 | 0.0169 | 0.0046 | -795627 | -4,754,479.51 | 4,162,423.20 | -795626 | -4,754,480.82 | 4,162,423.33 |
| Western edge (Wyoming) | 42 | -105 | 2017.5 | 1.2043 | -0.6094 | 1.3497 |   |   | -1,228,613.74 | -4,585,248.90 | 4,245,603.84 | -1,228,612.84 | -4,585,250.19 | 4,245,603.93 |
| Western edge (Wyoming) | 42 | -105 | 2020.5 | 1.2547 | -0.589 | 1.3861 |   |   | -1,228,613.74 | -4,585,248.90 | 4,245,603.84 | -1,228,612.79 | -4,585,250.19 | 4,245,603.94 |
| Western edge (Wyoming) | 42 | -105 | 2026.36 | 1.3534 | -0.5491 | 1.4605 | 0.0168 | 0.0068 | -1,228,613.74 | -4,585,248.90 | 4,245,603.84 | -1,228,612.68 | -4,585,250.18 | 4,245,603.97 |
| Eastern edge (Iowa) | 42 | -96 | 2017.5 | 1.0279 | -0.7553 | 1.2756 |   |   | -496197 | -4,720,994.41 | 4,245,603.84 | -496196 | -4,720,995.74 | 4,245,603.92 |
| Eastern edge (Iowa) | 42 | -96 | 2020.5 | 1.0801 | -0.7458 | 1.3126 |   |   | -496197 | -4,720,994.41 | 4,245,603.84 | -496196 | -4,720,995.73 | 4,245,603.93 |
| Eastern edge (Iowa) | 42 | -96 | 2026.36 | 1.1821 | -0.7273 | 1.3879 | 0.0174 | 0.0032 | -496197 | -4,720,994.41 | 4,245,603.84 | -496195 | -4,720,995.73 | 4,245,603.94 |
| Smallest |   |   |   |   |   | 1.2756 |   |   |   |   |   |   |   |   |
| Largest |   |   |   |   |   | 1.4605 |   |   |   |   |   |   |   |   |

**Sheet: Portal\_Services**

| Portal services to be ready for version 11.5 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From the 6 July 2026 inventory. Services published from ArcMap will not run on the new version, so each must be rebuilt in ArcGIS Pro first. IT does not change individual services. The no-longer-supported rule for ArcMap services is the vendor's and is not stated in the attached record; the test … |   |   |   |   |   |   |   |   |
| Service | Type | Built with | Web maps using it | Owner | Requests, 90 days | Used by a field map? | Rebuild needed? | Note |
| Signals/SignalAssets | Feature | ArcMap | WM-01 | Signal Engineering | 90702 | Yes | Yes |   |
| Signals/WaysideInterface | Feature | ArcMap | WM-01 | Signal Engineering | 1587 | Yes | Yes |   |
| Signals/BlockBoundaries | Feature | ArcGIS Pro | WM-01, WM-07 | Signal Engineering | 10146 | Yes | No |   |
| Track/TrackCenterline | Map | ArcMap | WM-01, WM-02, WM-03, WM-07 | Track Records | 39314 | Yes | Yes |   |
| Track/SwitchesDerails | Feature | ArcMap | WM-02 | Track Records | 23676 | Yes | Yes |   |
| Track/Mileposts | Map | ArcMap | WM-01, WM-02, WM-03, WM-04, WM-05 | Track Records | 333 | Yes | Yes | Few requests but used by all five field maps |
| Track/DefectLog | Feature | ArcGIS Pro | WM-02 | Track Records | 82329 | Yes | No |   |
| Track/SlowOrders | Feature | ArcGIS Pro | WM-02, WM-07 | Track Records | 17987 | Yes | No |   |
| Track/TrackChart | Map | ArcMap | WM-08 | Track Records | 9556 | No | Yes |   |
| Track/MilepostGeocoder | Geocode | ArcGIS Pro | WM-06 | Track Records | 54992 | No | No |   |
| Structures/Bridges | Feature | ArcMap | WM-03 | Structures | 22469 | Yes | Yes |   |
| Structures/Culverts | Feature | ArcMap | WM-03 | Structures | 45220 | Yes | Yes |   |
| Structures/ScourWatch | Map | ArcGIS Pro | WM-06 | Structures | 61770 | No | No |   |
| Structures/LoadRatings | Map | ArcMap | none | Structures | 69521 | No | Yes | No web map uses it, yet it is busy. Find the user before changing it |
| Crossings/PublicCrossings | Feature | ArcGIS Pro | WM-02, WM-06 | Crossing Program | 82857 | Yes | No |   |
| Crossings/PrivateCrossings | Feature | ArcMap | WM-04 | Crossing Program | 82272 | Yes | Yes |   |
| Crossings/CrossingInventoryReport | Geoprocessing | ArcMap | WM-06 | Crossing Program | 92290 | No | Yes | Rebuild the tool in ArcGIS Pro and compare its output |
| RealEstate/RightOfWay | Map | ArcMap | WM-04, WM-06 | Real Estate | 972 | Yes | Yes |   |
| RealEstate/Encroachments | Feature | ArcGIS Pro | WM-04 | Real Estate | 36979 | Yes | No |   |
| RealEstate/UtilityAgreements | Map | ArcMap | WM-06 | Real Estate | 902 | No | Yes |   |
| RealEstate/ValuationMaps | Image | n/a | WM-06 | Real Estate | 47343 | No | No |   |
| RealEstate/LeaseExport | Geoprocessing | ArcMap | WM-06 | Real Estate | 48886 | No | Yes | Rebuild the tool in ArcGIS Pro and compare its output |
| Environmental/Releases | Feature | ArcGIS Pro | WM-05 | Environmental | 84211 | Yes | No |   |
| Environmental/Wells | Feature | ArcGIS Pro | WM-05 | Environmental | 51098 | Yes | No |   |
| Environmental/ProtectedAreas | Map | ArcGIS Pro | WM-05 | Environmental | 30475 | Yes | No |   |
| Vegetation/SprayProgram | Feature | ArcGIS Pro | WM-05 | Vegetation | 39810 | Yes | No |   |
| Vegetation/HazardTrees | Feature | ArcGIS Pro | WM-05 | Vegetation | 58076 | Yes | No |   |
| Basemap/Ortho2024 | Image | n/a | WM-01, WM-02, WM-03, WM-04, WM-05 | Engineering GIS | 26451 | Yes | No |   |
| Basemap/Ortho2020 | Image | n/a | WM-06 | Engineering GIS | 60441 | No | No |   |
| Basemap/CountyParcels | Map | ArcGIS Pro | WM-04 | Engineering GIS | 58670 | Yes | No |   |
| Basemap/HillshadeCache | Map | ArcMap | WM-08 | Engineering GIS | 93067 | No | Yes |   |
| Operations/TrainDispatchOverlay | Map | ArcMap | WM-07 | Operations | 81484 | No | Yes |   |
| Operations/YardLimits | Map | ArcGIS Pro | WM-07 | Operations | 9568 | No | No |   |
| Operations/HiRailTracking | Feature | ArcGIS Pro | WM-07 | Operations | 16140 | No | No |   |
| Emergency/ResponderMap | Map | ArcMap | WM-08 | Hazardous Materials | 87117 | No | Yes |   |
| Emergency/HazmatFacilities | Map | ArcGIS Pro | WM-08 | Hazardous Materials | 25345 | No | No |   |
| Utilities/PrintTrackChart | Geoprocessing | ArcMap | WM-08 | Engineering GIS | 51110 | No | Yes | Rebuild the tool in ArcGIS Pro and compare its output |
| Utilities/MilepostToPoint | Geoprocessing | ArcGIS Pro | WM-06 | Engineering GIS | 40767 | No | No |   |
| Services in the inventory | 38 |   |   |   |   |   |   |   |
| To be rebuilt | 18 |   |   |   |   |   |   |   |
| Of those, used by the five field maps | 9 |   |   |   |   |   |   |   |
| App settings |   |   |   |   |   |   |   |   |
| Device group | Who | Receiver | Location setting in the app |   |   |   | NavLink | If the wrong group is used |
| 1  S8 and tablet-only | 56 sets | Talus S8, or tablet | WGS\_1984\_(ITRF08)\_To\_NAD\_1983\_2011, the fixed shift for epoch 2010.00, replacing NAD\_1983\_To\_WGS\_1984\_1 |   |   |   | Not used | S8 positions stay about 1.4 m off, as today |
| 2  GX5 | 61 sets | Norvane GX5 | No shift: positions arrive already in NAD 83(2011) |   |   |   | Pro, output set to NAD 83(2011) epoch 2010.00 | GX5 positions would be pushed about 1.2 m off |
| A tablet changes group on the day its receiver changes, including when a crew borrows a receiver. Each stored position must record which setting was in force. For elevations, the app must also convert ellipsoid height to NAVD 88. |   |   |   |   |   |   |   |   |

**Sheet: Notes**

| Assumptions, decisions and sources |   |   |
|---|---|---|
| Points where the record was silent or sources disagreed, and what was done. |   |   |
| No. | Point | What was done |
| 1 | Sets, not crews | The roster lists 108 crew lines and 117 sets. SG-426, SG-531 and TK-213 hold no set and get no equipment. |
| 2 | Coverage | Our drive test is used, not the carrier map, as ES-114 6.1 requires. McCook, Red Cloud and Wray read 90 percent or more on the map but fail on the drive test. Cheyenne and Pine Bluffs have signal but lie outside the network's service area. |
| 3 | Which service, where two would do | L-band is given wherever it alone meets every Class 2 subdivision the crew works, because it costs 770 less a year. Exception: TK-103, TK-530 and TK-532, hi-rail crews with verification work, get network RTK. |
| 4 | NavLink Pro on every GX5 | L-band output must be converted to our datum. GX5s on network RTK also need it, because their SBAS fallback for Class 3 and 4 must be in our datum (ES-114, 6.3). |
| 5 | Both sets of a two-set crew | Each is fully equipped, since the roster says the sets run at the same time. |
| 6 | Four crews with Class 2 work that keep an S8 | SG-211, SG-213, TK-209 and TK-211. Their Class 2 features lie only on Belmont, Edgemont or Crawford, where no receiver on offer qualifies. TK-211 is a verification crew; Crawford goes to the Survey Section. |
| 7 | Subscriptions start in 2027 | ECC-26-31 gives no 2026 operating money. Kits are issued from 4 January 2027 and activated then. |
| 8 | S8 batteries | Two packs for each retained S8 over five years. Our assumption. Change it on Inputs. |
| 9 | S8 repairs | Factory repair ends 30 June 2027. After that a failed S8 is replaced from the spare pool (Kit\_by\_Set sheet). |
| 10 | Trial: accepted positions | Readings marked CONVERGING or FLOAT and the one void SX1 reading are excluded, as the notes did. Counts agree with the notes. |
| 11 | Trial: shifts applied here | Applied by calculation, not in the field. They use published parameters. ES-114 7.2 requires the Chief Surveyor to confirm by trial before use. |
| 12 | Movement of the continent within NAD 83 | Small (a millimeter or so a year) and ignored. |
| 13 | Class 4 crews | ES-114 4.2 lets them use the tablet's own receiver. The trial did not test tablets. |
| 14 | If the confirming trial fails | No L-band subscription is started until the Chief Surveyor qualifies L-band with NavLink Pro, so no service money is at risk. The GX5 itself is the same receiver for either service. The S8 setting would stay as it is and the matter would return to the Committee. |
| 15 | First radio set | Used for the qualifying trial, then goes to BR-204, whose territory includes Dunning and Seneca. BR-306 and BR-511 receive theirs in the second release. |
| 16 | Annual limit | The margin is small, but prices are fixed for five years. Moving one set from network RTK to L-band, where L-band qualifies, frees 770 a year. |
| 17 | Field Maps licenses | The record mentions no added license cost. IT Platform Services should confirm. |
| 18 | Sources | The twelve attachments to EIS-WO-2026-04417. From outside the record: EPSG datum parameters and State Plane definition, the NSSDA factors, and the vendor rule that ArcMap services do not run on version 11. |

… (8 more sheets in the original file: Inputs, Subdivisions, Asset\_Codes, Crews, Crew\_by\_Subdivision, Trial\_Calc, Trial\_Control, Datum\_Parameters)
