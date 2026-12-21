# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Drug\_file\_correction\_workbook\_20260616.xlsx

[Open the file](output/Drug_file_correction_workbook_20260616.xlsx) · Excel workbook, 77 KB

**Sheet: Start here**

| Drug file correction, June 2026 |   |
|---|---|
| Detail behind the memo of Tuesday, June 16, 2026. Data as of about 10:45 that morning. |   |
| Rows to fix | 63 of 144. 12 on Wednesday night (DRUGFILE\_EMG\_20260617.csv), 51 on Friday (DRUGFILE\_STD\_20260619.csv). |
| Patients at 10% or more | 37. Prescriber and patient contacted today, event report for each. |
| Patients under 10% only | 34. Logged for the monthly meeting. |
| Other patients to call | 6: PC-10915 (ertapenem held since about 6/2) and five with bags past, or going past, 10 days: PC-10449, PC-10458, PC-10706, PC-10460, PC-10831. |
| In the outgoing fridge | 16 worksheets. Pull 6 (77 bags). Relabel and send 10. |
| Still in homes at 10% or more | 277 bags for 30 patients, counting today's. |
| Tabs |   |
| Row changes | Every row, field by field: May, now, should be, why. |
| Rows left alone | What changed in June and should stay, including ertapenem and potassium phosphates. |
| Order actions | Every order to restore, hold, make by hand or run again, in time order. |
| Thu-Fri run list | What each Thursday and Friday worksheet should say. |
| Manual worksheets, PN by hand | First calculation for each by-hand worksheet. Needs the second pharmacist. |
| By patient | Who got what, what is left, what to tell them. Sorted in call order. |
| What went out | The worksheet-level record behind By patient. |
| Tickets | Replies to paste. |
| Wed night check | Judy's check sheet for the 12 rows. |
| Stock to order | Before 2 pm today. |
| Register lines | For the override register. |
| What I assumed |   |
| Contents of each bag | Volume used on the worksheet times the strength on the label Randy read on 6/15. Cefazolin: every June batch was the new vial, as he noted, including the sheets printed on 5/29. |
| What was ordered | The prescriber's dose. Dose edits with no prescriber reference (seven orders) are not counted as orders. |
| Bags left | Used on schedule. Nobody has counted what is in a home; ask on the call. |
| 10-day limit | USP &lt;797&gt; in force since 11/1/2023, Category 2, aseptic, sterile starting components, no sterility test. Our shorter 9-day values stay at 9. Nothing here lengthens a date. |
| AmBisome and Unasyn | Thursday batch covers 4 days and Monday 3, as in the log. PN runs 7. |
| Log gaps | 53 worksheet numbers between 88212 and 88497 are not in the log. I took them as voided. Frank should confirm, because a missing sheet would be a missing patient here. |
| Home-mixed drugs | No worksheet, so the log says nothing about them. The only one with a problem I can see is O-55394. |

**Sheet: Row changes**

| Every row being changed |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 63 rows: 12 on Wednesday night, 51 on Friday. One line per field. "Now" is this morning's export. Labels are from Randy's shelf check, 6/15. |   |   |   |   |   |   |   |   |
| Every one of these rows also goes to LOCAL\_OVR = Y, SRC = LOCAL, EFF\_DATE = load date. All other columns, including the June NDC, labeler and price, stay as they are now. |   |   |   |   |   |   |   |   |
| Load | Item | Description | Field | May 29 | Now | Should be | Why | Orders due Thu/Fri |
| Wed 6/17 | IV01037 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | VOL\_ML | 12 | 12 | 12.5 | Label: 4 mg/mL, so 50 mg is in 12.5 mL. The 12 is the diluent added. It was entered that way in 2021 (register), so May was wrong too. | O-55272 |
| Wed 6/17 | IV01037 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | SUBST\_GRP | AMPHB-LIPO | AMPHB | AMPHB-LIPO | Corvant put conventional and liposomal amphotericin B in one group (R-16). If liposomal is short, InfuTrak picks conventional with no prompt. | O-55272 |
| Wed 6/17 | IV01037 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55272 |
| Wed 6/17 | IV01043 | AMPICILLIN-SULBACTAM 3 G VIAL | STR\_QTY | 3 | 2 | 3 | Our orders are in total grams (both drugs). Corvant now counts the first ingredient only (R-11). Register entry put back. | O-55227, O-55232, O-55233 |
| Wed 6/17 | IV01043 | AMPICILLIN-SULBACTAM 3 G VIAL | VOL\_ML | 8 | 6.4 | 8 | Label: withdraw 8.0 mL at 375 mg/mL. The file has the diluent added (6.4). | O-55227, O-55232, O-55233 |
| Wed 6/17 | IV01059 | CALCIUM GLUCONATE 10% 100 ML BULK VIAL | ALT\_QTY\_PER\_ML | 0.465 | 0.2325 | 0.465 | Our orders are in mEq. Corvant switched to mmol (R-14), half the number for a divalent ion, so InfuTrak draws double. | O-55404, O-55406, O-55408, O-55410 |
| Wed 6/17 | IV01059 | CALCIUM GLUCONATE 10% 100 ML BULK VIAL | ALT\_UNIT | MEQ | MMOL | MEQ | Goes with the mEq quantity. | O-55404, O-55406, O-55408, O-55410 |
| Wed 6/17 | IV01071 | CEFAZOLIN 10 G BULK VIAL | VOL\_ML | 100 | 45 | 50 | New labeler (Kestrel). Label: add 45 mL, 1 g per 5 mL, so 10 g is in 50 mL. The file has the diluent added (45). May's 100 belonged to the old Sanbury vial and must not come back: it gives double doses. | O-55153, O-55155, O-55160, O-55165, O-55170, O-55175 |
| Wed 6/17 | IV01071 | CEFAZOLIN 10 G BULK VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55153, O-55155, O-55160, O-55165, O-55170, O-55175 |
| Wed 6/17 | IV01076 | CEFEPIME 2 G VIAL | VOL\_ML | 12.5 | 10 | 12.5 | Label: IV: add 10 mL. Approx avail vol 12.5 mL, 160 mg/mL. 2 G is in 12.5 mL. The file has the diluent added (Corvant note R-07). | O-55179, O-55188, O-55193, O-55195, O-55197 |
| Wed 6/17 | IV01076 | CEFEPIME 2 G VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55179, O-55188, O-55193, O-55195, O-55197 |
| Wed 6/17 | IV01085 | CEFTAZIDIME 6 G BULK VIAL | VOL\_ML | 30 | 26 | 30 | Label: Add 26 mL. Approx 200 mg/mL. 6 G is in 30 mL. The file has the diluent added (Corvant note R-07). | O-55200, O-55201 |
| Wed 6/17 | IV01085 | CEFTAZIDIME 6 G BULK VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55200, O-55201 |
| Wed 6/17 | IV01100 | CEFTRIAXONE 10 G BULK VIAL | VOL\_ML | 100 | 95 | 100 | Label: Add 95 mL. Each mL = 100 mg. 10 G is in 100 mL. The file has the diluent added (Corvant note R-07). | O-55115, O-55118, O-55123, O-55133, O-55135, O-55139 |
| Wed 6/17 | IV01100 | CEFTRIAXONE 10 G BULK VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55115, O-55118, O-55123, O-55133, O-55135, O-55139 |
| Wed 6/17 | IV01364 | MAGNESIUM SULFATE 50% 50 ML VIAL | ALT\_QTY\_PER\_ML | 4.06 | 2.03 | 4.06 | Our orders are in mEq. Corvant switched to mmol (R-14), half the number for a divalent ion, so InfuTrak draws double. | O-55322, O-55404, O-55406, O-55408, O-55410 |
| Wed 6/17 | IV01364 | MAGNESIUM SULFATE 50% 50 ML VIAL | ALT\_UNIT | MEQ | MMOL | MEQ | Goes with the mEq quantity. | O-55322, O-55404, O-55406, O-55408, O-55410 |
| Wed 6/17 | IV01364 | MAGNESIUM SULFATE 50% 50 ML VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55322, O-55404, O-55406, O-55408, O-55410 |
| Wed 6/17 | IV01439 | PENICILLIN G POTASSIUM 20 MU VIAL | VOL\_ML | 40 | 31.5 | 40 | Label: Add 31.5 mL for 500,000 units/mL. 20 MU is in 40 mL. The file has the diluent added (Corvant note R-07). | O-55208, O-55213, O-55220 |
| Wed 6/17 | IV01439 | PENICILLIN G POTASSIUM 20 MU VIAL | SUBST\_GRP | PENG-K | PENG | PENG-K | Vendor group PENG includes IM benzathine and the sodium salt. Potassium salt stands alone. | O-55208, O-55213, O-55220 |
| Wed 6/17 | IV01439 | PENICILLIN G POTASSIUM 20 MU VIAL | BUD\_REF\_D | 14 | 14 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 14, same as May. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55208, O-55213, O-55220 |
| Wed 6/17 | IV01440 | PENICILLIN G POTASSIUM 5 MU VIAL | VOL\_ML | 10 | 8.2 | 10 | Label: Add 8.2 mL for 500,000 units/mL. 5 MU is in 10 mL. The file has the diluent added (Corvant note R-07). | O-55225 |
| Wed 6/17 | IV01440 | PENICILLIN G POTASSIUM 5 MU VIAL | SUBST\_GRP | PENG-K | PENG | PENG-K | Vendor group PENG includes IM benzathine and the sodium salt. Potassium salt stands alone. | O-55225 |
| Wed 6/17 | IV01440 | PENICILLIN G POTASSIUM 5 MU VIAL | BUD\_REF\_D | 14 | 14 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 14, same as May. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55225 |
| Wed 6/17 | IV01453 | PIPERACILLIN-TAZOBACTAM 40.5 G BULK VIAL | STR\_QTY | 40.5 | 36 | 40.5 | Our orders are in total grams (both drugs). Corvant now counts the first ingredient only (R-11). Register entry put back. | O-55237, O-55239, O-55240, O-55243 |
| Wed 6/17 | IV01453 | PIPERACILLIN-TAZOBACTAM 40.5 G BULK VIAL | VOL\_ML | 180 | 152 | 180 | Label: 36 g pip + 4.5 g tazo. Add 152 mL. Each mL = 200 mg pip / 25 mg tazo. 40.5 G is in 180 mL. The file has the diluent added (Corvant note R-07). | O-55237, O-55239, O-55240, O-55243 |
| Wed 6/17 | IV01453 | PIPERACILLIN-TAZOBACTAM 40.5 G BULK VIAL | BUD\_REF\_D | 9 | 28 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55237, O-55239, O-55240, O-55243 |
| Wed 6/17 | IV01558 | VANCOMYCIN 10 G BULK VIAL | VOL\_ML | 100 | 95 | 100 | Label: Add 95 mL. 100 mg/mL. 10 G is in 100 mL. The file has the diluent added (Corvant note R-07). | O-55265, O-55266, O-55268, O-55269 |
| Wed 6/17 | IV01558 | VANCOMYCIN 10 G BULK VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55265, O-55266, O-55268, O-55269 |
| Fri 6/19 | IV01021 | AMIKACIN 250 MG/ML 4 ML VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | none |
| Fri 6/19 | IV01030 | AMPHOTERICIN B 50 MG VIAL | SUBST\_GRP | AMPHB-CONV | AMPHB | AMPHB-CONV | Conventional must never stand in for liposomal. | none |
| Fri 6/19 | IV01042 | AMPICILLIN 10 G BULK VIAL | VOL\_ML | 100 | 94 | 100 | Label: Add 94 mL. 100 mg/mL. 10 G is in 100 mL. The file has the diluent added (Corvant note R-07). | none |
| Fri 6/19 | IV01044 | AZITHROMYCIN 500 MG VIAL | VOL\_ML | 5 | 4.8 | 5 | Label: Add 4.8 mL SWFI. 100 mg/mL. 500 MG is in 5 mL. The file has the diluent added (Corvant note R-07). | none |
| Fri 6/19 | IV01051 | CALCIUM CHLORIDE 10% 10 ML VIAL | ALT\_QTY\_PER\_ML | 1.36 | 0.68 | 1.36 | Our orders are in mEq. Corvant switched to mmol (R-14), half the number for a divalent ion, so InfuTrak draws double. | none |
| Fri 6/19 | IV01051 | CALCIUM CHLORIDE 10% 10 ML VIAL | ALT\_UNIT | MEQ | MMOL | MEQ | Goes with the mEq quantity. | none |
| Fri 6/19 | IV01054 | CALCIUM GLUCONATE 10% 10 ML VIAL | ALT\_QTY\_PER\_ML | 0.465 | 0.2325 | 0.465 | Our orders are in mEq. Corvant switched to mmol (R-14), half the number for a divalent ion, so InfuTrak draws double. | none |
| Fri 6/19 | IV01054 | CALCIUM GLUCONATE 10% 10 ML VIAL | ALT\_UNIT | MEQ | MMOL | MEQ | Goes with the mEq quantity. | none |
| Fri 6/19 | IV01064 | CASPOFUNGIN 50 MG VIAL | VOL\_ML | 10 | 10.8 | 10 | Label: withdraw 10 mL for 50 mg. The file has the diluent added (10.8). Same correction as our 2020 override. | O-55273 |
| Fri 6/19 | IV01064 | CASPOFUNGIN 50 MG VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55273 |
| Fri 6/19 | IV01065 | CASPOFUNGIN 70 MG VIAL | VOL\_ML | 10 | 10.8 | 10 | Label: withdraw 10 mL for 70 mg. The file has the diluent added (10.8). Same correction as our 2020 override. | none |
| Fri 6/19 | IV01065 | CASPOFUNGIN 70 MG VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | none |
| Fri 6/19 | IV01068 | CEFAZOLIN 1 G VIAL | VOL\_ML | 3 | 2.5 | 3 | Label: Add 2.5 mL SWFI. Approx vol 3.0 mL, 330 mg/mL. 1 G is in 3 mL. The file has the diluent added (Corvant note R-07). | none |
| Fri 6/19 | IV01068 | CEFAZOLIN 1 G VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | none |
| Fri 6/19 | IV01078 | CEFOXITIN 10 G BULK VIAL | VOL\_ML | 100 | 93 | 100 | Label: Add 93 mL for 100 mg/mL. 10 G is in 100 mL. The file has the diluent added (Corvant note R-07). | O-55271 |
| Fri 6/19 | IV01078 | CEFOXITIN 10 G BULK VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55271 |
| Fri 6/19 | IV01088 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | STR\_QTY | 2.5 | 2 | 2.5 | Our orders are in total grams (both drugs). Corvant now counts the first ingredient only (R-11). Register entry put back. | none |
| Fri 6/19 | IV01088 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | VOL\_ML | 12 | 10 | 12 | Label: 2 g caz + 0.5 g avi. Add 10 mL. Approx vol 12 mL. 2.5 G is in 12 mL. The file has the diluent added (Corvant note R-07). | none |
| Fri 6/19 | IV01095 | CEFTRIAXONE 1 G VIAL | VOL\_ML | 10 | 9.6 | 10 | Label: Add 9.6 mL. Each mL = 100 mg. 1 G is in 10 mL. The file has the diluent added (Corvant note R-07). | O-55143 |
| Fri 6/19 | IV01095 | CEFTRIAXONE 1 G VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55143 |
| Fri 6/19 | IV01105 | CEFTRIAXONE 2 G VIAL | VOL\_ML | 20 | 19.2 | 20 | Label: Add 19.2 mL. Each mL = 100 mg. 2 G is in 20 mL. The file has the diluent added (Corvant note R-07). | O-55142 |
| Fri 6/19 | IV01105 | CEFTRIAXONE 2 G VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55142 |
| Fri 6/19 | IV01127 | DAPTOMYCIN 500 MG VIAL | BUD\_REF\_D | 14 | 14 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 14, same as May. The 14 on the register is from the old "low risk" category, so it is not put back. | O-55277, O-55282, O-55285, O-55288, O-55292 |
| Fri 6/19 | IV01132 | DEFEROXAMINE 2 G VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55343 |
| Fri 6/19 | IV01186 | DOBUTAMINE 12.5 MG/ML 40 ML VIAL | BUD\_REF\_D | 9 | 14 | 9 | Our own value on the register, inside today's 10-day limit. Corvant's figure is chemical stability only (R-19). | O-55315 |
| Fri 6/19 | IV01218 | FAMOTIDINE 10 MG/ML 20 ML VIAL | BUD\_REF\_D | 14 | 14 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 14, same as May. The 14 on the register is from the old "low risk" category, so it is not put back. | none |
| Fri 6/19 | IV01220 | FENTANYL 50 MCG/ML 50 ML VIAL | BUD\_REF\_D | 14 | 30 | 10 | USP &lt;797&gt; (in force since 11/1/2023) allows 10 days refrigerated for what we make: aseptic, sterile starting components, no sterility test. The file has 30. The 14 on the register is from the old "low risk" category, so it is not put back. | none |

… (42 more rows in the original file)

**Sheet: Rows left alone**

| Changed on June 1, and staying that way |   |   |   |   |   |
|---|---|---|---|---|---|
| 81 rows are in neither file. On June 1 they changed only in price or date, apart from the ones below, and they match the label wherever Randy had the box. These are the ones somebody may ask to have put back. |   |   |   |   |   |
| Item | What | Field | May 29 | Now | Why it stays |
| IV01216 | Ertapenem 1 g | DIL\_ALLOW | NS;D5W | NS | Current label allows sodium chloride 0.9% only (Corvant section 4). Ertapenem breaks down in dextrose. Our 2017 override was wrong. Take it off the register. Order O-55394 changes instead. |
| IV01472 | Potassium phosphates | ALT2\_QTY\_PER\_ML | 4.4 | 4.7 | Vial on the shelf since 5/26 is 4.7 mEq K per mL. Going back to 4.4 would put about 3% too much potassium in PN. Only the unit text changes (Friday). |
| IV01071 | Cefazolin 10 g | NDC11, LABELER | Sanbury | Kestrel Inj | Kestrel vial is what we use. (Its volume is corrected, to 50 and not to May's 100.) |
| IV01100, IV01351, IV01392, IV01393, IV01426, IV01472, IV01531 | Other source changes | NDC11, LABELER | old source | new source | NDC on file matches the box for every item Randy checked (78 of 78). |
| 103 rows | Price updates | WAC\_PKG | May price | June price | Current price. Kept in the correction files too. |
| IV01127, IV01392, IV01556 and others | Powders | VOL\_ML | same | same | Label volume and file volume agree. Only the dating changes, where listed. |
| IV01045, IV01080, IV01122, IV01188, IV01304, IV01369 | Powders with no clinical change | all | same | same | Checked against the label. Right. |
| IV01356 with IV01363 and IV01364 | Magnesium group MGSO4 | SUBST\_GRP | MGSO4 | MGSO4 | Not changed by the load. Same drug and salt, different strength. Worth a look before July, not an error. |

**Sheet: Order actions**

| Orders to change, hold, make by hand or run again |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| In time order. "Restore" lines put back the prescriber's own dose. PP-418 section 3 still wants the prescriber reference recorded, so enter the original order's reference. |   |   |   |   |   |   |   |   |   |
| Holding the order first matters: an order on hold prints no worksheet at 04:00, so nobody can make the wrong one by mistake (site guide 3.7). |   |   |   |   |   |   |   |   |   |
| # | When | Order | Patient | Drug | Action | Now | To | Why | Who |
| 1 | Today, now | O-55396 | PC-10918 | PN | Hold | Active, next batch 6/22 | On hold | Suspected calcium phosphate in the PN. No new bag until the prescriber restarts it and the mix is rechecked. | Covering pharmacist |
| 2 | Today, now | O-55394 | PC-10915 | Ertapenem | New prescriber order | D5W 50 mL, on hold | NS 50 mL, released | Ertapenem cannot go in D5W. 50 mL of NS is 7.7 mEq sodium (177 mg) a day. | Hiroshi (prescriber) |
| 3 | Today, by 4:30 pm | O-55400 | PC-10923 | PN | Pull from outgoing fridge | Worksheet 88496, 7 bags staged | Quarantine, do not send | Calcium 20 mEq sent, 10 ordered (+100%). | Randy / IV room |
| 4 | Today, by 4:30 pm | O-55402 | PC-10928 | PN | Pull from outgoing fridge | Worksheet 88497, 7 bags staged | Quarantine, do not send | Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 19.9 mEq sent, 10 ordered (+99%). | Randy / IV room |
| 5 | Today, by 4:30 pm | O-55147 | PC-10479 | Cefazolin | Pull from outgoing fridge | Worksheet 88482, 21 bags staged | Quarantine, do not send | 1.8 g sent, 2 ordered (-10%). | Randy / IV room |
| 6 | Today, by 4:30 pm | O-55150 | PC-10481 | Cefazolin | Pull from outgoing fridge | Worksheet 88483, 21 bags staged | Quarantine, do not send | 1.8 g sent, 2 ordered (-10%). | Randy / IV room |
| 7 | Today, by 4:30 pm | O-55182 | PC-10544 | Cefepime | Pull from outgoing fridge | Worksheet 88484, 14 bags staged | Quarantine, do not send | 0.8 g sent, 1 ordered (-20%). | Randy / IV room |
| 8 | Today, by 4:30 pm | O-55223 | PC-10596 | Penicillin G Potassium | Pull from outgoing fridge | Worksheet 88485, 7 bags staged | Quarantine, do not send | 14.2 MU sent, 18 ordered (-21%). | Randy / IV room |
| 9 | Today, by 4:30 pm | O-55107 | PC-10429 | Ceftriaxone | Change date on label, then send | Worksheet 88480, label 7/16 | Label 6/26 | 1.9 g sent, 2 ordered (-5%). Under 10%, logged. Date is past our 10-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 10 | Today, by 4:30 pm | O-55110 | PC-10435 | Ceftriaxone | Change date on label, then send | Worksheet 88481, label 7/16 | Label 6/26 | 1.9 g sent, 2 ordered (-5%). Under 10%, logged. Date is past our 10-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 11 | Today, by 4:30 pm | O-55235 | PC-10645 | Piperacillin-Tazobactam | Change date on label, then send | Worksheet 88486, label 7/14 | Label 6/25 | 12.82 g sent, 13.5 ordered (-5%). Under 10%, logged. Date is past our 9-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 12 | Today, by 4:30 pm | O-55256 | PC-10686 | Oxacillin | Change date on label, then send | Worksheet 88488, label 6/30 | Label 6/25 | 11.16 g sent, 12 ordered (-7%). Under 10%, logged. Date is past our 9-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 13 | Today, by 4:30 pm | O-55260 | PC-10689 | Vancomycin | Change date on label, then send | Worksheet 88489, label 7/16 | Label 6/26 | 1190 mg sent, 1250 ordered (-5%). Under 10%, logged. Date is past our 10-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 14 | Today, by 4:30 pm | O-55276 | PC-10722 | Caspofungin | Change date on label, then send | Worksheet 88491, label 6/30 | Label 6/25 | 54 mg sent, 50 ordered (+8%). Under 10%, logged. Date is past our 9-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 15 | Today, by 4:30 pm | O-55289 | PC-10744 | Daptomycin | Change date on label, then send | Worksheet 88492, label 6/30 | Label 6/26 | Dose is right. Date is past our 10-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 16 | Today, by 4:30 pm | O-55295 | PC-10751 | Micafungin | Change date on label, then send | Worksheet 88493, label 6/30 | Label 6/25 | Dose is right. Date is past our 9-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 17 | Today, by 4:30 pm | O-55310 | PC-10767 | Milrinone | Change date on label, then send | Worksheet 88494, label 6/30 | Label 6/25 | Dose is right. Date is past our 9-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 18 | Today, by 4:30 pm | O-55321 | PC-10788 | Magnesium Sulfate | Change date on label, then send | Worksheet 88495, label 6/30 | Label 6/25 | Dose is right. Date is past our 9-day limit. Needs Hiroshi's OK (memo, decision 3). | Pharmacist |
| 19 | Today, on the 4:30 van | O-55150 | PC-10481 | Cefazolin | Make by hand | Bags in the home not usable | 5 bags for 6/16 to 6/17 | Replaces the 4 g bags (worksheet 88358) still in the home. Fewer if some of today's doses are already in. | Two pharmacists, then IV room |
| 20 | Today, on the 4:30 van | O-55133 | PC-10449 | Ceftriaxone | Make by hand | Bags in the home not usable | 4 bags for 6/16 to 6/19 | Replaces bags past 10 days since 6/14 (worksheet 88271). | Two pharmacists, then IV room |
| 21 | Today, on the 4:30 van | O-55135 | PC-10458 | Ceftriaxone | Make by hand | Bags in the home not usable | 5 bags for 6/16 to 6/20 | Replaces bags past 10 days since 6/15 (worksheet 88300). | Two pharmacists, then IV room |
| 22 | Wed 6/17, Wednesday van | O-55410 | PC-10939 | PN | Make by hand | Every bag in the home has extra calcium and magnesium | 4 bags for 6/17 to 6/20 | Covers the nights until the corrected file or the next batch takes over. See PN by hand. | Two pharmacists, then IV room |
| 23 | Wed 6/17, Wednesday van | O-55400 | PC-10923 | PN | Make by hand | Every bag in the home has double calcium | 2 bags for 6/17 to 6/18 | Covers the nights until the corrected file or the next batch takes over. See PN by hand. | Two pharmacists, then IV room |
| 24 | Wed 6/17, Wednesday van | O-55406 | PC-10935 | PN | Make by hand | Every bag in the home has extra calcium and magnesium | 3 bags for 6/17 to 6/19 | Covers the nights until the corrected file or the next batch takes over. See PN by hand. | Two pharmacists, then IV room |
| 25 | Wed 6/17, Wednesday van | O-55402 | PC-10928 | PN | Make by hand | Every bag in the home has extra calcium and magnesium | 2 bags for 6/17 to 6/18 | Covers the nights until the corrected file or the next batch takes over. See PN by hand. | Two pharmacists, then IV room |
| 26 | Wed 6/17, Wednesday van | O-55398 | PC-10920 | PN | Make by hand | Every bag in the home has extra calcium and magnesium | 2 bags for 6/17 to 6/18 | Covers the nights until the corrected file or the next batch takes over. See PN by hand. | Two pharmacists, then IV room |
| 27 | Wed 6/17, Wednesday van | O-55404 | PC-10933 | PN | Make by hand | Every bag in the home has extra calcium and magnesium | 4 bags for 6/17 to 6/20 | Covers the nights until the corrected file or the next batch takes over. See PN by hand. | Two pharmacists, then IV room |
| 28 | Wed 6/17, Wednesday van | O-55147 | PC-10479 | Cefazolin | Make by hand | Staged batch pulled | 21 bags for 6/18 to 6/24 | Remake of staged worksheet 88482 (1.8 g in each bag). | Two pharmacists, then IV room |
| 29 | Wed 6/17, Wednesday van | O-55150 | PC-10481 | Cefazolin | Make by hand | Staged batch pulled | 21 bags for 6/18 to 6/24 | Remake of staged worksheet 88483 (1.8 g in each bag). | Two pharmacists, then IV room |
| 30 | Wed 6/17, Wednesday van | O-55182 | PC-10544 | Cefepime | Make by hand | Staged batch pulled | 14 bags for 6/18 to 6/24 | Remake of staged worksheet 88484 (0.8 g in each bag). | Two pharmacists, then IV room |
| 31 | Wed 6/17, Wednesday van | O-55223 | PC-10596 | Penicillin G Potassium | Make by hand | Staged batch pulled | 7 bags for 6/18 to 6/24 | Remake of staged worksheet 88485 (14.2 MU in each bag). | Two pharmacists, then IV room |
| 32 | Wed night, after the load is checked, before 04:00 | O-55208 | PC-10577 | Penicillin G Potassium | Restore dose | 30.5 MU | 24 MU | Raised 6/8 to force a 48 mL draw (Hassan, no prescriber). If it stays, the corrected row makes 30.5 MU (+27%). | Covering pharmacist, Judy checks |
| 33 | Wed night, after the load is checked, before 04:00 | O-55213 | PC-10581 | Penicillin G Potassium | Restore dose | 22.9 MU | 18 MU | Prescriber order TO-61147 (6/11) is 18 MU; 22.9 keeps the old factor. CrCl 38. If it stays, +27%. | Covering pharmacist, Judy checks |
| 34 | Wed night, after the load is checked, before 04:00 | O-55179 | PC-10535 | Cefepime | Restore dose | 2.5 g | 2 g | Raised 6/10, no reference and no comment. The 12.5 mL it gave was 2 g. If it stays, +25%. | Covering pharmacist, Judy checks |
| 35 | Wed night, after the load is checked, before 04:00 | O-55227 | PC-10614 | Ampicillin-Sulbactam | Restore dose | 2.5 g | 3 g | Lowered 6/10 to get one vial per dose (no prescriber). If it stays, 17% low. | Covering pharmacist, Judy checks |
| 36 | Wed night, after the load is checked, before 04:00 | O-55200 | PC-10566 | Ceftazidime | Restore dose | 6.9 g | 6 g | Raised 6/11, comment "corr", no prescriber. If it stays, +15%. | Covering pharmacist, Judy checks |
| 37 | Wed night, after the load is checked, before 04:00 | O-55400 | PC-10923 | PN | Restore dose | Magnesium 6 mEq | Magnesium 12 mEq | Halved 6/8 because the draw had doubled (no prescriber). If it stays, half the magnesium ordered. | Covering pharmacist, Judy checks |
| 38 | Wed night, after the load is checked, before 04:00 | O-55133 | PC-10449 | Ceftriaxone | Days supply | 14 | 7 | Two weeks will not fit inside 10 days. Switched to 14 after ticket HD-20430. | Covering pharmacist |
| 39 | Wed night, after the load is checked, before 04:00 | O-55135 | PC-10458 | Ceftriaxone | Days supply | 14 | 7 | Two weeks will not fit inside 10 days. Switched to 14 after ticket HD-20430. | Covering pharmacist |
| 40 | Wed night, after the load is checked, before 04:00 | O-55176 | PC-10529 | Cefazolin | Days supply | 14 | 7 | Two weeks will not fit inside 10 days. Switched to 14 after ticket HD-20430. | Covering pharmacist |
| 41 | Wed night, after the load is checked, before 04:00 | O-55270 | PC-10706 | Vancomycin | Days supply | 14 | 7 | Two weeks will not fit inside 10 days. Switched to 14 after ticket HD-20430. | Covering pharmacist |
| 42 | Wed night, after the load is checked, before 04:00 | O-55136 | PC-10460 | Ceftriaxone | Days supply | 14 | 7 | Two weeks will not fit inside 10 days. Switched to 14 after ticket HD-20430. | Covering pharmacist |
| 43 | Wed night, after the load is checked, before 04:00 | O-55351 | PC-10831 | Tobramycin | Days supply | 14 | 7 | Two weeks will not fit inside 10 days. Switched to 14 after ticket HD-20430. | Covering pharmacist |
| 44 | Wed night, after the load is checked, before 04:00 | O-55183 | PC-10548 | Cefepime | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 5: 15 bags for 6/19 to 6/23 | Cefepime 20% low in the home (88461). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 45 | Wed night, after the load is checked, before 04:00 | O-55206 | PC-10568 | Ceftazidime | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 5: 5 bags for 6/19 to 6/23 | Ceftazidime 13% low in the home (88463). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 46 | Wed night, after the load is checked, before 04:00 | O-55218 | PC-10587 | Penicillin G Potassium | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 5: 5 bags for 6/19 to 6/23 | Penicillin G 21% low in the home (88464). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 47 | Wed night, after the load is checked, before 04:00 | O-55176 | PC-10529 | Cefazolin | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 5: 15 bags for 6/19 to 6/23 | Cefazolin 10% low and past 10 days after 6/18 (88336). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 48 | Wed night, after the load is checked, before 04:00 | O-55270 | PC-10706 | Vancomycin | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 5: 10 bags for 6/19 to 6/23 | Vancomycin past 10 days after 6/18 (88350). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 49 | Wed night, after the load is checked, before 04:00 | O-55146 | PC-10478 | Cefazolin | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/19, DAYS\_SUPPLY 4: 12 bags for 6/20 to 6/23 | Cefazolin 10% low in the home (88458). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 50 | Wed night, after the load is checked, before 04:00 | O-55172 | PC-10522 | Cefazolin | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/19, DAYS\_SUPPLY 4: 12 bags for 6/20 to 6/23 | Cefazolin 10% low in the home (88459). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 51 | Wed night, after the load is checked, before 04:00 | O-55136 | PC-10460 | Ceftriaxone | Extra run to replace bags | NEXT\_BATCH 6/24 | NEXT\_BATCH 6/19, DAYS\_SUPPLY 5: 5 bags for 6/21 to 6/25 | Ceftriaxone past 10 days after 6/20 (88374). After the worksheet prints, set NEXT\_BATCH 6/24, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 52 | Wed night, after the load is checked, before 04:00 | O-55351 | PC-10831 | Tobramycin | Extra run to replace bags | NEXT\_BATCH 6/25 | NEXT\_BATCH 6/19, DAYS\_SUPPLY 5: 5 bags for 6/22 to 6/26 | Tobramycin past 10 days after 6/21 (88424). After the worksheet prints, set NEXT\_BATCH 6/25, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 53 | Wed night, after the load is checked, before 04:00 | O-55398 | PC-10920 | PN | Extra run to replace bags | NEXT\_BATCH 6/22 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 5: 5 bags for 6/19 to 6/23 | PN, calcium and magnesium double (88479). After the worksheet prints, set NEXT\_BATCH 6/22, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 54 | Wed night, after the load is checked, before 04:00 | O-55400 | PC-10923 | PN | Extra run to replace bags | NEXT\_BATCH 6/23 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 6: 6 bags for 6/19 to 6/24 | PN, calcium double (88496, staged). After the worksheet prints, set NEXT\_BATCH 6/23, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 55 | Wed night, after the load is checked, before 04:00 | O-55402 | PC-10928 | PN | Extra run to replace bags | NEXT\_BATCH 6/23 | NEXT\_BATCH 6/18, DAYS\_SUPPLY 6: 6 bags for 6/19 to 6/24 | PN, calcium and magnesium double (88497, staged). After the worksheet prints, set NEXT\_BATCH 6/23, DAYS\_SUPPLY 7. Needs Hiroshi's OK (memo, decision 1). | Covering pharmacist |
| 56 | Hold Wed night, make Thu 6/18 | O-55143 | PC-10472 | Ceftriaxone | Hold and make by hand | Active | On hold. 7 bags for 6/20 to 6/26 | Row IV01095 waits for Friday's load. Take off hold after Friday's load. | Two pharmacists, then IV room |

… (8 more rows in the original file)

**Sheet: Thu-Fri run list**

| What Thursday's and Friday's worksheets should say |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Check the 04:00 worksheets against this before anything is made. Draws are per bag, from the corrected rows and the restored doses. |   |   |   |   |   |   |   |   |   |   |   |   |
| Type the "Use-by to print" date over the label where it says so: those rows are right on volume but still print the long date until Friday's load (site guide 3.6). |   |   |   |   |   |   |   |   |   |   |   |   |
| PN: if a sheet names IV01054, IV01363 or IV01356 in place of IV01059 or IV01364, do not make it. Those rows still double the draw until Friday. |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Run | Order | Patient | Drug | Item | Dose per bag | Draw, mL | Bags | Diluent | How | Use-by to print | Note |
| 2026-06-18 | regular | O-55115 | PC-10441 | Ceftriaxone | IV01100 | 2 g | 20 | 7 | NS 50 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55118 | PC-10445 | Ceftriaxone | IV01100 | 2 g | 20 | 7 | NS 50 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55133 | PC-10449 | Ceftriaxone | IV01100 | 2 g | 20 | 7 | NS 50 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55139 | PC-10463 | Ceftriaxone | IV01100 | 2 g | 20 | 7 | NS 50 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55143 | PC-10472 | Ceftriaxone | IV01095 | 1 g | 10 | 7 | NS 50 | By hand (order on hold) | 2026-06-28 |   |
| 2026-06-18 | regular | O-55153 | PC-10485 | Cefazolin | IV01071 | 2 g | 10 | 21 | NS 100 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55155 | PC-10494 | Cefazolin | IV01071 | 2 g | 10 | 21 | NS 100 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55160 | PC-10503 | Cefazolin | IV01071 | 2 g | 10 | 21 | NS 100 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55165 | PC-10512 | Cefazolin | IV01071 | 2 g | 10 | 21 | NS 100 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55179 | PC-10535 | Cefepime | IV01076 | 2 g | 12.5 | 14 | NS 100 | InfuTrak, corrected row | 2026-06-27 | Dose restored Wed night |
| 2026-06-18 | regular | O-55188 | PC-10552 | Cefepime | IV01076 | 2 g | 12.5 | 14 | NS 100 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55193 | PC-10561 | Cefepime | IV01076 | 2 g | 12.5 | 14 | NS 100 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55195 | PC-10562 | Cefepime | IV01076 | 2 g | 12.5 | 14 | NS 100 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55201 | PC-10567 | Ceftazidime | IV01085 | 6 g | 30 | 7 | NS 250 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55208 | PC-10577 | Penicillin G Potassium | IV01439 | 24 MU | 48 | 7 | D5W 250 | InfuTrak, corrected row | 2026-06-28 | Dose restored Wed night |
| 2026-06-18 | regular | O-55220 | PC-10593 | Penicillin G Potassium | IV01439 | 24 MU | 48 | 7 | D5W 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55225 | PC-10605 | Penicillin G Potassium | IV01440 | 12 MU | 24 | 7 | D5W 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55227 | PC-10614 | Ampicillin-Sulbactam | IV01043 | 3 g | 8 | 16 | NS 100 | InfuTrak, corrected row | 2026-06-21 | Dose restored Wed night |
| 2026-06-18 | regular | O-55232 | PC-10623 | Ampicillin-Sulbactam | IV01043 | 3 g | 8 | 16 | NS 100 | InfuTrak, corrected row | 2026-06-21 |   |
| 2026-06-18 | regular | O-55233 | PC-10627 | Ampicillin-Sulbactam | IV01043 | 3 g | 8 | 12 | NS 100 | InfuTrak, corrected row | 2026-06-21 |   |
| 2026-06-18 | regular | O-55237 | PC-10654 | Piperacillin-Tazobactam | IV01453 | 13.5 g | 60 | 7 | NS 250 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55239 | PC-10658 | Piperacillin-Tazobactam | IV01453 | 13.5 g | 60 | 7 | NS 250 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55240 | PC-10662 | Piperacillin-Tazobactam | IV01453 | 18 g | 80 | 7 | NS 250 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55248 | PC-10675 | Nafcillin | IV01402 | 12 g | 120 | 7 | NS 250 | By hand (order on hold) | 2026-06-27 |   |
| 2026-06-18 | regular | O-55265 | PC-10692 | Vancomycin | IV01558 | 1250 mg | 12.5 | 14 | NS 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55266 | PC-10693 | Vancomycin | IV01558 | 1000 mg | 10 | 14 | NS 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55268 | PC-10695 | Vancomycin | IV01558 | 1250 mg | 12.5 | 14 | NS 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | regular | O-55272 | PC-10717 | Amphotericin B Liposomal | IV01037 | 300 mg | 75 | 4 | D5W 250 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55273 | PC-10720 | Caspofungin | IV01064 | 50 mg | 10 | 7 | NS 250 | By hand (order on hold) | 2026-06-27 |   |
| 2026-06-18 | regular | O-55282 | PC-10737 | Daptomycin | IV01127 | 500 mg | 10 | 7 | NS 50 | InfuTrak, overtype the date | 2026-06-28 |   |
| 2026-06-18 | regular | O-55288 | PC-10742 | Daptomycin | IV01127 | 600 mg | 12 | 7 | NS 50 | InfuTrak, overtype the date | 2026-06-28 |   |
| 2026-06-18 | regular | O-55298 | PC-10754 | Micafungin | IV01392 | 100 mg | 5 | 7 | NS 100 | InfuTrak, overtype the date | 2026-06-27 |   |
| 2026-06-18 | regular | O-55307 | PC-10761 | Milrinone | IV01393 | 40 mg | 40 | 7 | D5W 200 | InfuTrak, overtype the date | 2026-06-27 |   |
| 2026-06-18 | regular | O-55315 | PC-10768 | Dobutamine | IV01186 | 500 mg | 40 | 7 | D5W 250 | InfuTrak, overtype the date | 2026-06-27 |   |
| 2026-06-18 | regular | O-55322 | PC-10791 | Magnesium Sulfate | IV01364 | 4 g | 8 | 7 | NS 500 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | regular | O-55325 | PC-10800 | Ondansetron | IV01426 | 32 mg | 16 | 7 | NS 100 | InfuTrak, overtype the date | 2026-06-27 |   |
| 2026-06-18 | regular | O-55336 | PC-10809 | Ganciclovir | IV01250 | 350 mg | 7 | 14 | NS 100 | InfuTrak, overtype the date | 2026-06-27 |   |
| 2026-06-18 | regular | O-55341 | PC-10813 | Pantoprazole | IV01433 | 40 mg | 10 | 14 | NS 50 | InfuTrak, overtype the date | 2026-06-27 |   |
| 2026-06-18 | regular | O-55354 | PC-10833 | Methylprednisolone Sod Succ | IV01381 | 1 g | 16 | 3 | NS 100 | By hand (order on hold) | 2026-06-25 |   |
| 2026-06-18 | extra | O-55183 | PC-10548 | Cefepime | IV01076 | 2 g | 12.5 | 15 | NS 100 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | extra | O-55206 | PC-10568 | Ceftazidime | IV01085 | 6 g | 30 | 5 | NS 250 | InfuTrak, corrected row | 2026-06-27 |   |
| 2026-06-18 | extra | O-55218 | PC-10587 | Penicillin G Potassium | IV01439 | 24 MU | 48 | 5 | D5W 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | extra | O-55176 | PC-10529 | Cefazolin | IV01071 | 2 g | 10 | 15 | NS 100 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | extra | O-55270 | PC-10706 | Vancomycin | IV01558 | 1000 mg | 10 | 10 | NS 250 | InfuTrak, corrected row | 2026-06-28 |   |
| 2026-06-18 | extra | O-55398 | PC-10920 | PN | IV01059 / IV01364 | Ca 10 mEq, Mg 16 mEq | Ca 21.5, Mg 3.9 | 5 | QS 2000 | InfuTrak, corrected rows | 2026-06-27 | Na and K lines still print MMOL until Friday. Numbers are right; correct the unit by pen. |
| 2026-06-18 | extra | O-55400 | PC-10923 | PN | IV01059 / IV01364 | Ca 10 mEq, Mg 12 mEq | Ca 21.5, Mg 3.0 | 6 | QS 1800 | InfuTrak, corrected rows | 2026-06-27 | Na and K lines still print MMOL until Friday. Numbers are right; correct the unit by pen. |
| 2026-06-18 | extra | O-55402 | PC-10928 | PN | IV01059 / IV01364 | Ca 12 mEq, Mg 10 mEq | Ca 25.8, Mg 2.5 | 6 | QS 2200 | InfuTrak, corrected rows | 2026-06-27 | Na and K lines still print MMOL until Friday. Numbers are right; correct the unit by pen. |
| 2026-06-18 | regular | O-55406 | PC-10935 | PN | IV01059 / IV01364 | Ca 10 mEq, Mg 20 mEq | Ca 21.5, Mg 4.9 | 7 | QS 2400 | InfuTrak, corrected rows | 2026-06-27 | Na and K lines still print MMOL until Friday. Numbers are right; correct the unit by pen. |
| 2026-06-18 | regular | O-55408 | PC-10937 | PN | IV01059 / IV01364 | Ca 10 mEq, Mg 14 mEq | Ca 21.5, Mg 3.4 | 7 | QS 2000 | InfuTrak, corrected rows | 2026-06-27 | Na and K lines still print MMOL until Friday. Numbers are right; correct the unit by pen. |
| 2026-06-19 | regular | O-55123 | PC-10446 | Ceftriaxone | IV01100 | 2 g | 20 | 7 | NS 50 | InfuTrak, corrected row | 2026-06-29 |   |
| 2026-06-19 | regular | O-55135 | PC-10458 | Ceftriaxone | IV01100 | 2 g | 20 | 7 | NS 50 | InfuTrak, corrected row | 2026-06-29 |   |
| 2026-06-19 | regular | O-55142 | PC-10466 | Ceftriaxone | IV01105 | 2 g | 20 | 7 | D5W 50 | By hand (order on hold) | 2026-06-29 |   |
| 2026-06-19 | regular | O-55170 | PC-10518 | Cefazolin | IV01071 | 2 g | 10 | 21 | NS 100 | InfuTrak, corrected row | 2026-06-29 |   |
| 2026-06-19 | regular | O-55175 | PC-10526 | Cefazolin | IV01071 | 1 g | 5 | 14 | NS 50 | InfuTrak, corrected row | 2026-06-29 |   |
| 2026-06-19 | regular | O-55197 | PC-10563 | Cefepime | IV01076 | 1 g | 6.3 | 14 | NS 50 | InfuTrak, corrected row | 2026-06-28 |   |

… (22 more rows in the original file)

**Sheet: Manual worksheets**

| First calculation for the by-hand worksheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| This is one calculation. PP-418 2.2 needs a pharmacist to work each one out and a second to do it again without looking. Read the vial, not this sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Make | Order | Patient | Drug | Vial label | Dose per bag | Arithmetic | Draw per bag, mL | Bags | Vials | Diluent bag | For | Use by | Why by hand | Calculated | Recalculated |
| 2026-06-16 | O-55150 | PC-10481 | Cefazolin | IV01071: Add 45 mL. 1 g per 5 mL | 2 g | 2000 ÷ 200 mg/mL | 10 | 5 | 1 | NS 100 mL | 6/16 to 6/17 | 2026-06-26 | Replaces the 4 g bags (worksheet 88358) still in the home. Fewer if some of today's doses are already in. |   |   |
| 2026-06-16 | O-55133 | PC-10449 | Ceftriaxone | IV01100: Add 95 mL. Each mL = 100 mg | 2 g | 2000 ÷ 100 mg/mL | 20 | 4 | 1 | NS 50 mL | 6/16 to 6/19 | 2026-06-26 | Replaces bags past 10 days since 6/14 (worksheet 88271). |   |   |
| 2026-06-16 | O-55135 | PC-10458 | Ceftriaxone | IV01100: Add 95 mL. Each mL = 100 mg | 2 g | 2000 ÷ 100 mg/mL | 20 | 5 | 1 | NS 50 mL | 6/16 to 6/20 | 2026-06-26 | Replaces bags past 10 days since 6/15 (worksheet 88300). |   |   |
| 2026-06-17 | O-55147 | PC-10479 | Cefazolin | IV01071: Add 45 mL. 1 g per 5 mL | 2 g | 2000 ÷ 200 mg/mL | 10 | 21 | 5 | NS 100 mL | 6/18 to 6/24 | 2026-06-27 | Remake of staged worksheet 88482 (1.8 g in each bag). |   |   |
| 2026-06-17 | O-55150 | PC-10481 | Cefazolin | IV01071: Add 45 mL. 1 g per 5 mL | 2 g | 2000 ÷ 200 mg/mL | 10 | 21 | 5 | NS 100 mL | 6/18 to 6/24 | 2026-06-27 | Remake of staged worksheet 88483 (1.8 g in each bag). |   |   |
| 2026-06-17 | O-55182 | PC-10544 | Cefepime | IV01076: IV: add 10 mL. Approx avail vol 12.5 mL, 160 mg/mL | 1 g | 1000 ÷ 160 mg/mL | 6.3 | 14 | 8 | NS 100 mL | 6/18 to 6/24 | 2026-06-26 | Remake of staged worksheet 88484 (0.8 g in each bag). |   |   |
| 2026-06-17 | O-55223 | PC-10596 | Penicillin G Potassium | IV01439: Add 31.5 mL for 500,000 units/mL | 18 MU | 18 ÷ 0.5 MU/mL | 36 | 7 | 7 | D5W 250 mL | 6/18 to 6/24 | 2026-06-27 | Remake of staged worksheet 88485 (14.2 MU in each bag). |   |   |
| 2026-06-18 | O-55143 | PC-10472 | Ceftriaxone | IV01095: Add 9.6 mL. Each mL = 100 mg | 1 g | 1000 ÷ 100 mg/mL | 10 | 7 | 7 | NS 50 mL | 6/20 to 6/26 | 2026-06-28 | Row IV01095 waits for Friday's load. |   |   |
| 2026-06-18 | O-55248 | PC-10675 | Nafcillin | IV01402: Add 93 mL. 100 mg/mL | 12 g | 12000 ÷ 100 mg/mL | 120 | 7 | 9 | NS 250 mL | 6/20 to 6/26 | 2026-06-27 | Row IV01402 waits for Friday's load. |   |   |
| 2026-06-18 | O-55273 | PC-10720 | Caspofungin | IV01064: Add 10.8 mL. 5 mg/mL. Withdraw 10 mL for 50 mg | 50 mg | 50 ÷ 5 mg/mL | 10 | 7 | 7 | NS 250 mL | 6/20 to 6/26 | 2026-06-27 | Row IV01064 waits for Friday's load. |   |   |
| 2026-06-18 | O-55354 | PC-10833 | Methylprednisolone Sod Succ | IV01381: Add 16 mL. 62.5 mg/mL | 1 g | 1000 ÷ 62.5 mg/mL | 16 | 3 | 3 | NS 100 mL | 6/18 to 6/20 | 2026-06-25 | Row IV01381 waits for Friday's load. Draw is right; its substitution group still includes the IM acetate until then. |   |   |
| 2026-06-19 | O-55142 | PC-10466 | Ceftriaxone | IV01105: Add 19.2 mL. Each mL = 100 mg | 2 g | 2000 ÷ 100 mg/mL | 20 | 7 | 7 | D5W 50 mL | 6/21 to 6/27 | 2026-06-29 | Row IV01105 waits for Friday's load. |   |   |
| 2026-06-19 | O-55271 | PC-10708 | Cefoxitin | IV01078: Add 93 mL for 100 mg/mL | 8 g | 8000 ÷ 100 mg/mL | 80 | 7 | 6 | NS 250 mL | 6/21 to 6/27 | 2026-06-28 | Row IV01078 waits for Friday's load. |   |   |

**Sheet: PN by hand**

| PN by hand, mL per bag |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One calculation only. A second pharmacist works it out again without looking (PP-418 2.2). Read the vials, not this sheet. |   |   |   |   |   |   |   |   |   |
| PC-10918 is worked out only so it is ready. Do not make it until the prescriber restarts PN and has seen the calcium and phosphate per liter. |   |   |   |   |   |   |   |   |   |
| Multivitamin is added at home (10 mL) and is not in the total. |   |   |   |   |   |   |   |   |   |
| Item | Component | How | PC-10918<br>O-55396 | PC-10939<br>O-55410 | PC-10923<br>O-55400 | PC-10935<br>O-55406 | PC-10928<br>O-55402 | PC-10920<br>O-55398 | PC-10933<br>O-55404 |
| IV01028 | Amino acids 15% | g ÷ 0.15 | 533.3 | 466.7 | 566.7 | 700 | 733.3 | 666.7 | 500 |
| IV01176 | Dextrose 70% | g ÷ 0.7 | 357.1 | 285.7 | 342.9 | 442.9 | 471.4 | 428.6 | 300 |
| IV01351 | Lipid 20% | g ÷ 0.2 | 250 | 200 | 225 | 275 | 300 | 250 | 0 |
| IV01506 | Sodium chloride 4 mEq/mL | mEq ÷ 4 | 15 | 10 | 17.5 | 27.5 | 22.5 | 20 | 15 |
| IV01479 | Sodium acetate 2 mEq/mL | mEq ÷ 2 | 20 | 20 | 15 | 20 | 20 | 15 | 10 |
| IV01472 | Potassium phosphates (P 3 mmol, K 4.7 mEq per mL) | mmol P ÷ 3 | 8 | 6 | 6 | 6.7 | 10 | 6.7 | 5 |
| IV01465 | Potassium chloride 2 mEq/mL | (total K - mL K phos x 4.7) ÷ 2 | 11.2 | 5.9 | 15.9 | 24.3 | 16.5 | 19.3 | 8.3 |
| IV01059 | Calcium gluconate 10% (0.465 mEq/mL) | mEq ÷ 0.465 | 25.8 | 21.5 | 21.5 | 21.5 | 25.8 | 21.5 | 17.2 |
| IV01364 | Magnesium sulfate 50% (4.06 mEq/mL) | mEq ÷ 4.06 | 3 | 2.5 | 3 | 4.9 | 2.5 | 3.9 | 2 |
| IV01543 | Trace elements | mL | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| IV01516 | Sterile water, QS | total - all the rest | 375.6 | 380.7 | 585.5 | 876.2 | 597 | 567.3 | 641.5 |
|   | Total, mL |   | 1600 | 1400 | 1800 | 2400 | 2200 | 2000 | 1500 |
|   | Calcium ordered, mEq |   | 12 | 10 | 10 | 10 | 12 | 10 | 8 |
|   | Magnesium ordered, mEq |   | 12 | 10 | 12 | 20 | 10 | 16 | 8 |
|   | Total potassium ordered, mEq |   | 60 | 40 | 60 | 80 | 80 | 70 | 40 |
|   | Bags to make Wednesday |   | none yet | 4 (6/17 to 6/20) | 2 (6/17 to 6/18) | 3 (6/17 to 6/19) | 2 (6/17 to 6/18) | 2 (6/17 to 6/18) | 4 (6/17 to 6/20) |
|   | Calculated by |   |   |   |   |   |   |   |   |
|   | Recalculated by |   |   |   |   |   |   |   |   |

**Sheet: By patient**

| What each patient got that did not match the order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Policy group is PP-418 section 4: 10% or more means calls today and an event report. Under 10% is logged. Hood adjustments are counted: these are the volumes actually used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Bags left" counts every bag meant for today (6/16) or later, so one or two may already be in. Call order matches the memo. Rounding to 0.1 mL (under 2%) is not listed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Call order | Patient | City | Order | Drug | Diagnosis | CrCl | Worst | Sent since 6/1, by days used | Wrong bags left in home | Wrong bags in fridge | Bags past 10 days | Tell / do | PP-418 calls | Event report |
| 1 | PC-10918 | Shafter | O-55396 | PN | short bowel syndrome | 78 | +100% | 6/3 to 6/9: Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 24 mEq sent, 12 ordered (+100%)<br>6/10 to 6/16: Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 24 mEq sent, 12 ordered (+100%)<br>6/17 to 6/23: Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 24 mEq sent, 12 ordered (+100%) | 8 | 0 | 0 | Do not hang tonight's bag. Short of breath plus clogged in-line filters: emergency evaluation today (911 if short of breath at rest). Keep every bag, set and filter. A loaner pump does not fix this. No PN until the prescriber restarts it. | Yes | Yes |
| 2 | PC-10939 | Bakersfield | O-55410 | PN | malignant bowel obstruction | 34 | +100% | 6/7 to 6/13: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 19.9 mEq sent, 10 ordered (+99%)<br>6/14 to 6/20: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 19.9 mEq sent, 10 ordered (+99%) | 5 | 0 | 0 | Do not hang any bag in the home. Kidneys clear magnesium slowly (CrCl 34): ask about weakness, drowsiness, slow pulse. Labs today. | Yes | Yes |
| 2 | PC-10923 | Delano | O-55400 | PN | radiation enteritis | 41 | +100% | 6/4 to 6/10: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 24 mEq sent, 12 ordered (+100%)<br>6/11 to 6/17: Calcium 20 mEq sent, 10 ordered (+100%)<br>6/18 to 6/24: Calcium 20 mEq sent, 10 ordered (+100%) IN FRIDGE | 2 | 7 | 0 | Do not hang any bag in the home. CrCl 41. First week had double magnesium too; since 6/11 only the calcium is double. Labs today. | Yes | Yes |
| 2 | PC-10935 | Bakersfield | O-55406 | PN | short bowel syndrome | 84 | +101% | 6/6 to 6/12: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 40.2 mEq sent, 20 ordered (+101%)<br>6/13 to 6/19: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 40.2 mEq sent, 20 ordered (+101%) | 4 | 0 | 0 | Do not hang any bag in the home. Largest magnesium load, 40 mEq a day. Labs today. | Yes | Yes |
| 2 | PC-10928 | Bakersfield | O-55402 | PN | enterocutaneous fistula | 102 | +100% | 6/4 to 6/10: Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 19.9 mEq sent, 10 ordered (+99%)<br>6/11 to 6/17: Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 19.9 mEq sent, 10 ordered (+99%)<br>6/18 to 6/24: Calcium 24 mEq sent, 12 ordered (+100%); Magnesium 19.9 mEq sent, 10 ordered (+99%) … | 2 | 7 | 0 | Do not hang any bag in the home. Labs today. | Yes | Yes |
| 2 | PC-10920 | Bakersfield | O-55398 | PN | Crohn's, high-output ileostomy | 91 | +100% | 6/3 to 6/9: Potassium 72.1 mEq sent, 70 ordered (+3%)<br>6/10 to 6/16: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 32.1 mEq sent, 16 ordered (+100%)<br>6/17 to 6/23: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 32.1 mEq sent, 16 ordered (+100%) | 8 | 0 | 0 | Do not hang any bag in the home, including the new delivery. Labs today. | Yes | Yes |
| 2 | PC-10933 | Arvin | O-55404 | PN | gastroparesis | 66 | +100% | 6/7 to 6/13: Calcium 16 mEq sent, 8 ordered (+100%); Magnesium 15.8 mEq sent, 8 ordered (+98%)<br>6/14 to 6/20: Calcium 16 mEq sent, 8 ordered (+100%); Magnesium 15.8 mEq sent, 8 ordered (+98%) | 5 | 0 | 0 | Do not hang any bag in the home. Labs today. | Yes | Yes |
| 3 | PC-10481 | Shafter | O-55150 | Cefazolin | MSSA bacteremia | 52 | +100% | 6/4 to 6/10: 1.8 g sent, 2 ordered (-10%)<br>6/11 to 6/17: 4 g sent, 2 ordered (+100%)<br>6/18 to 6/24: 1.8 g sent, 2 ordered (-10%) IN FRIDGE | 6 | 21 | 0 | Stop using the bags in the home: each has 4 g, not 2 g, every 8 h since 6/11. CrCl 52. Ask about confusion, twitching, seizure, diarrhea. Correct bags on the 4:30 van. | Yes | Yes |
| 4 | PC-10915 | Oildale | O-55394 | Ertapenem | diabetic foot infection | 70 | n/a | No worksheet (mixed at home). Order held since about 6/2, diluent reject. | 0 | 0 | 0 | Ask if any ertapenem has been given since 6/2. The order has been held since then for the diluent. Need an order for NS 50 mL, or another drug, today. | Pharmacist judgment | PIC to decide |
| 5 | PC-10449 | Ridgecrest | O-55133 | Ceftriaxone | osteomyelitis | 86 | -5% | 6/6 to 6/19: 1.9 g sent, 2 ordered (-5%) | 4 | 0 | 4 | Do not use the bags left: 10 days ended 6/14. New bags on the 4:30 van. Ask about fever or chills. | Pharmacist judgment | PIC to decide |
| 5 | PC-10458 | Tehachapi | O-55135 | Ceftriaxone | osteomyelitis | 76 | -5% | 6/7 to 6/20: 1.9 g sent, 2 ordered (-5%) | 5 | 0 | 5 | Do not use the bags left: 10 days ended 6/15. New bags on the 4:30 van. Ask about fever or chills. | Pharmacist judgment | PIC to decide |
| 6 | PC-10587 | Taft | O-55218 | Penicillin G Potassium | neurosyphilis | 112 | -21% | 6/10 to 6/16: 18.9 MU sent, 24 ordered (-21%)<br>6/17 to 6/23: 18.9 MU sent, 24 ordered (-21%) | 8 | 0 | 0 | Keep using the bags until Thursday's come, unless the prescriber says otherwise. Do not double up. | Yes | Yes |
| 6 | PC-10596 | Delano | O-55223 | Penicillin G Potassium | group B strep osteomyelitis | 75 | -21% | 6/4 to 6/10: 14.2 MU sent, 18 ordered (-21%)<br>6/11 to 6/17: 14.2 MU sent, 18 ordered (-21%)<br>6/18 to 6/24: 14.2 MU sent, 18 ordered (-21%) IN FRIDGE | 2 | 7 | 0 | Keep using the bags in the home (last one tomorrow). The staged batch is pulled and remade; new bags come Wednesday. | Yes | Yes |
| 6 | PC-10605 | Bakersfield | O-55225 | Penicillin G Potassium | actinomycosis, cervicofacial | 48 | -18% | 6/6 to 6/12: 9.85 MU sent, 12 ordered (-18%)<br>6/13 to 6/19: 9.85 MU sent, 12 ordered (-18%) | 4 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 6 | PC-10548 | McFarland | O-55183 | Cefepime | pneumonia | 100 | -20% | 6/3 to 6/9: 1.6 g sent, 2 ordered (-20%)<br>6/10 to 6/16: 1.6 g sent, 2 ordered (-20%)<br>6/17 to 6/23: 1.6 g sent, 2 ordered (-20%) | 24 | 0 | 0 | Keep using the bags until Thursday's come, unless the prescriber says otherwise. Do not double up. | Yes | Yes |
| 6 | PC-10544 | Arvin | O-55182 | Cefepime | pseudomonal UTI | 41 | -20% | 6/4 to 6/10: 1.6 g sent, 2 ordered (-20%)<br>6/11 to 6/17: 0.8 g sent, 1 ordered (-20%)<br>6/18 to 6/24: 0.8 g sent, 1 ordered (-20%) IN FRIDGE | 4 | 14 | 0 | Keep using the bags in the home (last one tomorrow). The staged batch is pulled and remade; new bags come Wednesday. | Yes | Yes |
| 6 | PC-10552 | Bakersfield | O-55188 | Cefepime | diabetic foot infection | 87 | -20% | 6/5 to 6/11: 1.6 g sent, 2 ordered (-20%)<br>6/12 to 6/18: 1.6 g sent, 2 ordered (-20%) | 6 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 6 | PC-10561 | Bakersfield | O-55193 | Cefepime | diabetic foot infection | 104 | -20% | 6/6 to 6/12: 1.6 g sent, 2 ordered (-20%)<br>6/13 to 6/19: 1.6 g sent, 2 ordered (-20%) | 8 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 6 | PC-10563 | Delano | O-55197 | Cefepime | diabetic foot infection | 33 | -20% | 6/7 to 6/13: 0.8 g sent, 1 ordered (-20%)<br>6/14 to 6/20: 0.8 g sent, 1 ordered (-20%) | 10 | 0 | 0 | Keep using the bags. Friday's regular batch will be right. | Yes | Yes |
| 6 | PC-10568 | Tehachapi | O-55206 | Ceftazidime | malignant otitis externa | 100 | -13% | 6/3 to 6/9: 5.2 g sent, 6 ordered (-13%)<br>6/10 to 6/16: 5.2 g sent, 6 ordered (-13%)<br>6/17 to 6/23: 5.2 g sent, 6 ordered (-13%) | 8 | 0 | 0 | Keep using the bags until Thursday's come, unless the prescriber says otherwise. Do not double up. | Yes | Yes |
| 6 | PC-10567 | Ridgecrest | O-55201 | Ceftazidime | CF exacerbation | 81 | -13% | 6/6 to 6/12: 5.2 g sent, 6 ordered (-13%)<br>6/13 to 6/19: 5.2 g sent, 6 ordered (-13%) | 4 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 6 | PC-10623 | Delano | O-55232 | Ampicillin-Sulbactam | aspiration pneumonia / abscess | 71 | +20% | 6/1 to 6/3: 3.6 g sent, 3 ordered (+20%)<br>6/4 to 6/7: 3.6 g sent, 3 ordered (+20%)<br>6/8 to 6/10: 3.6 g sent, 3 ordered (+20%)<br>6/11 to 6/14: 3.6 g sent, 3 ordered (+20%)<br>6/15 to 6/17: 3.6 g sent, 3 ordered (+20%) | 8 | 0 | 0 | 3.6 g every 6 h is over the 4 g a day sulbactam maximum. Ask about diarrhea and rash. Bags run out tomorrow; correct ones come Thursday. | Yes | Yes |
| 6 | PC-10627 | Oildale | O-55233 | Ampicillin-Sulbactam | diabetic foot infection | 36 | +20% | 6/8 to 6/10: 3.6 g sent, 3 ordered (+20%)<br>6/11 to 6/14: 3.6 g sent, 3 ordered (+20%)<br>6/15 to 6/17: 3.6 g sent, 3 ordered (+20%) | 6 | 0 | 0 | CrCl 36. Ask about diarrhea and rash. Bags run out tomorrow; correct ones come Thursday. | Yes | Yes |
| 7 | PC-10522 | Oildale | O-55172 | Cefazolin | osteomyelitis | 106 | +100% | 6/3 to 6/9: 4 g sent, 2 ordered (+100%)<br>6/10 to 6/16: 1.8 g sent, 2 ordered (-10%)<br>6/17 to 6/23: 1.8 g sent, 2 ordered (-10%) | 24 | 0 | 0 | First week (6/3 to 6/9) was 4 g every 8 h, finished. Since then 1.8 g. Ask about reactions that week. Keep using until Friday's bags come. | Yes | Yes |
| 7 | PC-10529 | Ridgecrest | O-55176 | Cefazolin | MSSA osteomyelitis | 73 | -10% | 6/3 to 6/9: 1.8 g sent, 2 ordered (-10%)<br>6/10 to 6/23: 1.8 g sent, 2 ordered (-10%) | 24 | 0 | 15 | Keep using through Thu 6/18. Do not use any bag after that (10 days). New bags Thursday. | Yes | Yes |
| 7 | PC-10478 | Taft | O-55146 | Cefazolin | MSSA bacteremia | 113 | -10% | 6/3 to 6/9: 1.8 g sent, 2 ordered (-10%)<br>6/10 to 6/16: 1.8 g sent, 2 ordered (-10%)<br>6/17 to 6/23: 1.8 g sent, 2 ordered (-10%) | 24 | 0 | 0 | Keep using the bags until Friday's come. Do not double up. | Yes | Yes |
| 7 | PC-10479 | Arvin | O-55147 | Cefazolin | osteomyelitis | 63 | -10% | 6/4 to 6/10: 1.8 g sent, 2 ordered (-10%)<br>6/11 to 6/17: 1.8 g sent, 2 ordered (-10%)<br>6/18 to 6/24: 1.8 g sent, 2 ordered (-10%) IN FRIDGE | 6 | 21 | 0 | Keep using the bags in the home (last one tomorrow). The staged batch is pulled and remade; new bags come Wednesday. | Yes | Yes |
| 7 | PC-10485 | Oildale | O-55153 | Cefazolin | septic arthritis | 110 | -10% | 6/5 to 6/11: 1.8 g sent, 2 ordered (-10%)<br>6/12 to 6/18: 1.8 g sent, 2 ordered (-10%) | 9 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 7 | PC-10494 | Shafter | O-55155 | Cefazolin | septic arthritis | 98 | -10% | 6/5 to 6/11: 1.8 g sent, 2 ordered (-10%)<br>6/12 to 6/18: 1.8 g sent, 2 ordered (-10%) | 9 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 7 | PC-10503 | Taft | O-55160 | Cefazolin | MSSA bacteremia | 84 | -10% | 6/6 to 6/12: 1.8 g sent, 2 ordered (-10%)<br>6/13 to 6/19: 1.8 g sent, 2 ordered (-10%) | 12 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 7 | PC-10512 | Tehachapi | O-55165 | Cefazolin | septic arthritis | 91 | -10% | 6/6 to 6/12: 1.8 g sent, 2 ordered (-10%)<br>6/13 to 6/19: 1.8 g sent, 2 ordered (-10%) | 12 | 0 | 0 | Keep using the bags. Thursday's regular batch will be right. | Yes | Yes |
| 7 | PC-10518 | Bakersfield | O-55170 | Cefazolin | osteomyelitis | 103 | -10% | 6/7 to 6/13: 1.8 g sent, 2 ordered (-10%)<br>6/14 to 6/20: 1.8 g sent, 2 ordered (-10%) | 15 | 0 | 0 | Keep using the bags. Friday's regular batch will be right. | Yes | Yes |
| 7 | PC-10526 | Bakersfield | O-55175 | Cefazolin | MSSA bacteremia | 24 | -10% | 6/7 to 6/13: 0.9 g sent, 1 ordered (-10%)<br>6/14 to 6/20: 0.9 g sent, 1 ordered (-10%) | 10 | 0 | 0 | Keep using the bags. Friday's regular batch will be right. | Yes | Yes |
| 8 | PC-10937 | Tehachapi | O-55408 | PN | chronic pseudo-obstruction | 73 | +100% | 6/5 to 6/11: Calcium 20 mEq sent, 10 ordered (+100%); Magnesium 28 mEq sent, 14 ordered (+100%) | 0 | 0 | 0 | Bags in the home now are right: keep using them. The week of 6/5 to 6/11 had double calcium and magnesium. Labs. | Yes | Yes |
| 8 | PC-10577 | Arvin | O-55208 | Penicillin G Potassium | strep endocarditis | 113 | -21% | 6/6 to 6/12: 18.9 MU sent, 24 ordered (-21%) | 0 | 0 | 0 | Only the first June week was low. Bags in the home now are right. | Yes | Yes |
| 8 | PC-10593 | Bakersfield | O-55220 | Penicillin G Potassium | strep endocarditis | 94 | -21% | 6/5 to 6/11: 18.9 MU sent, 24 ordered (-21%) | 0 | 0 | 0 | Only the first June week was low. Bags in the home now are right. | Yes | Yes |
| 8 | PC-10535 | Taft | O-55179 | Cefepime | osteomyelitis | 79 | -20% | 6/6 to 6/12: 1.6 g sent, 2 ordered (-20%) | 0 | 0 | 0 | Only the first June week was low. Bags in the home now are right (2 g), though the order reads 2.5 g. | Yes | Yes |
| 8 | PC-10562 | Bakersfield | O-55195 | Cefepime | diabetic foot infection | 76 | -20% | 6/5 to 6/11: 1.6 g sent, 2 ordered (-20%) | 0 | 0 | 0 | Only the first June week was low. Bags in the home now are right. | Yes | Yes |
| 8 | PC-10566 | Delano | O-55200 | Ceftazidime | pseudomonal osteomyelitis | 74 | -13% | 6/7 to 6/13: 5.2 g sent, 6 ordered (-13%) | 0 | 0 | 0 | Only the first June week was low. Bags in the home now are right (6 g), though the order reads 6.9 g. | Yes | Yes |
| 8 | PC-10614 | Bakersfield | O-55227 | Ampicillin-Sulbactam | diabetic foot infection | 58 | +20% | 6/1 to 6/3: 3.6 g sent, 3 ordered (+20%)<br>6/4 to 6/7: 3.6 g sent, 3 ordered (+20%)<br>6/8 to 6/10: 3.6 g sent, 3 ordered (+20%) | 0 | 0 | 0 | High from 6/1 to 6/10 only. Bags in the home now are right (3 g), though the order reads 2.5 g. | Yes | Yes |
| 9 | PC-10706 | Ridgecrest | O-55270 | Vancomycin | MRSA osteomyelitis | 97 | -5% | 6/3 to 6/9: 950 mg sent, 1000 ordered (-5%)<br>6/10 to 6/23: 950 mg sent, 1000 ordered (-5%) | 16 | 0 | 10 | Do not use any bag after Thu 6/18 (10 days). New bags Thursday. | Pharmacist judgment | PIC to decide |
| 9 | PC-10460 | Taft | O-55136 | Ceftriaxone | prosthetic joint infection | 67 | -5% | 6/5 to 6/11: 1.9 g sent, 2 ordered (-5%)<br>6/12 to 6/25: 1.9 g sent, 2 ordered (-5%) | 10 | 0 | 5 | Do not use any bag after Sat 6/20 (10 days). New bags Friday. | Pharmacist judgment | PIC to decide |
| 9 | PC-10831 | Wasco | O-55351 | Tobramycin | bronchiectasis, pseudomonas | 82 | n/a | Dose right. 14-day supply. | 0 | 0 | 5 | Dose is right. Do not use any bag after Sun 6/21 (10 days). New bags Friday. | Pharmacist judgment | PIC to decide |
| none | PC-10420 | Ridgecrest | O-55105 | Ceftriaxone | septic arthritis | 74 | -5% | 6/10 to 6/16: 1.9 g sent, 2 ordered (-5%)<br>6/17 to 6/23: 1.9 g sent, 2 ordered (-5%) | 8 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10429 | Bakersfield | O-55107 | Ceftriaxone | septic arthritis | 84 | -5% | 6/4 to 6/10: 1.9 g sent, 2 ordered (-5%)<br>6/11 to 6/17: 1.9 g sent, 2 ordered (-5%)<br>6/18 to 6/24: 1.9 g sent, 2 ordered (-5%) IN FRIDGE | 2 | 7 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10435 | Bakersfield | O-55110 | Ceftriaxone | meningitis | 98 | -5% | 6/11 to 6/17: 1.9 g sent, 2 ordered (-5%)<br>6/18 to 6/24: 1.9 g sent, 2 ordered (-5%) IN FRIDGE | 4 | 14 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10441 | Bakersfield | O-55115 | Ceftriaxone | osteomyelitis | 62 | -5% | 6/5 to 6/11: 1.9 g sent, 2 ordered (-5%)<br>6/12 to 6/18: 1.9 g sent, 2 ordered (-5%) | 3 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10445 | Bakersfield | O-55118 | Ceftriaxone | lyme, disseminated | 85 | -5% | 6/6 to 6/12: 1.9 g sent, 2 ordered (-5%)<br>6/13 to 6/19: 1.9 g sent, 2 ordered (-5%) | 4 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10446 | Tehachapi | O-55123 | Ceftriaxone | lyme, disseminated | 98 | -5% | 6/7 to 6/13: 1.9 g sent, 2 ordered (-5%)<br>6/14 to 6/20: 1.9 g sent, 2 ordered (-5%) | 5 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10447 | Bakersfield | O-55128 | Ceftriaxone | osteomyelitis | 106 | -5% | 6/3 to 6/9: 0.95 g sent, 1 ordered (-5%)<br>6/10 to 6/16: 0.95 g sent, 1 ordered (-5%)<br>6/17 to 6/23: 0.95 g sent, 1 ordered (-5%) | 8 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10463 | Bakersfield | O-55139 | Ceftriaxone | bacteremia | 109 | -5% | 6/6 to 6/12: 1.9 g sent, 2 ordered (-5%)<br>6/13 to 6/19: 1.9 g sent, 2 ordered (-5%) | 4 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10466 | Bakersfield | O-55142 | Ceftriaxone | UTI, complicated | 72 | -4% | 6/7 to 6/13: 1.92 g sent, 2 ordered (-4%)<br>6/14 to 6/20: 1.92 g sent, 2 ordered (-4%) | 5 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10472 | Bakersfield | O-55143 | Ceftriaxone | cellulitis | 112 | -4% | 6/6 to 6/12: 0.96 g sent, 1 ordered (-4%)<br>6/13 to 6/19: 0.96 g sent, 1 ordered (-4%) | 4 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10636 | Bakersfield | O-55234 | Piperacillin-Tazobactam | diabetic foot infection | 65 | -5% | 6/3 to 6/9: 12.82 g sent, 13.5 ordered (-5%)<br>6/10 to 6/16: 12.82 g sent, 13.5 ordered (-5%)<br>6/17 to 6/23: 12.82 g sent, 13.5 ordered (-5%) | 8 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10645 | Bakersfield | O-55235 | Piperacillin-Tazobactam | diabetic foot infection | 78 | -5% | 6/4 to 6/10: 12.82 g sent, 13.5 ordered (-5%)<br>6/11 to 6/17: 12.82 g sent, 13.5 ordered (-5%)<br>6/18 to 6/24: 12.82 g sent, 13.5 ordered (-5%) IN FRIDGE | 2 | 7 | 0 | No call. Log for the monthly quality meeting. | No | No |
| none | PC-10654 | Taft | O-55237 | Piperacillin-Tazobactam | intra-abdominal abscess | 81 | -5% | 6/5 to 6/11: 12.82 g sent, 13.5 ordered (-5%)<br>6/12 to 6/18: 12.82 g sent, 13.5 ordered (-5%) | 3 | 0 | 0 | No call. Log for the monthly quality meeting. | No | No |

… (17 more rows in the original file)

**Sheet: What went out**

| Every worksheet that was off, or will outlast 10 days |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per drug or PN component. Filter "Where" for the fridge or "Bags left" above 0 for what is still in homes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All 233 worksheets from 6/1 to 6/16 were checked. 200 carry a label date past the limit for that drug; only the six 14-day fills have bags meant to be used after it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Worksheet | Batch | Patient | Order | Drug or component | Item | Ordered | Sent | Unit | Difference | Sheet said, mL | Used, mL | Bags | First use | Last use | Label date |
| 88213 | 2026-06-01 | PC-10447 | O-55128 | Ceftriaxone | IV01100 | 1 | 0.95 | g | -0.05 | 9.5 | 9.5 | 7 | 2026-06-03 | 2026-06-09 | 2026-07-01 |
| 88214 | 2026-06-01 | PC-10478 | O-55146 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-03 | 2026-06-09 | 2026-07-01 |
| 88215 | 2026-06-01 | PC-10522 | O-55172 | Cefazolin | IV01071 | 2 | 4 | g | 1 | 20 | 20 | 21 | 2026-06-03 | 2026-06-09 | 2026-06-15 |
| 88216 | 2026-06-01 | PC-10529 | O-55176 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-03 | 2026-06-09 | 2026-07-01 |
| 88218 | 2026-06-01 | PC-10548 | O-55183 | Cefepime | IV01076 | 2 | 1.6 | g | -0.2 | 10 | 10 | 21 | 2026-06-03 | 2026-06-09 | 2026-06-15 |
| 88219 | 2026-06-01 | PC-10568 | O-55206 | Ceftazidime | IV01085 | 6 | 5.2 | g | -0.133 | 26 | 26 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-15 |
| 88221 | 2026-06-01 | PC-10614 | O-55227 | Ampicillin-Sulbactam | IV01043 | 3 | 3.6 | g | 0.2 | 9.6 | 9.6 | 12 | 2026-06-01 | 2026-06-03 | 2026-06-04 |
| 88222 | 2026-06-01 | PC-10623 | O-55232 | Ampicillin-Sulbactam | IV01043 | 3 | 3.6 | g | 0.2 | 9.6 | 9.6 | 12 | 2026-06-01 | 2026-06-03 | 2026-06-04 |
| 88223 | 2026-06-01 | PC-10636 | O-55234 | Piperacillin-Tazobactam | IV01453 | 13.5 | 12.82 | g | -0.05 | 57 | 57 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-29 |
| 88224 | 2026-06-01 | PC-10676 | O-55250 | Nafcillin | IV01402 | 12 | 11.16 | g | -0.07 | 111.6 | 111.6 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-15 |
| 88226 | 2026-06-01 | PC-10685 | O-55253 | Oxacillin | IV01431 | 12 | 11.16 | g | -0.07 | 111.6 | 111.6 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-15 |
| 88228 | 2026-06-01 | PC-10687 | O-55257 | Vancomycin | IV01558 | 1250 | 1190 | mg | -0.048 | 11.9 | 11.9 | 14 | 2026-06-03 | 2026-06-09 | 2026-07-01 |
| 88229 | 2026-06-01 | PC-10706 | O-55270 | Vancomycin | IV01558 | 1000 | 950 | mg | -0.05 | 9.5 | 9.5 | 14 | 2026-06-03 | 2026-06-09 | 2026-07-01 |
| 88232 | 2026-06-01 | PC-10918 | O-55396 | PN: Calcium | IV01059 | 12 | 23.99 | mEq | 1 | 51.6 | 51.6 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-10 |
| 88232 | 2026-06-01 | PC-10918 | O-55396 | PN: Magnesium | IV01364 | 12 | 23.95 | mEq | 0.996 | 5.9 | 5.9 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-10 |
| 88233 | 2026-06-01 | PC-10920 | O-55398 | PN: Potassium (total) | IV01465 | 70 | 72.09 | mEq | 0.03 | 20.3 | 20.3 | 7 | 2026-06-03 | 2026-06-09 | 2026-06-10 |
| 88235 | 2026-06-02 | PC-10429 | O-55107 | Ceftriaxone | IV01100 | 2 | 1.9 | g | -0.05 | 19 | 19 | 7 | 2026-06-04 | 2026-06-10 | 2026-07-02 |
| 88236 | 2026-06-02 | PC-10479 | O-55147 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-04 | 2026-06-10 | 2026-07-02 |
| 88237 | 2026-06-02 | PC-10481 | O-55150 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-04 | 2026-06-10 | 2026-07-02 |
| 88238 | 2026-06-02 | PC-10544 | O-55182 | Cefepime | IV01076 | 2 | 1.6 | g | -0.2 | 10 | 10 | 14 | 2026-06-04 | 2026-06-10 | 2026-06-16 |
| 88239 | 2026-06-02 | PC-10596 | O-55223 | Penicillin G Potassium | IV01439 | 18 | 14.2 | MU | -0.211 | 28.4 | 28.4 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-16 |
| 88241 | 2026-06-02 | PC-10645 | O-55235 | Piperacillin-Tazobactam | IV01453 | 13.5 | 12.82 | g | -0.05 | 57 | 57 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-30 |
| 88242 | 2026-06-02 | PC-10686 | O-55256 | Oxacillin | IV01431 | 12 | 11.16 | g | -0.07 | 111.6 | 111.6 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-16 |
| 88243 | 2026-06-02 | PC-10689 | O-55260 | Vancomycin | IV01558 | 1000 | 950 | mg | -0.05 | 9.5 | 9.5 | 14 | 2026-06-04 | 2026-06-10 | 2026-07-02 |
| 88244 | 2026-06-02 | PC-10722 | O-55276 | Caspofungin | IV01064 | 50 | 54 | mg | 0.08 | 10.8 | 10.8 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-16 |
| 88250 | 2026-06-02 | PC-10923 | O-55400 | PN: Calcium | IV01059 | 10 | 20 | mEq | 1 | 43 | 43 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-11 |
| 88250 | 2026-06-02 | PC-10923 | O-55400 | PN: Magnesium | IV01364 | 12 | 23.95 | mEq | 0.996 | 5.9 | 5.9 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-11 |
| 88251 | 2026-06-02 | PC-10928 | O-55402 | PN: Calcium | IV01059 | 12 | 23.99 | mEq | 1 | 51.6 | 51.6 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-11 |
| 88251 | 2026-06-02 | PC-10928 | O-55402 | PN: Magnesium | IV01364 | 10 | 19.89 | mEq | 0.989 | 4.9 | 4.9 | 7 | 2026-06-04 | 2026-06-10 | 2026-06-11 |
| 88252 | 2026-06-03 | PC-10441 | O-55115 | Ceftriaxone | IV01100 | 2 | 1.9 | g | -0.05 | 19 | 19 | 7 | 2026-06-05 | 2026-06-11 | 2026-07-03 |
| 88253 | 2026-06-03 | PC-10460 | O-55136 | Ceftriaxone | IV01100 | 2 | 1.9 | g | -0.05 | 19 | 19 | 7 | 2026-06-05 | 2026-06-11 | 2026-07-03 |
| 88254 | 2026-06-03 | PC-10485 | O-55153 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-05 | 2026-06-11 | 2026-07-03 |
| 88256 | 2026-06-03 | PC-10494 | O-55155 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-05 | 2026-06-11 | 2026-07-03 |
| 88257 | 2026-06-03 | PC-10552 | O-55188 | Cefepime | IV01076 | 2 | 1.6 | g | -0.2 | 10 | 10 | 14 | 2026-06-05 | 2026-06-11 | 2026-06-17 |
| 88258 | 2026-06-03 | PC-10562 | O-55195 | Cefepime | IV01076 | 2 | 1.6 | g | -0.2 | 10 | 10 | 14 | 2026-06-05 | 2026-06-11 | 2026-06-17 |
| 88259 | 2026-06-03 | PC-10593 | O-55220 | Penicillin G Potassium | IV01439 | 24 | 18.9 | MU | -0.213 | 37.8 | 37.8 | 7 | 2026-06-05 | 2026-06-11 | 2026-06-17 |
| 88260 | 2026-06-03 | PC-10654 | O-55237 | Piperacillin-Tazobactam | IV01453 | 13.5 | 12.82 | g | -0.05 | 57 | 57 | 7 | 2026-06-05 | 2026-06-11 | 2026-07-01 |
| 88261 | 2026-06-03 | PC-10692 | O-55265 | Vancomycin | IV01558 | 1500 | 1430 | mg | -0.047 | 14.3 | 14.3 | 14 | 2026-06-05 | 2026-06-11 | 2026-07-03 |
| 88269 | 2026-06-03 | PC-10937 | O-55408 | PN: Calcium | IV01059 | 10 | 20 | mEq | 1 | 43 | 43 | 7 | 2026-06-05 | 2026-06-11 | 2026-06-12 |
| 88269 | 2026-06-03 | PC-10937 | O-55408 | PN: Magnesium | IV01364 | 14 | 28.01 | mEq | 1.001 | 6.9 | 6.9 | 7 | 2026-06-05 | 2026-06-11 | 2026-06-12 |
| 88270 | 2026-06-04 | PC-10445 | O-55118 | Ceftriaxone | IV01100 | 2 | 1.9 | g | -0.05 | 19 | 19 | 7 | 2026-06-06 | 2026-06-12 | 2026-07-04 |
| 88271 | 2026-06-04 | PC-10449 | O-55133 | Ceftriaxone | IV01100 | 2 | 1.9 | g | -0.05 | 19 | 19 | 14 | 2026-06-06 | 2026-06-19 | 2026-07-04 |
| 88272 | 2026-06-04 | PC-10463 | O-55139 | Ceftriaxone | IV01100 | 2 | 1.9 | g | -0.05 | 19 | 19 | 7 | 2026-06-06 | 2026-06-12 | 2026-07-04 |
| 88273 | 2026-06-04 | PC-10472 | O-55143 | Ceftriaxone | IV01095 | 1 | 0.96 | g | -0.04 | 9.6 | 9.6 | 7 | 2026-06-06 | 2026-06-12 | 2026-07-04 |
| 88274 | 2026-06-04 | PC-10503 | O-55160 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-06 | 2026-06-12 | 2026-07-04 |
| 88275 | 2026-06-04 | PC-10512 | O-55165 | Cefazolin | IV01071 | 2 | 1.8 | g | -0.1 | 9 | 9 | 21 | 2026-06-06 | 2026-06-12 | 2026-07-04 |
| 88276 | 2026-06-04 | PC-10535 | O-55179 | Cefepime | IV01076 | 2 | 1.6 | g | -0.2 | 10 | 10 | 14 | 2026-06-06 | 2026-06-12 | 2026-06-18 |
| 88277 | 2026-06-04 | PC-10561 | O-55193 | Cefepime | IV01076 | 2 | 1.6 | g | -0.2 | 10 | 10 | 14 | 2026-06-06 | 2026-06-12 | 2026-06-18 |
| 88278 | 2026-06-04 | PC-10567 | O-55201 | Ceftazidime | IV01085 | 6 | 5.2 | g | -0.133 | 26 | 26 | 7 | 2026-06-06 | 2026-06-12 | 2026-06-18 |
| 88279 | 2026-06-04 | PC-10577 | O-55208 | Penicillin G Potassium | IV01439 | 24 | 18.9 | MU | -0.213 | 37.8 | 37.8 | 7 | 2026-06-06 | 2026-06-12 | 2026-06-18 |
| 88280 | 2026-06-04 | PC-10605 | O-55225 | Penicillin G Potassium | IV01440 | 12 | 9.85 | MU | -0.179 | 19.7 | 19.7 | 7 | 2026-06-06 | 2026-06-12 | 2026-06-18 |
| 88282 | 2026-06-04 | PC-10614 | O-55227 | Ampicillin-Sulbactam | IV01043 | 3 | 3.6 | g | 0.2 | 9.6 | 9.6 | 16 | 2026-06-04 | 2026-06-07 | 2026-06-07 |
| 88284 | 2026-06-04 | PC-10623 | O-55232 | Ampicillin-Sulbactam | IV01043 | 3 | 3.6 | g | 0.2 | 9.6 | 9.6 | 16 | 2026-06-04 | 2026-06-07 | 2026-06-07 |
| 88285 | 2026-06-04 | PC-10658 | O-55239 | Piperacillin-Tazobactam | IV01453 | 13.5 | 12.82 | g | -0.05 | 57 | 57 | 7 | 2026-06-06 | 2026-06-12 | 2026-07-02 |
| 88286 | 2026-06-04 | PC-10662 | O-55240 | Piperacillin-Tazobactam | IV01453 | 18 | 17.1 | g | -0.05 | 76 | 76 | 7 | 2026-06-06 | 2026-06-12 | 2026-07-02 |
| 88287 | 2026-06-04 | PC-10675 | O-55248 | Nafcillin | IV01402 | 12 | 11.16 | g | -0.07 | 111.6 | 111.6 | 7 | 2026-06-06 | 2026-06-12 | 2026-06-18 |

… (120 more rows and more columns in the original file)

**Sheet: Tickets**

| A line back on each ticket |   |   |   |   |
|---|---|---|---|---|
| Ready to paste. Closed tickets are at the bottom, with a reply where the answer given was wrong or the fix has to be undone. |   |   |   |   |
| Ticket | Status | Subject | Reply | Next |
| HD-20426 | Open | Ertapenem in D5W | We are not putting D5W back. The label allows NS only and the drug breaks down in dextrose; our old setting was wrong. Hiroshi is asking the prescriber today for NS 50 mL (7.7 mEq sodium) or another drug. If you know whether PC-10915 has had any doses since 6/2, tell Hiroshi now. | Close when O-55394 is reordered |
| HD-20433 | Open | PCN G bags | You were right, Randy. The file had the diluent volume, not the final volume. 48 mL for 24 million units is correct. Fixed in Wednesday night's load, and the order-side changes (O-55208, O-55213) come off at the same time. | Close Thu 6/18 after the worksheet check |
| HD-20440 | Open | Unasyn taking two vials | Same cause. 3 g is 8.0 mL, one vial. The 9.6 mL bags were 3.6 g, so this was a dose error as well as waste. Fixed in Wednesday night's load; back to 28 vials a week for O-55232 from Thursday. | Close Thu 6/18 after the worksheet check |
| HD-20455 | Open | Caspofungin volume | 50 mg is 10.0 mL, one vial. Do not top up from a second vial. The row is fixed in Friday's load. Thursday's batch for O-55273 is by hand at 10.0 mL. Bags already sent were 54 mg (+8%), logged. | Close Mon 6/22 |
| HD-20458 | Open | New start, AmBisome | This is a system issue. With 14 vials on the shelf and 24 needed Thursday, the file would have switched O-55272 to conventional amphotericin B with no warning. The order for more needs to be in before 2 pm today. The row is fixed in Wednesday night's load, and the old conventional vials need to … | Close Thu 6/18 once the sheet prints IV01037 at 75.0 mL |
| HD-20462 | Routed | Pump, high pressure alarms | This is probably not the pump. The PN has had double calcium since 6/3 and may have formed particles you cannot see in a milky bag. Do not hang tonight's bag. Patient needs to be evaluated today. Keep the bags, tubing and filters. The loaner can still go, but it does not fix this. | Reassign from Equipment to Hiroshi now |

… (the rest is in the original file)

## DRUGFILE\_EMG\_20260617.csv

[Open the file](output/DRUGFILE_EMG_20260617.csv) · CSV table, 2 KB

| ITEM\_ID | NDC11 | DESCRIPTION | LABELER | FORM | STR\_QTY | STR\_UNIT | VOL\_ML | ALT\_QTY\_PER\_ML | ALT\_UNIT | ALT2\_QTY\_PER\_ML | ALT2\_UNIT | SUBST\_GRP | DIL\_ALLOW | BUD\_RT\_H | BUD\_REF\_D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IV01037 | 79884019302 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | Sanbury | PWD | 50 | MG | 12.5 |   |   |   |   | AMPHB-LIPO | D5W | 6 | 9 |
| IV01043 | 79842021510 | AMPICILLIN-SULBACTAM 3 G VIAL | Corrin | PWD | 3 | G | 8 |   |   |   |   | SAM | NS | 8 | 3 |
| IV01059 | 74632049002 | CALCIUM GLUCONATE 10% 100 ML BULK VIAL | Alderport | SOL | 10 | G | 100 | 0.465 | MEQ |   |   | CAGLUC | NS;D5W | 24 |   |
| IV01071 | 77132099625 | CEFAZOLIN 10 G BULK VIAL | Kestrel Inj | PWD | 10 | G | 50 |   |   |   |   | CFZ | NS;D5W | 24 | 10 |
| IV01076 | 74632069425 | CEFEPIME 2 G VIAL | Alderport | PWD | 2 | G | 12.5 |   |   |   |   | FEP | NS;D5W | 24 | 9 |
| IV01085 | 79842052601 | CEFTAZIDIME 6 G BULK VIAL | Corrin | PWD | 6 | G | 30 |   |   |   |   | CAZ | NS;D5W | 24 | 9 |
| IV01100 | 71888068602 | CEFTRIAXONE 10 G BULK VIAL | Bexley Labs | PWD | 10 | G | 100 |   |   |   |   | CTX | NS;D5W | 48 | 10 |
| IV01364 | 79842087210 | MAGNESIUM SULFATE 50% 50 ML VIAL | Corrin | SOL | 25 | G | 50 | 4.06 | MEQ |   |   | MGSO4 | NS;D5W;LR | 24 | 9 |
| IV01439 | 74996047405 | PENICILLIN G POTASSIUM 20 MU VIAL | Norvane | PWD | 20 | MU | 40 |   |   |   |   | PENG-K | NS;D5W | 24 | 10 |
| IV01440 | 79842018330 | PENICILLIN G POTASSIUM 5 MU VIAL | Corrin | PWD | 5 | MU | 10 |   |   |   |   | PENG-K | NS;D5W | 24 | 10 |
| IV01453 | 73211003810 | PIPERACILLIN-TAZOBACTAM 40.5 G BULK VIAL | Medline Pacific | PWD | 40.5 | G | 180 |   |   |   |   | TZP | NS;D5W | 24 | 9 |
| IV01558 | 74632035701 | VANCOMYCIN 10 G BULK VIAL | Alderport | PWD | 10 | G | 100 |   |   |   |   | VAN | NS;D5W | 48 | 10 |

… (more columns in the original file)

## DRUGFILE\_STD\_20260619.csv

[Open the file](output/DRUGFILE_STD_20260619.csv) · CSV table, 7 KB

| ITEM\_ID | NDC11 | DESCRIPTION | LABELER | FORM | STR\_QTY | STR\_UNIT | VOL\_ML | ALT\_QTY\_PER\_ML | ALT\_UNIT | ALT2\_QTY\_PER\_ML | ALT2\_UNIT | SUBST\_GRP | DIL\_ALLOW | BUD\_RT\_H | BUD\_REF\_D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IV01021 | 73211002902 | AMIKACIN 250 MG/ML 4 ML VIAL | Medline Pacific | SOL | 1000 | MG | 4 |   |   |   |   | AMIK | NS;D5W;LR | 24 | 10 |
| IV01030 | 74996011805 | AMPHOTERICIN B 50 MG VIAL | Norvane | PWD | 50 | MG | 10 |   |   |   |   | AMPHB-CONV | D5W | 24 | 7 |
| IV01042 | 77132098502 | AMPICILLIN 10 G BULK VIAL | Kestrel Inj | PWD | 10 | G | 100 |   |   |   |   | AMP | NS | 8 | 3 |
| IV01044 | 79842075330 | AZITHROMYCIN 500 MG VIAL | Corrin | PWD | 500 | MG | 5 |   |   |   |   | AZI | NS;D5W | 24 | 7 |
| IV01051 | 79884032901 | CALCIUM CHLORIDE 10% 10 ML VIAL | Sanbury | SOL | 1 | G | 10 | 1.36 | MEQ |   |   | CACL | NS;D5W | 24 |   |
| IV01054 | 74632010105 | CALCIUM GLUCONATE 10% 10 ML VIAL | Alderport | SOL | 1 | G | 10 | 0.465 | MEQ |   |   | CAGLUC | NS;D5W | 24 |   |
| IV01064 | 77132072702 | CASPOFUNGIN 50 MG VIAL | Kestrel Inj | PWD | 50 | MG | 10 |   |   |   |   | CAS | NS;LR | 24 | 9 |
| IV01065 | 71888042925 | CASPOFUNGIN 70 MG VIAL | Bexley Labs | PWD | 70 | MG | 10 |   |   |   |   | CAS | NS;LR | 24 | 9 |
| IV01068 | 74632084102 | CEFAZOLIN 1 G VIAL | Alderport | PWD | 1 | G | 3 |   |   |   |   | CFZ | NS;D5W | 24 | 10 |
| IV01078 | 73211020301 | CEFOXITIN 10 G BULK VIAL | Medline Pacific | PWD | 10 | G | 100 |   |   |   |   | FOX | NS;D5W | 24 | 9 |
| IV01088 | 73211062910 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | Medline Pacific | PWD | 2.5 | G | 12 |   |   |   |   | CZA | NS;D5W | 12 | 1 |
| IV01095 | 79842054405 | CEFTRIAXONE 1 G VIAL | Corrin | PWD | 1 | G | 10 |   |   |   |   | CTX | NS;D5W | 48 | 10 |
| IV01105 | 79842099902 | CEFTRIAXONE 2 G VIAL | Corrin | PWD | 2 | G | 20 |   |   |   |   | CTX | NS;D5W | 48 | 10 |
| IV01127 | 74093051802 | DAPTOMYCIN 500 MG VIAL | Haldane | PWD | 500 | MG | 10 |   |   |   |   | DAP | NS;LR | 12 | 10 |
| IV01132 | 71888057105 | DEFEROXAMINE 2 G VIAL | Bexley Labs | PWD | 2 | G | 20 |   |   |   |   | DFO | NS;D5W | 24 | 9 |
| IV01186 | 73211087210 | DOBUTAMINE 12.5 MG/ML 40 ML VIAL | Medline Pacific | SOL | 500 | MG | 40 |   |   |   |   | DOBU | NS;D5W | 24 | 9 |
| IV01218 | 74632060930 | FAMOTIDINE 10 MG/ML 20 ML VIAL | Alderport | SOL | 200 | MG | 20 |   |   |   |   | FAMO | NS;D5W;LR | 48 | 10 |
| IV01220 | 71888021810 | FENTANYL 50 MCG/ML 50 ML VIAL | Bexley Labs | SOL | 2500 | MCG | 50 |   |   |   |   | FENT | NS;D5W | 96 | 10 |
| IV01243 | 79842073205 | FOSCARNET 24 MG/ML 250 ML BTL | Corrin | SOL | 6 | G | 250 |   |   |   |   | FOSC | NS;D5W | 24 | 10 |
| IV01250 | 73211030302 | GANCICLOVIR 500 MG VIAL | Medline Pacific | PWD | 500 | MG | 10 |   |   |   |   | GCV | NS;D5W;LR | 12 | 9 |
| IV01251 | 77132078805 | GENTAMICIN 40 MG/ML 20 ML VIAL | Kestrel Inj | SOL | 800 | MG | 20 |   |   |   |   | GENT | NS;D5W | 24 | 10 |
| IV01256 | 71888004902 | HEPARIN 1,000 UNITS/ML 30 ML VIAL | Bexley Labs | SOL | 30000 | UNITS | 30 |   |   |   |   | HEP | NS;D5W | 24 | 10 |
| IV01259 | 77132026125 | HEPARIN 5,000 UNITS/ML 10 ML VIAL | Kestrel Inj | SOL | 50000 | UNITS | 10 |   |   |   |   | HEP | NS;D5W | 24 | 10 |
| IV01272 | 74996094701 | HYDROMORPHONE 2 MG/ML 20 ML VIAL | Norvane | SOL | 40 | MG | 20 |   |   |   |   | HYDRO | NS;D5W | 96 | 10 |
| IV01273 | 73211019425 | HYDROMORPHONE PF 10 MG/ML 50 ML VIAL | Medline Pacific | SOL | 500 | MG | 50 |   |   |   |   | HYDRO | NS;D5W | 96 | 10 |
| IV01318 | 74996048805 | KETOROLAC 30 MG/ML 1 ML VIAL | Norvane | SOL | 30 | MG | 1 |   |   |   |   | KETO | NS;D5W;LR | 48 | 9 |
| IV01356 | 77132039825 | MAGNESIUM SULFATE 4 G/100 ML SWFI PREMIX | Kestrel Inj | SOL | 4 | G | 100 | 0.325 | MEQ |   |   | MGSO4 |   | 24 |   |
| IV01363 | 79842023201 | MAGNESIUM SULFATE 50% 10 ML VIAL | Corrin | SOL | 5 | G | 10 | 4.06 | MEQ |   |   | MGSO4 | NS;D5W;LR | 24 | 9 |
| IV01376 | 73211065105 | METHYLPREDNISOLONE ACETATE 80 MG/ML 5 ML VIAL | Medline Pacific | SOL | 0.4 | G | 5 |   |   |   |   | MPRED-AC |   |   |   |
| IV01381 | 74093084810 | METHYLPREDNISOLONE SOD SUCC 1 G VIAL | Haldane | PWD | 1 | G | 16 |   |   |   |   | MPRED-SS | NS;D5W | 48 | 7 |
| IV01392 | 77132039201 | MICAFUNGIN 100 MG VIAL | Kestrel Inj | PWD | 100 | MG | 5 |   |   |   |   | MICA | NS;D5W | 24 | 9 |
| IV01393 | 73211047802 | MILRINONE 1 MG/ML 50 ML VIAL | Medline Pacific | SOL | 50 | MG | 50 |   |   |   |   | MILR | NS;D5W | 48 | 9 |
| IV01394 | 73211014925 | MORPHINE PF 25 MG/ML 20 ML VIAL | Medline Pacific | SOL | 500 | MG | 20 |   |   |   |   | MORPH | NS;D5W | 96 | 10 |
| IV01402 | 74996010510 | NAFCILLIN 10 G BULK VIAL | Norvane | PWD | 10 | G | 100 |   |   |   |   | NAF | NS;D5W | 24 | 9 |
| IV01414 | 73211036210 | OCTREOTIDE 1 MG/ML 5 ML VIAL | Medline Pacific | SOL | 5 | MG | 5 |   |   |   |   | OCTR | NS;D5W | 24 | 9 |
| IV01426 | 79842008202 | ONDANSETRON 2 MG/ML 20 ML VIAL | Corrin | SOL | 40 | MG | 20 |   |   |   |   | ONDA | NS;D5W | 48 | 9 |
| IV01431 | 79884066010 | OXACILLIN 10 G BULK VIAL | Sanbury | PWD | 10 | G | 100 |   |   |   |   | OXA | NS;D5W | 24 | 9 |
| IV01433 | 74996094025 | PANTOPRAZOLE 40 MG VIAL | Norvane | PWD | 40 | MG | 10 |   |   |   |   | PAN | NS;D5W;LR | 24 | 9 |
| IV01438 | 74996082610 | PENICILLIN G BENZATHINE 2.4 MU/4 ML SYR (IM) | Norvane | SOL | 2.4 | MU | 4 |   |   |   |   | PENG-BZ |   |   |   |
| IV01441 | 79884036510 | PENICILLIN G SODIUM 5 MU VIAL | Sanbury | PWD | 5 | MU | 10 |   |   |   |   | PENG-NA | NS;D5W | 24 | 10 |
| IV01458 | 74996033910 | POTASSIUM ACETATE 2 MEQ/ML 100 ML BULK | Norvane | SOL | 200 | MEQ | 100 | 2 | MEQ |   |   | KACET | NS;D5W | 24 |   |
| IV01465 | 73211048825 | POTASSIUM CHLORIDE 2 MEQ/ML 250 ML BULK | Medline Pacific | SOL | 500 | MEQ | 250 | 2 | MEQ |   |   | KCL | NS;D5W;LR | 24 |   |
| IV01472 | 74996038030 | POTASSIUM PHOSPHATES 3 MMOL P/ML 50 ML VIAL | Norvane | SOL | 150 | MMOL | 50 | 3 | MMOL | 4.7 | MEQ | KPHOS | NS;D5W | 24 |   |
| IV01479 | 79842061630 | SODIUM ACETATE 2 MEQ/ML 100 ML BULK | Corrin | SOL | 200 | MEQ | 100 | 2 | MEQ |   |   | NAACET |   | 24 |   |
| IV01506 | 74632077425 | SODIUM CHLORIDE 23.4% 250 ML BULK | Alderport | SOL | 1000 | MEQ | 250 | 4 | MEQ |   |   | NACL |   | 24 |   |
| IV01508 | 71888099010 | SODIUM PHOSPHATES 3 MMOL P/ML 50 ML VIAL | Bexley Labs | SOL | 150 | MMOL | 50 | 3 | MMOL | 4 | MEQ | NAPHOS | NS;D5W | 24 |   |
| IV01524 | 77132087225 | TIGECYCLINE 50 MG VIAL | Kestrel Inj | PWD | 50 | MG | 5 |   |   |   |   | TGC | NS;D5W;LR | 24 | 2 |
| IV01531 | 77132048710 | TOBRAMYCIN 40 MG/ML 30 ML VIAL | Kestrel Inj | SOL | 1200 | MG | 30 |   |   |   |   | TOBRA | NS;D5W | 48 | 10 |
| IV01556 | 79884031305 | VANCOMYCIN 1 G VIAL | Sanbury | PWD | 1 | G | 20 |   |   |   |   | VAN | NS;D5W | 48 | 10 |
| IV01575 | 77132021902 | PENICILLIN G POTASSIUM 20 MU VIAL (ALT SOURCE) | Kestrel Inj | PWD | 20 | MU | 40 |   |   |   |   | PENG-K | NS;D5W | 24 | 10 |
| IV01580 | 74632018810 | DAPTOMYCIN 350 MG VIAL | Alderport | PWD | 350 | MG | 7 |   |   |   |   | DAP | NS;LR | 12 | 10 |

… (more columns in the original file)

## Memo\_Duncan\_drug\_file\_20260616.docx

[Open the file](output/Memo_Duncan_drug_file_20260616.docx) · Word document, 41 KB

**MEMO: June drug file errors, calls and corrections**

**To:** Hiroshi Duncan, PharmD, Pharmacist-in-Charge **From:** Covering pharmacist, informatics (for Danielle Rogers)  
**Date:** Tuesday, June 16, 2026

**Call about PC-10918 before you read on.** This patient's PN has had double the ordered calcium and magnesium every night since June 3. The in-line filter has clogged twice since Saturday and the patient was short of breath Sunday night. That fits calcium phosphate particles, which can block vessels in the lungs, and they don't show in a milky bag. No PN tonight. The patient needs emergency evaluation today. A loaner pump won't fix it.

**Two more clocks today:** the AmBisome order has to be in by 2:00 pm, and six staged orders have to come out of the outgoing fridge before the 4:30 pm van (page 2).

##### What happened

The June 1 load ran in FULL mode and wiped our 46 local overrides. Corvant had also changed what several fields mean. Powder volumes are now the diluent added, not the final volume. Calcium and magnesium are in mmol, so PN draws doubled. Combination drugs count only the first ingredient. Fridge dates got longer, and substitution groups got wider. Worksheets went out minutes later with no pharmacist check.

Since then **37 patients** got something 10% or more off, and 34 others were off by less. Staff saw pieces and worked around them: seven order doses were changed with no prescriber order, and those have to come off when the file is fixed. One hood fix used May's cefazolin volume with the new, stronger vial and gave PC-10481 double doses. **So we can't just reload May.** Five May values are wrong today: cefazolin 10 g volume, AmBisome volume, potassium phosphate content, ertapenem in D5W, and the 14-day fridge date.

##### Who gets called, in this order

You call prescribers; Carolyn's nurses call patients. Work both lists at once. Groups 1 to 8 are today. Every patient in the 37 also needs an event report. The 34 under 10% are logged; no calls except those listed here.

|     | **Patients**                                                                                                                                       | **What we sent**                                                                                    | **Say or ask**                                                                                                                                                                 |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **PC-10918**                                                                                                                                       | PN: calcium and magnesium double, 6/3 on                                                            | Stop PN. Emergency evaluation; 911 if short of breath at rest. Keep all bags, tubing and filters.                                                                              |
| 2   | **PC-10939, 10923, 10935, 10928, 10920, 10933**                                                                                                    | PN: calcium double; magnesium double (10923: first week only). First two have poor kidney function. | Don't hang any bag in the home. Prescriber: fluid for tonight, and calcium, magnesium, phosphate and kidney labs. Ask about breathing, weakness, drowsiness.                   |
| 3   | **PC-10481**                                                                                                                                       | Cefazolin 4 g, not 2 g, every 8 h since 6/11                                                        | Stop those bags. Ask about confusion, twitching, seizure. New bags on today's 4:30 van.                                                                                        |
| 4   | **PC-10915**                                                                                                                                       | Ertapenem order on hold since about 6/2                                                             | Has the patient had any drug for two weeks? Prescriber: NS 50 mL (7.7 mEq sodium) or another drug. D5W breaks it down.                                                         |
| 5   | **PC-10449, 10458**                                                                                                                                | Ceftriaxone bags past 10 days (6/14, 6/15)                                                          | Don't use what's left. New bags on today's van. Ask about fever or chills.                                                                                                     |
| 6   | **Penicillin G:** PC-10587, 10596, 10605. **Cefepime:** 10548, 10544, 10552, 10561, 10563. **Ceftazidime:** 10568, 10567. **Unasyn:** 10623, 10627 | Penicillin 18 to 21% low, cefepime 20% low, ceftazidime 13% low, Unasyn 20% high                    | Keep using the bags until new ones come, unless the prescriber says stop. Don't double up. Unasyn: ask about diarrhea or rash; it is over the daily sulbactam limit for 10623. |
| 7   | **Cefazolin:** PC-10522, 10529, 10478, 10479, 10485, 10494, 10503, 10512, 10518, 10526                                                             | 10% low. PC-10522 also had 4 g doses 6/3 to 6/9.                                                    | Same as 6. Ask 10522 about that week. 10529: no bag after Thursday 6/18.                                                                                                       |
| 8   | PC-10937 (PN); 10577, 10593 (penicillin); 10535, 10562 (cefepime); 10566 (ceftazidime); 10614 (Unasyn)                                             | 10% or more off earlier in June. Bags in the home now are right.                                    | Tell them what happened; keep using current bags. Labs for 10937.                                                                                                              |
| 9   | PC-10706, 10460, 10831                                                                                                                             | 14-day fills that pass 10 days                                                                      | By Wednesday: don't use bags after 6/18, 6/20 and 6/21. New ones are coming.                                                                                                   |

##### Between now and Friday night

| **When**         | **What**                                                                                                                                                                                                                                                                                                                                                                                                                                            | **Who**                  |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Today by 2:00 pm | Order stock to arrive Wednesday: at least **10 AmBisome vials**, 14 calcium gluconate 100 mL, 6 magnesium 50 mL, and PN bases (list in workbook). AmBisome is 10 short for PC-10717 on Thursday. As the file stands, InfuTrak would swap in conventional amphotericin B at 300 mg, with no warning. That could be fatal. Pull those 30 old vials off the shelf. If the AmBisome doesn't come, make what 14 vials cover (2 doses) and hold the rest. | Randy                    |
| Today by 4:30 pm | Pull 6 staged orders from the outgoing fridge: **PC-10923, 10928, 10479, 10481, 10544, 10596**. Fix the date on the other 10. Make three orders by hand for the van: PC-10481, 10449, 10458.                                                                                                                                                                                                                                                        | Randy, two pharmacists   |
| Wed, day         | Ten by-hand orders for Wednesday's van: PN for group 2 and the four staged antibiotics. First calculations are in the workbook. Both load files to Frank by 5:00.                                                                                                                                                                                                                                                                                   | Two pharmacists, IV room |
| Wed, 8:00 pm     | Emergency load, 12 rows. Judy checks each against the vial. Then I put six order doses back to what was prescribed (O-55208 to 24 MU, O-55213 to 18 MU, O-55179 to 2 g, O-55227 to 3 g, O-55200 to 6 g, O-55400 magnesium to 12 mEq), end the 14-day fills, set the replacement runs, and hold six orders for hand-making. If a row fails, its orders go on hold.                                                                                   | Frank, Judy, me          |
| Thu 4:00 am, Fri | Check every worksheet against the run list before making it. Four by-hand orders Thursday, two Friday.                                                                                                                                                                                                                                                                                                                                              | Pharmacists, IV room     |
| Fri, 8:00 pm     | Standard load, 51 rows, after 48 hours on the test copy. Then put O-55253 back to 12 g and release the holds before Monday 4:00 am.                                                                                                                                                                                                                                                                                                                 | Frank, pharmacist        |

##### What you need to decide

1.  **Replacements, today.** I suggest replacing all the wrong PN, PC-10481's cefazolin, bags past 10 days, and antibiotic supplies that run past Saturday 6/20. The others finish their bags until Thursday's or Friday's batch.

2.  **Is this a recall? Today.** I think the PN is. California law (B&P 4127.9, from memory; please check it) has us tell the Board within 12 hours of a recall notice on a sterile compound that could cause serious harm.

3.  **Dates typed by hand.** May the 10 staged orders go out with corrected dates, and 20 Thursday and Friday runs that are right on volume use a typed-over date? Read strictly, PP-418 2.2 would have us hold them or make them by hand. I suggest yes.

4.  **Ten days in the fridge, not 14.** Current USP \<797\> allows 10 for our bags. I built the files that way, and kept our 9-day items at 9. It ends 14-day fills for the far routes. I need a no before Wednesday 5:00 pm.

5.  **The 12 emergency rows.** They cover every drug that is 10% or more off, AmBisome, and the busiest of the rest (ceftriaxone, Zosyn, vancomycin). Five other drugs with wrong volumes have one order each this week, so those are made by hand. A sixth, IV methylprednisolone, is by hand too, because the file groups it with the IM form until Friday.

##### Before July 1

- Cancel the July 1, 4:50 am job. Run it as a Friday standard load instead, July 3 or 10, with the 48-hour test copy PP-418 already requires.

- UPDATE mode only. Any loader warning stops the load until a pharmacist signs off. FULL mode needs your written OK.

- A pharmacist compares old and new for every volume, strength, unit, group, diluent and date before each load, and reads the release notes. This month's notes listed all of these changes.

- Ask Corvant for the free extended feed, which has the final volume. Until then every new powder item arrives wrong. UPDATE also skips our 63 corrected rows entirely, so check their NDCs and prices by hand each month.

- No dose edits or hood changes to make a volume look right. Those go to a pharmacist as a ticket.
