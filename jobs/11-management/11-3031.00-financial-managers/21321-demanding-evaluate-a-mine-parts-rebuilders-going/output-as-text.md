# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Going\_concern\_forecast\_2026-06-18.xlsx

[Open the file](output/Going_concern_forecast_2026-06-18.xlsx) · Excel workbook, 151 KB

**Sheet: Summary**

| Tortolita Mine Components, Inc.: going concern forecast, June 2026 to June 2027 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Supports management's memorandum of June 18, 2026. Look-forward period: one year from June 26, 2026, the expected issuance date. Opens from the May 31, 2026 close. US dollars. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Lowest month-end Excess Availability to June 2027 | Month of the low | First month below the trigger threshold | First month loans exceed the Borrowing Base | Excess Availability, Dec. 31, 2026 | Excess Availability, Mar. 31, 2027 | Excess Availability, June 30, 2027 | Excess Availability, July 31, 2027 (extension) | FCCR, Sept. 30, 2026 (min. 1.10) | Sept. 30, 2026 test | FCCR, Dec. 31, 2026 (min. 1.10) | Dec. 31, 2026 test |
| Case 1. June 5 operating forecast as prepared, run through the bank formula | 98186 | 2027-01-31 | 2026-10-31 | None | 216238 | 263573 | 310875 | 371491 | 0.1083 | FAILS | -0.0882 | FAILS |
| Case 2. Case 1 with customer releases corrected, no plan steps | -2695241 | 2027-06-30 | 2026-10-31 | 2026-12-31 | -334562 | -1339249 | -2695241 | -3190805 | 0.1083 | FAILS | -0.1732 | FAILS |
| Case 3. Before management's plans (first stage of the evaluation) | -1492063 | 2027-06-30 | 2026-10-31 | 2027-02-28 | 131322 | -508209 | -1492063 | -1862007 | 0.1948 | FAILS | 0.0318 | FAILS |
| Case 4. After plans that qualify (second stage; basis for management's conclusion) | 188908 | 2027-06-30 | 2026-12-31 | None | 1298016 | 949300 | 188908 | -105603 | 0.2872 | FAILS | 0.386 | FAILS |
| Case 5. Board path: what a July 2026 release would need | 860004 | 2027-04-30 | None | None | 1236094 | 1019744 | 879602 | 794465 | 0.2871 | Not tested | 0.3858 | Not tested |
| Case 6. Case 5 with all customer releases 1% lower from July 2026 | 632688 | 2027-06-30 | 2027-04-30 | None | 1,106,845.75 | 829044 | 632688 | 528518 | 0.2659 | Not tested | 0.3434 | Not tested |
| Case 7. Case 4 plus Mr. Dean's \$1,500,000 loan on September 30, 2026 | 1776607 | 2027-06-30 | None | None | 2826697 | 2507211 | 1776607 | 1492151 | 0.2872 | FAILS | 0.3898 | Not tested |
| Case 8. Case 4 plus Dos Cabezas on the June 5 terms | 1548468 | 2026-10-31 | None | None | 1848816 | 1949572 | 1577144 | 1414744 | 0.2872 | FAILS | 0.4718 | Not tested |
| Case 9. All seven plan steps, closed on the dates the plan assumes | 1900848 | 2026-07-31 | None | None | 5043737 | 5197956 | 5428061 | 5466268 | 0.2872 | FAILS | 0.4096 | Not tested |
| The trigger threshold is \$1,500,000, except Cases 5 and 6, which use the \$750,000 the bank has offered to discuss. |   |   |   |   |   |   |   |   |   |   |   |   |
| What the workbook shows |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 4 is the basis for the conclusion. The coverage covenant fails on September 30, 2026. It fails again on December 31, after availability falls below \$1,500,000. |   |   |   |   |   |   |   |   |   |   |   |   |
| All debt is callable at March 31, 2026 (Debt classification). No case cures that: it takes signed waivers from both lenders. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cases 5 to 9 are not management's forecast. They show what would follow if steps outside the evaluation were in place. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month-end balances only. The trigger can be met on any day, so a Trigger Period could begin earlier than shown; October and November clear it by less than \$50,000 in Case 4. |   |   |   |   |   |   |   |   |   |   |   |   |
| Integrity checks | All OK |   |   |   |   |   |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs, Monthly inputs, Actuals | Every input, with its source |   |   |   |   |   |   |   |   |   |   |   |
| C1 to C9 | One full monthly forecast per case. Same rows and formulas; only the yellow switches differ |   |   |   |   |   |   |   |   |   |   |   |
| Debt classification | Balance sheet classification and the current ratio chain; lot S-14 open point |   |   |   |   |   |   |   |   |   |   |   |
| March 2027 test | Mesquite covenants one year on |   |   |   |   |   |   |   |   |   |   |   |
| Plan steps, Bridge | The June 10 plan against what counts; walk from undrawn line to availability |   |   |   |   |   |   |   |   |   |   |   |
| Checks | Tie-outs to the source files |   |   |   |   |   |   |   |   |   |   |   |
| Chart data (linked) |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Case 3 before plans | Case 4 qualifying plans | Case 5 Board path | Threshold in force | Threshold under discussion |   |   |   |   |   |   |   |
| 2026-06-30 | 1,908,397.50 | 1,908,397.50 | 1,908,397.50 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2026-07-31 | 1793848 | 1900848 | 1840848 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2026-08-31 | 1603588 | 1908266 | 1847886 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2026-09-30 | 1675531 | 2046925 | 1986163 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2026-10-31 | 899936 | 1548468 | 1487322 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2026-11-30 | 496970 | 1520396 | 1458863 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2026-12-31 | 131322 | 1298016 | 1236094 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2027-01-31 | 7021 | 1317890 | 1255576 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2027-02-28 | -195559 | 1188399 | 1054690 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2027-03-31 | -508209 | 949300 | 1019744 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2027-04-30 | -947412 | 584114 | 860004 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2027-05-31 | -1227676 | 378337 | 860974 | 1500000 | 750000 |   |   |   |   |   |   |   |
| 2027-06-30 | -1492063 | 188908 | 879602 | 1500000 | 750000 |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs and sources |   |   |
|---|---|---|
| US dollars. Blue = input taken from a source document or an assumption; black = formula. Change an input here and every case recalculates. |   |   |
| Item | Value | Source or basis |
| Operating rates |   |   |
| Parts and materials, % of revenue | 0.41 | FY27\_operating\_forecast.xlsx, Assumptions |
| Freight and outside services, % of revenue | 0.06 | FY27\_operating\_forecast.xlsx, Assumptions |
| Shop labor and benefits, per month, before any reduction | 1048000 | FY27\_operating\_forecast.xlsx, Assumptions |
| Shop overhead, per month | 412000 | FY27\_operating\_forecast.xlsx, Assumptions |
| Selling, general and administrative, per month | 528000 | FY27\_operating\_forecast.xlsx, Assumptions. Includes bank charges and unused line fee. |
| Insurance expense, per month | 38000 | FY27\_operating\_forecast.xlsx, Assumptions. Annual premium paid in full in October. |
| Property tax expense, per month | 15500 | FY27\_operating\_forecast.xlsx, Assumptions. Paid each October and April. |
| Revolver interest rate | 0.076 | FY27\_operating\_forecast.xlsx, Assumptions |
| Term loan interest rate | 0.0785 | FY27\_operating\_forecast.xlsx, Assumptions |
| Equipment loan interest rate | 0.069 | FY27\_operating\_forecast.xlsx, Assumptions; Mesquite s.1.2 |
| Equipment loan level payment, per month | 63170 | Mesquite agreement s.1.2 |
| Term loan installment, per month | 125000 | Sonoita agreement s.2.3 |
| Opening balances, May 31, 2026 |   |   |
| Revolving loans | 5112400 | FY27\_operating\_forecast.xlsx, Assumptions; May certificate |
| Term loan | 4000000 | FY27\_operating\_forecast.xlsx, Assumptions |
| Equipment loan | 3109093 | FY27\_operating\_forecast.xlsx, Assumptions |
| Accounts payable: April purchases, paid in June | 1881150 | FY27\_operating\_forecast.xlsx, Assumptions |
| Accounts payable: May purchases, paid in July | 1917340 | FY27\_operating\_forecast.xlsx, Assumptions |
| Parts inventory, eligible | 6480000 | May certificate |
| Borrowing base and covenants (Sonoita Credit and Security Agreement) |   |   |
| Advance rate, Eligible Accounts | 0.85 | s.1.1 Borrowing Base |
| Advance rate, Eligible Inventory | 0.5 | s.1.1 Borrowing Base |
| Inventory cap | 3500000 | s.1.1 Borrowing Base |
| Reserves | 150000 | s.1.1; May certificate |
| Revolving Commitment | 12000000 | s.1.1 |
| Concentration limit, one Account Debtor | 0.35 | s.1.1 Eligible Accounts (d) |
| Trigger Period threshold in force | 1500000 | s.1.1 Trigger Period |
| Trigger Period threshold proposed, not agreed | 750000 | Bank letter of June 12, 2026 (discussion terms only) |
| Amendment fee proposed, paid at signing | 60000 | Bank letter of June 12, 2026 |
| Minimum Fixed Charge Coverage Ratio | 1.1 | s.8.1 |
| September 30, 2026 is tested whether or not a Trigger Period exists (1 = yes) | 1 | Bank letter of May 22, 2026, item 3, read as written. Set to 0 to test only when a Trigger Period is in effect. |
| Severance add-back cap, any four quarters | 150000 | s.1.1 EBITDA (d) |
| Liquidity plan steps |   |   |
| Step 1: labor saving per month | 118000 | A. Richards email, June 12, 2026, item 1 |
| Step 1: first month of saving | 2026-07-31 | A. Richards email, June 12, 2026, item 1 |
| Step 1: severance, paid June 12, 2026 | 244000 | A. Richards email, June 12, 2026, item 1 |
| Step 3: S-14 sale price | 530000 | A. Richards email, June 12, 2026, item 3; PO DI-2217 |
| Step 3: S-14 cost | 880000 | A. Richards email, June 12, 2026, item 3; May inventory listing |
| Step 3: month of receipt | 2026-08-31 | A. Richards email, June 12, 2026, item 3 |
| Step 4: pay cuts and 401(k) match, per month | 62000 | A. Richards email, June 12, 2026, item 4; Board resolution 26-06-07 |
| Step 4: first month of saving | 2026-07-31 | A. Richards email, June 12, 2026, item 4 |
| Step 5: second reduction, saving per month | 205000 | A. Richards email, June 12, 2026, item 5 |
| Step 5: first month of saving; severance month | 2027-02-28 | A. Richards email, June 12, 2026, item 5 |
| Step 5: severance and payout | 276000 | A. Richards email, June 12, 2026, item 5 |
| Step 6: sale price | 5600000 | Letter of intent, June 4, 2026 |
| Step 6: selling costs, % of price | 0.04 | Letter of intent |
| Step 6: leaseback rent, per month | 46000 | Letter of intent |
| Step 6: closing month if it closed on target | 2026-09-30 | Letter of intent: target September 30, 2026. Rent starts the next month. |
| Step 7: subordinated loan | 1500000 | B. Dean letter, June 8, 2026 |
| Step 7: funding month if it funded on the last permitted day | 2026-09-30 | B. Dean letter: expires September 30, 2026 |
| Other |   |   |
| Minimum current ratio (Mesquite) | 1.5 | Mesquite agreement s.6.2 |
| Minimum tangible net worth (Mesquite) | 5500000 | Mesquite agreement s.6.1 |
| Depreciation, per month, June 2026 on | 128733 | Average of April and May 2026. Used only for projected equity at March 31, 2027. |

**Sheet: Monthly inputs**

| Monthly inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| US dollars. Same column order as the case sheets. February to May 2026 are actual. July 2027 is an extension held at the June 2027 level (assumption); it matters only if release moves into July. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Source | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto, June 3 schedule (renewal assumed) | Release schedule, June 3 | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 1610000 | 1640000 |
| Cerro Pinto, wheel motors and final drives | Letter, June 11 |   |   |   |   | 760000 | 732000 | 750000 | 770000 | 760000 | 732000 | 694000 | 750000 | 0 | 0 |
| Cerro Pinto, cylinders and struts | Letter, June 11 |   |   |   |   | 840000 | 808000 | 830000 | 850000 | 840000 | 808000 | 766000 | 830000 | 840000 | 860000 |
| Cerro Pinto, June 11 releases (in force) | Sum; actual to May | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining | Release schedule, June 3 | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta | Release schedule, June 3 | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold | Release schedule, June 3 | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts | Release schedule, June 3 | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas (bid, not awarded) | Release schedule, June 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 240000 | 240000 | 240000 | 240000 | 240000 |
| Capital spending |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay 4 crane, under contract (PO 26-1187) | Capital plan |   |   |   |   | 0 | 0 | 124000 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Safety and maintenance | Capital plan |   |   |   |   | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 |
| Wheel motor test stand (deferred June 9) | Capital plan |   |   |   |   | 0 | 0 | 0 | 0 | 210000 | 210000 | 0 | 0 | 0 | 0 |
| Boring mill controls (deferred June 9) | Capital plan |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 96000 | 72000 | 72000 | 0 | 0 |
| Server refresh (deferred June 9) | Capital plan |   |   |   |   | 0 | 45000 | 45000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and annual payments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory if Cerro Pinto work ends, before S-14 | Richards, item 6 |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Parts inventory in June 5 forecast | Assumptions B23 |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 |
| Months of insurance premium paid | Assumptions C10 |   |   |   |   | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 | 0 |
| Months of property tax paid | Assumptions C11 |   |   |   |   | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: Actuals**

| Actual months used in the trailing four-quarter covenant tests |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: FY26\_draft\_financials.xlsx, Monthly P&amp;L and Debt service and capex. US dollars. |   |   |   |   |   |   |   |   |   |
| Month | Operating income | Insurance recovery (excluded) | Depreciation | EBITDA as defined | Cash interest | Term loan principal | Equipment loan principal | Capital expenditure | Severance |
| 2025-04-30 | 168058 | 0 | 128761 | 296819 | 88832 | 125000 | 41799 | 38000 | 0 |
| 2025-05-31 | 148407 | 0 | 128646 | 277053 | 87409 | 125000 | 42040 | 22000 | 0 |
| 2025-06-30 | 136770 | 0 | 126670 | 263440 | 87400 | 125000 | 42281 | 61000 | 0 |
| 2025-07-31 | 105821 | 0 | 129468 | 235289 | 86874 | 125000 | 42524 | 54000 | 0 |
| 2025-08-31 | 147794 | 0 | 128680 | 276474 | 84893 | 125000 | 42769 | 47000 | 0 |
| 2025-09-30 | 130861 | 0 | 127271 | 258132 | 84655 | 125000 | 43015 | 32000 | 0 |
| 2025-10-31 | 88540 | 0 | 127206 | 215746 | 84349 | 125000 | 43262 | 71000 | 0 |
| 2025-11-30 | 3204 | 620000 | 127579 | 130783 | 85660 | 125000 | 43511 | 58000 | 0 |
| 2025-12-31 | -107774 | 0 | 128978 | 21204 | 82912 | 125000 | 43761 | 66000 | 0 |
| 2026-01-31 | -157236 | 0 | 126263 | -30973 | 82601 | 125000 | 44013 | 44000 | 0 |
| 2026-02-28 | -160322 | 0 | 128642 | -31680 | 82926 | 125000 | 44266 | 52000 | 0 |
| 2026-03-31 | 49355 | 0 | 127674 | 177029 | 83514 | 125000 | 44520 | 67000 | 0 |
| 2026-04-30 | -22798 | 0 | 128720 | 105922 | 81594 | 125000 | 44776 | 108000 | 0 |
| 2026-05-31 | 11880 | 0 | 128745 | 140625 | 76824 | 125000 | 45034 | 15000 | 0 |
| Four quarters ended March 31, 2026 | 553478 | 620000 | 1535838 | 2089316 | 1022025 | 1500000 | 517761 | 612000 | 0 |
| Fixed Charge Coverage Ratio, March 31, 2026 | 0.486 | Agrees to the 0.49 reported to the bank and waived May 22, 2026. No cash taxes were paid. |   |   |   |   |   |   |   |
| Cash interest formulas show revolver + term loan + equipment loan. The files show no severance in fiscal 2026 or in April and May 2026. |   |   |   |   |   |   |   |   |   |

**Sheet: C1 June 5 as prepared**

| Case 1. June 5 operating forecast as prepared, run through the bank formula |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reproduces Ms. Williamson's revolver to the dollar. Assumes Cerro Pinto renews and Dos Cabezas is won; no plan steps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 1610000 | 1640000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 240000 | 240000 | 240000 | 240000 | 240000 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 4150000 | 3890000 | 4150000 | 4260000 | 4370000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1701500 | -1594900 | -1701500 | -1746600 | -1791700 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -249000 | -233400 | -249000 | -255600 | -262200 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 36100 | 73200 | 126200 | 131500 | 158000 | 20200 | 158000 | 216300 | 274600 |
| Severance (cash) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1950500 | 1828300 | 1950500 | 2002200 | 2053900 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5168265 | 5269856 | 5582833 | 5721474 | 6679076 | 7062925 | 7289087 | 7499364 | 7585955 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -4070000 | -4000000 | -4180000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1950500 | 1828300 | 1950500 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 60000 | 184000 | 15000 | 318000 | 321000 | 87000 | 87000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C2 Customers corrected**

| Case 2. Case 1 with customer releases corrected, no plan steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cerro Pinto per its June 11 letter; Dos Cabezas removed (no award). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 3910000 | 3650000 | 3910000 | 3250000 | 3350000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1603100 | -1496500 | -1603100 | -1332500 | -1373500 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -234600 | -219000 | -234600 | -195000 | -201000 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 | -1048000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 36100 | 73200 | 126200 | 131500 | 30800 | -107000 | 30800 | -319000 | -266000 |
| Severance (cash) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 | 1447500 | 1474500 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5168265 | 5269856 | 5582833 | 5721474 | 6679076 | 7062925 | 7289087 | 7626564 | 7841161 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -3830000 | -3760000 | -3940000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 | 1988000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 60000 | 184000 | 15000 | 318000 | 321000 | 87000 | 87000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C3 Before plans**

| Case 3. Before management's plans (first stage of the evaluation) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case 2 plus the June 5 workforce reduction, which is fully implemented. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 3910000 | 3650000 | 3910000 | 3250000 | 3350000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1603100 | -1496500 | -1603100 | -1332500 | -1373500 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -234600 | -219000 | -234600 | -195000 | -201000 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 | -528000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 154100 | 191200 | 244200 | 249500 | 148800 | 11000 | 148800 | -201000 | -148000 |
| Severance (cash) |   |   |   |   |   | -244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 | 1447500 | 1474500 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5412265 | 5397402 | 5593187 | 5613894 | 6452814 | 6717230 | 6823203 | 7039729 | 7132609 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -3830000 | -3760000 | -3940000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1870000 | 1870000 | 1870000 | 1870000 | 1870000 | 1870000 | 1870000 | 1870000 | 1870000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 60000 | 184000 | 15000 | 318000 | 321000 | 87000 | 87000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C4 Qualifying plans**

| Case 4. After plans that qualify (second stage; basis for management's conclusion) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case 3 plus steps 2, 3 and 4: approved by the Board and probable of being carried out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 3910000 | 3650000 | 3910000 | 3250000 | 3350000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1603100 | -1496500 | -1603100 | -1332500 | -1373500 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -234600 | -219000 | -234600 | -195000 | -201000 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 216100 | 253200 | 306200 | 311500 | 210800 | 73000 | 210800 | -139000 | -86000 |
| Severance (cash) |   |   |   |   |   | -244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5520000 | 5420000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 | 1447500 | 1474500 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5412265 | 5290402 | 4848509 | 4802500 | 5364282 | 5253804 | 5216509 | 5288860 | 5308651 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -3830000 | -3760000 | -3940000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 15000 | 139000 | 15000 | 108000 | 15000 | 15000 | 15000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C5 Board path**

| Case 5. Board path: what a July 2026 release would need |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case 4 plus Board approval of step 5 and a signed Third Amendment at the \$750,000 threshold with the \$60,000 fee. Also needs all lender waivers, and the September 30, 2026 test removed. None of this is in place. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 750000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 3910000 | 3650000 | 3910000 | 3250000 | 3350000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1603100 | -1496500 | -1603100 | -1332500 | -1373500 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -234600 | -219000 | -234600 | -195000 | -201000 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -725000 | -725000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 216100 | 253200 | 306200 | 311500 | 210800 | 73000 | 210800 | 66000 | 119000 |
| Severance (cash) |   |   |   |   |   | -244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -276000 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5520000 | 5420000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 | 1447500 | 1474500 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5412265 | 5350402 | 4908889 | 4863262 | 5425428 | 5315337 | 5278431 | 5351174 | 5442360 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -3830000 | -3760000 | -3940000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1603000 | 1603000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 276000 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 15000 | 139000 | 15000 | 108000 | 15000 | 15000 | 15000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C6 Path, sales 1% lower**

| Case 6. Case 5 with all customer releases 1% lower from July 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sensitivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0.01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 750000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1524600 | 1564200 | 1603800 | 1584000 | 1524600 | 1445400 | 1564200 | 831600 | 851400 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 831600 | 841500 | 861300 | 871200 | 831600 | 782100 | 821700 | 841500 | 871200 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 336600 | 336600 | 346500 | 346500 | 326700 | 306900 | 326700 | 336600 | 346500 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 138600 | 138600 | 138600 | 138600 | 138600 | 128700 | 128700 | 138600 | 138600 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1049400 | 1069200 | 1098900 | 1118700 | 1049400 | 950400 | 1029600 | 1069200 | 1108800 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3880800 | 3950100 | 4049100 | 4059000 | 3870900 | 3613500 | 3870900 | 3217500 | 3316500 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1591128 | -1619541 | -1660131 | -1664190 | -1587069 | -1481535 | -1587069 | -1319175 | -1359765 |
| Freight and outside services |   |   |   |   |   | -244200 | -232848 | -237006 | -242946 | -243540 | -232254 | -216810 | -232254 | -193050 | -198990 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -725000 | -725000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 195324 | 232053 | 284523 | 289770 | 190077 | 53655 | 190077 | 48775 | 101245 |
| Severance (cash) |   |   |   |   |   | -244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -276000 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5520000 | 5420000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1823976 | 1856547 | 1903077 | 1907730 | 1819323 | 1698345 | 1819323 | 1432225 | 1458755 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5412265 | 5350402 | 4919489 | 4890105 | 5472488 | 5384472 | 5369034 | 5462274 | 5574608 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4007400 | -3919400 | -3981200 | -4059000 | -3989700 | -3791700 | -3722400 | -3900600 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1823976 | 1856547 | 1903077 | 1907730 | 1819323 | 1698345 | 1819323 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1603000 | 1603000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 276000 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 15000 | 139000 | 15000 | 108000 | 15000 | 15000 | 15000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C7 Plus Dean loan**

| Case 7. Case 4 plus Mr. Dean's \$1,500,000 loan on September 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Illustration only. The loan does not qualify. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 3910000 | 3650000 | 3910000 | 3250000 | 3350000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1603100 | -1496500 | -1603100 | -1332500 | -1373500 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -234600 | -219000 | -234600 | -195000 | -201000 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 216100 | 253200 | 306200 | 311500 | 210800 | 73000 | 210800 | -139000 | -86000 |
| Severance (cash) |   |   |   |   |   | -244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5520000 | 5420000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 | 1447500 | 1474500 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5412265 | 5290402 | 4848509 | 3302500 | 3854782 | 3734744 | 3687828 | 3750497 | 3760545 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -3830000 | -3760000 | -3940000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1837700 | 1715500 | 1837700 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 15000 | 139000 | 15000 | 108000 | 15000 | 15000 | 15000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

**Sheet: C8 Plus Dos Cabezas**

| Case 8. Case 4 plus Dos Cabezas on the June 5 terms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Illustration only. Not awarded; decision expected October. No start-up cost or added labor is modelled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (1 = on) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto: 1 = June 11 letter, 0 = June 3 schedule | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dos Cabezas included | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: June 5 workforce reduction | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2: capital deferral | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3: S-14 sale | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: pay cuts and 401(k) match | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5: second workforce reduction | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6: sale and leaseback | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 7: Dean subordinated loan | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Third Amendment signed (\$750,000 threshold; fee paid July 2026) | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September 30, 2026 coverage test removed by the bank in writing | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales shortfall from July 2026, % | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trigger Period threshold used | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| US dollars |   | 2026-02-28 | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 |
|   |   | actual | actual | actual | actual | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast | forecast |
| Revenue invoiced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cerro Pinto Copper |   | 1468000 | 1655000 | 1590000 | 1624000 | 1600000 | 1540000 | 1580000 | 1620000 | 1600000 | 1540000 | 1460000 | 1580000 | 840000 | 860000 |
| San Pedro Basin Mining |   | 812000 | 902000 | 846000 | 871000 | 860000 | 840000 | 850000 | 870000 | 880000 | 840000 | 790000 | 830000 | 850000 | 880000 |
| Minera Sierra Alta |   | 318000 | 341000 | 356000 | 347000 | 350000 | 340000 | 340000 | 350000 | 350000 | 330000 | 310000 | 330000 | 340000 | 350000 |
| Harquahala Gold |   | 162000 | 139000 | 151000 | 144000 | 140000 | 140000 | 140000 | 140000 | 140000 | 140000 | 130000 | 130000 | 140000 | 140000 |
| Other domestic accounts |   | 1046000 | 1174000 | 1102000 | 1136000 | 1120000 | 1060000 | 1080000 | 1110000 | 1130000 | 1060000 | 960000 | 1040000 | 1080000 | 1120000 |
| Dos Cabezas |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 240000 | 240000 | 240000 | 240000 | 240000 |
| Total revenue |   | 3806000 | 4211000 | 4045000 | 4122000 | 4070000 | 3920000 | 3990000 | 4090000 | 4100000 | 4150000 | 3890000 | 4150000 | 3490000 | 3590000 |
| Operating result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts and materials |   |   |   |   |   | -1668700 | -1607200 | -1635900 | -1676900 | -1681000 | -1701500 | -1594900 | -1701500 | -1430900 | -1471900 |
| Freight and outside services |   |   |   |   |   | -244200 | -235200 | -239400 | -245400 | -246000 | -249000 | -233400 | -249000 | -209400 | -215400 |
| Shop labor and benefits |   |   |   |   |   | -1048000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 | -930000 |
| Shop overhead |   |   |   |   |   | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 | -412000 |
| Selling, general and administrative |   |   |   |   |   | -528000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 | -466000 |
| Insurance |   |   |   |   |   | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 | -38000 |
| Property tax |   |   |   |   |   | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 | -15500 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EBITDA before severance |   |   |   |   |   | 115600 | 216100 | 253200 | 306200 | 311500 | 338000 | 200200 | 338000 | -11800 | 41200 |
| Severance (cash) |   |   |   |   |   | -244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Inventory and purchases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts inventory before S-14 sale |   |   |   |   | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6480000 | 6400000 | 6300000 |
| Less S-14 sold, at cost |   |   |   |   | 0 | 0 | 0 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 | -880000 |
| Eligible Inventory |   |   |   |   | 6480000 | 6480000 | 6480000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5600000 | 5520000 | 5420000 |
| Purchases (materials, freight, planned change in parts) |   |   |   |   |   | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1950500 | 1828300 | 1950500 | 1560300 | 1587300 |
| Term loan and equipment loan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term loan, opening |   |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 |
| Installment |   |   |   |   |   | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 | -125000 |
| Mandatory prepayment from building sale (s.2.8) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Term loan, closing |   |   |   |   | 4000000 | 3875000 | 3750000 | 3625000 | 3500000 | 3375000 | 3250000 | 3125000 | 3000000 | 2875000 | 2750000 |
| Equipment loan interest |   |   |   |   |   | 17877 | 17617 | 17355 | 17091 | 16827 | 16560 | 16292 | 16023 | 15751 | 15479 |
| Equipment loan principal |   |   |   |   |   | 45293 | 45553 | 45815 | 46079 | 46343 | 46610 | 46878 | 47147 | 47419 | 47691 |
| Equipment loan, closing |   |   |   |   | 3109093 | 3063800 | 3018247 | 2972432 | 2926353 | 2880010 | 2833400 | 2786522 | 2739375 | 2691956 | 2644265 |
| Revolver (all receipts go to the lockbox; all payments are drawn) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening revolver |   |   |   |   |   | 5112400 | 5412265 | 5290402 | 4848509 | 4802500 | 5364282 | 5253804 | 5216509 | 5161660 | 5053446 |
| Collections |   |   |   |   |   | -4075000 | -4110000 | -4018000 | -3954000 | -4020000 | -4100000 | -4030000 | -4070000 | -4000000 | -4180000 |
| Payments to suppliers |   |   |   |   |   | 1881150 | 1917340 | 1912900 | 1842400 | 1875300 | 1922300 | 1927000 | 1950500 | 1828300 | 1950500 |
| Labor, overhead and SG&amp;A |   |   |   |   |   | 1988000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 | 1808000 |
| Leaseback rent |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Severance |   |   |   |   |   | 244000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Insurance premium |   |   |   |   |   | 0 | 0 | 0 | 0 | 456000 | 0 | 0 | 0 | 0 | 0 |
| Property tax paid |   |   |   |   |   | 0 | 0 | 0 | 0 | 93000 | 0 | 0 | 0 | 0 | 0 |
| Capital spending |   |   |   |   |   | 15000 | 15000 | 139000 | 15000 | 108000 | 15000 | 15000 | 15000 | 15000 | 15000 |

… (40 more rows and more columns in the original file)

… (6 more sheets in the original file: C9 All seven steps, Debt classification, March 2027 test, Plan steps, Bridge, Checks)

## Going\_concern\_memorandum\_2026-06-18.docx

[Open the file](output/Going_concern_memorandum_2026-06-18.docx) · Word document, 102 KB

| **To**      | Priya Weber, CPA, Engagement Partner, Rincon Vista Assurance, PLLC   |
|-------------|----------------------------------------------------------------------|
| **From**    | Emeka Meyer, Director of Finance, Tortolita Mine Components, Inc.    |
| **Copy**    | Bernice Riley, Chair of the Board                                    |
| **Date**    | June 18, 2026                                                        |
| **Subject** | **Management’s going concern evaluation, year ended March 31, 2026** |

#### 1. Conclusion

**There is substantial doubt about the company’s ability to continue as a going concern within one year after June 26, 2026, and management’s plans do not alleviate it.** The statements should still be prepared on the going concern basis, with the note in Appendix A. **All \$13,038,122 of debt should be classified as current at March 31, 2026.** Draft 3 shows \$2,054,638 as current.

Three facts decide the matter:

1.  **Both lenders can demand repayment now.** Correct classification of the revolver puts us below Mesquite’s current ratio covenant at March 31, 2026. That default also triggers a default under the Sonoita agreement. Neither has been waived. We owed \$12.2 million at May 31 and could not repay it on demand.

2.  **We will fail Sonoita’s coverage covenant on September 30, 2026.** After every plan that qualifies, we forecast 0.29 against a minimum of 1.10.

3.  **Our largest customer is withdrawing about half its work.** Cerro Pinto was 39% of fiscal 2026 revenue. Its June 11 letter ends wheel motor and final drive work after January 2027. The Board had not seen this letter when it met on June 9. With that loss, and after qualifying plans, the amount we can borrow falls from \$2.2 million at May 31, 2026 to \$0.2 million at June 30, 2027.

Mr. Dean and Mr. Richards reached the opposite view in their plan of June 10 and said no disclosure is needed. We disagree, for the reasons in Section 5. Disclosure would be required even if the plans did remove the doubt (ASC 205-40-50-12).

#### 2. How the evaluation was made

We applied ASC 205-40 to the documents in hand at June 15. The period is one year from June 26, 2026, the date the statements will be available to be issued. We first looked at conditions before management’s plans, counting only the June 5 workforce reduction because it is complete. We then counted each plan only if it is probable both that it will be carried out and that it will help in time. That generally requires Board approval before issuance.

We started from Ms. Williamson’s June 5 forecast. With her inputs our model reproduces her March 2027 revolver balance of \$7,614,477 exactly. We then made these changes:

- Cerro Pinto’s revised releases replace the assumed renewal: about \$0.85 million a month from February 2027, not \$1.63 million. Parts stock runs down as Mr. Richards estimates.

- Dos Cabezas (\$240,000 a month from November) is removed. We are short-listed, with no award.

- The forecast runs to June 2027, not March, and calculates the bank’s Borrowing Base every month. The June 5 forecast did neither.

#### 3. Forecast liquidity

The plan describes \$6.9 million undrawn in May and \$4.4 million at March 2027. **We cannot borrow those amounts.** Loans are limited to the Borrowing Base, not the \$12 million commitment, and Sonoita sweeps all receipts against the revolver every business day. The measure that matters is Excess Availability: the Borrowing Base less loans outstanding. If it falls below \$1.5 million (the “trigger”), the bank tests our coverage covenant at quarter-end.

| **\$ thousands, month-end** | **Before plans: Excess Availability** | **After plans: Revolver** | **After plans: Borrowing Base** | **After plans: Excess Availability** | **Above (below) \$1,500 trigger** |
|-----------------------------|---------------------------------------|---------------------------|---------------------------------|--------------------------------------|-----------------------------------|
| May 2026 (actual)           | 2,208                                 | 5,112                     | 7,320                           | **2,208**                            | 708                               |
| June 2026                   | 1,908                                 | 5,412                     | 7,321                           | **1,908**                            | 408                               |
| July 2026                   | 1,794                                 | 5,290                     | 7,191                           | **1,901**                            | 401                               |
| August 2026                 | 1,604                                 | 4,849                     | 6,757                           | **1,908**                            | 408                               |
| September 2026              | 1,676                                 | 4,802                     | 6,849                           | **2,047**                            | 547                               |
| October 2026                | 900                                   | 5,364                     | 6,913                           | **1,548**                            | 48                                |
| November 2026               | 497                                   | 5,254                     | 6,774                           | **1,520**                            | 20                                |
| December 2026               | 131                                   | 5,217                     | 6,515                           | **1,298**                            | \(202\)                           |
| January 2027                | 7                                     | 5,289                     | 6,607                           | **1,318**                            | \(182\)                           |
| February 2027               | \(196\)                               | 5,309                     | 6,497                           | **1,188**                            | \(312\)                           |
| March 2027                  | \(508\)                               | 5,270                     | 6,219                           | **949**                              | \(551\)                           |
| April 2027                  | \(947\)                               | 5,603                     | 6,187                           | **584**                              | \(916\)                           |
| May 2027                    | (1,228)                               | 5,811                     | 6,190                           | **378**                              | (1,122)                           |
| June 2027                   | (1,492)                               | 6,001                     | 6,190                           | **189**                              | (1,311)                           |

(picture: Line chart of month-end Excess Availability, June 2026 to June 2027, before plans and after qualifying plans, against the \$1.5 million trigger)

*Excess Availability at month-end. Every month and formula is in the workbook (Cases 3 and 4).*

**Before plans**, loans exceed the Borrowing Base from February 2027, and the bank may demand the excess. **After qualifying plans**, we could pay our bills through June 2027, but only if both lenders leave the loans in place. Availability falls below the \$1.5 million trigger by December. October and November clear it by only \$48,000 and \$20,000. If the lenders act, the sweep would leave us without cash for payroll and suppliers.

#### 4. Loan agreements and balance sheet classification

| **Instrument**          | **Balance, March 31, 2026** | **Current in draft 3** | **Current, as required** | **Why**                                                                                                                                                                                                          |
|-------------------------|-----------------------------|------------------------|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sonoita revolver        | 5,589,219                   | 0                      | 5,589,219                | Receipts are swept to the loan at all times (s.3.2), and the bank may accelerate on a material adverse effect (s.9.1(h)). Together these make it short-term despite the 2027 maturity (ASC 470-10-45-3 to 45-6). |
| Mesquite equipment loan | 3,198,903                   | 554,638                | 3,198,903                | Once the revolver is current, the current ratio is 1.31 against 1.50. This is a default at the balance sheet date, with no cure period (s.6.2, 7.1(b)). No waiver (ASC 470-10-45-11).                            |
| Sonoita term loan       | 4,250,000                   | 1,500,000              | 4,250,000                | The Mesquite default lets Sonoita accelerate (s.9.1(e)). No waiver. Separately, the coverage covenant waived in May will probably be failed again within 12 months (ASC 470-10-45-1).                            |
| **Total**               | **13,038,122**              | **2,054,638**          | **13,038,122**           | **Current ratio falls from 2.29 to 0.92. Working capital is negative \$1,385,912.**                                                                                                                              |

Draft 3 classified debt by due date, “consistent with the prior year.” The facts changed on September 26, 2025, when the Second Amendment made the sweep permanent. The March 31, 2025 classification does not change.

**The May 22 waiver does not help.** It covers only the coverage shortfall at March 31, 2026 and says it waives no other default, known or not. In it we also confirmed that no default existed under other debt. On this analysis that was incorrect, which is a further matter for the bank to waive (s.9.1(d)). Nor does it bind Mesquite, under whose agreement the same shortfall was a default (s.7.1(d)).

**More failures are ahead within the year:**

- **Coverage covenant.** The May 22 letter says it “will be tested on September 30, 2026,” whether or not availability has fallen below the trigger. It will fail then, and again on December 31 and March 31, when the trigger will have been met. New equity or subordinated debt cannot cure it (s.8.2).

- **Audit report.** Sonoita requires audited statements by July 29, 2026 with no going concern language (s.6.1(a)). A report that refers to our conclusion would be a default with no cure period.

- **Mesquite, next year-end.** We project a current ratio of 1.03 at March 31, 2027, because both Sonoita loans mature on September 30, 2027. A one-time waiver is not enough; the covenant itself must change. That maturity falls three months after the evaluation period and has no refinancing arranged.

| **Sonoita coverage covenant, four quarters ended** | **Mar. 31, 2026 (waived)** | **Sept. 30, 2026** | **Dec. 31, 2026** | **Mar. 31, 2027** |
|----------------------------------------------------|----------------------------|--------------------|-------------------|-------------------|
| EBITDA as defined                                  | 2,089,316                  | 1,525,756          | 1,753,323         | 1,624,747         |
| Less capital spending                              | (612,000)                  | (665,000)          | (608,000)         | (490,000)         |
| Fixed Charges (cash interest and principal)        | 3,039,786                  | 2,996,833          | 2,966,787         | 2,933,488         |
| **Ratio (minimum 1.10)**                           | **0.49**                   | **0.29**           | **0.39**          | **0.39**          |
| EBITDA shortfall                                   | 1,866,449                  | 2,435,760          | 2,118,143         | 2,092,090         |

#### 5. The June 10 liquidity plan, step by step

The plan totals \$10.8 million to March 31, 2027. We count **\$2.2 million**: steps 1 to 4, after costs the plan omits.

| **Step**                        | **Plan**       | **Counted**   | **Why**                                                                                                                                                                                                                                                                                                                                  |
|---------------------------------|----------------|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. June 5 workforce reduction  | 1,062,000      | 818,000       | Done and ratified. The plan omits \$244,000 of severance, paid June 12.                                                                                                                                                                                                                                                                  |
| 2\. Capital deferral            | 1,117,000      | 750,000       | Board-approved. \$217,000 for the Bay 4 crane is under contract and \$150,000 is safety and maintenance work, neither of which is deferred.                                                                                                                                                                                              |
| 3\. Surplus parts, lot S-14     | 530,000        | 90,000        | Signed order, Board-approved, within the s.7.5(b) limit. But the \$880,000 lot leaves the Borrowing Base, which costs us \$440,000 of borrowing.                                                                                                                                                                                         |
| 4\. Pay cuts, 401(k) match      | 558,000        | 558,000       | Board-approved, agreed in writing, effective July 1.                                                                                                                                                                                                                                                                                     |
| 5\. Second workforce reduction  | 410,000        | 0             | The Board took no action on June 9, so it cannot be counted. It would net \$134,000 by March after \$276,000 of severance, and more after that.                                                                                                                                                                                          |
| 6\. Building sale and leaseback | 5,600,000      | 0             | The letter is nonbinding and subject to the buyer’s mortgage and diligence. It also needs Board approval and the bank’s consent, at its sole discretion. If it closed, \$224,000 goes to costs and \$3.5 million must repay the term loan (s.2.8). Only **\$1.9 million** would reach the revolver.                                      |
| 7\. Loan from Mr. Dean          | 1,500,000      | 0             | The terms would meet the bank’s definition of Subordinated Debt, but he need not fund while any default is unwaived, and the bank must first sign. He has \$385,500 in cash and securities; the rest depends on a land sale due to close August 31. The buyer can extend by 45 days twice. One extension passes his September 30 expiry. |
| **Total**                       | **10,777,000** | **2,216,000** | **Effect on Excess Availability to March 31, 2027, before interest savings of \$73,000.**                                                                                                                                                                                                                                                |

Even if all seven steps closed on time, the coverage covenant would still fail on September 30, at 0.29. The bank’s willingness to ease the trigger is also not a commitment: its June 12 letter is for discussion only, and leaves the covenant level unchanged.

#### 6. For the directors: what would change this conclusion

Three terms matter here. The **trigger** is the bank’s early warning: if the amount we can still borrow falls below \$1.5 million, the bank tests our earnings. The **coverage covenant** is that test: earnings must cover loan payments with 10% to spare, and ours cover less than half. A **waiver** is a lender’s signed promise not to act on a default. Without one, either lender can call its loan.

**By June 26: nothing realistic.** Sonoita’s credit committee does not meet until July 8 and could not sign before about July 10. Nothing in our files shows that Mesquite has been asked for a waiver.

**In July: possible, but unlikely.** Both lenders are due the audited statements by July 29. If the Board holds release until then, all of the following would have to be signed first. A July release also extends the evaluation period to July 2027.

| **What must be in place**                                                                                                                                            | **Who decides**                                                            | **By when**                         | **Realistic?**                                                                                                                                           |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A. Mesquite waiver and covenant change.** Waives the March 31, 2026 defaults and resets the current ratio test for March 31, 2027.                                 | Mesquite                                                                   | July 7, before the bank’s committee | **Possible.** We have never missed a payment. They have not been asked.                                                                                  |
| **B. Sonoita waiver and amendment.** Waives the existing defaults, removes the September 30 coverage test, and lowers the trigger to \$750,000.                      | Sonoita credit committee                                                   | Vote July 8; signed by July 10      | **Uncertain.** Only the lower trigger is under discussion. Removing the September test has not been raised.                                              |
| **C. Second workforce reduction,** approved now, with notices in early January if the Cerro Pinto work ends. Without it, we fall below \$750,000 in April 2027.      | Board                                                                      | June 23                             | **Yes.** This is in the Board’s hands. Management can be ready in a week.                                                                                |
| **D. About \$500,000 more room.** With A, B and C, our lowest margin over the new trigger is \$44,000, in July 2027. Sales only 1% below forecast would wipe it out. | Sonoita (a \$500,000 trigger) and Mr. Dean (funding now from cash in hand) | Before release                      | **Doubtful.** Neither has been asked. A \$500,000 trigger adds \$250,000. Mr. Dean’s ready funds are \$385,500, and his loan needs the bank’s agreement. |

If any one is missing, the conclusion stands. If all were in place, a shorter note would still be required, and the revolver would still be current. The building sale needs about 90 days after a purchase agreement is signed, and Mr. Dean’s full loan waits on his land sale, so neither can close by July 29. Both are worth pursuing: together they would largely solve the borrowing shortage, though not the defaults.

**We recommend that on June 23 the Board:**

- **Hold the release,** with a decision on July 22 and delivery no later than July 29. Neither loan agreement requires the statements sooner. Releasing on June 26 would put us in breach of the bank’s audit report condition before we have asked for relief. If any item above is missing on July 22, release with the Appendix A note, updated. This needs Rincon Vista’s agreement.

- **Approve the second reduction now,** conditional on the Cerro Pinto work ending.

- **Direct management, with counsel, to notify both lenders at once** and request the waivers, including one for the audit report condition. The bank is owed prompt notice of any default (s.6.1(e)), and each draw repeats our statement that none exists. The risk is that the bank stops lending, so we should ask it to keep funding while we talk.

- **Ask Mr. Dean** what he can fund now, without waiting for the land sale.

#### 7. Assumptions and open points

- **Lot S-14 value.** The signed price is \$350,000 below cost. We think this is evidence of a write-down at March 31, 2026 and want to settle it with you before issuance. Draft 3 does not record it. It would turn net income of \$151,453 into a loss of \$198,547 and cut May availability by \$175,000. It would not change our conclusion.

- **Insurance recovery.** Casualty proceeds not spent on repair or replacement within 180 days must prepay the bank (s.2.8). The files do not show how the \$620,000 was used. We will confirm; if it was not spent, there is another unwaived default.

- **September 30 test.** We read the May 22 letter as written. If the bank meant to test only after a trigger, the first failure is December 31.

- **Dos Cabezas.** If won on the June 5 terms, availability would stay above \$1.5 million through June 2027, by as little as \$48,000. The September 30 test would still fail.

- **Forecast basis.** June 5 operating rates and payment timing hold throughout. July 2027 repeats June’s sales. Harquahala stays outside the Borrowing Base. Balances are month-end, so the trigger could be met earlier within a month. We include no default-rate interest (about \$14,000 a month) or adviser fees.

- **Mesquite certificate.** The preliminary version shows 2.29 and “in compliance.” It should not be signed.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Emeka Meyer, Director of Finance

#### Appendix A. Proposed note to the financial statements

*Amounts are from draft 3 with debt reclassified as in Section 4. The note assumes issuance on June 26, 2026 and no write-down of lot S-14. The note number is to be conformed.*

##### Note 2. Going concern

The accompanying financial statements have been prepared assuming that the Company will continue as a going concern, which contemplates the realization of assets and the settlement of liabilities in the normal course of business. The conditions described below raise substantial doubt about the Company’s ability to do so.

**Debt in default and classified as current.** The Company’s revolving line of credit with Sonoita Commerce Bank (the “Bank”) requires that all customer receipts be applied daily to the outstanding balance, and permits the Bank to accelerate the debt if it determines that a material adverse effect has occurred. Borrowings under the line are therefore classified as current, although the agreement matures on September 30, 2027. As a result, the Company’s current ratio at March 31, 2026 was below the minimum of 1.50 to 1.00 required by its equipment loan agreement with Mesquite Equipment Finance, LLC. This is a default under the equipment loan and, through a cross-default provision, an event of default under the Bank agreement. The defaults have not been waived, and each lender may demand immediate repayment. Accordingly, all outstanding debt of \$13,038,122 is classified as current at March 31, 2026. It consists of revolving loans of \$5,589,219, a term loan of \$4,250,000 and an equipment loan of \$3,198,903. Current liabilities exceeded current assets by \$1,385,912. The Company does not have the resources to repay this debt if it is called.

**Expected covenant violations.** The Company’s fixed charge coverage ratio for the four quarters ended March 31, 2026 was 0.49 to 1.00, against a minimum of 1.10 to 1.00 under the Bank agreement. The Bank waived that violation on May 22, 2026. The covenant will next be tested on September 30, 2026, and management expects that the Company will not comply at that date or at December 31, 2026. The Bank agreement also requires delivery, by July 29, 2026, of audited financial statements with a report that contains no reference to going concern. Management does not expect to meet that requirement. Each of these would be a further event of default.

**Loss of customer work.** On June 11, 2026, a customer that accounted for approximately 39% of fiscal 2026 revenue notified the Company that it will not renew its master services agreement, which ends on January 31, 2027. From February 1, 2027 the customer will perform wheel motor and final drive rebuilds in its own facility. That work represents approximately 48% of the customer’s scheduled releases from June 2026 through January 2027. The customer has stated that it will continue to purchase hydraulic cylinder and suspension strut work under a 24-month purchase order.

**Operating results and borrowing capacity.** Income before tax for fiscal 2026 was \$151,453, including an insurance recovery of \$620,000. Without the recovery, the Company would have reported a loss before tax of \$468,547. The amount the Company may borrow is limited by a formula based on eligible receivables and inventory. Management forecasts that unused borrowing capacity under that formula will decline substantially by June 2027.

**Management’s plans.** In June 2026 the Company eliminated 19 positions, deferred approximately \$750,000 of planned capital spending, approved the sale of surplus parts for \$530,000, and approved a 15% reduction in officer and manager salaries and suspension of its 401(k) matching contribution, both effective July 1, 2026. These measures do not cure the defaults and are not sufficient to bring the Company into compliance with its covenants.

The Company also intends to seek waivers and amendments from both lenders. It is considering a second workforce reduction and a sale and leaseback of its Tucson facility, for which it has a nonbinding letter of intent. The Company’s majority stockholder has offered a subordinated loan of \$1,500,000. The offer expires on September 30, 2026 and is conditional on the Bank’s agreement and on there being no unwaived default. These further measures have not been approved by the Board of Directors or depend on the actions of lenders and other parties outside the Company’s control. Management therefore cannot conclude that it is probable they will be carried out.

**Conclusion.** Management has concluded that substantial doubt exists about the Company’s ability to continue as a going concern within one year after June 26, 2026, the date the financial statements were available to be issued, and that its plans do not alleviate that doubt.

The financial statements do not include any adjustments to the recoverability and classification of recorded assets, or the amounts and classification of liabilities, that might be necessary if the Company is unable to continue as a going concern.
