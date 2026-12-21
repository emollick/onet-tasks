# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Feb2026\_Allocation\_Letter.docx

[Open the file](output/Feb2026_Allocation_Letter.docx) · Word document, 39 KB

**Harpeth Bend Freight Engineering**

January 27, 2026

Diana Burton  
Vice President, Distribution  
Twin Rivers Bulk Salt Company

**Subject: February 2026 salt allocation and the spot barge offer**

Dear Ms. Burton,

The lowest-cost February allocation under your standing rules comes to **\$2,782,292.00** delivered. That is **\$29,876.25 less** than Mr. Fontenot’s draft, or 1.06 percent. I advise you to **accept the spot barge, at Nashville**. After its \$3,900 premium it saves a further \$1,680.50. On the stocks, rates and orders you sent, it is proved that no cheaper allocation exists.

##### Cost and saving

| **Delivered cost for February** | **Draft**          | **Recommended**    | **With barge**     |
|---------------------------------|--------------------|--------------------|--------------------|
| Salt, handling and treating     | \$2,410,341.25     | \$2,410,181.25     | \$2,412,468.75     |
| Freight and its surcharges      | \$401,767.00       | \$372,110.75       | \$364,242.75       |
| Clarksville lease shortfall     | \$60.00            | \$0.00             | \$0.00             |
| Spot barge premium              | \$0.00             | \$0.00             | \$3,900.00         |
| **Total**                       | **\$2,812,168.25** | **\$2,782,292.00** | **\$2,780,611.50** |
| **Saving against the draft**    |                    | **\$29,876.25**    | **\$31,556.75**    |

The draft follows every rule. The saving comes almost wholly from freight, which falls 7.4 percent because the salt travels fewer miles. All 52 orders, 35,650 tons, are filled in full, and 14 of them change terminal. The main moves are these:

- Bowling Green and Hopkinsville (2,300 tons) load at Clarksville instead of New Johnsonville, 45 and 49 miles nearer.

- To make room at Clarksville, Gallatin (1,250 tons) moves to Nashville, and Williamson County’s 1,500 tons are divided, 900 from Nashville and 600 from New Johnsonville.

- McMinnville, Sparta and Dalton (1,500 tons) leave Guntersville for nearer terminals.

Tons shipped from each terminal, against the most it can ship after its closing reserve and loading limit:

| **Terminal**     | **Most it can ship**       | **Draft**  | **Recommended** | **With barge** |
|------------------|----------------------------|------------|-----------------|----------------|
| Clarksville      | 6,644                      | 5,975      | 6,125           | 6,250          |
| Nashville        | 10,023 (11,523 with barge) | 9,575      | 10,000          | 11,500         |
| New Johnsonville | 5,645                      | 4,750      | 4,625           | 3,525          |
| Guntersville     | 3,379                      | 2,750      | 2,250           | 1,700          |
| Chattanooga      | 6,750                      | 6,625      | 6,675           | 6,700          |
| Knoxville        | 6,282                      | 5,975      | 5,975           | 5,975          |
| **Total**        |                            | **35,650** | **35,650**      | **35,650**     |

##### The spot barge

I solved the whole month again with the 1,500 tons at each of the three terminals.

| **Barge delivered to** | **Saving before premium** | **Premium** | **Net result**  |
|------------------------|---------------------------|-------------|-----------------|
| Nashville              | \$5,580.50                | \$3,900.00  | \$1,680.50 gain |
| Clarksville            | \$768.00                  | \$3,900.00  | \$3,132.00 loss |
| Chattanooga            | \$0.00                    | \$3,900.00  | \$3,900.00 loss |

Nashville is the terminal that runs short. It ships every full load it is allowed, while orders near it are served from farther away, so all 1,500 spot tons would go out in February. Clarksville already has salt to spare. Chattanooga is held back by its loading limit, so more salt there cannot be shipped.

The gain is real but small, and four points bear on it:

- **Loading days.** Nashville would load 11,500 tons against a limit of 12,000. With one loading day lost the barge still gains \$1,472.50. With two lost, it costs \$313.50 more than it saves.

- **Nashville’s stock.** The barge still pays if the opening stock is 500 tons above or below the report. At 600 tons above, it no longer does.

- **Arrival.** Barge MTC 4460 is also due at Nashville on February 9. Please ask Mr. Wallace to confirm that he can unload both. Only five orders differ between the two allocations. If Dispatch holds those five until the spot barge is in, a late or lost barge costs nothing extra, because they simply load as in the first allocation.

- **Money tied up.** The barge means buying \$89,625 of salt, and the company ends February with 1,500 more tons on the ground, mostly at New Johnsonville. As you asked, I gave that salt no value. I also charged no interest on it, and the gain is 1.9 percent of the purchase.

##### How certain we can be

That no cheaper allocation exists is a proof, not an estimate. I reached it in two independent ways. The first is a standard optimization method that closes only when the best cost found and the lowest cost possible are equal, and here they are. The second sets a floor of \$2,780,411.00 that no allocation can go below, which is \$1,881.00 under our cost. A separate program then went through every combination of choices that could fit in that gap. Only one meets your rules at our cost or less, and it is the one recommended. The next cheapest costs \$53.50 more. The allocation with the barge was proved in the same way.

The proof is only as good as the figures behind it, and two terminals have little room. Nashville ships 10,000 of the 10,023 tons it can spare above its reserve. If its opening stock proves 100 tons lower, the best cost rises by \$503.50. Chattanooga is within 75 tons of its loading limit, and losing one loading day there would add \$2,327.00. Detention charges are not included, since they are billed as they happen.

##### What we need from you

Before the release on January 30, please decide on the barge and have Mr. Wallace confirm the Nashville stock and the loading days at Nashville and Chattanooga. If you accept the barge, release the sheet “Allocation with barge”. If not, release the sheet “Allocation”. If any of those figures has changed, the allocation should be solved again first.

Yours sincerely,

Dr. Adaeze Perez  
Mathematician, Harpeth Bend Freight Engineering

Enclosure: Feb2026_Salt_Allocation.xlsx  
cc: Steven Baker, Harpeth Bend Freight Engineering

## Feb2026\_Salt\_Allocation.xlsx

[Open the file](output/Feb2026_Salt_Allocation.xlsx) · Excel workbook, 93 KB

**Sheet: Summary**

| February 2026 salt allocation |   |   |   |
|---|---|---|---|
| Twin Rivers Bulk Salt Company. 52 order lines, 35,650 tons, six terminals. |   |   |   |
| Delivered cost, \$ | Mr. Fontenot's draft | Recommended, stocks as reported | Recommended, with barge at Nashville |
| Landed cost of salt | 2,157,488.75 | 2,157,203.75 | 2,159,568.75 |
| Handling and loading | 183088 | 183212 | 183135 |
| Treating | 69765 | 69765 | 69765 |
| Freight and fuel surcharge | 397560 | 367881 | 360508 |
| Interstate charge | 4207.5 | 4230 | 3735 |
| Clarksville lease shortfall | 60 | 0 | 0 |
| Spot barge premium | 0 | 0 | 3900 |
| Delivered cost for February | 2,812,168.25 | 2782292 | 2,780,611.50 |
| Saving against the draft |   | 29876.2 | 31556.8 |
| Saving, percent of draft |   | 0.0106 | 0.0112 |
| Gain from the barge, after premium |   |   | 1680.5 |
| Checks |   |   |   |
| Rows passing every line rule (terminal, miles, loads, filled in full, split) | 52 of 52 | 53 of 53 | 53 of 53 |
| Terminals within stock, loading and blending limits | 6 of 6 | 6 of 6 | 6 of 6 |
| Total agrees with the allocation sheet | Yes | Yes | Yes |
| Sheets |   |   |   |
| Allocation | Stocks as reported. Columns A to J are the Dispatch layout, cost follows in K to Q. |   |   |
| Allocation with barge | Use instead of Allocation if you accept the barge at Nashville. |   |   |
| Terminals | Tons against stock, loading and blending limits. |   |   |
| Compared with draft | Origins and cost, line by line. |   |   |
| Barge offer | The three terminals, how firm the answer is, and the five lines that change. |   |   |
| Proof of lowest cost | The floor no allocation can go below, and how the rest was ruled out. |   |   |
| Draft costed, Cost per ton, Inputs | The draft at the same rates, every permitted terminal, and source figures. |   |   |
| Assumptions |   |   |   |
| Barge tons are bill-of-lading tons and count in full, as the Position Report states. |   |   |   |
| The spot barge adds exactly 1,500 tons, at Nashville's \$59.75 landed cost. Salt left on the ground at month end is not a cost or a credit. |   |   |   |
| The fuel surcharge is 12.5 percent for all of February. Detention and redelivery are left out, as the rate schedule provides. |   |   |   |
| A split line is written largest part first. Split rows are shaded on the allocation sheets. |   |   |   |

**Sheet: Allocation**

| Line | ShipTo | Customer | City | St | Product | Origin | Tons | Loads | Miles | Salt \$/ton | Handling \$/ton | Treated \$/ton | Freight \$/ton | Interstate \$/ton | Delivered \$/ton |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F26-01 | 1012 | Anderson Co. Highway Dept. | Clinton | TN | UN | KNX | 650 | 26 | 19 | 64.8 | 5.6 | 0 | 6.47 | 0 | 76.87 |
| F26-02 | 1027 | Bedford Co. Highway Dept. | Shelbyville | TN | UN | NSH | 475 | 19 | 66 | 59.75 | 4.9 | 0 | 13.33 | 0 | 77.98 |
| F26-03 | 1031 | Benton Co. Highway Dept. | Camden | TN | UN | NJV | 300 | 12 | 11 | 56.95 | 5.1 | 0 | 5.18 | 0 | 67.23 |
| F26-04 | 1046 | Blount Co. Highway Dept. | Maryville | TN | UN | KNX | 800 | 32 | 16 | 64.8 | 5.6 | 0 | 6.47 | 0 | 76.87 |
| F26-05 | 1053 | Bradley Co. Road Dept. | Cleveland | TN | UN | CHA | 625 | 25 | 30 | 62.1 | 5.05 | 0 | 7.82 | 0 | 74.97 |
| F26-06 | 1068 | Carroll Co. Highway Dept. | Huntingdon | TN | UN | NJV | 350 | 14 | 31 | 56.95 | 5.1 | 0 | 7.82 | 0 | 69.87 |
| F26-07 | 1074 | Cheatham Co. Road Dept. | Ashland City | TN | UN | CLK | 425 | 17 | 32 | 58.4 | 5.35 | 0 | 7.82 | 0 | 71.57 |
| F26-08 | 1089 | Coffee Co. Highway Dept. | Manchester | TN | UN | GUN | 550 | 22 | 94 | 60.85 | 4.75 | 0 | 16.43 | 0.9 | 82.93 |
| F26-09 | 1095 | Cumberland Co. Road Dept. | Crossville | TN | UN | CHA | 975 | 39 | 74 | 62.1 | 5.05 | 0 | 13.33 | 0 | 80.48 |
| F26-10 | 1103 | Dickson Co. Highway Dept. | Charlotte | TN | UN | NJV | 500 | 20 | 43 | 56.95 | 5.1 | 0 | 9.11 | 0 | 71.16 |
| F26-11 | 1118 | Franklin Co. Highway Dept. | Winchester | TN | UN | GUN | 450 | 18 | 67 | 60.85 | 4.75 | 0 | 13.33 | 0.9 | 79.83 |
| F26-12 | 1124 | Giles Co. Highway Dept. | Pulaski | TN | UN | NJV | 375 | 15 | 95 | 56.95 | 5.1 | 0 | 16.43 | 0 | 78.48 |
| F26-13 | 1139 | Greene Co. Highway Dept. | Greeneville | TN | UN | KNX | 900 | 36 | 72 | 64.8 | 5.6 | 0 | 13.33 | 0 | 83.73 |
| F26-14 | 1145 | Hamblen Co. Road Dept. | Morristown | TN | UN | KNX | 575 | 23 | 48 | 64.8 | 5.6 | 0 | 10.46 | 0 | 80.86 |
| F26-15 | 1152 | Hamilton Co. Highway Dept. | Chattanooga | TN | UN | CHA | 1100 | 44 | 9 | 62.1 | 5.05 | 0 | 5.18 | 0 | 72.33 |
| F26-16 | 1166 | Henry Co. Highway Dept. | Paris | TN | UN | NJV | 400 | 16 | 33 | 56.95 | 5.1 | 0 | 7.82 | 0 | 69.87 |
| F26-17 | 1171 | Lawrence Co. Highway Dept. | Lawrenceburg | TN | UN | NJV | 425 | 17 | 73 | 56.95 | 5.1 | 0 | 13.33 | 0 | 75.38 |
| F26-18 | 1187 | Maury Co. Highway Dept. | Columbia | TN | UN | NJV | 700 | 28 | 66 | 56.95 | 5.1 | 0 | 13.33 | 0 | 75.38 |
| F26-19 | 1193 | McMinn Co. Highway Dept. | Athens | TN | UN | KNX | 525 | 21 | 63 | 64.8 | 5.6 | 0 | 11.87 | 0 | 82.27 |
| F26-20 | 1208 | Montgomery Co. Highway Dept. | Clarksville | TN | UN | CLK | 1150 | 46 | 10 | 58.4 | 5.35 | 0 | 5.18 | 0 | 68.93 |
| F26-21 | 1214 | Overton Co. Road Dept. | Livingston | TN | UN | NSH | 600 | 24 | 100 | 59.75 | 4.9 | 0 | 18.06 | 0 | 82.71 |
| F26-22 | 1229 | Putnam Co. Road Dept. | Cookeville | TN | UN | NSH | 950 | 38 | 93 | 59.75 | 4.9 | 0 | 16.43 | 0 | 81.08 |
| F26-23 | 1235 | Roane Co. Highway Dept. | Kingston | TN | UN | KNX | 500 | 20 | 39 | 64.8 | 5.6 | 0 | 9.11 | 0 | 79.51 |
| F26-24 | 1240 | Robertson Co. Highway Dept. | Springfield | TN | UN | CLK | 675 | 27 | 34 | 58.4 | 5.35 | 0 | 7.82 | 0 | 71.57 |
| F26-25 | 1256 | Rutherford Co. Highway Dept. | Murfreesboro | TN | UN | NSH | 1600 | 64 | 43 | 59.75 | 4.9 | 0 | 9.11 | 0 | 73.76 |
| F26-26 | 1262 | Sevier Co. Road Dept. | Sevierville | TN | UN | KNX | 850 | 34 | 26 | 64.8 | 5.6 | 0 | 7.82 | 0 | 78.22 |
| F26-27 | 1277 | Sumner Co. Highway Dept. | Gallatin | TN | UN | NSH | 1250 | 50 | 32 | 59.75 | 4.9 | 0 | 7.82 | 0 | 72.47 |
| F26-28 | 1283 | Warren Co. Highway Dept. | McMinnville | TN | UN | CHA | 525 | 21 | 57 | 62.1 | 5.05 | 0 | 11.87 | 0 | 79.02 |
| F26-29 | 1298 | White Co. Highway Dept. | Sparta | TN | UN | NSH | 450 | 18 | 90 | 59.75 | 4.9 | 0 | 16.43 | 0 | 81.08 |
| F26-30 | 1304 | Williamson Co. Highway Dept. | Franklin | TN | UN | NSH | 900 | 36 | 22 | 59.75 | 4.9 | 0 | 6.47 | 0 | 71.12 |
| F26-30 | 1304 | Williamson Co. Highway Dept. | Franklin | TN | UN | NJV | 600 | 24 | 76 | 56.95 | 5.1 | 0 | 14.85 | 0 | 76.9 |
| F26-31 | 1319 | Wilson Co. Road Commission | Lebanon | TN | UN | CLK | 1075 | 43 | 75 | 58.4 | 5.35 | 0 | 13.33 | 0 | 77.08 |
| F26-32 | 2016 | State Garage, Davidson | Nashville | TN | TR | NSH | 1500 | 60 | 13 | 59.75 | 4.9 | 11.4 | 5.18 | 0 | 81.23 |
| F26-33 | 2022 | State Garage, Putnam | Cookeville | TN | TR | NSH | 875 | 35 | 86 | 59.75 | 4.9 | 11.4 | 16.43 | 0 | 92.48 |
| F26-34 | 2037 | State Garage, Marion | Jasper | TN | TR | CHA | 1050 | 42 | 21 | 62.1 | 5.05 | 12.15 | 6.47 | 0 | 85.77 |
| F26-35 | 2041 | State Garage, Coffee | Manchester | TN | UN | CHA | 725 | 29 | 55 | 62.1 | 5.05 | 0 | 10.46 | 0 | 77.61 |
| F26-36 | 2058 | State Garage, Madison | Jackson | TN | UN | NJV | 600 | 24 | 60 | 56.95 | 5.1 | 0 | 11.87 | 0 | 73.92 |
| F26-37 | 2063 | State Garage, Campbell | Jacksboro | TN | UN | KNX | 825 | 33 | 37 | 64.8 | 5.6 | 0 | 9.11 | 0 | 79.51 |
| F26-38 | 3014 | City of Murfreesboro Street Dept. | Murfreesboro | TN | TR | NSH | 450 | 18 | 43 | 59.75 | 4.9 | 11.4 | 9.11 | 0 | 85.16 |
| F26-39 | 3029 | City of Franklin Streets | Franklin | TN | TR | NSH | 400 | 16 | 23 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-40 | 3035 | City of Chattanooga Public Works | Chattanooga | TN | TR | CHA | 700 | 28 | 6 | 62.1 | 5.05 | 12.15 | 5.18 | 0 | 84.48 |
| F26-41 | 3042 | City of Oak Ridge Public Works | Oak Ridge | TN | TR | CHA | 275 | 11 | 107 | 62.1 | 5.05 | 12.15 | 19.69 | 0 | 98.99 |
| F26-42 | 3050 | City of Hendersonville Public Works | Hendersonville | TN | TR | NSH | 325 | 13 | 21 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-43 | 4011 | Barren Co. Road Dept. | Glasgow | KY | UN | CLK | 500 | 20 | 102 | 58.4 | 5.35 | 0 | 18.06 | 0.9 | 82.71 |
| F26-44 | 4026 | Calloway Co. Road Dept. | Murray | KY | UN | NJV | 375 | 15 | 51 | 56.95 | 5.1 | 0 | 10.46 | 0.9 | 73.41 |
| F26-45 | 4033 | Christian Co. Road Dept. | Hopkinsville | KY | UN | CLK | 775 | 31 | 28 | 58.4 | 5.35 | 0 | 7.82 | 0.9 | 72.47 |
| F26-46 | 4048 | Warren Co. Road Dept. (KY) | Bowling Green | KY | UN | CLK | 1525 | 61 | 76 | 58.4 | 5.35 | 0 | 14.85 | 0.9 | 79.5 |
| F26-47 | 5017 | Madison Co. Public Works (AL) | Huntsville | AL | UN | GUN | 850 | 34 | 38 | 60.85 | 4.75 | 0 | 9.11 | 0 | 74.71 |
| F26-48 | 5023 | DeKalb Co. Road &amp; Bridge | Fort Payne | AL | UN | GUN | 400 | 16 | 42 | 60.85 | 4.75 | 0 | 9.11 | 0 | 74.71 |
| F26-49 | 5038 | Whitfield Co. Public Works | Dalton | GA | UN | CHA | 525 | 21 | 37 | 62.1 | 5.05 | 0 | 9.11 | 0.9 | 77.16 |
| F26-50 | 6019 | Interchange Property Services | La Vergne | TN | TR | NSH | 225 | 9 | 25 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-51 | 6025 | Tri-Cities Ice Management | Kingsport | TN | UN | KNX | 350 | 14 | 98 | 64.8 | 5.6 | 0 | 18.06 | 0 | 88.46 |
| F26-52 | 6032 | Plateau Lot Maintenance | Crossville | TN | TR | CHA | 175 | 7 | 72 | 62.1 | 5.05 | 12.15 | 13.33 | 0 | 92.63 |
|   |   |   |   |   |   |   |   |   |   |   |   |   | All lines |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Clarksville lease shortfall |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Delivered cost for February |   |   |

… (more columns in the original file)

**Sheet: Allocation with barge**

| Line | ShipTo | Customer | City | St | Product | Origin | Tons | Loads | Miles | Salt \$/ton | Handling \$/ton | Treated \$/ton | Freight \$/ton | Interstate \$/ton | Delivered \$/ton |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F26-01 | 1012 | Anderson Co. Highway Dept. | Clinton | TN | UN | KNX | 650 | 26 | 19 | 64.8 | 5.6 | 0 | 6.47 | 0 | 76.87 |
| F26-02 | 1027 | Bedford Co. Highway Dept. | Shelbyville | TN | UN | NSH | 475 | 19 | 66 | 59.75 | 4.9 | 0 | 13.33 | 0 | 77.98 |
| F26-03 | 1031 | Benton Co. Highway Dept. | Camden | TN | UN | NJV | 300 | 12 | 11 | 56.95 | 5.1 | 0 | 5.18 | 0 | 67.23 |
| F26-04 | 1046 | Blount Co. Highway Dept. | Maryville | TN | UN | KNX | 800 | 32 | 16 | 64.8 | 5.6 | 0 | 6.47 | 0 | 76.87 |
| F26-05 | 1053 | Bradley Co. Road Dept. | Cleveland | TN | UN | CHA | 625 | 25 | 30 | 62.1 | 5.05 | 0 | 7.82 | 0 | 74.97 |
| F26-06 | 1068 | Carroll Co. Highway Dept. | Huntingdon | TN | UN | NJV | 350 | 14 | 31 | 56.95 | 5.1 | 0 | 7.82 | 0 | 69.87 |
| F26-07 | 1074 | Cheatham Co. Road Dept. | Ashland City | TN | UN | CLK | 425 | 17 | 32 | 58.4 | 5.35 | 0 | 7.82 | 0 | 71.57 |
| F26-08 | 1089 | Coffee Co. Highway Dept. | Manchester | TN | UN | CHA | 550 | 22 | 59 | 62.1 | 5.05 | 0 | 11.87 | 0 | 79.02 |
| F26-09 | 1095 | Cumberland Co. Road Dept. | Crossville | TN | UN | CHA | 975 | 39 | 74 | 62.1 | 5.05 | 0 | 13.33 | 0 | 80.48 |
| F26-10 | 1103 | Dickson Co. Highway Dept. | Charlotte | TN | UN | CLK | 500 | 20 | 29 | 58.4 | 5.35 | 0 | 7.82 | 0 | 71.57 |
| F26-11 | 1118 | Franklin Co. Highway Dept. | Winchester | TN | UN | GUN | 450 | 18 | 67 | 60.85 | 4.75 | 0 | 13.33 | 0.9 | 79.83 |
| F26-12 | 1124 | Giles Co. Highway Dept. | Pulaski | TN | UN | NJV | 375 | 15 | 95 | 56.95 | 5.1 | 0 | 16.43 | 0 | 78.48 |
| F26-13 | 1139 | Greene Co. Highway Dept. | Greeneville | TN | UN | KNX | 900 | 36 | 72 | 64.8 | 5.6 | 0 | 13.33 | 0 | 83.73 |
| F26-14 | 1145 | Hamblen Co. Road Dept. | Morristown | TN | UN | KNX | 575 | 23 | 48 | 64.8 | 5.6 | 0 | 10.46 | 0 | 80.86 |
| F26-15 | 1152 | Hamilton Co. Highway Dept. | Chattanooga | TN | UN | CHA | 1100 | 44 | 9 | 62.1 | 5.05 | 0 | 5.18 | 0 | 72.33 |
| F26-16 | 1166 | Henry Co. Highway Dept. | Paris | TN | UN | NJV | 400 | 16 | 33 | 56.95 | 5.1 | 0 | 7.82 | 0 | 69.87 |
| F26-17 | 1171 | Lawrence Co. Highway Dept. | Lawrenceburg | TN | UN | NJV | 425 | 17 | 73 | 56.95 | 5.1 | 0 | 13.33 | 0 | 75.38 |
| F26-18 | 1187 | Maury Co. Highway Dept. | Columbia | TN | UN | NJV | 700 | 28 | 66 | 56.95 | 5.1 | 0 | 13.33 | 0 | 75.38 |
| F26-19 | 1193 | McMinn Co. Highway Dept. | Athens | TN | UN | KNX | 525 | 21 | 63 | 64.8 | 5.6 | 0 | 11.87 | 0 | 82.27 |
| F26-20 | 1208 | Montgomery Co. Highway Dept. | Clarksville | TN | UN | CLK | 1150 | 46 | 10 | 58.4 | 5.35 | 0 | 5.18 | 0 | 68.93 |
| F26-21 | 1214 | Overton Co. Road Dept. | Livingston | TN | UN | NSH | 600 | 24 | 100 | 59.75 | 4.9 | 0 | 18.06 | 0 | 82.71 |
| F26-22 | 1229 | Putnam Co. Road Dept. | Cookeville | TN | UN | NSH | 950 | 38 | 93 | 59.75 | 4.9 | 0 | 16.43 | 0 | 81.08 |
| F26-23 | 1235 | Roane Co. Highway Dept. | Kingston | TN | UN | KNX | 500 | 20 | 39 | 64.8 | 5.6 | 0 | 9.11 | 0 | 79.51 |
| F26-24 | 1240 | Robertson Co. Highway Dept. | Springfield | TN | UN | CLK | 675 | 27 | 34 | 58.4 | 5.35 | 0 | 7.82 | 0 | 71.57 |
| F26-25 | 1256 | Rutherford Co. Highway Dept. | Murfreesboro | TN | UN | NSH | 1600 | 64 | 43 | 59.75 | 4.9 | 0 | 9.11 | 0 | 73.76 |
| F26-26 | 1262 | Sevier Co. Road Dept. | Sevierville | TN | UN | KNX | 850 | 34 | 26 | 64.8 | 5.6 | 0 | 7.82 | 0 | 78.22 |
| F26-27 | 1277 | Sumner Co. Highway Dept. | Gallatin | TN | UN | NSH | 1250 | 50 | 32 | 59.75 | 4.9 | 0 | 7.82 | 0 | 72.47 |
| F26-28 | 1283 | Warren Co. Highway Dept. | McMinnville | TN | UN | NSH | 525 | 21 | 84 | 59.75 | 4.9 | 0 | 14.85 | 0 | 79.5 |
| F26-29 | 1298 | White Co. Highway Dept. | Sparta | TN | UN | NSH | 450 | 18 | 90 | 59.75 | 4.9 | 0 | 16.43 | 0 | 81.08 |
| F26-30 | 1304 | Williamson Co. Highway Dept. | Franklin | TN | UN | NSH | 800 | 32 | 22 | 59.75 | 4.9 | 0 | 6.47 | 0 | 71.12 |
| F26-30 | 1304 | Williamson Co. Highway Dept. | Franklin | TN | UN | CLK | 700 | 28 | 63 | 58.4 | 5.35 | 0 | 11.87 | 0 | 75.62 |
| F26-31 | 1319 | Wilson Co. Road Commission | Lebanon | TN | UN | NSH | 1075 | 43 | 40 | 59.75 | 4.9 | 0 | 9.11 | 0 | 73.76 |
| F26-32 | 2016 | State Garage, Davidson | Nashville | TN | TR | NSH | 1500 | 60 | 13 | 59.75 | 4.9 | 11.4 | 5.18 | 0 | 81.23 |
| F26-33 | 2022 | State Garage, Putnam | Cookeville | TN | TR | NSH | 875 | 35 | 86 | 59.75 | 4.9 | 11.4 | 16.43 | 0 | 92.48 |
| F26-34 | 2037 | State Garage, Marion | Jasper | TN | TR | CHA | 1050 | 42 | 21 | 62.1 | 5.05 | 12.15 | 6.47 | 0 | 85.77 |
| F26-35 | 2041 | State Garage, Coffee | Manchester | TN | UN | CHA | 725 | 29 | 55 | 62.1 | 5.05 | 0 | 10.46 | 0 | 77.61 |
| F26-36 | 2058 | State Garage, Madison | Jackson | TN | UN | NJV | 600 | 24 | 60 | 56.95 | 5.1 | 0 | 11.87 | 0 | 73.92 |
| F26-37 | 2063 | State Garage, Campbell | Jacksboro | TN | UN | KNX | 825 | 33 | 37 | 64.8 | 5.6 | 0 | 9.11 | 0 | 79.51 |
| F26-38 | 3014 | City of Murfreesboro Street Dept. | Murfreesboro | TN | TR | NSH | 450 | 18 | 43 | 59.75 | 4.9 | 11.4 | 9.11 | 0 | 85.16 |
| F26-39 | 3029 | City of Franklin Streets | Franklin | TN | TR | NSH | 400 | 16 | 23 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-40 | 3035 | City of Chattanooga Public Works | Chattanooga | TN | TR | CHA | 700 | 28 | 6 | 62.1 | 5.05 | 12.15 | 5.18 | 0 | 84.48 |
| F26-41 | 3042 | City of Oak Ridge Public Works | Oak Ridge | TN | TR | CHA | 275 | 11 | 107 | 62.1 | 5.05 | 12.15 | 19.69 | 0 | 98.99 |
| F26-42 | 3050 | City of Hendersonville Public Works | Hendersonville | TN | TR | NSH | 325 | 13 | 21 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-43 | 4011 | Barren Co. Road Dept. | Glasgow | KY | UN | CLK | 500 | 20 | 102 | 58.4 | 5.35 | 0 | 18.06 | 0.9 | 82.71 |
| F26-44 | 4026 | Calloway Co. Road Dept. | Murray | KY | UN | NJV | 375 | 15 | 51 | 56.95 | 5.1 | 0 | 10.46 | 0.9 | 73.41 |
| F26-45 | 4033 | Christian Co. Road Dept. | Hopkinsville | KY | UN | CLK | 775 | 31 | 28 | 58.4 | 5.35 | 0 | 7.82 | 0.9 | 72.47 |
| F26-46 | 4048 | Warren Co. Road Dept. (KY) | Bowling Green | KY | UN | CLK | 1525 | 61 | 76 | 58.4 | 5.35 | 0 | 14.85 | 0.9 | 79.5 |
| F26-47 | 5017 | Madison Co. Public Works (AL) | Huntsville | AL | UN | GUN | 850 | 34 | 38 | 60.85 | 4.75 | 0 | 9.11 | 0 | 74.71 |
| F26-48 | 5023 | DeKalb Co. Road &amp; Bridge | Fort Payne | AL | UN | GUN | 400 | 16 | 42 | 60.85 | 4.75 | 0 | 9.11 | 0 | 74.71 |
| F26-49 | 5038 | Whitfield Co. Public Works | Dalton | GA | UN | CHA | 525 | 21 | 37 | 62.1 | 5.05 | 0 | 9.11 | 0.9 | 77.16 |
| F26-50 | 6019 | Interchange Property Services | La Vergne | TN | TR | NSH | 225 | 9 | 25 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-51 | 6025 | Tri-Cities Ice Management | Kingsport | TN | UN | KNX | 350 | 14 | 98 | 64.8 | 5.6 | 0 | 18.06 | 0 | 88.46 |
| F26-52 | 6032 | Plateau Lot Maintenance | Crossville | TN | TR | CHA | 175 | 7 | 72 | 62.1 | 5.05 | 12.15 | 13.33 | 0 | 92.63 |
|   |   |   |   |   |   |   |   |   |   |   |   |   | All lines |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Clarksville lease shortfall |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Spot barge premium |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Delivered cost for February |   |   |

… (more columns in the original file)

**Sheet: Terminals**

| Tons at each terminal against its limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recommended allocation on the stocks as reported |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Terminal | Opening Feb 1 | Barges due | Spot barge | Less closing reserve | Available to ship | Loading limit | Tons assigned | Left under stock | Left under loading limit | Treated tons | Blending capacity | Left to blend | Stock Feb 28 | Within limits |
| CLK | Clarksville | 5143 | 3001 | 0 | 1500 | 6644 | 9000 | 6125 | 519 | 2875 | 0 | 0 | 0 | 2019 | Yes |
| NSH | Nashville | 8496 | 4527 | 0 | 3000 | 10023 | 12000 | 10000 | 23 | 2000 | 3775 | 3800 | 25 | 3023 | Yes |
| NJV | New Johnsonville | 5637 | 1508 | 0 | 1500 | 5645 | 8000 | 4625 | 1020 | 3375 | 0 | 0 | 0 | 2520 | Yes |
| GUN | Guntersville | 4579 | 0 | 0 | 1200 | 3379 | 8000 | 2250 | 1129 | 5750 | 0 | 0 | 0 | 2329 | Yes |
| CHA | Chattanooga | 6735 | 3021 | 0 | 2000 | 7756 | 6750 | 6675 | 1081 | 75 | 2200 | 2600 | 400 | 3081 | Yes |
| KNX | Knoxville | 5296 | 2986 | 0 | 2000 | 6282 | 10000 | 5975 | 307 | 4025 | 0 | 0 | 0 | 2307 | Yes |
|   | Total | 35886 | 15043 | 0 | 11200 | 39729 | 53750 | 35650 | 4079 | 18100 | 5975 | 6400 | 425 | 15279 |   |
| Clarksville lease: 6,125 tons against the 6,000 minimum, shortfall payment \$0.00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revised allocation with the spot barge at Nashville |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Terminal | Opening Feb 1 | Barges due | Spot barge | Less closing reserve | Available to ship | Loading limit | Tons assigned | Left under stock | Left under loading limit | Treated tons | Blending capacity | Left to blend | Stock Feb 28 | Within limits |
| CLK | Clarksville | 5143 | 3001 | 0 | 1500 | 6644 | 9000 | 6250 | 394 | 2750 | 0 | 0 | 0 | 1894 | Yes |
| NSH | Nashville | 8496 | 4527 | 1500 | 3000 | 11523 | 12000 | 11500 | 23 | 500 | 3775 | 3800 | 25 | 3023 | Yes |
| NJV | New Johnsonville | 5637 | 1508 | 0 | 1500 | 5645 | 8000 | 3525 | 2120 | 4475 | 0 | 0 | 0 | 3620 | Yes |
| GUN | Guntersville | 4579 | 0 | 0 | 1200 | 3379 | 8000 | 1700 | 1679 | 6300 | 0 | 0 | 0 | 2879 | Yes |
| CHA | Chattanooga | 6735 | 3021 | 0 | 2000 | 7756 | 6750 | 6700 | 1056 | 50 | 2200 | 2600 | 400 | 3056 | Yes |
| KNX | Knoxville | 5296 | 2986 | 0 | 2000 | 6282 | 10000 | 5975 | 307 | 4025 | 0 | 0 | 0 | 2307 | Yes |
|   | Total | 35886 | 15043 | 1500 | 11200 | 41229 | 53750 | 35650 | 5579 | 18100 | 5975 | 6400 | 425 | 16779 |   |
| Clarksville lease: 6,250 tons against the 6,000 minimum, shortfall payment \$0.00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mr. Fontenot's draft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Terminal | Opening Feb 1 | Barges due | Spot barge | Less closing reserve | Available to ship | Loading limit | Tons assigned | Left under stock | Left under loading limit | Treated tons | Blending capacity | Left to blend | Stock Feb 28 | Within limits |
| CLK | Clarksville | 5143 | 3001 | 0 | 1500 | 6644 | 9000 | 5975 | 669 | 3025 | 0 | 0 | 0 | 2169 | Yes |
| NSH | Nashville | 8496 | 4527 | 0 | 3000 | 10023 | 12000 | 9575 | 448 | 2425 | 3775 | 3800 | 25 | 3448 | Yes |
| NJV | New Johnsonville | 5637 | 1508 | 0 | 1500 | 5645 | 8000 | 4750 | 895 | 3250 | 0 | 0 | 0 | 2395 | Yes |
| GUN | Guntersville | 4579 | 0 | 0 | 1200 | 3379 | 8000 | 2750 | 629 | 5250 | 0 | 0 | 0 | 1829 | Yes |
| CHA | Chattanooga | 6735 | 3021 | 0 | 2000 | 7756 | 6750 | 6625 | 1131 | 125 | 2200 | 2600 | 400 | 3131 | Yes |
| KNX | Knoxville | 5296 | 2986 | 0 | 2000 | 6282 | 10000 | 5975 | 307 | 4025 | 0 | 0 | 0 | 2307 | Yes |
|   | Total | 35886 | 15043 | 0 | 11200 | 39729 | 53750 | 35650 | 4079 | 18100 | 5975 | 6400 | 425 | 15279 |   |
| Clarksville lease: 5,975 tons against the 6,000 minimum, shortfall payment \$60.00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Available to ship is opening stock plus barges less closing reserve. Each terminal is held to the lower of that figure and its loading limit. Only full 25-ton loads move, so Nashville can ship 10,000 of its 10,023 tons. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Compared with draft**

| Line | Customer | City | Product | Tons | Draft origin | Draft cost \$ | Recommended origin | Recommended cost \$ | Saving \$ | Origin with barge | Cost with barge \$ | Saving with barge \$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F26-01 | Anderson Co. Highway Dept. | Clinton | UN | 650 | KNX | 49965.5 | KNX | 49965.5 | 0 | KNX | 49965.5 | 0 |
| F26-02 | Bedford Co. Highway Dept. | Shelbyville | UN | 475 | NSH | 37040.5 | NSH | 37040.5 | 0 | NSH | 37040.5 | 0 |
| F26-03 | Benton Co. Highway Dept. | Camden | UN | 300 | NJV | 20169 | NJV | 20169 | 0 | NJV | 20169 | 0 |
| F26-04 | Blount Co. Highway Dept. | Maryville | UN | 800 | KNX | 61496 | KNX | 61496 | 0 | KNX | 61496 | 0 |
| F26-05 | Bradley Co. Road Dept. | Cleveland | UN | 625 | CHA | 46856.2 | CHA | 46856.2 | 0 | CHA | 46856.2 | 0 |
| F26-06 | Carroll Co. Highway Dept. | Huntingdon | UN | 350 | NJV | 24454.5 | NJV | 24454.5 | 0 | NJV | 24454.5 | 0 |
| F26-07 | Cheatham Co. Road Dept. | Ashland City | UN | 425 | NSH | 29677.8 | CLK | 30417.2 | -739.5 | CLK | 30417.2 | -739.5 |
| F26-08 | Coffee Co. Highway Dept. | Manchester | UN | 550 | CHA | 43461 | GUN | 45611.5 | -2150.5 | CHA | 43461 | 0 |
| F26-09 | Cumberland Co. Road Dept. | Crossville | UN | 975 | CHA | 78468 | CHA | 78468 | 0 | CHA | 78468 | 0 |
| F26-10 | Dickson Co. Highway Dept. | Charlotte | UN | 500 | CLK | 35785 | NJV | 35580 | 205 | CLK | 35785 | 0 |
| F26-11 | Franklin Co. Highway Dept. | Winchester | UN | 450 | CHA | 35559 | GUN | 35923.5 | -364.5 | GUN | 35923.5 | -364.5 |
| F26-12 | Giles Co. Highway Dept. | Pulaski | UN | 375 | NSH | 29812.5 | NJV | 29430 | 382.5 | NJV | 29430 | 382.5 |
| F26-13 | Greene Co. Highway Dept. | Greeneville | UN | 900 | KNX | 75357 | KNX | 75357 | 0 | KNX | 75357 | 0 |
| F26-14 | Hamblen Co. Road Dept. | Morristown | UN | 575 | KNX | 46494.5 | KNX | 46494.5 | 0 | KNX | 46494.5 | 0 |
| F26-15 | Hamilton Co. Highway Dept. | Chattanooga | UN | 1100 | CHA | 79563 | CHA | 79563 | 0 | CHA | 79563 | 0 |
| F26-16 | Henry Co. Highway Dept. | Paris | UN | 400 | NJV | 27948 | NJV | 27948 | 0 | NJV | 27948 | 0 |
| F26-17 | Lawrence Co. Highway Dept. | Lawrenceburg | UN | 425 | NJV | 32036.5 | NJV | 32036.5 | 0 | NJV | 32036.5 | 0 |
| F26-18 | Maury Co. Highway Dept. | Columbia | UN | 700 | NSH | 52577 | NJV | 52766 | -189 | NJV | 52766 | -189 |
| F26-19 | McMinn Co. Highway Dept. | Athens | UN | 525 | KNX | 43191.8 | KNX | 43191.8 | 0 | KNX | 43191.8 | 0 |
| F26-20 | Montgomery Co. Highway Dept. | Clarksville | UN | 1150 | CLK | 79269.5 | CLK | 79269.5 | 0 | CLK | 79269.5 | 0 |
| F26-21 | Overton Co. Road Dept. | Livingston | UN | 600 | NSH | 49626 | NSH | 49626 | 0 | NSH | 49626 | 0 |
| F26-22 | Putnam Co. Road Dept. | Cookeville | UN | 950 | NSH | 77026 | NSH | 77026 | 0 | NSH | 77026 | 0 |
| F26-23 | Roane Co. Highway Dept. | Kingston | UN | 500 | KNX | 39755 | KNX | 39755 | 0 | KNX | 39755 | 0 |
| F26-24 | Robertson Co. Highway Dept. | Springfield | UN | 675 | NSH | 48917.2 | CLK | 48309.8 | 607.5 | CLK | 48309.8 | 607.5 |
| F26-25 | Rutherford Co. Highway Dept. | Murfreesboro | UN | 1600 | NSH | 118016 | NSH | 118016 | 0 | NSH | 118016 | 0 |
| F26-26 | Sevier Co. Road Dept. | Sevierville | UN | 850 | KNX | 66487 | KNX | 66487 | 0 | KNX | 66487 | 0 |
| F26-27 | Sumner Co. Highway Dept. | Gallatin | UN | 1250 | CLK | 96350 | NSH | 90587.5 | 5762.5 | NSH | 90587.5 | 5762.5 |
| F26-28 | Warren Co. Highway Dept. | McMinnville | UN | 525 | GUN | 46137 | CHA | 41485.5 | 4651.5 | NSH | 41737.5 | 4399.5 |
| F26-29 | White Co. Highway Dept. | Sparta | UN | 450 | GUN | 40329 | NSH | 36486 | 3843 | NSH | 36486 | 3843 |
| F26-30 | Williamson Co. Highway Dept. | Franklin | UN | 1500 | CLK | 113430 | NSH 900 + NJV 600 | 110148 | 3282 | NSH 800 + CLK 700 | 109830 | 3600 |
| F26-31 | Wilson Co. Road Commission | Lebanon | UN | 1075 | CLK | 82861 | CLK | 82861 | 0 | NSH | 79292 | 3569 |
| F26-32 | State Garage, Davidson | Nashville | TR | 1500 | NSH | 121845 | NSH | 121845 | 0 | NSH | 121845 | 0 |
| F26-33 | State Garage, Putnam | Cookeville | TR | 875 | NSH | 80920 | NSH | 80920 | 0 | NSH | 80920 | 0 |
| F26-34 | State Garage, Marion | Jasper | TR | 1050 | CHA | 90058.5 | CHA | 90058.5 | 0 | CHA | 90058.5 | 0 |
| F26-35 | State Garage, Coffee | Manchester | UN | 725 | CHA | 56267.2 | CHA | 56267.2 | 0 | CHA | 56267.2 | 0 |
| F26-36 | State Garage, Madison | Jackson | UN | 600 | NJV | 44352 | NJV | 44352 | 0 | NJV | 44352 | 0 |
| F26-37 | State Garage, Campbell | Jacksboro | UN | 825 | KNX | 65595.8 | KNX | 65595.8 | 0 | KNX | 65595.8 | 0 |
| F26-38 | City of Murfreesboro Street Dept. | Murfreesboro | TR | 450 | NSH | 38322 | NSH | 38322 | 0 | NSH | 38322 | 0 |
| F26-39 | City of Franklin Streets | Franklin | TR | 400 | NSH | 33008 | NSH | 33008 | 0 | NSH | 33008 | 0 |
| F26-40 | City of Chattanooga Public Works | Chattanooga | TR | 700 | CHA | 59136 | CHA | 59136 | 0 | CHA | 59136 | 0 |
| F26-41 | City of Oak Ridge Public Works | Oak Ridge | TR | 275 | CHA | 27222.2 | CHA | 27222.2 | 0 | CHA | 27222.2 | 0 |
| F26-42 | City of Hendersonville Public Works | Hendersonville | TR | 325 | NSH | 26819 | NSH | 26819 | 0 | NSH | 26819 | 0 |
| F26-43 | Barren Co. Road Dept. | Glasgow | UN | 500 | CLK | 41355 | CLK | 41355 | 0 | CLK | 41355 | 0 |
| F26-44 | Calloway Co. Road Dept. | Murray | UN | 375 | NJV | 27528.8 | NJV | 27528.8 | 0 | NJV | 27528.8 | 0 |
| F26-45 | Christian Co. Road Dept. | Hopkinsville | UN | 775 | NJV | 60295 | CLK | 56164.2 | 4130.75 | CLK | 56164.2 | 4130.75 |
| F26-46 | Warren Co. Road Dept. (KY) | Bowling Green | UN | 1525 | NJV | 128603 | CLK | 121238 | 7365.75 | CLK | 121238 | 7365.75 |
| F26-47 | Madison Co. Public Works (AL) | Huntsville | UN | 850 | GUN | 63503.5 | GUN | 63503.5 | 0 | GUN | 63503.5 | 0 |
| F26-48 | DeKalb Co. Road &amp; Bridge | Fort Payne | UN | 400 | GUN | 29884 | GUN | 29884 | 0 | GUN | 29884 | 0 |
| F26-49 | Whitfield Co. Public Works | Dalton | UN | 525 | GUN | 43538.2 | CHA | 40509 | 3029.25 | CHA | 40509 | 3029.25 |
| F26-50 | Interchange Property Services | La Vergne | TR | 225 | NSH | 18567 | NSH | 18567 | 0 | NSH | 18567 | 0 |
| F26-51 | Tri-Cities Ice Management | Kingsport | UN | 350 | KNX | 30961 | KNX | 30961 | 0 | KNX | 30961 | 0 |
| F26-52 | Plateau Lot Maintenance | Crossville | TR | 175 | CHA | 16210.2 | CHA | 16210.2 | 0 | CHA | 16210.2 | 0 |
|   | Clarksville lease shortfall |   |   |   |   | 60 |   | 0 | 60 |   | 0 | 60 |
|   | Spot barge premium |   |   |   |   | 0 |   | 0 | 0 |   | 3900 | -3900 |
|   | Delivered cost for February |   |   | 35650 |   | 2,812,168.25 |   | 2782292 | 29876.2 |   | 2,780,611.50 | 31556.8 |
| Shaded origins differ from the draft (14 lines). A negative saving is a line that costs more so that a nearer or scarcer terminal is free for another line. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Barge offer**

| Spot barge of 1,500 tons, February 9 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each terminal was solved afresh for lowest cost with the extra 1,500 tons. Spot tons not shipped in February are given no value. |   |   |   |   |   |   |   |
| Terminal | Lowest cost without barge \$ | Lowest cost with barge, before premium \$ | Saving before premium \$ | Premium \$ | Net gain or (loss) \$ | Change in tons shipped there | Why |
| Nashville | 2782292 | 2,776,711.50 | 5580.5 | 3900 | 1680.5 | 1500 | Without the barge Nashville ships all it can, and lines near it are served from farther away. All 1,500 spot tons are shipped. |
| Clarksville | 2782292 | 2781524 | 768 | 3900 | -3132 | 600 | Clarksville still has 519 tons free in the base plan. Only 600 more tons move there. |
| Chattanooga | 2782292 | 2782292 | 0 | 3900 | -3900 | 0 | Chattanooga is held by its 6,750-ton loading limit, not by stock. More salt cannot be loaded. |
| Break-even: Nashville is worth taking at any premium below the saving before premium in cell D5. |   |   |   |   |   |   |   |
| How far the figures can move before the answer changes (barge at Nashville, each case solved afresh) |   |   |   |   |   |   |   |
| Case | Lowest cost without barge \$ | Lowest cost with barge, before premium \$ | Saving before premium \$ | Premium \$ | Net gain or (loss) \$ |   |   |
| Nashville opening stock 500 tons lower | 2,784,222.50 | 2,778,438.25 | 5784.25 | 3900 | 1884.25 |   |   |
| Nashville opening stock 200 tons lower | 2782842 | 2,776,919.50 | 5922.5 | 3900 | 2022.5 |   |   |
| Nashville opening stock 200 tons higher | 2780592 | 2,775,483.25 | 5108.75 | 3900 | 1208.75 |   |   |
| Nashville opening stock 500 tons higher | 2,780,224.25 | 2,775,374.75 | 4849.5 | 3900 | 949.5 |   |   |
| Nashville opening stock 600 tons higher | 2778824 | 2,775,374.75 | 3449.25 | 3900 | -450.75 |   |   |
| Clarksville opening stock 200 tons higher | 2781524 | 2,776,711.50 | 4812.5 | 3900 | 912.5 |   |   |
| Knoxville opening stock 200 tons higher | 2,781,641.75 | 2,776,573.25 | 5068.5 | 3900 | 1168.5 |   |   |
| Nashville loses one loading day (600 tons) | 2782292 | 2,776,919.50 | 5372.5 | 3900 | 1472.5 |   |   |
| Nashville loses two loading days (1,200 tons) | 2782292 | 2,778,705.50 | 3586.5 | 3900 | -313.5 |   |   |
| Chattanooga loses one loading day (375 tons) | 2784619 | 2778862 | 5757 | 3900 | 1857 |   |   |
| Spot barge weighs out at 1,475 tons | 2782292 | 2776824 | 5468 | 3900 | 1568 |   |   |
| The costs in this table, and for Clarksville and Chattanooga above, are solver results entered as values. They will not update if Inputs are changed. |   |   |   |   |   |   |   |
| Wider test: with the January survey tons at all six terminals varied at random by up to 3 percent, the barge still paid in each of 300 cases, by \$80.00 at the least and \$2,549.75 at the most. |   |   |   |   |   |   |   |
| Lines that change if the barge is taken |   |   |   |   |   |   |   |
| Customer | Line | Tons | Origin without barge | Origin with barge |   |   |   |
| Coffee Co. Highway Dept. | F26-08 | 550 | GUN | CHA |   |   |   |
| Dickson Co. Highway Dept. | F26-10 | 500 | NJV | CLK |   |   |   |
| Warren Co. Highway Dept. | F26-28 | 525 | CHA | NSH |   |   |   |
| Williamson Co. Highway Dept. | F26-30 | 1500 | NSH 900 + NJV 600 | NSH 800 + CLK 700 |   |   |   |
| Wilson Co. Road Commission | F26-31 | 1075 | CLK | NSH |   |   |   |
| If Dispatch holds these five lines until the barge is at Nashville, a late or lost barge means simply loading them as on the Allocation sheet. |   |   |   |   |   |   |   |

**Sheet: Proof of lowest cost**

| Why no cheaper allocation exists |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The claim: given the Inputs, \$2,782,292.00 is the lowest cost any allocation can have under Revision 7, and only one allocation reaches it. The same holds for \$2,776,711.50 before premium with the barge at Nashville. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Integer program. All 52 lines, six terminals, full loads, the split rule, stock, loading, blending and lease were modeled together. The solver (HiGHS) finished with its lower bound equal to the cost of the allocation, so the gap is zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Separate check without that solver, in exact integer arithmetic. Put a price on each ton drawn from a scarce terminal (row 10) and give every line its cheapest permitted terminal at cost plus price. Take away price times capacity. No allocation can cost less than the result. This floor is worked … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. The floor is \$1,881.00 under the recommended cost. Choosing anything but the cheapest option for a line uses up part of that \$1,881.00, so most options drop out at once. A program then went through every combination of the options left, including every 25-ton split of the large lines. One … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. The next cheapest allocation costs \$53.50 more. With the barge the floor is \$2,775,531.50, again one allocation was left, and the next cheapest costs \$112.50 more. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Stocks as reported |   |   |   |   |   |   | With the spot barge at Nashville |   |   |   |   |   |
| Line | Customer | Tons | CLK | NSH | NJV | GUN | CHA | KNX | Floor \$ | CLK | NSH | NJV | GUN | CHA | KNX |
|   | Price on a ton at this terminal, \$ |   | 0 | 3.76 | 0 | 0 | 4.24 | 0.99 |   | 0 | 2.77 | 0 | 0 | 3.25 | 0 |
|   | Tons that can move in full loads |   | 6625 | 10000 | 5625 | 3375 | 6750 | 6275 |   | 6625 | 11500 | 5625 | 3375 | 6750 | 6275 |
|   | Price on the Clarksville lease minimum, \$ |   | 0 |   |   |   |   |   |   | 0.55 |   |   |   |   |   |
| F26-01 | Anderson Co. Highway Dept. | 650 |   |   |   |   | 91.08 | 77.86 | 50609 |   |   |   |   | 90.09 | 76.87 |
| F26-02 | Bedford Co. Highway Dept. | 475 | 81.81 | 81.74 | 81.74 | 84.56 | 86.24 |   | 38826.5 | 81.26 | 80.75 | 81.74 | 84.56 | 85.25 |   |
| F26-03 | Benton Co. Highway Dept. | 300 | 75.62 | 83.26 | 67.23 |   |   |   | 20169 | 75.07 | 82.27 | 67.23 |   |   |   |
| F26-04 | Blount Co. Highway Dept. | 800 |   |   |   |   | 91.08 | 77.86 | 62288 |   |   |   |   | 90.09 | 76.87 |
| F26-05 | Bradley Co. Road Dept. | 625 |   |   |   | 86.19 | 79.21 | 87.82 | 49506.2 |   |   |   | 86.19 | 78.22 | 86.83 |
| F26-06 | Carroll Co. Highway Dept. | 350 | 78.6 | 88.1 | 69.87 |   |   |   | 24454.5 | 78.05 | 87.11 | 69.87 |   |   |   |
| F26-07 | Cheatham Co. Road Dept. | 425 | 71.57 | 73.59 | 73.92 |   |   |   | 30417.2 | 71.02 | 72.6 | 73.92 |   |   |   |
| F26-08 | Coffee Co. Highway Dept. | 550 | 86.87 | 83.26 | 83.43 | 82.93 | 83.26 |   | 45611.5 | 86.32 | 82.27 | 83.43 | 82.93 | 82.27 |   |
| F26-09 | Cumberland Co. Road Dept. | 975 |   | 89.79 |   |   | 84.72 | 84.72 | 82602 |   | 88.8 |   |   | 83.73 | 83.73 |
| F26-10 | Dickson Co. Highway Dept. | 500 | 71.57 | 76.23 | 71.16 |   |   |   | 35580 | 71.02 | 75.24 | 71.16 |   |   |   |
| F26-11 | Franklin Co. Highway Dept. | 450 | 89.4 | 84.84 | 87.7 | 79.83 | 83.26 |   | 35923.5 | 88.85 | 83.85 | 87.7 | 79.83 | 82.27 |   |
| F26-12 | Giles Co. Highway Dept. | 375 | 83.44 | 83.26 | 78.48 | 81.35 | 91.08 |   | 29430 | 82.89 | 82.27 | 78.48 | 81.35 | 90.09 |   |
| F26-13 | Greene Co. Highway Dept. | 900 |   |   |   |   |   | 84.72 | 76248 |   |   |   |   |   | 83.73 |
| F26-14 | Hamblen Co. Road Dept. | 575 |   |   |   |   |   | 81.85 | 47063.8 |   |   |   |   |   | 80.86 |
| F26-15 | Hamilton Co. Highway Dept. | 1100 |   | 94.06 |   | 84.56 | 76.57 | 91.08 | 84227 |   | 93.07 |   | 84.56 | 75.58 | 90.09 |
| F26-16 | Henry Co. Highway Dept. | 400 |   |   | 69.87 |   |   |   | 27948 |   |   | 69.87 |   |   |   |
| F26-17 | Lawrence Co. Highway Dept. | 425 | 83.44 | 83.26 | 75.38 | 84.56 | 94.51 |   | 32036.5 | 82.89 | 82.27 | 75.38 | 84.56 | 93.52 |   |
| F26-18 | Maury Co. Highway Dept. | 700 | 78.6 | 78.87 | 75.38 | 86.19 | 92.77 |   | 52766 | 78.05 | 77.88 | 75.38 | 86.19 | 91.78 |   |
| F26-19 | McMinn Co. Highway Dept. | 525 |   |   |   | 92.15 | 83.26 | 83.26 | 43711.5 |   |   |   | 92.15 | 82.27 | 82.27 |
| F26-20 | Montgomery Co. Highway Dept. | 1150 | 68.93 | 77.52 | 73.92 |   |   |   | 79269.5 | 68.38 | 76.53 | 73.92 |   |   |   |
| F26-21 | Overton Co. Road Dept. | 600 | 89.4 | 86.47 |   |   | 89.45 | 89.45 | 51882 | 88.85 | 85.48 |   |   | 88.46 | 88.46 |
| F26-22 | Putnam Co. Road Dept. | 950 | 85.13 | 84.84 |   |   | 87.82 | 89.45 | 80598 | 84.58 | 83.85 |   |   | 86.83 | 88.46 |
| F26-23 | Roane Co. Highway Dept. | 500 |   | 94.06 |   |   | 87.82 | 80.5 | 40250 |   | 93.07 |   |   | 86.83 | 79.51 |
| F26-24 | Robertson Co. Highway Dept. | 675 | 71.57 | 76.23 | 76.9 |   |   |   | 48309.8 | 71.02 | 75.24 | 76.9 |   |   |   |
| F26-25 | Rutherford Co. Highway Dept. | 1600 | 78.6 | 77.52 | 80.11 | 89.62 | 87.82 |   | 124032 | 78.05 | 76.53 | 80.11 | 89.62 | 86.83 |   |
| F26-26 | Sevier Co. Road Dept. | 850 |   |   |   |   | 94.51 | 79.21 | 67328.5 |   |   |   |   | 93.52 | 78.22 |
| F26-27 | Sumner Co. Highway Dept. | 1250 | 77.08 | 76.23 | 81.74 |   | 92.77 |   | 95287.5 | 76.53 | 75.24 | 81.74 |   | 91.78 |   |
| F26-28 | Warren Co. Highway Dept. | 525 | 85.13 | 83.26 | 87.7 | 87.88 | 83.26 | 94.51 | 43711.5 | 84.58 | 82.27 | 87.7 | 87.88 | 82.27 | 93.52 |
| F26-29 | White Co. Highway Dept. | 450 | 89.4 | 84.84 |   | 89.62 | 84.72 | 89.45 | 38124 | 88.85 | 83.85 |   | 89.62 | 83.73 | 88.46 |
| F26-30 | Williamson Co. Highway Dept. | 1500 | 75.62 | 74.88 | 76.9 | 89.62 | 92.77 |   | 112320 | 75.07 | 73.89 | 76.9 | 89.62 | 91.78 |   |
| F26-31 | Wilson Co. Road Commission | 1075 | 77.08 | 77.52 | 81.74 |   | 91.08 | 97.04 | 82861 | 76.53 | 76.53 | 81.74 |   | 90.09 | 96.05 |
| F26-32 | State Garage, Davidson | 1500 |   | 84.99 |   |   | 106.66 |   | 127485 |   | 84 |   |   | 105.67 |   |
| F26-33 | State Garage, Putnam | 875 |   | 96.24 |   |   | 98.39 |   | 84210 |   | 95.25 |   |   | 97.4 |   |
| F26-34 | State Garage, Marion | 1050 |   | 102.93 |   |   | 90.01 |   | 94510.5 |   | 101.94 |   |   | 89.02 |   |
| F26-35 | State Garage, Coffee | 725 | 86.87 | 83.26 | 87.7 |   | 81.85 | 97.04 | 59341.2 | 86.32 | 82.27 | 87.7 |   | 80.86 | 96.05 |
| F26-36 | State Garage, Madison | 600 | 85.13 | 91.53 | 73.92 |   |   |   | 44352 | 84.58 | 90.54 | 73.92 |   |   |   |
| F26-37 | State Garage, Campbell | 825 |   |   |   |   | 92.77 | 80.5 | 66412.5 |   |   |   |   | 91.78 | 79.51 |
| F26-38 | City of Murfreesboro Street Dept. | 450 |   | 88.92 |   |   | 99.97 |   | 40014 |   | 87.93 |   |   | 98.98 |   |
| F26-39 | City of Franklin Streets | 400 |   | 86.28 |   |   | 106.66 |   | 34512 |   | 85.29 |   |   | 105.67 |   |
| F26-40 | City of Chattanooga Public Works | 700 |   | 105.46 |   |   | 88.72 |   | 62104 |   | 104.47 |   |   | 87.73 |   |
| F26-41 | City of Oak Ridge Public Works | 275 |   |   |   |   | 103.23 |   | 28388.2 |   |   |   |   | 102.24 |   |
| F26-42 | City of Hendersonville Public Works | 325 |   | 86.28 |   |   | 106.66 |   | 28041 |   | 85.29 |   |   | 105.67 |   |
| F26-43 | Barren Co. Road Dept. | 500 | 82.71 | 85.74 |   |   |   | 97.94 | 41355 | 82.16 | 84.75 |   |   |   | 96.95 |
| F26-44 | Calloway Co. Road Dept. | 375 | 76.52 | 87.37 | 73.41 |   |   |   | 27528.8 | 75.97 | 86.38 | 73.41 |   |   |   |
| F26-45 | Christian Co. Road Dept. | 775 | 72.47 | 81.18 | 77.8 |   |   |   | 56164.2 | 71.92 | 80.19 | 77.8 |   |   |   |
| F26-46 | Warren Co. Road Dept. (KY) | 1525 | 79.5 | 82.64 | 84.33 |   |   |   | 121238 | 78.95 | 81.65 | 84.33 |   |   |   |
| F26-47 | Madison Co. Public Works (AL) | 850 |   | 90.69 | 86.07 | 74.71 | 87.14 |   | 63503.5 |   | 89.7 | 86.07 | 74.71 | 86.15 |   |
| F26-48 | DeKalb Co. Road &amp; Bridge | 400 |   |   |   | 74.71 |   |   | 29884 |   |   |   | 74.71 |   |   |
| F26-49 | Whitfield Co. Public Works | 525 |   |   |   | 82.93 | 81.4 | 93.67 | 42735 |   |   |   | 82.93 | 80.41 | 92.68 |

… (10 more rows and more columns in the original file)

**Sheet: Draft costed**

| Line | ShipTo | Customer | City | St | Product | Origin | Tons | Loads | Miles | Salt \$/ton | Handling \$/ton | Treated \$/ton | Freight \$/ton | Interstate \$/ton | Delivered \$/ton |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F26-01 | 1012 | Anderson Co. Highway Dept. | Clinton | TN | UN | KNX | 650 | 26 | 19 | 64.8 | 5.6 | 0 | 6.47 | 0 | 76.87 |
| F26-02 | 1027 | Bedford Co. Highway Dept. | Shelbyville | TN | UN | NSH | 475 | 19 | 66 | 59.75 | 4.9 | 0 | 13.33 | 0 | 77.98 |
| F26-03 | 1031 | Benton Co. Highway Dept. | Camden | TN | UN | NJV | 300 | 12 | 11 | 56.95 | 5.1 | 0 | 5.18 | 0 | 67.23 |
| F26-04 | 1046 | Blount Co. Highway Dept. | Maryville | TN | UN | KNX | 800 | 32 | 16 | 64.8 | 5.6 | 0 | 6.47 | 0 | 76.87 |
| F26-05 | 1053 | Bradley Co. Road Dept. | Cleveland | TN | UN | CHA | 625 | 25 | 30 | 62.1 | 5.05 | 0 | 7.82 | 0 | 74.97 |
| F26-06 | 1068 | Carroll Co. Highway Dept. | Huntingdon | TN | UN | NJV | 350 | 14 | 31 | 56.95 | 5.1 | 0 | 7.82 | 0 | 69.87 |
| F26-07 | 1074 | Cheatham Co. Road Dept. | Ashland City | TN | UN | NSH | 425 | 17 | 15 | 59.75 | 4.9 | 0 | 5.18 | 0 | 69.83 |
| F26-08 | 1089 | Coffee Co. Highway Dept. | Manchester | TN | UN | CHA | 550 | 22 | 59 | 62.1 | 5.05 | 0 | 11.87 | 0 | 79.02 |
| F26-09 | 1095 | Cumberland Co. Road Dept. | Crossville | TN | UN | CHA | 975 | 39 | 74 | 62.1 | 5.05 | 0 | 13.33 | 0 | 80.48 |
| F26-10 | 1103 | Dickson Co. Highway Dept. | Charlotte | TN | UN | CLK | 500 | 20 | 29 | 58.4 | 5.35 | 0 | 7.82 | 0 | 71.57 |
| F26-11 | 1118 | Franklin Co. Highway Dept. | Winchester | TN | UN | CHA | 450 | 18 | 56 | 62.1 | 5.05 | 0 | 11.87 | 0 | 79.02 |
| F26-12 | 1124 | Giles Co. Highway Dept. | Pulaski | TN | UN | NSH | 375 | 15 | 79 | 59.75 | 4.9 | 0 | 14.85 | 0 | 79.5 |
| F26-13 | 1139 | Greene Co. Highway Dept. | Greeneville | TN | UN | KNX | 900 | 36 | 72 | 64.8 | 5.6 | 0 | 13.33 | 0 | 83.73 |
| F26-14 | 1145 | Hamblen Co. Road Dept. | Morristown | TN | UN | KNX | 575 | 23 | 48 | 64.8 | 5.6 | 0 | 10.46 | 0 | 80.86 |
| F26-15 | 1152 | Hamilton Co. Highway Dept. | Chattanooga | TN | UN | CHA | 1100 | 44 | 9 | 62.1 | 5.05 | 0 | 5.18 | 0 | 72.33 |
| F26-16 | 1166 | Henry Co. Highway Dept. | Paris | TN | UN | NJV | 400 | 16 | 33 | 56.95 | 5.1 | 0 | 7.82 | 0 | 69.87 |
| F26-17 | 1171 | Lawrence Co. Highway Dept. | Lawrenceburg | TN | UN | NJV | 425 | 17 | 73 | 56.95 | 5.1 | 0 | 13.33 | 0 | 75.38 |
| F26-18 | 1187 | Maury Co. Highway Dept. | Columbia | TN | UN | NSH | 700 | 28 | 48 | 59.75 | 4.9 | 0 | 10.46 | 0 | 75.11 |
| F26-19 | 1193 | McMinn Co. Highway Dept. | Athens | TN | UN | KNX | 525 | 21 | 63 | 64.8 | 5.6 | 0 | 11.87 | 0 | 82.27 |
| F26-20 | 1208 | Montgomery Co. Highway Dept. | Clarksville | TN | UN | CLK | 1150 | 46 | 10 | 58.4 | 5.35 | 0 | 5.18 | 0 | 68.93 |
| F26-21 | 1214 | Overton Co. Road Dept. | Livingston | TN | UN | NSH | 600 | 24 | 100 | 59.75 | 4.9 | 0 | 18.06 | 0 | 82.71 |
| F26-22 | 1229 | Putnam Co. Road Dept. | Cookeville | TN | UN | NSH | 950 | 38 | 93 | 59.75 | 4.9 | 0 | 16.43 | 0 | 81.08 |
| F26-23 | 1235 | Roane Co. Highway Dept. | Kingston | TN | UN | KNX | 500 | 20 | 39 | 64.8 | 5.6 | 0 | 9.11 | 0 | 79.51 |
| F26-24 | 1240 | Robertson Co. Highway Dept. | Springfield | TN | UN | NSH | 675 | 27 | 28 | 59.75 | 4.9 | 0 | 7.82 | 0 | 72.47 |
| F26-25 | 1256 | Rutherford Co. Highway Dept. | Murfreesboro | TN | UN | NSH | 1600 | 64 | 43 | 59.75 | 4.9 | 0 | 9.11 | 0 | 73.76 |
| F26-26 | 1262 | Sevier Co. Road Dept. | Sevierville | TN | UN | KNX | 850 | 34 | 26 | 64.8 | 5.6 | 0 | 7.82 | 0 | 78.22 |
| F26-27 | 1277 | Sumner Co. Highway Dept. | Gallatin | TN | UN | CLK | 1250 | 50 | 66 | 58.4 | 5.35 | 0 | 13.33 | 0 | 77.08 |
| F26-28 | 1283 | Warren Co. Highway Dept. | McMinnville | TN | UN | GUN | 525 | 21 | 116 | 60.85 | 4.75 | 0 | 21.38 | 0.9 | 87.88 |
| F26-29 | 1298 | White Co. Highway Dept. | Sparta | TN | UN | GUN | 450 | 18 | 135 | 60.85 | 4.75 | 0 | 23.12 | 0.9 | 89.62 |
| F26-30 | 1304 | Williamson Co. Highway Dept. | Franklin | TN | UN | CLK | 1500 | 60 | 63 | 58.4 | 5.35 | 0 | 11.87 | 0 | 75.62 |
| F26-31 | 1319 | Wilson Co. Road Commission | Lebanon | TN | UN | CLK | 1075 | 43 | 75 | 58.4 | 5.35 | 0 | 13.33 | 0 | 77.08 |
| F26-32 | 2016 | State Garage, Davidson | Nashville | TN | TR | NSH | 1500 | 60 | 13 | 59.75 | 4.9 | 11.4 | 5.18 | 0 | 81.23 |
| F26-33 | 2022 | State Garage, Putnam | Cookeville | TN | TR | NSH | 875 | 35 | 86 | 59.75 | 4.9 | 11.4 | 16.43 | 0 | 92.48 |
| F26-34 | 2037 | State Garage, Marion | Jasper | TN | TR | CHA | 1050 | 42 | 21 | 62.1 | 5.05 | 12.15 | 6.47 | 0 | 85.77 |
| F26-35 | 2041 | State Garage, Coffee | Manchester | TN | UN | CHA | 725 | 29 | 55 | 62.1 | 5.05 | 0 | 10.46 | 0 | 77.61 |
| F26-36 | 2058 | State Garage, Madison | Jackson | TN | UN | NJV | 600 | 24 | 60 | 56.95 | 5.1 | 0 | 11.87 | 0 | 73.92 |
| F26-37 | 2063 | State Garage, Campbell | Jacksboro | TN | UN | KNX | 825 | 33 | 37 | 64.8 | 5.6 | 0 | 9.11 | 0 | 79.51 |
| F26-38 | 3014 | City of Murfreesboro Street Dept. | Murfreesboro | TN | TR | NSH | 450 | 18 | 43 | 59.75 | 4.9 | 11.4 | 9.11 | 0 | 85.16 |
| F26-39 | 3029 | City of Franklin Streets | Franklin | TN | TR | NSH | 400 | 16 | 23 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-40 | 3035 | City of Chattanooga Public Works | Chattanooga | TN | TR | CHA | 700 | 28 | 6 | 62.1 | 5.05 | 12.15 | 5.18 | 0 | 84.48 |
| F26-41 | 3042 | City of Oak Ridge Public Works | Oak Ridge | TN | TR | CHA | 275 | 11 | 107 | 62.1 | 5.05 | 12.15 | 19.69 | 0 | 98.99 |
| F26-42 | 3050 | City of Hendersonville Public Works | Hendersonville | TN | TR | NSH | 325 | 13 | 21 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-43 | 4011 | Barren Co. Road Dept. | Glasgow | KY | UN | CLK | 500 | 20 | 102 | 58.4 | 5.35 | 0 | 18.06 | 0.9 | 82.71 |
| F26-44 | 4026 | Calloway Co. Road Dept. | Murray | KY | UN | NJV | 375 | 15 | 51 | 56.95 | 5.1 | 0 | 10.46 | 0.9 | 73.41 |
| F26-45 | 4033 | Christian Co. Road Dept. | Hopkinsville | KY | UN | NJV | 775 | 31 | 77 | 56.95 | 5.1 | 0 | 14.85 | 0.9 | 77.8 |
| F26-46 | 4048 | Warren Co. Road Dept. (KY) | Bowling Green | KY | UN | NJV | 1525 | 61 | 121 | 56.95 | 5.1 | 0 | 21.38 | 0.9 | 84.33 |
| F26-47 | 5017 | Madison Co. Public Works (AL) | Huntsville | AL | UN | GUN | 850 | 34 | 38 | 60.85 | 4.75 | 0 | 9.11 | 0 | 74.71 |
| F26-48 | 5023 | DeKalb Co. Road &amp; Bridge | Fort Payne | AL | UN | GUN | 400 | 16 | 42 | 60.85 | 4.75 | 0 | 9.11 | 0 | 74.71 |
| F26-49 | 5038 | Whitfield Co. Public Works | Dalton | GA | UN | GUN | 525 | 21 | 93 | 60.85 | 4.75 | 0 | 16.43 | 0.9 | 82.93 |
| F26-50 | 6019 | Interchange Property Services | La Vergne | TN | TR | NSH | 225 | 9 | 25 | 59.75 | 4.9 | 11.4 | 6.47 | 0 | 82.52 |
| F26-51 | 6025 | Tri-Cities Ice Management | Kingsport | TN | UN | KNX | 350 | 14 | 98 | 64.8 | 5.6 | 0 | 18.06 | 0 | 88.46 |
| F26-52 | 6032 | Plateau Lot Maintenance | Crossville | TN | TR | CHA | 175 | 7 | 72 | 62.1 | 5.05 | 12.15 | 13.33 | 0 | 92.63 |
|   |   |   |   |   |   |   |   |   |   |   |   |   | All lines |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Clarksville lease shortfall |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Delivered cost for February |   |   |

… (more columns in the original file)

**Sheet: Cost per ton**

| Line | ShipTo | Customer | City | St | Class | Product | Tons | Contract / PO | Origin requirement | CLK miles | NSH miles | NJV miles | GUN miles | CHA miles | KNX miles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F26-01 | 1012 | Anderson Co. Highway Dept. | Clinton | TN | County | UN | 650 | TN-C25-775 |   | 220 | 174 | 261 | 199 | 109 | 19 |
| F26-02 | 1027 | Bedford Co. Highway Dept. | Shelbyville | TN | County | UN | 475 | TN-C25-542 |   | 103 | 66 | 107 | 96 | 83 | 162 |
| F26-03 | 1031 | Benton Co. Highway Dept. | Camden | TN | County | UN | 300 | TN-B25-230 |   | 62 | 80 | 11 | 180 | 188 | 274 |
| F26-04 | 1046 | Blount Co. Highway Dept. | Maryville | TN | County | UN | 800 | TN-R24-142 |   | 223 | 198 | 257 | 200 | 106 | 16 |
| F26-05 | 1053 | Bradley Co. Road Dept. | Cleveland | TN | County | UN | 625 | TN-C25-750 |   | 204 | 151 | 224 | 115 | 30 | 91 |
| F26-06 | 1068 | Carroll Co. Highway Dept. | Huntingdon | TN | County | UN | 350 | TN-R24-348 |   | 79 | 107 | 31 | 182 | 218 | 281 |
| F26-07 | 1074 | Cheatham Co. Road Dept. | Ashland City | TN | County | UN | 425 | TN-R24-834 |   | 32 | 15 | 64 | 156 | 154 | 201 |
| F26-08 | 1089 | Coffee Co. Highway Dept. | Manchester | TN | County | UN | 550 | TN-C25-905 |   | 127 | 77 | 125 | 94 | 59 | 152 |
| F26-09 | 1095 | Cumberland Co. Road Dept. | Crossville | TN | County | UN | 975 | TN-B25-782 |   | 155 | 124 | 187 | 160 | 74 | 68 |
| F26-10 | 1103 | Dickson Co. Highway Dept. | Charlotte | TN | County | UN | 500 | TN-C25-247 |   | 29 | 33 | 43 | 168 | 158 | 234 |
| F26-11 | 1118 | Franklin Co. Highway Dept. | Winchester | TN | County | UN | 450 | TN-C25-321 |   | 139 | 91 | 143 | 67 | 56 | 155 |
| F26-12 | 1124 | Giles Co. Highway Dept. | Pulaski | TN | County | UN | 375 | TN-R24-958 |   | 115 | 79 | 95 | 84 | 108 | 215 |
| F26-13 | 1139 | Greene Co. Highway Dept. | Greeneville | TN | County | UN | 900 | TN-R24-473 |   | 289 | 272 | 331 | 255 | 188 | 72 |
| F26-14 | 1145 | Hamblen Co. Road Dept. | Morristown | TN | County | UN | 575 | TN-C25-947 |   | 266 | 220 | 308 | 239 | 167 | 48 |
| F26-15 | 1152 | Hamilton Co. Highway Dept. | Chattanooga | TN | County | UN | 1100 | TN-B25-131 |   | 174 | 141 | 188 | 96 | 9 | 115 |
| F26-16 | 1166 | Henry Co. Highway Dept. | Paris | TN | County | UN | 400 | TN-B25-964 | NJV only, per contract | 62 | 99 | 33 | 214 | 219 | 272 |
| F26-17 | 1171 | Lawrence Co. Highway Dept. | Lawrenceburg | TN | County | UN | 425 | TN-B25-621 |   | 111 | 83 | 73 | 102 | 130 | 239 |
| F26-18 | 1187 | Maury Co. Highway Dept. | Columbia | TN | County | UN | 700 | TN-B25-759 |   | 82 | 48 | 66 | 114 | 116 | 210 |
| F26-19 | 1193 | McMinn Co. Highway Dept. | Athens | TN | County | UN | 525 | TN-B25-575 |   | 193 | 163 | 218 | 148 | 57 | 63 |
| F26-20 | 1208 | Montgomery Co. Highway Dept. | Clarksville | TN | County | UN | 1150 | TN-B25-935 |   | 10 | 37 | 62 | 180 | 179 | 220 |
| F26-21 | 1214 | Overton Co. Road Dept. | Livingston | TN | County | UN | 600 | TN-B25-971 |   | 139 | 100 | 183 | 175 | 101 | 99 |
| F26-22 | 1229 | Putnam Co. Road Dept. | Cookeville | TN | County | UN | 950 | TN-R24-542 |   | 124 | 93 | 159 | 163 | 90 | 100 |
| F26-23 | 1235 | Roane Co. Highway Dept. | Kingston | TN | County | UN | 500 | TN-C25-157 |   | 193 | 146 | 227 | 163 | 87 | 39 |
| F26-24 | 1240 | Robertson Co. Highway Dept. | Springfield | TN | County | UN | 675 | TN-B25-302 |   | 34 | 28 | 81 | 168 | 156 | 189 |
| F26-25 | 1256 | Rutherford Co. Highway Dept. | Murfreesboro | TN | County | UN | 1600 | TN-R24-987 |   | 83 | 43 | 102 | 126 | 94 | 152 |
| F26-26 | 1262 | Sevier Co. Road Dept. | Sevierville | TN | County | UN | 850 | TN-R24-721 |   | 249 | 226 | 286 | 207 | 135 | 26 |
| F26-27 | 1277 | Sumner Co. Highway Dept. | Gallatin | TN | County | UN | 1250 | TN-C25-160 |   | 66 | 32 | 109 | 165 | 124 | 172 |
| F26-28 | 1283 | Warren Co. Highway Dept. | McMinnville | TN | County | UN | 525 | TN-B25-176 |   | 120 | 84 | 141 | 116 | 57 | 128 |
| F26-29 | 1298 | White Co. Highway Dept. | Sparta | TN | County | UN | 450 | TN-C25-658 |   | 136 | 90 | 167 | 135 | 73 | 99 |
| F26-30 | 1304 | Williamson Co. Highway Dept. | Franklin | TN | County | UN | 1500 | TN-B25-148 |   | 63 | 22 | 76 | 131 | 116 | 194 |
| F26-31 | 1319 | Wilson Co. Road Commission | Lebanon | TN | County | UN | 1075 | TN-R24-323 |   | 75 | 40 | 109 | 157 | 112 | 148 |
| F26-32 | 2016 | State Garage, Davidson | Nashville | TN | State | TR | 1500 | SWC 26-457 | Tennessee terminal | 58 | 13 | 86 | 141 | 129 | 179 |
| F26-33 | 2022 | State Garage, Putnam | Cookeville | TN | State | TR | 875 | SWC 26-486 | Tennessee terminal | 130 | 86 | 167 | 152 | 84 | 106 |
| F26-34 | 2037 | State Garage, Marion | Jasper | TN | State | TR | 1050 | SWC 26-421 | Tennessee terminal | 161 | 126 | 169 | 77 | 21 | 126 |
| F26-35 | 2041 | State Garage, Coffee | Manchester | TN | State | UN | 725 | SWC 26-479 | Tennessee terminal | 127 | 77 | 139 | 90 | 55 | 146 |
| F26-36 | 2058 | State Garage, Madison | Jackson | TN | State | UN | 600 | SWC 26-451 | Tennessee terminal | 122 | 134 | 60 | 199 | 226 | 329 |
| F26-37 | 2063 | State Garage, Campbell | Jacksboro | TN | State | UN | 825 | SWC 26-423 | Tennessee terminal | 215 | 172 | 259 | 211 | 121 | 37 |
| F26-38 | 3014 | City of Murfreesboro Street Dept. | Murfreesboro | TN | City | TR | 450 | TN-R24-902 |   | 83 | 43 | 101 | 125 | 95 | 153 |
| F26-39 | 3029 | City of Franklin Streets | Franklin | TN | City | TR | 400 | TN-B25-530 |   | 65 | 23 | 78 | 128 | 126 | 190 |
| F26-40 | 3035 | City of Chattanooga Public Works | Chattanooga | TN | City | TR | 700 | TN-R24-695 |   | 191 | 138 | 182 | 89 | 6 | 118 |
| F26-41 | 3042 | City of Oak Ridge Public Works | Oak Ridge | TN | City | TR | 275 | TN-B25-141 |   | 206 | 179 | 243 | 181 | 107 | 22 |
| F26-42 | 3050 | City of Hendersonville Public Works | Hendersonville | TN | City | TR | 325 | TN-B25-198 |   | 55 | 21 | 92 | 150 | 132 | 171 |
| F26-43 | 4011 | Barren Co. Road Dept. | Glasgow | KY | County | UN | 500 | KY-C25-912 |   | 102 | 95 | 156 | 205 | 164 | 150 |
| F26-44 | 4026 | Calloway Co. Road Dept. | Murray | KY | County | UN | 375 | KY-B25-236 |   | 63 | 100 | 51 | 227 | 223 | 297 |
| F26-45 | 4033 | Christian Co. Road Dept. | Hopkinsville | KY | County | UN | 775 | KY-B25-456 |   | 28 | 65 | 77 | 208 | 208 | 237 |
| F26-46 | 4048 | Warren Co. Road Dept. (KY) | Bowling Green | KY | County | UN | 1525 | KY-R24-455 |   | 76 | 71 | 121 | 216 | 166 | 190 |
| F26-47 | 5017 | Madison Co. Public Works (AL) | Huntsville | AL | County | UN | 850 | AL-R24-717 |   | 162 | 118 | 131 | 38 | 85 | 206 |
| F26-48 | 5023 | DeKalb Co. Road &amp; Bridge | Fort Payne | AL | County | UN | 400 | AL-R24-828 | GUN only, per contract | 193 | 163 | 190 | 42 | 58 | 160 |
| F26-49 | 5038 | Whitfield Co. Public Works | Dalton | GA | County | UN | 525 | GA-B25-145 |   | 216 | 163 | 228 | 93 | 37 | 117 |
| F26-50 | 6019 | Interchange Property Services | La Vergne | TN | Commercial | TR | 225 | PO 22589 |   | 73 | 25 | 88 | 138 | 110 | 180 |
| F26-51 | 6025 | Tri-Cities Ice Management | Kingsport | TN | Commercial | UN | 350 | PO 20233 |   | 301 | 288 | 346 | 316 | 217 | 98 |
| F26-52 | 6032 | Plateau Lot Maintenance | Crossville | TN | Commercial | TR | 175 | PO 28664 |   | 164 | 118 | 199 | 154 | 72 | 75 |
| A blank \$/ton means the rules or the carrier do not allow that terminal for the line. Figures include salt, handling, treating, freight and the interstate charge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Terminal Position Report TP-2026-02 (January 16, 2026), Caney Fork Rate Schedule 26-S, Standing Allocation Rules Revision 7, and your letter of January 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Terminal | State | On hand Jan 16 | January releases still to ship | Opening Feb 1 | Closing reserve | Barges due in February | Loading days | Tons per day | Loading limit, month | Landed cost \$/ton | Handling \$/ton | Treated added \$/ton | Blending capacity, tons |
| CLK | Clarksville | TN | 6318 | 1175 | 5143 | 1500 | 3001 | 20 | 450 | 9000 | 58.4 | 5.35 | 0 | 0 |
| NSH | Nashville | TN | 10946 | 2450 | 8496 | 3000 | 4527 | 20 | 600 | 12000 | 59.75 | 4.9 | 11.4 | 3800 |
| NJV | New Johnsonville | TN | 6487 | 850 | 5637 | 1500 | 1508 | 20 | 400 | 8000 | 56.95 | 5.1 | 0 | 0 |
| GUN | Guntersville | AL | 5204 | 625 | 4579 | 1200 | 0 | 20 | 400 | 8000 | 60.85 | 4.75 | 0 | 0 |
| CHA | Chattanooga | TN | 8235 | 1500 | 6735 | 2000 | 3021 | 18 | 375 | 6750 | 62.1 | 5.05 | 12.15 | 2600 |
| KNX | Knoxville | TN | 6871 | 1575 | 5296 | 2000 | 2986 | 20 | 500 | 10000 | 64.8 | 5.6 | 0 | 0 |
|   | Total |   | 44061 | 8175 | 35886 | 11200 | 15043 |   |   |   |   |   |   |   |
| Barges due in February |   |   |   |   | Caney Fork freight, \$/ton |   |   |   |   |   | Other figures |   |   |   |
| Barge | Terminal | ETA | Tons |   | Miles from | Miles to | Line haul | Surcharge | February rate |   |   |   |   |   |
| MTC 4417 | NSH | Feb 2 | 1512 |   | 0 | 15 | 4.6 | 0.58 | 5.18 |   | Interstate charge, \$/ton |   |   | 0.9 |
| MTC 4452 | CLK | Feb 3 | 1496 |   | 16 | 25 | 5.75 | 0.72 | 6.47 |   | Clarksville lease minimum, tons |   |   | 6000 |
| OLR 2208 | CHA | Feb 4 | 1503 |   | 26 | 35 | 6.95 | 0.87 | 7.82 |   | Lease shortfall, \$/ton short |   |   | 2.4 |
| OLR 2231 | KNX | Feb 6 | 1487 |   | 36 | 45 | 8.1 | 1.01 | 9.11 |   | Load size, tons |   |   | 25 |
| MTC 4460 | NSH | Feb 9 | 1521 |   | 46 | 55 | 9.3 | 1.16 | 10.46 |   | Longest rated haul, miles |   |   | 150 |
| VB 913 | NJV | Feb 9 | 1508 |   | 56 | 65 | 10.55 | 1.32 | 11.87 |   | Spot barge, tons |   |   | 1500 |
| MTC 4471 | NSH | Feb 11 | 1494 |   | 66 | 75 | 11.85 | 1.48 | 13.33 |   | Spot barge premium, \$ |   |   | 3900 |
| OLR 2240 | CHA | Feb 12 | 1518 |   | 76 | 85 | 13.2 | 1.65 | 14.85 |   |   |   |   |   |
| OLR 2246 | KNX | Feb 13 | 1499 |   | 86 | 95 | 14.6 | 1.83 | 16.43 |   |   |   |   |   |
| MTC 4475 | CLK | Feb 17 | 1505 |   | 96 | 105 | 16.05 | 2.01 | 18.06 |   |   |   |   |   |
|   |   | Total | 15043 |   | 106 | 115 | 17.5 | 2.19 | 19.69 |   |   |   |   |   |
|   |   |   |   |   | 116 | 125 | 19 | 2.38 | 21.38 |   |   |   |   |   |
|   |   |   |   |   | 126 | 135 | 20.55 | 2.57 | 23.12 |   |   |   |   |   |
|   |   |   |   |   | 136 | 150 | 22.8 | 2.85 | 25.65 |   |   |   |   |   |
