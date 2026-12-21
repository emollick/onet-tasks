# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## lane\_guide\_pennyrile.xlsx

[Open the file](inputs/lane_guide_pennyrile.xlsx) · Excel workbook, 6 KB

**Sheet: To Pennyrile**

| Lane guide: days remaining to serving yard, loaded cars |   |   |   |   |   |
|---|---|---|---|---|---|
| Median calendar days, trailing 12 months, refreshed 5/4/2026. Hopkinsville cars are measured to Casky, Russellville cars to the RJCM interchange at Guthrie. |   |   |   |   |   |
| "From arrival" also covers origin release and interchange receipt (A, W, R). "From departure" is for P events. |   |   |   |   |   |
| Location | Carrier | To Casky, from arrival | To Casky, from departure | To Guthrie, from arrival | To Guthrie, from departure |
| Casky KY | CSX | 0 | 0 | 1 | 1 |
| Guthrie KY | CSX / RJCM |   |   | 0 | 0 |
| Nashville TN (Radnor) | CSX | 2 | 1 | 2 | 1 |
| Bruceton TN | CSX | 3 | 3 | 3 | 3 |
| Memphis TN | CSX | 5 | 4 | 5 | 4 |
| Memphis TN | UP, CN or BNSF, before interchange | 6 | 6 | 6 | 6 |
| Pine Bluff AR | UP | 8 | 7 | 8 | 7 |
| Livonia LA | UP | 11 | 10 | 11 | 10 |
| Donaldsonville LA (origin) | UP | 12 | 11 | 12 | 11 |
| El Dorado AR (origin) | UP | 10 | 9 | 10 | 9 |
| Greenwood MS | CN | 8 | 7 | 8 | 7 |
| Yazoo City MS (origin) | CN | 9 | 8 | 9 | 8 |
| Springfield MO | BNSF | 8 | 7 | 8 | 7 |
| Tulsa OK | BNSF | 10 | 9 | 10 | 9 |
| Catoosa OK (origin) | BNSF | 11 | 10 | 11 | 10 |
| Evansville IN (Howell) | CSX | 2 | 1 | 3 | 2 |
| Terre Haute IN | CSX | 3 | 2 | 4 | 3 |
| Danville IL | CSX | 4 | 4 | 5 | 5 |
| East St Louis IL | CSX | 5 | 4 | 6 | 5 |
| East St Louis IL | UP, before interchange | 6 | 6 | 7 | 7 |
| Kansas City MO | UP | 9 | 8 | 10 | 9 |
| North Platte NE | UP | 11 | 10 | 12 | 11 |
| Ogden UT (origin) | UP | 14 | 13 | 15 | 14 |
| Chicago IL | CSX | 6 | 5 | 7 | 6 |
| Chicago IL | CPKC, before interchange | 8 | 8 | 9 | 9 |
| St Paul MN | CPKC | 10 | 9 | 11 | 10 |
| Winnipeg MB | CPKC | 13 | 12 | 14 | 13 |
| Esterhazy SK (origin) | CPKC | 15 | 14 | 16 | 15 |

## rail\_account\_profile\_pennyrile.docx

[Open the file](inputs/rail_account_profile_pennyrile.docx) · Word document, 37 KB

#### Rail account profile: Pennyrile Crop Services

Elkhorn Cooperative Supply, Inc., Rail Desk, Lexington, KY  
Revised April 27, 2026, Dylan Simpson. Account manager: Danielle Tidwell.

##### Plants and tracks

|                                | **Hopkinsville**                                          | **Russellville**                                         |
|--------------------------------|-----------------------------------------------------------|----------------------------------------------------------|
| **Serving railroad**           | CSX                                                       | R.J. Corman, Memphis Line (RJCM)                         |
| **Serving yard**               | Casky                                                     | Guthrie (interchange with CSX)                           |
| **Switch days**                | Mon, Wed, Fri. Crew works the plant between 9 am and 1 pm | Tue, Thu. Crew works the plant mid-morning               |
| **To make a switch**           | At Casky by midnight the night before                     | Received by RJCM at Guthrie by midnight the night before |
| **Liquid track (UAN, ATS)**    | 5 spots. Unloads 2 cars a day                             | 3 spots. Unloads 1 car a day                             |
| **Dry track (urea, SOP, MOP)** | 6 spots. Unloads 2 cars a day                             | 2 spots. Unloads 1 car a day                             |
| **Plant contact**              | Otis Jimenez                                              | Rosa Marquez                                             |

Unloading runs Monday through Saturday in season. Cars spotted in the morning can start unloading that day.

##### Releases and spotting

- The plant tells us when a car is empty and the Rail Desk posts the release with the carrier. Releases posted by 5 pm are pulled on the next switch. The railroad will not pull a car that has not been released, even if it is empty.

- Empties are pulled before loads are spotted, so a pulled car opens its spot on the same switch.

- Cars are spotted in order of arrival at the serving yard. The Rail Desk can change the order with a spot order to the carrier by 5 pm the day before the switch.

- A car that is in the serving yard for a switch but has no open spot is constructively placed (CP) that day and waits for the next switch.

##### Demurrage on CP cars

Passed through to Pennyrile at cost, same terms at both plants. The clock starts at 12:01 am on the day after CP. The first calendar day is free. After that it is \$150 per car for each calendar day, weekends and holidays included, up to but not including the day the car is spotted.

##### ETAs and line-ups

- Work from the latest event in the RailTrace history. Add the days in the lane guide for that location to get the ETA at the serving yard.

- If that date has already gone by and the car is still short of the serving yard, count the same number of days from the trace date and mark the car late.

- No event in 72 hours on a car short of the serving yard counts as no movement. Open an inquiry with the railroad holding it. Show it as a hold with no ETA, and leave it out of the daily line-up until it moves. Bad orders are handled the same way until the repair release posts.

- RailTrace times are Central.

##### Account notes

- Cars are on lease to Elkhorn and billed prepaid.

- Pennyrile calls UAN "32" and ATS "thio".

- RJCM reports to RailTrace at interchange and at placement only. Do not expect events between Guthrie and Russellville.

## railtrace\_PENNYRILE\_history\_20260518\_0600.csv

[Open the file](inputs/railtrace_PENNYRILE_history_20260518_0600.csv) · CSV table, 119 KB

| EQUIP\_INIT | EQUIP\_NBR | L\_E | EVENT\_CD | EVENT\_DESC | EVENT\_DT\_CT | ROAD | CITY | ST | WB\_DEST\_CITY | WB\_DEST\_ST | COMMODITY | WAYBILL\_NBR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CEFX | 008783 | L | W | RELEASED | 05/12/2026 00:32 | UP | OGDEN | UT | HOPKINSVILLE | KY | SULF OF POTASH | 420049 |
| CEFX | 008783 | L | P | DEPARTURE | 05/13/2026 01:32 | UP | OGDEN | UT | HOPKINSVILLE | KY | SULF OF POTASH | 420049 |
| CEFX | 008783 | L | A | ARRIVAL | 05/15/2026 07:01 | UP | NORTH PLATTE | NE | HOPKINSVILLE | KY | SULF OF POTASH | 420049 |
| CEFX | 008783 | L | P | DEPARTURE | 05/16/2026 08:42 | UP | NORTH PLATTE | NE | HOPKINSVILLE | KY | SULF OF POTASH | 420049 |
| CEFX | 008783 | L | A | ARRIVAL | 05/17/2026 08:54 | UP | KANSAS CITY | MO | HOPKINSVILLE | KY | SULF OF POTASH | 420049 |
| CEFX | 009452 | L | W | RELEASED | 04/30/2026 07:05 | UP | DONALDSONVILLE | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | P | DEPARTURE | 05/01/2026 07:09 | UP | DONALDSONVILLE | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | A | ARRIVAL | 05/01/2026 10:18 | UP | LIVONIA | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | P | DEPARTURE | 05/02/2026 08:17 | UP | LIVONIA | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | A | ARRIVAL | 05/04/2026 10:49 | UP | PINE BLUFF | AR | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | P | DEPARTURE | 05/05/2026 09:12 | UP | PINE BLUFF | AR | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | A | ARRIVAL | 05/06/2026 10:12 | UP | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | J | INTERCHANGE DELIVERED | 05/07/2026 07:52 | UP | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | R | INTERCHANGE RECEIVED | 05/07/2026 07:52 | CSXT | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | P | DEPARTURE | 05/08/2026 10:12 | CSXT | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | A | ARRIVAL | 05/09/2026 12:43 | CSXT | BRUCETON | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | P | DEPARTURE | 05/09/2026 16:29 | CSXT | BRUCETON | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | A | ARRIVAL | 05/10/2026 14:53 | CSXT | NASHVILLE | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | P | DEPARTURE | 05/11/2026 15:52 | CSXT | NASHVILLE | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | A | ARRIVAL | 05/12/2026 18:24 | CSXT | CASKY | KY | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009452 | L | Z | ACTUAL PLACEMENT | 05/13/2026 10:33 | CSXT | HOPKINSVILLE | KY | HOPKINSVILLE | KY | UREA FERT DRY | 419031 |
| CEFX | 009562 | L | W | RELEASED | 05/07/2026 01:41 | UP | DONALDSONVILLE | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | P | DEPARTURE | 05/08/2026 03:06 | UP | DONALDSONVILLE | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | A | ARRIVAL | 05/08/2026 07:47 | UP | LIVONIA | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | P | DEPARTURE | 05/09/2026 09:41 | UP | LIVONIA | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | A | ARRIVAL | 05/11/2026 12:01 | UP | PINE BLUFF | AR | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | P | DEPARTURE | 05/12/2026 10:52 | UP | PINE BLUFF | AR | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | A | ARRIVAL | 05/13/2026 10:18 | UP | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | J | INTERCHANGE DELIVERED | 05/14/2026 07:34 | UP | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | R | INTERCHANGE RECEIVED | 05/14/2026 07:34 | CSXT | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | P | DEPARTURE | 05/15/2026 10:18 | CSXT | MEMPHIS | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | A | ARRIVAL | 05/16/2026 09:50 | CSXT | BRUCETON | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | P | DEPARTURE | 05/16/2026 14:12 | CSXT | BRUCETON | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CEFX | 009562 | L | A | ARRIVAL | 05/17/2026 16:11 | CSXT | NASHVILLE | TN | HOPKINSVILLE | KY | UREA FERT DRY | 419512 |
| CRDX | 006642 | L | W | RELEASED | 05/08/2026 19:47 | CPRS | ESTERHAZY | SK | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | P | DEPARTURE | 05/09/2026 17:45 | CPRS | ESTERHAZY | SK | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | A | ARRIVAL | 05/10/2026 16:10 | CPRS | WINNIPEG | MB | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | P | DEPARTURE | 05/11/2026 14:17 | CPRS | WINNIPEG | MB | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | A | ARRIVAL | 05/13/2026 19:06 | CPRS | ST PAUL | MN | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | P | DEPARTURE | 05/14/2026 16:41 | CPRS | ST PAUL | MN | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | A | ARRIVAL | 05/15/2026 18:12 | CPRS | CHICAGO | IL | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | J | INTERCHANGE DELIVERED | 05/16/2026 16:36 | CPRS | CHICAGO | IL | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006642 | L | R | INTERCHANGE RECEIVED | 05/16/2026 16:36 | CSXT | CHICAGO | IL | HOPKINSVILLE | KY | MURIATE OF POTASH | 419694 |
| CRDX | 006868 | L | W | RELEASED | 05/06/2026 11:20 | CPRS | ESTERHAZY | SK | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | P | DEPARTURE | 05/07/2026 09:28 | CPRS | ESTERHAZY | SK | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | A | ARRIVAL | 05/08/2026 11:25 | CPRS | WINNIPEG | MB | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | P | DEPARTURE | 05/09/2026 10:54 | CPRS | WINNIPEG | MB | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | A | ARRIVAL | 05/11/2026 09:22 | CPRS | ST PAUL | MN | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | P | DEPARTURE | 05/12/2026 10:09 | CPRS | ST PAUL | MN | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | A | ARRIVAL | 05/13/2026 12:04 | CPRS | CHICAGO | IL | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | J | INTERCHANGE DELIVERED | 05/14/2026 14:22 | CPRS | CHICAGO | IL | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | R | INTERCHANGE RECEIVED | 05/14/2026 14:22 | CSXT | CHICAGO | IL | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | P | DEPARTURE | 05/15/2026 12:48 | CSXT | CHICAGO | IL | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | A | ARRIVAL | 05/16/2026 14:39 | CSXT | DANVILLE | IL | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 006868 | L | P | DEPARTURE | 05/16/2026 20:13 | CSXT | DANVILLE | IL | RUSSELLVILLE | KY | MURIATE OF POTASH | 419440 |
| CRDX | 007497 | L | W | RELEASED | 05/04/2026 03:31 | UP | DONALDSONVILLE | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419191 |
| CRDX | 007497 | L | P | DEPARTURE | 05/05/2026 02:55 | UP | DONALDSONVILLE | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419191 |
| CRDX | 007497 | L | A | ARRIVAL | 05/05/2026 05:12 | UP | LIVONIA | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419191 |
| CRDX | 007497 | L | P | DEPARTURE | 05/06/2026 05:49 | UP | LIVONIA | LA | HOPKINSVILLE | KY | UREA FERT DRY | 419191 |

… (1,164 more rows in the original file)

## railtrace\_bulletins\_20260518.txt

[Open the file](inputs/railtrace_bulletins_20260518.txt) · text, 1 KB

```
RAILTRACE - CARRIER SERVICE BULLETINS
Saved from portal 05/18/2026 06:04 CT   Subscriber: ELKHORN COOPERATIVE SUPPLY - RAIL DESK
Filter: CSXT, RJCM, UP, CN, BNSF, CPRS   Posted since 05/11/2026
==============================================================================

[1] CSXT  LOCAL SERVICE, MEMORIAL DAY               posted 05/14/2026
    No local or industry switching Monday, May 25. Customers with Monday
    service will be switched Tuesday, May 26. Other service days that week
    are unchanged. Through trains and yards operate as normal.

[2] RJCM  MEMORIAL DAY, ALL KY/TN LINES             posted 05/14/2026
    Offices and train crews off Monday, May 25. Tuesday and Thursday
    service runs as scheduled. Cars delivered at interchange over the
    weekend will be receipted on arrival.

[3] CPRS  CHICAGO INTERCHANGE                       posted 05/13/2026
    Some connecting carriers are running behind on inbound bulk traffic.
    Delays of 24 to 48 hours reported on cars interchanged 05/11 - 05/14.

[4] UP    LIVONIA YARD TRACK WORK                   posted 05/12/2026
    Bowl track work 05/12 - 05/15, completed. No effect on current traffic.

[5] BNSF  DEMURRAGE PORTAL                          posted 05/11/2026
    Invoice download unavailable Sunday, May 24, 0001 - 0600 CT.

-- end of bulletins --
```

## shipment\_register\_pennyrile\_spring2026.xlsx

[Open the file](inputs/shipment_register_pennyrile_spring2026.xlsx) · Excel workbook, 13 KB

**Sheet: Pennyrile S26**

| Order | Cust PO | Ship date | Product | Shipper | Origin | BOL | Car | Net tons | Ship-to | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R61043 | PCS-2611 | 2026-03-04 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 794864 | GATX 223578 | 100.39 | Russellville | Closed |   |
| R61045 | PCS-2611 | 2026-03-05 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 768302 | TILX 199603 | 99.32 | Hopkinsville | Closed |   |
| R61046 | PCS-2614 | 2026-03-09 | ATS 12-0-0-26S | Ouachita Sulfur Products | El Dorado, AR | 355817 | GATX 207291 | 97.65 | Hopkinsville | Closed |   |
| R61048 | PCS-2603 | 2026-03-10 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 405531 | CRDX 6616 | 103.32 | Hopkinsville | Closed |   |
| R61050 | PCS-2603 | 2026-03-12 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 823962 | CEFX 8847 | 104.32 | Hopkinsville | Closed |   |
| R61053 | PCS-2603 | 2026-03-12 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 885236 | ITLX 35556 | 102.11 | Russellville | Closed |   |
| R61054 | PCS-2611 | 2026-03-13 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 458924 | PROX 44204 | 100.56 | Hopkinsville | Closed |   |
| R61058 | PCS-2608 | 2026-03-14 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 489026 | TILX 566157 | 101.51 | Hopkinsville | Closed |   |
| R61060 | PCS-2611 | 2026-03-15 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 663336 | GATX 218744 | 98.43 | Hopkinsville | Closed |   |
| R61063 | PCS-2608 | 2026-03-15 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 522370 | TILX 561691 | 100.07 | Hopkinsville | Closed |   |
| R61066 | PCS-2619 | 2026-03-17 | MOP 0-0-60 | Qu'Appelle Potash Ltd. | Esterhazy, SK | 866780 | NAHX 546984 | 102.23 | Hopkinsville | Closed |   |
| R61067 | PCS-2608 | 2026-03-20 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 534260 | CEFX 9849 | 101.28 | Russellville | Closed |   |
| R61071 | PCS-2611 | 2026-03-20 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 470766 | PROX 47032 | 99.95 | Russellville | Closed |   |
| R61072 | PCS-2608 | 2026-03-20 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 649345 | TILX 563987 | 100.05 | Hopkinsville | Closed |   |
| R61074 | PCS-2603 | 2026-03-20 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 395639 | TILX 564408 | 102.66 | Hopkinsville | Closed |   |
| R61076 | PCS-2611 | 2026-03-21 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 829621 | TILX 194969 | 97.79 | Hopkinsville | Closed |   |
| R61080 | PCS-2614 | 2026-03-22 | ATS 12-0-0-26S | Ouachita Sulfur Products | El Dorado, AR | 431499 | GATX 228072 | 97.53 | Hopkinsville | Closed |   |
| R61081 | PCS-2608 | 2026-03-24 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 426255 | NAHX 681127 | 98.53 | Russellville | Closed |   |
| R61084 | PCS-2614 | 2026-03-27 | ATS 12-0-0-26S | Ouachita Sulfur Products | El Dorado, AR | 318326 | PROX 70111 | 98.29 | Hopkinsville | Closed |   |
| R61087 | PCS-2603 | 2026-03-28 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 844707 | NAHX 567711 | 101.32 | Hopkinsville | Closed |   |
| R61089 | PCS-2614 | 2026-03-30 | ATS 12-0-0-26S | Ouachita Sulfur Products | El Dorado, AR | 574898 | CTCX 735444 | 98.39 | Russellville | Closed |   |
| R61093 | PCS-2608 | 2026-03-31 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 759154 | NAHX 601348 | 102.42 | Hopkinsville | Closed |   |
| R61094 | PCS-2611 | 2026-04-07 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 462694 | TILX 196218 | 97.91 | Hopkinsville | Closed |   |
| R61098 | PCS-2611 | 2026-04-07 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 618065 | GATX 254521 | 100.78 | Hopkinsville | Closed |   |
| R61100 | PCS-2611 | 2026-04-10 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 689128 | UTLX 66276 | 99.66 | Hopkinsville | Closed |   |
| R61101 | PCS-2611 | 2026-04-10 | UAN 32-0-0 | Verdigris River Fertilizer | Catoosa, OK | 760951 | UTLX 67666 | 98.95 | Hopkinsville | Closed |   |
| R61104 | PCS-2611 | 2026-04-10 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 743337 | TILX 196101 | 98.14 | Hopkinsville | Closed |   |
| R61105 | PCS-2611 | 2026-04-11 | UAN 32-0-0 | Verdigris River Fertilizer | Catoosa, OK | 715251 | CTCX 738831 | 97.61 | Hopkinsville | Closed |   |
| R61108 | PCS-2611 | 2026-04-11 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 525318 | UTLX 66558 | 98.44 | Hopkinsville | Closed |   |
| R61111 | PCS-2608 | 2026-04-21 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 428093 | NAHX 689731 | 102.09 | Hopkinsville | Closed |   |
| R61113 | PCS-2603 | 2026-04-21 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 611408 | NAHX 554358 | 103.71 | Hopkinsville | Closed |   |
| R61116 | PCS-2608 | 2026-04-21 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 767139 | NAHX 551553 | 103.81 | Russellville | Closed |   |
| R61119 | PCS-2611 | 2026-04-23 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 550484 | GATX 253195 | 99.63 | Hopkinsville | Closed |   |
| R61121 | PCS-2608 | 2026-04-23 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 746345 | ITLX 39451 | 102.92 | Hopkinsville | Closed |   |
| R61125 | PCS-2608 | 2026-04-24 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 866385 | ITLX 36426 | 100.67 | Russellville | Closed |   |
| R61129 | PCS-2611 | 2026-04-24 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 787033 | PROX 42176 | 99.63 | Hopkinsville | Closed |   |
| R61133 | PCS-2608 | 2026-04-25 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 781788 | NAHX 571109 | 103.04 | Hopkinsville | Closed |   |
| R61135 | PCS-2608 | 2026-04-27 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 781107 | NAHX 651430 | 100.97 | Hopkinsville | Unloaded |   |
| R61139 | PCS-2611 | 2026-04-27 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 878046 | GATX 284334 | 98.58 | Russellville | Closed |   |
| R61140 | PCS-2614 | 2026-04-27 | ATS 12-0-0-26S | Ouachita Sulfur Products | El Dorado, AR | 305998 | CTCX 736587 | 97.23 | Hopkinsville | Closed |   |
| R61141 | PCS-2608 | 2026-04-28 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 819946 | TILX 563630 | 100.81 | Hopkinsville | Open |   |
| R61142 | PCS-2608 | 2026-04-28 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 687326 | TILX 567868 | 103.7 | Russellville | Unloaded |   |
| R61143 | PCS-2603 | 2026-04-28 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 692132 | CRDX 9399 | 103.21 | Hopkinsville | Open |   |
| R61146 | PCS-2611 | 2026-04-28 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 466200 | CTCX 738393 | 97.87 | Hopkinsville | Closed |   |
| R61148 | PCS-2611 | 2026-04-29 | UAN 32-0-0 | Verdigris River Fertilizer | Catoosa, OK | 427767 | GATX 299770 | 97.89 | Hopkinsville | Closed |   |
| R61152 | PCS-2611 | 2026-04-29 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 458824 | GATX 248498 | 99.26 | Russellville | Closed |   |
| R61154 | PCS-2603 | 2026-04-29 | SOP 0-0-50-17S | Great Basin Sulfate Co. | Ogden, UT | 700215 | TILX 562997 | 100.25 | Hopkinsville | Open |   |
| R61155 | PCS-2608 | 2026-04-30 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 316529 | CRDX 8592 | 103.29 | Hopkinsville | Open |   |
| R61156 | PCS-2608 | 2026-04-30 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 805294 | CEFX 9452 | 100.39 | Hopkinsville | Open |   |
| R61159 | PCS-2608 | 2026-04-30 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 610625 | ITLX 33384 | 99.84 | Hopkinsville | Open |   |
| R61162 | PCS-2611 | 2026-04-30 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 813606 | UTLX 66762 | 98.92 | Hopkinsville | Open |   |
| R61166 | PCS-2611 | 2026-05-01 | UAN 32-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 610767 | UTLX 68821 | 99.68 | Russellville | Open |   |
| R61169 | PCS-2608 | 2026-05-02 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 386458 | TILX 561412 | 101.72 | Hopkinsville | Open |   |
| R61170 | PCS-2611 | 2026-05-02 | UAN 32-0-0 | Verdigris River Fertilizer | Catoosa, OK | 690426 | GATX 279236 | 99.05 | Hopkinsville | Open |   |
| R61171 | PCS-2611 | 2026-05-02 | UAN 32-0-0 | Verdigris River Fertilizer | Catoosa, OK | 325999 | PROX 53256 | 99.17 | Hopkinsville | Open |   |
| R61174 | PCS-2608 | 2026-05-03 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 533513 | NAHX 723603 | 98.94 | Russellville | Open |   |
| R61175 | PCS-2611 | 2026-05-03 | UAN 32-0-0 | Delta Bluff Nitrogen | Yazoo City, MS | 553433 | TILX 199579 | 99.52 | Russellville | Unloaded |   |
| R61178 | PCS-2608 | 2026-05-04 | Urea 46-0-0 | Ascension Nitrogen LLC | Donaldsonville, LA | 679466 | CRDX 7497 | 100.44 | Hopkinsville | Open |   |
| R61182 | PCS-2614 | 2026-05-04 | ATS 12-0-0-26S | Ouachita Sulfur Products | El Dorado, AR | 455603 | UTLX 68738 | 96.97 | Hopkinsville | Open |   |

… (46 more rows in the original file)

## track\_check\_5-18.xlsx

[Open the file](inputs/track_check_5-18.xlsx) · Excel workbook, 6 KB

**Sheet: Hopkinsville**

| Hopkinsville track check, Mon 5/18, 5:30 am (Otis) |   |   |   |   |   |
|---|---|---|---|---|---|
| Track | Spot | Car | Product | Loaded/MT | Note |
| Liquid | 1 | PROX 57155 | 32% | MT | emptied Fri |
| Liquid | 2 | UTLX 67593 | 32% | MT | emptied Sat |
| Liquid | 3 | UTLX 66762 | 32% | MT | emptied Thu 5/14, been done a while |
| Liquid | 4 | GATX 279236 | 32% | Full | hook up today |
| Liquid | 5 | UTLX 68738 | thio | Full | thio |
| Dry | 1 | NAHX 651430 | urea | MT | emptied Sat |
| Dry | 2 | TILX 563630 | urea | MT | emptied Thu 5/14 |
| Dry | 3 | CRDX 9399 | SOP | MT | emptied Fri 5/15, swept out |
| Dry | 4 | CEFX 9452 | urea | Full |   |
| Dry | 5 | CRDX 8592 | urea | Full |   |
| Dry | 6 | ITLX 33384 | urea | About half | finishing today |

**Sheet: Russellville**

| Russellville track check, Mon 5/18, 5:30 am (Rosa) |   |   |   |   |   |
|---|---|---|---|---|---|
| Track | Spot | Car | Product | Loaded/MT | Note |
| Liquid | 1 | TILX 199579 | 32% | MT | emptied Sat |
| Liquid | 2 | UTLX 68821 | 32% | Full | unloading today |
| Liquid | 3 | open |   |   |   |
| Dry | 1 | TILX 567868 | urea | MT | emptied Fri |
| Dry | 2 | open |   |   |   |
