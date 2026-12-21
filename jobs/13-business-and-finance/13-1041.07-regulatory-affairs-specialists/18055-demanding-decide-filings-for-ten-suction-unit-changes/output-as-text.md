# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LV-3\_Change\_Matrix\_and\_Work\_List.xlsx

[Open the file](output/LV-3_Change_Matrix_and_Work_List.xlsx) · Excel workbook, 34 KB

**Sheet: Changes**

| LV-3 changes: what each one needs, for FDA and for Canada |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| As of 28 August 2026. FDA column compares each change with the device FDA cleared in 2021 (K204417), not with Rev E. "Letter" = letter to file. CR-26-04, -05 and -07 are split because their parts get different answers. |   |   |   |   |   |   |   |   |   |   |
| No. | Change | In October build? | FDA: what it needs | Why | Canada: what it needs | Other paperwork and notices | What must be finished before it can ship | Owner | Letter / filing | Earliest build |
| CR-26-01 | LFP battery pack (LV3-BAT-L) and charger (LV3-CHG3) | NO | New 510(k) | New battery chemistry and charging, with new fire risks (HAZ-15). At -10 C it runs 17 min (15 lowest). The cleared device ran 41, and the test limit was 30. The report lists this as "report only". The IFU still claims operation down to -10 C. | Licence amendment: two new identifiers, LV3-BAT-L and LV3-CHG3. Needed whatever FDA says. | New UDI and GUDID records for pack and charger. FDA listing. IFU sections 6, 7, 10, 11. Pack label. Risk file HAZ-11, HAZ-15. Decide whether the Rev F unit should get its own catalog number: its pack, charger and firmware do not mix with older LV3-100 units. If it does, it goes on the same Canadian … | 510(k) cleared. Pack abuse tests in the unit (not started, not agreed). EMC (lab slot 12 Oct). Cold runtime fixed, or the temperature claim changed. For Canada: amended licence. | Roger | 510(k) no. 1; Canada amendment no. 2 | After clearance, about mid-2027 |
| CR-26-02 | Copolyester canister (LV3-CAN8T) | NO | Letter | Touches suctioned fluid, not the patient, and nothing flows back. Meets every canister limit new and after 3 years simulated aging. | Licence amendment: new identifier LV3-CAN8T. | New UDI and GUDID record. Carton and pouch labels. IFU section 11. Tell Selkirk the new number. Risk file HAZ-21. | Letter signed. 5-year aging result (pull 10 Nov 2026), or label it 3 years. Filter limit settled. 60 C storage confirmed. GUDID published. For Canada: amended licence. | Charlotte / Roger | LTF-26-06; Canada amendment no. 1 | Early 2027. Polycarbonate lasts to about March 2027 |
| CR-26-03 | Pump head C, 560 mmHg cap, 590 mmHg relief valve | NO | New 510(k) | Against the cleared device: flow +23.2%, vacuum +12.0%, relief +12.4%. The "under 10%" figures compare with Rev E. Our own limit for HAZ-07 is 525 mmHg at the patient in any operating mode; this goes to 560. | No amendment by itself (name, identifier and purpose do not change). Keep the evidence on file. Ship it with the rest of Rev F. | IFU section 10. Risk file HAZ-07: new limit needs a clinical reason. Rating label. UDI: new identifier if Rev F becomes a new version. | 510(k) cleared. HAZ-07 limit justified and risk file updated. Not a supply issue: head B is on contract to Dec 2027. | Roger | 510(k) no. 1 | After clearance |
| CR-26-04 a | Firmware 3.0: new low battery warning | NO, use 2.4.1 | New 510(k), with the LFP pack | The new method reads the LFP pack. It is part of CR-26-01. The fix for today's packs is 2.4.1 (row New-1). | No amendment by itself. | Risk file HAZ-11. | Goes with CR-26-01. | Steven / Roger | 510(k) no. 1 | After clearance |
| CR-26-04 b | Firmware 3.0: Boost | NO | New 510(k) | New operating mode with the vacuum cap off. Peak at the patient 594 mmHg against a cleared maximum of 500 and our limit of 525. It also undoes LTF-24-01, which holds "only as long as no operating mode goes past the cap". | No amendment by itself. Keep the evidence on file. | IFU section 5. Keypad legend. Risk file HAZ-07. Reopen LTF-24-01. | 510(k) cleared. Use test with EMS staff (not planned today). HAZ-07 limit justified. | Steven / Roger | 510(k) no. 1 | After clearance |
| CR-26-04 c | Firmware 3.0: pack ID, fuel gauge, charger handshake | NO | New 510(k), with the LFP pack | Only exists to run the LFP pack. | No amendment by itself. | None beyond CR-26-01. | Goes with CR-26-01. | Steven | 510(k) no. 1 | After clearance |
| CR-26-04 d | Load 3.0 on all 1,273 field units as a "free upgrade" | NEVER as proposed | Do not do | 3.0 shows FAULT 7 and will not start with any NiMH pack. Every field unit has one. Its 560 mmHg cap is also above the 525 or 550 relief valve in those units. | Same | Field units get 2.4.1 as a reported correction. See sheet "Low battery". Keep the 2.4 code line alive; do not retire it. | Not applicable | Steven | None | Not applicable |
| CR-26-05 a | Newborns: add "including neonates", remove the 10 kg warning | NO | New 510(k), separate | New patient group. Our 510(k) summary limits the LV-3 to 10 kg and up, because the lowest vacuum setting and tubing were never evaluated below that. The short FDA form does not show the limit, the summary does. | Licence amendment: change of purpose. The licence file says "children weighing 10 kg or more". | IFU sections 1 and 3. Web page and brochure must stay as they are. Tell the two neonatal teams there is no new IFU this fall. Risk file HAZ-23. | New evidence for patients under 10 kg (none exists). 510(k) cleared. Amended licence. | Monique / Regulatory | 510(k) no. 2; Canada amendment no. 3 | Only if you fund the study |
| CR-26-05 b | Home hospice use by caregivers (in the IFU draft, no change request) | NO | New 510(k) | New users and new place of use. Cleared for trained emergency staff in prehospital and transport settings. | Licence amendment: change of purpose. | Take the line out of the draft. Do not sell to the Johnson City group for home use. Needs its own change request if wanted. | Change request, home-use testing and use study, 510(k), amended licence. | Monique | 510(k) no. 2 if wanted | Only if you fund the study |
| CR-26-06 | Canister date 3 to 5 years, polycarbonate LV3-CAN8 | NOT YET: from next canister run | Letter | Same aging protocol as the 510(k). Passed 5 years simulated and 5 years real time. | Nothing to file. | Carton and pouch labels. IFU section 11: "Use by the date on the label". GUDID: no change. 3,900 canisters in stock keep 3 years. | Letter signed, after two checks: filtration limit used in VR-26-01, and age of the canisters in the 17 crack complaints. | Kathryn | LTF-26-05 | Next polycarbonate run (3 weeks' notice) |
| CR-26-07 a | Orange unit as drawn: ABS HI-12 housing | NEVER as drawn | Would need a new 510(k). Not recommended | Not just a color. The plastic changes from flame-rated V-0 PC/ABS to ABS rated HB. V-0 is our control for HAZ-14 (fire, critical) and is described in the 510(k). Wipe tests do not cover it either. | Licence amendment (name and identifier) | Stop the shell order. Keep first shots as samples or scrap. | Withdraw this version. Revise the change request and BOM. | Monique / Roger | None | Not applicable |
| CR-26-07 b | Orange unit in our current plastic: C-66 PC/ABS with orange colorant | NO | Letter | Color only, if V-0 and wipe resistance are shown for the orange grade. | Licence amendment: new name "LaurelVac Rescue" and new identifier LV3-100R. | New UDI and GUDID record. FDA listing: new name. Rating, UDI and front labels. IFU section 11. No Canadian sale or advertising before the licence is amended. | V-0 evidence, 200-cycle wipe test, 1 m drop, fit. Letter signed. GUDID and listing done. For Canada: amended licence. | Monique / Roger | LTF-26-07; Canada amendment no. 1 | January 2027. Order shells by 30 Nov |
| CR-26-08 | Peroxide wipes, gray housing | YES | Letter | Same protocol, same disinfection level, all parts passed. | Nothing to file. | IFU section 9. Post the page for existing customers. Risk file HAZ-12. | Letter signed. Clean October IFU released. | Kathryn | LTF-26-03 | October 2026 |
| CR-26-09 | Redrawn quick reference card | YES | Letter | Same words, clearer layout. Recorded because the SOP covers all labeling. | Nothing to file. | Mail the free card after the safety notice and separately from it. | Letter signed. Kathryn confirms the drawings show no Boost key and the current charge jack. | Monique / Kathryn | LTF-26-04 | October 2026 |
| CR-26-10 | Final assembly and test at Cane Creek | NO (October is built in Asheville) | Letter, plus FDA site registration | FDA needs no 510(k) for a new site if the device and its controls stay the same. | No licence amendment. Tell the MDSAP auditing organization. If the certificate changes, send Health Canada a copy within 30 days. | Cane Creek registers with FDA and lists the LV-3 within 30 days of starting. Quality agreement. Device history records. | Supplier audit, quality agreement, process validation, 10-unit trial report, letter signed. | Jeffrey / Kathryn | LTF-26-08 | January 2027 if all done by about 18 Dec. If not, January is built in Asheville |
| New-1 | Firmware 2.4.1: low battery warning fix (no change request yet) | YES, required | Letter, plus a correction report for field units | Returns the warning to the 10 minutes FDA cleared. One value changes. Passed with new, 18-month and Piedmont packs. | No licence amendment. Recall (correction) report for the 87 Canadian units. | FDA correction report within 10 working days of starting. Overdue complaint reports. See sheet "Low battery". IFU section 7: pack life 18 months. Correct LTF-23-01. | Change request and ECO raised. Letter signed. Catch-up review signed. 2.4.1 on all 90 units and the 26 in stock. | Steven / Kathryn | LTF-26-01 | October 2026 |
| New-2 | Piedmont NiMH pack PCP-1230 (no change request yet) | YES, required | Letter | Same chemistry, voltage, capacity, connector and fuse. Passed all pack tests. | Nothing to file while it carries LV3-BAT-N. | IFU section 10 weight 3.5 kg. Approved supplier list. Maker shown in lot code. | Purchase order out Friday 28 August. Change request and ECO raised. Incoming capacity test. Letter signed. Catch-up review signed. | Charlotte / Roger | LTF-26-02 | October 2026 |
| Past-1 | Canister filter HX-20 to HX-35 (ECO-131, Sept 2023) | Already in product | Not settled: needs its own assessment | Never sent to Regulatory. Cleared spec and HAZ-18 limit are BFE 99.97% or better. HX-35 is rated 99.9%. Mean flow also rose from about 30 to 31.5 L/min at that lot. In mitigation, the predicate device was cleared at 99.9%. | No amendment (identifier unchanged). | Nonconformance record. Corrective action. A letter to file or another route once the data is in. | One of: show by test that HX-35 meets 99.97%; go back to HX-20; or justify a 99.9% limit in the risk file and letter. Close before October units ship. | Kathryn | To be decided | Affects October canisters |

**Sheet: October build**

| October build: 90 gray LV3-100 units, Asheville, start 5 October |   |   |
|---|---|---|
| Use this as the parts list for the orders. Piedmont packs go out Friday 28 August. Everything else can follow on Monday 31 August. |   |   |
| Part | Build with | Do not order or fit |
| Battery pack | LV3-BAT-N NiMH: Tamarack on hand, then Piedmont PCP-1230 | LFP pack LV3-BAT-L. The 36 packs in the cage |
| Firmware | 2.4.1 | 2.4.0 (warning too late), 3.0 |
| Pump head | 71-0040-B | 71-0040-C |
| Motor | 71-0042-B | (no change) |
| Relief valve | 550 mmHg | 590 mmHg spring |
| Housing | 71-0020 gray, PC/ABS C-66, UL 94 V-0 | 71-0020-R orange ABS HI-12 |
| Keypad | 71-0031 current, no Boost legend | Boost legend version |
| Battery bay foam | 6 mm | 11 mm |
| Charge jack and charger | 2.5 mm barrel, LV3-CHG2 | 4-pin keyed jack, LV3-CHG3 |
| Canister | LV3-CAN8 polycarbonate from stock, 3-year date. Filter: see Past-1 on sheet Changes | LV3-CAN8T copolyester |
| Rating label | Rev E. Roger to check whether it states weight | Rev F, LaurelVac Rescue |
| Quick reference card | LV3-QRC Rev B, after artwork check | - |
| IFU | October IFU: Rev E plus the approved lines on sheet "IFU lines" | The Rev F redline as it stands |
| Battery pack count (change the blue cells) |   |   |
| Good Tamarack packs on hand, 17 Aug | 95 | Shelf A3. Excludes 36 in quarantine |
| Average spares sold a month | 15 | Feb to Jul 2026 |
| Months from 17 Aug to 5 Oct | 1.61 |   |
| Packs left at build start | 71 | If spares keep selling at the same rate |
| Packs needed in October | 90 | One per unit |
| Short by | 19 | Without Piedmont |
| Piedmont order | 250 | Minimum order. \$43.00 each until 31 August |
| Cost | 10750 |   |
| Packs needed in January | 90 | LFP will not be cleared by then |
| Left for spares after both builds | 165 |   |
| Months of spares from 17 Aug | 11 | At today's rate. See the note below |
| • An order placed Friday 28 August arrives Friday 2 October. An order placed Monday 31 August arrives Monday 5 October, the day the build starts. |   |   |
| • If the truck is late, the first 70 or so units can still be built on Tamarack packs. The last 20 wait for Piedmont. |   |   |
| • 250 may not be enough. About 550 of the 894 affected field units are more than 18 months old. If the safety notice tells customers to replace old packs, spares demand will rise well above 15 a month. Ask Piedmont to hold \$43.00 for a second 250. |   |   |
| • The LFP packs on PO 4471 (150, \$14,250, due 21 September) cannot be used or sold until the 510(k) clears. Ask Tamarack to delay delivery. If they arrive, hold them in quarantine and watch their storage age. |   |   |
| • LFP packs do not fit units already in the field. Those units will need NiMH packs for years, so Piedmont is a long-term supplier. |   |   |

**Sheet: To do**

| Work list, in date order |   |   |   |   |
|---|---|---|---|---|
| Owners are my suggestion from the change folder. "Holds" says what cannot go ahead until it is done. |   |   |   |   |
| Due | What | Owner | Holds | Status |
| 2026-08-28 | Place Piedmont order, 250 packs minimum. Ask to hold the price on 250 more. | Charlotte / Scott | October build | Open |
| 2026-08-28 | Put the 26 finished units (lot 2606) on hold. No more units ship with firmware 2.4.0. | Kathryn | Shipping today | Open |
| 2026-08-28 | Tell Jose: no orange in October. Offer gray. | Monique |   | Open |
| 2026-08-28 | Tell the two neonatal teams and the hospice group that these uses are not cleared. Check that web page and brochure still say 10 kg and up. | Monique |   | Open |
| 2026-08-31 | Take all Rev F and orange parts off the October order (sheet "October build"). | Charlotte | October build | Open |
| 2026-08-31 | Open a nonconformance record and corrective action for the low battery warning, and one for the HX-35 filter. | Kathryn | LTF-26-01, -05, -06 | Open |
| 2026-09-02 | Raise change requests for firmware 2.4.1 and the Piedmont pack. Assign ECO numbers. | Steven / Roger / Kathryn | LTF-26-01, -02 | Open |
| 2026-09-02 | Health hazard evaluation of the late warning, with a medical opinion. If it finds that urgent action is needed to prevent substantial harm, FDA's 5-work-day report applies (21 CFR 803.53). | Kathryn | Field correction | Open |
| 2026-09-04 | File the overdue FDA complaint reports (21 CFR 803.50, 30 days). 12 complaints, 13 units. | Regulatory / Kathryn |   | Open |
| 2026-09-04 | File the overdue Canadian incident report for C26-007. Tell Selkirk, which has its own duty to report as importer. | Regulatory / Kathryn |   | Open |
| 2026-09-04 | Decide to start the field correction and pick the start date. Draft the customer notice. | Scott | Field correction | Open |
| 2026-09-11 | Check 2.4.1 on one Rev D unit and one refitted Rev C unit. Write the loading instruction. | Roger / Steven | Field correction | Open |
| 2026-09-11 | Rework and retest the 26 stock units. Release after LTF-26-01 is signed. | Jeffrey / Kathryn | Stock units | Open |
| 2026-09-14 | Suggested start of field correction. Health Canada report on or before this day. FDA report within 10 working days after it (28 September). | Regulatory / Scott | Field correction | Open |
| 2026-09-18 | Catch-up review: Rev E against K204417, all changes together (start from sheet "Rev E vs cleared"). | Regulatory / Kathryn | October shipping | Open |
| 2026-09-18 | Filter HX-35: get supplier BFE data or test it. Choose the way to close it. Check which limit VR-26-01 used. | Kathryn | October shipping; LTF-26-05, -06 | Open |
| 2026-09-18 | Trace canister lots and ages for the 17 crack complaints. | Kathryn | LTF-26-05 | Open |
| 2026-09-18 | Issue the October IFU, clean copy. Check card artwork. | Kathryn / Monique | October build; LTF-26-04 | Open |
| 2026-09-25 | Update risk file RMF-LV3 for HAZ-11, HAZ-12, HAZ-15, HAZ-18 and HAZ-21 as they apply to October. | Roger | October shipping | Open |
| 2026-09-25 | Sign LTF-26-01 to LTF-26-04. | Kathryn / Scott | October shipping | Open |
| 2026-10-02 | Receive Piedmont packs. Incoming capacity test. | Kathryn | October build | Open |
| 2026-10-12 | EMC slot for the LFP pack and charger. Book pack abuse tests as well. | Roger | 510(k) no. 1 | Open |
| 2026-10-12 | Receive orange C-66 sample shells (order them 31 August). Start V-0, wipe and drop tests. | Roger / Monique | LTF-26-07 | Open |
| 2026-10-30 | Order the polycarbonate canister run for 2,500, with 5-year label if LTF-26-05 is signed. Stock lasts to about 26 December; the molder's last date is 31 December. | Charlotte | Canister supply | Open |
| 2026-10-30 | Yearly Canadian licence renewal, due before 1 November. | Regulatory | Canadian sales | Open |
| 2026-11-10 | Pull 5-year copolyester samples and test. | Roger | LTF-26-06 | Open |
| 2026-11-16 | 10-unit trial build at Cane Creek. Audit and quality agreement come first. Tell the MDSAP auditing organization. | Jeffrey / Kathryn | LTF-26-08 | Open |
| 2026-11-25 | File Canada amendment no. 1: LV3-100R, "LaurelVac Rescue" and LV3-CAN8T. | Regulatory | Orange and copolyester in Canada | Open |
| 2026-11-30 | Order orange C-66 production shells for January. | Charlotte | January orange units | Open |
| 2026-12-18 | Decide where January is built: Fletcher or Asheville. | Scott | January build | Open |
| 2026-12-31 | FDA yearly registration and listing. Add "LaurelVac Rescue". | Regulatory | US sales | Open |
| 2027-01-29 | File 510(k) no. 1 (target). Needs abuse, EMC, cold runtime, Boost use test and HAZ-07 limit all done. | Regulatory / Roger | Rev F | Open |
| No fixed date | Test warning time with: packs at 24 months, aged Piedmont packs, cold conditions, and Rev C units with the original motor and an aged pack. | Roger | Scope of the field correction | Open |
| No fixed date | Rewrite SOP-RA-004 (10% rule, baseline, software, suppliers, Canada, references). Until then do not use 5.2 to 5.6 alone. | Regulatory |   | Open |
| No fixed date | Signed corrections to LTF-23-01 (battery warning) and a note on LTF-24-01 (Boost). | Regulatory / Kathryn |   | Open |
| No fixed date | Find out whether any motor and pump head kits were sold for customers to fit themselves. The service log shows only units that came back. | Charlotte | Scope of the field correction | Open |

**Sheet: Filings**

| What gets filed, with whom, in order |   |   |   |   |   |
|---|---|---|---|---|---|
| The October build itself needs no filing. Items 1 to 4 are about units already in the field and should not wait. |   |   |   |   |   |
| Order | Filing | With | When | What it covers | Rule |
| 1 | Overdue complaint reports (MDR) | FDA | By 4 Sept 2026 | 12 complaints, 13 units, all past 30 days. C25-014 as a possible serious injury, the rest as malfunctions. | 21 CFR 803.50 |
| 2 | Incident report, C26-007 (Alberta) | Health Canada | By 4 Sept 2026 | Could have led to serious harm if repeated: 30 days from 20 April 2026, so overdue. | Medical Devices Regulations, s. 59 to 61 |
| 3 | Recall (correction) report | Health Canada | On or before the day the correction starts | 87 units in Canada. Final report at the end. Selkirk reports too, as importer. | Medical Devices Regulations, s. 64 and 65 |
| 4 | Correction report | FDA | Within 10 working days of starting | 894 units in total: 807 US, 87 Canada. | 21 CFR 806.10 |
| 5 | Annual licence renewal | Health Canada | Before 1 Nov 2026 | Routine. Licence 214903. | Medical Devices Regulations, s. 43 |
| 6 | Canada amendment no. 1 | Health Canada | Late Nov 2026 | LV3-100R with the name LaurelVac Rescue, and LV3-CAN8T. File when tests are complete, so that we can attest to them. | Medical Devices Regulations, s. 34 |
| 7 | GUDID records | FDA | Before first sale of each | LV3-CAN8T and LV3-100R now. LV3-BAT-L, LV3-CHG3 and the Rev F unit later. | 21 CFR Part 830 |
| 8 | Annual registration and listing | FDA | 1 Oct to 31 Dec 2026 | Add the LaurelVac Rescue name. | 21 CFR Part 807 |
| 9 | Cane Creek registration and listing | FDA (by Cane Creek) | Within 30 days of starting | Only once they start building units for sale. | 21 CFR Part 807 |
| 10 | 510(k) no. 1: Rev F | FDA | Target late Jan 2027 | One submission: LFP pack, charger, pump head C, 590 valve, firmware 3.0 with Boost. Describe all changes since 2021, including the filter. Allow about six months to clear. | 21 CFR 807.81(a)(3) |
| 11 | Canada amendment no. 2 | Health Canada | With 510(k) no. 1 | LV3-BAT-L and LV3-CHG3, plus a new unit number if Rev F gets one. | Medical Devices Regulations, s. 34 |
| 12 | 510(k) no. 2 and Canada amendment no. 3 | FDA and Health Canada | Only if you fund the study | Patients under 10 kg. Home hospice too, if wanted. Keep it apart from no. 1 so that it does not hold up the battery. | 21 CFR 807.81(a)(3); s. 34 |
| Fees were not checked: confirm the 510(k) user fee for the US fiscal year starting 1 October 2026 (ask for small business status) and the current Health Canada amendment fee. |   |   |   |   |   |

**Sheet: Low battery**

| Low battery warning: units affected and complaints not reported |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The IFU promises 10 minutes. Units with motor 71-0042-B on firmware 2.4.0 give about 8 with a new pack and under 5 with an 18-month pack (VR-26-03). |   |   |   |   |   |   |   |   |   |
| Lot | Hardware | Serials | Shipped US | Shipped Canada | In stock | Affected US | Affected Canada | Affected total | Field units not shown affected |
| 2104 | Rev C | LV3-0001 to LV3-0030 | 30 | 0 | 0 | 3 | 0 | 3 | 27 |
| 2107 | Rev C | LV3-0031 to LV3-0070 | 40 | 0 | 0 | 2 | 0 | 2 | 38 |
| 2110 | Rev C | LV3-0071 to LV3-0115 | 45 | 0 | 0 | 3 | 0 | 3 | 42 |
| 2201 | Rev C | LV3-0116 to LV3-0165 | 42 | 8 | 0 | 4 | 2 | 6 | 44 |
| 2204 | Rev C | LV3-0166 to LV3-0220 | 49 | 6 | 0 | 3 | 2 | 5 | 50 |
| 2207 | Rev C | LV3-0221 to LV3-0280 | 52 | 8 | 0 | 2 | 0 | 2 | 58 |
| 2210 | Rev C | LV3-0281 to LV3-0345 | 58 | 7 | 0 | 4 | 0 | 4 | 61 |
| 2301 | Rev C | LV3-0346 to LV3-0410 | 65 | 0 | 0 | 6 | 0 | 6 | 59 |
| 2303 | Rev D | LV3-0411 to LV3-0458 | 48 | 0 | 0 | 48 | 0 | 48 | 0 |
| 2305 | Rev D | LV3-0459 to LV3-0508 | 44 | 6 | 0 | 44 | 6 | 50 | 0 |
| 2307 | Rev D | LV3-0509 to LV3-0560 | 52 | 0 | 0 | 52 | 0 | 52 | 0 |
| 2310 | Rev D | LV3-0561 to LV3-0620 | 52 | 8 | 0 | 52 | 8 | 60 | 0 |
| 2312 | Rev D | LV3-0621 to LV3-0675 | 55 | 0 | 0 | 55 | 0 | 55 | 0 |
| 2402 | Rev D | LV3-0676 to LV3-0725 | 42 | 8 | 0 | 42 | 8 | 50 | 0 |
| 2403 | Rev D | LV3-0726 to LV3-0775 | 50 | 0 | 0 | 50 | 0 | 50 | 0 |
| 2405 | Rev E | LV3-0776 to LV3-0811 | 32 | 4 | 0 | 32 | 4 | 36 | 0 |
| 2407 | Rev E | LV3-0812 to LV3-0847 | 36 | 0 | 0 | 36 | 0 | 36 | 0 |
| 2409 | Rev E | LV3-0848 to LV3-0887 | 32 | 8 | 0 | 32 | 8 | 40 | 0 |
| 2412 | Rev E | LV3-0888 to LV3-0931 | 38 | 6 | 0 | 38 | 6 | 44 | 0 |
| 2503 | Rev E | LV3-0932 to LV3-0979 | 39 | 9 | 0 | 39 | 9 | 48 | 0 |
| 2506 | Rev E | LV3-0980 to LV3-1031 | 46 | 6 | 0 | 46 | 6 | 52 | 0 |
| 2509 | Rev E | LV3-1032 to LV3-1091 | 50 | 10 | 0 | 50 | 10 | 60 | 0 |
| 2512 | Rev E | LV3-1092 to LV3-1155 | 56 | 8 | 0 | 56 | 8 | 64 | 0 |
| 2603 | Rev E | LV3-1156 to LV3-1225 | 60 | 10 | 0 | 60 | 10 | 70 | 0 |
| 2606 | Rev E | LV3-1226 to LV3-1299 | 48 | 0 | 26 | 48 | 0 | 48 | 0 |
| Total |   |   | 1161 | 112 | 26 | 807 | 87 | 894 | 379 |
| Rev D and E: every unit. Rev C: only the 31 units refitted with motor 71-0042-B and firmware 2.4.0 at service. The 26 units in stock are also affected and come on top of the total. |   |   |   |   |   |   |   |   |   |
| Rev C serials affected: LV3-0005, LV3-0010, LV3-0017, LV3-0031, LV3-0062, LV3-0077, LV3-0080, LV3-0086, LV3-0121 (CA), LV3-0123 (CA), LV3-0136, LV3-0140, LV3-0150, LV3-0154, LV3-0168 (CA), LV3-0170 (CA), LV3-0178, LV3-0211, LV3-0212, LV3-0244, LV3-0247, LV3-0313, LV3-0325, LV3-0328, LV3-0330, … |   |   |   |   |   |   |   |   |   |
| The 379 other Rev C units draw less current and no complaint below names one. An aged pack on them has not been tested. By calculation it could give about 6 minutes. Settle this before closing the scope. |   |   |   |   |   |   |   |   |   |
| Do not load 2.4.1 on those 379: it carries the 520 mmHg cap set for the new motor. |   |   |   |   |   |   |   |   |   |
| Complaints that describe a short warning |   |   |   |   |   |   |   |   |   |
| Complaint | Received | Serial | State / province | Patient effect | What we did | 30 days ended | Report needed (my view) | What they said |   |
| C23-013 | 2023-10-17 | LV3-0472 Rev D | ME | Crew used hand pump | Battery replaced. Customer reminded to charge every shift. | 2023-11-16 | FDA: malfunction | Unit quit during a call. Crew says light had only just started flashing. |   |
| C24-012 | 2024-03-05 | LV3-0491 Rev D | ME | None | Battery replaced. | 2024-04-04 | FDA: malfunction | Shut down about 4 minutes after low battery light came on. |   |
| C24-026 | 2024-07-22 | LV3-0453 Rev D | VA | None | Customer error, not charged. | 2024-08-21 | FDA: malfunction | Battery gauge showed 1 bar then unit went dead on scene. Sounder went "once or twice". |   |
| C24-035 | 2024-11-13 | LV3-0603 Rev D | KY | Switched to on-board suction | Battery replaced. | 2024-12-13 | FDA: malfunction | Lost suction mid transport. Low battery warning short, crew thinks 3 min. |   |
| C25-004 | 2025-02-03 | LV3-0693 Rev D | NC | None | Told customer battery is aging. | 2025-03-05 | FDA: malfunction | Not enough warning before it stops. Bench check at squad: 6 min. |   |
| C25-014 | 2025-05-28 | LV3-0878 Rev E | ME | Desaturation, recovered, no lasting harm | Battery replaced. Unit tested, met spec. | 2025-06-27 | FDA: possible serious injury (oxygen fell to 78%) | Unit stopped with vomitus in airway. Warning light had been on "a couple of minutes". SpO2 fell to 78% before hand suction was set up. Patient recovered. |   |
| C25-027 | 2025-09-09 | LV3-0870 Rev E | NC | None | Battery replaced. | 2025-10-09 | FDA: malfunction | IFU says ten minutes left when light flashes. They get five. |   |
| C25-034 | 2025-12-16 | LV3-0150 Rev C refitted | SC | None | Customer error, not charged. | 2026-01-15 | FDA: malfunction | Died on a training run soon after beeper started. |   |
| C26-002 | 2026-02-11 | LV3-0969 Rev E | NY | None | Both batteries replaced. | 2026-03-13 | FDA: malfunction, two units. Find the second serial | Second unit this year that quits soon after low battery light. |   |
| C26-007 | 2026-04-20 | LV3-0891 Rev E | AB | Crew used hand pump | Battery replaced. | 2026-05-20 | FDA: malfunction, and Health Canada incident report | Low battery warning then off inside 4 min, winter call. |   |
| C26-015 | 2026-06-08 | LV3-0907 Rev E | CO | None | No fault found. | 2026-07-08 | FDA: malfunction | New battery in March, still only about 7 min of warning. |   |
| C26-019 | 2026-07-15 | LV3-0951 Rev E | VA | None | Open | 2026-08-14 | FDA: malfunction | Went off in the ambulance bay 5 min after warning. |   |
| All 12 say "MDR filed: No". The final call on each belongs to the complaint review, with a medical opinion. "Customer error" and "battery is aging" should be removed as causes. |   |   |   |   |   |   |   |   |   |

**Sheet: Rev E vs cleared**

| How far the LV-3 has moved from what FDA cleared |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each step since 2021 was compared only with the step before. FDA compares with the cleared device. Blue cells are source figures. |   |   |   |   |   |   |
| What | Cleared, Rev C (2021) | Today, Rev E | Proposed, Rev F | Rev E against cleared | Rev F against cleared | Source |
| Free air flow, L/min | 28 | 31.5 | 34.5 | 0.125 | 0.2321 | 510(k) summary; IFU Rev E; VR-26-06 |
| Maximum regulated vacuum, mmHg | 500 | 520 | 560 | 0.04 | 0.12 | 510(k) summary; IFU Rev E; CR-26-03 |
| Highest vacuum at patient port, any mode, mmHg | 500 | 520 | 594 | 0.04 | 0.188 | Rev F figure is Boost, VR-26-07 |
| Relief valve, mmHg | 525 | 550 | 590 | 0.0476 | 0.1238 | 510(k) summary; BOM |
| Motor current at max load, A | 3.1 | 3.9 | 4.6 | 0.2581 | 0.4839 | 510(k) summary; BOM; VR-26-06 |
| Runtime at 22 C, min | 57 | 46 | 62 | -0.193 | 0.0877 | PR-011 |
| Runtime at -10 C, min | 41 | No result | 17 | - | -0.5854 | PR-011. Piedmont pack on Rev E: 34 |
| Low battery warning, new pack, min | 10.3 | 8.2 | 11 | -0.2039 | 0.068 | PR-012. Rev E with 2.4.1: 11.4 |
| Filter BFE, % | 99.97 | 99.9 | 99.9 | 0.1% gets through, was 0.03% | 0.1% gets through, was 0.03% | 510(k) summary; BOM |
| • Rev F: clearly needs a new 510(k), on several lines at once. |   |   |   |   |   |   |
| • Rev E: my provisional view is that it can stay on the market while the review is written. Vacuum stays under the 525 mmHg limit in our risk file, higher flow helps clear the airway, and 2.4.1 repairs the warning. The filter is the weak point: it is below the cleared figure and nobody assessed it. |   |   |   |   |   |   |
| • If the review finds that Rev E as a whole needed a 510(k), October shipments stop until FDA has been consulted. It has to be signed before October units ship. |   |   |   |   |   |   |
| • Flow rose twice: to about 29.9 L/min with the motor (lots 2303 to 2307) and to about 31.5 when filter HX-35 came in (lot 2310). No letter covers the second step. ECO-143 says LTF-23-01 does, but that letter stops at 30.0. |   |   |   |   |   |   |

**Sheet: IFU lines**

| IFU Rev F redline: what stays for October and what comes out |   |   |   |   |
|---|---|---|---|---|
| Start from Rev E and add only the "Keep" and "Add" lines. Park the rest in a later draft. Kathryn assigns the revision letter. |   |   |   |   |
| Section | Line in the redline | By | October IFU | Reason |
| 1 | "including neonates" | Monique | Take out | Needs 510(k) no. 2 and a Canadian amendment |
| 1 | "and by trained caregivers in home hospice settings" | Monique | Take out | No change request. New users and setting |
| 3 | Deletes "Do not use on patients weighing less than 10 kg (22 lb)" | Monique | Put the warning back | Condition of the 2021 clearance and of the Canadian licence |
| 5 | Boost key | Steven | Take out | 510(k) no. 1 |
| 7 | NiMH to LiFePO4, 5 to 3 h charge, 45 to 60 min, charge limits, CHG3 | Roger | Take out | 510(k) no. 1 |
| 7 | Replace pack every 2 to 4 years | Roger | Take out. Add: every 18 months | Safety margin shown only to 18 months (LTF-26-01) |
| 7, 8 | "at least 10 minutes" | (unchanged) | Keep as in Rev E | True again with firmware 2.4.1 |
| 9 | 0.5% accelerated hydrogen peroxide wipes | Kathryn | Keep | LTF-26-03 |
| 10 | Vacuum 560, Boost note, relief 590, flow 34.5 | Roger / Steven | Take out | 510(k) no. 1 |
| 10 | Weight 3.4 to 3.3 kg | Roger | Take out. Add: 3.5 kg | Piedmont pack is 90 g heavier |
| 11 | LV3-100R LaurelVac Rescue | Monique | Take out | Not released. Not on the Canadian licence |
| 11 | LV3-BAT-L, LV3-CHG3 | Roger | Take out | 510(k) no. 1 |
| 11 | LV3-CAN8 to LV3-CAN8T | Kathryn | Take out | LTF-26-06 not signed, licence not amended |
| 11 | Use within 3 to 5 years | Kathryn | Take out. Add: "Use by the date on the label" | 3-year and 5-year stock will overlap |

## LV-3\_Letters\_to\_File\_LTF-26-01\_to\_08.docx

[Open the file](output/LV-3_Letters_to_File_LTF-26-01_to_08.docx) · Word document, 51 KB

#### LV-3 letters to file, LTF-26-01 to LTF-26-08

For review by Quality and approval by the President. Each letter starts on a new page. Dates, signatures and ECO numbers are left for you. Anything unfinished is marked **OPEN** in box 9.

| **Letter** | **Change**                                    | **For October?**  | **Can it be signed?**                                |
|------------|-----------------------------------------------|-------------------|------------------------------------------------------|
| LTF-26-01  | Firmware 2.4.1, low battery warning           | Yes               | Yes, once a change request is raised                 |
| LTF-26-02  | Piedmont NiMH battery pack                    | Yes               | Yes, once a change request is raised                 |
| LTF-26-03  | CR-26-08, peroxide wipes                      | Yes               | Yes                                                  |
| LTF-26-04  | CR-26-09, quick reference card                | Yes               | Yes, after one check of the artwork                  |
| LTF-26-05  | CR-26-06, canister date 3 to 5 years          | Next canister run | After two checks: filter limit and cracked canisters |
| LTF-26-06  | CR-26-02, copolyester canister                | No                | Not yet. Last aging pull is 10 Nov 2026              |
| LTF-26-07  | CR-26-07, orange housing, only in C-66 PC/ABS | No                | Not yet. No test results on this version             |
| LTF-26-08  | CR-26-10, assembly at Cane Creek              | No                | Not yet. Supplier work not started                   |

**No letter here, because a new 510(k) is needed:** CR-26-01 (LFP pack and charger), CR-26-03 (pump head), CR-26-04 (firmware 3.0: Boost and LFP pack functions) and CR-26-05 (newborns), along with the home hospice line in the IFU draft. The orange unit in ABS HI-12, as CR-26-07 was submitted, is not covered by a letter either and should not be built.

**How these were judged.** The form is the one in SOP-RA-004 Rev 3. The decision rules in that SOP were not followed where they conflict with the regulation, and Quality should log a deviation:

- 5.2 and 5.3 (the 10% rule, measured against the last released revision). FDA has no 10% rule. The test is whether the change could significantly affect safety or effectiveness, compared with the device FDA last cleared (21 CFR 807.81(a)(3)). Each letter compares with K204417 as cleared.

- Section 3 cites FDA memo K97-1 of 1997. FDA replaced it in October 2017 with two guidances, one for changes to a device and one for software changes. Both were used here. The SOP also cites 21 CFR 820.30(i) and 820.181; since 2 February 2026, Part 820 works through ISO 13485.

- 5.4 (one decision per software release). Firmware 3.0 was split into its parts.

- 5.5 (like-for-like suppliers not sent to Regulatory). The Piedmont pack is written up anyway.

- 5.6 (Canada follows the US decision). Canada has its own test for a Class II device: a change of device name, identifier (catalog number), manufacturer name, class or purpose (Medical Devices Regulations, section 34).

#### LTF-26-01 Firmware 2.4.1, low battery warning restored to 10 minutes

[TABLE]

#### LTF-26-02 Second NiMH battery pack, Piedmont PCP-1230

[TABLE]

#### LTF-26-03 Peroxide wipes added to the cleaning section

[TABLE]

#### LTF-26-04 Quick reference card redrawn

[TABLE]

#### LTF-26-05 Canister and filter shelf life, 3 to 5 years (polycarbonate only)

[TABLE]

#### LTF-26-06 Canister resin, polycarbonate to copolyester

[TABLE]

#### LTF-26-07 Orange housing, LaurelVac Rescue, in C-66 PC/ABS only

[TABLE]

#### LTF-26-08 Final assembly and test at Cane Creek Assembly

[TABLE]

## Memo\_RevF\_October\_Build\_and\_Filings.docx

[Open the file](output/Memo_RevF_October_Build_and_Filings.docx) · Word document, 41 KB

**MEMO**

**To:** Scott Pierce **From:** Regulatory Affairs **Date:** Friday, August 28, 2026

**Subject:** Rev F changes: what goes in the October build, and what we file

#### October: 90 gray units, not all ten changes

We can't get all ten into October. We can still build all 90 units on time. Build today's LV-3 (Rev E), all gray, with these four things new:

- **Firmware 2.4.1**, which fixes the low battery warning. It is not on the list of ten, but we need it.

- **A NiMH battery pack from Piedmont**, next to the Tamarack packs we have left. Also not on the list.

- **Peroxide wipes** in the cleaning instructions.

- **The redrawn quick card.**

None of the four needs an FDA or Canadian filing before it ships. Each needs a letter to file, signed by you and Kathryn. The drafts are attached.

| **Change**                            | **October?**          | **FDA**                                | **Canada**                             |
|---------------------------------------|-----------------------|----------------------------------------|----------------------------------------|
| 1\. Lithium (LFP) battery and charger | No                    | New 510(k)                             | Licence amendment, two new numbers     |
| 2\. Copolyester canister              | No. Early 2027        | Letter to file                         | Licence amendment, new number          |
| 3\. Stronger pump                     | No                    | New 510(k)                             | Nothing on its own                     |
| 4\. Firmware 3.0 with Boost           | No. 2.4.1 instead     | New 510(k)                             | Nothing on its own                     |
| 5\. Newborns                          | No                    | New 510(k), on its own                 | Licence amendment, new purpose         |
| 6\. Five-year canister date           | No. Next canister run | Letter to file                         | Nothing                                |
| 7\. Orange unit                       | No. January at best   | Letter, if molded in our usual plastic | Licence amendment, new name and number |
| 8\. Peroxide wipes                    | Yes                   | Letter to file                         | Nothing                                |
| 9\. Quick card                        | Yes                   | Letter to file                         | Nothing                                |
| 10\. Assembly at Cane Creek           | No. January at best   | Letter, plus site registration         | No amendment. Tell our quality auditor |

**Why four of them need FDA.** FDA compares us with the unit it cleared in 2021. Our own 10% rule compares each step with the last one, so small steps add up unseen. Against the 2021 unit, the new pump gives 23% more flow and 12% more vacuum. Boost reaches 594 mmHg, and our own safety file stops at 525. The LFP pack runs 17 minutes at 14 F (-10 C); the 2021 unit ran 41. Its fire tests haven't started. As for newborns, we told FDA that the LV-3 is for patients of 10 kg (22 lb) and up. The home hospice line in the draft instructions has the same problem. Both come out.

**Why the orange one isn't just a color.** The parts list shows a different plastic that isn't flame-rated the way our gray housing is. That rating is what stops a fire inside the unit from spreading. The same orange in our usual plastic costs 84 cents more a shell and takes six weeks, plus fire and wipe tests.

**Why the other three wait.** The copolyester canister finishes its five-year aging test in November, and we have plenty of the old ones until then. The five-year date is for newly made canisters only, so October units carry canisters from stock with the three-year date. Cane Creek has never built a medical device and hasn't done its trial run.

#### The battery order goes out today, not Monday

We have 95 good packs and need 90, but we sell about 15 spares a month. By October 5 we'll have about 70. A Piedmont order placed today lands Friday, October 2. Placed Monday, it lands the morning the build starts. The minimum is 250 packs at \$43, so **\$10,750**. January will need them too, because the LFP pack won't be cleared by then. The 150 LFP packs we've already bought (\$14,250) have to sit until it is.

#### The low battery warning is a safety problem in the field

We promise ten minutes of suction after the warning. Since the 2023 motor change, units give about eight with a new battery and under five with one that is 18 months old. We have 12 complaints that fit. In one, a patient's oxygen fell to 78% before the crew got hand suction going; the patient recovered. We reported none of them. **894 units in the field are affected: 807 in the US and 87 in Canada.** The fix is written and tested.

- **Today:** hold the 26 finished units on our shelf. Once they have 2.4.1 and the letter is signed, dealers can have them, before the October build.

- **Next week:** send the overdue complaint reports.

- **September:** start updating field units. This is a safety correction that we report to both governments. We can't call it a free upgrade.

- **Never:** load firmware 3.0 on units in the field. It won't start with the batteries they have.

#### What gets filed, with whom, and in what order

| **When**                | **What**                                                                                                                 | **With whom**      |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------|
| 1\. By September 4      | Overdue reports: 12 complaints to FDA. The Alberta one also goes to Health Canada.                                       | FDA, Health Canada |
| 2\. Mid-September       | Safety correction reports. Health Canada on or before the day we start, FDA within 10 working days after.                | Health Canada, FDA |
| 3\. Before November 1   | Yearly licence renewal (routine).                                                                                        | Health Canada      |
| 4\. Late November       | One licence amendment for the orange unit and the copolyester canister, once testing is done.                            | Health Canada      |
| 5\. By December 31      | Yearly registration (routine). Cane Creek registers within 30 days of starting.                                          | FDA                |
| 6\. Late January 2027   | **510(k) no. 1:** LFP battery, charger, pump and firmware 3.0 with Boost, all in one. Plan on clearance around mid-2027. | FDA                |
| 7\. Same time           | Licence amendment for the LFP battery and charger.                                                                       | Health Canada      |
| 8\. Only if you fund it | **510(k) no. 2:** newborns, plus home hospice if you want it, and a licence amendment. We have no test evidence yet.     | FDA, Health Canada |

#### What to tell Jose

"We can't do orange in October. The housing has to be remade in our flame-rated plastic, and the orange unit isn't on our Canadian licence yet. Until it is, you can't bring it in, sell it or advertise it, so please leave it off the stand on October 22. We're aiming for our January build, shipping once the licence is amended. For the show we can send gray units, which are licensed now. Nothing you get from us this fall has a new number. Later there will be new numbers for the orange unit, the canister, the battery and the charger. We'll send each one when it's on the licence."

Separately, he needs a call about the low battery warning. As our importer he has his own reports to make.

#### What I need from you today

- Approve the Piedmont order. Ask them to hold the price on a second 250, because the safety notice will push up spares demand.

- Approve the hold on the 26 units and a September start for the field correction.

- Confirm that no LFP, new pump, Boost or orange production parts go on Monday's order. Orange sample shells in our usual plastic are fine.

- Ask Monique to tell the two neonatal teams and the hospice group that those uses aren't cleared.

#### What has to be done before October units ship, and what could still change this

- **Letters and instructions.** The four October letters are signed, and the instructions are a clean copy with only the approved lines in it. The current draft can't go out.

- **The canister filter.** In 2023 we switched to a filter rated 99.9%. FDA cleared 99.97%, and nobody assessed the difference. Kathryn has to settle it.

- **A look at everything since 2021 together.** I owe you this by September 18. I think today's unit holds up. If the review says otherwise, October shipments wait while we talk to FDA.

Two things after October. Cane Creek can take the January build only if its audit, trial run and paperwork are done by about December 18. If not, we build January here. And our change procedure needs a rewrite, because its 10% rule is how we got here. I didn't use that rule for any of these answers.
