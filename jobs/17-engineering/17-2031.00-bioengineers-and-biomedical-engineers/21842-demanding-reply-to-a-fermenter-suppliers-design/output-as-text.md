# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Internal\_note\_F-301\_commitments.docx

[Open the file](output/Internal_note_F-301_commitments.docx) · Word document, 39 KB

**INTERNAL NOTE: not for Lindahl**

To: Yolanda Hayes, for Bonnie Washington. From: Bioprocess Engineering. July 21, 2026. ENG-26-0583, F-301 reply to Lindahl

**Signing costs us a net \$5,250 and one week. It releases plate and shell only. Bonnie needs to issue the change order by Friday, July 24,** because Lindahl's option dates assume a decision by then. We hold everything from the bottom head onward until the design is corrected.

#### What you are committing us to

- **Shell design fixed:** RP‑1 and RP‑2 (plate, top head blank, shell with dimple jacket). This rules out the half-pipe jacket, and the completed shell triggers Lindahl's 30% payment (\$205,350).

- **Utilities to F-301 at any hour:** 280 scfm air, 130 gpm glycol at up to 50 °F, 58 gpm CIP, the last MCC-4 bucket (100 A) and a 120 V, 20 A circuit. At the worst hour no air is left over, so any new air user in Building 3 would take it from F-301.

- **Requirement changes:** head pressure up to 20 psig at peak (URS 5.5); electropolish waived (URS 8.4). Both, with the new air and glycol figures, need a URS rev 3.

- **Our review dates:** codes back by August 5 and August 12. Missing them gives Lindahl a delay claim.

#### Cost and schedule

| **Item**                               | **Amount**        | **Account**   | **Time** | **Ground**                                                                   |
|----------------------------------------|-------------------|---------------|----------|------------------------------------------------------------------------------|
| B‑2 bottom head jacket                 | +\$11,900         | Ours          | +1 week  | Our glycol figure changed from 40 to 50 °F; the shell jacket passed at 40 °F |
| E‑1 head pressure and seal re-ranging  | +\$1,150          | Ours          | none     | Our air figure changed from 350 to 280 scfm                                  |
| F‑1 electropolish deleted              | -\$7,800          | Ours (credit) | none     | "Should" requirement, waived                                                 |
| Net change order                       | +\$5,250          | Ours          | +1 week  | PO becomes \$689,750; contingency \$38,000 falls to \$32,750                 |
| A‑2 60 hp drive; D‑1 second spray ball | \$18,500; \$2,300 | Lindahl       | none     | Needed to meet the URS on the original data (PO art. 3)                      |

The net is under Thomas Maldonado's \$10,000 line only because of the electropolish credit; additions alone are \$13,050. If Lindahl won A‑2 and D‑1, the net would be \$26,050: inside contingency, but he would need to see it.

**Dates:** ship Friday, December 11; arrive December 12 or 13; riggers Monday, December 14. The only float is that weekend, and the next slot is February 22. Late-delivery damages (\$3,422.50 per full week) would not cover a miss. Bonnie should write "at Rockford by the morning of December 14" into the change order. The letter does not mention the February slot, our contingency or the other bid.

#### Decisions you may be asked to defend

- **60 hp is Lindahl's cost.** On the original data, 40 hp gives 107 mmol/L/h and 60 hp gives 126, against 120. Their best counter is to take gas velocity at standard conditions, which lifts 40 hp to about 124. That is physically wrong at vessel pressure, and their quoted size does not limit their duty (art. 3).

- **The oxygen margin is thin:** 120.4 against 120. F-102 data after antifoam run 3% above the design curve, so I expect about 123. Nothing larger fits: 75 hp needs 120 A, and would ship January 1. The contract still puts the 120 on Lindahl.

- **Bottom head jacket, not the other two.** Half-pipe and cooling baffles would ship December 25 and 18, too late for the riggers. Baffles also trap spores, which Laura wants to avoid.

- **20 psig, above the old 15 limit.** Laura accepts this up to 0.15 bar exhaust CO2. We calculate 0.148 at 20 psig, so the usable window is 19.8 to 20.5 psig.

- **Electropolish waived.** The 25 µin Ra limit, flush welds and passivation stay. F-102 shows no pitting in this medium, but I do not know whether F-102 is electropolished.

- **Chloride given as 900 mg/L.** The medium calculates to about 816. Lindahl gets no recipe, organism or batch data.

#### Still open

- **Laura, by July 31: check the CO2 limit.** The batch summary lists an F-102 batch started May 5 at 0.112 bar (F102-26-031). The run data for F-102 on that date gives 0.058 (F102-26-041). If the summary reads high, the true limit is lower and 20 psig may not be safe for sporulation. Settle this before we release the drive (RP‑5).

- **Relief sizing.** Our header reaches 100 psig, not the 80 in the URS. The 3 in disc may be about 5% short. Any cost is not yet priced and could be ours.

- **Vernon:** confirm the 120 V circuit. Cooling after sterilization in 4 hours needs about 77 tons on average, but only 67 are spare on the hottest afternoons, so plan it for nights in summer.

## Letter\_Lindahl\_F-301\_reply\_TQ-003.docx

[Open the file](output/Letter_Lindahl_F-301_reply_TQ-003.docx) · Word document, 42 KB

**KISHWAUKEE MICROBIALS, INC.**

3350 Falcon Road, Rockford, IL 61109

July 21, 2026

Patrick Howard, Project Manager  
Lindahl Process Vessels, Inc.  
1140 Menomonie Street  
Eau Claire, WI 54703

**Fermenter F-301, Purchase Order KM-26-04417, your job 2614  
Reply to transmittal LPV-2614-TQ-003 of July 13, 2026**

Dear Mr. Howard,

Thank you for the design package. You may start on release packages RP‑1 and RP‑2 now, which holds your July 27 shop booking. RP‑3 to RP‑7 are not released, because the design must change first. The main changes are a 60 hp right-angle drive in place of 40 hp, a cooling jacket on the bottom head, operation at 20 psig head pressure, and a rupture disc at no more than 45 psig.

This letter and the completed register are our full reply to your sixteen queries. CAL-01, DS-01 and GA-01 rev A are each returned at code C. Our calculations are on sheets C1 to C7 of the register, with working formulas.

#### 1. The design we require

| **Item**                   | **You submitted**           | **We require**                                                                                       | **TQ** |
|----------------------------|-----------------------------|------------------------------------------------------------------------------------------------------|--------|
| Sterile air                | 350 scfm                    | 280 scfm maximum                                                                                     | 14     |
| Glycol                     | 130 gpm at 40 °F            | 130 gpm at 50 °F                                                                                     | 14     |
| Agitator drive             | 40 hp in-line               | Option A‑2: 60 hp right-angle, 33 in impellers, 31.0 kW gassed at the shaft; overall height 6,985 mm | 1      |
| Head pressure              | 2 to 15 psig                | Option E‑1: range 2 to 25 psig; 20 psig at peak demand                                               | 4      |
| Cooling                    | Dimple jacket on shell      | Option B‑2: dimple jacket on shell and bottom head                                                   | 3      |
| Rupture disc               | Marked 50 psig              | 45 psig maximum at any temperature from 37 to 125 °C                                                 | 4      |
| Seal barrier               | 25 psig, alarm only         | 40 psig; agitator stops at 30 psig falling                                                           | 5      |
| CIP spray                  | One SB-40 at N7             | Option D‑1: two SB-28, at N4 and N8; exhaust moves to N7                                             | 6      |
| Product-contact elastomers | FKM type A                  | EPDM                                                                                                 | 8      |
| Surface finish             | 25 µin Ra, no electropolish | Accepted, with credit F‑1                                                                            | 9      |
| Controller                 | Siemens S7-1500             | Allen-Bradley CompactLogix, EtherNet/IP                                                              | 13     |
| Electrical feed            | To be confirmed             | One 480 V feed, 100 A; VFD rated input 80 A maximum                                                  | 11     |

#### 2. Site utilities

The air and glycol values in URS section 4 are out of date. We have replaced them with the worst hours in our log for June 15 to July 12, 2026. Peak demand can fall at any hour, so please do not design to averages. The higher airflow you suggest is not available. We accept the effect of this revision on price and date under PO article 4. It is limited to options B‑2 and E‑1.

#### 3. Oxygen transfer and the drive

We do not accept the 187 mmol/L/h in CAL-01. Three corrections bring the 40 hp drive to 107 on your own basis of 350 scfm and 15 psig, against the 120 required:

- **Coalescence.** CAL-01 uses a correlation for salt solutions that do not coalesce. Antifoam is dosed in every batch (URS 5.6) and makes the broth coalesce. The F-102 hour-6 reading you used as a check was taken before any antifoam was dosed.

- **Gas velocity.** It must be taken at 37 °C and vessel pressure, not at standard conditions.

- **Driving force.** URS 5.3 requires the log-mean of inlet and exhaust. CAL-01 neglects oxygen depletion.

On that same basis 60 hp gives 126. The larger drive was therefore needed to meet the order as placed, and option A‑2 is within the purchase order price under article 3. At the revised airflow, 60 hp meets 120 mmol/L/h only at a head pressure of 19.8 psig or more, and our process limit on exhaust carbon dioxide (0.15 bar) is reached at 20.5 psig. The design point is therefore 20 psig. Option A‑1 is too tall for URS 3.2. Option A‑3 exceeds our electrical feed and would ship too late.

**Acceptance test.** We do not accept sulfite oxidation. It does not represent broth with antifoam, and passing it would not satisfy URS 5.2. At FAT we require a gassing-out test in water dosed with antifoam, at 280 scfm and 20 psig: kLa of at least 312 1/h, with at least 31.0 kW gassed shaft power. Acceptance of the fermenter rests on the site test with production broth, as article 8 states.

#### 4. Cooling

CAL-01 leaves out the heat from the agitator. The duty is 184 kW: 153 kW from the culture and 31 kW from the shaft. With glycol at 50 °F the shell jacket removes 171 kW, which is not enough. Adding the bottom head jacket raises this to 208 kW, a margin of 13%. Please also add the cool-down calculation for URS 7.3, which is missing.

#### 5. Pressure safety and the shaft seal

The rupture disc may not be marked above the vessel MAWP of 45 psig. The 10% overpressure applies while the disc is relieving; it does not raise the permitted set pressure. Please also recalculate the relief case for a regulator failed open on 100 psig supply, which our air header reaches. By proportion from your figures, the 3 in disc at 45 psig would then be about 5% short (1,980 scfm against 2,083). Resolve this before you fix the size of N2.

The seal barrier must stay well above vessel pressure in operation and in sterilization. At 20 psig head pressure, your 25 psig setting leaves only 5 psi. Loss of barrier pressure must stop the agitator (URS 6.4).

#### 6. Medium information

Recipe, batch sheet and organism are restricted under article 10 and will not be sent. For design, use total chloride of 900 mg/L maximum, pH 6.6 to 7.4, and 123 °C for 45 minutes with medium in the vessel. 316L is confirmed.

#### 7. Price and shipping date

| **Option**                   | **Amount**   | **Account** | **Reason**                                              |
|------------------------------|--------------|-------------|---------------------------------------------------------|
| A‑2, 60 hp right-angle drive | \$18,500     | Lindahl     | Needed to meet URS 5.2 on the original data (article 3) |
| D‑1, second spray ball       | \$2,300      | Lindahl     | Needed to meet URS 9.2 (article 3)                      |
| B‑2, bottom head jacket      | +\$11,900    | Kishwaukee  | Our revised glycol temperature (article 4)              |
| E‑1, pressure re-ranging     | +\$1,150     | Kishwaukee  | Our revised airflow (article 4)                         |
| F‑1, delete electropolish    | -\$7,800     | Kishwaukee  | Credit for waiving URS 8.4 (article 5)                  |
| **Net change to PO price**   | **+\$5,250** |             | **PO price becomes \$689,750**                          |

Option B‑2 adds one week, so the shipping date moves from December 4 to Friday, December 11, 2026. The vessel must be at our Rockford site by the morning of Monday, December 14. Weekend delivery is acceptable.

This letter is not a change order. Price, scope and shipping date change only when Bonnie Washington, our Purchasing Manager, issues a written change order (article 5). Do not start work on B‑2 or E‑1 until you have it. We will not sign your options sheet, and a signature on it would not authorize work or invoicing. The table above and TQ-16 in the register give our selection.

#### 8. What you may build

| **Package**      | **Status**   | **Condition**                                                                                                                                                   |
|------------------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RP‑1             | **Released** | 316L plate and top head blank. Cut no openings.                                                                                                                 |
| RP‑2             | **Released** | Shell to GA-01 rev A dimensions, dimple jacket on shell, nozzles N10 to N16. Arrange the glycol connections so that the bottom head jacket can run in parallel. |
| RP‑3, RP‑4, RP‑5 | Not released | We will release by August 7 if rev B is acceptable. RP‑3 also needs the change order.                                                                           |
| RP‑6, RP‑7       | Not released | We will release by August 14 if your August 7 submittals are acceptable. The E‑1 parts of RP‑6 also need the change order.                                      |

Your transmittal says that queries not answered within ten business days will be taken as accepted. Under article 6, silence is not acceptance, and work ahead of our written release is at your risk. Our review does not relieve Lindahl of responsibility for the design (article 7).

#### 9. What we need from you

| **By**               | **Please send**                                                                                                                                                      |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Friday, July 24      | Written confirmation of: A‑2 and D‑1 within the PO price; the July 27 start on RP‑1 and RP‑2; shipment on December 11.                                               |
| Friday, July 31      | CAL-01, DS-01 and GA-01 rev B, including the relief and cool-down calculations. We will return codes by August 5.                                                    |
| Friday, August 7     | Instrument list and ranges, rupture disc data sheet, EPDM certificates, CompactLogix panel drawings, I/O list, VFD input current. We will return codes by August 12. |
| Friday, September 11 | FAT procedure, including the oxygen transfer and riboflavin tests.                                                                                                   |
| Friday, October 30   | Firm FAT date, so that we can give 15 business days' notice to witness. FAT must be complete by December 4.                                                          |

Detailed answers to all sixteen queries are in the register. Please return it with your close-out column completed when you send rev B.

Sincerely,

Yolanda Hayes  
Director of Engineering  
Kishwaukee Microbials, Inc.

Enclosures: TQ register with calculation sheets C1 to C7 (LPV-2614_TQ_register_KM_reply.xlsx)  
cc: Bonnie Washington, Purchasing Manager

## LPV-2614\_TQ\_register\_KM\_reply.xlsx

[Open the file](output/LPV-2614_TQ_register_KM_reply.xlsx) · Excel workbook, 44 KB

**Sheet: TQ register**

| Lindahl Process Vessels, Inc.   Technical query register   Job 2614, F-301 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Transmittal LPV-2614-TQ-003, July 13, 2026. Buyer completes columns E to I and returns in this format. |   |   |   |   |   |   |   |   |   |
| Codes per PO article 6: A accepted; B accepted as noted; C not accepted, revise and resubmit; D for information. |   |   |   |   |   |   |   |   |   |
| TQ no. | Subject | Reference | Seller's proposal or question | Buyer code | Buyer response | Buyer reference | Price effect (amount, for whose account) | Schedule effect | Seller close-out |
| TQ-01 | Agitator drive and oxygen transfer | CAL-01 s.2; DS-01 s.2 | Supply 40 hp drive | C | 40 hp is not accepted. Supply option A-2: 60 hp right-angle drive, 33 in impellers, 31.0 kW gassed shaft power at 160 rpm.<br>CAL-01 s.2 overstates transfer. (1) It uses the correlation for salt solutions that do not coalesce; antifoam is dosed in every batch (URS 5.6) and makes the broth coalesce. … | URS 3.2, 5.2, 5.3, 5.6, 6.1; PO art. 3; sheet C3 | \$18,500 (A-2): Seller's account. No change to PO price. | None |   |
| TQ-02 | Oxygen transfer acceptance test | URS 5.4 | Sulfite oxidation at FAT, kLa at least 470 1/h | C | Sulfite oxidation is not accepted. It is a non-coalescing salt solution and the catalyzed reaction can enhance uptake, so it does not represent broth with antifoam. Passing it will not satisfy URS 5.2.<br>Required method, in two parts:<br>(a) FAT: water at 37 °C with 0.5 mL/L polypropylene glycol … | URS 5.2 to 5.4, 12.2; PO art. 8; sheet C3 | None. URS 5.4 left the method to be agreed in detailed design. | None |   |
| TQ-03 | Cooling duty | CAL-01 s.3 | Dimple jacket on shell only | C | Shell jacket alone is not accepted. Supply option B-2: dimple jacket on shell and bottom head, in parallel on 130 gpm.<br>CAL-01 s.3 leaves out agitator heat. Duty is 153 kW metabolic plus 31 kW shaft power = 184 kW. Glycol supply is now 50 °F (TQ-14). At 50 °F the shell jacket removes 171 kW, 7% … | URS 3.7, 4.2, 7.1, 7.3; PO art. 4; sheet C4 | +\$11,900 (B-2): Buyer's account. Caused by Buyer's revision of glycol temperature. | +1 week, Buyer's account. Shipping date becomes Dec 11, 2026, by change order. |   |
| TQ-04 | Head pressure loop and rupture disc | CAL-01 s.4; DS-01 s.4 | 2 to 15 psig; disc marked 50 psig | C | (a) Head pressure: revise to option E-1. Control range 2 to 25 psig. Peak set point 20 psig, held between 19.8 and 20.5 psig. Below that, oxygen transfer falls short; above it, exhaust CO2 passes our limit of 0.15 bar.<br>(b) Rupture disc: 50 psig is not accepted. Marked burst pressure must not … | URS 5.5, 11.2, 11.3; ASME VIII-1 overpressure protection rules (set pressure and allowable overpressure); sheets C3, C5 | +\$1,150 (E-1): Buyer's account. Caused by Buyer's revision of airflow. Correct disc setting: Seller's account, no change. Report any price effect of (c) before acting. | None |   |
| TQ-05 | Agitator seal barrier | DS-01 s.2 | Condensate at 25 psig | C | 25 psig is not accepted. Head pressure is now 20 psig, so it leaves only 5 psi at the seal. Set PRV-305 at 40 psig: 20 psi above peak head pressure and above sterilization pressure (17 psig at 123 °C, 19 psig at 125 °C). Condensate is available at 50 psig.<br>PSL-305: set 30 psig falling. It must … | URS 4.3, 6.3, 6.4; sheet C5 | Barrier re-ranging is included in E-1 (see TQ-04). Agitator trip: Seller's account, no change. | None |   |
| TQ-06 | CIP spray device | GA-01 N7 | One SB-40, 40 gpm | C | One spray ball is not accepted. The agitator shaft shadows the far wall, and 40 gpm is only 2.0 gpm per ft of circumference. Supply option D-1: two SB-28, 56 gpm total.<br>Place them opposite each other at N4 (105°) and N8 (285°) and move exhaust gas to N7 (240°). All three are 2 in. N7 and N8 … | URS 4.4, 9.2, 9.3; PO art. 3; sheet C6 | \$2,300 (D-1): Seller's account. No change to PO price. | None |   |
| TQ-07 | Medium composition | DS-01 s.1 | Buyer to send recipe, batch sheet, organism | C | Request declined. Medium recipe, batch sheet and organism are restricted under PO article 10 and will not be sent. 316L is confirmed for product contact (URS 8.1) and is not in question.<br>Limiting values for design:<br>- Total chloride: 900 mg/L maximum<br>- Broth pH: 6.6 to 7.4<br>- Temperature: … | PO art. 10; URS 1.3, 5.1, 5.6, 7.2, 8.1, 9.1 | None | None |   |
| TQ-08 | Elastomers | URS 8.6; DS-01 s.2 | FKM type A in place of EPDM | C | FKM type A is not accepted. Supply EPDM, 21 CFR 177.2600, for all product-contact gaskets, O-rings, diaphragms and seal elastomers.<br>The antifoam is polypropylene glycol (URS 5.6). It does not attack EPDM; mineral oil does, and none is used. FKM type A has poor resistance to hot caustic (2% NaOH … | URS 5.6, 8.6, 9.1, 12.4 | None | None |   |
| TQ-09 | Electropolish | URS 8.4 | Delete, 25 microinch Ra mechanical finish, credit F-1 | B | Accepted. Buyer waives URS 8.4 (a "should" requirement) against credit F-1. All other finish requirements stay: 25 µin Ra maximum on every product-contact surface including shaft and impellers, full-penetration welds ground flush, passivation to ASTM A967, finish map and passivation certificate. | URS 8.2 to 8.5, 12.3; PO art. 5 | -\$7,800 (F-1): credit to Buyer | None |   |
| TQ-10 | General arrangement | GA-01 rev A | Approve for fabrication | C | GA-01 rev A is not approved for fabrication. Rev B must show:<br>1. A-2 right-angle drive, overall height 6,985 mm (limit 7,200). Orient the motor clear of manway N9 and the N2 discharge.<br>2. Jacket on bottom head, with glycol connections and outlet N17.<br>3. Spray devices at N4 and N8, exhaust … | URS 3.2, 3.3, 9.2; TQ-01, 03, 04, 06 | None beyond the options listed above | None if rev B is received by July 31 |   |
| TQ-11 | Electrical feed | DS-01 s.3 | Buyer to confirm feeder size | B | One feed: 480 V, 3-phase, 60 Hz from MCC-4, 100 A breaker, 3 AWG copper, 75 °C terminations. It cannot be enlarged and there is no second 480 V feed.<br>60 hp at 460 V: 77 A x 1.25 = 96 A, which fits. 75 hp: 96 A x 1.25 = 120 A, which does not. The rated input current of the VFD must not exceed 80 … | URS 4.5; NEC 430.22, 430.122, Table 430.250, Table 310.16; sheet C6 | None | None |   |
| TQ-12 | Instrument ranges | DS-01 s.4 | Confirm ranges as listed | B | Change these ranges:<br>- PT-301: -15 to 60 psig (vacuum, sterilization, relief)<br>- PCV-301: controls 2 to 25 psig<br>- AIT-302 DO: 0 to 300% air saturation. At 20 psig, air-saturated broth reads about 253%.<br>- JT-301: 0 to 60 kW (60 hp is 45 kW at the shaft)<br>- PSL-305: set 30 psig falling, … | URS 3.6, 10.2; sheet C5 | None. E-1 covers PCV-301 and the barrier regulator; the rest is Seller's account (URS 10.2). | None |   |
| TQ-13 | Controller platform | URS 10.1 | Siemens S7-1500 | C | Siemens S7-1500 is not accepted. Supply Allen-Bradley CompactLogix with EtherNet/IP, matching the Building 3 system, with commented code and I/O list. | URS 10.1, 10.4; PO art. 3 | None. Seller's account. | None |   |
| TQ-14 | Site utility data | URS s.4 | Confirm 350 scfm; 130 gpm at 40 °F | C | The URS values are not confirmed. Use these for final design:<br>- Sterile air: 280 scfm maximum (was 350)<br>- Glycol: 130 gpm confirmed; supply 50 °F maximum (was 40)<br>- Air header: 80 psig for process design; 100 psig for relief sizing<br>- Clean steam 60 psig and seal condensate 50 psig: … | URS s.4, 5.7; PO art. 4; sheets C1, C2 | Effect of the revision is limited to B-2 and E-1 (TQ-03, TQ-04): Buyer's account. | +1 week through B-2 only |   |
| TQ-15 | Release for fabrication | TQ-003 Att. 2 | Release RP-1 to RP-7 | B | RP-1 and RP-2 are released in writing by our letter of July 21, 2026, subject to the conditions on the Releases sheet. RP-3 to RP-7 are not released. Work on them ahead of written release is at Seller's risk (PO art. 6). | PO art. 6, 7; Releases sheet | None | Holds the July 27 shop booking |   |
| TQ-16 | Options | TQ-003 Att. 1 | Mark options, sign, return | C | We will not sign the options sheet. A signature on it would not be authority to proceed or to invoice (PO art. 5). Our selection:<br>- A-2 and D-1: required to meet the order, in the PO price<br>- B-2, E-1 and F-1: by one change order from Bonnie Washington, Purchasing Manager<br>- Not required: … | PO art. 3, 4, 5; sheet C7 | Net to PO price +\$5,250: B-2 \$11,900 + E-1 \$1,150 - F-1 \$7,800. Seller's account: A-2 and D-1. | +1 week (B-2). Vessel at Rockford by the morning of Dec 14, 2026. |   |

**Sheet: Documents**

| Documents submitted for review |   |   |   |   |
|---|---|---|---|---|
| Document | Title | Rev | Buyer code | Buyer comment |
| LPV-2614-CAL-01 | Process calculations | A | C | Revise and resubmit as rev B by July 31. s.2: coalescing correlation, gas velocity at operating conditions, log-mean driving force; 60 hp, 280 scfm, 20 psig. s.3: add 31 kW agitator heat; glycol 50 °F; bottom head jacket; add URS 7.3 cool-down. s.4: rupture disc at 45 psig maximum; relief at 100 … |
| LPV-2614-DS-01 | Equipment data sheet | A | C | Revise and resubmit as rev B by July 31. Drive A-2; jacket area; head pressure 2 to 25 psig; barrier 40 psig with agitator trip at 30 psig; EPDM; instrument ranges; two SB-28; utilities per TQ-14; VFD input current; limiting values from TQ-07; CompactLogix. Finish of 25 µin Ra mechanical is … |
| LPV-2614-GA-01 | General arrangement | A | C | Not approved for fabrication. Revise and resubmit as rev B by July 31 with the six items in TQ-10. Shell dimensions, shell jacket and N10 to N16 are accepted to allow RP-2. |

**Sheet: Releases**

| Release packages (TQ-003 Attachment 2) |   |   |   |
|---|---|---|---|
| Package | Needed by | Released (Y/N) | Conditions |
| RP-1 | July 24 | Y | Released July 21, 2026. All 316L plate and forming of the top head blank. No openings to be cut. This release is limited to the listed content. |
| RP-2 | July 24 | Y | Released July 21, 2026, to GA-01 rev A shell dimensions, plain baffles and dimple jacket on shell. Arrange the shell jacket and its glycol connections so that the bottom head jacket can run in parallel within 130 gpm. Shell nozzles N10 to N16 as shown. Head seams are not released. |
| RP-3 | August 7 | N | Bottom head needs the B-2 jacket. Release follows acceptance of CAL-01, DS-01 and GA-01 rev B and issue of the change order. Rev B by July 31; our codes by August 5; release by August 7. |
| RP-4 | August 7 | N | Nozzle layout changes (N2, N4, N7, N8) and the A-2 mounting pad must be shown on GA-01 rev B. Same dates as RP-3. |
| RP-5 | August 7 | N | Must be for A-2: 60 hp right-angle drive and 33 in impellers, with EPDM seal elastomers and 40 psig barrier. Release follows your written confirmation of A-2 and acceptance of rev B. Same dates as RP-3. |
| RP-6 | August 14 | N | Needs the revised instrument list, the PSE-301 data sheet and relief calculation, EPDM certificates and, for E-1, the change order. Submit by August 7; our codes by August 12; release by August 14. |
| RP-7 | August 14 | N | Needs CompactLogix panel drawings, I/O list and VFD data (rated input 80 A or less). Submit by August 7; our codes by August 12; release by August 14. |

**Sheet: C1 Basis**

| C1  Design basis: geometry, constants and utilities |   |   |   |   |
|---|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |   |
| Vessel and process |   |   |   |   |
| Item | Value |   | Unit | Source |
| Inside diameter | 1.9812 |   | m | GA-01, 78 in |
| Cross-section | 3.0828 |   | m2 | formula |
| Working volume | 10 |   | m3 | URS 3.1 |
| Liquid height above bottom tangent line | 2.9136 |   | m | 2:1 elliptical head; agrees with CAL-01 (2.914) |
| Liquid height above lowest point | 3.4089 |   | m | agrees with CAL-01 (3.409) |
| Required OTR | 120 |   | mmol/L/h | URS 5.2 |
| Oxygen solubility, 37 °C, 1 atm air | 0.21 |   | mmol/L | CAL-01 s.1 |
| DO, fraction of air saturation (37 °C, 1 atm air) | 0.3 |   | - | URS 5.2 |
| CO2 evolved per O2 consumed | 1.02 |   | mol/mol | Buyer design value |
| Exhaust CO2 partial pressure limit | 0.15 |   | bar | Buyer process limit |
| Metabolic heat | 460 |   | kJ/mol O2 | CAL-01 s.3 |
| Oxygen in air | 0.2095 |   | mol/mol |   |
| Molar volume at 68 °F, 1 atm | 0.0241 |   | m3/mol | ideal gas, 293.15 K |
| Operating temperature | 310.15 |   | K | 37 °C |
| Standard temperature | 293.15 |   | K | 68 °F |
| Atmosphere | 14.696 |   | psi |   |
| Static head per m of liquid | 0.0968 |   | atm/m | density 1,000 kg/m3 |
| Kishwaukee sterile air balance |   |   |   |   |
| Item | Value |   | Unit | Source |
| Compressor capacity, 2 running at 310 scfm | 620 |   | scfm | site data |
| Air dryer rated flow | 620 |   | scfm | site data |
| Dryer purge, fraction of rated flow, continuous | 0.15 |   | - | site data |
| Air downstream of dryer | 527 |   | scfm | formula |
| Peak hourly demand of all other users | 247 |   | scfm | worst valid hour in log, sheet C2 |
| Available to F-301 at any hour | 280 |   | scfm | formula |
| Utilities for design |   |   |   |   |
| Item | URS rev 2 | Revised | Unit | Source of revision |
| Sterile air to F-301 | 350 | 280 | scfm | air balance above; rounded down to 10 scfm |
| Head pressure at peak demand | 15 | 20 | psig | sheet C3: the window is 19.8 to 20.5 psig |
| Glycol supply temperature | 40 | 50 | °F | highest hourly value in log, sheet C2 |
| Glycol flow | 130 | 130 | gpm | confirmed by pump test June 9, 2026 |
| Air supply pressure for relief sizing | 80 | 100 | psig | highest hourly header value in log is 100.2 psig |
| CIP flow at F-301 | not stated | 58 | gpm | flow test June 10, 2026 |
| CIP pressure at hose end | not stated | 28 | psig | flow test June 10, 2026 |

**Sheet: C2 Utility log**

| C2  Building 3 utilities: daily highest hourly values, June 15 to July 12, 2026 |   |   |   |   |
|---|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |   |
| Date | Outdoor temperature, °F | Air demand of other users, scfm | Glycol supply at F-301, °F | Hours above 44 °F |
| 2026-06-15 | 74.2 | 237 | 40.7 | 0 |
| 2026-06-16 | 88.9 | 238 | 44.1 | 1 |
| 2026-06-17 | 82.3 | 246 | 40.4 | 0 |
| 2026-06-18 | 82.5 | 239 | 40.6 | 0 |
| 2026-06-19 | 85.9 | 229 | 41.1 | 0 |
| 2026-06-20 | 63.9 | 172 | 40.8 | 0 |
| 2026-06-21 | 82.9 | 159 | 40.5 | 0 |
| 2026-06-22 | 93.9 | 232 | 48.1 | 7 |
| 2026-06-23 | 96.1 | 241 | 50 | 10 |
| 2026-06-24 | 88.9 | 242 | 43.8 | 0 |
| 2026-06-25 | 80.3 | 246 | 40.4 | 0 |
| 2026-06-26 | 87.2 | 234 | 42.2 | 0 |
| 2026-06-27 | 95.9 | 179 | 50 | 9 |
| 2026-06-28 | 85.1 | 156 | 41.1 | 0 |
| 2026-06-29 | 86.3 | 241 | 41 | 0 |
| 2026-06-30 | 86.6 | 243 | 41.8 | 0 |
| 2026-07-01 | 94.2 | 233 | 48.9 | 9 |
| 2026-07-02 | 96.4 | 244 | 50 | 10 |
| 2026-07-03 | 84.4 | 242 | 40.4 | 0 |
| 2026-07-04 | 79.9 | 183 | 40.4 | 0 |
| 2026-07-05 | 87.2 | 176 | 42.1 | 0 |
| 2026-07-06 | 92.5 | 247 | 47.3 | 8 |
| 2026-07-07 | 81.4 | 231 | 40.7 | 0 |
| 2026-07-08 | 84.9 | 230 | 40.3 | 0 |
| 2026-07-09 | 95.3 | 244 | 49.5 | 10 |
| 2026-07-10 | 93.2 | 225 | 47.9 | 9 |
| 2026-07-11 | 83 | 155 | 40.4 | 0 |
| 2026-07-12 | 75.5 | 163 | 40.7 | 0 |
| Highest | 96.4 | 247 | 50 | 10 |
| One air reading is excluded: 412 scfm at 08:00 on June 30, taken during flowmeter calibration. The 671 other hourly readings are valid. |   |   |   |   |
| Glycol is warm when it is hot outside (above about 85 °F) whatever the load. It stays warm for up to 10 hours, longer than the 5 to 7 hour demand peak, so the highest value is used and not an average. |   |   |   |   |

**Sheet: C3 Oxygen transfer**

| C3  Oxygen transfer: drive, airflow and head pressure |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |   |   |   |   |
| Method. kLa = 0.026 (P/V)^0.4 (vs)^0.5 in 1/s, the van't Riet correlation for coalescing liquid, with P/V in W/m3 and vs in m/s at 37 °C and mean liquid pressure. Broth factor 1.00: this is Buyer's design value, supported by Buyer's operating records after antifoam dosing, which are restricted … |   |   |   |   |   |   |   |
| Correlation constants |   |   |   |   |   |   |   |
| Coefficient | 0.026 |   |   |   |   |   |   |
| Exponent on P/V | 0.4 |   |   |   |   |   |   |
| Exponent on vs | 0.5 |   |   |   |   |   |   |
| Broth factor | 1 |   |   |   |   |   |   |
| Cases |   |   |   |   |   |   |   |
|   | 40 hp, URS basis | 60 hp, URS basis | 40 hp, revised basis | 60 hp, revised air, 15 psig | 60 hp, DESIGN POINT | 75 hp, revised air, 15 psig | Note |
| Gassed shaft power, kW | 18.8 | 31 | 18.8 | 31 | 31 | 41.6 | CAL-01 Table 2 |
| Airflow, scfm | 350 | 350 | 280 | 280 | 280 | 280 | sheet C1 |
| Head pressure, psig | 15 | 15 | 20 | 15 | 20 | 15 | sheet C1 |
| P/V, W/m3 | 1880 | 3100 | 1880 | 3100 | 3100 | 4160 |   |
| Airflow at standard conditions, m3/s | 0.1652 | 0.1652 | 0.1321 | 0.1321 | 0.1321 | 0.1321 |   |
| Head pressure, atm absolute | 2.0207 | 2.0207 | 2.3609 | 2.0207 | 2.3609 | 2.0207 |   |
| Mean liquid pressure, atm absolute | 2.1857 | 2.1857 | 2.5259 | 2.1857 | 2.5259 | 2.1857 |   |
| Pressure at lowest point, atm absolute | 2.3507 | 2.3507 | 2.691 | 2.3507 | 2.691 | 2.3507 |   |
| Superficial gas velocity at operating conditions, m/s | 0.0259 | 0.0259 | 0.018 | 0.0207 | 0.018 | 0.0207 | CAL-01 used standard conditions |
| kLa available, 1/h | 307.533 | 375.641 | 255.871 | 335.984 | 312.538 | 377.93 |   |
| Air molar flow, mol/h | 24720.6 | 24720.6 | 19776.5 | 19776.5 | 19776.5 | 19776.5 |   |
| Exhaust O2 at 120 mmol/L/h, mole fraction | 0.1608 | 0.1608 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | oxygen balance |
| Driving force at sparger, mmol/L | 0.4307 | 0.4307 | 0.5021 | 0.4307 | 0.5021 | 0.4307 |   |
| Driving force at exhaust, mmol/L | 0.2627 | 0.2627 | 0.2888 | 0.2381 | 0.2888 | 0.2381 |   |
| Log-mean driving force at 120, mmol/L | 0.3398 | 0.3398 | 0.3856 | 0.3249 | 0.3856 | 0.3249 |   |
| kLa required for 120, 1/h | 353.161 | 353.161 | 311.163 | 369.337 | 311.163 | 369.337 | also the FAT value, rounded up |
| kLa available / required | 0.8708 | 1.0637 | 0.8223 | 0.9097 | 1.0044 | 1.0233 | 1.000 or more meets URS 5.2 |
| OTR iteration 1, mmol/L/h | 104.496 | 127.639 | 98.6766 | 109.163 | 120.53 | 122.792 | repeated substitution: driving force from the line above |
| OTR iteration 2, mmol/L/h | 106.801 | 126.234 | 102.583 | 111.443 | 120.41 | 122.124 |   |
| OTR iteration 3, mmol/L/h | 106.461 | 126.493 | 101.876 | 110.966 | 120.437 | 122.284 |   |
| OTR iteration 4, mmol/L/h | 106.511 | 126.445 | 102.004 | 111.066 | 120.431 | 122.246 |   |
| OTR iteration 5, mmol/L/h | 106.504 | 126.454 | 101.981 | 111.045 | 120.432 | 122.255 |   |
| OTR iteration 6, mmol/L/h | 106.505 | 126.453 | 101.985 | 111.05 | 120.432 | 122.253 |   |
| OTR iteration 7, mmol/L/h | 106.505 | 126.453 | 101.984 | 111.049 | 120.432 | 122.253 |   |
| OTR iteration 8, mmol/L/h | 106.505 | 126.453 | 101.984 | 111.049 | 120.432 | 122.253 |   |
| Predicted OTR at 30% DO, mmol/L/h | 106.505 | 126.453 | 101.984 | 111.049 | 120.432 | 122.253 | required: 120 |
| Exhaust CO2 at 120 mmol/L/h, bar | 0.1013 | 0.1013 | 0.1479 | 0.1266 | 0.1479 | 0.1266 | dry gas basis; limit 0.150 |
| Meets OTR and CO2 limit? | No | Yes | No | No | Yes | Yes | 75 hp also meets it, but does not fit the feeder (C6) or the date (C7) |
| Head pressure window: 60 hp, revised airflow |   |   |   |   |   |   |   |
| Head pressure, psig | Mean pressure, atm | vs, m/s | kLa available, 1/h | kLa required, 1/h | Available / required | Exhaust CO2, bar | Both limits met? |
| 15 | 2.1857 | 0.0207 | 335.984 | 369.337 | 0.9097 | 0.1266 | No |
| 16 | 2.2538 | 0.0201 | 330.873 | 356.017 | 0.9294 | 0.1308 | No |
| 17 | 2.3218 | 0.0195 | 325.988 | 343.628 | 0.9487 | 0.1351 | No |
| 18 | 2.3898 | 0.019 | 321.314 | 332.076 | 0.9676 | 0.1394 | No |
| 19 | 2.4579 | 0.0185 | 316.835 | 321.279 | 0.9862 | 0.1436 | No |
| 19.5 | 2.4919 | 0.0182 | 314.664 | 316.14 | 0.9953 | 0.1457 | No |
| 19.8 | 2.5123 | 0.0181 | 313.384 | 313.135 | 1.0008 | 0.147 | Yes |
| 20 | 2.5259 | 0.018 | 312.538 | 311.163 | 1.0044 | 0.1479 | Yes |
| 20.5 | 2.56 | 0.0177 | 310.454 | 306.342 | 1.0134 | 0.15 | Yes |
| 21 | 2.594 | 0.0175 | 308.412 | 301.668 | 1.0224 | 0.1521 | No |
| 22 | 2.662 | 0.017 | 304.444 | 292.737 | 1.04 | 0.1564 | No |
| 25 | 2.8662 | 0.0158 | 293.402 | 268.866 | 1.0913 | 0.1692 | No |
| From CAL-01 to our figure: 40 hp drive |   |   |   |   |   |   |   |
| Step | P/V, W/m3 | Head, psig | vs, m/s | kLa, 1/h | Driving force, mmol/L | OTR, mmol/L/h | Correction |
| CAL-01 as submitted | 1880 | 15 | 0.0536 | 471.191 | 0.396 | 186.591 | reproduces 187 |
| 1. Coalescing correlation, no broth factor | 1880 | 15 | 0.0536 | 442.025 | 0.396 | 175.041 | URS 5.6: antifoam is dosed in every batch |
| 2. Gas velocity at operating conditions | 1880 | 15 | 0.0259 | 307.533 | 0.396 | 121.782 | gas is compressed at 2.2 atm |
| 3. Log-mean driving force with depletion | 1880 | 15 | 0.0259 | 307.533 | 0.3463 | 106.505 | URS 5.3. Below 120: 40 hp does not meet the order as placed |
| 4. Revised airflow and head pressure | 1880 | 20 | 0.018 | 255.871 | 0.3986 | 101.984 | 280 scfm, 20 psig |
| FAT acceptance value |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: C4 Cooling**

| C4  Cooling: duty and jacket options |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |   |   |   |   |
| Duty |   |   |   |   |   |   |   |
| Metabolic heat, kW | 153.333 |   |   |   |   |   |   |
| Agitator heat: gassed shaft power, 60 hp, kW | 31 |   |   |   |   |   |   |
| Total duty, kW | 184.333 |   |   |   |   |   |   |
| Glycol heat capacity rate |   |   |   |   |   |   |   |
| Flow, L/s | 8.2017 |   |   |   |   |   |   |
| Density, kg/L | 1.035 |   |   |   |   |   |   |
| Specific heat, kJ/kg K | 3.75 |   |   |   |   |   |   |
| Heat capacity rate, kW/K | 31.8329 |   |   |   |   |   |   |
| Options |   |   |   |   |   |   |   |
| Broth is well mixed at 37 °C. UA sums the shell and added areas. Glycol outlet = 37 - (37 - inlet) x exp(-UA/C). Heat removed = C x (outlet - inlet), which is the same as UA x LMTD. |   |   |   |   |   |   |   |
|   | Shell jacket, CAL-01 at 40 °F | Shell jacket at 50 °F | B-1 half-pipe at 50 °F | B-2 shell + bottom head at 50 °F | B-3 cooling baffles at 50 °F | B-2 check with 4.25 m2 head | Shell jacket, duty without agitator heat |
| Glycol inlet, °F | 40 | 50 | 50 | 50 | 50 | 50 | 50 |
| Glycol inlet, °C | 4.4444 | 10 | 10 | 10 | 10 | 10 | 10 |
| Shell area, m2 | 18.1 | 18.1 | 18.1 | 18.1 | 18.1 | 18.1 | 18.1 |
| Shell U, W/m2K | 390 | 390 | 480 | 390 | 390 | 390 | 390 |
| Added area, m2 | 0 | 0 | 0 | 4.5 | 7 | 4.2549 | 0 |
| Added U, W/m2K | 0 | 0 | 0 | 390 | 450 | 390 | 0 |
| UA, kW/K | 7.059 | 7.059 | 8.688 | 8.814 | 10.209 | 8.7184 | 7.059 |
| Glycol outlet, °C | 10.9193 | 15.3699 | 16.4489 | 16.5301 | 17.4078 | 16.4686 | 15.3699 |
| LMTD, K | 29.1986 | 24.2159 | 23.629 | 23.5845 | 23.0985 | 23.6183 | 24.2159 |
| Heat removed, kW | 206.113 | 170.94 | 205.289 | 207.873 | 235.812 | 205.913 | 170.94 |
| Duty, kW | 184.333 | 184.333 | 184.333 | 184.333 | 184.333 | 184.333 | 153.333 |
| Margin on duty | 0.1182 | -0.0727 | 0.1137 | 0.1277 | 0.2793 | 0.1171 | 0.1148 |
| Meets duty? | Yes | No | Yes | Yes | Yes | Yes | Yes |
| The first column shows that the shell jacket would have met the duty, agitator heat included, with the 40 °F glycol in URS rev 2. The need for B-2 comes from the revised glycol temperature, so it is for Buyer's account (PO article 4). The last column shows why agitator heat matters: without it the … |   |   |   |   |   |   |   |
| Indicative cool-down with B-2, 123 to 37 °C (URS 7.3: 4 hours maximum) |   |   |   |   |   |   |   |
| Heat capacity of broth and vessel, MJ/K | 45.375 |   |   |   |   |   |   |
| Effective conductance, kW/K | 7.699 |   |   |   |   |   |   |
| Time with a constant 50 °F supply, h | 2.3436 |   |   |   |   |   |   |
| Glycol heat load at the start, kW | 869.989 |   |   |   |   |   |   |
| Indicative only. The load at the start is several times the process duty, so a constant 50 °F supply cannot be assumed. Seller is to submit the full calculation with heat load against time. |   |   |   |   |   |   |   |

**Sheet: C5 Pressure**

| C5  Pressure: sterilization, seal barrier, relief and instrument ranges |   |   |   |
|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |
| Sterilization and seal barrier |   |   |   |
| Item | Value | Unit | Basis |
| Saturation pressure at 123 °C | 16.8284 | psig | Antoine equation; CAL-01 states 17 |
| Saturation pressure at 125 °C | 18.8253 | psig | URS 7.4 |
| Highest vessel pressure in operation or sterilization | 20 | psig |   |
| Barrier regulator PRV-305, set | 40 | psig | condensate available at 50 psig |
| Barrier margin over highest vessel pressure | 20 | psi | CAL-01/DS-01 setting of 25 psig would give 5 psi |
| Low-pressure switch PSL-305, set falling, stops agitator | 30 | psig | above the top of the control range (25 psig) |
| Margin when the agitator trips | 10 | psi |   |
| Rupture disc PSE-301 |   |   |   |
| Item | Value | Unit | Basis |
| Vessel MAWP | 45 | psig | URS 11.2, GA-01 |
| Highest marked burst pressure | 45 | psig | ASME VIII-1: a single device is set at or below MAWP |
| Submitted marked burst pressure | 50 | psig | DS-01 s.4 |
| Submitted setting above MAWP | 5 | psi | not permitted |
| Highest pressure while relieving | 49.5 | psig | ASME VIII-1: 10% above MAWP |
| Capacity stated in CAL-01 | 2150 | scfm | taken as disc at 50 psig plus 10% |
| Capacity with a 45 psig disc, by proportion | 1980.33 | scfm | critical flow varies with absolute pressure |
| Required flow stated in CAL-01, 80 psig supply | 1720 | scfm | regulator failed open |
| Required flow at 100 psig supply, by proportion | 2083.27 | scfm | critical flow varies with absolute pressure |
| Capacity less required flow, 80 psig supply | 260.335 | scfm | positive: adequate |
| Capacity less required flow, 100 psig supply | -102.933 | scfm | negative: limit the failed-open flow or enlarge the disc |
| Instrument ranges |   |   |   |
| Item | Value | Unit | Basis |
| DO reading of air-saturated broth at mean liquid pressure, 20 psig head | 252.593 | % air sat. | AIT-302 range: 0 to 300% |
| 60 hp motor at full load, shaft | 44.742 | kW | JT-301 range: 0 to 60 kW |
| Highest pressure PT-301 must read: relieving | 49.5 | psig | PT-301 range: -15 to 60 psig |

**Sheet: C6 Electrical and CIP**

| C6  Electrical feed and CIP supply |   |   |   |   |
|---|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |   |
| Agitator feeder |   |   |   |   |
| Item | 40 hp | 60 hp | 75 hp | Basis |
| Full-load current at 460 V, A | 52 | 77 | 96 | NEC Table 430.250 |
| Conductor current required at 125%, A | 65 | 96.25 | 120 | NEC 430.22 |
| Feeder ampacity, 3 AWG copper, 75 °C, A | 100 | 100 | 100 | NEC Table 310.16; breaker is also 100 A |
| Fits the feeder? | Yes | Yes | No | The spare position cannot be enlarged |
| Highest VFD rated input current, A |   | 80 |   | NEC 430.122(A): 125% of rated input current |
| CIP spray devices |   |   |   |   |
| Item | One SB-40 | Two SB-28 |   | Basis |
| Flow at 25 psig, gpm | 40 | 56 |   | TQ-003 Attachment 1 |
| Vessel circumference, ft | 20.4204 | 20.4204 |   | 78 in inside diameter |
| Flow per ft of circumference, gpm/ft | 1.9588 | 2.7424 |   | common design rule for vertical vessels: 2.5 to 3 |
| Skid flow left over, gpm | 18 | 2 |   | skid gives 58 gpm at its limit |
| Pressure left for piping and lift, psi | 3 | 3 |   | 28 psig at hose end less 25 psig at device. 3 psi is equal to 2.1 m of lift, so Seller must check this |

**Sheet: C7 Options and dates**

| C7  Options: selection, account and dates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = input; black = formula; yellow = figure to design to. Reply to LPV-2614-TQ-003, July 21, 2026. |   |   |   |   |   |   |   |
| Dates |   |   |   |   |   |   |   |
| PO shipping date | 2026-12-04 |   |   |   |   |   |   |
| Latest date at Rockford (morning) | 2026-12-14 |   |   |   |   |   |   |
| Transit, days | 1 |   |   |   |   |   |   |
| Options offered in TQ-003 Attachment 1 |   |   |   |   |   |   |   |
| Option | Price, \$ | Schedule, weeks | Ships | On site by the latest date? | Height, mm | Selected (1 = yes) | Reason |
| A-1 60 hp in-line | 14600 | 0 | 2026-12-04 | Yes | 7430 | 0 | Height exceeds 7,200 mm (URS 3.2) |
| A-2 60 hp right-angle | 18500 | 0 | 2026-12-04 | Yes | 6985 | 1 | Needed to meet URS 5.2 on the original basis |
| A-3 75 hp right-angle | 27900 | 4 | 2027-01-01 | No | 7060 | 0 | Exceeds the feeder; too late |
| B-1 Half-pipe shell jacket | 27400 | 3 | 2026-12-25 | No |   | 0 | Too late |
| B-2 Dimple jacket on bottom head | 11900 | 1 | 2026-12-11 | Yes |   | 1 | Needed because of revised glycol temperature |
| B-3 Internal cooling baffles | 16500 | 2 | 2026-12-18 | No |   | 0 | Too late; adds internals (URS 3.7) |
| C-1 Oxygen enrichment | 46200 | 5 | 2027-01-08 | No |   | 0 | Too late; no liquid oxygen on site |
| D-1 Second spray ball | 2300 | 0 | 2026-12-04 | Yes |   | 1 | Needed to meet URS 9.2 |
| E-1 Re-range head pressure and barrier | 1150 | 0 | 2026-12-04 | Yes |   | 1 | Needed because of revised airflow |
| F-1 Delete electropolish | -7800 | 0 | 2026-12-04 | Yes |   | 1 | "Should" requirement waived (URS 8.4) |
| Account |   |   |   |   |   |   |   |
| Selected option | Price, \$ | Buyer's account, \$ | Seller's account, \$ |   |   |   | Ground |
| A-2 | 18500 | 0 | 18500 |   |   |   | PO art. 3: 40 hp fails and 60 hp passes on the original URS data (C3) |
| B-2 | 11900 | 11900 | 0 |   |   |   | PO art. 4: shell jacket passes at 40 °F and fails at 50 °F (C4) |
| D-1 | 2300 | 0 | 2300 |   |   |   | PO art. 3: URS 9.2 is a "shall" requirement |
| E-1 | 1150 | 1150 | 0 |   |   |   | PO art. 4: 60 hp passes at 350 scfm and 15 psig; needs 20 psig at 280 scfm (C3) |
| F-1 | -7800 | -7800 | 0 |   |   |   | PO art. 5: credit for a waived "should" requirement |
| Total | 26050 | 5250 | 20800 |   |   |   | Buyer's total goes into one change order |
| PO price, \$ |   | 684500 |   |   |   |   |   |
| PO price after change order, \$ |   | 689750 |   |   |   |   |   |
| Longest schedule effect of selected options, weeks |   | 1 |   |   |   |   |   |
| Revised shipping date |   | 2026-12-11 |   |   |   |   |   |
| Prices and dates are Seller's. This sheet is a working, not a change order: price and shipping date change only by change order under PO article 5. |   |   |   |   |   |   |   |
