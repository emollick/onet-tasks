# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-031\_RevA\_KOH\_membrane\_release\_etch\_DRAFT.docx

[Open the file](output/PS-031_RevA_KOH_membrane_release_etch_DRAFT.docx) · Word document, 56 KB

| **Document no.** | **Revision** | **Change request** | **Effective date** |
|------------------|--------------|--------------------|--------------------|
| PS-031           | A            | DCR-26-014         |                    |

| **Approval**        | **Name**          | **Signature** | **Date** |
|---------------------|-------------------|---------------|----------|
| Process engineering | Astrid Burke      |               |          |
| Production          | Patrick McCoy     |               |          |
| EHS                 | Rosemary Harrison |               |          |
| Quality             | Karen Jones       |               |          |

#### 1 Purpose and scope

This specification controls the potassium hydroxide (KOH) etch that removes the silicon behind the back nitride openings on 100 mm window wafers. What is left is a free nitride window in each opening. The chips stay joined by etched cleave grooves until PS-035.

It covers the oxide strip at WB-1, the KOH etch at WB-3, the acid dip at WB-1 and the IPA dry at SH-1, for 100 mm (100) double-side polished wafers with low-stress nitride on both sides:

- 200 µm wafers: MW-T20-0250, MW-T50-0500, MW-T50-0100-9

- 381 µm wafers: MW-X100-1000, MW-X100-1500, MW-X200-2000

It does not cover 525 µm wafers. MW-X200-3000 shall not be run to this revision. It does not cover the nitride opening etch (PS-022) or cleaving and packing (PS-035).

#### 2 Applicable documents

| **Number** | **Title**                                            |
|------------|------------------------------------------------------|
| PS-014     | LPCVD low-stress nitride deposition                  |
| PS-022     | Backside nitride window etch (the step before)       |
| PS-035     | Cleave, sort and pack (the step after)               |
| PL-KOH     | Window parts list, issue 6                           |
| EQ-WB3     | WB-3 heated KOH bench, equipment data sheet, issue 2 |
| WI-104     | Ellipsometer, film thickness                         |
| WI-109     | Optical microscope, critical dimensions              |
| WI-112     | Stylus profilometer                                  |
| WI-118     | SEM inspection of windows                            |
| F-210      | Lot traveler                                         |
| F-231      | Wet bath log                                         |
| QP-008     | Nonconforming material                               |

#### 3 Terms

| **Term**                   | **Meaning here**                                                                                                                                                                                                                                                                                                                                                                          |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Zone temperature           | Temperature at the cassette, read on probe TC-14. All bath temperature limits are zone temperatures.                                                                                                                                                                                                                                                                                      |
| Controller set point       | The number set on TIC-1. TIC-1 senses beside the heater and reads 1.5 °C above the zone.                                                                                                                                                                                                                                                                                                  |
| Opened side                | The back side, opposite the laser mark, where PS-022 opened the nitride. The front side has the laser mark.                                                                                                                                                                                                                                                                               |
| Wafer thickness            | Supplier thickness on the traveler. 200 µm and 381 µm are nominal.                                                                                                                                                                                                                                                                                                                        |
| Load                       | Patrick, Astrid: the notes say "before each lot". A 25-wafer lot of 200 µm needs three cassettes, so I wrote the bath check, including a coupon, for every cassette load. That is the cautious reading. Is it what you want, or is one check per lot enough?The wafers in one cassette. A lot that needs two cassettes is two loads. Every check marked "each load" is done for each one. |
| Clear                      | The silicon is gone and light comes straight through the window.                                                                                                                                                                                                                                                                                                                          |
| First look time, stop time | Minutes from the moment the cassette goes into the KOH. The clock keeps running while the cassette is out for a look.                                                                                                                                                                                                                                                                     |
| Over-etch                  | Extra time in the KOH after the last window in the cassette clears.                                                                                                                                                                                                                                                                                                                       |
| Bath age                   | Hours since the 45 % stock was added to the water.                                                                                                                                                                                                                                                                                                                                        |
| Silicon total              | Grams of silicon dissolved in this bath since it was mixed.                                                                                                                                                                                                                                                                                                                               |
| Edge zone                  | The outer 3 mm of the wafer. Windows in it are not looked at or counted.                                                                                                                                                                                                                                                                                                                  |

#### 4 Equipment and materials

- KOH bench WB-3: 20.0 L main tank with controller TIC-1, zone probe TC-14, circulator with valve V-3 and flow meter FI-1, exhaust gauge PG-2 and drain V-5. Also the side tank (12 L, DI preheat), rinse tank R-1 (DI overflow) and light panel.

- Astrid: none of the inputs give WB-1 or SH-1 tank numbers, the oven asset number, the SEM and light table numbers, or the grades of the HF, HCl and IPA. I also do not know if the 1 % HF comes premixed. I took 1 to 9 HCl as parts by volume. Please give me these so an operator can find the right tank.Acid bench WB-1: 1 % HF tank, HCl tank, DI overflow rinse. Solvent hood SH-1: two IPA tanks. Vented oven, 80 °C.

- 25-slot PFA cassette with PFA handle, for 100 mm wafers. One cassette carries the load from the oxide strip to the oven.

- Density meter DM-02 with closed polypropylene sample tubes. Scale SC-07 (30 kg by 0.01 kg). Bench timer.

- Profilometer SP-2, ellipsometer EL-1, optical microscope OM-3, SEM, light table.

- KOH stock, 45.0 wt% in water, semiconductor grade, 4 L HDPE bottles, 5.8 kg net. DI water, 18 MΩ·cm.

- Hydrofluoric acid (HF), 1 % in water. Hydrochloric acid (HCl), 37 %, diluted 1 part acid to 9 parts DI by volume. Isopropyl alcohol (IPA).

- Etch coupons: bare (100) silicon with a nitride mask, one per load.

- Only PFA, PTFE, FEP or natural polypropylene shall touch hot KOH. Aluminum, glass, quartz, PVDF, polycarbonate and Viton shall be kept out of it.

- Wafers shall be handled with PTFE-tipped tweezers inside the edge zone only.

#### 5 Safety

- KOH at 80 °C burns skin and eyes. It reacts with aluminum. No aluminum shall be brought near it.

- The etch gives off hydrogen. PG-2 shall read in its normal range before wafers go in. No ignition sources at the bench.

- HF burns may not hurt for hours. Treat every contact as an injury, even without pain.

- IPA is flammable.

Table 5-1. PPE by task.

| **Task**                                                                                                                                                                                                                                                                                                                                                                                  | **PPE that shall be worn**                                                                                                                                                                                                                 | **Second trained person in the room** |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| Hot KOH: loading, looking, unloading, sampling                                                                                                                                                                                                                                                                                                                                            | Splash goggles with face shield, neoprene apron, neoprene gauntlets over nitrile gloves, closed shoes with covers                                                                                                                          | No                                    |
| Mixing or draining KOH, and Rosemary: the process notes add DI, and sometimes 45 % stock, to the bath at 80 °C. Your email covers the cold mix only (DI first, heater off). I treated stock additions as mixing (second person) and DI top-up as hot KOH work without one. Is adding either one to a hot bath acceptable, or does the bath have to be cooled first?adding stock to a bath | Same as hot KOH                                                                                                                                                                                                                            | **Yes**                               |
| 1 % HF                                                                                                                                                                                                                                                                                                                                                                                    | Rosemary: your HF line does not list closed shoes with covers, and says "apron", not "neoprene apron". Copied as you wrote it. Should it match the KOH list?Splash goggles with face shield, apron, neoprene gauntlets over nitrile gloves | **Yes**                               |
| HCl dip                                                                                                                                                                                                                                                                                                                                                                                   | Same as hot KOH                                                                                                                                                                                                                            | No                                    |
| IPA                                                                                                                                                                                                                                                                                                                                                                                       | Goggles and nitrile gloves                                                                                                                                                                                                                 | No                                    |

**Keep apart**

- HF and HCl shall stay at WB-1. No acid shall go to WB-3. Wafers shall have their full DI rinse before they cross from one bench to the other.

- IPA shall stay at SH-1. No IPA shall be at WB-3 while the bath is above room temperature.

- Wafers and cassette shall be visibly dry before they go in the oven.

Table 5-2. Waste. Nothing goes to a floor or sink drain.

| **Waste** | **Where it goes**                                                                                          |
|-----------|------------------------------------------------------------------------------------------------------------|
| Spent KOH | Heater off, cooled below 40 °C, then through V-5 to the HDPE carboy marked Waste Potassium Hydroxide, D002 |
| HF        | HF waste HDPE carboy at WB-1                                                                               |
| HCl       | HCl waste HDPE carboy at WB-1. Never the HF carboy                                                         |
| IPA       | Flammable solvent can at SH-1                                                                              |

Table 5-3. Exposure and spills.

| **What happened**                    | **What to do**                                                                                  |
|--------------------------------------|-------------------------------------------------------------------------------------------------|
| KOH or HCl on skin or in eyes        | 15 min at the shower or eyewash, then medical care.                                             |
| HF on skin, even if it does not hurt | Rinse 5 min. Put calcium gluconate gel on the skin. Call 911, then Rosemary Harrison, ext. 118. |
| HF in eyes                           | Rinse 15 min. Do not use the gel. Call 911, then Rosemary Harrison, ext. 118.                   |
| Spill over 1 L of any of these       | Clear the room. Pull the alarm at the east door. Call Rosemary Harrison, ext. 118.              |

#### 6 Incoming requirements

| **Characteristic**                      | **Requirement**                                             | **Check**                    |
|-----------------------------------------|-------------------------------------------------------------|------------------------------|
| Part and status                         | One of the six parts in Table 7-5, PS-022 complete          | Traveler                     |
| Wafer thickness                         | 200 µm ± 10 µm or 381 µm ± 15 µm                            | Traveler, supplier thickness |
| Nitride thickness                       | "Nitride before KOH" in Table 7-5                           | Traveler (WI-104)            |
| Opening size                            | "Mask opening" in Table 7-5, ± 3 µm                         | Traveler (WI-109)            |
| Resist                                  | None left on either side                                    | Visual, each wafer           |
| Scratches through front or back nitride | None, edge zone not counted                                 | Bright light, each wafer     |
| Hold time after PS-022                  | No limit. The oxide strip in 8.3 comes right before the KOH | None                         |

#### 7 Process parameters

Table 7-1. Bath settings. The bath check in 8.2 shall pass before wafers get wet.

| **Parameter**                      | **Target**                                                                                                                                                                                                                            | **Lower limit**                                      | **Upper limit**        | **How checked**                | **How often**                                | **If out of limits**        |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|------------------------|--------------------------------|----------------------------------------------|-----------------------------|
| Density at 15 °C (KOH wt%)         | 1.2905 g/mL (30.0 wt%)                                                                                                                                                                                                                | 1.2800 g/mL (29.0 wt%)                               | 1.3011 g/mL (31.0 wt%) | DM-02, 2 mL sample below 30 °C | Each load                                    | Add DI or stock, section 10 |
| Zone temperature                   | 80.0 °C                                                                                                                                                                                                                               | 79.5 °C                                              | 80.5 °C                | TC-14                          | Before loading, at 10 min, then every 30 min | Section 10                  |
| Controller set point               | 81.5 °C                                                                                                                                                                                                                               | Setting only. The limits are on the zone temperature |                        | TIC-1 display                  | Each load                                    | Set to 81.5 °C              |
| Zone back in limits after loading  | Within 10 min                                                                                                                                                                                                                         | None                                                 | 10 min                 | TC-14, timer                   | Each load                                    | Section 10                  |
| Coupon depth, 30 min in bath       | 35.4 µm                                                                                                                                                                                                                               | 33.6 µm                                              | 37.2 µm                | WI-112, mean of 5 sites        | Each load                                    | Second coupon, section 10   |
| Circulator flow                    | 8 L/min                                                                                                                                                                                                                               | 7 L/min                                              | 9 L/min                | FI-1                           | Each load, then every 30 min                 | Section 10                  |
| Exhaust                            | In range                                                                                                                                                                                                                              | 0.20 in. w.c.                                        | 0.35 in. w.c.          | PG-2                           | Before wafers go in                          | Do not load, section 10     |
| Bath level                         | Astrid: no level tolerance is given in the notes or on EQ-WB3. A new bath filled cold to the line may stand a little above it when hot. Do you want an upper limit? The rim is 22 L and the heater trips below 18 L.Fill line, 20.0 L | Fill line                                            | None set               | Visual                         | Each load                                    | Add DI to the line          |
| Silicon total with this load added | None                                                                                                                                                                                                                                  | None                                                 | 120 g                  | F-231 plus Table 7-5           | Each load                                    | Change the bath             |
| Bath age at end of etch            | None                                                                                                                                                                                                                                  | None                                                 | 120 h                  | F-231, timer                   | Each load                                    | Change the bath             |

Table 7-2. Etch times by wafer thickness. Minutes from the moment the cassette goes into the KOH, on the bench timer, every load.

| **Wafer**  | **Most wafers per load** | **First look** | **First look if the zone went high** | **Stop time**                                                                                                                                                                                                                                                                             | **Over-etch**              | **Latest bath age at start**                                                                                                                                                                                                                 |
|------------|--------------------------|----------------|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **200 µm** | 12, every other slot     | **150 min**    | 120 min                              | **190 min**                                                                                                                                                                                                                                                                               | **10 min**, 20 min maximum | Astrid: your limit is 120 h from mixing and we have no data past it. I applied it to the end of the etch, so the latest start is 116 h (200 µm) and 113 h (381 µm). If you meant 120 h at the start of the load, this column goes away.116 h |
| **381 µm** | 25, every slot           | **290 min**    | 260 min                              | Astrid: 355 min follows your rule with the coupon rate. In KB-07, KB-11 and KB-14 the wafers cleared 0.7 % to 1.1 % slower than the coupon. A 396 µm wafer in a bath at the low rate limit would then clear at 356 to 357 min, just past stop time. I kept 355. Is 360 better?**355 min** | **10 min**, 20 min maximum | 113 h                                                                                                                                                                                                                                        |

Wafers stay in the bath until first look. In March, windows cleared at 170 to 173 min (200 µm) and 323 to 327 min (381 µm) with the bath at 80 °C. Not clear at stop time: section 10.

Table 7-3. Strip, rinse and dry. Checked on the bench timer or the tool display, every load, and written on F-210.

| **Step**                          | **Where**        | **Target**                                                                                                                                                                                                                                                                                                             | **Lower limit** | **Upper limit** | **If out of limits**                                     |
|-----------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|-----------------|----------------------------------------------------------|
| 1 % HF strip, room temperature    | WB-1             | Astrid: your notes give one number for most of these steps. The template asks for two limits. I used your number as the minimum and wrote "None set" for the maximum. For the lift your "about 1 cm/s" became the maximum. The oven has no temperature limits yet (80 °C only). Please confirm or give me numbers.60 s | 60 s            | None set        | Short: finish the time. Openings hold water: repeat once |
| DI overflow rinse after HF        | WB-1             | 5 min                                                                                                                                                                                                                                                                                                                  | 5 min           | None set        | Finish the time                                          |
| Out of HF to into KOH             | WB-1 to WB-3     | Under 30 min                                                                                                                                                                                                                                                                                                           | None            | 30 min          | Strip and rinse again                                    |
| Preheat temperature, DI           | WB-3 side tank   | 75 °C                                                                                                                                                                                                                                                                                                                  | 70 °C           | 80 °C           | Correct it before the cassette goes in                   |
| Preheat time                      | WB-3 side tank   | 5 min                                                                                                                                                                                                                                                                                                                  | 5 min           | None set        | Finish the time                                          |
| Time out of the bath for one look | WB-3 light panel | Under 60 s                                                                                                                                                                                                                                                                                                             | None            | 60 s            | Put the cassette back. Note it on F-210                  |
| DI overflow rinse after KOH       | WB-3 R-1         | 10 min                                                                                                                                                                                                                                                                                                                 | 10 min          | None set        | Finish the time                                          |
| HCl dip, 1 to 9, room temperature | WB-1             | 5 min                                                                                                                                                                                                                                                                                                                  | 5 min           | None set        | Finish the time                                          |
| DI overflow rinse after HCl       | WB-1             | 10 min                                                                                                                                                                                                                                                                                                                 | 10 min          | None set        | Finish the time                                          |
| IPA soaks, two tanks              | SH-1             | 5 min each                                                                                                                                                                                                                                                                                                             | 5 min each      | None set        | Finish the time                                          |
| Lift from IPA                     | SH-1             | 1 cm/s, 10 s for a wafer                                                                                                                                                                                                                                                                                               | None set        | 1 cm/s          | Too fast: back in the IPA and lift again                 |
| Air dry                           | SH-1             | 15 min                                                                                                                                                                                                                                                                                                                 | 15 min          | None set        | Leave until visibly dry                                  |
| Oven, 80 °C                       | Vented oven      | 10 min                                                                                                                                                                                                                                                                                                                 | 10 min          | None set        | Finish the time                                          |

Table 7-4. Bath mix for 20.0 L at 30.0 wt%. Weigh on SC-07 to 0.1 kg.

| **Order** | **What**            | **Weight** | **Note**                                    |
|-----------|---------------------|------------|---------------------------------------------|
| 1         | DI water, cold      | 8.6 kg     | Into the empty tank first                   |
| 2         | KOH stock, 45.0 wt% | 17.2 kg    | Three 5.8 kg bottles, with 0.2 kg left over |

Table 7-5. Parts, from PL-KOH issue 6. Silicon for a load = number of wafers × grams per wafer.

| **Part**      | **Wafer** | **Nitride before KOH** | **Mask opening (± 3 µm)** | **Silicon per wafer** | **Silicon, full cassette** |
|---------------|-----------|------------------------|---------------------------|-----------------------|----------------------------|
| MW-T20-0250   | 200 µm    | 22.0 ± 1.0 nm          | 525 µm                    | 0.12 g                | 12 wafers: 1.4 g           |
| MW-T50-0500   | 200 µm    | 52.0 ± 1.5 nm          | 775 µm                    | 0.22 g                | 12 wafers: 2.6 g           |
| MW-T50-0100-9 | 200 µm    | 52.0 ± 1.5 nm          | 375 µm                    | 0.28 g                | 12 wafers: 3.4 g           |
| MW-X100-1000  | 381 µm    | 103 ± 2 nm             | 1,530 µm                  | 0.43 g                | 25 wafers: 10.8 g          |
| MW-X100-1500  | 381 µm    | 103 ± 2 nm             | 2,030 µm                  | 0.75 g                | 25 wafers: 18.8 g          |
| MW-X200-2000  | 381 µm    | 203 ± 4 nm             | 2,530 µm                  | 1.18 g                | 25 wafers: 29.5 g          |

#### 8 Procedure

##### 8.1 Mix a new bath

Skip to 8.2 if the bath in the tank is still inside its silicon and age limits.

> **Warning.** Cold DI goes in first, then the 45 % stock, slowly. Never the other way. The heater stays off until the mix is done. A second trained person shall be in the room.

8.1.1 Put on the PPE for mixing KOH (Table 5-1).

8.1.2 Check that the heater is off, the main tank is empty and V-5 is closed.

8.1.3 Check that PG-2 reads within Table 7-1.

8.1.4 Weigh the cold DI on SC-07 (Table 7-4) and pour it into the main tank.

8.1.5 Weigh the 45 % stock on SC-07 (Table 7-4).

8.1.6 Pour the stock slowly into the DI. Write the date and time on F-231. Bath age starts here.

8.1.7 Open V-3 and start the circulator. Check FI-1 against Table 7-1.

8.1.8 Close the lid and circulate for 15 min.

8.1.9 Check that the level is at the fill line.

8.1.10 Take a 2 mL sample in a closed polypropylene tube. Cool it below 30 °C. Read the density on DM-02.

8.1.11 Compare the density with Table 7-1. If it is out, correct it (section 10).

8.1.12 Write the density on F-231. Set the silicon total to 0 g.

8.1.13 Set TIC-1 to 81.5 °C and turn on the heater. Heating from 20 °C takes 70 min. Allow 30 min more to settle.

##### 8.2 Check the bath, each load

> **Warning.** The coupon goes through HF. Read the HF warning in 8.3 and wear HF PPE for step 8.2.10. Sampling and coupon handling at WB-3 need hot KOH PPE.

8.2.1 Put on the PPE for hot KOH (Table 5-1).

8.2.2 Read PG-2. Compare with Table 7-1.

8.2.3 Check that V-3 is open. Read FI-1. Compare with Table 7-1.

8.2.4 Fill the side tank with DI and set its controller to 75 °C.

8.2.5 Check the level. If it is below the fill line, add DI to the line and circulate for 15 min.

8.2.6 Measure the density as in step 8.1.10. Write it on F-231.

8.2.7 Read the zone temperature on TC-14. Write it on F-231.

8.2.8 Work out the bath age. Check that it is not past the latest start in Table 7-2.

8.2.9 Multiply the number of wafers by the silicon per wafer (Table 7-5). Add it to the silicon total on F-231. If the sum is over 120 g, do not start the load. Change the bath (8.8).

8.2.10 At WB-1, take one coupon through the HF strip and rinse, steps 8.3.3 to 8.3.8.

8.2.11 Hang the coupon Astrid: the notes do not say how the coupon is held in the bath, or how it is rinsed and dried before SP-2. I used the R-1 rinse for 10 min, same as the wafers. What holder do you use?in the cassette zone. Close the lid. Leave it in the KOH for 30 min, by the timer.

8.2.12 Rinse the coupon in R-1 for 10 min and dry it.

8.2.13 Measure the depth at 5 sites on SP-2 (WI-112). Work out the mean.

8.2.14 Compare the mean with the coupon depth in Table 7-1. Write it on F-231.

8.2.15 Go on to 8.3 only when every reading in this check is in limits.

##### 8.3 Strip the oxide at WB-1

> **Warning.** HF burns may not hurt for hours. A second trained person shall be in the room. Check that the calcium gluconate gel at WB-1 is in date before you start. Any contact: Table 5-3.

8.3.1 Finish the incoming checks in section 6.

8.3.2 Load the wafers into the PFA cassette, opened sides all facing the same way. 200 µm: every other slot, 12 at most. 381 µm: every slot, 25 at most. One wafer thickness per load.

8.3.3 Put on the PPE for 1 % HF (Table 5-1).

8.3.4 Read the date on the calcium gluconate gel. If it is out of date, stop and call EHS.

8.3.5 Lower the cassette into the 1 % HF for 60 s, at room temperature.

8.3.6 Lift the cassette out and start timing the 30 min limit to KOH (Table 7-3).

8.3.7 Look at the openings. They should shed water. If they hold water, repeat step 8.3.5 once.

8.3.8 Rinse in the WB-1 DI overflow for 5 min.

8.3.9 Take the cassette to the WB-3 side tank while it is still wet.

##### 8.4 Preheat and etch at WB-3

> **Warning.** The bath is at 80 °C and the etch gives off hydrogen. PG-2 shall read within Table 7-1 before wafers go in. No ignition sources at the bench. No IPA at WB-3.

8.4.1 Put on the PPE for hot KOH (Table 5-1).

8.4.2 Check that the side tank is at 70 °C to 80 °C.

8.4.3 Lower the cassette into the side tank for 5 min. Without the preheat the bath drops 2 °C and takes 20 min to come back.

8.4.4 Read PG-2 and TC-14 again. Both shall be within Table 7-1.

8.4.5 Lower the cassette into the main tank, wafers vertical, Astrid: your notes say "facing the circulator outlet". I read that as where the pump flow enters the tank. EQ-WB3 shows that on the left, at the heater side. If you meant where it leaves, this has to say right.opened side facing left, toward the side where the circulator flow comes in.

8.4.6 Start the etch clock as the cassette goes in. Write the time on F-210. Close the lid.

8.4.7 At 10 min, read TC-14. It shall be back within 79.5 °C to 80.5 °C.

8.4.8 Every 30 min, read TC-14 and FI-1. Write the zone temperature on F-231. Keep the lid closed between readings.

8.4.9 At the first look time (Table 7-2), lift the cassette over the light panel for 60 s at most. Use Table 8-1. Ignore the edge zone.


… (the rest is in the original file)
