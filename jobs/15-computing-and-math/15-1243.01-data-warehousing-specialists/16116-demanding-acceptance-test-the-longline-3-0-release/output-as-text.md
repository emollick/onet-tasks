# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Longline\_3.0\_rc2\_Test\_Log.xlsx

[Open the file](output/Longline_3.0_rc2_Test_Log.xlsx) · Excel workbook, 66 KB

**Sheet: Read first**

| Longline 3.0.0rc2: acceptance test log |   |   |
|---|---|---|
| For Change Board, Thursday 12 March 2026. Goes with Longline\_3.0\_rc2\_Test\_Report.docx. |   |   |
| Result | Number |   |
| rc2: cases passed | 42 | 80 cases on the build |
| rc2: cases failed | 38 | 21 of these also fail on 2.6.4 |
| Cutover plan: cases failed | 4 | Option B as staged, and going back as runbook step 9 has it. Four cases, none pass. |
| Sheet | What is on it |   |
| Test cases | Every case: what was done, expected, got, result, on rc2 and on 2.6.4 |   |
| By requirement | LR-01 to LR-21: which cases cover each rule, and whether rc2 meets it |   |
| Defects | For the developers: cause, how to reproduce, size, work-around, suggested fix, owner, date |   |
| 2.6.4 v 3.0 | Every difference over the eleven nights, which release is right, what it comes to, and R-114 reconciled to the cent |   |
| Dollars by boat | For Settlement: what R-114 shows for each boat today and what it should show |   |
| Missing adjustments | For Settlement: charges that 2.6.4 drops in production now |   |
| Cutover plan | Options A, B and C, what is wrong in the runbook, and a suggested runbook for 11 April |   |
| Assumptions and limits |   |   |
| Severity and release rule | As in Longline 3 requirements v1.4, section 5. Where 2.6.4 has the same fault, or is worse, it is logged at its proper severity and does not hold the release. |   |
| What is right | Expected results come from reference.py in the zip, written from the requirements alone. Where 2.6.4 and 3.0 agree with each other it agrees with them too, except for agreement PA-26-0338 and kilogram weights, both looked at by hand. |   |
| Amended tickets | A line first loaded by 2.6.4 and amended after the upgrade takes the plant's own date. "History is not restated" is read as: nothing changes until the line itself is sent again. |   |
| Pay | What a boat is paid is R-114 gross by pay\_to, as Linda Austin describes it. |   |
| Late agreements | The five rejected agreements have not been keyed by hand yet. No adjustment in the files looks like one. |   |
| Dates | The fix list is agreed at the Board on 12 March and Dmitri Novak is there. Working days are Monday to Friday. His times of 4 March are used: 5 working days for the load path, then 3 for regression. |   |
| Pallet files | Thinned to about one row in ten. For size, the file of 3 March was rebuilt to 15,071 and 20,000 rows. |   |
| Clock change | The files end on 5 March, before the change on 8 March. Cases after it use made-up rows, and the eleven nights with their dates moved on two weeks. |   |
| Not tested | Production hardware, network, scheduler and backups; speed and locking at production volume; the workbooks on top of the views; the production warehouse itself. |   |

**Sheet: Test cases**

| Every case run |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each case has its own scratch warehouse, made from a copy of the snapshot or from made-up rows. A cases use the eleven production nights, 23 February to 5 March. The last two columns are the same case on 2.6.4, to tell new faults from ones production already has. G05 to G08 test the cutover plan … |   |   |   |   |   |   |   |   |
| Case | Requirement | What was tested | Expected | Got on 3.0.0rc2 | Result | Log no. | Got on 2.6.4 | 2.6.4 |
| A. Eleven production nights |   |   |   |   |   |   |   |   |
| A01 | LR-02, LR-05 | Every ticket line sent 23 Feb to 5 Mar is in the warehouse once | 7,825 lines; 0 missing, 0 extra | 7785 rows in the warehouse; 40 missing worth \$520,388.83, 0 extra | FAIL | DEF-01 | 7825 rows in the warehouse; 0 missing, 0 extra | PASS |
| A02 | LR-02, LR-05 | Every settlement adjustment sent is in the warehouse once | 2,147 rows; 0 missing, 0 extra | 2124 rows in the warehouse; 23 missing worth -\$154,727.29, 0 extra | FAIL | DEF-01 | 2143 rows in the warehouse; 4 missing worth -\$47,568.53, 0 extra | FAIL |
| A03 | LR-02, LR-05 | Every pallet move sent is in the warehouse once | 17,124 rows; 0 missing, 0 extra | 17019 rows in the warehouse; 105 missing worth 210,340 lb, 0 extra | FAIL | DEF-01 | 17118 rows in the warehouse; 6 missing worth 11,684 lb, 0 extra | FAIL |
| A04 | LR-07, LR-09 | Price in force for every plant, species and grade on every day, 1 Jan to 5 Mar | Same price as the agreements on all days | 11 price-days wrong; DUT 270 grade 1, 11 days | FAIL | DEF-04 | 60 price-days wrong; AKU 932 grade 1, 10 days; DUT 270 grade 1, 11 days; KCO 110 grade 1, 8 days; KOD 110 grade 2, 14 days; SDP 270 grade 1, 17 days | FAIL |
| A05 | LR-07, LR-09 | Owner, payee and lien in force for every vessel on every day, 1 Jan to 5 Mar | Same as the vessel file on all days | 8 vessel-days wrong; vessel 71339, 8 days | FAIL | DEF-03 | 114 vessel-days wrong; vessel 30430, 55 days; vessel 43662, 59 days | FAIL |
| A06 | LR-09, LR-12 | Each loaded ticket line carries the price in force on its date | 0 lines at the wrong price | 311 lines at the wrong price, \$124,829.92 out in all | FAIL | DEF-04 | 501 lines at the wrong price, \$146,962.44 out in all | FAIL |
| A07 | LR-12, LR-17 | Each loaded ticket line points at the right payee | 0 lines at the wrong payee | 26 lines, \$247,846.70, at the wrong payee: vessel 71339 | FAIL | DEF-03 | 4 lines, \$30,034.61, at the wrong payee: vessel 30430, 43662 | FAIL |
| A08 | LR-10 | business\_date on every ticket line and pallet move loaded in the eleven nights | 0 rows on the wrong day | 0 ticket lines and 0 pallet moves on the wrong day | PASS |   | 86 ticket lines and 417 pallet moves on the wrong day | FAIL |
| A09 | LR-13 | Weight in pounds on every line loaded: Alaska plants that weigh in pounds | 0 lines out | 1 of 1604 lines out, by 1 lb in all | FAIL | DEF-01 | 305 of 1640 lines out, by 305 lb in all | FAIL |
| A10 | LR-13 | Weight in pounds on every line loaded: Adak and Atka, which weigh in kilograms | 0 lines out (1 kg = 2.20462262 lb) | 26 of 84 lines out, by 26 lb in all | FAIL | DEF-12 | 26 of 88 lines out, by 26 lb in all | FAIL |
| A11 | LR-14 | gross\_value equals the line's own weight times its own price, to the cent | 0 lines out | 0 of 1688 lines out | PASS |   | 0 of 1728 lines out | PASS |
| A12 | LR-05, LR-15 | Rejects over the eleven nights are the rows that are really bad, with a reason | 2 rejects: ticket E26022611 (species 27O) and E26022613 (negative weight) | 1 fish\_ticket NEGATIVE\_WEIGHT; 1 fish\_ticket UNKNOWN\_SPECIES | PASS |   | 1 fish\_ticket NEGATIVE\_WEIGHT; 1 fish\_ticket UNKNOWN\_SPECIES; 5 price LATE\_EFFECTIVE | FAIL |
| A13 | LR-18 | Rows never loaded are not reported as unchanged; a short run is marked UNBALANCED | No row reported unchanged that is missing from the warehouse, or the run says UNBALANCED | 168 rows missing; runs marked UNBALANCED: 0 of 66 | FAIL | DEF-07 | 10 rows missing; runs marked UNBALANCED: 0 of 66 | FAIL |
| A14 | LR-08 | No plant, vessel or price has two versions in force on one day | 0 overlaps | 0 overlaps | PASS |   | 0 overlaps | PASS |
| A15 | LR-19, LR-05 | R-114 after the eleven nights: one line per ticket line | 7,825 lines, none twice, none missing | 8,090 lines; 305 ticket lines twice, adding \$4,284,001.13; 40 missing | FAIL | DEF-02 | 7,825 lines; 0 ticket lines twice, adding \$0.00; 0 missing | PASS |
| A16 | LR-10, LR-12 | Each pallet move points at the plant record in force on the day | 0 moves at the wrong plant record | 4 moves at the wrong plant record | FAIL | DEF-09 | 0 moves at the wrong plant record | PASS |
| A17 | LR-10 | The same eleven nights with every date moved on two weeks, so that they are 9 to 19 March and amendments from before the clock change arrive with deliveries from after it | 0 rows on the wrong day | 47 ticket lines (\$420,701.54) and 1 pallet moves on the wrong day; \$220.26 of it priced from the wrong agreement | FAIL | DEF-06 | 70 ticket lines (\$703,467.24) and 420 pallet moves on the wrong day; \$317.74 of it priced from the wrong agreement | FAIL |
| B. Files and extracts |   |   |   |   |   |   |   |   |
| B01 | LR-01 | UTF-8: a vessel name with accents survives | Ægir Señora Ñandú, unchanged | Ægir Señora Ñandú | PASS |   | Ægir Señora Ñandú | PASS |
| B02 | LR-02 | Ticket line stamped in the minute the last extract was cut, sent only tonight | Loaded | loaded: T2; run says OK | FAIL | DEF-01 | loaded: T1, T2; run says OK | PASS |
| B03 | LR-02, LR-04 | Adjustments and pallet moves in the cut minute: one already held and sent again, one new | 2 adjustments and 2 moves from that minute, each once | adjustments: held, later; moves: P1, P3 | FAIL | DEF-01 | adjustments: held, later, new; moves: P1, P2, P3 | PASS |
| B04 | LR-02, LR-05 | Nothing was stamped in the cut minute: the last adjustment of the night before stays | Both nights' adjustments held | held: night one, night two | PASS |   | held: night two | FAIL |
| B05 | LR-03 | Night of 27 Feb with every file in reverse order | Same warehouse as with the files as sent | identical | PASS |   | identical | PASS |
| B06 | LR-04 | Two identical charges in one file, and two identical moves | 2 and 2 loaded | 2 and 2 | PASS |   | 2 and 2 | PASS |
| B07 | LR-06 | Vessel row with spaces round its values and blanks for payee and lien | Treated as no change: 1 version | 1 version(s): \[('2025-12-01', '9999-12-31', 'Test Alpha')\] | PASS |   | 1 version(s): \[('2025-12-01', '9999-12-31', 'Test Alpha')\] | PASS |
| C. Plants, vessels and prices |   |   |   |   |   |   |   |   |
| C01 | LR-07 | New price from 16 March | 0.50 to 15 March, 0.55 from 16 March | \[('2026-03-01', '2026-03-16', '0.5000'), ('2026-03-16', '9999-12-31', '0.5500')\] | PASS |   | \[('2026-03-01', '2026-03-16', '0.5000'), ('2026-03-16', '9999-12-31', '0.5500')\] | PASS |
| C02 | LR-07 | Vessel row sent again with nothing changed | 1 version; counted as unchanged | 1 version, unchanged=1 | PASS |   | 1 version, unchanged=1 | PASS |
| C03 | LR-07 | Two changes with one effective date in one file, the later one first | One new version, at the later price 0.57 | \[('2026-03-16', '9999-12-31', '0.5700')\] | PASS |   | \[('2026-03-16', '9999-12-31', '0.5700')\] | PASS |
| C04 | LR-07 | A boat's lien holder becomes its payee: same vendor number moves from lien\_vendor to payee\_vendor | New version from 15 March with payee AP00002; ticket pays AP00002 | ticket pays OW-0002; run says unchanged=1, OK | FAIL | DEF-03 | ticket pays AP00002; run says unchanged=0, OK | PASS |
| C05 | LR-07 | The other way: the payee becomes a lien holder only | Ticket pays the owner, OW-0004 | ticket pays AP00004 | FAIL | DEF-03 | ticket pays OW-0004 | PASS |
| C06 | LR-09 | Late agreement between two versions: 0.45 from 10 February | 0.40 to 9 Feb, 0.45 from 10 Feb, 0.50 from 1 Mar | \[('2026-01-01', '2026-02-10', '0.4000'), ('2026-02-10', '2026-03-01', '0.4500'), ('2026-03-01', '9999-12-31', '0.5000')\] | PASS |   | \[('2026-01-01', '2026-03-01', '0.4000'), ('2026-03-01', '9999-12-31', '0.5000')\] | FAIL |
| C07 | LR-09 | Late agreement at the price that is also the current one: 0.50 from 10 February | 0.50 in force from 10 Feb, not from 1 Mar | price on 15 Feb is \['0.4000'\]; run says OK | FAIL | DEF-04 | price on 15 Feb is \['0.4000'\]; run says OK | FAIL |
| C08 | LR-09 | Late agreement earlier than the first version | 0.38 from 15 Dec to 31 Dec, then 0.40 | \[('2025-12-15', '2026-01-01', '0.3800'), ('2026-01-01', '2026-03-01', '0.4000')\] | PASS |   | \[('2026-01-01', '2026-03-01', '0.4000'), ('2026-03-01', '9999-12-31', '0.5000')\] | FAIL |
| C09 | LR-09 | Late agreement when a future one is already held; the current flag stays on the last version | Three versions, is\_current on the 20 March one only | \[('2026-03-01', '2026-03-10', '0.5000', 0), ('2026-03-10', '2026-03-20', '0.5500', 0), ('2026-03-20', '9999-12-31', '0.6000', 1)\] | PASS |   | \[('2026-03-01', '2026-03-20', '0.5000', 0), ('2026-03-20', '9999-12-31', '0.6000', 1)\] | FAIL |
| C10 | LR-09 | Late vessel change that matches today's record: payee AP00004 from 15 February | AP00004 in force on 20 Feb | payee on 20 Feb is \[None\] | FAIL | DEF-04 | payee on 20 Feb is \[None\] | FAIL |
| C11 | LR-11 | op = D closes the record; the line loaded before keeps its key | Closed from 15 March; T1 still points at the vessel | \[('2025-12-01', '2026-03-15', 0)\]; T1 pays OW-0001 | PASS |   | \[('2025-12-01', '2026-03-15', 0)\]; T1 pays OW-0001 | PASS |
| C12 | LR-11 | A deleted vessel is sent again, exactly as it was before | Open again from 15 March; ticket pays AP00003 | 1 version(s); ticket pays None | FAIL | DEF-05 | 2 version(s); ticket pays AP00003 | PASS |
| C13 | LR-11 | A deleted vessel is sent again with a new name | Open again from 15 March | \[('2025-12-01', '2026-03-05', 'Test Carol'), ('2026-03-15', '9999-12-31', 'Test Carol II')\] | PASS |   | \[('2025-12-01', '2026-03-05', 'Test Carol'), ('2026-03-15', '9999-12-31', 'Test Carol II')\] | PASS |
| C14 | LR-11, LR-08 | op = D arrives late, dated before the latest version started | Nothing in force on 5 March | still in force on: \['2026-02-25'\]; versions \[('2025-12-01', '2026-03-01'), ('2026-03-01', '2026-02-20')\] | FAIL | DEF-14 | still in force on: \['2026-02-25'\]; versions \[('2025-12-01', '2026-03-01'), ('2026-03-01', '2026-02-20')\] | FAIL |
| C15 | LR-15 | A price row whose price is not a number | Rejected with a reason, the other row loads, run ends OK | price rejects: 0; stopped with a traceback: price | FAIL | DEF-15 | price rejects: 0; stopped with a traceback: fish\_ticket | FAIL |
| D. Ticket lines, dates, weights and money |   |   |   |   |   |   |   |   |
| D01 | LR-10 | Dutch Harbor, summer time: delivered 23:30 on 15 March (07:30 UTC on the 16th) | 2026-03-15 | 2026-03-15 | PASS |   | 2026-03-16 | FAIL |
| D02 | LR-10 | Adak, summer time: delivered 22:30 on 15 March (07:30 UTC on the 16th) | 2026-03-15 | 2026-03-15, and 2026-03-16 for one at 00:30 on the 16th | PASS |   | 2026-03-16, and 2026-03-16 for one at 00:30 on the 16th | FAIL |
| D03 | LR-10 | One file with a February amendment first and tonight's delivery after it, either side of the clock change. Tonight's was landed at 00:30 on 16 March | T1 2026-02-10, T2 2026-03-16 | T1 2026-02-10, T2 2026-03-15 | FAIL | DEF-06 | T1 2026-02-11, T2 2026-03-16 | FAIL |
| D04 | LR-10 | The same two rows the other way round: tonight's first. The February one was landed at 23:30 on 28 February, the last day of the old price | T1 2026-02-28 at 0.40 = \$400.00 | 2026-03-01 at 0.5000 = \$500.00 | FAIL | DEF-06 | 2026-03-01 at 0.5000 = \$500.00 | FAIL |
| D05 | LR-12 | Late agreement reprices lines already loaded: 1,000 lb on 15 February goes from 0.40 to 0.45 | \$450.00 | \$450.00 | PASS |   | \$400.00 | FAIL |
| D06 | LR-12 | Late agreement at today's price reprices lines already loaded: 0.40 to 0.50 | \$500.00 | \$400.00 | FAIL | DEF-04 | \$400.00 | FAIL |
| D07 | LR-07, LR-12 | Price corrected for the same effective date after a line was loaded: 0.50 to 0.52 | \$520.00 | \$520.00 | PASS |   | \$500.00 | FAIL |
| D08 | LR-12 | Late vessel change re-points a line already loaded: assignment to AP00001 from 10 March | Ticket of 12 March pays AP00001 | AP00001 | PASS |   | OW-0001 | FAIL |
| D09 | LR-12 | Late plant change re-points lines already loaded: plant renamed from 10 March | Ticket of 12 March points at Dutch Harbor II | Dutch Harbor | FAIL | DEF-10 | Dutch Harbor | FAIL |
| D10 | LR-10, LR-13 | Adak moves to pound scales on 15 March. 1,000 kg delivered on the 14th arrives on the 16th | 2,205 lb, \$882.00 | 1,000 lb, \$400.00 | FAIL | DEF-09 | 2,205 lb, \$882.00 | PASS |
| D11 | LR-05, LR-11 | Plant closed from 15 March. A ticket delivered there on the 14th arrives on the 16th | Loaded | rejected as UNKNOWN\_PLANT, run ABORTED | FAIL | DEF-09 | loaded | PASS |
| D12 | LR-13 | Half pounds round up: 1,000.5 and 1,001.5 lb | 1,001 and 1,002 | 1,001 and 1,002 | PASS |   | 1,000 and 1,002 | FAIL |
| D13 | LR-13 | 50,000 kg at Adak, where the last digits of the factor matter | 110,231 lb | 110,230 lb | FAIL | DEF-12 | 110,230 lb | FAIL |
| D14 | LR-14 | Half cents round up: 1,011 lb at 0.1650 is 166.815 | \$166.82 | \$166.82 | PASS |   | \$166.82 | PASS |

… (35 more rows in the original file)

**Sheet: By requirement**

| Coverage: Longline 3 requirements v1.4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Result is for rc2. "Not met" means at least one case that covers the rule failed on rc2. |   |   |   |   |   |
| No. | Rule | Cases | Passed | Failed | Result and what is behind it |
| LR-01 | UTF-8 files with a header, times in UTC | B01 | 1 | 0 | Met. |
| LR-02 | Each extract sends the cut minute again, whole | A01, A02, A03, B02, B03, B04 | 1 | 5 | Not met: DEF-01. |
| LR-03 | Rows in no promised order | B05 | 1 | 0 | Met. |
| LR-04 | Two identical lines are two charges or moves | B03, B06 | 1 | 1 | Not met: DEF-01. |
| LR-05 | Every row loaded once or rejected with a reason | A01, A02, A03, A12, A15, B04, D11, D16 | 3 | 5 | Not met: DEF-01, DEF-02, DEF-09. Amendments load correctly. Rows are lost at the cut minute. |
| LR-06 | Blank and NULL the same, spaces dropped | B07 | 1 | 0 | Met. |
| LR-07 | A tracked change opens a new version | A04, A05, C01, C02, C03, C04, C05, D07 | 4 | 4 | Not met: DEF-03, DEF-04. |
| LR-08 | One version in force on any day | A14, C14 | 1 | 1 | Not met: DEF-14. No overlaps found. C14, a late delete, leaves an old version in force, as 2.6.4 does. |
| LR-09 | Late rows take their place in history (new) | A04, A05, A06, C06, C07, C08, C09, C10, G10 | 3 | 6 | Not met: DEF-03, DEF-04. |
| LR-10 | business\_date by the plant's own clock (new) | A08, A16, A17, D01, D02, D03, D04, D10 | 3 | 5 | Not met: DEF-06, DEF-09. |
| LR-11 | Delete closes, sending again reopens | C11, C12, C13, C14, D11 | 2 | 3 | Not met: DEF-05, DEF-09, DEF-14. |
| LR-12 | Loaded lines take the new version (new) | A06, A07, A16, D05, D06, D07, D08, D09 | 3 | 5 | Not met: DEF-03, DEF-04, DEF-09, DEF-10. |
| LR-13 | Whole pounds, kilogram factor | A09, A10, D10, D12, D13 | 1 | 4 | Not met: DEF-01, DEF-09, DEF-12. Pounds right. Kilograms out by up to a pound on about one line in three at Adak and Atka, as today. |
| LR-14 | Gross to the cent | A11, D14, D15 | 2 | 1 | Not met: DEF-16. Met in the warehouse. The R-114 view is a cent low on some lines as it is today. |
| LR-15 | Bad rows rejected, limit per feed | A12, C15, E01, E02, E03, E10 | 4 | 2 | Not met: DEF-15, DEF-17. Works for tickets, adjustments and pallets. Both faults are in production too. |
| LR-16 | Restart leaves no trace of the first try | E04, E05, E06, E07, E11 | 2 | 3 | Not met: DEF-08, DEF-18. |
| LR-17 | Placeholder for an unknown vessel (new) | A07, D17, D18 | 2 | 1 | Not met: DEF-03. |
| LR-18 | Counts and the control result | A13, E08, E09 | 1 | 2 | Not met: DEF-07. |
| LR-19 | Views the same the day after an upgrade | A15, D15, F04 | 0 | 3 | Not met: DEF-02, DEF-16. |
| LR-20 | Production can go back inside the window | G08, G09 | 1 | 1 | Not met: PLAN-02. Not met by the runbook as written. Met when the warehouse is restored from a copy taken before migrate (G09). |
| LR-21 | 20,000 pallet rows under 5 minutes | H01, H02 | 2 | 0 | Met on a laptop only. Not shown for production, where 2.6.4 takes 15 to 18 minutes for 20,000 rows and 3.0 was about one and a half times slower than 2.6.4 on the same laptop. |

**Sheet: Defects**

| Defects |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For the developers. Severity is as defined in requirements section 5. "Holds the release" applies the release rule there: an open S1 that production does not already have stops the release unless a work-around has been run and seen to work. |   |   |   |   |   |   |   |   |   |   |   |   |
| To reproduce any of these: unzip Longline\_UAT\_scripts.zip and run  python run\_all.py --keep --only &lt;case&gt;.  The files and the warehouse are then in out/work/3.0.0rc2/&lt;case&gt;. Line numbers are in longline\_3.0.0rc2.py unless it says otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |
| The suggested fixes are only suggestions. They were tried together on a private scratch copy, with the view change: 78 of the 80 build cases then pass. The two left are DEF-16 (view) and DEF-17 (setting). rc2 itself was not changed and the scratch copy is not handed over. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Severity | In | Holds the release? | What is wrong | What happens, and an example | Cause | Cases, rule | Size over the eleven nights | Work-around | Suggested fix | Owner | Wanted by |
| DEF-01 | S1 | 3.0 only | Yes | Rows stamped in the minute the last extract was cut are never loaded | Each extract sends its first minute again, whole, because rows can be stamped in that minute after the last one was cut (LR-02). 3.0 skips the whole minute.<br>Example: ticket lines stamped 2026-02-22 10:00 that first appear in the 23 February file. Of 10 sent, 6 are new and none is loaded. The run … | is\_fresh (line 208) tests &gt; since. It has to be &gt;=. For the two insert-only feeds &gt;= alone would load the resent rows twice: 2.6.4 deletes from the watermark on before it inserts, and that step was not carried over. | A01 A02 A03 A09 B02 B03<br>LR-02, LR-05 | 40 ticket lines, \$520,389, not in R-114 (32 boats)<br>23 adjustments, -\$154,727, not netted<br>105 pallet moves, 210,340 lb, in files thinned to a tenth<br>1 amendment to a held line skipped | None that works. overlap\_minutes = 5 loads adjustments and pallets twice (DEF-11). overlap\_minutes = 1 on the other four feeds only does fix tickets (G02) but leaves adjustments and pallets short. | # is\_fresh<br>return parse\_utc(r\["updated\_at"\]) &gt;= since<br># insert-only feeds, in the first chunk's transaction,<br># before load\_chunk: the file holds its first minute whole<br>first = min(stamps in the file)<br>DELETE FROM target WHERE updated\_at &gt;= first<br># then load every row of the … | D. Novak | rc3, Thu 19 March |
| DEF-02 | S1 | 3.0 only | No, if the view change goes in with migrate | R-114 counts a line twice when it was delivered on the day a price changed | migrate changes eff\_to from the last day in force to the first day not in force. R-114 still uses BETWEEN eff\_from AND eff\_to, so on a changeover day it finds the old price and the new one. R-115 adds up R-114.<br>The release notes list the eff\_to change but do not say that views must change. BI … | View v\_settlement\_lines, last line. Not in the loader. | F04 A15 G04<br>LR-19 | Straight after migrate, before any load: 237 lines twice, \$3,388,518 too high, 103 boats.<br>After the eleven nights: 305 lines, \$4,284,001. | Yes, tested (G04). With the view changed all five views match to the row before and after migrate. | -- views\_for\_3.0.sql in the zip<br>AND p.eff\_from &lt;= f.business\_date<br>AND f.business\_date &lt; p.eff\_to<br>-- instead of<br>AND f.business\_date BETWEEN p.eff\_from AND p.eff\_to | J. Johnston for the view; D. Novak to add it to the release notes | Ready for regression, Thu 19 March |
| DEF-03 | S1 | 3.0 only | Yes | A payee change is missed when the same vendor number moves between payee and lien holder | Boat 71339: on 26 February AP20418 moves from lien\_vendor to payee\_vendor. 3.0 says nothing changed, keeps the old record and pays the owner. Going the other way it keeps paying the lender (C05). | row\_hash (line 103) drops blanks before joining, so (blank, AP20418) and (AP20418, blank) give the same digest. Any value that moves to a neighbouring column does this. | A05 A07 C04 C05<br>LR-07 | 1 boat, 26 lines, \$247,847 to owner OW-1080 that should go to lender AP20418 | None | def row\_hash(values):<br>parts = \[clean(x) for x in values\]   # keep the gaps<br>return sha256(json.dumps(parts).encode()).hexdigest()<br># migrate fills row\_hash with the same function, so any<br># warehouse already migrated with rc2 must be migrated again. | D. Novak | rc3, Thu 19 March |
| DEF-04 | S1 | 3.0 (2.6.4 rejects the row and says so) | Yes | A late agreement is dropped when its price is the same as the current price | PA-26-0338: Dutch Harbor pollock grade 1 at \$0.1725 from 9 February, received 2 March. The price then was \$0.1650, and since 20 February it has been \$0.1725 again. 3.0 compares the row with the latest version, calls it unchanged and leaves 9 to 19 February at \$0.1650. Same for a late vessel change … | load\_dimension, lines 287 to 289: the short cut compares with versions\[-1\] and not with the version that covers the effective date. | A04 A06 C07 C10 D06 G10<br>LR-09, LR-12 | 311 lines, 55 boats, \$124,830 underpaid. The largest of the five late agreements in the period. | None | # delete lines 287-289:<br>#   if latest\["row\_hash"\] == digest: return "unchanged"<br># the test on \`cover\` a few lines down already does it right | D. Novak | rc3, Thu 19 March |
| DEF-05 | S1 | 3.0 only | Yes | A deleted boat that is sent again unchanged stays deleted | Vessel closed on 5 March, sent again from 15 March with the same details. 3.0 says unchanged. Tickets then load against UNKNOWN and R-114 shows no payee. If anything in the record differs it does reopen (C13). Same for a deleted price or plant. | Same short cut as DEF-04: it does not look at is\_current. | C12<br>LR-11 | Did not occur. Two boats were closed in the eleven nights (33150 and 46643) and either could come back. | None | # same fix as DEF-04 | D. Novak | rc3, Thu 19 March |
| DEF-06 | S1 | 3.0 (2.6.4 is wrong on more rows) | No: 2.6.4 is worse. Fix it anyway | One clock offset per plant per file, so dates go wrong either side of a clock change | From 8 March every file that mixes deliveries from before and after the change dates some of them an hour out. Files start with old amendments, so it is mostly the new deliveries: landed 00:30 on 16 March, dated 15 March (D03). | plant\_day, lines 344 and 345, caches utcoffset() of the first row for each plant. The zone can be cached, the offset cannot. | A17 D03 D04<br>LR-10 | None in the files as sent, which end before 8 March. With every date moved on two weeks: 47 ticket lines (\$420,702) and 1 pallet move on the wrong day, \$220 of price difference. 2.6.4 on the same files: 70 lines and 420 moves. | None | on = ts.astimezone(ZoneInfo(p\["tz\_name"\])).date()<br># per row. ZoneInfo() keeps its own cache. The 20,000 row<br># file still took under a second here. | D. Novak | rc3, Thu 19 March |
| DEF-07 | S2 | Both | No | The control result can only ever say BALANCED | In DEF-01, 168 rows go missing over eleven nights and all 66 runs say OK, BALANCED. LR-18 says unchanged means compared and found the same. | Counts.close (line 116) sets unchanged to whatever is left over, so the sum always agrees. Rows skipped by the watermark are counted as unchanged. | A13 E09<br>LR-18 | 168 missing rows reported as unchanged | Compare row counts of file and warehouse by hand after each night (suggested runbook, step 12) | # count unchanged only where a handler returns it, drop<br># close(), and show skipped rows separately:<br># read = inserted + updated + unchanged + rejected + skipped<br># skipped &gt; 0 on a batch not yet finished -&gt; UNBALANCED | D. Novak | rc3, Thu 19 March |
| DEF-08 | S1 | 3.0 only | No, if chunk\_size is raised | After a feed stops part way, the corrected file loads almost nothing | Chunk 1 commits and moves the watermark to the latest time in it. Files are not in time order, so nearly every remaining row is older than that and is skipped when the corrected file is run. The rerun says OK.<br>Production has had to rerun a pallet file on 5 of 60 nights, last on 3 March. | run (line 194) calls advance(chunk) at every commit, with the maximum time of an unsorted chunk. | E05 E06<br>LR-16 | 3 March rebuilt at full size: 15,071 moves, corrected file run, 5,000 held, 10,071 lost. Same after a dropped connection (E06). | Yes, tested (G03): chunk\_size = 50000 makes each file one commit. The pallet table is then locked for the whole load again, as now. | # fix together with DEF-01. Move the watermark once, in the<br># last chunk's transaction:<br>if start + size &gt;= len(fresh):<br>self.advance(fresh)<br># with the delete in DEF-01 a restart then begins clean | D. Novak | rc3, Thu 19 March |
| DEF-09 | S1 | 3.0 only | Yes | Tickets and moves use the plant record of today, not of the day of delivery | Adak changes to pound scales on 15 March. 1,000 kg delivered on the 14th arrives on the 16th and loads as 1,000 lb, \$400, not 2,205 lb, \$882 (D10). A ticket from the last day of a plant that has since closed is rejected, and can stop the feed (D11). | plant\_day, line 341: is\_current=1 where 2.6.4 looks up the date. | A16 D10 D11<br>LR-10, LR-13 | 4 pallet moves point at the wrong Seattle record after its rename on 25 February. No money. A change of unit or a closure has not happened since January, so this is rare but large when it does. | None | for p in all versions of the plant, by eff\_from:<br>on = date of ts in p\["tz\_name"\]<br>if p\["eff\_from"\] &lt;= on &lt; p\["eff\_to"\]: return p, on<br>raise RowReject("UNKNOWN\_PLANT") | D. Novak | rc3, Thu 19 March |
| DEF-10 | S2 | Both (new rule) | No | A late plant change does not re-point ticket lines already loaded | Plant renamed from 10 March, row received on the 15th. A ticket of 12 March keeps the old plant record. | repoint (line 317) handles vessel and price only. | D09<br>LR-12 | None | None needed for money | elif self.name == "plant":<br>UPDATE fact\_fish\_ticket SET plant\_sk=?<br>WHERE plant\_code=? AND business\_date&gt;=? AND business\_date&lt;? | D. Novak | rc3, Thu 19 March |
| DEF-11 | S1 | 3.0 only | No: leave it at 0 | overlap\_minutes loads adjustments and pallet moves twice | The setting was offered as the way to pick up late-stamped rows. With 5 on all feeds the missing rows come in, and so do rows already held from those minutes. | run (line 178) reads back, but nothing removes what is already there for insert-only feeds. | G01<br>Release rule | 17 adjustments twice, -\$155,119, and 77 pallet moves | Yes: leave overlap\_minutes at 0, as delivered (all A cases were run that way) | # the delete in DEF-01 cures this. Until then say in the<br># release notes: not for settlement\_adj or pallet\_move. | D. Novak | rc3, Thu 19 March |
| DEF-12 | S1 | Both | No: in production now | The kilogram factor is cut short: 2.2046 and not 2.20462262 | 50,000 kg is 110,231 lb and loads as 110,230. Adak and Atka only. | Line 31 here, line 24 in 2.6.4. | A10 D13<br>LR-13 | 26 of 88 lines a pound low, \$10.67 in all | None | KG\_TO\_LB = Decimal("2.20462262") | D. Novak | rc3, Thu 19 March |
| DEF-13 | S1 | 2.6.4 only. Production has it today | No: 3.0 does not have it | 2.6.4 drops the last adjustments and moves of a night the night after | It deletes everything from the watermark on, expecting the next file to send it again. But the watermark is the last row's time and the next file starts where the extract was cut, usually 10:00. If the last row was stamped at 08:38 it is deleted and never comes back. Nothing is reported. | 2.6.4, line 106: DELETE ... WHERE updated\_at &gt;= watermark. | B04 A02 A03 on 2.6.4<br>LR-05 | 4 adjustments, -\$47,569, and 6 pallet moves in the eleven nights. The run log shows 27 more adjustments went the same way from 5 January to 21 February. | Compare the ledger with the warehouse before each settlement. See the sheet Missing adjustments. | # for 3.0: do not copy this when fixing DEF-01.<br># for 2.6.4, if it is to be patched:<br>first = min(r\["updated\_at"\] for r in rows)<br>DELETE ... WHERE updated\_at &gt;= first | Data Platform for the check; D. Novak to say if 2.6.4 is patched | Check by Mon 23 March |
| DEF-14 | S2 | Both | No | A late delete leaves the older record in force | Boat with versions from 1 December and 1 March; deleted as of 20 February. It should have no record from that day. 20 to 28 February stays open and the March version ends before it starts. | load\_dimension, lines 272 to 277, only closes the latest version. | C14<br>LR-11 | None | None | # close the version that covers the date, and end every<br># version that starts on or after it on its own start date | D. Novak | rc3, Thu 19 March |
| DEF-15 | S2 | Both | No | A price that is not a number stops the night | price\_per\_lb = "0.5x". 3.0 stops with a traceback and the feeds after it do not run. If no ticket is affected yet, the bad price is stored and the ticket load stops instead. LR-15 asks for a reject. | load\_dimension does not check price\_per\_lb. | C15<br>LR-15 | None | Correct the file and run the night again | if self.name == "price":<br>try: Decimal(clean(r\["price\_per\_lb"\]) or "")<br>except InvalidOperation: raise RowReject("BAD\_PRICE") | D. Novak | rc3, Thu 19 March |
| DEF-16 | S1 | Both. In the view, not the loader | No: in production now | R-114 can be one cent below the warehouse | 1,011 lb at \$0.1650 is \$166.815. The warehouse holds \$166.82, R-114 shows \$166.81, because the view multiplies in floating point. | View v\_settlement\_lines. | D15<br>LR-14 | 742 of 7,825 lines, \$7.42 in all | None needed | ROUND(f.weight\_lb \* CAST(p.price\_per\_lb AS REAL) + 0.000001, 2)<br>-- change after the cutover comparison, not with it | J. Johnston | Thu 30 April |
| DEF-17 | S3 | Both. Setting | No | max\_reject\_pct for price is 100, so a price file can never stop the feed | It was set that high because 2.x rejected every late agreement. 3.0 does not, so a file that is all bad now passes as OK. | feeds.json | E10<br>LR-15 | None | Look at rejects for price each morning | "max\_reject\_pct": 50.0 for price, say. Nightly price files have 1 to 7 rows, so 2.0 would stop on any one reject. | D. Novak, R. Hughes to agree the figure | rc3, Thu 19 March |
| DEF-18 | S2 | 3.0 only | No | Running a finished file again can end in ABORTED | A finished file of 100 rows had one with an unreadable updated\_at, rejected the first time. Run again, that row is the only one not skipped, so rejects are 100% and the run is ABORTED and lists it twice. Nothing in the fact table changes. | is\_fresh (line 211) lets such rows through; run works out the percentage on the rows left. | E11<br>LR-16 | None | Ignore it if the first run was OK | # cured by the "already finished" test in DEF-01 | D. Novak | rc3, Thu 19 March |

**Sheet: 2.6.4 v 3.0**

| Where 2.6.4 and 3.0.0rc2 come out differently over the eleven nights |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same snapshot, same files, 23 February to 5 March. Dollars and pounds are 3.0 minus 2.6.4, except where the row says otherwise. Settlement adjustments are negative when they are charges, so a missing charge shows as plus. |   |   |   |   |   |   |   |
| Check on the 2.6.4 side: the replay gives the same read, inserted, updated, unchanged and rejected counts as the production run log on all 55 runs of the five complete feeds. Pallet files are thinned to about one row in ten. |   |   |   |   |   |   |   |
| Difference | Where it shows | Rows | Dollars | Pounds | Which is right | What it means | Log no. |
| 2.6.4 is right |   |   |   |   |   |   |   |
| Ticket lines stamped in the minute the last extract was cut | fact\_fish\_ticket, R-102, R-114, R-115 | 40 | -520164 | -1344260 | 2.6.4 | Missing on 3.0. The boats would not be paid for these lines. Worth \$520,389 at the right prices; the figure here is what R-114 shows on 2.6.4. | DEF-01 |
| Settlement adjustments stamped in that minute | fact\_settlement\_adj | 23 | 154727 |   | 2.6.4 | Missing on 3.0. These are charges, so the boats would be overpaid by this much. | DEF-01 |
| Pallet moves stamped in that minute | fact\_pallet\_move | 105 |   | -210340 | 2.6.4 | Missing on 3.0. The test files hold about one pallet row in ten, so expect about ten times this in production. | DEF-01 |
| Ticket lines that R-114 shows twice, at the old and the new price | R-114, R-115 | 305 | 4,284,001.13 | 12011392 | 2.6.4 | On 3.0 with the views as they are today. Tables are right, the report is not. Includes history from 20 January. | DEF-02 |
| Payee change ignored: lien holder became payee (vessel 71339) | dim\_vessel, R-114, R-115 | 26 | 247847 |   | 2.6.4 | Same total, wrong hands: 3.0 pays the owner, OW-1080. The vessel record says lender AP20418 from 26 February. Dollars are the amount going to the wrong payee. | DEF-03 |
| Pallet moves that point at the plant record of the day after (Seattle, renamed 25 February) | fact\_pallet\_move | 4 |   |   | 2.6.4 | No money or weight in these. | DEF-09 |
| 3.0 is right |   |   |   |   |   |   |   |
| Late price agreements applied by 3.0, rejected by 2.6.4 (KCO cod 1, AKU opilio 1, KOD cod 2, SDP pollock 1) | dim\_price, fact\_fish\_ticket, R-114, R-115 | 185 | 22064.8 |   | 3.0 | Net figure. Three agreements go up and SDP comes down. See 'Dollars by boat'. |   |
| Ticket lines that move back a day to the plant's own date | fact\_fish\_ticket, R-102, R-114 | 85 | -152.02 |   | 3.0 | Dollars are for the four of them that cross a price change. All eleven nights are before the 8 March clock change; after it see DEF-06. |   |
| Pallet moves that move back a day | fact\_pallet\_move | 417 |   |   | 3.0 | Date only. |   |
| Half pounds: 2.6.4 rounds half of them down | fact\_fish\_ticket, R-102, R-114, R-115 | 296 | 140.82 | 296 | 3.0 | One pound a line. |   |
| Tickets for boats not yet received (30430 and 43662) | dim\_vessel, R-114, R-115 | 4 | 30034.6 |   | 3.0 | 2.6.4 leaves these on the UNKNOWN vessel, so R-114 shows no payee at all. Dollars are the value of the lines. |   |
| Last adjustments of a night, dropped the night after when nothing is stamped at the cut | fact\_settlement\_adj | 4 | -47568.5 |   | 3.0 | Missing on 2.6.4, in production today. These are charges, so the boats are overpaid. | DEF-13 |
| Last pallet moves of a night, the same way | fact\_pallet\_move | 6 |   | 11684 | 3.0 | Missing on 2.6.4, in production today. Thinned file. | DEF-13 |
| Neither is right: no difference between the two, both wrong. Dollars and pounds are what is missing. |   |   |   |   |   |   |   |
| Late agreement PA-26-0338 (DUT pollock 1, \$0.1725 from 9 February): not applied by either | dim\_price, fact\_fish\_ticket, R-114, R-115 | 311 | 124830 |   | Neither | 2.6.4 rejects it and says so. 3.0 drops it and calls the row unchanged. | DEF-04 |
| Adak and Atka weights: the kilogram factor is cut to 2.2046 | fact\_fish\_ticket, R-102, R-114, R-115 | 26 | 10.67 | 26 | Neither | Loaded lines in the eleven nights only. | DEF-12 |
| R-114 total, step by step |   |   |   |   |   |   |   |
| Step |   |   | Dollars |   |   |   |   |
| R-114 on 2.6.4 after the eleven nights |   |   | 91,065,192.84 |   |   |   |   |
| Ticket lines missing on 3.0 (DEF-01) |   |   | -520164 |   |   |   |   |
| Lines counted twice on 3.0 (DEF-02) |   |   | 4,284,001.13 |   |   |   |   |
| Late agreements applied by 3.0 |   |   | 22064.8 |   |   |   |   |
| Plant's own date moves a line across a price change |   |   | -152.02 |   |   |   |   |
| Half pounds |   |   | 140.54 |   |   |   |   |
| R-114 on 3.0 after the eleven nights |   |   | 94,851,083.72 |   |   |   |   |
| Put back the missing lines (DEF-01) |   |   | 520389 |   |   |   |   |
| Take out the second copies (DEF-02) |   |   | -4,284,001.13 |   |   |   |   |
| Apply agreement PA-26-0338 (DEF-04) |   |   | 124830 |   |   |   |   |
| Kilogram factor (DEF-12) |   |   | 10.69 |   |   |   |   |
| One amended line not reloaded (DEF-01) |   |   | 0.17 |   |   |   |   |
| Cents lost in the R-114 view (DEF-16) |   |   | 6.62 |   |   |   |   |
| R-114 as it should be |   |   | 91,212,318.96 |   |   |   |   |
| Check: total read straight from R-114 on 3.0, and from the yardstick |   |   | 0 | "-" means both agree to the cent |   |   |   |
| The ticket lines behind these figures are in compare\_ticket\_lines.csv, written each time the scripts are run. |   |   |   |   |   |   |   |

**Sheet: Dollars by boat**

| For Settlement: what R-114 shows today, and what it should show |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deliveries 20 January to 5 March, as loaded by 2.6.4, which is what production has. One row for each boat and payee. This is the part of the 25 March interim run that can be worked out now; anything that arrives after 5 March is not in it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plus means the boat is owed more than R-114 shows. The five agreements were rejected by 2.6.4 as LATE\_EFFECTIVE and need keying by hand on 25 March, unless Settlement has already done so. Use the vessel number: there are two boats called Unimak Venture. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vessel | Name | Pay to | R-114 today | PA-26-0338<br>Dutch Harbor pollock 1 | PA-26-0351<br>Akutan opilio 1 | PA-26-0344<br>King Cove cod 1 | PA-26-0365<br>Kodiak cod 2 | PA-26-0357<br>Sand Point pollock 1 | Rounding and dates | R-114 should be | Owed to the boat | Charges missing from the warehouse | Note |
| 41221 | Morning Trader | OW-1844 | 950032 | 4709.61 | 1810 | 0 | 0 | 0 | 0.55 | 956552 | 6520.16 |   |   |
| 62384 | Stormy Explorer | OW-1100 | 400534 | 6182.5 | 0 | 0 | 0 | 0 | 0.53 | 406717 | 6183.03 |   |   |
| 41719 | Morning Hope | AP21731 | 768965 | 4832.84 | 0 | 152.52 | 0 | 0 | 4.12 | 773954 | 4989.48 |   |   |
| 31313 | Golden Lady | AP21620 | 391901 | 0 | 4879.8 | 0 | 0 | 0 | 0.87 | 396782 | 4880.67 |   |   |
| 44313 | Island Pride | AP25129 | 555749 | 4618.99 | 0 | 0 | 0 | 0 | 1.45 | 560370 | 4620.44 |   |   |
| 21282 | Pacific Venture | OW-1458 | 523507 | 4525.46 | 0 | 0 | 0 | 0 | 0.05 | 528032 | 4525.51 |   |   |
| 55182 | Gulf Hunter | OW-1175 | 492536 | 4475.53 | 0 | 0 | 0 | 0 | 0.39 | 497011 | 4475.92 |   |   |
| 41093 | Arctic Venture | AP24217 | 630458 | 4460.42 | 0 | 0 | 0 | 0 | 0.9 | 634919 | 4461.32 |   |   |
| 67162 | Polar Explorer | AP25883 | 333394 | 4135.37 | 0 | 0 | 0 | 0 | 0.37 | 337530 | 4135.74 |   |   |
| 71339 | Unimak Venture | OW-1080 | 713711 | 3240.4 | 0 | 173.12 | 0 | 0 | 0.94 | 717126 | 3414.46 |   |   |
| 23660 | Norse Hope | OW-1886 | 803394 | 3241.19 | 0 | 0 | 0 | 0 | 4.35 | 806640 | 3245.54 |   |   |
| 57688 | Unimak Lady | OW-1771 | 275386 | 3140.21 | 0 | 0 | 0 | 0 | 0.04 | 278527 | 3140.25 |   |   |
| 45122 | Shelikof Trader | OW-1439 | 518558 | 2945.3 | 0 | 0 | 0 | 0 | 0.19 | 521504 | 2945.49 |   |   |
| 27751 | Gulf Pride | OW-1524 | 429643 | 2897.39 | 0 | 0 | 0 | 0 | 4.28 | 432544 | 2901.67 |   |   |
| 65538 | Aleutian Venture | OW-1508 | 574179 | 2853.64 | 0 | 0 | 0 | 0 | 1.04 | 577034 | 2854.68 |   |   |
| 39443 | Island Star | OW-1592 | 601102 | 2731.48 | 0 | 0 | 0 | 0 | 3.73 | 603837 | 2735.21 |   |   |
| 35210 | Stormy Hunter | OW-1519 | 382792 | 2730.99 | 0 | 0 | 0 | 0 | 0.55 | 385523 | 2731.54 |   |   |
| 49441 | Aleutian Hunter | OW-1820 | 697751 | 2707.15 | 0 | 0 | 0 | 0 | 3.76 | 700462 | 2710.91 |   |   |
| 23424 | Island Hope | OW-1841 | 404265 | 0 | 2632.3 | 0 | 0 | 0 | 3.94 | 406902 | 2636.24 |   |   |
| 33101 | Morning Dawn | AP23295 | 644346 | 2560.39 | 0 | 0 | 0 | 0 | 0.02 | 646907 | 2560.41 |   |   |
| 58522 | Northern Hunter II | OW-1041 | 458305 | 2539.92 | 0 | 0 | 0 | 0 | 0.97 | 460846 | 2540.89 |   |   |
| 27361 | Bering Leader | OW-1867 | 505296 | 2523.13 | 0 | 0 | 0 | 0 | 0.22 | 507819 | 2523.35 |   |   |
| 49670 | Western Dawn | OW-1069 | 407765 | 2521.53 | 0 | 0 | 0 | 0 | 0.03 | 410286 | 2521.56 |   |   |
| 61066 | Morning Queen | OW-1859 | 1,016,333.14 | 2419.89 | 0 | 0 | 91.34 | 0 | 5.08 | 1,018,849.45 | 2516.31 |   |   |
| 25234 | Unimak Fury | AP20605 | 275720 | 0 | 2399 | 0 | 0 | 0 | 0.6 | 278119 | 2399.6 |   |   |
| 58261 | Island Challenger | AP22221 | 415004 | 2397.36 | 0 | 0 | 0 | 0 | 0.02 | 417402 | 2397.38 |   |   |
| 62726 | Polar Venture II | OW-1141 | 368163 | 2311.26 | 0 | 0 | 0 | 0 | 3.81 | 370478 | 2315.07 |   |   |
| 69508 | Ocean Hope | OW-1077 | 435137 | 0 | 2169.4 | 0 | 0 | 0 | 0.17 | 437306 | 2169.57 |   |   |
| 73164 | Ocean Lady | OW-1309 | 314447 | 2035.79 | 0 | 0 | 0 | 0 | 4.05 | 316486 | 2039.84 |   |   |
| 40591 | Island Venture | AP24721 | 370118 | 2036.28 | 0 | 0 | 0 | 0 | 3.45 | 372158 | 2039.73 |   |   |
| 34153 | Polar Viking | AP28559 | 508302 | 1975.39 | 0 | 0 | 0 | 0 | 3.89 | 510282 | 1979.28 |   |   |
| 30166 | Aleutian Explorer | OW-1848 | 543932 | 1958.7 | 0 | 0 | 0 | 0 | 7.37 | 545898 | 1966.07 |   |   |
| 57160 | Aleutian Viking | OW-1345 | 369110 | 1918.23 | 0 | 0 | 0 | 0 | 0.82 | 371029 | 1919.05 |   |   |
| 56260 | Norse Venture | OW-1043 | 718934 | 1907.37 | 0 | 0 | 0 | 0 | 0.97 | 720842 | 1908.34 |   |   |
| 30353 | Western Fury | OW-1361 | 558664 | 1897.64 | 0 | 0 | 0 | 0 | 0.95 | 560563 | 1898.59 |   |   |
| 41332 | Pacific Viking | OW-1494 | 266763 | 1874.16 | 0 | 0 | 0 | 0 | 0.01 | 268637 | 1874.17 | -32392.9 | Charge dropped by 2.6.4, see next sheet. Boat overpaid unless it is put back. |
| 70237 | Northern Leader | OW-1201 | 434910 | 0 | 1817 | 0 | 0 | 0 | 4.03 | 436731 | 1821.03 |   |   |
| 51888 | Silver Hope | OW-1991 | 249720 | 0 | 1763.4 | 0 | 0 | 0 | 0.92 | 251484 | 1764.32 |   |   |
| 27128 | Golden Challenger | OW-1277 | 456964 | 0 | 2024.4 | 0 | 0 | -293.57 | 0.55 | 458695 | 1731.38 |   |   |
| 72267 | Unimak Rover | AP20737 | 447617 | 1720.86 | 0 | 0 | 0 | 0 | 0.2 | 449338 | 1721.06 |   |   |
| 51803 | Kodiak Dawn | OW-1420 | 556296 | 1703.68 | 0 | 0 | 0 | 0 | 1.2 | 558001 | 1704.88 |   |   |
| 41750 | Norse Maid | OW-1881 | 515254 | 1631.21 | 0 | 0 | 0 | 0 | 4.03 | 516889 | 1635.24 |   |   |
| 55212 | Norse Fury | AP29392 | 399091 | 1620.78 | 0 | 0 | 0 | 0 | -49.37 | 400662 | 1571.41 |   |   |
| 42784 | Gulf Queen | AP27441 | 986515 | 1518.58 | 0 | 0 | 0 | 0 | 0.62 | 988034 | 1519.2 |   |   |
| 73729 | Aleutian Maid | OW-1214 | 301947 | 1496.98 | 0 | 0 | 0 | 0 | 0.35 | 303444 | 1497.33 |   |   |
| 41035 | Arctic Leader | OW-1100 | 527638 | 1465.01 | 0 | 0 | 0 | 0 | 4.31 | 529108 | 1469.32 |   |   |
| 65268 | Shelikof Hope | OW-1782 | 332199 | 1388.72 | 0 | 0 | 0 | 0 | 0.2 | 333588 | 1388.92 |   |   |
| 38706 | Gulf Venture | OW-1182 | 634745 | 1374.19 | 0 | 0 | 0 | 0 | 0.33 | 636119 | 1374.52 |   |   |
| 46528 | Stormy Venture | OW-1053 | 408399 | 1361.99 | 0 | 0 | 0 | 0 | 0.45 | 409761 | 1362.44 |   |   |
| 41195 | Kodiak Rover | OW-1171 | 420911 | 1295.97 | 0 | 0 | 0 | 0 | 0.41 | 422207 | 1296.38 |   |   |
| 67334 | Shelikof Rover | AP21237 | 548164 | 1279.11 | 0 | 0 | 0 | 0 | 3.52 | 549446 | 1282.63 | -454.16 | Charge dropped by 2.6.4, see next sheet. Boat overpaid unless it is put back. |
| 32044 | Island Mariner | OW-1519 | 632372 | 1623.72 | 0 | 0 | 0 | -348.57 | 0.54 | 633648 | 1275.69 |   |   |
| 34548 | Unimak Challenger | OW-1017 | 268357 | 0 | 0 | 0 | 0 | -1245.01 | 0 | 267112 | -1245.01 |   |   |
| 36338 | Golden Leader | OW-1119 | 738617 | 1795.69 | 0 | 0 | 0 | -569.36 | 0.48 | 739844 | 1226.81 |   |   |
| 62825 | Silver Wind | AP22677 | 329961 | 1124.4 | 0 | 0 | 0 | 0 | 0.2 | 331086 | 1124.6 |   |   |
| 44284 | Western Challenger | OW-1749 | 470780 | 1033.77 | 0 | 0 | 0 | 0 | 1 | 471814 | 1034.77 |   |   |

… (117 more rows in the original file)

**Sheet: Missing adjustments**

| Settlement adjustments that 2.6.4 drops (DEF-13) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2.6.4 deletes the last adjustment of a night on the following night, unless something was also stamped in the minute the extract was cut. It happens about every second night and nothing is reported. It affects the 25 March run whatever is decided about 3.0. |   |   |   |   |   |   |   |
| Known from the test files |   |   |   |   |   |   |   |
| Night loaded | Vessel | Type | Amount | Memo | Posted | Stamped (UTC) | What to do |
| 2026-02-23 | 41490 | ADVANCE | -9595.39 | cash advance 76421 | 2026-02-23 | 2026-02-23 08:38 | Not in fact\_settlement\_adj after the next load. Take it from the ledger. |
| 2026-02-26 | 28264 | FUEL | -5126.12 | fuel dock 30104 | 2026-02-26 | 2026-02-26 09:39 | Not in fact\_settlement\_adj after the next load. Take it from the ledger. |
| 2026-02-28 | 67334 | DOCK | -454.16 | moorage 31381 | 2026-02-28 | 2026-02-28 07:47 | Not in fact\_settlement\_adj after the next load. Take it from the ledger. |
| 2026-03-03 | 41332 | ADVANCE | -32392.9 | cash advance 46341 | 2026-03-03 | 2026-03-03 09:09 | Not in fact\_settlement\_adj after the next load. Take it from the ledger. |
| Total |   |   | -47568.5 |   |   |   |   |
| Earlier nights, from the production run log and the snapshot |   |   |   |   |   |   |   |
| The run log says how many rows each night inserted; the snapshot shows how many of them are still there. On these 27 nights one row went and nothing in the cut minute replaced it. The amounts are not in anything I was given. The average adjustment is about -\$6,640, so 27 of them would be about … |   |   |   |   |   |   |   |
| Night loaded | Inserted | Still held | Last row held is stamped | What to do |   |   |   |
| 2026-01-05 | 34 | 33 | 2026-01-05 09:14 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-06 | 38 | 37 | 2026-01-06 08:25 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-07 | 33 | 32 | 2026-01-07 05:57 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-09 | 44 | 43 | 2026-01-09 08:45 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-10 | 28 | 27 | 2026-01-10 08:43 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-11 | 27 | 26 | 2026-01-11 08:40 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-14 | 34 | 33 | 2026-01-14 08:48 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-20 | 39 | 38 | 2026-01-20 08:54 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-21 | 37 | 36 | 2026-01-21 08:43 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-23 | 34 | 33 | 2026-01-23 09:15 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-24 | 33 | 32 | 2026-01-24 08:51 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-28 | 31 | 30 | 2026-01-28 07:40 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-29 | 40 | 39 | 2026-01-29 08:31 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-30 | 29 | 28 | 2026-01-30 08:59 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-01-31 | 38 | 37 | 2026-01-31 09:33 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-02 | 40 | 39 | 2026-02-02 08:15 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-03 | 40 | 39 | 2026-02-03 07:25 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-06 | 36 | 35 | 2026-02-06 08:40 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-07 | 31 | 30 | 2026-02-07 08:58 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-09 | 47 | 46 | 2026-02-09 08:45 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-10 | 38 | 37 | 2026-02-10 08:34 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-12 | 32 | 31 | 2026-02-12 07:46 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-13 | 33 | 32 | 2026-02-13 07:56 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-16 | 40 | 39 | 2026-02-16 09:15 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-17 | 27 | 26 | 2026-02-17 08:42 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-19 | 45 | 44 | 2026-02-19 07:38 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |
| 2026-02-21 | 40 | 39 | 2026-02-21 08:30 | Compare the ledger with the warehouse for rows stamped after this time, up to 10:00 UTC |   |   |   |

**Sheet: Cutover plan**

| The cutover plan: options and runbook |   |   |   |   |
|---|---|---|---|---|
| What testing says about the plan of 12 March, and a suggested runbook for 11 April. |   |   |   |   |
| Options |   |   |   |   |
| Option | Verdict | Why | Tested | Cases |
| A | No | All six feeds on 14 March on rc2. Five S1 faults have no work-around, so the release rule stops it. Load-path fixes take 5 working days and regression 3, so nothing can be ready for the 14th. | Eleven nights on rc2 as delivered: \$520,389 of ticket lines missing, \$247,847 to the wrong payee, \$124,830 of one late agreement dropped without a word. R-114 \$3.39 million too high from the moment of migrate if the view is not changed. | A01 to A17, F04 |
| B | No, on any date | Two releases cannot share one warehouse. migrate changes how time marks and end dates are written, 2.6.4 does not understand either, and it says OK. It also puts on 3.0 first the two feeds that have no work-around for DEF-01. | First night: 102 of 175 ticket rows not loaded, \$1.10 million. After eleven nights 97 lines (\$992,128) missing and 239 lines twice in R-114. With the view changed, 97 missing and 51 more loaded but not shown in R-114. Still fails with the suggested fixes in, because the fault is in mixing the two. | G05 G06 G07 |
| C | Yes: Saturday 11 April, on rc3 | The first open window after rc3 can be built (19 March) and regression finished (24 March). 21 March is too early, 28 March is in the freeze, 4 April is closed. 18 April is the fallback, two days before final settlement data locks. | Needs LL-APP02 kept to 30 April, \$11,400. Without that there is nothing to run the nightly load on from 31 March to 11 April, and nothing to go back to. |   |
| Faults in the plan and runbook |   |   |   |   |
| No. | Where | What is wrong | What it would do | Put right by |
| PLAN-01 | Options, B | See above | See above | Arthur Greene: drop option B |
| PLAN-02 | Runbook step 9 | Goes back by pointing the scheduler at LL-APP02 and running 2.6.4 on the warehouse that has been migrated. | After two nights: 102 ticket lines, 24 adjustments and 681 pallet moves (thinned) short, R-114 \$2.3 million too high. 2.6.4 says OK each time (G08). Restoring first works (G09). | Suggested runbook, step 13 |
| PLAN-03 | Runbook, between steps 2 and 4 | No backup is taken before migrate. The nightly one is at 00:30: Saturday's is from before the Saturday load, Sunday's is from after migrate. | Nothing clean to restore from. Going back would lose a night or bring back the migrated warehouse. | Suggested runbook, step 3 |
| PLAN-04 | Runbook, after step 4 | No step for the R-114 view change, and nobody compares the reports before and after. | R-114 and R-115 wrong from 18:30 on the Saturday (DEF-02). | Suggested runbook, steps 4, 8 and 9 |
| PLAN-05 | Runbook step 8 | Relies on the control result, which can only say BALANCED on rc2 (DEF-07). | The night passes with rows missing. | Suggested runbook, step 12 |
| PLAN-06 | Options C, Hosts | C does not say that LL-APP02 has to stay. 2.6.4 may not be installed on LL-APP07. | No nightly load from 31 March to 11 April, and no way back on the night. | Extension request by noon, Friday 13 March |
| PLAN-07 | Not in the plan | Late agreements that 2.6.4 has rejected do not load by themselves after cutover. They were sent once and the files are purged after 7 days. | Five so far. Final settlement would still be short of them, or Settlement keys them and 3.0 pays them again later. | Suggested runbook, step 15. Tested: four of five load on rc2 (G10), all five with DEF-04 fixed |
| PLAN-08 | Hosts, NAS-LAND | Landing files are kept 7 days. | After 18 April 2.6.4 can no longer catch up from a restored copy, so going back is not practical from then on. | Operations: keep landing files from 11 April to 30 April |
| PLAN-09 | Runbook step 8, 02:45 | Assumes the first night is done in 40 minutes. No one has run 3.0 at production volume on production equipment. | The laptop says nothing about this: 2.6.4 takes half a second for 20,000 rows here and 15 to 18 minutes in production. | Time a 20,000 row pallet file on the regression environment |
| PLAN-10 | Scheduler | To be checked, not a finding. Every extract in the files runs to 10:00 UTC, which was 02:00 in Seattle until 8 March and is 03:00 now. The load starts at 02:05 Seattle time. | If the extracts are cut by UTC, since 8 March the load starts before its files are ready. | Operations to confirm the loads from 9 March on had full files |
| Runbook draft 2, step by step |   |   |   |   |
| Step | Verdict | As written | Comment |   |
| 1 | Keep | 17:30 Confirm the Saturday load finished |   |   |
| 2 | Keep | 18:00 Pause the scheduler | Take the backup straight after this (PLAN-03). |   |
| 3 | Keep | 18:10 Copy feeds.json and 3.0 to LL-APP07 | feeds.json with the settings that were regression-tested. |   |
| 4 | Move later | 18:30 Run migrate | Not before the backup is confirmed. Ran cleanly on the snapshot; refuses a second run; leaves the warehouse as it was if it fails (F01 to F03). |   |
| 5 | Keep | 18:40 Status: schema 3, six watermarks |   |   |
| 6 | Keep, later | 18:50 Point the scheduler at LL-APP07 | After the view change and the report comparison (PLAN-04). |   |
| 7 | Keep | 02:05 First night on 3.0 |   |   |
| 8 | Change | 02:45 Six feeds OK and BALANCED | Count rows as well (PLAN-05). |   |
| 9 | Replace | 03:15 Point back at LL-APP02 and rerun on 2.6.4 | Restore first (PLAN-02). |   |
| 10 | Keep | 05:30 Tell Settlement, Inventory and BI |   |   |
| Suggested runbook for Saturday 11 April |   |   |   |   |
| Step | Time | Action | Check before going on | Who |
| 1 | Sat 17:30 | Confirm the Saturday 02:05 load finished on 2.6.4 | All six feeds OK | Operations |
| 2 | 18:00 | Pause the scheduler on LL-APP02 | No load running | Operations |
| 3 | 18:05 | Back up DW-PROD1 and label it "before Longline 3.0". Keep it to 30 April | Backup reported complete. Do not go on without it. Its duration is not in the plan; a restore takes 50 minutes | J. Sims |
| 4 | 19:15 | Save the five views: row counts and totals | Saved where step 9 can read them | J. Johnston |
| 5 | 19:30 | Copy feeds.json and the approved rc3 to LL-APP07 | Same files as passed regression | D. Novak |
| 6 | 19:45 | Run migrate (about four minutes) | "warehouse migrated to schema 3" | D. Novak |
| 7 | 19:55 | longline status | Schema 3, six watermarks ending in Z | D. Novak |
| 8 | 20:00 | Put in the R-114 view change | View created | J. Johnston |
| 9 | 20:15 | Compare the five views with step 4 | Same rows, same totals to the cent. If not, go to step 13 | J. Johnston |
| 10 | 20:45 | Point the scheduler at LL-APP07 | Next run shown as 02:05 | Operations |
| 11 | Sun 02:05 | First night on 3.0 |   | Scheduler |
| 12 | 02:45 | Check the night. Go or go back by 03:15; 04:15 is the last safe moment | Six feeds OK. For tickets, adjustments and pallets: every row in the file is in the warehouse or in ctl\_reject. R-114 has no ticket line twice | Operations, Data Platform |
| 13 | Only to go back: by 04:15 | Pause the scheduler. Restore the step 3 backup (50 minutes; it brings the old view back too). Point at LL-APP02. Run Sunday's night on 2.6.4 (median 13 minutes, longest 19 without a rerun) | Schema 2. Six feeds OK. R-114 for days before the cutover as in step 4 | J. Sims, Operations |
| 14 | 05:30 | Tell Settlement, Inventory and BI. Close the change |   | A. Greene |
| 15 | Mon 13 April | Load the late agreements 2.6.4 rejected up to the cutover, as one price file with a fresh updated\_at. First agree with Settlement which have already been paid by hand | Each in force from its own date. R-114 moves by the amount Settlement expects | Data Platform, L. Austin |

## Longline\_3.0\_rc2\_Test\_Report.docx

[Open the file](output/Longline_3.0_rc2_Test_Report.docx) · Word document, 42 KB

For Change Board, Thursday 12 March 2026, 14:00. From Data Platform, Skerry Pacific Seafoods.

[TABLE]

#### Why rc2 cannot go

We loaded a copy of the warehouse with eleven nights of real files (23 February to 5 March), once with each version, and added made-up cases for what those nights did not contain. Of 80 checks, rc2 passed 42 and failed 38. The present version fails 21 of the same 38.

Seven of the faults are new in 3.0 and make money, weight or payee come out wrong with no warning. Every night reported OK. The release rule allows such a fault only if a work-around has been run and seen to work. **Five have none**, and one would be enough to stop the release.

| **What goes wrong in rc2 (number in the log)**                                                                                     | **What it came to**                                                                                              | **Work-around**                                                               |
|------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| **Rows are lost.** Anything entered in the minute when one night's file ends and the next begins is never loaded. (DEF-01)         | \$520,389 of catch missing from R-114, 32 boats. \$154,727 of charges to boats missing too.                      | None. The setting suggested for it loads \$155,119 of charges twice.          |
| **Wrong payee.** A lender who was on record as lien holder becomes the payee, and 3.0 does not notice. (DEF-03)                    | \$247,847 to the owner and not the lender, on one boat (71339).                                                  | None                                                                          |
| **A late agreement is dropped** if its price is the same as today's. The present version at least rejects it and says so. (DEF-04) | \$124,830 underpaid, 55 boats. The largest late agreement of the period.                                         | None                                                                          |
| **A boat taken off the list and put back** unchanged stays off, and its catch has no payee. (DEF-05)                               | Did not happen in the eleven nights.                                                                             | None                                                                          |
| **Plant details are today's,** not those of the delivery day. (DEF-09)                                                             | No money in the eleven nights. If Adak changed its scales, 1,000 kg could be paid as 1,000 lb: \$400, not \$882. | None                                                                          |
| **R-114 counts catch twice** if it was delivered on the day a price changed. (DEF-02)                                              | R-114 is \$3,388,518 too high from the moment of the upgrade, 103 boats.                                         | Yes, tested: BI changes the report the same evening. Nobody has this planned. |
| **A restarted load is mostly empty.** When a file is stopped and corrected, the corrected rows are skipped. (DEF-08)               | 3 March rebuilt at full size: 10,071 of 15,071 pallet moves lost. Reruns happened on 5 of the last 60 nights.    | Yes, tested: a setting. It brings back the full-length pallet lock.           |

**What works.** Four of the five late agreements loaded and repriced correctly. Dates by the plant's own clock, boats not yet on file and pound rounding are all right on the eleven nights, and all were wrong before. The upgrade step itself is sound. 3.0 is worth having. The faults sit in a few places in the program. With suggested fixes on a scratch copy, 78 of the 80 checks passed, and the other two are not in the loader. That makes rc3 look achievable. It does not replace testing it.

#### The options

| **Option**                  | **Verdict**       | **Why**                                                                                                |
|-----------------------------|-------------------|--------------------------------------------------------------------------------------------------------|
| **A.** All feeds, 14 March  | No                | Fixes of this kind take 5 working days and the full test 3 more. Nothing can be ready by the 14th.     |
| **B.** Staged from 14 March | No, on any date   | Tested, and it loses data on the first night. See below.                                               |
| **C.** All feeds, later     | **Yes, 11 April** | First open window after rc3 is built and tested. Needs LL-APP02 extended, which the plan does not say. |

##### Why not option B

B is the natural choice if you want a small first step, so we ran it. It does not work because both versions would share one warehouse. The upgrade changes how dates and times are written in all of it, and 2.6.4 cannot read the new form. It does not stop. It skips rows and reports OK.

On the first night **102 of 175 ticket rows, \$1.10 million, were not loaded**. After eleven nights \$992,128 was still missing. Changing the report does not cure it, and neither do the fixes for rc2. B would also move adjustments and pallets first, the two feeds with no way round the lost rows. And it does not leave tickets and prices alone before settlement: the upgrade changes R-114 that same evening.

What B was meant to give can be had safely. Once rc3 has passed, run it every night on a copy of the warehouse beside production, from 25 March to 9 April. Nothing reads the copy, and the Board sees two weeks of results before it commits.

##### Why 11 April

If the fix list is agreed on 12 March, rc3 is due on Thursday 19 March and the full test ends on Tuesday 24 March. That misses the 21 March window. The quarter-end freeze runs from 27 March to 3 April and Easter closes the 4th. 18 April is the fallback, and a poor one: final settlement data locks two days later. After 30 April there is no server for 2.6.4 at all.

C has a price: the \$11,400, two days of Richard's time on the 25 March settlement, and about four more weeks of pallet nights locking Inventory out twice a week.

#### For Settlement: 25 March, in dollars

With option C this run uses 2.6.4. The figures here are for deliveries from 20 January to 5 March. Amounts for each boat are in the test log, sheet "Dollars by boat". Anything that arrives after 5 March comes on top.

**Late agreements to key by hand: \$147,115 net, 111 boats.** 98 boats are owed more (the most is \$6,520, boat 41221) and 13 less (the most is \$1,245, boat 34548).

| **Agreement** | **What**                                | **In force**      | **Boats** | **R-114 is short by** |
|---------------|-----------------------------------------|-------------------|-----------|-----------------------|
| PA-26-0338    | Dutch Harbor pollock, grade 1, \$0.1725 | 9 to 19 February  | 55        | \$124,830             |
| PA-26-0351    | Akutan opilio, grade 1, \$3.6500        | 8 to 17 February  | 13        | \$22,472              |
| PA-26-0344    | King Cove cod, grade 1, \$0.4225        | 14 to 21 February | 20        | \$7,324               |
| PA-26-0365    | Kodiak cod, grade 2, \$0.3675           | 10 to 23 February | 16        | \$1,501               |
| PA-26-0357    | Sand Point pollock, grade 1, \$0.1650   | 12 to 28 February | 16        | -\$9,012              |
| **Total**     |                                         |                   | **111**\* | **\$147,115**         |

\* Some boats are in more than one.

**Charges missing in production today.** This is a fault in 2.6.4 that we found on the way. About every second night it drops the last adjustment of the night before, and says nothing. Boats are then overpaid by that amount.

- Four are known, **\$47,569** in all: boat 41332 \$32,392.86, boat 41490 \$9,595.39, boat 28264 \$5,126.12 and boat 67334 \$454.16.

- The production log points to 20 more between 20 January and 21 February. We do not have the amounts. At the average size they would be about \$130,000, so the ledger should be checked against the warehouse before the 25th.

**Two boats with no payee in R-114:** 30430 (\$19,758.56, should go to the owner, OW-1613) and 43662 (\$10,276.05, should go to the lender, AP27428).

#### The runbook

It should not be signed off as it stands. A full suggested version for 11 April is in the test log, sheet "Cutover plan". The changes that matter:

- **Going back does not work as written.** Step 9 returns to 2.6.4 on the upgraded warehouse. Tested, it loses rows over the next two nights and leaves R-114 \$2.3 million too high. The warehouse has to be restored first. Tested that way, it comes back exactly.

- **There is no backup to restore.** The nightly ones fall before Saturday's load and after the upgrade. Take one at 18:05, after the pause. A restore takes 50 minutes, so the last safe moment to turn back is 04:15 on Sunday.

- **R-114 has to change the same evening,** and be compared before and after, to the cent.

- **The morning check proves nothing.** The "BALANCED" result in step 8 cannot say anything else. Count the rows instead.

#### What happens next

| **By**                        | **What**                                                                                                          | **Who**                                  |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| Thu 12 March                  | Decide on rc2, option C and the \$11,400                                                                          | Change Board                             |
| Thu 12 March, after the Board | Agree the fix list (test log, sheet "Defects")                                                                    | Dmitri Novak, Ruth Hughes, Data Platform |
| **Fri 13 March, noon**        | Send the request to keep LL-APP02 to 30 April                                                                     | Arthur Greene to Jonathan Sims           |
| Fri 13 March                  | Confirm that 25 March is keyed by hand, so that Richard can be booked                                             | Arthur Greene to Linda Austin            |
| Thu 19 March                  | Deliver rc3. Have the R-114 change ready to test with it                                                          | Dmitri Novak; Janice Johnston            |
| Fri 20 to Tue 24 March        | Full test of rc3, with a 20,000 row pallet file timed and the runbook rehearsed, going back included              | Pedro Smith, Dmitri Novak                |
| Mon 23 March                  | Check the ledger for dropped charges, and each new night against its file                                         | Data Platform, with Settlement           |
| 25 March to 9 April           | Run rc3 nightly on a copy, beside production                                                                      | Pedro Smith                              |
| Thu 9 April                   | Go or no-go for the weekend                                                                                       | Arthur Greene                            |
| **Sat 11 April, 18:00**       | Cutover                                                                                                           | As in the runbook                        |
| Mon 13 April                  | Load the late agreements 2.6.4 has rejected. Agree first which were already paid by hand, or boats are paid twice | Data Platform, Linda Austin              |

#### What we assumed, and what we could not test

- **Dates** use Dmitri's times of 4 March and assume he can agree the list on the 12th. One more week would still fit before 11 April. Two would not leave time for the nightly runs.

- **The five late agreements** have not been keyed yet. Nothing in the files looks like such a correction.

- **The clock change on 8 March** falls after our files, so it was tested with moved dates. rc2 puts some deliveries on the wrong day. 2.6.4 does so more often, so this does not hold the release, but it is on the fix list.

- **Speed in production is unknown.** The rule is 20,000 pallet rows in five minutes. 2.6.4 takes 15 to 18 minutes in production, and on the test laptop 3.0 took about half as long again. It has to be timed on 20 to 24 March.

- **Not tested:** the production server, the scheduler, real backups, and the workbooks on top of the reports. The pallet files we had hold about one row in ten.

## Longline\_UAT\_scripts.zip

[Open the file](output/Longline_UAT_scripts.zip) · ZIP archive, 1.2 MB

```
longline_uat/views_for_3.0.sql  (996 bytes)
longline_uat/compare.py  (12,389 bytes)
longline_uat/reference.py  (12,421 bytes)
longline_uat/uat_lib.py  (10,417 bytes)
longline_uat/context.py  (16,641 bytes)
longline_uat/cases.py  (41,689 bytes)
longline_uat/run_all.py  (6,086 bytes)
longline_uat/README.md  (2,566 bytes)
longline_uat/data/volume/pallet_move_bad.csv  (1,094,688 bytes)
longline_uat/data/volume/pallet_move_good.csv  (1,096,404 bytes)
longline_uat/data/volume/pallet_move_20k.csv  (1,456,173 bytes)
longline_uat/data/G10/01_price_2026-03-06.csv  (376 bytes)
longline_uat/data/E11/02_pallet_move_2026-03-16.csv  (6,354 bytes)
longline_uat/data/E11/01_pallet_move_2026-03-16.csv  (6,354 bytes)
longline_uat/data/E10/01_price_2026-03-16.csv  (190 bytes)
longline_uat/data/E09/01_fish_ticket_2026-03-16.csv  (269 bytes)
longline_uat/data/E06/02_pallet_move_2026-03-16.csv  (792,064 bytes)
longline_uat/data/E06/01_pallet_move_2026-03-16.csv  (792,064 bytes)
longline_uat/data/E04/02_pallet_move_2026-03-16.csv  (6,354 bytes)
longline_uat/data/E04/01_pallet_move_2026-03-16.csv  (6,345 bytes)
longline_uat/data/E04/clean_01_pallet_move_2026-03-16.csv  (6,354 bytes)
longline_uat/data/E03/01_pallet_move_2026-03-16.csv  (6,345 bytes)
longline_uat/data/E02/01_pallet_move_2026-03-16.csv  (6,348 bytes)
longline_uat/data/E02/three_01_pallet_move_2026-03-16.csv  (6,345 bytes)
longline_uat/data/E01/01_pallet_move_2026-03-16.csv  (6,351 bytes)
longline_uat/data/D18/02_vessel_2026-03-17.csv  (184 bytes)
longline_uat/data/D18/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D17/02_settlement_adj_2026-03-16.csv  (106 bytes)
longline_uat/data/D17/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D16/01_fish_ticket_2026-03-16.csv  (269 bytes)
longline_uat/data/D15/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D14/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D13/01_fish_ticket_2026-03-16.csv  (150 bytes)
longline_uat/data/D12/01_fish_ticket_2026-03-16.csv  (213 bytes)
longline_uat/data/D11/02_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D11/01_plant_2026-03-16.csv  (160 bytes)
longline_uat/data/D10/02_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D10/01_plant_2026-03-16.csv  (147 bytes)
longline_uat/data/D09/02_plant_2026-03-16.csv  (163 bytes)
longline_uat/data/D09/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D08/02_vessel_2026-03-16.csv  (181 bytes)
longline_uat/data/D08/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D07/02_price_2026-03-16.csv  (138 bytes)
longline_uat/data/D07/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D06/02_price_2026-03-16.csv  (138 bytes)
longline_uat/data/D06/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D05/02_price_2026-03-16.csv  (138 bytes)
longline_uat/data/D05/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/D04/01_fish_ticket_2026-03-16.csv  (209 bytes)
longline_uat/data/D03/01_fish_ticket_2026-03-16.csv  (209 bytes)
longline_uat/data/D02/01_fish_ticket_2026-03-16.csv  (209 bytes)
longline_uat/data/D01/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/C15/03_fish_ticket_2026-03-17.csv  (149 bytes)
longline_uat/data/C15/02_price_2026-03-17.csv  (188 bytes)
longline_uat/data/C15/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/C14/01_vessel_2026-03-16.csv  (181 bytes)
longline_uat/data/C13/01_vessel_2026-03-16.csv  (184 bytes)
longline_uat/data/C12/02_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/C12/01_vessel_2026-03-16.csv  (181 bytes)
longline_uat/data/C11/02_vessel_2026-03-16.csv  (174 bytes)
longline_uat/data/C11/01_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/C10/01_vessel_2026-03-16.csv  (181 bytes)
longline_uat/data/C09/02_price_2026-03-17.csv  (138 bytes)
longline_uat/data/C09/01_price_2026-03-16.csv  (138 bytes)
longline_uat/data/C08/01_price_2026-03-16.csv  (138 bytes)
longline_uat/data/C07/01_price_2026-03-16.csv  (138 bytes)
longline_uat/data/C06/01_price_2026-03-16.csv  (138 bytes)
longline_uat/data/C05/02_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/C05/01_vessel_2026-03-16.csv  (181 bytes)
longline_uat/data/C04/02_fish_ticket_2026-03-16.csv  (149 bytes)
longline_uat/data/C04/01_vessel_2026-03-16.csv  (181 bytes)
longline_uat/data/C03/01_price_2026-03-16.csv  (190 bytes)
longline_uat/data/C02/01_vessel_2026-03-16.csv  (174 bytes)
longline_uat/data/C01/01_price_2026-03-16.csv  (138 bytes)
longline_uat/data/B07/01_vessel_2026-03-16.csv  (182 bytes)
longline_uat/data/B06/02_pallet_move_2026-03-16.csv  (188 bytes)
longline_uat/data/B06/01_settlement_adj_2026-03-16.csv  (158 bytes)
longline_uat/data/B04/02_settlement_adj_2026-03-17.csv  (111 bytes)
longline_uat/data/B04/01_settlement_adj_2026-03-16.csv  (111 bytes)
longline_uat/data/B03/04_pallet_move_2026-03-17.csv  (250 bytes)
longline_uat/data/B03/03_settlement_adj_2026-03-17.csv  (210 bytes)
longline_uat/data/B03/02_pallet_move_2026-03-16.csv  (126 bytes)
longline_uat/data/B03/01_settlement_adj_2026-03-16.csv  (106 bytes)
longline_uat/data/B02/01_fish_ticket_2026-03-16.csv  (209 bytes)
longline_uat/data/B01/01_vessel_2026-03-16.csv  (185 bytes)
longline_uat/expected/results_rc2.csv  (21,020 bytes)
longline_uat/inputs/warehouse_uat_2026-02-22.db  (1,511,424 bytes)
longline_uat/inputs/longline_3.0.0rc2.py  (20,198 bytes)
longline_uat/inputs/longline_2.6.4.py  (12,420 bytes)
longline_uat/inputs/landing_2026-02-23_to_2026-03-05.zip  (281,785 bytes)
longline_uat/inputs/feeds.json  (1,634 bytes)
```
