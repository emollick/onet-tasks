# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Crew\_Downtime\_Wk43.pdf

[Open the file](inputs/Crew_Downtime_Wk43.pdf) · PDF, 3 KB

```
Brandt-Keller Packaging Corp. - Plant 14, Erie Label
Crew and Downtime, Week 43 (Oct 19 - 23, 2026)
Press / shift
Mon 10/19
Tue 10/20
Wed 10/21
Thu 10/22
Fri 10/23
P1  1st  06:00-14:00
A. Perry
A. Perry
from 08:00
(forklift recert 06-08)
A. Perry
A. Perry
A. Perry
P1  2nd  14:00-22:00
no crew
no crew
no crew
no crew
no crew
P2  1st  06:00-14:00
W. Johnston
W. Johnston
W. Johnston
W. Johnston
W. Johnston
P2  2nd  14:00-22:00
A. Sullivan
A. Sullivan
A. Sullivan
A. Sullivan
A. Sullivan
P3  1st  06:00-14:00
T. Larson
T. Larson
T. Larson
press down
06:00-10:00
UV lamp / chill drum PM
T. Larson
T. Larson
P3  2nd  14:00-22:00
H. Harrison
H. Harrison
H. Harrison
no crew
(Harrison PTO)
no crew
(Harrison PTO)
Posted Thu 10/15/2026 by W. Patel. Changes go through me: wpatel@brandtkellerpkg.com
Presses run through breaks and lunch, floaters cover. Shift change is on the fly.
Lead: D. Murray, 1st shift. Lead does not run a press this week.
Overtime: none approved for any plant through 10/31. No Saturday.
```

## MIS\_schedule\_import\_layout.txt

[Open the file](inputs/MIS_schedule_import_layout.txt) · text, 1 KB

```
MIS SCHEDULE BOARD IMPORT                                   rev 03/2025
------------------------------------------------------------------------
File name     sched_import_wkNN.csv      (NN = week number)
Type          comma separated, one header row, no blank lines
One row per job on the schedule, all presses in the one file.
Jobs not being scheduled are left out. They keep the status they have.

COLUMN        FORMAT                 NOTES
JOB_NO        6 digits               must be in open jobs
PRESS         P1 / P2 / P3
SEQ           whole number           1, 2, 3... restarts for each press
SCHED_START   MM/DD/YYYY HH:MM       24 hr clock
SCHED_FINISH  MM/DD/YYYY HH:MM       24 hr clock
STATUS        2 digits               45 = scheduled. A job carried over
                                     that is already on press stays 60
REV_SHIP      MM/DD/YYYY             only if the job will miss its ship
                                     date. Otherwise leave empty

EXAMPLE
JOB_NO,PRESS,SEQ,SCHED_START,SCHED_FINISH,STATUS,REV_SHIP
264803,P2,1,10/12/2026 06:00,10/12/2026 11:00,45,
264821,P2,5,10/13/2026 08:00,10/13/2026 16:00,45,10/14/2026

Import overwrites press, sequence and dates on the job. It rejects the
whole file if a job number is repeated or two jobs overlap on a press.
```

## Press\_Schedule\_Wk42.xlsx

[Open the file](inputs/Press_Schedule_Wk42.xlsx) · Excel workbook, 13 KB

**Sheet: P1 MA2200**

| PRESS SCHEDULE  WK 42  10/12 - 10/16/2026   P1 - Mark Andy 2200 10" |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1st: A. Perry      Issued Fri 10/09, rev 2 Wed 10/14   W. Patel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Job | Customer | Description | Ship | Stock | Web | Teeth | Die | Stn | Inks / finish | Est ft | Setup h | Run h | Sched h | Start |
| 1 | 264801 | Harborcreek Egg Co-op | Medium White dozen | 2026-10-14 | SG60 | 10 | 80 | D-1907 | 3 | PMS 123/PMS 348/K | 26800 | 1.57 | 2.23 | 4 | 2026-10-12 06:00 |
| 2 | 264802 | Harborcreek Egg Co-op | Large White dozen | 2026-10-14 | SG60 | 10 | 80 | D-1907 | 3 | PMS 123/PMS 186/K | 41300 | 0.72 | 3.44 | 4.25 | 2026-10-12 10:00 |
| 3 | 264815 | Weldon Molded Products | Part ID TT - orange flood | 2026-10-14 | TT25 | 10 | 64 | D-1733 | 1 | PMS 151 | 35500 | 1.13 | 2.63 | 4 | 2026-10-13 06:15 |
| 4 | 264816 | Weldon Molded Products | Part ID TT - blue flood | 2026-10-15 | TT25 | 10 | 64 | D-1733 | 1 | PMS 300 | 28900 | 0.55 | 2.14 | 2.75 | 2026-10-13 10:15 |
| 5 | 264838 | Fairmarket Foods | Scale label - Floral | 2026-10-15 | DT31 | 10 | 96 | D-1820 | 2 | PMS 2593/K | 50400 | 1.35 | 3.73 | 5.25 | 2026-10-13 13:00 |
| 6 | 264824 | Lakeland Parcel Service | Ship label 2/c Express | 2026-10-16 | DT31 | 10 | 96 | D-1846 | 2 | PMS 300/K | 79200 | 0.8 | 5.87 | 6.75 | 2026-10-14 10:15 |
| 7 | 264869 | Lakeland Parcel Service | Ship label 1/c Ground | 2026-10-19 | DT31 | 10 | 96 | D-1846 | 1 | K | 79200 | 0.42 | 5.87 | 6.5 | 2026-10-15 09:00 |
| 8 | 264871 | Fairmarket Foods | Scale label - Produce | 2026-10-20 | DT31 | 10 | 96 | D-1820 | 2 | PMS 362/K | 58200 | 0.8 | 4.31 | 5.25 | 2026-10-16 07:30 |
|   |   |   |   |   |   |   |   |   |   |   | Total | 7.33 | 30.22 | 38.75 |   |

… (more columns in the original file)

**Sheet: P2 P5**

| PRESS SCHEDULE  WK 42  10/12 - 10/16/2026   P2 - Mark Andy P5 13" |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1st: W. Johnston   2nd: A. Sullivan      Issued Fri 10/09, rev 2 Wed 10/14   W. Patel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Job | Customer | Description | Ship | Stock | Web | Teeth | Die | Stn | Inks / finish | Est ft | Setup h | Run h | Sched h | Start |
| 1 | 264803 | Canal Basin Hot Sauce | Original Red 5 oz | 2026-10-13 | SG60 | 13 | 88 | D-2171 | 6 | C/M/Y/K/PMS 185/UV GLOSS | 43800 | 2.22 | 2.65 | 5 | 2026-10-12 06:00 |
| 2 | 264804 | Canal Basin Hot Sauce | Smoked Jalapeno 5 oz | 2026-10-14 | SG60 | 13 | 88 | D-2171 | 6 | C/M/Y/K/PMS 348/UV GLOSS | 34200 | 0.97 | 2.07 | 3.25 | 2026-10-12 11:00 |
| 3 | 264808 | Dominic's Kitchen | Alfredo 15 oz | 2026-10-13 | SG60 | 13 | 104 | D-2152 | 6 | C/M/Y/K/PMS 1807/UV GLOSS | 64500 | 1.38 | 3.91 | 5.5 | 2026-10-12 14:15 |
| 4 | 264809 | Dominic's Kitchen | Four Cheese 24 oz | 2026-10-14 | SG60 | 13 | 104 | D-2152 | 6 | C/M/Y/K/PMS 1807/UV GLOSS | 53800 | 0.83 | 3.26 | 4.25 | 2026-10-12 19:45 |
| 5 | 264821 | Wattsburg Pickle Works | Dill Chips 16 oz clear | 2026-10-13 | CB20 | 13 | 112 | D-1990 | 6 | OP WHITE/C/M/Y/K/PMS 348 | 74000 | 1.68 | 6.17 | 8 | 2026-10-13 08:00 |
| 6 | 264822 | Wattsburg Pickle Works | Hot Garlic 16 oz clear | 2026-10-15 | CB20 | 13 | 112 | D-1990 | 6 | OP WHITE/C/M/Y/K/PMS 185 | 52000 | 0.97 | 4.33 | 5.5 | 2026-10-13 16:00 |
| 7 | 264829 | Crawford Valley Dairy | Chocolate Milk half gal | 2026-10-15 | WB23 | 13 | 88 | D-2166 | 4 | PMS 469/PMS 286/K/UV GLOSS | 87100 | 1.65 | 5.81 | 7.5 | 2026-10-13 21:30 |
| 8 | 264830 | Crawford Valley Dairy | Buttermilk half gal | 2026-10-15 | WB23 | 13 | 88 | D-2166 | 4 | PMS 362/PMS 286/K/UV GLOSS | 51800 | 0.8 | 3.45 | 4.5 | 2026-10-14 13:00 |
| 9 | 264841 | Ridge Road Cider Co. | Pear 12 oz | 2026-10-16 | WB23 | 13 | 96 | D-2114 | 6 | C/M/Y/K/PMS 382/UV GLOSS | 46000 | 1.78 | 3.07 | 5 | 2026-10-14 17:30 |
| 10 | 264849 | Bark &amp; Barrow Pet Foods | Chicken Formula 5 lb | 2026-10-16 | WB23 | 13 | 96 | D-2114 | 5 | C/M/Y/K/PMS 7416 + LAM | 88000 | 1.05 | 7.33 | 8.5 | 2026-10-15 06:30 |
| 11 | 264857 | Northgate Nutritionals | Vitamin C 1000mg 100ct | 2026-10-19 | WB23 | 13 | 80 | D-2087 | 5 | C/M/Y/K/PMS 7467 + LAM | 42100 | 1.3 | 3.51 | 5 | 2026-10-15 15:00 |
| 12 | 264858 | Northgate Nutritionals | Zinc 50mg 60ct | 2026-10-19 | WB23 | 13 | 80 | D-2087 | 5 | C/M/Y/K/PMS 7467 + LAM | 33300 | 0.75 | 2.77 | 3.75 | 2026-10-15 20:00 |
| 13 | 264880 | Crawford Valley Dairy | Cottage Cheese 24 oz lid | 2026-10-20 | SG60 | 13 | 88 | D-2171 | 6 | C/M/Y/K/PMS 286/UV GLOSS | 173800 | 1.68 | 10.53 | 12.25 | 2026-10-16 07:45 |
|   |   |   |   |   |   |   |   |   |   |   | Total | 17.07 | 58.87 | 78 |   |

… (more columns in the original file)

**Sheet: P3 FA-4**

| PRESS SCHEDULE  WK 42  10/12 - 10/16/2026   P3 - Nilpeter FA-4 16.5" |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1st: T. Larson   2nd: H. Harrison      Issued Fri 10/09, rev 2 Wed 10/14   W. Patel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Job | Customer | Description | Ship | Stock | Web | Teeth | Die | Stn | Inks / finish | Est ft | Setup h | Run h | Sched h | Start |
| 1 | 264806 | Brightwater Home Care | Lavender Laundry 50 oz front | 2026-10-13 | WB23 | 16 | 128 | D-2230 | 6 | C/M/Y/K/PMS 2593/UV GLOSS | 105500 | 2.22 | 6.39 | 8.75 | 2026-10-12 06:00 |
| 2 | 264807 | Brightwater Home Care | Fresh Linen Laundry 50 oz front | 2026-10-15 | WB23 | 16 | 128 | D-2230 | 6 | C/M/Y/K/PMS 300/UV GLOSS | 128800 | 0.97 | 7.81 | 9 | 2026-10-12 14:45 |
| 3 | 264818 | Flagship Row Brewing | Bayfront Pilsner 16 oz btl | 2026-10-14 | SM20 | 16 | 112 | D-2205 | 7 | OP WHITE/C/M/Y/K/PMS 123/UV GLOSS | 40300 | 1.77 | 2.99 | 5 | 2026-10-13 07:45 |
| 4 | 264812 | Trident Lubricants | Conventional qt back - common | 2026-10-15 | WB23 | 16 | 128 | D-2231 | 3 | K/PMS 109/UV GLOSS | 184200 | 1.3 | 11.16 | 12.5 | 2026-10-13 12:45 |
| 5 | 264833 | Trident Lubricants | 2-Cycle Marine pt front | 2026-10-15 | WB23 | 16 | 128 | D-2231 | 7 | C/M/Y/K/PMS 300/PMS 109/UV GLOSS | 88000 | 1.45 | 5.33 | 7 | 2026-10-14 09:15 |
| 6 | 264834 | Trident Lubricants | ATF qt front | 2026-10-19 | WB23 | 16 | 128 | D-2230 | 7 | C/M/Y/K/PMS 186/PMS 109/UV GLOSS | 140500 | 1.22 | 8.52 | 9.75 | 2026-10-14 16:15 |
| 7 | 264844 | Brightwater Home Care | Oxy Boost Laundry 50 oz front | 2026-10-19 | WB23 | 16 | 128 | D-2230 | 6 | C/M/Y/K/PMS 144/UV GLOSS | 126500 | 0.97 | 7.67 | 8.75 | 2026-10-15 10:00 |
| 8 | 264861 | Stoneledge Vineyards | Riesling 750ml face | 2026-10-19 | EST8 | 16 | 96 | D-2198 | 6 | C/M/Y/K/PMS 871/UV MATTE | 13600 | 1.68 | 1.13 | 3 | 2026-10-15 18:45 |
| 9 | 264862 | Stoneledge Vineyards | Chardonnay 750ml face | 2026-10-19 | EST8 | 16 | 96 | D-2198 | 6 | C/M/Y/K/PMS 871/UV MATTE | 8400 | 0.83 | 0.7 | 1.75 | 2026-10-15 21:45 |
| 10 | 264866 | Trident Lubricants | 10W-30 Conventional qt front | 2026-10-20 | WB23 | 16 | 128 | D-2230 | 7 | C/M/Y/K/PMS 109/PMS 186/UV GLOSS | 268800 | 1.9 | 16.29 | 18.25 | 2026-10-16 07:30 |
|   |   |   |   |   |   |   |   |   |   |   | Total | 14.3 | 67.99 | 83.75 |   |

… (more columns in the original file)

**Sheet: Holds &amp; Late**

| HOLDS &amp; LATE  WK 42 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job | Customer | Description | CSR | Ship date | Hold or late | Reason | Waiting on | Earliest ship |
| 264821 | Wattsburg Pickle Works | Dill Chips 16 oz clear | J. Dominguez | 2026-10-13 | LATE | Clear BOPP short, rolls in Mon 10/12 pm. On P2 Tue | - | 2026-10-14 |
| 264929 | Bark &amp; Barrow Pet Foods | Salmon Formula 5 lb | D. Singh | 2026-10-26 | HOLD | Proof rev 2 out 10/14, not approved | Customer | TBD |
| 264931 | Canal Basin Hot Sauce | Ghost Pepper 5 oz | D. Singh | 2026-10-23 | HOLD | Credit hold 10/13 | AR release | TBD |

## Press\_Standards\_rev7.xlsx

[Open the file](inputs/Press_Standards_rev7.xlsx) · Excel workbook, 10 KB

**Sheet: Presses**

| ERIE LABEL PLANT - PRESS STANDARDS  rev 7  (eff. 08/03/2026) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Press | Machine | Web min/max (in) | Print stations | Ink system | Print/mag cylinders on rack (teeth, 1/8 CP) | In-line finishing | Notes |
| P1 | Mark Andy 2200 | 4 - 10 | 6 | WB only | 64, 72, 80, 96 | Die cut, slit | All water-based work runs here |
| P2 | Mark Andy P5 | 6 - 13 | 8 | UV only | 64, 72, 80, 88, 96, 104, 112 | Die cut, slit, laminate |   |
| P3 | Nilpeter FA-4 | 7 - 16.5 | 8 | UV only | 80, 88, 96, 104, 112, 120, 128 | Die cut, slit, laminate, cold foil | Only press with cold foil |
| EST\_PRESS in MIS is only where the job was estimated. A job can go on any press that has the web, cylinder, ink system and finishing for it. Varnish and opaque white each take a print station and are counted in STATIONS. |   |   |   |   |   |   |   |

**Sheet: Run speeds**

| Scheduling speeds, ft/min (net of roll changes and normal stops) |   |   |   |   |
|---|---|---|---|---|
| Stock | Description | P1 | P2 | P3 |
| DT31 | Direct thermal, top coated / 40# SCK | 225 | - | - |
| TT25 | Thermal transfer matte litho | 225 | - | - |
| SG60 | 60# semi-gloss / perm / 40# SCK | 200 | 275 | 300 |
| WB23 | 2.3 mil white BOPP / PET | - | 250 | 275 |
| CB20 | 2.0 mil clear BOPP / PET | - | 200 | 225 |
| SM20 | 2.0 mil silver metallized BOPP | - | 200 | 225 |
| EST8 | Estate #8 uncoated wine felt | - | 175 | 200 |
| Laminated jobs (FINISH = LAM): 200 ft/min max on either press. |   |   |   |   |
| Cold foil jobs (FINISH = FOIL): 150 ft/min max. |   |   |   |   |
| Run time = EST\_FT / speed. EST\_FT from MIS already has setup and run waste in it. |   |   |   |   |
| Job carried over from Friday: use FT\_TO\_GO, no setup. |   |   |   |   |

**Sheet: Makeready**

| Setup minutes - what changes from the job before it on that press |   |   |
|---|---|---|
| Element | Minutes | When it applies |
| Base: web up, register, color OK, first-article | 20 | Every job |
| Plates | 5 | Per print station used (all stations incl. white and varnish), every job |
| Ink change / washup | 8 | Per ink, white or varnish that was NOT up on the job before |
| Cylinder change | 15 | Tooth count different from job before |
| Die change | 10 | Die number different from job before |
| Stock change | 10 | Stock or web width different from job before |
| Laminate web-up | 10 | LAM job when job before was not LAM |
| Cold foil web-up | 20 | FOIL job when job before was not FOIL |
| Add up the elements that apply. Monday's first setup goes against whatever was last on the press Friday (see prior week's schedule). |   |   |
| Setup + run is booked to the next full 1/4 hour per job. |   |   |

**Sheet: Scheduling rules**

| Scheduling rules |   |
|---|---|
| 1 | Ship date comes first. Job has to be off press by end of day (22:00) the working day before it ships. Rewind, inspect and pack get the rest. |
| 2 | After that, keep changeovers down: group by cylinder and die, then stock, then inks. |
| 3 | Do not schedule anything without proof approval (status 10 or 20) or on hold (95). Status 30 is approved with plates on order and can be scheduled for when the plates are in. |
| 4 | Plates, stock and dies due in on a given day: plan on having them at 12:00 that day, not before. |
| 5 | One of each die. It cannot be on two presses at once. |
| 6 | Check roll stock by width, all jobs together, not job by job. A job does not start until there is enough on the floor to finish it. |
| 7 | A job may hold on press overnight or over a shift with no crew and pick up where it left off. Once started, finish it before the next one goes on. No split runs, no partial shipments unless the CSR has it in writing. |
| 8 | Once everything due is covered, pull ahead jobs shipping through the following Friday. Nothing further out than that, warehouse has no room for it. |
| 9 | Every job shipping through the following Friday that is not on the schedule, or is on it but will miss its ship date, goes on the Holds &amp; Late tab with the reason. For late jobs give the earliest ship date we can actually make. |
| MIS status codes |   |
| 10 | Entered, art in prep |
| 20 | Proof out to customer |
| 30 | Proof approved, plates on order |
| 40 | Proof approved, plates in. MIS does not check stock or die |
| 45 | Scheduled |
| 60 | On press |
| 70 | Off press, rewind / inspect |
| 80 | Packed, waiting on truck |
| 90 | Shipped (drops off open jobs) |
| 95 | Hold |

## Stock\_Die\_Status\_1016.xlsx

[Open the file](inputs/Stock_Die_Status_1016.xlsx) · Excel workbook, 8 KB

**Sheet: Roll stock**

| ROLL STOCK - Erie Label - as of Fri 10/16/2026 10:30 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| On hand = linear ft left once Wk 42 jobs are done. Rolls already staged at P3 to finish 264866 are NOT in this count. |   |   |   |   |   |   |   |
| Stock | Description | Width (in) | On hand (ft) | On order (ft) | Due in | PO | Note |
| CB20 | 2.0 mil clear BOPP / PET | 13 | 80000 | 200000 | 2026-10-22 | PO 77431 | Mill pushed from 10/19, confirmed for 10/22 |
| DT31 | Direct thermal, top coated / 40# SCK | 8 | 41000 |   |   |   |   |
| DT31 | Direct thermal, top coated / 40# SCK | 10 | 310000 |   |   |   |   |
| EST8 | Estate #8 uncoated wine felt | 13 | 9500 |   |   |   | Remnants |
| EST8 | Estate #8 uncoated wine felt | 16 | 54000 |   |   |   |   |
| SG60 | 60# semi-gloss / perm / 40# SCK | 10 | 96000 |   |   |   |   |
| SG60 | 60# semi-gloss / perm / 40# SCK | 13 | 168000 |   |   |   |   |
| SG60 | 60# semi-gloss / perm / 40# SCK | 16 | 22000 |   |   |   | No open jobs |
| SM20 | 2.0 mil silver metallized BOPP | 16 | 78000 |   |   |   |   |
| TT25 | Thermal transfer matte litho | 10 | 72000 |   |   |   |   |
| WB23 | 2.3 mil white BOPP / PET | 13 | 212000 | 300000 | 2026-10-21 | PO 77402 |   |
| WB23 | 2.3 mil white BOPP / PET | 16 | 248000 | 200000 | 2026-10-21 | PO 77418 |   |
| Other | Description | Width (in) | On hand (ft) | On order (ft) | Due in | PO | Note |
| LAM10 | 1.0 mil clear gloss overlam | 13 | 260000 |   |   |   |   |
| CF-GOLD | Gold cold foil | 8 | 60000 |   |   |   | For Stoneledge |

**Sheet: Dies**

| FLEX DIES - used on open jobs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Die no. | Teeth | Across | Around | Label W x L (in) | Web (in) | Status | Due in | Note |
| D-1733 | 64 | 4 | 4 | 2.000 x 1.875 | 10 | OK |   | Getting dull, watch matrix |
| D-1820 | 96 | 2 | 2 | 4.500 x 5.875 | 10 | OK |   |   |
| D-1846 | 96 | 2 | 2 | 4.000 x 5.875 | 10 | OK |   |   |
| D-1907 | 80 | 3 | 4 | 2.750 x 2.375 | 10 | OK |   |   |
| D-1990 | 112 | 5 | 2 | 2.250 x 6.875 | 13 | OK |   |   |
| D-2087 | 80 | 4 | 2 | 2.875 x 4.875 | 13 | OK |   |   |
| D-2114 | 96 | 3 | 4 | 3.875 x 2.875 | 13 | OK |   | Re-checked 10/15, good |
| D-2152 | 104 | 4 | 4 | 2.750 x 3.125 | 13 | OK |   |   |
| D-2166 | 88 | 3 | 2 | 3.750 x 5.375 | 13 | OK |   |   |
| D-2171 | 88 | 5 | 4 | 2.250 x 2.625 | 13 | OK |   |   |
| D-2198 | 96 | 4 | 3 | 3.500 x 3.875 | 16 | OK |   |   |
| D-2205 | 112 | 4 | 4 | 3.500 x 3.375 | 16 | OUT | 2026-10-22 | Cracked 10/13 on 264818. Replacement on order, vendor ships for 10/22 delivery |
| D-2230 | 128 | 3 | 4 | 4.750 x 3.875 | 16 | OK |   |   |
| D-2231 | 128 | 4 | 4 | 3.500 x 3.875 | 16 | OK |   |   |

## open\_jobs\_20261016.csv

[Open the file](inputs/open_jobs_20261016.csv) · CSV table, 9 KB

| JOB\_NO | STATUS | ENTERED | CUSTOMER | CUST\_PO | DESCRIPTION | CSR | QTY\_LABELS | SHIP\_DATE | EST\_PRESS | INK\_SYS | STOCK | WEB\_IN | TEETH | DIE\_NO | ACROSS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 264844 | 70 | 10/01/26 | BRIGHTWATER HOME CARE | 450056993 | Oxy Boost Laundry 50 oz front | J DOMINGUEZ | 1080000 | 10/19/26 | P3 | UV | WB23 | 16 | 128 | D-2230 | 3 |
| 264849 | 80 | 10/01/26 | BARK &amp; BARROW PET FOODS | PO 71030 | Chicken Formula 5 lb | D SINGH | 1000000 | 10/16/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |
| 264857 | 70 | 10/02/26 | NORTHGATE NUTRITIONALS | 95062 | Vitamin C 1000mg 100ct | J DOMINGUEZ | 380000 | 10/19/26 | P2 | UV | WB23 | 13 | 80 | D-2087 | 4 |
| 264858 | 70 | 10/02/26 | NORTHGATE NUTRITIONALS | 95062 | Zinc 50mg 60ct | J DOMINGUEZ | 300000 | 10/19/26 | P2 | UV | WB23 | 13 | 80 | D-2087 | 4 |
| 264861 | 70 | 10/05/26 | STONELEDGE VINEYARDS | PO 58731 | Riesling 750ml face | D SINGH | 150000 | 10/19/26 | P3 | UV | EST8 | 16 | 96 | D-2198 | 4 |
| 264862 | 70 | 10/05/26 | STONELEDGE VINEYARDS | PO 58731 | Chardonnay 750ml face | D SINGH | 90000 | 10/19/26 | P3 | UV | EST8 | 16 | 96 | D-2198 | 4 |
| 264866 | 60 | 10/05/26 | TRIDENT LUBRICANTS | BK-81271 | 10W-30 Conventional qt front | J DOMINGUEZ | 2300000 | 10/20/26 | P3 | UV | WB23 | 16 | 128 | D-2230 | 3 |
| 264869 | 80 | 10/05/26 | LAKELAND PARCEL SERVICE | PO 85227 | Ship label 1/c Ground | D SINGH | 300000 | 10/19/26 | P1 | WB | DT31 | 10 | 96 | D-1846 | 2 |
| 264871 | 60 | 10/05/26 | FAIRMARKET FOODS | 11718 | Scale label - Produce | D SINGH | 220000 | 10/20/26 | P1 | WB | DT31 | 10 | 96 | D-1820 | 2 |
| 264880 | 60 | 10/05/26 | CRAWFORD VALLEY DAIRY | 63497 | Cottage Cheese 24 oz lid | D SINGH | 3600000 | 10/20/26 | P2 | UV | SG60 | 13 | 88 | D-2171 | 5 |
| 264883 | 40 | 10/06/26 | FAIRMARKET FOODS | 11718 | Scale label - Meat | D SINGH | 240000 | 10/21/26 | P1 | WB | DT31 | 10 | 96 | D-1820 | 2 |
| 264884 | 40 | 10/06/26 | FAIRMARKET FOODS | 11718 | Scale label - Deli | D SINGH | 200000 | 10/21/26 | P1 | WB | DT31 | 10 | 96 | D-1820 | 2 |
| 264885 | 40 | 10/06/26 | FAIRMARKET FOODS | 11718 | Scale label - Bakery | D SINGH | 150000 | 10/26/26 | P1 | WB | DT31 | 10 | 96 | D-1820 | 2 |
| 264886 | 40 | 10/06/26 | FAIRMARKET FOODS | 11718 | Scale label - Seafood | D SINGH | 120000 | 10/26/26 | P1 | WB | DT31 | 10 | 96 | D-1820 | 2 |
| 264889 | 40 | 10/06/26 | RIDGE ROAD CIDER CO. | 10232 | Dry Hopped 12 oz | D SINGH | 420000 | 10/21/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |
| 264890 | 40 | 10/06/26 | RIDGE ROAD CIDER CO. | 10232 | Honeycrisp 12 oz | D SINGH | 600000 | 10/21/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |
| 264891 | 40 | 10/07/26 | RIDGE ROAD CIDER CO. | 10232 | Maple Barrel 12 oz | D SINGH | 480000 | 10/27/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |
| 264893 | 40 | 10/07/26 | DOMINIC'S KITCHEN | 47919 | Marinara 24 oz | J DOMINGUEZ | 700000 | 10/22/26 | P2 | UV | SG60 | 13 | 104 | D-2152 | 4 |
| 264894 | 40 | 10/07/26 | DOMINIC'S KITCHEN | 47919 | Tomato Basil 24 oz | J DOMINGUEZ | 800000 | 10/22/26 | P2 | UV | SG60 | 13 | 104 | D-2152 | 4 |
| 264895 | 30 | 10/07/26 | DOMINIC'S KITCHEN | 47919 | Vodka Sauce 24 oz | J DOMINGUEZ | 450000 | 10/28/26 | P2 | UV | SG60 | 13 | 104 | D-2152 | 4 |
| 264897 | 40 | 10/07/26 | LAKELAND PARCEL SERVICE | PO 85227 | Ship label 2/c Priority | D SINGH | 220000 | 10/23/26 | P1 | WB | DT31 | 10 | 96 | D-1846 | 2 |
| 264898 | 40 | 10/08/26 | NORTHGATE NUTRITIONALS | 95062 | Vitamin D3 2000IU 120ct | J DOMINGUEZ | 420000 | 10/23/26 | P2 | UV | WB23 | 13 | 80 | D-2087 | 4 |
| 264899 | 40 | 10/08/26 | NORTHGATE NUTRITIONALS | 95062 | Magnesium 400mg 90ct | J DOMINGUEZ | 300000 | 10/23/26 | P2 | UV | WB23 | 13 | 80 | D-2087 | 4 |
| 264900 | 30 | 10/08/26 | NORTHGATE NUTRITIONALS | 95062 | Elderberry 60ct | J DOMINGUEZ | 300000 | 10/29/26 | P2 | UV | WB23 | 13 | 80 | D-2087 | 4 |
| 264902 | 40 | 10/08/26 | HARBORCREEK EGG CO-OP | 450018537 | Large Brown dozen | J DOMINGUEZ | 420000 | 10/22/26 | P1 | WB | SG60 | 10 | 80 | D-1907 | 3 |
| 264903 | 40 | 10/08/26 | HARBORCREEK EGG CO-OP | 450018537 | XL Brown dozen | J DOMINGUEZ | 380000 | 10/22/26 | P1 | WB | SG60 | 10 | 80 | D-1907 | 3 |
| 264905 | 40 | 10/08/26 | CRAWFORD VALLEY DAIRY | 63497 | Whole Milk half gal | D SINGH | 400000 | 10/23/26 | P2 | UV | WB23 | 13 | 88 | D-2166 | 3 |
| 264906 | 40 | 10/09/26 | CRAWFORD VALLEY DAIRY | 63497 | 2% Milk half gal | D SINGH | 500000 | 10/23/26 | P2 | UV | WB23 | 13 | 88 | D-2166 | 3 |
| 264907 | 40 | 10/09/26 | CRAWFORD VALLEY DAIRY | 63497 | Skim Milk half gal | D SINGH | 240000 | 10/30/26 | P2 | UV | WB23 | 13 | 88 | D-2166 | 3 |
| 264909 | 40 | 10/09/26 | WATTSBURG PICKLE WORKS | 450073012 | Kosher Spears 32 oz clear | J DOMINGUEZ | 700000 | 10/22/26 | P2 | UV | CB20 | 13 | 112 | D-1990 | 5 |
| 264910 | 40 | 10/09/26 | WATTSBURG PICKLE WORKS | 450073012 | Bread &amp; Butter 32 oz clear | J DOMINGUEZ | 500000 | 10/26/26 | P2 | UV | CB20 | 13 | 112 | D-1990 | 5 |
| 264911 | 40 | 10/09/26 | WELDON MOLDED PRODUCTS | BK-71936 | Part ID TT - yellow flood | D SINGH | 750000 | 10/26/26 | P1 | WB | TT25 | 10 | 64 | D-1733 | 4 |
| 264912 | 40 | 10/09/26 | WELDON MOLDED PRODUCTS | BK-71936 | Part ID TT - green flood | D SINGH | 500000 | 10/29/26 | P1 | WB | TT25 | 10 | 64 | D-1733 | 4 |
| 264914 | 40 | 10/12/26 | TRIDENT LUBRICANTS | BK-81271 | 5W-20 Synthetic qt front | J DOMINGUEZ | 1000000 | 10/22/26 | P3 | UV | WB23 | 16 | 128 | D-2230 | 3 |
| 264915 | 40 | 10/12/26 | TRIDENT LUBRICANTS | BK-81271 | 0W-20 Synthetic qt front | J DOMINGUEZ | 850000 | 10/22/26 | P3 | UV | WB23 | 16 | 128 | D-2230 | 3 |
| 264916 | 40 | 10/12/26 | TRIDENT LUBRICANTS | BK-81271 | Synthetic qt back - common | J DOMINGUEZ | 1400000 | 10/23/26 | P3 | UV | WB23 | 16 | 128 | D-2231 | 4 |
| 264920 | 40 | 10/12/26 | STONELEDGE VINEYARDS | PO 58731 | Holiday Red 750ml face, foil | D SINGH | 150000 | 10/26/26 | P3 | UV | EST8 | 16 | 96 | D-2198 | 4 |
| 264921 | 40 | 10/12/26 | STONELEDGE VINEYARDS | PO 58731 | Ice Wine 375ml face, foil | D SINGH | 90000 | 10/26/26 | P3 | UV | EST8 | 16 | 96 | D-2198 | 4 |
| 264922 | 30 | 10/12/26 | STONELEDGE VINEYARDS | PO 58731 | Concord Reserve 750ml face | D SINGH | 180000 | 10/30/26 | P3 | UV | EST8 | 16 | 96 | D-2198 | 4 |
| 264924 | 40 | 10/12/26 | FLAGSHIP ROW BREWING | PO 33713 | Lake Effect IPA 16 oz btl | D SINGH | 500000 | 10/22/26 | P3 | UV | SM20 | 16 | 112 | D-2205 | 4 |
| 264925 | 40 | 10/12/26 | FLAGSHIP ROW BREWING | PO 33713 | Snow Belt Stout 16 oz btl | D SINGH | 420000 | 10/28/26 | P3 | UV | SM20 | 16 | 112 | D-2205 | 4 |
| 264927 | 40 | 10/12/26 | BRIGHTWATER HOME CARE | 450056993 | Citrus Spray 28 oz front | J DOMINGUEZ | 300000 | 10/27/26 | P2 | UV | CB20 | 13 | 88 | D-2166 | 3 |
| 264929 | 20 | 10/12/26 | BARK &amp; BARROW PET FOODS | PO 71030 | Salmon Formula 5 lb | D SINGH | 200000 | 10/26/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |
| 264931 | 95 | 10/12/26 | CANAL BASIN HOT SAUCE | 450078773 | Ghost Pepper 5 oz | D SINGH | 250000 | 10/23/26 | P2 | UV | SG60 | 13 | 88 | D-2171 | 5 |
| 264933 | 10 | 10/12/26 | BARK &amp; BARROW PET FOODS | PO 71030 | Turkey Formula 5 lb | D SINGH | 200000 | 11/05/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |
| 264934 | 30 | 10/12/26 | TRIDENT LUBRICANTS | BK-81271 | 15W-40 Diesel gal front | J DOMINGUEZ | 600000 | 11/06/26 | P3 | UV | WB23 | 16 | 128 | D-2230 | 3 |
| 264936 | 40 | 10/12/26 | HARBORCREEK EGG CO-OP | 450018537 | Jumbo White dozen | J DOMINGUEZ | 300000 | 11/04/26 | P1 | WB | SG60 | 10 | 80 | D-1907 | 3 |
| 264938 | 40 | 10/16/26 | RIDGE ROAD CIDER CO. | 10232 | Cranberry Ginger 12 oz | D SINGH | 360000 | 10/21/26 | P2 | UV | WB23 | 13 | 96 | D-2114 | 3 |

… (more columns in the original file)
