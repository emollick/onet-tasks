# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SS07\_MRB\_Evaluation.xlsx

[Open the file](output/SS07_MRB_Evaluation.xlsx) · Excel workbook, 65 KB

**Sheet: Summary**

| Shipset 07 (N473CV): MRB engineering evaluation |   |   |   |   |
|---|---|---|---|---|
| Supports the memorandum to the Board of June 16, 2026. Source files as issued June 12, 2026. |   |   |   |   |
| Recommendation |   |   |   |   |
| •  Do not release Shipset 07 as inspected. Release it when the kit below is complete and its conditions are met. |   |   |   |   |
| •  July 1 is achievable, but with no float, and only if the forward RH fitting is released to the 5-axis cell by 07:00 on June 17. It should not be given to anyone as an unconditional commitment. |   |   |   |   |
| •  Two delivered aircraft are affected by what this review found: N471CV (pins 0231 and 0232) and N472CV (aft fittings 0123 and 0124). Written notice to the Authority is due by the end of Tuesday June 16 (C.7.3). |   |   |   |   |
| Recommended kit |   |   |   |   |
| Position | Inspected part | Release with | Source | Condition before it enters the kit |
| FWD LH fitting 4000-201-1 | 0131, scrap | 0119, heat 598F2 | Spare, bay 4 | Dimensional report reviewed; position recomputed as a diameter |
| FWD RH fitting 4000-201-2 | 0132, scrap | New fitting from the heat 617B3 blank | 5-axis slot June 17 to July 1 | Only blank of conforming plate in stock. Spare 0135 must not be used (heat 622K1) |
| AFT LH fitting 4000-203-1 | 0127, scrap | 0129, heat 619D4 | SS08 kit | Dimensional report reviewed; position recomputed as a diameter |
| AFT RH fitting 4000-203-2 | 0128 | 0128, use as is after finish rework | SS07 | Written concurrence of the Authority. Fallback: 0130 from the SS08 kit |
| Tank pins 4000-215-1 (4) | 0221 to 0224, scrap | 0209, 0210, 0211, 0212, lot P-26-031 | Bin 12 | Not 0229 or 0230 (lot P-26-044) |
| Tank links 4000-213-1 (4) | 0094 to 0097 | 0094 use as is; 0095, 0096, 0097 as accepted | SS07 | 0094: written concurrence, temper etch of the reground area, refinish |
| Beam shear strap 4000-231-1 | 0071, scrap | 0074 (0075 alternate) | Rack 3 | Measure all 22 countersinks; same lot as 0071 |
| Governing numbers (live from the calculation sheets) |   |   |   |   |
| Item | Result | Requirement | Status | Sheet |
| 0131 hole 2 bearing margin, as built | -0.0374 | 0 or more | Fails | C2 Bearing 0131 |
| 0127 safe life after proposed blend, cycles | 9126.55 | 15,000 | Fails | C4 Fatigue |
| 0128 safe life at lug bore, cycles | 20545.8 | 15,000 | Meets | C4 Fatigue |
| 0128 lug static margin | 0.6066 | 0 or more | Meets | C3 Lug |
| 0128 hole 4 true position, in | 0.019 | 0.0147 | Fails | C1 CMM check |
| 0127 hole 4 true position, in | 0.0168 | 0.0176 | Meets | C1 CMM check |
| 0094 barrel column margin | 1.967 | 0 or more | Meets | C5 Link and strap |
| Heat 622K1 yield excess, ksi | 13.9 | under 12.0 | Fails | C6 Temper |
| Lot P-26-044 delay before bake, h | 7.25 | 4.00 or less | Fails | C7 Pins |
| Guide to the workbook |   |   |   |   |
| NCR dispositions | One row per NCR: proposed and recommended disposition, reason, conditions |   |   |   |
| Further findings | Matters not covered by an open NCR |   |   |   |
| Kit and schedule | Date logic, gates and late-delivery cases |   |   |   |
| Actions | Owner and due date for each action |   |   |   |
| Notices | Content for the Authority (C.7.2, C.7.3) and FAA |   |   |   |
| Affected serials | Every serial number and plate in the two suspect lots |   |   |   |
| Inputs | Values copied from SR-4000-12 Rev C and the drawings. Yellow cells are typed in from source |   |   |   |
| C1 to C7 | Calculations with live formulas. Each repeats the stress report result first, to show that the method matches |   |   |   |
| What I could not verify from the folder |   |   |   |   |
| •  AMS-QQ-A-250/12, AMS 2658, AMS 2759/9 and AMS-QQ-P-416 are not in the folder. The limits used from them (12.0 ksi yield excess with conductivity of 38.0 to 39.9 %IACS; bake within 4 h of plating) are from working knowledge. Quality should confirm both against the controlled copies before the … |   |   |   |   |
| •  Dimensional reports for 0119, 0129 and 0130, and inspection records for pins 0209 to 0212 and strap 0074, were not supplied. The stock sheet and register show these parts as accepted. |   |   |   |   |
| •  SR-4000-12 was supplied as an extract. It has no fatigue entry for the forward lug bore or for the link (findings F-07 and NCR 26-0420). |   |   |   |   |
| •  The FAA reporting reference (14 CFR 21.3) is also from working knowledge. The regulatory contact should confirm the route and form. |   |   |   |   |

**Sheet: NCR dispositions**

| Disposition of the ten open NCRs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| “Concurrence” means written concurrence of the Authority representative before installation (Exhibit C, C.7.2). |   |   |   |   |   |   |   |   |
| NCR | Part / serial | Characteristic | Proposed | MRB engineering disposition | Engineering basis | Why this differs from the proposal | Conditions and follow-up | Concurrence |
| 26-0412 | 4000-201-1<br>S/N 0131<br>FWD LH fitting | Hole 2 location | Use as is | SCRAP | The CMM puts the upper edge at Z = 2.530 at this hole and the hole at Z = 1.955, so edge distance is .575 in (e/D 1.53), not .595. Fbru falls to 98.8 ksi. The same hole sits in the .224 land of NCR 26-0414. Strength is 8,299 lb against a load of 8,622 lb: MS = -0.04. The bolt load includes the … | The proposal used a calculated edge distance and the full .240 land. It gave +0.06 because it did not include the thin land at the same hole. | One disposition covers 26-0412 and 26-0414. No repair restores the edge distance. Replace with 0119 (heat 598F2). | Not needed |
| 26-0413 | 4000-201-2<br>S/N 0132<br>FWD RH fitting | Lug bore diameter | Repair (oversize bushing) | SCRAP | The bushing repair is sound in static strength (combined MS = +0.24, see C3) and keeps the standard pin bore. The part itself is not acceptable: it is from plate heat 622K1, which does not meet T7351 requirements. Conductivity is 38.5 %IACS and LT yield is 13.9 ksi above minimum, where the limit in … | The proposal dealt with the bore only. A bore repair cannot correct the material condition. | Replace with a new fitting from the 617B3 blank. Do not use spare 0135: it is from the same heat 622K1. | Not needed |
| 26-0414 | 4000-201-1<br>S/N 0131<br>FWD LH fitting | Flange land thickness | Use as is | SCRAP | On its own the .224 land is acceptable (bearing MS = +0.21; safe life 21,900 cycles). It is at hole 2, where edge distance is also short, and the two together give MS = -0.04. See C2. | The proposal scaled the nominal margin and did not refer to NCR 26-0412 on the same hole. | Closed with 26-0412. | Not needed |
| 26-0415 | 4000-203-1<br>S/N 0127<br>AFT LH fitting | Hole 4 position | Rework (open to 13/32) | VOID | The hole conforms. The tolerance is Ø.014 at maximum material condition. Hole 4 measures .3786, which is .0036 above the .3750 MMC size, so the tolerance is Ø.0176. Measured position is Ø.0168. See C1. | The proposal compared the result with Ø.014 and did not apply the (M) modifier. A 13/32 hole (.406) would exceed the .3790 limit and create a nonconformance. | Do not drill. The margin is only .0008, but the result is inside tolerance. 0127 is rejected under 26-0416 in any case. | Not needed |
| 26-0416 | 4000-203-1<br>S/N 0127<br>AFT LH fitting | Gouge at fillet tangent | Repair (blend .030) | SCRAP | Thickness beside the gouge is .293, so a .030 blend leaves .263, not .270. Static margin is still positive (+0.27). Fatigue is not: calculated safe life is 9,100 cycles against the 15,000 required by C.4.2. Removing the .022 gouge and nothing more leaves .271 and 11,100 cycles. The minimum … | The proposal checked static strength only, and from nominal thickness. A part with a life below 15,000 cycles cannot be delivered without a written concession from the Authority. | Replace with 0129 from the SS08 kit. Hold 0127 and do not destroy it before June 24: a life-limited repair is a possible contingency if aft LH fittings stay short (finding F-05). | Not needed for scrap |
| 26-0417 | 4000-215-1<br>S/N 0221 to 0224<br>Tank pins, lot P-26-044 | Cadmium thickness | Rework (strip and replate) | SCRAP | Plating is thin (.00021 to .00025; .0003 required). The larger defect is in the traveler: the pins left the plating tank at 15:50 and entered the bake oven at 23:05, a delay of 7 h 15 min against a limit of 4 h. At 44 to 45 HRC this steel is susceptible to hydrogen embrittlement. A late bake, a … | The proposal dealt with thickness only. Replating cannot correct the missed bake limit. | Applies to the whole lot, 0221 to 0232 (finding F-01). Cancel the plating booking for June 16. Kit 0209 to 0212 from lot P-26-031, which went into the oven after 1 h 15 min and measures .00033 to .00038. | Not needed |
| 26-0418 | 4000-231-1<br>S/N 0071<br>Beam shear strap | Countersink diameter | Use as is | SCRAP | At Ø.408 to .411 the 100° countersink is .091 to .092 deep in .090 sheet. It breaks through and leaves a knife edge and an enlarged hole. The 905 lb allowable applies to the drawing countersink (.050 deep) and cannot be used. Drawing note 5 makes the strap part of a fatigue-loaded splice, and note … | The proposed margin of +0.92 uses an allowable that does not apply to this geometry. Sealant carries no load. | Fit 0074 (0075 alternate). Measure all 22 countersinks first, because the strap is from the same lot. | Not an FSCI |
| 26-0419 | 4000-203-2<br>S/N 0128<br>AFT RH fitting | Finish scratch | Rework (touch up) | REWORK | Agreed. No measurable depth in base metal, smooth edges, and the scratch is on the faying surface between holes 1 and 3, away from the fillet and bore. Chemical film and primer are suitable for this damage. | No departure from the proposed method. | Confirm that PS-310 is an approved touch-up for drawing note 8. The drawing calls for anodize and the touch-up is chemical film. If it is not, C.2.2 makes this a repair. List it in the concurrence request for 0128 either way. | Include in the 0128 request |
| 26-0420 | 4000-213-1<br>S/N 0094<br>Tank link, FWD RH | Barrel outside diameter | Scrap | USE AS IS | The reground barrel keeps large margins at forward loads: tension +1.57, column +1.97. The clevis end still governs the link at +0.38 and is unchanged. Blend radius (1.0 min), hardness (35 HRC) and magnetic particle results are within the drawing. Pin bores and length are unaffected, so … | The proposal rested on the size of the departure, not its effect. Scrapping the link would delay the aircraft to mid-July or later for no structural gain. | Before kitting: temper etch the reground area (AMS 2649) since no burn check is recorded, confirm concentricity, restore phosphate and primer. Include a short fatigue statement in the request: area is down 8 percent and the report extract has no link fatigue entry. | REQUIRED |
| 26-0421 | 4000-203-2<br>S/N 0128<br>AFT RH fitting | Lug thickness | Use as is | USE AS IS | Static: lug MS falls from +0.66 to +0.61. Fatigue at the lug bore (F4): stress rises to 22.9 ksi and safe life falls from 24,600 to 20,500 cycles, still above 15,000. See C3 and C4. The cut moves the lug center toward the faying surface, which slightly reduces flange bending. | Same disposition, different basis. The proposal did not check fatigue, which is the closer limit, or note that the Authority must concur. | One request for 0128 covering lug thickness, hole 4 position (finding F-03) and the finish touch-up. If refused or unanswered by June 24, use 0130. | REQUIRED |

**Sheet: Further findings**

| Further findings from the review |   |   |   |   |
|---|---|---|---|---|
| None of these is covered by an open NCR as written. |   |   |   |   |
| No. | Finding | Evidence | Effect | Action |
| F-01 | Tank pin lot P-26-044 missed the embrittlement bake limit. All 12 pins are affected; two are on N471CV. | Traveler P-26-044: op 80 out of tank 02-Jun 15:50, op 85 into oven 23:05 (“Oven 2 in use to 22:40”). Delay 7 h 15 min. The comparison lot P-26-031 took 1 h 15 min. Register: 0231 and 0232 were fitted to N471CV on 10-Jun (AFT LH and AFT RH). The quality review accepted the traveler. | A single pin failure could release the tank. Failure from hydrogen can be delayed and without warning. SS08 pins 0225 to 0228 and spares 0229 and 0230 are also affected. Only 0221 to 0224 have had plating thickness recorded. | Scrap the lot. Notify the Authority and FAA. Replace 0231 and 0232 with 0207 and 0208 (good lot), already held at Redding. Open a lot NCR. |
| F-02 | Plate heat 622K1 does not meet T7351 requirements. Two fittings are on N472CV. | Certificate HP-25-1556: bought as T651 and aged by an outside processor; LT yield 61.3 and 61.9 ksi, minimum 48.0. Conductivity log: 38.3 to 38.8 %IACS on all five fittings, with hardness 84.8 to 86.3 HRB against 80 to 83 for other heats. All three signs point to under-aging. | High strength is not a benefit here: it shows that the resistance to stress corrosion in the short transverse direction has not been obtained. There is no redundant load path for a fitting. Affected: 0123 and 0124 (N472CV), 0132 (SS07), 0135 (spare), 0136 (SS08) and the plate remnant. No cracks … | Quarantine. Notify the Authority and FAA. Reject 0132, 0135 and 0136. Agree the disposition of 0123 and 0124 with both. Open a material NCR. |
| F-03 | 0128 hole 4 is out of position and was accepted. | The CMM sheet for 0128 reports “DEV”, the radial deviation, where the other three report true position diameter. Hole 4: dY +.0072, dZ -.0062, so true position is Ø.0190. Tolerance with bonus is Ø.0147. See C1. | Out by .0043. Small structural effect: edge distance remains above 2D, the bolt shift is under .010, and beam holes are transferred from the fitting. Use as is, with concurrence. | Open an NCR and add it to the 0128 request. |
| F-04 | CMM-1 was running superseded program 4000A rev 2. | 0128 was measured on CMM-1, program rev 2. The other fittings were measured on CMM-2, rev 4. Every position result from rev 2 reads half the true value. | Any fitting accepted on this set-up may have an undetected position error. This could include 0129 and 0130. | Remove rev 2 from use. List and recompute every part measured with it, starting with 0119, 0129 and 0130 before 17:00 on June 16. |
| F-05 | There are not enough conforming aft fittings for both N473CV and N472CV. | Conforming aft fittings in hand: 0128 (with concurrence), 0129 and 0130. Needed if 0123 and 0124 are replaced: two LH and two RH. Only one LH, 0129, is available. The 617B3 blank is committed to the forward RH fitting. New plate has a mill date of August 7. | If 0129 goes to N473CV, N472CV waits for an aft LH. If it goes to N472CV, N473CV slips. Possible sources: re-age and retest the 622K1 remnant in time for the July 6 slot (parts July 17); new plate; or a life-limited repair of 0127 under a C.4.2 concession. | Board to adopt 0129 for N473CV as the planning basis and put the choice to the Authority with the June 16 notice. |
| F-06 | Two aft tank pins were removed worn from N471CV at about 212 drop cycles. | Register: 0199 and 0200 (lot P-25-022), “Removed N471CV 10-Jun-2026, worn”. Aircraft total 212 cycles. | C.4.2 requires 15,000 cycles without special recurring inspections. Wear at about 1.4 percent of that needs an explanation. No measurements are in the folder. | Measure both pins and the mating bushings. Check pin wear on the lead aircraft N467CV (1,012 cycles). Report to the Authority. |
| F-07 | The report extract gives no fatigue life for the forward lug bore. | Table 8-1 covers the lug bore (F4) on the aft fitting only. Forward pin loads are 1.5 times aft loads and the lug is only 12 percent thicker. Scaling F4 gives a forward safe life of about 5,800 cycles by pin load, or 12,700 by the fatigue loads implied at F2 and F3. See C4. | Both estimates are below 15,000. This is an estimate, not a finding of noncompliance: the full report may hold the missing check. It affects every forward fitting, including 0119 and the new part. The lead aircraft has 1,012 cycles, so there is no immediate concern. | Engineering to produce the check from the full report, or complete it, by June 24 and before delivery of N473CV. |
| F-08 | Forward fittings on the first four aircraft predate the drawing change that resized the lands. | 4000-201 Rev D (18-Sep-2025): “Flange lands resized for Rev C loads”. Forward fittings on SS01 to SS04 were accepted between Nov-2024 and Jun-2025. | The folder does not show whether those fittings were substantiated for Rev C loads. | Engineering to confirm by June 24. If not, treat it under C.7.3. |
| F-09 | The material acceptance checks let heat 622K1 through. | Drawing note 3 and the log apply only “38.0 %IACS min”. Receiving report R-25-0611 checked tensile and chemistry minimums. The certificate states that conductivity was not reported. Nobody was asked to compare conductivity with yield. | Any plate aged after purchase could pass again. The same outside processor also hardened both pin lots (certs DT-9020, DT-9344), although their hardness is in limits. | Add the combined conductivity and yield rule to receiving inspection, the log and note 3. Obtain the furnace records for run DT-8817. |
| F-10 | Records for earlier deliveries are not in the folder. | No certificates or conductivity for fitting heats 512C8 and 544A6 (SS01 to SS04). No travelers for pin lots P-24-017, P-25-006 and P-25-022. | The two process escapes may not be limited to SS05 and SS06. | Quality to review these records by June 24. |

**Sheet: Kit and schedule**

| July 1 kit date |   |   |   |
|---|---|---|---|
| Dates are calculated. Yellow cells are inputs from the program note of June 12, 2026. |   |   |   |
| 1. 5-axis slot for the forward RH fitting |   |   |   |
| Release (by 07:00) | 2026-06-17 |   | Board meets June 16 at 14:00, so the release must be signed that afternoon |
| Working days needed | 10 |   | Includes peen, anodize, prime and inspection |
| Plant closed | 2026-06-19 |   | No weekend work on the cell |
| Finish (end of shift) | 2026-07-01 |   |   |
| Kit deadline (close of business) | 2026-07-01 |   | Installation starts Thursday July 2 at 07:00 |
| Float, working days | 0 |   | No allowance for a scrapped part, a late start or a failed inspection |
| 2. Authority concurrence for 0128 and 0094 |   |   |   |
| Request sent | 2026-06-16 |   | Any day later moves the reply by a day |
| Reply due (five business days, C.7.2) | 2026-06-24 |   | June 19 counted as a holiday |
| 3. Gates for July 1. All must be met |   |   |   |
| Gate | Date | Owner | If it fails |
| Dimensional records for 0119, 0129 and 0130 show conforming parts | June 16, 17:00 | O. Campbell | Decide the slot again before release. There is one blank and one slot, so only one replacement fitting can be made |
| 617B3 blank released as 4000-201-2, blank conductivity checked first | June 17, 07:00 | D. Simmons | July 1 is lost. The next slot opens July 6, with parts on July 17 |
| Authority concurs on 0128 and 0094 | June 24 | J. Tran | 0128: use 0130. 0094: no spare link; the next lot is due July 17 |
| 0094 and 0128 finish work complete | June 29 | J. Lucas | Kit incomplete |
| New forward RH fitting passes inspection, including conductivity and yield rule and CMM-2 program rev 4 | July 1 | O. Campbell | No second blank. Recovery depends on re-aged 622K1 plate or new plate (section 4) |
| 4. If the forward RH fitting is late or scrapped |   |   |   |
| Case | Fitting available | Days late | Basis |
| Recovery in the July 6 slot (parts July 17) | 2026-07-17 | 16 | If the June 17 release is missed, the 617B3 blank is still available for this slot. If the part is scrapped, the slot is usable only if the 622K1 remnant is re-aged, retested and accepted by July 6 |
| Recovery from new plate | 2026-08-21 | 51 | Assumes plate in hand on the August 7 mill date, release the next working day, and a free slot |
| Late-delivery amount per day (C.9.1) | 14200 |   | From July 13. The Authority may accept a later date where the delay comes from correcting a reported nonconformance (C.9.2) |
| Exposure: July 6 slot / new plate | 227200 | 724200 | Assumes a day-for-day slip of July 13. Amounts are before any relief under C.9.2 |
| New plate release date | 2026-08-10 |   | First working day after the mill date |
| 5. Why the slot goes to the forward RH fitting |   |   |   |
| •  It is the only position with no conforming part anywhere in stock. Spare 0135 is heat 622K1. The SS08 kit has no forward RH fitting. Forward LH has 0119, aft LH has 0129, and aft RH has 0128 and 0130. |   |   |   |
| •  The 617B3 blank is 4.00 x 1.30 x 9.6 in. The fitting needs 3.70 x .90 x 8.80 in, so it fits. Heat 617B3 is accepted: conductivity 40.6 to 41.4 %IACS and LT yield 6.6 ksi above minimum. |   |   |   |
| •  Yield risk: of six forward fittings cut from this heat, two were scrapped as setup pieces, one under NCR 26-0093, and 0131 is now scrap. This time there is no setup piece. Prove the program without metal and confirm the op 60 locator pin is seated before drilling. |   |   |   |

**Sheet: Actions**

| Actions for the Board to direct |   |   |   |   |
|---|---|---|---|---|
| Times are Pacific. The first two should not wait for the Board meeting. |   |   |   |   |
| No. | Action | Owner | Due | Closes |
| 1 | Notify the Authority in writing (C.7.3): N471CV pins 0231 and 0232; N472CV fittings 0123 and 0124. Telephone first. Recommend no further flight until resolved and tanks kept empty | Janet Tran | June 16, close of business | F-01, F-02 |
| 2 | Quarantine pins 0221 to 0230, fittings 0132, 0135 and 0136 and the 622K1 plate remnant. Correct the stock sheet, which lists some as accepted. Cancel the June 16 plating booking | Winona Peters; Jennifer Lucas (plating) | June 16, close of business | F-01, F-02, 26-0417 |
| 3 | Retrieve dimensional records for 0119, 0129 and 0130, recompute position as a diameter with bonus and re-measure on CMM-2 rev 4 if in doubt | O. Campbell | June 16, 17:00 | F-04 |
| 4 | Confirm the AMS limits used in this review against controlled copies | Janet Tran | June 16, before signature | F-01, F-02 |
| 5 | Report to the FAA under 14 CFR 21.3 | Janet Tran | Within 24 h of the determination; no later than June 17, 14:00 | F-01, F-02 |
| 6 | Send concurrence requests: 0128 (lug thickness, hole 4, finish) and 0094 (barrel diameter) | Dmitri Meyer prepares; Janet Tran sends | June 16; reply due June 24 | 26-0419, -0420, -0421, F-03 |
| 7 | Open NCRs: lot P-26-044; heat 622K1; 0128 hole 4 | O. Campbell | June 16 | F-01 to F-03 |
| 8 | Release the 617B3 blank to the 5-axis cell as 4000-201-2, after a conductivity check of the blank | Darnell Simmons | June 17, 07:00 | 26-0413 |
| 9 | Move to the SS07 kit: 0119, 0129, pins 0209 to 0212, strap 0074. Hold 0130 and pin 0213 | Winona Peters | June 18 | 26-0412, -0416, -0417, -0418 |
| 10 | Support replacement of 0231 and 0232 with 0207 and 0208 at Redding. Preserve the removed pins. Replenish the Authority’s two spares from 0213 and the next lot | Darnell Simmons, with the Authority | Before next flight of N471CV | F-01 |
| 11 | Propose the N472CV plan: inspection, replacement, source of an aft LH fitting (re-aged plate, new plate, or life-limited 0127) | Dmitri Meyer, with MRB engineering | June 18; decision June 24 | F-02, F-05 |
| 12 | Measure the 22 countersinks on strap 0074 | K. Alvarez | June 18 | 26-0418 |
| 13 | Supply the forward lug bore fatigue check and confirm SS01 to SS04 forward fittings for Rev C loads | Engineering (cover for M. Wells to be named by J. Tran) | June 24; before delivery of N473CV | F-07, F-08 |
| 14 | Review bake times for pin lots P-24-017, P-25-006 and P-25-022; plate records for heats 512C8 and 544A6; all parts measured with CMM-1 rev 2 | Reviewer named by Janet Tran, other than the original traveler reviewer | June 24 | F-04, F-10 |
| 15 | Measure worn pins 0199 and 0200 and report the cause | Dmitri Meyer | June 24 | F-06 |
| 16 | Finish work: touch up 0128; temper etch, phosphate and prime 0094 | Jennifer Lucas | June 29 | 26-0419, -0420 |
| 17 | Corrective action: combined conductivity and yield check; plating not started unless an oven is free; CMM program control | Janet Tran | June 30 | F-01, F-04, F-09 |
| 18 | Final kit audit by serial number against the Summary sheet | O. Campbell | July 1, close of business | All |

**Sheet: Notices**

| Content for the Authority and the FAA |   |   |
|---|---|---|
| Facts for the letters. The Authority notice and concurrence requests are separate documents with separate clocks. |   |   |
| A. Notice under C.7.3 (delivered items). Due by end of June 16 |   |   |
| Item | N471CV (SS05) | N472CV (SS06) |
| Serial numbers | Tank pins 4000-215-1, S/N 0231 (AFT LH) and 0232 (AFT RH), lot P-26-044, shipped June 8 on PS 22817, fitted June 10 | Aft support fittings 4000-203-1 S/N 0123 (LH) and 4000-203-2 S/N 0124 (RH), plate heat 622K1 |
| Departure | Embrittlement relief bake started 7 h 15 min after plating; limit 4 h. Pins from the same lot also have plating below .0003 in; 0231 and 0232 were not measured | Plate does not meet the T7351 combination of conductivity and yield. Conductivity 38.3 to 38.7 %IACS; LT yield 13.9 ksi above minimum |
| Why it matters | Possible delayed cracking of a hardened steel pin under steady load. Loss of a pin could release the tank | Resistance to stress corrosion cracking across the short transverse grain is not assured. No second load path |
| What is not known | Whether any pin is cracked. None has been reported | Whether any crack exists. None has been reported. Static strength is not in question |
| Recommended action | No further flight until both pins are replaced with 0207 and 0208 (lot P-26-031), held at Redding on PS 22604. Keep the tank empty meanwhile. Return the removed pins | No further flight until Cosumnes, the Authority and the FAA agree a disposition. Keep the tank empty meanwhile. The expected outcome is replacement of both fittings; supply is limited (finding F-05) |
| In service since | June 10, 2026 (aircraft total 212 cycles) | March 27, 2026, 118 cycles |
| B. Requests for concurrence under C.7.2. Send June 16; reply due June 24 |   |   |
| Item | Aft RH fitting 4000-203-2, S/N 0128 | Tank link 4000-213-1, S/N 0094 |
| Departure | (1) Lug thickness .772; drawing .800 ±.010. (2) Hole 4 position Ø.0190; allowed Ø.0147. (3) Finish scratch on the faying surface restored with chemical film and primer in place of anodize | Barrel outside diameter 1.341 over 2.1 in near mid-span; drawing 1.375 ±.010 |
| Substantiation | Lug MS +0.61 (nominal +0.66). Hole 4 edge distance 2.1D, bearing allowable unchanged | Tension MS +1.57, column MS +1.97. Clevis end still governs at +0.38 |
| Effect on life | Lug bore safe life 20,500 cycles (nominal 24,600); required 15,000 | Barrel stress up 9 percent at a low level. Fatigue statement to be attached |
| Effect on interchangeability | None. Pin bore Ø1.0005 +.0010/-.0000 unchanged | None. Pin bores and 12.000 length unchanged |
| Effect on maintenance | None. No life limit or added inspection. Record in the as-delivered configuration (C.4.4) | None. Record in the as-delivered configuration (C.4.4) |
| C. FAA |   |   |
| •  Both delivered-item findings are defects in articles that have left the quality system and could lead to a primary structural failure. I recommend reporting both under 14 CFR 21.3, within 24 hours of the Board’s determination. If the determination is made on June 16 at 14:00, the report is due … |   |   |
| •  C.7.4 keeps this duty separate from the contract notice. Notice to the Authority does not satisfy it. |   |   |
| •  0128 and 0094 depart from approved type design data. Approve both through the route the design approval requires (for example, a designee approval of the substantiation) before installation. The folder does not show which route applies. |   |   |
| •  Corrective action on N472CV, and any life-limited repair, will need FAA-approved data and a change to the Airworthiness Limitations if a life limit is set. |   |   |

**Sheet: Affected serials**

| Affected serials and plate |   |   |   |   |   |
|---|---|---|---|---|---|
| Every item in the two suspect lots, from the serial register and stock sheet of June 12, 2026. |   |   |   |   |   |
| Lot / heat | Part | Serial | Shipset | Location | Action |
| Lot P-26-044 | Tank pin | 0221 | SS07 | MRB hold | Scrap (NCR 26-0417) |
| Lot P-26-044 | Tank pin | 0222 | SS07 | MRB hold | Scrap (NCR 26-0417) |
| Lot P-26-044 | Tank pin | 0223 | SS07 | MRB hold | Scrap (NCR 26-0417) |
| Lot P-26-044 | Tank pin | 0224 | SS07 | MRB hold | Scrap (NCR 26-0417) |
| Lot P-26-044 | Tank pin | 0225 | SS08 | SS08 kit, shelf 2 | Quarantine, scrap |
| Lot P-26-044 | Tank pin | 0226 | SS08 | SS08 kit, shelf 2 | Quarantine, scrap |
| Lot P-26-044 | Tank pin | 0227 | SS08 | SS08 kit, shelf 2 | Quarantine, scrap |
| Lot P-26-044 | Tank pin | 0228 | SS08 | SS08 kit, shelf 2 | Quarantine, scrap |
| Lot P-26-044 | Tank pin | 0229 | Spare | Bonded stock, bin 12 | Quarantine, scrap |
| Lot P-26-044 | Tank pin | 0230 | Spare | Bonded stock, bin 12 | Quarantine, scrap |
| Lot P-26-044 | Tank pin | 0231 | SS05 | Installed N471CV, AFT LH | Replace with 0207 or 0208 before next flight |
| Lot P-26-044 | Tank pin | 0232 | SS05 | Installed N471CV, AFT RH | Replace with 0207 or 0208 before next flight |
| Heat 622K1 | Fitting AFT LH | 0123 | SS06 | Installed N472CV | No further flight until disposition is agreed |
| Heat 622K1 | Fitting AFT RH | 0124 | SS06 | Installed N472CV | No further flight until disposition is agreed |
| Heat 622K1 | Fitting FWD RH | 0132 | SS07 | MRB hold | Scrap (NCR 26-0413) |
| Heat 622K1 | Fitting FWD RH | 0135 | Spare | Bonded stock, bay 4 | Quarantine, reject. Do not kit |
| Heat 622K1 | Fitting FWD LH | 0136 | SS08 | SS08 kit, shelf 2 | Quarantine, reject |
| Heat 622K1 | Plate | Remnant | Stock | Plate rack, 4.00 x 6.0 x 9.6 | Quarantine. Candidate for re-aging and full retest |
| Good pins, lot P-26-031: demand against supply |   |   |   |   |   |
| Use | Need | Serials |   | Location | Remark |
| N471CV | 2 | 0207, 0208 |   | Authority spares, Redding | Already at the aircraft’s base |
| N473CV (SS07) | 4 | 0209 to 0212 |   | Bin 12 |   |
| Reserve | 1 | 0213 |   | Bin 12 | First replacement for the Authority’s two spares; one more is owed from the next lot |
| N474CV (SS08) | 4 | None |   |   | New lot needed. Lot P-26-044 took May 12 to June 4 |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells are typed from the source named. All calculation sheets refer to these cells by name. |   |   |   |   |   |   |
| Design values and factors (SR-4000-12 Rev C) |   |   |   |   |   |   |
| Quantity | Value | Unit | Cell name |   |   | Source |
| Ftu, L | 61 | ksi | FtuL |   |   | Table 2-1 |
| Ftu, ST | 57 | ksi | FtuST |   |   | Table 2-1 |
| Fbru, e/D 1.5 | 97 | ksi | Fbru15 |   |   | Table 2-1 |
| Fbru, e/D 2.0 | 124 | ksi | Fbru20 |   |   | Table 2-1 |
| Ultimate factor | 1.5 |   | UF |   |   | Section 3 |
| Fitting factor | 1.15 |   | FF |   |   | Section 3 |
| Bolt diameter | 0.375 | in | Dbolt |   |   | Section 4.3 |
| Bolt shear allowable | 10490 | lb | Pbolt |   |   | Section 4.2 |
| Pin axis Z | -5 | in | Zpin |   |   | Section 2 |
| Lug radius R | 1.25 | in | Rlug |   |   | Section 5.1 |
| Fatigue curve constant | 11.812 |   | FA |   |   | Section 8.2 |
| Fatigue curve slope | 5 |   | FB |   |   | Section 8.2 |
| Scatter factor | 5 |   | SCF |   |   | Section 8.1 |
| Required safe life | 15000 | cycles | NREQ |   |   | Section 8.1; Exhibit C, C.4.2 |
| Link Ftu | 150 | ksi | FtuLink |   |   | Section 2 |
| Link Fcy | 132 | ksi | FcyLink |   |   | Section 2 |
| Steel modulus E | 29000 | ksi | Esteel |   |   | Section 2 |
| Link maximum tension (ultimate x 1.15) | 47300 | lb | PtLink |   |   | Section 6 |
| Link maximum compression (ultimate x 1.15) | 32292 | lb | PcLink |   |   | Section 6 |
| Link length, pin to pin | 12 | in | Llink |   |   | Section 6 |
| Lug factors (Appendix A). Linear interpolation |   |   |   |   |   |   |
| R/D | 0.8 | 0.9 | 1 | 1.1 | 1.2 |   |
| Kbr | 0.66 | 0.77 | 0.87 | 0.96 | 1.04 |   |
| Ktr | 0.5 | 0.57 | 0.64 | 0.7 | 0.75 |   |
| W/D | 1.6 | 1.8 | 2 | 2.2 | 2.4 |   |
| Kt | 0.975 | 0.965 | 0.95 | 0.935 | 0.915 |   |
| Pin loads, lb (Table 3-1) |   |   |   |   |   |   |
| Case | Level | FWD Fy | FWD Fz | AFT Fy | AFT Fz | Condition |
| LC01 | LIM | 280 | -23400 | 190 | -15600 | Vertical maneuver, 2.5 g |
| LC02 | LIM | -280 | 9360 | -190 | 6240 | Vertical maneuver, -1.0 g |
| LC03A | LIM | 1500 | -27420 | 1000 | -18280 | Vertical gust VC, Fy outboard |
| LC03B | LIM | -1500 | -27420 | -1000 | -18280 | Vertical gust VC, Fy inboard |
| LC04A | LIM | 3560 | -15160 | 2370 | -10110 | Lateral gust, Fy outboard |
| LC04B | LIM | -3560 | -17410 | -2370 | -11610 | Lateral gust, Fy inboard |
| LC05 | LIM | -2250 | -19840 | -1500 | -13230 | Rolling pull-out |
| LC06 | LIM | 2900 | -19190 | 1930 | -12790 | Two-point landing, drift |
| LC07 | LIM | 470 | -20590 | 310 | -13730 | Full salvo drop transient |
| LC08 | ULT | -4680 | -12640 | -3120 | -8420 | Emergency landing, 3.0 g side |
| LC09 | ULT | 0 | 28080 | 0 | 18720 | Emergency landing, 3.0 g up |

**Sheet: C1 CMM check**

| C1. Hole position, all four fittings |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| True position = 2 x √(dY² + dZ²). Tolerance = Ø.014 + (hole diameter - .3750), from the (M) modifier. Y14.5-2009. |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Hole | Diameter | Nominal Y | Nominal Z | Actual Y | Actual Z | Position, calculated | CMM reported | Tolerance with bonus | Result | Remark |
| 0131 | 1 | 0.3767 | -1.05 | 1.75 | -1.0509 | 1.7471 | 0.0061 | 0.0061 | 0.0157 | Conforms |   |
| 0131 | 2 | 0.3762 | 1.05 | 1.75 | 1.052 | 1.955 | 0.41 | 0.41 | 0.0152 | REJECT | NCR 26-0412 |
| 0131 | 3 | 0.3769 | -1.05 | 0 | -1.0498 | -0.0025 | 0.005 | 0.005 | 0.0159 | Conforms |   |
| 0131 | 4 | 0.3765 | 1.05 | 0 | 1.0476 | -0.0006 | 0.0049 | 0.0049 | 0.0155 | Conforms |   |
| 0131 | 5 | 0.3765 | -1.05 | -1.75 | -1.0484 | -1.7505 | 0.0034 | 0.0034 | 0.0155 | Conforms |   |
| 0131 | 6 | 0.3768 | 1.05 | -1.75 | 1.0493 | -1.7504 | 0.0016 | 0.0016 | 0.0158 | Conforms |   |
| 0132 | 1 | 0.377 | -1.05 | 1.75 | -1.0482 | 1.7494 | 0.0038 | 0.0038 | 0.016 | Conforms |   |
| 0132 | 2 | 0.3768 | 1.05 | 1.75 | 1.0476 | 1.7488 | 0.0054 | 0.0054 | 0.0158 | Conforms |   |
| 0132 | 3 | 0.376 | -1.05 | 0 | -1.0479 | -0.0027 | 0.0068 | 0.0068 | 0.015 | Conforms |   |
| 0132 | 4 | 0.3763 | 1.05 | 0 | 1.0512 | -0.002 | 0.0047 | 0.0047 | 0.0153 | Conforms |   |
| 0132 | 5 | 0.377 | -1.05 | -1.75 | -1.0489 | -1.7489 | 0.0031 | 0.0031 | 0.016 | Conforms |   |
| 0132 | 6 | 0.3768 | 1.05 | -1.75 | 1.0484 | -1.7499 | 0.0032 | 0.0032 | 0.0158 | Conforms |   |
| 0127 | 1 | 0.3767 | -1.05 | 1.75 | -1.052 | 1.7521 | 0.0058 | 0.0058 | 0.0157 | Conforms |   |
| 0127 | 2 | 0.3756 | 1.05 | 1.75 | 1.0516 | 1.7502 | 0.0032 | 0.0032 | 0.0146 | Conforms |   |
| 0127 | 3 | 0.3771 | -1.05 | 0 | -1.0482 | 0.0002 | 0.0036 | 0.0036 | 0.0161 | Conforms |   |
| 0127 | 4 | 0.3786 | 1.05 | 0 | 1.0448 | 0.0066 | 0.0168 | 0.0168 | 0.0176 | Conforms | NCR 26-0415. Conforms once the bonus is applied |
| 0127 | 5 | 0.3763 | -1.05 | -1.75 | -1.0505 | -1.7488 | 0.0026 | 0.0026 | 0.0153 | Conforms |   |
| 0127 | 6 | 0.3765 | 1.05 | -1.75 | 1.0483 | -1.7508 | 0.0038 | 0.0038 | 0.0155 | Conforms |   |
| 0128 | 1 | 0.3768 | -1.05 | 1.75 | -1.0508 | 1.7493 | 0.0021 | 0.0011 | 0.0158 | Conforms |   |
| 0128 | 2 | 0.3756 | 1.05 | 1.75 | 1.0512 | 1.7526 | 0.0057 | 0.0029 | 0.0146 | Conforms |   |
| 0128 | 3 | 0.3756 | -1.05 | 0 | -1.049 | 0.0017 | 0.0039 | 0.002 | 0.0146 | Conforms |   |
| 0128 | 4 | 0.3757 | 1.05 | 0 | 1.0572 | -0.0062 | 0.019 | 0.0095 | 0.0147 | REJECT | Accepted on the CMM sheet. New finding F-03 |
| 0128 | 5 | 0.3758 | -1.05 | -1.75 | -1.0476 | -1.7511 | 0.0053 | 0.0026 | 0.0148 | Conforms |   |
| 0128 | 6 | 0.3758 | 1.05 | -1.75 | 1.0502 | -1.7519 | 0.0038 | 0.0019 | 0.0148 | Conforms |   |
| The 0128 sheet (CMM-1, program 4000A rev 2) heads this column “DEV”. Its values are half the calculated diameter for all six holes, so they are radial. The other three sheets (CMM-2, rev 4) agree with the calculation. |   |   |   |   |   |   |   |   |   |   |   |
| 0128 hole 4: effect of the position error |   |   |   |   |   |   |   |   |   |   |   |
| Outboard edge Y, smaller reading |   |   |   | 1.845 |   |   |   |   |   |   |   |
| Edge distance, e |   |   |   | 0.7878 |   |   |   |   |   |   |   |
| e/D (no reduction in Fbru at 2.0 or above) |   |   |   | 2.1008 |   |   |   |   |   |   |   |
| All other CMM characteristics were compared with their limits. The only ones outside are the three with open NCRs: 0131 land at hole 2 (.224), 0132 bore (1.271) and 0128 lug (.772). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: C2 Bearing 0131**

| C2. Flange bearing at hole 2, fitting 0131 (NCR 26-0412 and 26-0414) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Method of SR-4000-12 sections 4.1 to 4.3. Loads are ultimate x 1.15. +Y outboard, +Z up. |   |   |   |   |   |   |   |   |   |   |   |
| Bolt pattern |   |   |   |   |   |   |   |   |   |   |   |
| Hole | Nominal Y | Nominal Z | Actual Y | Actual Z |   | r² nominal | r² actual |   |   |   |   |
| 1 | -1.05 | 1.75 | -1.05 | 1.75 |   | 4.165 | 4.0473 |   |   |   |   |
| 2 | 1.05 | 1.75 | 1.052 | 1.955 |   | 4.165 | 4.7956 |   |   |   |   |
| 3 | -1.05 | 0 | -1.05 | 0 |   | 1.1025 | 1.1044 |   |   |   |   |
| 4 | 1.05 | 0 | 1.05 | 0 |   | 1.1025 | 1.103 |   |   |   |   |
| 5 | -1.05 | -1.75 | -1.05 | -1.75 |   | 4.165 | 4.2865 |   |   |   |   |
| 6 | 1.05 | -1.75 | 1.05 | -1.75 |   | 4.165 | 4.2851 |   |   |   |   |
| Centroid / sum of r² | 0 | 0 | 0.0003 | 0.0342 |   | 18.865 | 19.6217 |   |   |   |   |
| The report gives 18.865 in² for the nominal pattern. Only hole 2 is moved in the actual pattern; the other five are within .003 in of nominal. |   |   |   |   |   |   |   |   |   |   |   |
| Bolt load at hole 2, all load cases |   |   |   |   |   |   |   |   |   |   |   |
| Case | Fy x factor | Fz x factor | Moment, nominal | Y, nominal | Z, nominal | P, nominal | Moment, actual | Y, actual | Z, actual | P, actual | MS bearing, actual |
| LC01 | 483 | -40365 | 2415 | 143.526 | 6593.08 | 6594.65 | 2444.96 | 158.845 | 6596.46 | 6598.37 | 0.2578 |
| LC02 | -483 | 16146 | -2415 | -143.526 | -2556.58 | 2560.61 | -2436.88 | -158.054 | -2560.39 | 2565.26 | 3.0604 |
| LC03A | 2587.5 | -47299.5 | 12937.5 | 768.889 | 7163.17 | 7204.31 | 13041.7 | 845.441 | 7184.25 | 7233.83 | 0.1473 |
| LC03B | -2587.5 | -47299.5 | -12937.5 | -768.889 | 8603.33 | 8637.62 | -13010.1 | -842.354 | 8580.56 | 8621.8 | -0.0374 |
| LC04A | 6141 | -26151 | 30705 | 1824.83 | 2649.5 | 3217.12 | 30923.5 | 2003.7 | 2701.09 | 3363.14 | 1.4677 |
| LC04B | -6141 | -30032.2 | -30705 | -1824.83 | 6714.37 | 6957.93 | -30904.8 | -2001.87 | 6661.78 | 6956.06 | 0.1931 |
| LC05 | -3881.25 | -34224 | -19406.2 | -1153.33 | 6784.13 | 6881.46 | -19527.5 | -1264.73 | 6750.61 | 6868.07 | 0.2084 |
| LC06 | 5002.5 | -33102.8 | 25012.5 | 1486.52 | 4124.96 | 4384.64 | 25194.5 | 1632.62 | 4166.78 | 4475.2 | 0.8545 |
| LC07 | 810.75 | -35517.8 | 4053.75 | 240.919 | 5694 | 5699.09 | 4093.29 | 265.58 | 5700.24 | 5706.42 | 0.4544 |
| LC08 | -5382 | -14536 | -26910 | -1599.29 | 3920.44 | 4234.1 | -27089 | -1754.83 | 3874.56 | 4253.43 | 0.9512 |
| LC09 | 0 | 32292 | 0 | 0 | -5382 | 5382 | -10.764 | -1.0537 | -5381.42 | 5381.42 | 0.9355 |
| Worst case |   |   |   |   |   | 8637.62 |   |   |   | 8621.8 | -0.0374 |
| The report gives 8,638 lb for hole 2, case LC03B. Cases with upward load on the fitting use the upper edge distance. Downward cases use the full-edge value. |   |   |   |   |   |   |   |   |   |   |   |
| Bearing strength and margin |   |   |   |   |   |   |   |   |   |   |   |
| Upper edge Z at Y +1.05 (CMM) | 2.53 |   |   |   |   |   |   |   |   |   |   |
| Land thickness at hole 2 (CMM) | 0.224 |   |   |   |   |   |   |   |   |   |   |
| Condition | e, in | e/D | Fbru, ksi | Pbru, lb | Load, lb | t, in | MS |   |   |   |   |
| Nominal (report: +0.29) | 0.8 | 2.1333 | 124 | 11160 | 8637.62 | 0.24 | 0.292 |   |   |   |   |
| NCR 26-0414 alone: thin land | 0.8 | 2.1333 | 124 | 10416 | 8637.62 | 0.224 | 0.2059 |   |   |   |   |
| NCR 26-0412 as proposed: e .595, t .240 | 0.595 | 1.5867 | 101.68 | 9151.2 | 8637.62 | 0.24 | 0.0595 |   |   |   |   |
| NCR 26-0412 alone, measured edge | 0.575 | 1.5333 | 98.8 | 8892 | 8621.8 | 0.24 | 0.0313 |   |   |   |   |
| Both together, as built | 0.575 | 1.5333 | 98.8 | 8299.2 | 8621.8 | 0.224 | -0.0374 |   |   |   |   |
| Result: -0.04 as built. Each nonconformance alone leaves a positive margin. Both are at the same hole, so they must be judged together. Using the nominal load of 8,638 lb gives the same rounded margin. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: C3 Lug**

| C3. Lug strength: 0132 (NCR 26-0413) and 0128 (NCR 26-0421) |   |   |   |   |   |
|---|---|---|---|---|---|
| Method of SR-4000-12 section 5.1. D is the bore in the aluminum. |   |   |   |   |   |
| Quantity | FWD nominal | 0132 reamed for oversize bushing | AFT nominal | 0128 as measured | Note |
| Lug thickness t, in | 0.9 | 0.9 | 0.8 | 0.772 | 0132 measures .905; nominal used |
| Bore D, in | 1.25 | 1.3125 | 1.25 | 1.25 |   |
| R/D | 1 | 0.9524 | 1 | 1 |   |
| W/D | 2 | 1.9048 | 2 | 2 |   |
| Kbr | 0.87 | 0.8224 | 0.87 | 0.87 | Proposal used 0.82 |
| Ktr | 0.64 | 0.6067 | 0.64 | 0.64 |   |
| Kt | 0.95 | 0.9571 | 0.95 | 0.95 | Proposal used 0.96 |
| Pbru, lb | 59703.8 | 59257.7 | 53070 | 51212.6 | Report: 59,704 and 53,070 |
| Ptu, lb | 65193.8 | 62399.7 | 57950 | 55921.8 | Report: 65,194 and 57,950 |
| Ptru, lb | 41040 | 40847.6 | 36480 | 35203.2 | Report: 41,040 and 36,480 |
| Axial load, LC03, lb | 47299.5 | 47299.5 | 31533 | 31533 |   |
| Transverse load, LC03, lb | 2587.5 | 2587.5 | 1725 | 1725 |   |
| Ra | 0.7922 | 0.7982 | 0.5942 | 0.6157 |   |
| Rtr | 0.063 | 0.0633 | 0.0473 | 0.049 |   |
| MS combined | 0.2487 | 0.2394 | 0.6649 | 0.6066 | Report: +0.25 and +0.66 |
| LC03 governs the aft and forward lugs in the report. Reduced thickness scales every case equally, so it still governs for 0128. The oversize bore lowers Kbr but raises bearing area, so static strength barely changes. |   |   |   |   |   |
| Supporting estimate: steady hoop stress from the bushing, short transverse grain |   |   |   |   |   |
| Quantity | Standard bushing | Oversize bushing |   |   | Note |
| Bore D, in | 1.25 | 1.3125 |   |   |   |
| Bushing ID, in | 1.0005 | 1.0005 |   |   |   |
| Diametral interference, in (maximum) | 0.003 | 0.003 |   |   | Drawing note 7 |
| Aluminum E, ksi / ν | 10300 | 10300 |   |   | ν = 0.33. Typical value |
| Bushing E, ksi / ν | 29000 | 29000 |   |   | ν = 0.30. Steel bushing ASSUMED; material is not in the folder |
| Contact pressure, ksi | 7.0395 | 7.0807 |   |   | Thick-cylinder solution |
| Hoop stress at bore, ksi | 11.7324 | 12.4691 |   |   | Present at all times, before any flight load |
| About 12 ksi is small for properly aged T7351, whose published short transverse stress corrosion threshold is about 43 ksi. It is above the level of about 7 ksi usually quoted for T651. Heat 622K1 lies somewhere between, which is why its temper matters at this bore. This estimate supports the … |   |   |   |   |   |

**Sheet: C4 Fatigue**

| C4. Fatigue life |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SR-4000-12 section 8.2: f = fa(t₀/t) + fb(t₀/t)²; S = Kt f; log₁₀N = 11.812 - 5 log₁₀S; safe life = N / 5. |   |   |   |   |   |   |   |   |   |   |   |
| Location and condition | Loc. | t₀, in | fa, ksi | fb, ksi | Kt | t, in | S, ksi | N mean | Safe life | Result | Remark |
| FWD upper hole row, nominal | F1 | 0.24 | 13.2 | 0 | 1.6 | 0.24 | 21.12 | 154358 | 30871.7 | Meets | Report: 30,900 |
| FWD fillet, nominal | F2 | 0.48 | 6.1 | 3 | 2.1 | 0.48 | 19.11 | 254505 | 50901 | Meets | Report: 50,900 |
| AFT fillet, nominal | F3 | 0.3 | 7.6 | 3.2 | 2.1 | 0.3 | 22.68 | 108090 | 21618 | Meets | Report: 21,600 |
| AFT lug bore, nominal | F4 | 0.8 | 6.7 | 0 | 3.3 | 0.8 | 22.11 | 122760 | 24552 | Meets | Report: 24,600 |
| 0131 land at .224 (NCR 26-0414) | F1 | 0.24 | 13.2 | 0 | 1.6 | 0.224 | 22.6286 | 109324 | 21864.7 | Meets | Acceptable by itself |
| 0127 blend, proposed basis t = .270 | F3 | 0.3 | 7.6 | 3.2 | 2.1 | 0.27 | 26.0296 | 54282.5 | 10856.5 | BELOW 15,000 | .030 taken from nominal .300 |
| 0127 blend .030 from measured .293 | F3 | 0.3 | 7.6 | 3.2 | 2.1 | 0.263 | 26.9491 | 45632.8 | 9126.55 | BELOW 15,000 | Governs NCR 26-0416 |
| 0127 gouge depth only, .022 from .293 | F3 | 0.3 | 7.6 | 3.2 | 2.1 | 0.271 | 25.9031 | 55621.5 | 11124.3 | BELOW 15,000 | Best case; the sharp root needs more |
| 0128 lug at .772 (NCR 26-0421) | F4 | 0.8 | 6.7 | 0 | 3.3 | 0.772 | 22.9119 | 102729 | 20545.8 | Meets | Governs NCR 26-0421 |
| 0128 fillet at measured .298 | F3 | 0.3 | 7.6 | 3.2 | 2.1 | 0.298 | 22.8776 | 103501 | 20700.3 | Meets | No interaction with the lug cut |
| Minimum thickness at F3 for 15,000 cycles |   |   |   |   |   |   |   |   |   |   |   |
| Allowable local stress S, ksi |   |   |   |   |   | 24.3999 |   |   |   |   |   |
| Minimum thickness, in |   |   |   |   |   | 0.2836 |   |   |   |   |   |
| Blend depth available from .293, in |   |   |   |   |   | 0.0094 |   |   |   |   |   |
| Less than half of the .022 gouge can be blended out before the life falls below 15,000 cycles. |   |   |   |   |   |   |   |   |   |   |   |
| Static check at F3 after the proposed blend (report: fa 28.4, fb 12.0 ksi at .300; MS +0.51) |   |   |   |   |   |   |   |   |   |   |   |
| Condition |   |   | fa, ksi | fb, ksi |   | t, in | Total, ksi | MS |   |   |   |
| Nominal |   |   | 28.4 | 12 |   | 0.3 | 40.4 | 0.5099 |   |   |   |
| Proposed basis |   |   | 31.5556 | 14.8148 |   | 0.27 | 46.3704 | 0.3155 |   |   |   |
| From measured .293 |   |   | 32.3954 | 15.6139 |   | 0.263 | 48.0094 | 0.2706 |   |   |   |
| Estimate only: forward lug bore, which Table 8-1 does not list (finding F-07) |   |   |   |   |   |   |   |   |   |   |   |
| Scaling from F4 (aft lug bore) | Load ratio |   | fa, ksi |   | Kt | t, in | S, ksi | N mean | Safe life | Result | Remark |
| By pin load, FWD / AFT | 1.5 |   | 8.9333 |   | 3.3 | 0.9 | 29.48 | 29131.5 | 5826.3 | BELOW 15,000 | Table 3-1 ratio; same in all vertical cases |
| By load implied in F2 and F3 | 1.2842 |   | 7.6482 |   | 3.3 | 0.9 | 25.239 | 63334.1 | 12666.8 | BELOW 15,000 | fa x t at the fillet, forward over aft |
| These two rows are not a substitute for analysis. They show why the missing check is needed before N473CV is delivered. |   |   |   |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: C5 Link and strap, C6 Temper, C7 Pins)

## SS07\_MRB\_Memorandum.docx

[Open the file](output/SS07_MRB_Memorandum.docx) · Word document, 42 KB

**COSUMNES AERIAL SYSTEMS, INC.**

**Memorandum to the Material Review Board**

To: Janet Tran, Director of Quality and MRB Chair

From: MRB engineering member (name and signature): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Copy: Richard Williams, Cascade-Sierra Interagency Fire Authority, after the Board has met

Date: June 16, 2026

Subject: **RDS-3000 Shipset 07, aircraft N473CV: release recommendation**

#### 1. Recommendation

**Do not release Shipset 07 as inspected.** Release it with the parts in Table 1 once their conditions are met. Three of the four fittings, all four tank pins and the beam strap must be replaced. One fitting and one link can be used with the written concurrence of the Authority.

**Two delivered aircraft are affected.** N471CV has two tank pins, and N472CV two aft fittings, with the same process and material defects found in Shipset 07. No crack or failure has been reported. I recommend that neither aircraft fly until the actions in section 4 are complete. Written notice to the Authority is due today.

**July 1 is a target, not a commitment.** The forward right fitting must be machined from the only conforming blank in stock. The work takes 10 working days and finishes on July 1 only if it is released by 07:00 tomorrow, June 17. There is no float and no second blank. The date also depends on sound dimensional records for 0119 and 0129, and on Authority concurrence for 0128 and 0094 by June 24. If tomorrow’s release is missed, the next slot delivers on July 17. If the part is scrapped, recovery depends on new plate (mill date August 7) or reprocessed plate.

**Table 1. Recommended kit**

| **Position**          | **Inspected part** | **Install**                    | **Condition**                                                            |
|-----------------------|--------------------|--------------------------------|--------------------------------------------------------------------------|
| Forward left fitting  | 0131               | **0119** (spare)               | Dimensional record rechecked today                                       |
| Forward right fitting | 0132               | **New part, plate heat 617B3** | Release by 07:00 June 17. Do not use spare 0135                          |
| Aft left fitting      | 0127               | **0129** (Shipset 08 kit)      | Dimensional record rechecked today                                       |
| Aft right fitting     | 0128               | **0128**                       | Authority concurrence by June 24. Otherwise 0130 (Shipset 08 kit)        |
| Tank pins             | 0221 to 0224       | **0209, 0210, 0211, 0212**     | Lot P-26-031 only. Do not use 0229 or 0230                               |
| Tank links            | 0094 to 0097       | **0094 to 0097**               | 0094 needs Authority concurrence by June 24. No spare link until July 17 |
| Beam shear strap      | 0071               | **0074** (spare)               | All 22 countersinks measured first                                       |

#### 2. Disposition of the ten nonconformance reports

Eight differ from the proposed disposition. On 26-0421 I agree with the disposition but not its basis, and on 26-0419 I agree with both. MS is margin of safety, which must not be negative.

[TABLE]

\* Requires written concurrence of the Authority before installation (Exhibit C, C.7.2).

#### 3. Findings not covered by an open report

- **Tank pin lot P-26-044 (0221 to 0232).** All 12 pins share the late bake. Pins 0231 and 0232 were fitted to N471CV on June 10.

- **Plate heat 622K1.** Conductivity (38.3 to 38.8 %IACS) and yield strength (13.9 ksi above minimum; the limit in this range is below 12.0) show that the plate was not fully aged. Its resistance to stress corrosion is therefore not assured. Fittings 0123 and 0124 are on N472CV. Fittings 0132, 0135 and 0136 and the plate remnant are in our plant.

- **Fitting 0128, hole 4.** The measuring program reported a radius where a diameter is required. True position is Ø.0190 against Ø.0147 allowed. The effect on strength is negligible, and I recommend use as is with concurrence. Other parts measured with that program must be rechecked.

- **Aft left fittings are short.** Only one conforming part, 0129, is available, and N472CV may also need one. This memorandum assigns it to N473CV for planning. If the Authority prefers to return N472CV to service first, N473CV will miss July 1. The Authority should be asked today.

- **Forward lug fatigue.** The stress report extract shows no fatigue life for the forward lug bore. A scaled estimate falls below 15,000 cycles (5,800 to 12,700). The highest-time aircraft has 1,012. This is an estimate, not a finding of noncompliance. The analysis must be produced before N473CV is delivered.

- **Other fleet questions.** Two aft pins were removed worn from N471CV at about 212 cycles. The forward fittings on the first four aircraft predate a drawing change made for revised loads. Both need an engineering answer.

#### 4. What the Authority and the FAA must be told

- **Authority, notice of delivered items (C.7.3): by close of business today.** N471CV: no further flight until pins 0231 and 0232 are replaced with 0207 and 0208, from the sound lot and already held at Redding. N472CV: no further flight until a disposition of fittings 0123 and 0124 is agreed with the Authority and the FAA. Keep both tanks empty meanwhile.

- **Authority, request for concurrence (C.7.2): send today.** Fitting 0128 (lug thickness, hole 4, finish) and link 0094 (barrel diameter). Neither carries a life limit, added inspection or change in interchangeability. A fatigue statement for the link will be attached, because the report extract has none. Five business days run to June 24.

- **FAA:** report both delivered-item defects under 14 CFR 21.3 within 24 hours of the Board’s determination, and no later than 14:00 on June 17. Approval of the departures on 0128 and 0094, and of any corrective action on N472CV, must follow the approved design-data route.

#### 5. Actions for the Board to direct

| **Action**                                                                                                    | **Owner**                                                 | **Due**                          |
|---------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|----------------------------------|
| Send the C.7.3 notice and C.7.2 requests; telephone the Authority first                                       | Janet Tran; Dmitri Meyer prepares the requests            | June 16, close of business       |
| Quarantine lot P-26-044 and all heat 622K1 parts and plate; cancel replating of the pins                      | Winona Peters; Jennifer Lucas                             | June 16, close of business       |
| Recheck dimensional records of 0119, 0129 and 0130; open NCRs for the pin lot, the plate heat and 0128 hole 4 | O. Campbell                                               | June 16, 17:00                   |
| Confirm the material and plating limits in section 6; report to the FAA                                       | Janet Tran                                                | Before signature; June 17, 14:00 |
| Check the conductivity of the 617B3 blank and release it as the forward right fitting                         | Darnell Simmons                                           | June 17, 07:00                   |
| Arrange the pin change on N471CV, preserve the removed pins and replenish the Authority’s two spares          | Darnell Simmons, with the Authority                       | Before next flight               |
| Propose the N472CV plan, including a source for an aft left fitting. Hold 0127 until this is settled          | Dmitri Meyer                                              | June 18; decision June 24        |
| Measure the worn pins 0199 and 0200 and report the cause                                                      | Dmitri Meyer                                              | June 24                          |
| Provide the forward lug fatigue analysis; confirm the first four aircraft for the revised loads               | Engineering cover for M. Wells, to be named by Janet Tran | June 24                          |
| Review earlier pin lots, plate heats and parts measured with the old program                                  | Reviewer named by Janet Tran                              | June 24                          |
| Assemble the kit from Table 1 and measure strap 0074                                                          | Winona Peters; K. Alvarez                                 | June 18                          |
| Touch up 0128; burn-check and refinish 0094; audit the kit by serial number                                   | Jennifer Lucas; O. Campbell                               | June 29; July 1                  |
| Correct the plate acceptance, plating-to-bake and measuring-program controls                                  | Janet Tran                                                | June 30                          |

#### 6. Limits of this review

The plate and plating specifications were not in the review folder. The 12.0 ksi yield limit and the 4-hour bake limit come from working knowledge and must be confirmed against the controlled copies before signature. Dimensional records for the replacement fittings were not supplied. Calculations are in the accompanying workbook, SS07_MRB_Evaluation.xlsx.
