# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fork\_41-20877\_Failure\_Analysis.docx

[Open the file](output/Fork_41-20877_Failure_Analysis.docx) · Word document, 418 KB

Kercheval Floor Machine Company, Materials Engineering. 19 November 2026  
Prepared by Mary Murphy for Jacqueline Austin. To: Vincent (Operations), Lisa (Field Service), Tunde (Molding), Eric (Purchasing), Sandra (Quality)  
Claims and stock are as of 13 November 2026. Lab data are from ML-26-0388.

#### 1 The answers

**Why they break.** The forks were molded from wet resin. One of the two drying beds in dryer D-3 lost its heater in February and was not repaired until 23 April. At melt temperature the water cut the nylon’s polymer chains short, and the forks came out brittle, the worst at about half normal strength (3.4 kN against about 7.2 kN). The resin as delivered, the fork design and customer abuse are ruled out.

**Which forks.** Ten lots, all molded on press 14 between 4 March and 21 April: 6063-1, 6068-2, 6071-1, 6077-1, 6083-2, 6090-1, 6097-1, 6100-2, 6105-1 and 6111-1. That is 4,755 forks: 3,936 went out in customers’ machines, 326 as service kits, 118 are in finished machines at Plant 2, 315 are loose at Romulus and 60 are lab retains. None are on the assembly line. Every other 2026 lot may be used.

**Replace or wait.** Replace them now, both forks on every affected machine. Breaks are rising every month, and six forks gave way while the machine was parked with a full tank. About 4,180 forks are in the field and need replacing.

**Stock.** Stop shipping from the ten lots today and scrap them. One in four loose forks at Romulus is bad, and Romulus has been sending them out as warranty replacements. Five of the forks that broke were service forks, and two machines have broken twice.

**Marquette.** Eric should not send the claim. The resin met specification when we received it, and the same resin lots made good forks on the other dryer.

**What has to change.** The dryer alarm, the weekly check and the moisture limit on process sheet PS-1187 each let this through. The sheet allows 0.30% moisture. Our material standard has said 0.20% since March 2024, and at 0.20% all ten lots would have been stopped. Section 6 has the new numbers, owners and dates.

**Needed on Friday from Vincent:** approval to replace the field forks, and to mold six extra lots to supply them.

#### 2 Why the forks are breaking

##### The dryer fault and the bad lots cover the same weeks

D-3 has two drying beds. Each dries the air for four hours while a heater regenerates the other. The controller history shows bed B’s regeneration temperature fall from about 235 °C to about 155 °C on 16 February, and to about 40 °C (no heat) on 3 March. That matches what Maintenance found on 23 April: one element with an old break and a second shorted to ground (WO-61059). From 9 March the air from bed B averaged +8 °C dew point against a limit of −30 °C. Pellets arrived from Marquette at 0.12 to 0.16% moisture and left D-3 at up to 0.30%, so the dryer was wetting them.

(picture: Two charts on one time axis, January to June 2026. Bed B dew point rises from minus 38 to plus 8 C between 18 February and 9 March and recovers on 23 April. Peak injection pressure on press 14 falls from about 1,020 to about 920 bar over the same period.)

Figure 1. Dryer D-3 dew point (top) and peak injection pressure for each fork lot (bottom). Shading marks the ten bad lots. Wet, degraded nylon flows more easily, so pressure drops. Press 12, on dryer D-2, did not move.

##### The forks lost strength before they left the press

Viscosity number (VN) measures polymer chain length. KMS-212 requires at least 120 in a molded fork. Normal forks measure 131 to 135. Retained forks from 6077-1 and 6105-1, which were never in service, measure 97.5 and 91. Field returns from the same two lots measure exactly the same, so the damage was done in molding and not by use. Strength falls with VN.

(picture: Scatter chart. Lots with viscosity number above 120 break at 6.3 to 7.4 kN. Lots 6077-1, 6090-1 and 6105-1 at 91 to 97.5 break at 3.4 to 4.1 kN. Lot 6063-1 at 114 breaks at 5.5 kN.)

Figure 2. Break load against viscosity number for the eleven lots with tested retains (three forks per lot for load, one for VN). Red lots fail KMS-212.

All eight low-VN returns show the same fracture: one crack starting at the fillet under the stem boss, a small smooth zone 1 to 3 mm deep where it grew slowly, then a sudden flat break with almost no whitening. This is a brittle material cracking slowly under ordinary load. It explains why forks can fail while parked: the largest static load, 1.3 kN, is below even the weakest fork’s one-time break load, but the crack grows under sustained and repeated load.

(picture: Drawing of the fork showing the crack origin at the R4 fillet on the tension side of the stem boss, and the fracture face with a small smooth zone at the origin.)

Figure 3. Where the forks break. From ML-26-0388.

##### What rules out the other explanations

| **Explanation**                   | **Evidence against it**                                                                                                                                                                                                                                       |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bad resin from Marquette          | Retained pellets from the three resin lots in use to the end of May measure VN 146 to 148 (minimum 140). Lots MP6A-1144 and MP6B-0318 made good forks on D-2 and bad forks on D-3 in the same weeks. MP6B-0318 made good forks on D-3 again after the repair. |
| Wrong or contaminated material    | One PA66 melting peak, 261 to 263 °C, in every sample. Ash 32.5 to 33.7%. No extra FTIR bands. No voids or foreign particles at the origins.                                                                                                                  |
| Weak design, or mold cavity       | Fillet and wall are on drawing in both cavities, and both cavities break (47 A, 33 B). 26,200 forks from the other 62 lots are in the field or shipped as kits, and not one has broken without impact damage.                                                 |
| Overload or abuse                 | Only 8 of 92 fork claims show impact, and all 8 are on good lots. The one we sectioned (6079-1) looks different: dented leg, heavy whitening, normal VN of 132.5.                                                                                             |
| Chemicals, heat or age in service | No chlorine or zinc at any origin and no oxidation in FTIR. Retains that never left the lab are equally weak.                                                                                                                                                 |
| Melt too hot                      | Bad lots ran at 286 to 294 °C, good lots at 286 to 294 °C. Limit 295 °C.                                                                                                                                                                                      |
| Too much regrind                  | Bad lots ran 15 to 20%. Good lots ran 15 to 25%.                                                                                                                                                                                                              |
| Forks too dry to be tough         | Break tests were on conditioned forks. Returns held 1.4 to 2.0% moisture.                                                                                                                                                                                     |

Table 1. Alternatives considered

#### 3 Which lots, how many, and where they are

| **Lot**   | **Molded** | **Good qty** | **Shipped in machines** | **Shipped as kits** | **Broken so far** | **Left in field** | **Plant 2 finished machines** | **Romulus loose** | **Line stock** | **Lab retains** | **Wave** |
|-----------|------------|--------------|-------------------------|---------------------|-------------------|-------------------|-------------------------------|-------------------|----------------|-----------------|----------|
| 6063-1    | 4 Mar      | 462          | 374                     | 25                  | 1                 | 398               | 18                            | 39                | 0              | 6               | 2        |
| 6068-2    | 9 Mar      | 475          | 396                     | 42                  | 5                 | 433               | 6                             | 25                | 0              | 6               | 2        |
| 6071-1    | 12 Mar     | 487          | 396                     | 42                  | 6                 | 432               | 10                            | 33                | 0              | 6               | 2        |
| 6077-1    | 18 Mar     | 483          | 394                     | 31                  | 12                | 413               | 12                            | 40                | 0              | 6               | 1        |
| 6083-2    | 24 Mar     | 474          | 376                     | 37                  | 10                | 403               | 16                            | 39                | 0              | 6               | 1        |
| 6090-1    | 31 Mar     | 480          | 406                     | 28                  | 6                 | 428               | 12                            | 28                | 0              | 6               | 2        |
| 6097-1    | 7 Apr      | 475          | 410                     | 30                  | 5                 | 435               | 8                             | 21                | 0              | 6               | 2        |
| 6100-2    | 10 Apr     | 463          | 378                     | 26                  | 16                | 388               | 14                            | 39                | 0              | 6               | 1        |
| 6105-1    | 15 Apr     | 490          | 410                     | 33                  | 14                | 429               | 12                            | 29                | 0              | 6               | 1        |
| 6111-1    | 21 Apr     | 466          | 396                     | 32                  | 5                 | 423               | 10                            | 22                | 0              | 6               | 2        |
| **Total** |            | **4,755**    | **3,936**               | **326**             | **80**            | **4,182**         | **118**                       | **315**           | **0**          | **60**          |          |

Table 2. The ten bad lots, in pieces, at close 13 November 2026

- **Reading the code.** It is molded on the inside of the leg: lot, then cavity letter. Cavity does not matter. Any fork code from 6006-1 to 6299-1 that is not in Table 2 is clear. All but the two lots released below ran on dry air with moisture and pressure in the normal range.

- **Machines.** Two forks per machine, normally from one lot, so about 1,970 customer machines were built with bad forks, plus whatever the 326 kits were fitted to. The 118 forks at Plant 2 are in about 59 machines.

- **Finding them.** Broken machines with their original forks were built from 19 March to 22 May 2026. Treat that as a guide only. Check the code on every machine built since 4 March, and on any older machine given a service fork since then. Three claimants were 2024 and 2025 machines with 2026 service forks.

- **“Left in field”** is what shipped less 80 breaks traced by code. It may be a few high: three more breaks had illegible codes, and in five repairs the second fork was changed too. Some kits may still be on dealers’ shelves.

##### Why each lot is called bad

| **Lot** | **Worst dew point in shift, °C** | **Pellet moisture, %** | **Peak pressure, bar** | **VN, retain** | **VN, field return** | **Lowest break load, kN** | **Breaks, no impact** | **Verdict**          |
|---------|----------------------------------|------------------------|------------------------|----------------|----------------------|---------------------------|-----------------------|----------------------|
| Limit   | −30                              | 0.20                   | none set               | 120 min.       | 120 min.             | 5.0 min.                  |                       |                      |
| 6049-1  | −28                              | 0.17                   | 989                    | 127.5          | –                    | 6.7                       | 0                     | **Released**         |
| 6057-2  | −17                              | 0.19                   | 981                    | 123.5          | –                    | 6.2                       | 0                     | **Released**         |
| 6063-1  | −8                               | 0.22                   | 965                    | 114            | –                    | 5.4                       | 1                     | Bad: VN              |
| 6068-2  | +11                              | 0.25                   | 945                    | –              | 104                  | –                         | 5                     | Bad: VN of return    |
| 6071-1  | +11                              | 0.26                   | 930                    | –              | 101                  | –                         | 6                     | Bad: VN of return    |
| 6077-1  | +12                              | 0.27                   | 934                    | 97.5           | 97.5                 | 4.0                       | 12                    | Bad: VN, load        |
| 6083-2  | +12                              | 0.28                   | 929                    | –              | 94.5                 | –                         | 10                    | Bad: VN of return    |
| 6090-1  | +12                              | 0.29                   | 922                    | 91             | –                    | 3.3                       | 6                     | Bad: VN, load        |
| 6097-1  | +11                              | 0.27                   | 940                    | –              | 97.5                 | –                         | 5                     | Bad: VN of return    |
| 6100-2  | +12                              | 0.30                   | 915                    | –              | 87.5                 | –                         | 16                    | Bad: VN of return    |
| 6105-1  | +14                              | 0.29                   | 919                    | 91             | 91                   | 3.4                       | 14                    | Bad: VN, load        |
| 6111-1  | +13                              | 0.28                   | 920                    | –              | –                    | –                         | 5                     | Bad: matching record |

Table 3. Evidence by lot, D-3 lots molded while bed B was out of limits

- **6063-1 is bad even though it passes the break load.** It fails VN (114 against 120), was brittle in test, and has had one break with no impact.

- **6111-1 was never tested.** It ran with the same wet bed, moisture, pressure and splay as the failed lots, and five have broken. KMS-212 section 7 treats it as nonconforming.

- **6049-1 and 6057-2 are released.** They ran as bed B was failing, so they were outside KMS-212 section 4.1, but their retains pass every section 5 test and neither has had a break without impact. 6057-2 is the closer of the two, at VN 123.5 on one fork. I want its three untested retains checked as confirmation (action 12). Its 39 loose forks at Romulus should go out last.

#### 4 Field forks and stock

##### Replace now, do not wait

(picture: Bar chart of fork claims without impact damage: June 1, July 6, August 12, September 17, October 30, November 1 to 13, 17.)

Figure 4. Fork claims by month reported. October is the worst full month. November had 17 in 13 days.

- **They fail without warning.** Six of the 83 no-impact breaks happened while parked with a full tank, on all three models. The machine drops at the rear, and someone could be beside it.

- **The rate is climbing because the forks are wearing, not because new bad ones are being made.** The last bad lot was molded on 21 April. Half the original forks that broke did so by 221 machine hours, against a design life of 3,000.

- **Waiting means many more.** Only about 2% have broken so far. My rough projection is 150 to 350 more breaks in the next six months and 350 to 900 in the next twelve (basis in section 7).

- **Inspection is not a substitute.** Three of the eight brittle returns had no silver streaks, and the starting crack is only 1 to 3 mm deep. Go by the code.

##### How to run it

- **Both forks, every time.** Where only one was changed, the other is from the same bad lot. Recheck every machine already repaired for a broken fork, starting with the two that broke twice: S28T‑26‑09182 and S20‑26‑09461.

- **Wave 1:** 6077-1, 6083-2, 6100-2 and 6105-1, 1,633 forks. These lots account for 52 of the 80 traced breaks. **Wave 2:** the other six lots, 2,549 forks.

- **Parts.** There are 956 good loose forks at Romulus and 879 on the assembly line, 1,835 in all, enough for wave 1. Wave 2 and the Plant 2 machines need about 2,470 more. Six extra lots yield about 2,900, and take roughly 25 hours of press time at the 60 s cycle. Taking line stock means the first extra lot has to run before the line needs it.

- **Until a machine is done,** tell dealers and customers to park it with the solution tank empty and to take it out of use if a fork is cracked.

##### Stock

- **Romulus, 315 loose forks:** quarantine today, then scrap. KMS-212 does not allow use, shipment or rework. Do not regrind them, because the short chains would go into new parts.

- **Plant 2, about 59 finished machines:** hold, and fit good forks before they ship. Scrap the 118 removed.

- **Kits on dealers’ shelves:** dealers check the code, destroy any from the ten lots and are credited.

- **Lab retains:** keep all of them as evidence. The 12-month hold would start to release them in January.

##### Other parts off the same dryer

Squeegee arm 41-20640 runs on D-3 in the same resin, and splay was reported on it on 10 April and 23 April. Every squeegee arm lot molded on D-3 from 18 February to 23 April should be held and its retains tested for VN. I have no squeegee arm production or claims data, so I cannot say how many. The recovery tank elbow runs on D-2, which stayed dry throughout (worst hour −34.7 °C).

#### 5 The Marquette claim

**Do not send it.** It would fail on our own data:

- All five certificates meet KMS-212, and our lab’s pellet tests agree for the three lots we tested. There is no reason to change supplier or stop resin orders.

[TABLE]

Table 4. Same resin lot, different dryer condition

- Every Marquette certificate says moisture at the feed throat should not exceed 0.20% and dryer dew point should be −30 °C or lower. We ran at 0.22 to 0.30% and about +8 °C. Marquette would point that out first.

#### 6 What has to change

##### Why it ran for nine weeks

| **Check**              | **What happened**                                                                                                                                                                                                                                                       |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dryer alarm            | Set at +20 °C, as shipped. The worst reading was +14.8 °C, so it never sounded. At −30 °C it would have sounded on 18 February, two weeks before the first bad lot.                                                                                                     |
| Weekly dew point check | Nine D-3 checks passed while bed B was out of limits. The beds switch on a fixed clock, and bed A is always on at 07:35. The check has never read bed B, and as far as the records show it still does not.                                                              |
| Pellet moisture test   | All ten bad lots read 0.22 to 0.30% and were marked OK, because PS-1187 Rev F allows 0.30%. KMS-212 went to 0.20% on 11 March 2024 and the sheet was never updated. That handover gap is between Materials Engineering and Molding. The operators followed their sheet. |
| Splay                  | PS-1187 accepts minor splay and KMS-212 accepts none on load-carrying sections. Splay was the main reject on all ten bad lots and on no others. The marked forks were sorted out and the rest shipped.                                                                  |
| Injection pressure     | Fell about 100 bar. The sheet sets no limit.                                                                                                                                                                                                                            |
| Lab retains            | Kept for every lot, but KMS-212 only calls for testing once a year.                                                                                                                                                                                                     |
| After the repair       | D-3 was fixed on 23 April, but nobody held the forks it had already made.                                                                                                                                                                                               |

Table 5. The checks that should have caught it

##### What goes on the process sheet

| **Item**                  | **Rev F now**                            | **Rev G**                                                                                                                      | **Why this number**                                                                  |
|---------------------------|------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Process air dew point     | −30 °C or lower. Panel reading, weekly   | −30 °C or lower **on both beds**. Worst hour in the last 8 h of the controller log, before every run. Operator records A and B | KMS-212 4.1. Eight hours covers one turn of each bed. Healthy worst hour is −34.7 °C |
| Pellet moisture at throat | 0.30% max. One sample, start of run      | **0.20% max.** Above 0.15%, call Maintenance and check both beds. Sample at start, 2 h in and end of run                       | KMS-212 4.2. All 60 lots run on dry air read 0.09 to 0.15%                           |
| If moisture is over       | Hold press, dry 2 h more, retest         | **Stop.** Hold all forks since the last good sample. Restart only when both beds and the retest are in limits                  | A wet bed cannot dry pellets, however long they stay                                 |
| Peak injection pressure   | Reference 1,020 bar. No limit            | **990 bar min.** Below that, stop and check moisture. Log hourly                                                               | Dry-air lots ran 1,004 to 1,038. VN reaches 120 at about 986                         |
| Splay                     | Minor splay acceptable on non-show faces | **None on boss, fillet or legs.** Splay after start-up means stop. Do not clear it with barrel temperature or back pressure    | KMS-212 5.4. Seen in every bad lot                                                   |
| Lot release               | 6 retains to lab, lot moves on           | Lot **stays on hold** until VN is 120 or more on one fork from each cavity                                                     | VN caught 6063-1. The break load did not                                             |

Table 6. PS-1187 Rev G, changes from Rev F

No change to drying temperature (80 °C), time (4 h min.), barrel and melt temperatures, pack, or regrind (25% max., same run only).

##### Actions

Dates are my proposals, to confirm at Friday’s review.

| **No.**                        | **Action**                                                                                                                                                                                                                        | **Owner**      | **By**       |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|--------------|
| **Field and stock**            |                                                                                                                                                                                                                                   |                |              |
| 1                              | Stop all shipment of the ten lots. Quarantine 315 forks at Romulus and about 59 machines at Plant 2                                                                                                                               | Sandra         | 20 Nov       |
| 2                              | Approve field replacement and six extra lots. Have product safety or Legal review whether the parked failures need reporting                                                                                                      | Vincent        | 20 Nov       |
| 3                              | Notice to dealers: ten codes, park with tank empty, pull bad kits. Confirm whether anyone has been hurt, as the claims file does not record it                                                                                    | Lisa           | 23 Nov       |
| 4                              | Replace both forks, about 4,180 pieces. Wave 1 (1,633) done by 18 Dec, wave 2 (2,549) by 29 Jan                                                                                                                                   | Lisa           | Start 30 Nov |
| 5                              | Mold six extra lots, about 2,900 forks, to PS-1187 Rev G                                                                                                                                                                          | Tunde          | 11 Dec       |
| 6                              | Scrap the 315 loose forks and the 118 from Plant 2. No regrind                                                                                                                                                                    | Sandra         | 11 Dec       |
| 7                              | List and hold squeegee arm lots molded on D-3 from 18 Feb to 23 Apr. VN 120 or more on each to release                                                                                                                            | Sandra, Vikram | 4 Dec        |
| 8                              | Drop the Marquette claim. Check axle bolt supply for about 4,180 service kits                                                                                                                                                     | Eric           | 20 Nov       |
| **Dryers**                     |                                                                                                                                                                                                                                   |                |              |
| 9                              | Read both beds on D-2 and D-3 every day, at 07:30 (bed A) and 11:00 (bed B), until action 10 is done                                                                                                                              | Arthur         | From 20 Nov  |
| 10                             | Reset the dew point alarm on D-2 and D-3 from +20 to −30 °C. Add an alarm if peak regeneration temperature on either bed is below 200 °C (healthy is 225 °C or more). Stop feed to the press on alarm if the controller allows it | Arthur         | 25 Nov       |
| 11                             | Monthly heater current check on every element, both dryers. The January service did not list one                                                                                                                                  | Arthur         | From Dec     |
| **Process sheet and standard** |                                                                                                                                                                                                                                   |                |              |
| 12                             | Test VN on two forks of every new lot before release, and break load on three forks from one lot a month, 5.0 kN min. each. Check the three remaining 6057-2 retains by 25 Nov                                                    | Vikram         | Next lot     |
| 13                             | Issue PS-1187 Rev G (Table 6). Until then, run to 0.20% moisture max. and no splay from today                                                                                                                                     | Tunde          | 25 Nov       |
| 14                             | Check the T-1203 and T-1166 process sheets for the same 0.30% limit and correct to 0.20%                                                                                                                                          | Tunde          | 4 Dec        |
| 15                             | Issue KMS-212 Rev E: both beds read, three moisture samples per run, VN on every lot. I will draft it                                                                                                                             | Jacqueline     | 11 Dec       |
| 16                             | New rule: no KMS revision takes effect until every process sheet under it is reissued. Audit existing sheets once                                                                                                                 | Sandra         | 18 Dec       |
| 17                             | New rule: any dryer repair for heat or dew point puts all lots since the last good reading of both beds on hold                                                                                                                   | Sandra         | 18 Dec       |
| 18                             | Keep all 2026 fork retains beyond 12 months, until the field replacement closes                                                                                                                                                   | Vikram         | 20 Nov       |

Table 7. Actions, owners and dates

#### 7 Limits and assumptions

- **Current production.** D-3 ran dry from the repair to 31 October, where the log ends. The last lot in the molding log is 26 October. Any lot run since then needs both beds checked.

- **2025 forks.** The molding log and dryer history start in January 2026, so I have not reviewed earlier lots. No claim in the file is on a fork made in 2025.

- **Untraced breaks.** Three of the 83 had illegible codes. One was tested (VN 96) and is from a bad lot. I counted the other two as bad because neither shows impact and both machines were built in April and May.

- **Projection.** It is a Weibull fit to 78 broken original forks and about 3,860 unbroken ones, whose hours I estimated from build dates and the 1.6 to 2.0 h a day seen in the claims. The shape factor of 1.6 to 2.3 means wear-out. The range is wide, but the advice to replace does not depend on it.

- **Worst dew point in Table 3** is the wettest logged hour of the shift, taking first shift as 06:00 to 14:00 and second as 14:00 to 22:00.

- **Service fork hours.** The meter reads machine hours. The lab’s 1,490 h on 6105-1-B is the machine. That fork was fitted on 16 June.

- **Cost.** I had no cost figures, so none are given. Lisa and Eric would need to price the replacement.
